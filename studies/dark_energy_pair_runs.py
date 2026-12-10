"""
two galaxies in dark energy, in the flow model's simulator: runs to watch, for the rabbit hole page Dark Energy Round
a Galaxy, its section Two galaxies. it follows studies/dark_energy_pair.py, which found the flow's three families of
paths on a grid, too roughly for the simulator's forces.

the Milky Way and Andromeda at rest where they are today, with dark energy, and the model's rule for two bodies with
dark energy's part added: u^2 = 2GM1/d1 + 2GM2/d2 + H^2 r^2 (d1, d2 from the galaxies, r from their centre of mass).
space flows to three places, the two galaxies and the far universe, and each has its own family of paths, along which
the flow's acceleration is Newton's gravity with the push H^2 r (zero-energy paths: each curves at the pull across
it over u^2). here the paths are traced, as engine/eikonal.py traces them for bodies alone:

  PairField    engine/eikonal.py's ray tables with the push added to the pull, for the paths out of each galaxy (S1,
               S2, the flow's speed added up along a path from the galaxy), and one more table round the centre of
               mass for the paths to the far universe: launched straight inward from a far circle and traced in (T,
               added up from the far circle). a point is in the region of whichever of S1, S2 + c and T + K is
               smallest there. c puts the seam between the galaxies through the point of balance between them, and K
               puts the outer seam through the point of balance beyond the heavier galaxy
  PairFlow     the simulator's calculator (SpecialFlowCalculator, the momentum step) with that flow. a path that
               crosses a seam crosses it by the model's own rule (engine/flow.py seamStep and crossSeam)

  1. the flow. the points of balance; how nearly space moving with each family's flow falls at Newton's gravity with
     the push, and how nearly the flow has no curl, at 3,000 points
  2. the seams. the outer seam's distance from the centre of mass by direction, against the grid's (studies/
     dark_energy_pair.py part 3); the flow along it from its two sides, which the model's rule says are equal; the
     ring where the three flows meet; and the space made at it
  3. bodies in the flow, each followed by the simulator and set against Newton's gravity with the push H^2 r, stepped
     directly: let go at rest inside and outside the outer seam beyond Andromeda; let go at rest across the line
     through the galaxies, between the seam and the surface of balance, and outside both; let go at rest beyond the
     Milky Way, between its point of balance and the seam; and thrown from near the Milky Way through both seams

writes logs/darkEnergyPairRuns/darkEnergyPairRuns_<datetime>/: a csv and log for each path, the viewer files
(darkEnergyPairRuns.full.json, with its backgrounds file) and summary.log

run: python3 studies/dark_energy_pair_runs.py [--step 0.001] [--tables 100]     (about a minute; then
     python3 scripts/publish_run.py logs/darkEnergyPairRuns/darkEnergyPairRuns_<datetime>)
--step is each step as a fraction of the distance to the nearer galaxy over the faster of the body's speed and the
flow's; --tables is the ray tables' rows for each factor of 10 in distance. every path is run again at half its step,
and parts 1 and 2 again with tables twice as fine each way.

it should give: space falling at Newton's gravity with the push to a part in 3,000 or better everywhere; the outer
seam 1,473 kpc from the centre of mass beyond Andromeda, 1,251 across and 1,495 beyond the Milky Way, the same to a
tenth of a parsec with finer tables; the flow along it the same from its two sides to a part in 70,000 of its
speed; and every path ending within 10 parsecs of Newton's, but for the one that passes between the
galaxies, close to their point of balance, which ends within a thousand parsecs after 150 billion years.
"""
import argparse
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                     #studies/, for the helpers
import numpy as np
from engine.flow import Body, SpecialFlowCalculator, Particle
from engine.eikonal import RayField, SUBSTEPS
from engine.logger import LOG_DIR
from engine.constants import *
from part1_examples import write
from two_body_escapes import writeViewerFiles
from dark_energy_runs import writeBackground, integral, YEAR, PARSEC, MPC, H_REAL, COLUMNS, BLUE, ORANGE, GREEN, PURPLE, GOLD

KPC = 1e3*PARSEC
M_GROUP = 1.9e12*MS                #the Local Group's mass from its zero-velocity surface (Karachentsev et al. 2009)
SHARE_M31 = 0.55                   #Andromeda's share of it, as studies/dark_energy_checks.py takes it
D_M31 = 0.78*MPC                   #Andromeda's distance (Karachentsev et al. 2009; McConnachie 2012: 783 +- 25 kpc)
FAR = 30*MPC                       #the far circle the universe's paths are launched from, straight inward
INNER = 0.6*MPC                    #how far in they are traced
REACH = 30*KPC                     #a body this close to a galaxy has reached it
EDGE = 3*MPC                       #and one this far from the centre of mass has left
SPAN = 150e9*YEAR
GRID = (1473, 1250, 1509)          #the grid's outer seam (studies/dark_energy_pair.py): kpc beyond Andromeda, across,
                                   #beyond the Milky Way
RED = '#d6453d'
PREFS = {'unit': 7, 'showFlow': True, 'showBodies': True, 'showSchwarzschild': False, 'showPathLegend': True,
         'showFieldKey': False, 'replaySpeed': '2'}
UNIVERSE = 2                       #the far universe's region (the galaxies' are 0 and 1)


class PairField(RayField):
  """the paths of the flow round two bodies in dark energy (see the module notes): engine/eikonal.py's tables for the
  paths out of each body, with the push in the pull, and a table of the paths to the far universe"""

  def __init__(self, bodies, hubble, far=FAR, inner=INNER, minR=0.01*KPC, maxR=4*MPC, perDecade=100, rays=4096,
               angles=2048):
    self.hubble = hubble
    gm = np.array([b.GM for b in bodies])
    self.centre = sum(g*b.pos for g, b in zip(gm, bodies))/gm.sum()
    super().__init__(bodies, minR, maxR, perDecade, rays, angles)   #the bodies' tables, and the constant between them
    self.far = far
    self.buildFar(rays, inner)
    self.heavy = int(np.argmax(gm))
    self.balance = [self.beyond(0), self.beyond(1)]
    self.level = 0.0                                               #K: the universe's constant
    self.level = self.first(self.balance[self.heavy]) - self.arrival(self.balance[self.heavy])

  def accel(self, x, y):
    """the pull of the bodies with dark energy's push at the points (x, y), and u^2 there"""
    gx, gy, n2 = super().accel(x, y)
    dx, dy = x - self.centre[0], y - self.centre[1]
    h2 = self.hubble**2
    return gx + h2*dx, gy + h2*dy, n2 + h2*(dx*dx + dy*dy)

  def pull(self, pos):
    """the same at one point: (the pull, u^2)"""
    gx, gy, n2 = self.accel(np.array([pos[0]]), np.array([pos[1]]))
    return np.array([gx[0], gy[0]]), n2[0]

  def beyond(self, k):
    """the point of balance on the line through the bodies, beyond body k"""
    apart = float(np.linalg.norm(self.pos[1] - self.pos[0]))
    out = (self.pos[k] - self.pos[1 - k])/apart
    lo, hi = 1e-3*apart, 100*apart
    for _ in range(200):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if self.pull(self.pos[k] + mid*out)[0] @ out < 0 else (lo, mid)
    return self.pos[k] + (lo + hi)/2*out

  def buildFar(self, rays, inner):
    """the table of the paths to the far universe, round the centre of mass: launched straight inward from the far
    circle, where T is 0, and traced in, in log distance. it holds the angle between the flow (outward, back along
    the path) and the line out from the centre, T, and their rates of change, as the bodies' tables do. a row is kept
    only while every path is still going inward and none has crossed its neighbour"""
    cx, cy = self.centre
    self.farRows = n = int(math.ceil(math.log(self.far/inner)/self.du)) + 1
    self.farInner = self.far*math.exp(-self.du*(n - 1))            #the innermost row's distance
    theta = 2*math.pi*np.arange(rays)/rays
    x, y, psi = cx + self.far*np.cos(theta), cy + self.far*np.sin(theta), theta.copy()
    T = np.zeros(rays)
    table, slopes, actions, actionSlopes = (np.zeros((n, self.angles)) for _ in range(4))
    grid = self.dphi*np.arange(self.angles)
    self.farValid = 0                                              #the innermost row that is good

    def rates(x, y, psi):
      #d/du of x, y, psi and T along the flow, with u = ln r: ds/du = r/cos(beta), dpsi/ds = the pull across / |u|^2,
      #dT/ds = -|u| (T falls outward)
      dx, dy = x - cx, y - cy
      r = np.sqrt(dx*dx + dy*dy)
      c, s = np.cos(psi), np.sin(psi)
      gx, gy, n2 = self.accel(x, y)
      ds = r*r/(dx*c + dy*s)
      return c*ds, s*ds, (-gx*s + gy*c)/n2*ds, -np.sqrt(n2)*ds

    for row in range(n - 1, -1, -1):
      if row < n - 1:
        h = -self.du/SUBSTEPS
        for _ in range(SUBSTEPS):
          k1 = rates(x, y, psi)
          k2 = rates(x + k1[0]*h/2, y + k1[1]*h/2, psi + k1[2]*h/2)
          k3 = rates(x + k2[0]*h/2, y + k2[1]*h/2, psi + k2[2]*h/2)
          k4 = rates(x + k3[0]*h, y + k3[1]*h, psi + k3[2]*h)
          x = x + (k1[0] + 2*k2[0] + 2*k3[0] + k4[0])*h/6
          y = y + (k1[1] + 2*k2[1] + 2*k3[1] + k4[1])*h/6
          psi = psi + (k1[2] + 2*k2[2] + 2*k3[2] + k4[2])*h/6
          T = T + (k1[3] + 2*k2[3] + 2*k3[3] + k4[3])*h/6
      phi = np.arctan2(y - cy, x - cx)
      beta = (psi - phi + math.pi) % (2*math.pi) - math.pi
      a = np.unwrap(phi)
      if not (np.all(np.isfinite(x)) and np.all(np.cos(beta) > self.steepest) and np.all(np.diff(a) > 0)
              and a[-1] - a[0] < 2*math.pi):
        self.farValid = row + 1
        break
      now = rates(x, y, psi)
      a = np.concatenate([a, [a[0] + 2*math.pi]])
      at = a[0] + (grid - a[0]) % (2*math.pi)
      for out, values in ((table, beta), (slopes, now[2] - np.tan(beta)), (actions, T), (actionSlopes, now[3])):
        out[row] = np.interp(at, a, np.concatenate([values, [values[0]]]))
      #the slopes along the paths, which also move round the centre (d phi/du = tan beta), at a fixed angle instead
      for value, out in ((table, slopes), (actions, actionSlopes)):
        across = (np.roll(value[row], -1) - np.roll(value[row], 1))/(2*self.dphi)
        out[row] -= across*np.tan(table[row])
    self.farTables = (table, slopes, actions, actionSlopes)

  def farCell(self, pos):
    """pos's distance and angle from the centre of mass, and where it is in the universe's table (None outside it)"""
    dx, dy = pos[0] - self.centre[0], pos[1] - self.centre[1]
    r, phi = math.hypot(dx, dy), math.atan2(dy, dx)
    k = math.log(r/self.farInner)/self.du if r > 0 else -1.0
    if k < self.farValid or k >= self.farRows - 1:
      return r, phi, None
    m = (phi % (2*math.pi))/self.dphi
    m0 = int(m) % self.angles
    return r, phi, (int(k), k - int(k), m0, (m0 + 1) % self.angles, m - int(m))

  def arrival(self, pos):
    """the far universe's T at pos, with its constant: beyond the far circle one body's, the paths straight; None
    further in than its table goes"""
    r, phi, at = self.farCell(pos)
    if at is not None:
      return self.hermite(self.farTables[2], self.farTables[3], *at) + self.level
    if r < self.far:
      return None
    return self.level - integral(lambda q: math.sqrt(2*self.GM.sum()/q + (self.hubble*q)**2), self.far, r, 24)

  def first(self, pos):
    """the smaller of the two bodies' S at pos"""
    return min(S for S in (self.action(pos, 0), self.action(pos, 1)) if S is not None)

  def region(self, pos):
    """the region pos is in: the one whose S (for the universe, T) is smallest there - a body's index, or UNIVERSE"""
    best, region = None, None
    for i in range(len(self.bodies)):
      S = self.action(pos, i)
      if S is not None and (best is None or S < best):
        best, region = S, i
    T = self.arrival(pos)
    if T is not None and (best is None or T < best):
      return UNIVERSE
    if region is None:
      region = int(np.argmin([(pos[0] - bx)**2 + (pos[1] - by)**2 for bx, by in self.pos]))
    return region

  def direction(self, pos, region=None):
    """the unit direction of the flow at pos, from region's paths (by default the region pos is in): into a body, or
    out to the far universe; None where that region's table does not reach"""
    i = self.region(pos) if region is None else region
    if i != UNIVERSE:
      return super().direction(pos, i)
    r, phi, at = self.farCell(pos)
    if at is None:
      return np.array([math.cos(phi), math.sin(phi)]) if r >= self.far else None
    psi = phi + self.hermite(self.farTables[0], self.farTables[1], *at)
    return np.array([math.cos(psi), math.sin(psi)])

  def along(self, theta, r):
    return self.centre + r*np.array([math.cos(theta), math.sin(theta)])

  def outerSeam(self, theta):
    """the outer seam's distance from the centre of mass along theta (from the direction of body 1)"""
    lo, hi = 1.05*self.farInner*math.exp(self.du*self.farValid), 4*MPC
    for _ in range(60):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if self.region(self.along(theta, mid)) != UNIVERSE else (lo, mid)
    return (lo + hi)/2

  def noPull(self, theta):
    """the distance along theta at which a body at rest is pulled neither towards the centre of mass nor away"""
    out = np.array([math.cos(theta), math.sin(theta)])
    lo, hi = 1.2*max(np.linalg.norm(p - self.centre) for p in self.pos), 4*MPC
    for _ in range(60):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if self.pull(self.along(theta, mid))[0] @ out < 0 else (lo, mid)
    return (lo + hi)/2

  def ring(self):
    """the angle at which the seam between the bodies meets the outer seam, where the three flows meet"""
    side = lambda th: self.region(self.along(th, 0.999*self.outerSeam(th)))
    lo, hi = 0.02, math.pi - 0.02
    for _ in range(40):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if side(mid) == side(lo) else (lo, mid)
    return (lo + hi)/2


class PairFlow(SpecialFlowCalculator):
  """the flow of space round two bodies at rest in dark energy (see the module notes), their centre of mass at the
  origin and body 1 (the second) along +x: the simulator's calculator, taking its momentum step"""

  def __init__(self, m1, m2, apart, hubble, far=FAR, fine=1, perDecade=100):
    bodies = [Body(m1, x=-apart*m2/(m1 + m2)), Body(m2, x=apart*m1/(m1 + m2))]
    super().__init__(bodies, order=2)
    self.direction = None                                          #the flow is this class's own, not the engine's
    self.hubble = hubble
    self.field = PairField(bodies, hubble, far=far, perDecade=perDecade*fine, rays=4096*fine, angles=2048*fine)

  def region(self, pos, t=0.0):
    return self.field.region(pos)

  def speed(self, pos):
    """the flow's speed at pos: u^2 = 2GM1/d1 + 2GM2/d2 + H^2 r^2"""
    x, y = pos[0], pos[1]
    u2 = self.hubble**2*(x*x + y*y)
    for b in self.bodies:
      u2 += 2*b.GM/math.hypot(x - b.pos[0], y - b.pos[1])
    return math.sqrt(u2)

  def flow(self, pos, region=None, t=0.0):
    way = self.field.direction(pos, region)
    if way is None:                                                #past that region's table: the region pos is in
      way = self.field.direction(pos)
    return self.speed(pos)*way

  def gravity(self, pos):
    """Newton's gravity with dark energy's push, H^2 r from the centre of mass"""
    return super().gravity(pos) + self.hubble**2*np.asarray(pos, dtype=float)

  def describeDirection(self):
    return ('down zero-energy paths into each body and out to the far universe, with dark energy (H = %.4e /s): '
            'ray tables, studies/dark_energy_pair_runs.py' % self.hubble)


def smoothness(calc, n=3000, seed=1):
  """at n points between 0.2 and 2.2 Mpc from the centre of mass, each in its own region: how far the acceleration of
  space moving with the flow, (u . grad) u, is from Newton's gravity with the push, over that; and the flow's curl
  over its speed over the distance. by region: (points, the middle miss, the largest, the largest curl)"""
  rng = np.random.default_rng(seed)
  found = {0: [], 1: [], UNIVERSE: []}
  for _ in range(n):
    r, th = rng.uniform(0.2, 2.2)*MPC, rng.uniform(0, 2*math.pi)
    pos = r*np.array([math.cos(th), math.sin(th)])
    side = calc.region(pos)
    h = 1e-5*calc.nearest(pos)
    ex, ey = np.array([h, 0.0]), np.array([0.0, h])
    u = calc.flow(pos, side)
    dx = (calc.flow(pos + ex, side) - calc.flow(pos - ex, side))/(2*h)
    dy = (calc.flow(pos + ey, side) - calc.flow(pos - ey, side))/(2*h)
    g = calc.gravity(pos)
    found[side].append((math.hypot(*(u[0]*dx + u[1]*dy - g))/math.hypot(*g), abs(dx[1] - dy[0])*r/math.hypot(*u)))
  return {side: (len(v), float(np.median([a for a, _ in v])), max(a for a, _ in v), max(c for _, c in v))
          for side, v in found.items()}


def seamRows(calc, n=360):
  """round the outer seam, at n angles from the direction of body 1 to that of body 0: (the angle, the distance, the
  flow's part along the seam over its speed from the bodies' side and from the universe's, its part across the seam
  over its speed leaving each way, and its speed)"""
  field = calc.field
  thetas = [math.pi*(k + 0.5)/n for k in range(n)]
  radii = [field.outerSeam(th) for th in thetas]
  rows = []
  for k in range(1, n - 1):
    r, th = radii[k], thetas[k]
    pos = field.along(th, r)
    inside = field.region(field.along(th, r*(1 - 1e-9)))
    if field.region(field.along(thetas[k - 1], radii[k - 1]*(1 - 1e-9))) != inside or \
       field.region(field.along(thetas[k + 1], radii[k + 1]*(1 - 1e-9))) != inside:
      continue                                                     #the ring where the three flows meet: a corner
    inward, outward = field.direction(pos, inside), field.direction(pos, UNIVERSE)
    dr = (radii[k + 1] - radii[k - 1])/(thetas[k + 1] - thetas[k - 1])
    along = np.array([dr*math.cos(th) - r*math.sin(th), dr*math.sin(th) + r*math.cos(th)])
    along /= math.hypot(*along)
    across = np.array([along[1], -along[0]])                       #outward
    rows.append((th, r, inward @ along, outward @ along, outward @ across, -(inward @ across), calc.speed(pos),
                 math.hypot(r, dr)*math.pi/n))
  return thetas, radii, rows


def flowAndSeams(calc, fine, grid, say):
  """parts 1 and 2 (see the module notes); returns the lines for the viewer's background"""
  field, finer = calc.field, fine.field
  kpc = lambda p: p/KPC
  say('1. the flow. the Milky Way (%.3g solar masses, at %.1f kpc) and Andromeda (%.3g, at %+.1f kpc), at rest, with '
      'H = %.4e /s' % (calc.bodies[0].mass/MS, kpc(calc.bodies[0].x), calc.bodies[1].mass/MS, kpc(calc.bodies[1].x),
                       calc.hubble))
  say('  the ray tables: %d rows for each factor of 10 in distance and %d angles, from %d paths out of each galaxy (from '
      '%g kpc to %g Mpc from it) and %d in from the far circle at %g Mpc (traced in to %.0f kpc from the centre of '
      'mass). no path crosses its neighbour: rows where paths out of a galaxy crossed, %d and %d'
      % (round(math.log(10)/field.du), field.angles, 4096, field.minR/KPC, field.maxR/MPC, 4096, field.far/MPC,
         kpc(field.farInner*math.exp(field.du*field.farValid)), len(field.crossings[0]), len(field.crossings[1])))
  between = field.saddle(0, 1)
  say('  the points where a body at rest feels no pull at all: between the two at %+.2f kpc along the line, %.1f kpc '
      'from the Milky Way; beyond the Milky Way at %+.2f kpc; beyond Andromeda at %+.2f kpc. the flow there is %.1f, '
      '%.1f and %.1f km/s' % (kpc(between[0]), kpc(between[0] - calc.bodies[0].x), kpc(field.balance[0][0]),
                             kpc(field.balance[1][0]), calc.speed(between)/1e3, calc.speed(field.balance[0])/1e3,
                             calc.speed(field.balance[1])/1e3))
  say('  the constants: Andromeda\'s S has %.6g kpc km/s added, so that the seam between the galaxies passes through '
      'the point between them; the universe\'s T has %.6g added, so that the outer seam passes through the point '
      'beyond Andromeda, the heavier (with tables twice as fine: %.6g and %.6g)'
      % (field.offsets[1]/KPC/1e3, field.level/KPC/1e3, finer.offsets[1]/KPC/1e3, finer.level/KPC/1e3))
  say('  the acceleration of space moving with the flow, (u . grad) u, against Newton\'s gravity with the push, and '
      'the flow\'s curl times the distance from the centre over its speed, at 3,000 points from 0.2 to 2.2 Mpc out, '
      'each in its own region:')
  names = {0: 'the Milky Way\'s', 1: 'Andromeda\'s', UNIVERSE: 'the universe\'s'}
  for label, which in (('these tables', calc), ('tables twice as fine', fine)):
    for side, (count, middle, worst, curl) in smoothness(which).items():
      say('    %s, %s region, %d points: the acceleration is out by %.1e of itself at the middle of the range and %.1e '
          'at most; the curl is at most %.1e' % (label, names[side], count, middle, worst, curl))
  say()
  say('2. the seams. the outer seam is where the smaller of the galaxies\' S is equal to the universe\'s T with its '
      'constant')
  degrees = (0, 30, 60, 90, 120, 150, 180)
  at = {deg: field.outerSeam(math.radians(deg)) for deg in degrees}
  atFine = {deg: finer.outerSeam(math.radians(deg)) for deg in degrees}
  atGrid = {deg: grid.field.outerSeam(math.radians(deg)) for deg in degrees}
  say('  its distance from the centre of mass, by the angle from Andromeda\'s direction: '
      + '; '.join('%d deg %.2f kpc' % (deg, kpc(at[deg])) for deg in degrees))
  say('  with tables twice as fine it moves by at most %.1e kpc' % max(abs(kpc(at[d] - atFine[d])) for d in degrees))
  say('  with the far circle at %g Mpc, where the grid of studies/dark_energy_pair.py has its far sphere: '
      % (grid.field.far/MPC) + '; '.join('%d deg %.2f kpc' % (deg, kpc(atGrid[deg])) for deg in degrees))
  say('  the grid has it at %d kpc beyond Andromeda, %d across and %d beyond the Milky Way: the traced seam is %+.1f, '
      '%+.1f and %+.1f kpc from those (the grid marches roughly close to the galaxies, where the constants are set; '
      'its own integrals along the line put the seam %.2f kpc beyond the Milky Way\'s point of balance, and here it '
      'is %.2f kpc beyond it)'
      % (*GRID, kpc(at[0]) - GRID[0], kpc(at[90]) - GRID[1], kpc(at[180]) - GRID[2], 8.94,
         kpc(at[180] + field.balance[0][0])))
  none = {deg: field.noPull(math.radians(deg)) for deg in (0, 90, 180)}
  say('  the surface of no pull towards or away from the centre of mass is at %.1f kpc beyond Andromeda, %.1f across '
      'and %.1f beyond the Milky Way' % tuple(kpc(none[d]) for d in (0, 90, 180)))
  thetas, radii, rows = seamRows(calc)
  _, _, fineRows = seamRows(fine)
  for label, found in (('these tables', rows), ('tables twice as fine', fineRows)):
    differ = sorted(abs(a - b) for _, _, a, b, *_ in found)
    say('  the flow along the outer seam from its two sides, as a share of the flow\'s speed, at %d points round it '
        '(%s): they differ by %.1e at the middle of the range and by at most %.1e'
        % (len(found), label, differ[len(differ)//2], differ[-1]))
  lean = max(abs(a) for _, _, a, *_ in rows)
  say('  the flow\'s part along the seam reaches %.3f of its speed, so the flow meets the seam up to %.1f degrees '
      'off square. across the seam it leaves both ways at %.3f to %.3f of its speed, which runs from %.1f to %.1f '
      'km/s round the seam: the jump across is %.0f to %.0f km/s'
      % (lean, math.degrees(math.asin(lean)), min(min(c, d) for _, _, _, _, c, d, _, _ in rows),
         max(max(c, d) for _, _, _, _, c, d, _, _ in rows), min(r[6] for r in rows)/1e3, max(r[6] for r in rows)/1e3,
         min((r[4] + r[5])*r[6] for r in rows)/1e3, max((r[4] + r[5])*r[6] for r in rows)/1e3))
  made = sum((c + d)*u*2*math.pi*r*math.sin(th)*length for th, r, _, _, c, d, u, length in rows)
  r0 = (calc.GM/calc.hubble**2)**(1/3)
  say('  the seam\'s greatest distance from the centre of mass, along the line through the galaxies, is %.1f%% more '
      'than its least, and it is within %.1f%% of the surface of no pull everywhere. the space made at it, the flow '
      'leaving both ways summed over the seam turned about the line: %.3f of what one body of the whole mass makes '
      'at its zero-gravity radius, %.1f kpc'
      % (100*(max(radii)/min(radii) - 1), 100*max(abs(r/field.noPull(th) - 1) for th, r in zip(thetas, radii)),
         made/(2*math.sqrt(3)*calc.hubble*r0*4*math.pi*r0*r0), kpc(r0)))
  ring, ringFine = field.ring(), finer.ring()
  say('  the seam between the galaxies meets it on a ring %.2f degrees round from Andromeda\'s direction, %.1f kpc '
      'from the centre of mass (tables twice as fine: %.2f degrees, %.1f kpc): three flows meet there'
      % (math.degrees(ring), kpc(field.outerSeam(ring)), math.degrees(ringFine), kpc(finer.outerSeam(ringFine))))
  say()
  #the lines for the picture: the outer seam, the seam between the galaxies, and the surface of no pull
  whole = [2*math.pi*k/720 for k in range(721)]
  outer = np.array([field.along(th, field.outerSeam(th)) for th in whole])
  inner = []
  for sign in (1, -1):
    points, hi = [], field.outerSeam(ring)*math.sin(ring)
    for k in range(120):                                           #up to the ring, which is the last point
      y = sign*hi*k/120
      lo_, hi_ = calc.bodies[0].x, calc.bodies[1].x
      for _ in range(50):
        mid = (lo_ + hi_)/2
        lo_, hi_ = (mid, hi_) if field.region((mid, y)) == 0 else (lo_, mid)
      points.append(((lo_ + hi_)/2, y))
    points.append(tuple(field.along(sign*ring, field.outerSeam(ring))))
    inner.append(np.array(points))
  balance = np.array([field.along(th, field.noPull(th)) for th in whole])
  return [('the outer seam, where the flow into the galaxies meets the flow out to the far universe', [outer]),
          ('the seam between the two galaxies', [np.concatenate([inner[1][::-1], inner[0][1:]])]),
          ('the surface where a body at rest is pulled neither in nor out', [balance])]


def follow(calc, start, velocity, step, every):
  """a body from start moving at velocity, for SPAN or until it reaches a galaxy or leaves: (rows, the particle, the
  number of steps, the seams crossed as [(from, to, time, position)])"""
  p = Particle()
  p.pos = np.array(start, dtype=float)
  calc.initPV(p, np.array(velocity, dtype=float))
  side = calc.sideOf(p)
  rows, steps, crossed = [(p.t, p.pt, *p.pos, *p.v)], 0, []
  while p.t < SPAN*(1 - 1e-12):
    near = calc.nearest(p.pos)
    if near < REACH or math.hypot(*p.pos) > EDGE:
      break
    calc.move(p, min(step*near/max(math.hypot(*p.v), math.hypot(*p.u)), SPAN - p.t))
    steps += 1
    if p.region != side:
      crossed.append((side, p.region, p.t, p.pos.copy()))
      side = p.region
    if steps % every == 0:
      rows.append((p.t, p.pt, *p.pos, *p.v))
  if rows[-1][0] != p.t:
    rows.append((p.t, p.pt, *p.pos, *p.v))
  return rows, p, steps, crossed


def newton(calc, start, velocity, span, step):
  """Newton's gravity with the push H^2 r from start at velocity for span, by fourth-order Runge-Kutta steps, each
  step of the distance to the nearer galaxy over the faster of the body's speed and the flow's (as follow's are): the
  position after span"""
  def rate(s):
    g = calc.gravity(s[:2])
    return np.array([s[2], s[3], g[0], g[1]])
  s = np.array([*start, *velocity], dtype=float)
  t = 0.0
  while t < span:
    dt = min(step*calc.nearest(s[:2])/max(math.hypot(s[2], s[3]), calc.speed(s[:2])), span - t)
    a = rate(s); b = rate(s + a*dt/2); c = rate(s + b*dt/2); d = rate(s + c*dt)
    s = s + (a + 2*b + 2*c + d)*dt/6
    t += dt
  return s[:2]


def paths(folder, calc, fine, step, every, lines, say):
  """part 3: the bodies, their checks against Newton's gravity with the push, and the viewer files"""
  field = calc.field
  za, zb = field.balance[1][0], field.balance[0][0]
  across = field.outerSeam(math.pi/2)
  none = field.noPull(math.pi/2)
  between = field.saddle(0, 1)
  say('3. bodies in the flow, followed by the simulator for %.0f billion years, or until they are within %.0f kpc of '
      'a galaxy or %.0f Mpc from the centre of mass. across the line through the galaxies the outer seam is at %.1f '
      'kpc and the surface of no pull at %.1f' % (SPAN/YEAR/1e9, REACH/KPC, EDGE/MPC, across/KPC, none/KPC))
  cases = (('beyond_andromeda_inside', 'let go at rest beyond Andromeda, at 0.97 of the distance to the seam',
            (0.97*za, 0.0), (0.0, 0.0), BLUE),
           ('beyond_andromeda_outside', 'let go at rest beyond Andromeda, at 1.03 of the distance to the seam',
            (1.03*za, 0.0), (0.0, 0.0), PURPLE),
           ('across_between', 'let go at rest across the line, at 1,290 kpc, outside the seam and inside the surface '
            'of no pull', (0.0, 1290*KPC), (0.0, 0.0), ORANGE),
           ('across_outside', 'let go at rest across the line, at 1,360 kpc, outside both',
            (0.0, 1360*KPC), (0.0, 0.0), GREEN),
           ('beyond_milky_way_between', 'let go at rest beyond the Milky Way, at 1,490 kpc, inside the seam and '
            'outside the point of balance', (-1490*KPC, 0.0), (0.0, 0.0), RED),
           ('thrown', 'thrown at 250 km/s from 250 kpc to the side of the Milky Way, 60 degrees from the line towards '
            'Andromeda', (calc.bodies[0].x, -250*KPC),
            (250e3*math.cos(math.radians(-60)), 250e3*math.sin(math.radians(-60))), GOLD))
  names = {0: 'the Milky Way\'s region', 1: 'Andromeda\'s region', UNIVERSE: 'the universe\'s region'}
  made = []
  for name, label, start, velocity, colour in cases:
    rows, p, steps, crossed = follow(calc, start, velocity, step, every)
    _, half, _, _ = follow(calc, start, velocity, step/2, 2*every)
    pos = newton(calc, start, velocity, p.t, step/4)
    posHalf = newton(calc, start, velocity, p.t, step/8)
    r, d = math.hypot(*p.pos), calc.nearest(p.pos)
    if p.t >= SPAN*(1 - 1e-9):
      ended = 'it is still going at %.1f billion years, %.1f kpc from the centre of mass' % (p.t/YEAR/1e9, r/KPC)
    else:
      ended = ('it %s after %.3f billion years (half the step: %.3f)'
               % ('reaches %s' % ('the Milky Way' if math.hypot(*(p.pos - calc.bodies[0].pos)) < 2*REACH else 'Andromeda')
                  if d < 2*REACH else 'passes %.0f Mpc' % (EDGE/MPC), p.t/YEAR/1e9, half.t/YEAR/1e9))
    seams = ('it crosses no seam' if not crossed else 'it crosses ' + ', then '.join(
        'from %s into %s at %.2f billion years, at (%.0f, %.0f) kpc' % (names[a], names[b], t/YEAR/1e9, x[0]/KPC, x[1]/KPC)
        for a, b, t, x in crossed))
    note = ('%s, starting in %s: %s. %s. it took %d steps. Newton\'s gravity with the push H^2 r has it %.3f kpc from '
            'where the simulator has it at that time, (%.1f, %.1f) kpc (Newton\'s own steps halved move it %.1e kpc); '
            'at half the step the simulator ends %.3f kpc from Newton\'s'
            % (label, names[calc.region(np.array(start))], ended, seams, steps, math.hypot(*(p.pos - pos))/KPC,
               p.pos[0]/KPC, p.pos[1]/KPC, math.hypot(*(pos - posHalf))/KPC,
               math.hypot(*(half.pos - newton(calc, start, velocity, half.t, step/8)))/KPC))
    if name == 'across_between':
      #this one passes close to the point of balance between the galaxies, where small differences grow
      nearest = min(math.hypot(row[2] - between[0], row[3] - between[1]) for row in rows)
      _, finer, _, _ = follow(fine, start, velocity, step, every)
      _, finerHalf, _, _ = follow(fine, start, velocity, step/2, 2*every)
      note += ('. it passes %.0f kpc from the point of balance between the galaxies, where a small difference grows, '
               'and its miss is set by the tables and does not fall steadily with the step: with tables twice as '
               'fine it ends %.3f kpc from Newton\'s, and %.3f at half the step'
               % (nearest/KPC, math.hypot(*(finer.pos - newton(fine, start, velocity, finer.t, step/4)))/KPC,
                  math.hypot(*(finerHalf.pos - newton(fine, start, velocity, finerHalf.t, step/8)))/KPC))
    say('  ' + note)
    made.append((write(folder, name, calc, rows, COLUMNS, [note]), colour, 'solid'))
  name = 'darkEnergyPairRuns'
  writeViewerFiles(folder, name, made, preferences=PREFS, entry={'width': 2})
  writeBackground(folder, name, calc, made, 'the flow round two galaxies in dark energy',
                  'Space round the Milky Way (%.3g solar masses, on the left) and Andromeda (%.3g), held at rest %.0f kpc '
                  'apart, in dark energy that makes space grow by H = %.3e of itself each second. The flow\'s speed has '
                  'u^2 = 2GM1/d1 + 2GM2/d2 + H^2 r^2. Space flows to three places: into each galaxy, and out to the '
                  'far universe. The closed line is the outer seam, where the flow into the galaxies meets the flow '
                  'out, and the flow jumps by about %.0f km/s across it. The line between the galaxies is the seam '
                  'where their two inflows meet. The third line is the surface where a body at rest is pulled neither '
                  'towards the centre of mass nor away from it; the outer seam lies up to %.0f kpc inside it.'
                  % (calc.bodies[0].mass/MS, calc.bodies[1].mass/MS, (calc.bodies[1].x - calc.bodies[0].x)/KPC,
                     calc.hubble, 2*calc.speed(field.balance[1])/1e3, (none - across)/KPC),
                  7*KPC, 80*MPC, 240, lines)


def main():
  parser = argparse.ArgumentParser(description='two galaxies in dark energy, in the simulator')
  parser.add_argument('--step', type=float, default=1e-3,
                      help='each step is this fraction of the distance to the nearer galaxy over the faster of the '
                           'body\'s speed and the flow\'s')
  parser.add_argument('--tables', type=int, default=100, help='the ray tables\' rows for each factor of 10 in distance')
  parser.add_argument('--rows', type=int, default=20, help='steps between csv rows')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'darkEnergyPairRuns', 'darkEnergyPairRuns_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(text=''):
    lines.append(text)
    print(text, flush=True)
  say('integrator: the flow model\'s momentum step (SpecialFlowCalculator, second order), each step %g of the distance '
      'to the nearer galaxy over the faster of the body\'s speed and the flow\'s, and each path again at half that. the '
      'flow\'s paths are traced by fourth-order Runge-Kutta steps, %d to each row of the tables, %d rows for each '
      'factor of 10 in distance; parts 1 and 2 are run again with tables twice as fine each way'
      % (args.step, SUBSTEPS, args.tables))
  say()
  m1, m2 = (1 - SHARE_M31)*M_GROUP, SHARE_M31*M_GROUP
  calc = PairFlow(m1, m2, D_M31, H_REAL, perDecade=args.tables)
  fine = PairFlow(m1, m2, D_M31, H_REAL, fine=2, perDecade=args.tables)
  grid = PairFlow(m1, m2, D_M31, H_REAL, far=3.04*MPC, perDecade=args.tables)
  drawn = flowAndSeams(calc, fine, grid, say)
  paths(folder, calc, fine, args.step, args.rows, drawn, say)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)
  return folder


if __name__ == '__main__':
  main()
