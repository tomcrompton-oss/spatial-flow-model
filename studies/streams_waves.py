"""
stage 4 of notes/moving-streams-design.md, its second half: each body's stream written as a wave, for bodies that
move, and the two waves added. a first look

each stream is studies/streams_eccentric.py's: the clocks that fall through both bodies' pull onto one body, in the
frame of the pair's centre of mass, and all reach it showing harmonic time, each moving straight in relative to the
body (H - p.V = 0, launch). they are not at rest far away when the body moves. its action S_k is 0 all along the
body's path and keeps
Hamilton and Jacobi's equation, dS/dt = |grad S|^2/2 - Phi, Phi = sum GM/r (positive), and its flow is u = -grad S.
its wave is psi_k = sqrt(rho_k) exp(-i S_k/kappa). both waves obey i kappa dpsi/dt = -(kappa^2/2) lap psi - Phi psi,
the waves pages' equation with its rate in time, to the same order in kappa, so they can be added. where they meet,
the fringes lie along the lines where S_0 - S_1 is a whole number of 2 pi kappa, 2 pi kappa/|u_0 - u_1| apart, and
they are fully dark only where rho_0 = rho_1. for bodies at rest that is where the pulls cancel

the density keeps the amount of space, d rho/dt + div(rho u) = 0. each body takes space in evenly from every direction,
in its own frame, at a rate in proportion to its mass (rule T of studies/streams_pair.py, at Newton's order). so the
density is the intake spread over the times and directions the paths arrive at, divided by how far apart neighbouring
paths are: rho = q/(|det Y| R0 Y_z), q the intake per second per steradian. the columns of Y are the separations, at
one time, from the path that arrives a moment later and from the one that arrives from a direction a little round,
and Y_z the separation across the plane of the orbit, per unit of each; all are followed along the path with it
(Jacobi fields, Y'' = (grad g) Y, Y_z'' = -sum GM/r^3 Y_z), from where it starts, R0 from its body. Y starts from
centred differences of the start itself, for the paths of one direction that arrive at different times separate along
the path in a way that magnifies any error in how they start. a fold, where neighbouring paths cross, turns det Y
negative. units: a density of 1 is a solar mass alone at D

the paths are studies/streams_eccentric.py's (launch): one arrives at the body at each moment from each direction,
with H - p.V = 0. they are followed back in time to the moment wanted, by fourth-order Runge-Kutta in places and
velocities measured from the body, each step WAVES_STEP of the time to the nearest body at the speed relative to it,
and stopped if they come within STOP of the other body. to find a stream at a place, a family of paths on a grid of
arrival times and directions shows which cells of the grid hold it. the cells whose paths have been through a fold
are the stream's folded sheets, and the rest its stream proper, which is what the tables show. where the stream proper
holds a place more than once, a path that goes the long way round crosses the direct ones without a fold (on the
ellipse, with the lighter body's stream), and the most direct, the one that arrives soonest, is taken. the path
through the place is then found by Newton's method, with Y as its slope, and the stream's S, density and flow are that
path's, with no interpolation

the bodies are the waves pages': two of a solar mass, D = 200,000 km apart, and a second pair with one of a tenth of
that (WAVES_PAIRS), held still at -D/2 and +D/2, on circles round their centre of mass, or on ellipses round it
(eccentricity WAVES_ECC, semi-major axis D, periastron at t = 0 along the x axis)

parts:
  check    the method, with the bodies held still: each stream's S, density and flow against
           studies/flow_superposition.py's (its ray field, and a volume followed down the flow), its flow against
           Hamilton and Jacobi's equation (|u|^2/2 = Phi), and the density followed along each path against the one
           from a family of paths, by fourth-order differences on its grid of arrival times and directions
  circle   the bodies on circles. along the line through the bodies and the line across it, at the centre of mass:
           each stream's S and density, the difference of the S's, and how deep the fringes are; where the two
           densities are equal, against where the pulls cancel; how far the fringes lean, and how far they stand from
           where they would be with the bodies held still; Hamilton and Jacobi's equation in the turning frame,
           |u|^2/2 - Phi - W (x cross u) = 0; and the same lines an eighth of a turn later, turned with the bodies, to
           see that the streams, and so the fringes, turn with them
  ellipse  the bodies on ellipses, at WAVES_MOMENTS moments over one orbit and again a whole orbit later: the same,
           with where the densities are equal followed round the orbit, and the streams a whole orbit later
  net      the net flow of space, held still, on circles, and on the ellipse at periastron, a quarter orbit on and
           apastron: the streams' combined current, rho_0 u_0 + rho_1 u_1, which keeps the amount of space, added
           over the streams proper, as the waves take them, and over every sheet of each stream where the family's
           grid resolves the folded ones (the folded sheets carry space too), at places round the bodies, against
           Newton's pull scaled to the same sources (for one body alone they are the same): its angle from the pull,
           its size, and its swirl, as it is and, for bodies that move, less the current each stream carries along
           with its body, rho_k V_k. nothing moves with it. docs/rabbit-holes/waves-streams.md found it, for bodies
           at rest, within a degree or two of the pull and 1% to 7% smaller, with a little swirl

each part but the net flow is repeated at half the step, and the summary gives the larger change. the net flow uses
the same paths, whose densities and flows those checks cover. a fringe's place is given as a length, (a difference of
S_0 - S_1)/|u_0 - u_1|, so that it does not depend on kappa

what to expect, from the runs in logs/streamsWaves/: streamsWaves_2026-12-15_23-07-59 (the check, the circles and the
ellipse for masses 1 and 1), streamsWaves_2026-12-16_00-18-28 (the ellipse for masses 1 and 0.1, after the most direct
path was taken where a stream proper reaches a place twice) and streamsWaves_2026-12-16_00-52-57 (the net flow). held
still, each stream is studies/flow_superposition.py's to 3e-10 in S (its S for the lighter body has a constant added,
3.15e14 m^2/s for masses 1 and 0.1), 2e-5 in density (1.7e-4 for the lighter body's stream) and 0.9 m/s in flow, and
the densities are equal where the pulls cancel, to 6 km. on circles the streams turn with the bodies, to 100 m^2/s in
S and 2e-9 in density over an eighth of a turn, so the fringes stand still in the turning frame. they lean 15 to 16
degrees, and for masses 1 and 0.1 the densities are equal 0.0124 D nearer the lighter body than where the pulls
cancel, and the fringes have moved with them, to 7 km. on ellipses everything is the same a whole orbit later, to
37 m^2/s in S and 2e-9 in density. for masses 1 and 0.1 the densities are equal 0.008 to 0.014 D nearer the lighter
body than where the pulls cancel, and the fringes lean 11 to 19 degrees. S_0 - S_1 at the darkest place is 2.23e14
m^2/s at periastron and 3.86e14 at apastron, its value for the bodies held still that far apart to 0.03%, and that
grows as the square root of the distance between them, so the fringes cross the darkest place and come back as the
bodies go round. in between it differs from that by up to 4.5%, with the opposite sign on the way in. for equal
masses the centre of mass is the darkest place at every moment, with S_0 = S_1 there, by symmetry. halving the step
moves S by at most 1.6e4 m^2/s, the density by 6e-6 and the darkest place by 17 m. held still, the net flow of the
streams proper is within 3.2 degrees of the pull at half the places for masses 1 and 1, and 1.2 for masses 1 and 0.1,
and within 1 D of the centre of mass it is 1% to 7% smaller and 3% smaller to 1% larger. as the bodies move it
departs further, by 1.1 to 9.6 degrees at half the places, but less the current each stream carries along with its
body it is within 0.65 to 2.1 degrees at half the places. it has a little swirl, moving or not. the folded sheets are
found wherever the streams proper are when the bodies are held still, and at none to three quarters of the places
when they move. it takes about an hour and three quarters on 8 processes of a busy machine: 9 minutes for the check,
12 for the circles, 41 for the ellipses and 34 for the net flow

settings (environment variables, or KEY=value arguments):
  WAVES_ONLY     comma-separated parts to run (check,circle,ellipse,net)
  WAVES_PAIRS    the pairs' masses in solar masses, pairs separated by '/' (1,1/1,0.1)
  WAVES_ECC      the ellipses' eccentricity (0.5)
  WAVES_MOMENTS  moments over one orbit on the ellipses (8)
  WAVES_GRID     the family of paths that finds the cells: arrival times and directions (100,300)
  WAVES_STEP     the paths' step (0.002)
  WAVES_WORKERS  processes (8)
  WAVES_FOLDER   where the run goes (logs/streamsWaves/streamsWaves_<datetime>)
run: python3 studies/streams_waves.py     (writes summary.log; no backgrounds, for nothing is drawn)
"""
import math
import os
import sys
import time
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body
from engine.constants import G, MS

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
_argv, sys.argv = sys.argv, sys.argv[:1]
import streams_eccentric as se
sys.argv = _argv

ONLY = [s for s in os.environ.get('WAVES_ONLY', 'check,circle,ellipse,net').split(',') if s]
PAIRS = [tuple(float(v) for v in p.split(',')) for p in os.environ.get('WAVES_PAIRS', '1,1/1,0.1').split('/') if p]
ECC = float(os.environ.get('WAVES_ECC', '0.5'))
MOMENTS = int(os.environ.get('WAVES_MOMENTS', '8'))
GRID = tuple(int(v) for v in os.environ.get('WAVES_GRID', '100,300').split(','))
STEP = float(os.environ.get('WAVES_STEP', '0.002'))
WORKERS = int(os.environ.get('WAVES_WORKERS', '8'))

D = 2e8                   #m between the bodies, as the waves pages
R0 = 1e6                  #m from its body where each path starts
STOP = 2e-3*D             #a path that comes this near the other body is stopped
REACH = 3.0*D             #the families reach about this far from the centre of mass
NEWTON = 3                #Newton's steps to the path through a place


class PairKepler(se.Kepler):
  """a body on an ellipse round the pair's centre of mass: the pair's relative orbit (semi-major axis D, periastron
  along +x at t0) times scale, -m_other/M for body 0 and +m_other/M for body 1. PairMotion applies the scale"""

  def __init__(self, mass, total, scale, e, t0=0.0):
    super().__init__(mass, total - mass, D*(1 - e), e, t0)
    self.scale = scale


class PairMotion(se.Motion):
  """streams_eccentric.py's Motion, with bodies on ellipses round the centre of mass. both bodies share the relative
  orbit, so Kepler's equation is solved once for the times asked, and kept while they are asked again"""

  last = None

  def state(self, i, t):
    b = self.bodies[i]
    if not isinstance(b, PairKepler):
      return super().state(i, t)
    t = np.asarray(t, float)
    if self.last is None or self.last[0] is not t:
      m = b.n*(t - b.t0)
      E = m + b.e*np.sin(m)
      for _ in range(8):
        E = E - (E - b.e*np.sin(E) - m)/(1 - b.e*np.cos(E))
      c, s = np.cos(E), np.sin(E)
      q = math.sqrt(1 - b.e**2)
      x = np.stack([b.a*(c - b.e), b.a*q*s], -1)
      rate = b.n/(1 - b.e*c)
      v = np.stack([-b.a*s*rate, b.a*q*c*rate], -1)
      self.last = (t, x, v, -b.GMc*x/(np.sum(x*x, -1)**1.5)[..., None])
    _, x, v, a = self.last
    return b.scale*x, b.scale*v, b.scale*a


def pair(orbit, masses, e=ECC):
  m0, m1 = masses
  M = m0 + m1
  if orbit == 'still':
    return [Body(m0*MS, -D/2, 0.0), Body(m1*MS, D/2, 0.0)]
  if orbit == 'circle':
    W = math.sqrt(G*M*MS/D**3)
    return [Body(m0*MS, -m1/M*D, 0.0, circling=W), Body(m1*MS, m0/M*D, 0.0, circling=W)]
  if orbit == 'ellipse':
    return [PairKepler(m0*MS, M*MS, -m1/M, e), PairKepler(m1*MS, M*MS, m0/M, e)]
  raise ValueError(orbit)


def period(masses):
  return 2*math.pi*math.sqrt(D**3/(G*sum(masses)*MS))


def intake(m):
  """a body's intake per steradian per second, in units where a solar mass alone has density 1 at D"""
  return m*D**1.5*math.sqrt(2*G*MS)


def follow(motion, k, ta, theta, tn, m, h=STEP, r0=R0, stop=STOP):
  """body k's paths arriving at it at the times ta from the directions theta, followed back to the moment tn. returns
  the place x and flow u (in the centre of mass's frame), S, the density rho, whether the path has been through a
  fold (det Y or Y_z through 0), and Y, its rate and Y_z. x, u, S and rho are nan where the path was stopped near
  the other body"""
  ta, theta = np.asarray(ta, float), np.asarray(theta, float)
  d, w, S = se.launch(motion, k, ta, theta, r0)
  n = len(ta)
  GMk = motion.GM[k]
  speed = np.linalg.norm(w, axis=-1)
  dta, dth = 0.03, 1e-5
  wa = (se.launch(motion, k, ta + dta, theta, r0)[1] - se.launch(motion, k, ta - dta, theta, r0)[1])/(2*dta)
  wb = (se.launch(motion, k, ta, theta + dth, r0)[1] - se.launch(motion, k, ta, theta - dth, r0)[1])/(2*dth)
  z, V, A = motion.state(k, ta)
  g = motion.others(k, z + d, ta)[1]
  Y = np.stack([-w, r0*np.stack([-np.sin(theta), np.cos(theta)], -1)], -1)
  Yd = np.stack([wa - (g - (GMk/r0**3)*d - A), wb], -1)
  Yz, Yzd = np.ones(n), -speed/r0
  t = ta.copy()
  alive = np.ones(n, bool)
  folded = np.zeros(n, bool)
  others = [i for i in range(len(motion.bodies)) if i != k]

  def rates(d, w, S, Y, Yd, Yz, Yzd, t):
    z, V, A = motion.state(k, t)
    r2 = np.sum(d*d, -1)
    r = np.sqrt(r2)
    U, g = motion.others(k, z + d, t)
    v = V + w
    H = GMk*(3*d[:, :, None]*d[:, None, :] - r2[:, None, None]*np.eye(2))/(r2*r2*r)[:, None, None]
    Hz = -GMk/(r2*r)
    for i in others:
      e = z + d - motion.state(i, t)[0]
      ei2 = np.sum(e*e, -1)
      ei = np.sqrt(ei2)
      GMi = motion.GM[i]
      H = H + GMi*(3*e[:, :, None]*e[:, None, :] - ei2[:, None, None]*np.eye(2))/(ei2*ei2*ei)[:, None, None]
      Hz = Hz - GMi/(ei2*ei)
    return (w, g - (GMk/(r2*r))[:, None]*d - A, -(np.sum(v*v, -1)/2 + U + GMk/r), Yd, H @ Y, Yzd, Hz*Yz)

  def shape(a, x):
    return a.reshape(a.shape + (1,)*(x.ndim - 1))

  live = t > tn
  while live.any():
    idx = np.where(live)[0]
    st = [d[idx], w[idx], S[idx], Y[idx], Yd[idx], Yz[idx], Yzd[idx]]
    ti = t[idx]
    scale = np.linalg.norm(st[0], axis=-1)/np.maximum(np.linalg.norm(st[1], axis=-1), 1.0)
    z, V, _ = motion.state(k, ti)
    for i in others:
      zo, Vo, _ = motion.state(i, ti)
      far = np.linalg.norm(z + st[0] - zo, axis=-1)
      alive[idx[far < stop]] = False
      scale = np.minimum(scale, far/np.maximum(np.linalg.norm(V + st[1] - Vo, axis=-1), 1.0))
    dt = -np.minimum(h*scale, ti - tn)
    k1 = rates(*st, ti)
    k2 = rates(*[x + shape(dt/2, x)*y for x, y in zip(st, k1)], ti + dt/2)
    k3 = rates(*[x + shape(dt/2, x)*y for x, y in zip(st, k2)], ti + dt/2)
    k4 = rates(*[x + shape(dt, x)*y for x, y in zip(st, k3)], ti + dt)
    new = [x + shape(dt/6, x)*(a + 2*b + 2*c + e) for x, a, b, c, e in zip(st, k1, k2, k3, k4)]
    d[idx], w[idx], S[idx], Y[idx], Yd[idx], Yz[idx], Yzd[idx] = new
    Yn = new[3]
    folded[idx] |= (Yn[:, 0, 0]*Yn[:, 1, 1] - Yn[:, 0, 1]*Yn[:, 1, 0] <= 0) | (new[5] <= 0)
    t[idx] = ti + dt
    live = alive & (t > tn + 1e-9*max(1.0, abs(tn)))
  z, V, _ = motion.state(k, np.full(n, float(tn)))
  det = Y[:, 0, 0]*Y[:, 1, 1] - Y[:, 0, 1]*Y[:, 1, 0]
  out = {'x': z + d, 'u': V + w, 'S': S, 'rho': intake(m)/np.abs(det*r0*Yz), 'folded': folded,
         'Y': Y, 'Yd': Yd, 'Yz': Yz}
  for key in ('x', 'u', 'S', 'rho'):
    out[key] = np.where(alive.reshape((n,) + (1,)*(out[key].ndim - 1)), out[key], np.nan)
  return out


def fallTime(r, GM):
  return (2/3)*r**1.5/math.sqrt(2*GM)


def labels(GMk, GMt, grid=GRID, reach=REACH):
  """the arrival delays (log-spaced) and directions of a family of a body's paths that covers the plane out to about
  reach. the directions are offset by half a cell, so that no curve of the grid lies along the line through the
  bodies held still"""
  taus = np.exp(np.linspace(math.log(fallTime(1.02*R0, GMk)), math.log(1.3*fallTime(reach, GMt)), grid[0]))
  thetas = (np.arange(grid[1]) + 0.5)*2*math.pi/grid[1]
  return taus, thetas


def familyJob(job):
  """for a worker: (orbit, masses, e, k, tn, taus, thetas, h) -> follow's output for those directions"""
  orbit, masses, e, k, tn, taus, thetas, h = job
  motion = PairMotion(pair(orbit, masses, e))
  T, TH = np.meshgrid(taus, thetas)
  return follow(motion, k, tn + T.ravel(), TH.ravel(), tn, masses[k], h)


def family(orbit, k, tn, masses, e=ECC, grid=GRID, h=STEP, pool=None):
  """body k's stream at the moment tn: follow's output on the grid (directions x delays)"""
  motion = PairMotion(pair(orbit, masses, e))
  taus, thetas = labels(motion.GM[k], float(np.sum(motion.GM)), grid)
  parts = np.array_split(thetas, max(1, WORKERS))
  jobs = [(orbit, masses, e, k, tn, taus, p, h) for p in parts if len(p)]
  outs = pool.map(familyJob, jobs) if pool else [familyJob(j) for j in jobs]
  res = {}
  for key in outs[0]:
    res[key] = np.concatenate([o[key] for o in outs]).reshape((len(thetas), len(taus)) + outs[0][key].shape[1:])
  res['taus'], res['thetas'] = taus, thetas
  return res


def gridDensity(fam, m):
  """the density from the family's arrival times and directions: q dt dtheta/(area in the plane x height across it),
  the area by fourth-order differences on the grid (directions periodic), the height R0 Y_z from follow"""
  x, taus, thetas = fam['x'], fam['taus'], fam['thetas']
  lt = np.log(taus)
  dl, dth = lt[1] - lt[0], thetas[1] - thetas[0]
  dxdl = (x[:, :-4] - 8*x[:, 1:-3] + 8*x[:, 3:-1] - x[:, 4:])/(12*dl)
  dxdth = (np.roll(x, 2, 0) - 8*np.roll(x, 1, 0) + 8*np.roll(x, -1, 0) - np.roll(x, -2, 0))[:, 2:-2]/(12*dth)
  dxdt = dxdl/taus[None, 2:-2, None]
  area = np.abs(dxdt[..., 0]*dxdth[..., 1] - dxdt[..., 1]*dxdth[..., 0])
  return intake(m)/(area*R0*np.abs(fam['Yz'][:, 2:-2]))


def corners(a):
  """the four corners of each cell of the grid, in order round it (directions periodic)"""
  return a[:, :-1], a[:, 1:], np.roll(a, -1, 0)[:, 1:], np.roll(a, -1, 0)[:, :-1]


def locate(fam, P):
  """the cells of the family's grid that hold each place P (n x 2): how many of the cells whose paths have not been
  through a fold, the stream proper, and how many of those whose paths all have, the stream's folded sheets; and for
  the places the stream proper holds, the arrival delay and direction there, by the inverse of bilinear interpolation
  in log delay and direction. where it holds a place more than once, two of its sheets overlap without a fold (as on
  the ellipse, where a path that goes the long way round crosses the direct ones), and the cell whose paths arrive
  soonest, the most direct, is taken"""
  x = fam['x']
  lt, th = np.log(fam['taus']), fam['thetas']
  A, B, C, Dq = corners(x)
  fin = np.isfinite(x[..., 0])
  proper = np.all([a & ~b for a, b in zip(corners(fin), corners(fam['folded']))], 0)
  sheets = np.all([a & b for a, b in zip(corners(fin), corners(fam['folded']))], 0)

  def cross(u, v):
    return u[..., 0]*v[..., 1] - u[..., 1]*v[..., 0]

  count, other = np.zeros(len(P), int), np.zeros(len(P), int)
  tau, theta = np.full(len(P), np.nan), np.full(len(P), np.nan)
  for n, p in enumerate(P):
    c = [cross(B - A, p - A), cross(C - B, p - B), cross(Dq - C, p - C), cross(A - Dq, p - Dq)]
    inside = ((c[0] > 0) & (c[1] > 0) & (c[2] > 0) & (c[3] > 0)) | ((c[0] < 0) & (c[1] < 0) & (c[2] < 0) & (c[3] < 0))
    other[n] = np.sum(inside & sheets)
    js, iz = np.where(inside & proper)
    count[n] = len(js)
    if len(js) == 0:
      continue
    first = np.argmin(iz)                                #the cell whose paths arrive soonest
    j, i = js[first], iz[first]
    a = b = 0.5
    for _ in range(30):
      q = (1 - a)*(1 - b)*A[j, i] + a*(1 - b)*B[j, i] + a*b*C[j, i] + (1 - a)*b*Dq[j, i]
      J = np.stack([(1 - b)*(B[j, i] - A[j, i]) + b*(C[j, i] - Dq[j, i]),
                    (1 - a)*(Dq[j, i] - A[j, i]) + a*(C[j, i] - B[j, i])], -1)
      da, db = np.linalg.solve(J, p - q)
      a, b = a + da, b + db
    tau[n] = math.exp(lt[i] + a*(lt[i + 1] - lt[i]))
    theta[n] = th[j] + b*(th[1] - th[0])
  return count, tau, theta, other


def cells(fam, P):
  """every cell of the family's grid that holds each place P, whose paths either all have or all have not been
  through a fold: for each, the place's index, the arrival delay and direction there and whether the paths are
  folded; and, for each place, whether a cell across a fold (some corners folded, some not) holds it, so that the
  cells found may not be all of the sheets there"""
  x = fam['x']
  lt, th = np.log(fam['taus']), fam['thetas']
  A, B, C, Dq = corners(x)
  fin = np.all(corners(np.isfinite(x[..., 0])), 0)
  fo = corners(fam['folded'])
  proper = fin & ~np.any(fo, 0)
  sheets = fin & np.all(fo, 0)
  mixed = fin & ~proper & ~sheets

  def cross(u, v):
    return u[..., 0]*v[..., 1] - u[..., 1]*v[..., 0]

  idx, tau, theta, kind = [], [], [], []
  near = np.zeros(len(P), bool)
  for n, p in enumerate(P):
    c = [cross(B - A, p - A), cross(C - B, p - B), cross(Dq - C, p - C), cross(A - Dq, p - Dq)]
    inside = ((c[0] > 0) & (c[1] > 0) & (c[2] > 0) & (c[3] > 0)) | ((c[0] < 0) & (c[1] < 0) & (c[2] < 0) & (c[3] < 0))
    near[n] = np.any(inside & mixed)
    for j, i in zip(*np.where(inside & (proper | sheets))):
      a = b = 0.5
      for _ in range(30):
        q = (1 - a)*(1 - b)*A[j, i] + a*(1 - b)*B[j, i] + a*b*C[j, i] + (1 - a)*b*Dq[j, i]
        J = np.stack([(1 - b)*(B[j, i] - A[j, i]) + b*(C[j, i] - Dq[j, i]),
                      (1 - a)*(Dq[j, i] - A[j, i]) + a*(C[j, i] - B[j, i])], -1)
        da, db = np.linalg.solve(J, p - q)
        a, b = a + da, b + db
      idx.append(n)
      tau.append(math.exp(lt[i] + a*(lt[i + 1] - lt[i])))
      theta.append(th[j] + b*(th[1] - th[0]))
      kind.append(bool(sheets[j, i]))
  return np.array(idx, int), np.array(tau), np.array(theta), np.array(kind, bool), near


def inverse(Y):
  """the inverses of 2 x 2 matrices, nan where one has none"""
  det = Y[:, 0, 0]*Y[:, 1, 1] - Y[:, 0, 1]*Y[:, 1, 0]
  det = np.where(det == 0, np.nan, det)
  return np.stack([np.stack([Y[:, 1, 1], -Y[:, 0, 1]], -1), np.stack([-Y[:, 1, 0], Y[:, 0, 0]], -1)], -2)/det[:, None, None]


def shootJob(job):
  """for a worker: (orbit, masses, e, k, tn, P, tau, theta, h) -> follow's output for the paths through the places P,
  found by Newton's method from the delays tau and directions theta, with the miss and the flow's gradient"""
  orbit, masses, e, k, tn, P, tau, theta, h = job[:9]
  want = job[9] if len(job) > 9 else np.zeros(len(P), bool)          #whether each path wanted has been through a fold
  motion = PairMotion(pair(orbit, masses, e))
  ok = np.isfinite(tau)
  tau, theta = np.where(ok, tau, 1.0), np.where(ok, theta, 0.0)
  for step in range(NEWTON + 1):
    out = follow(motion, k, tn + tau, theta, tn, masses[k], h)
    miss = P - out['x']
    if step < NEWTON:
      move = np.nan_to_num((inverse(out['Y']) @ miss[..., None])[..., 0])
      tau = np.maximum(tau + move[:, 0], 0.5*tau)
      theta = theta + move[:, 1]
  ok &= out['folded'] == want
  out['miss'] = np.where(ok, np.linalg.norm(miss, axis=-1), np.nan)
  out['G'] = out['Yd'] @ inverse(out['Y'])
  out['tau'], out['theta'] = tau, theta
  for key in ('x', 'u', 'S', 'rho'):
    out[key] = np.where(ok.reshape((len(ok),) + (1,)*(out[key].ndim - 1)), out[key], np.nan)
  return out


def streams(orbit, masses, e, tn, P, pool, h=STEP, start=None):
  """both streams at the places P at the moment tn: for each, follow's output for the most direct path of its stream
  proper through each place (nan where none of its cells holds it), with the number of cells. start gives the cell
  counts, delays and directions to start from, in place of a family's"""
  if start is None:
    start = [locate(family(orbit, k, tn, masses, e, h=h, pool=pool), P) for k in (0, 1)]
  jobs = [(orbit, masses, e, k, tn, P, start[k][1], start[k][2], h) for k in (0, 1)]
  outs = pool.map(shootJob, jobs) if pool else [shootJob(j) for j in jobs]
  for k in (0, 1):
    outs[k]['count'], outs[k]['other'] = start[k][0], start[k][3]
  return outs


def frame(motion, t):
  """the bodies' places, the unit vector from body 0 to body 1 at t, and the one across it"""
  x0, x1 = motion.state(0, np.array([t]))[0][0], motion.state(1, np.array([t]))[0][0]
  e = (x1 - x0)/np.linalg.norm(x1 - x0)
  return x0, x1, e, np.array([-e[1], e[0]])


def potential(motion, P, t):
  """Phi (positive) of both bodies at the places P"""
  return motion.others(-1, P, np.full(len(P), float(t)))[0]


def equal(s, rho0, rho1):
  """the places along a line where rho_0 = rho_1: where log(rho_0/rho_1) changes sign, by the cubic through the four
  places nearest"""
  f = np.log(rho0/rho1)
  ok = np.isfinite(f)
  s, f = s[ok], f[ok]
  roots = []
  for j in np.where(np.sign(f[:-1]) != np.sign(f[1:]))[0]:
    h = s[j + 1] - s[j]
    q = -f[j]/(f[j + 1] - f[j])
    i = min(max(j - 1, 0), len(s) - 4)
    if i >= 0:
      r = np.roots(np.polyfit((s[i:i + 4] - s[j])/h, f[i:i + 4], 3))
      r = r[np.abs(r.imag) < 1e-12].real
      r = r[(r > -0.01) & (r < 1.01)]
      q = r[np.argmin(np.abs(r - q))] if len(r) else q
    roots.append(s[j] + q*h)
  return roots


ALONG = np.round(np.arange(-1.5, 1.5001, 0.1), 3)
FINE = np.linspace(-0.08, 0.08, 33)


def moment(orbit, masses, e, t, pool, h=STEP, start=None):
  """both streams at the moment t on the line through the bodies and the line across it at the centre of mass, and
  finely about where the pulls cancel. returns the places, the streams there and where the densities are equal"""
  motion = PairMotion(pair(orbit, masses, e))
  x0, x1, ex, ey = frame(motion, t)
  sep = np.linalg.norm(x1 - x0)
  cm = (masses[0]*x0 + masses[1]*x1)/sum(masses)
  cancel = (x0 + sep/(1 + math.sqrt(masses[1]/masses[0]))*ex - cm) @ ex
  s = np.concatenate([ALONG*D, ALONG*D, cancel + FINE*D])
  P = np.concatenate([cm + np.outer(ALONG*D, ex), cm + np.outer(ALONG*D, ey), cm + np.outer(cancel + FINE*D, ex)])
  outs = streams(orbit, masses, e, t, P, pool, h, start=start)
  n = len(ALONG)
  fine = slice(2*n, None)
  eq = equal(s[fine], outs[0]['rho'][fine], outs[1]['rho'][fine])
  return {'t': t, 'sep': sep, 'cm': cm, 'ex': ex, 'ey': ey, 'cancel': cancel, 's': s, 'P': P, 'outs': outs, 'n': n,
          'equal': eq, 'phi': potential(motion, P, t),
          'start': [(o['count'], o['tau'], o['theta'], o['other']) for o in outs]}


def at(m, s0):
  """both streams at the place s0 along the line through the bodies, by cubic interpolation of the four fine places
  nearest it where both are given"""
  fine = np.arange(2*m['n'], len(m['s']))
  fine = fine[np.isfinite(m['outs'][0]['S'][fine]) & np.isfinite(m['outs'][1]['S'][fine])]
  near = np.sort(fine[np.argsort(np.abs(m['s'][fine] - s0))[:4]])
  s = m['s'][near]
  w = np.ones(4)
  for a in range(4):
    for b in range(4):
      if a != b:
        w[a] *= (s0 - s[b])/(s[a] - s[b])
  return [{key: np.tensordot(w, o[key][near], 1) for key in ('S', 'rho', 'u')} for o in m['outs']]


def table(m, lines, title, part):
  """the two streams along one of the lines: S (1e12 m^2/s), the density, the difference of the S's, how deep the
  fringes are, and |u_0 - u_1|, with the number of cells of each family that hold the place: of the stream proper,
  and of its folded sheets"""
  n = m['n']
  o0, o1 = m['outs']
  lines.append(title)
  lines.append('      s (D)  cells      S_0        S_1        S_0 - S_1    rho_0       rho_1       depth   |u_0 - u_1|')
  for j in range(part*n, (part + 1)*n):
    c = '%d+%d/%d+%d' % (o0['count'][j], o0['other'][j], o1['count'][j], o1['other'][j])
    if not (np.isfinite(o0['S'][j]) and np.isfinite(o1['S'][j])):
      why = 'at a body, or on a fold'
      lines.append('     %+.2f   %-9s  (%s)' % (m['s'][j]/D, c, why))
      continue
    r0, r1 = o0['rho'][j], o1['rho'][j]
    lines.append('     %+.2f   %-9s  %9.5f  %9.5f  %+11.6f  %10.4e  %10.4e  %.4f  %7.1f km/s'
                 % (m['s'][j]/D, c, o0['S'][j]/1e12, o1['S'][j]/1e12, (o0['S'][j] - o1['S'][j])/1e12, r0, r1,
                    2*math.sqrt(r0*r1)/(r0 + r1), np.linalg.norm(o0['u'][j] - o1['u'][j])/1e3))


def health(m, W=0.0):
  """how well the streams at the places keep Hamilton and Jacobi's equation in the frame turning at W, relative to
  Phi; how far the paths found miss their places (m); and how far the flow's gradient is from symmetric"""
  hj, miss, skew = 0.0, 0.0, 0.0
  for o in m['outs']:
    u, P = o['u'], m['P']
    ok = np.isfinite(o['S'])
    f = (np.sum(u*u, -1)/2 - m['phi'] - W*(P[:, 0]*u[:, 1] - P[:, 1]*u[:, 0]))/m['phi']
    hj = max(hj, np.max(np.abs(f[ok])))
    miss = max(miss, np.nanmax(o['miss']))
    skew = max(skew, np.max(np.abs(o['G'][ok, 0, 1] - o['G'][ok, 1, 0])/np.linalg.norm(o['G'][ok], axis=(1, 2))))
  return hj, miss, skew


def steady(a, b):
  """the largest changes of each stream's S (m^2/s) and log density between two moments at the same places relative
  to the bodies"""
  dS, dr = [], []
  for oa, ob in zip(a['outs'], b['outs']):
    ok = np.isfinite(oa['S']) & np.isfinite(ob['S'])
    dS.append(np.max(np.abs(oa['S'][ok] - ob['S'][ok])))
    dr.append(np.max(np.abs(np.log(oa['rho'][ok]/ob['rho'][ok]))))
  return dS, dr


def halved(orbit, masses, e, m, pool):
  """the moment again at half the step, from the paths already found. returns the largest changes in S (m^2/s), log
  density, and where the densities are equal (m)"""
  h = moment(orbit, masses, e, m['t'], pool, STEP/2, start=m['start'])
  dS, dr = steady(m, h)
  de = max([abs(a - b) for a, b in zip(m['equal'], h['equal'])] or [0.0])
  return max(dS), max(dr), de


def moved(m, rest):
  """how far the fringes stand, along u_0 - u_1, from where they would be with the bodies held still the same distance
  apart: (S_0 - S_1, less its value for the bodies held still where the pulls cancel)/|u_0 - u_1|, whatever kappa is,
  where the pulls cancel and where the densities are equal. the bodies held still are D apart, and their S's scale as
  the square root of the distance; held still, the densities are equal where the pulls cancel"""
  j = 2*m['n'] + len(FINE)//2
  still = (rest['outs'][0]['S'][j] - rest['outs'][1]['S'][j])*math.sqrt(m['sep']/rest['sep'])
  res = [(m['outs'][0]['S'][j] - m['outs'][1]['S'][j] - still)/np.linalg.norm(m['outs'][0]['u'][j] - m['outs'][1]['u'][j])]
  for q in m['equal'][:1] or [np.nan]:
    a, b = at(m, q) if np.isfinite(q) else ({'S': np.nan, 'u': np.full(2, np.nan)},)*2
    res.append((a['S'] - b['S'] - still)/np.linalg.norm(a['u'] - b['u']))
  return res


def describe(m, lines):
  eq = ', '.join('%+.5f D' % (q/D) for q in m['equal']) or 'nowhere in the fine places'
  lines.append('    the pulls cancel %+.5f D from the centre of mass, along the line from body 0 to body 1; the '
               'densities are equal at %s' % (m['cancel']/D, eq))
  for q in m['equal']:
    a, b = at(m, q)
    du = a['u'] - b['u']
    lean = math.degrees(math.atan2(du @ m['ey'], -(du @ m['ex'])))
    lines.append('    there S_0 - S_1 = %+.6e m^2/s, the density is %.5e, and u_0 - u_1 is %.1f km/s, so the fringes lean '
                 '%+.2f degrees (anticlockwise) from square to the line through the bodies'
                 % (a['S'] - b['S'], a['rho'], np.linalg.norm(du)/1e3, lean))


def checkPart(pool, lines):
  _a, sys.argv = sys.argv, sys.argv[:1]
  import flow_superposition as fs
  sys.argv = _a
  lines.append('the method, with the bodies held still')
  for masses in PAIRS:
    t0 = time.time()
    m = moment('still', masses, ECC, 0.0, pool)
    flow = fs.pair(masses)
    field = flow.calc.rayField()
    lines.append('  masses %g and %g, at places on the line across against studies/flow_superposition.py, whose S for '
                 'body 1 has a constant added to make the two S\'s equal where the pulls cancel:' % masses)
    lines.append('      place (D)        stream  S here - there (m^2/s)   density here/there - 1   flow here - there')
    n = m['n']
    for j in range(n, 2*n, 2):
      p = m['P'][j]
      if abs(p[1]) < 1e-6*D or min(m['outs'][0]['count'][j], m['outs'][1]['count'][j]) != 1:
        continue
      for k in (0, 1):
        o = m['outs'][k]
        S = field.action(np.array([p[0], abs(p[1])]), k)
        rho = fs.density(flow, p[0], abs(p[1]), k, fs.FINE[1], fs.FINE[2])
        u = flow.plane(p[0], abs(p[1]), k)*np.array([1, np.sign(p[1])])
        lines.append('      %+.2f %+.2f      %d       %+.6e            %+.2e                %.2e m/s'
                     % (p[0]/D, p[1]/D, k, o['S'][j] - S, o['rho'][j]/rho - 1, np.linalg.norm(o['u'][j] - u)))
    table(m, lines, '  along the line through the bodies:', 0)
    hj, miss, skew = health(m)
    lines.append('    Hamilton and Jacobi, |u|^2/2 - Phi, within %.1e of Phi; the paths miss their places by at most '
                 '%.1e m; the flow\'s gradient symmetric to %.1e' % (hj, miss, skew))
    describe(m, lines)
    for k in (0, 1):
      fam = family('still', k, 0.0, masses, pool=pool)
      r = gridDensity(fam, masses[k])/fam['rho'][:, 2:-2] - 1
      un = ~fam['folded']
      same = un[:, :-4] & un[:, 1:-3] & un[:, 2:-2] & un[:, 3:-1] & un[:, 4:]
      same &= (np.roll(un, 2, 0) & np.roll(un, 1, 0) & np.roll(un, -1, 0) & np.roll(un, -2, 0))[:, 2:-2]
      same &= np.isfinite(r)
      a = np.abs(r[same])
      lines.append('    stream %d: the density from the family\'s grid against the density followed: within %.1e at '
                   'half the places, %.1e at 99 in 100, on %d places of the stream proper'
                   % (k, np.median(a), np.percentile(a, 99), a.size))
    dS, dr, de = halved('still', masses, ECC, m, pool)
    lines.append('    at half the step: S moves by at most %.1e m^2/s, the density by %.1e, where they are equal by %.1e m'
                 % (dS, dr, de))
    lines.append('    (%.0f s)' % (time.time() - t0))
  lines.append('')


def circlePart(pool, lines):
  lines.append('the bodies on circles')
  for masses in PAIRS:
    t0 = time.time()
    W = 2*math.pi/period(masses)
    rest = moment('still', masses, ECC, 0.0, pool)
    a = moment('circle', masses, ECC, 0.0, pool)
    b = moment('circle', masses, ECC, period(masses)/8, pool)
    lines.append('  masses %g and %g, the orbit %.0f s round' % (masses + (period(masses),)))
    table(a, lines, '  at t = 0, along the line through the bodies:', 0)
    table(a, lines, '  across it, at the centre of mass (s along the line turned a quarter anticlockwise):', 1)
    describe(a, lines)
    lines.append('    the fringes where the pulls cancel stand %+.4e m along u_0 - u_1 from where they would be with the '
                 'bodies held still D apart, and those where the densities are equal %+.4e m' % tuple(moved(a, rest)))
    hj, miss, skew = health(a, W)
    lines.append('    Hamilton and Jacobi in the turning frame within %.1e of Phi; the paths miss by at most %.1e m; '
                 'the flow\'s gradient symmetric to %.1e' % (hj, miss, skew))
    dS, dr = steady(a, b)
    lines.append('    an eighth of a turn later, at the same places relative to the bodies: S moves by at most %.1e and '
                 '%.1e m^2/s, the density by %.1e and %.1e; where they are equal moves by %.1e m'
                 % (dS[0], dS[1], dr[0], dr[1], max([abs(p - q) for p, q in zip(a['equal'], b['equal'])] or [0.0])))
    dS, dr, de = halved('circle', masses, ECC, a, pool)
    lines.append('    at half the step: S moves by at most %.1e m^2/s, the density by %.1e, where they are equal by %.1e m'
                 % (dS, dr, de))
    lines.append('    (%.0f s)' % (time.time() - t0))
  lines.append('')


def ellipsePart(pool, lines):
  lines.append('the bodies on ellipses, eccentricity %g' % ECC)
  nan = {'S': np.nan, 'rho': np.nan, 'u': np.full(2, np.nan)}
  for masses in PAIRS:
    t0 = time.time()
    T = period(masses)
    lines.append('  masses %g and %g, the orbit %.0f s round' % (masses + (T,)))
    lines.append('      t (orbit)  apart (D)  pulls cancel (D)  densities equal (D)  less (m)     S_0 - S_1 there'
                 '    rho there    |u_0 - u_1|   lean (deg)  moved (m)   there (m)   miss (m)')
    rest = moment('still', masses, ECC, 0.0, pool)
    ms = []
    worst = [0.0, 0.0, 0.0]
    for j in range(MOMENTS + 1):
      m = moment('ellipse', masses, ECC, j*T/MOMENTS, pool)
      ms.append(m)
      hj, miss, skew = health(m)
      for q in m['equal'][:1] or [np.nan]:
        a, b = at(m, q) if np.isfinite(q) else (nan, nan)
        du = a['u'] - b['u']
        lean = math.degrees(math.atan2(du @ m['ey'], -(du @ m['ex'])))
        lines.append('      %.4f     %.4f     %+.5f          %+.5f            %+.3e   %+.6e   %.5e   %7.1f km/s  %+6.2f    %+.3e  %+.3e  %.0e'
                     % ((j/MOMENTS, m['sep']/D, m['cancel']/D, q/D, q - m['cancel'], a['S'] - b['S'], a['rho'],
                         np.linalg.norm(du)/1e3, lean) + tuple(moved(m, rest)) + (miss,)))
      if len(m['equal']) > 1:
        lines.append('        (and the densities are also equal at %s)' % ', '.join('%+.5f D' % (q/D) for q in m['equal'][1:]))
      if j in (0, MOMENTS//4):
        dS, dr, de = halved('ellipse', masses, ECC, m, pool)
        worst = [max(worst[0], dS), max(worst[1], dr), max(worst[2], de)]
    table(ms[0], lines, '  at periastron, along the line through the bodies:', 0)
    table(ms[MOMENTS//2], lines, '  at apastron, along the line through the bodies:', 0)
    dS, dr = steady(ms[0], ms[-1])
    lines.append('    a whole orbit later, at the same places: S moves by at most %.1e and %.1e m^2/s, the density by %.1e '
                 'and %.1e' % (dS[0], dS[1], dr[0], dr[1]))
    lines.append('    (lean: how far the fringes where the densities are equal lean from square to the line through the '
                 'bodies, anticlockwise. moved: how far the fringes where the pulls cancel stand, along u_0 - u_1, from '
                 'where they would be with the bodies held still the same distance apart: (S_0 - S_1 there, less its '
                 'value for the bodies held still)/|u_0 - u_1|, whatever kappa is. there: the same, where the densities '
                 'are equal, against the bodies held still where the pulls cancel)')
    lines.append('    at half the step, at periastron and a quarter orbit on: S moves by at most %.1e m^2/s, the density '
                 'by %.1e, where they are equal by %.1e m' % tuple(worst))
    lines.append('    (%.0f s)' % (time.time() - t0))
  lines.append('')


def currents(orbit, masses, e, t, P, pool, h=STEP):
  """each stream's current at the places P, rho u added over its stream proper, and over all its sheets; and, for
  each sum, where it may be incomplete: for the stream proper, where it is not found; for every sheet, where a cell
  across a fold holds the place, or the path of a sheet that a cell shows is not found to within 10 m. the folded
  sheets are found only where the family's grid resolves them. on circles and on the ellipse, neighbouring paths that
  arrive late, after a loop round the other body, land far apart, and a cell of them can hold a place it has no path
  through"""
  res = []
  for k in (0, 1):
    idx, tau, theta, kind, near = cells(family(orbit, k, t, masses, e, h=h, pool=pool), P)
    parts = [q for q in np.array_split(np.arange(len(idx)), max(1, WORKERS)) if len(q)]
    jobs = [(orbit, masses, e, k, t, P[idx[q]], tau[q], theta[q], h, kind[q]) for q in parts]
    outs = pool.map(shootJob, jobs) if pool else [shootJob(jb) for jb in jobs]
    rho = np.concatenate([o['rho'] for o in outs])
    u = np.concatenate([o['u'] for o in outs])
    found = np.isfinite(rho) & (np.concatenate([o['miss'] for o in outs]) < 10.0)
    every, proper = np.zeros((len(P), 2)), np.zeros((len(P), 2))
    np.add.at(every, idx[found], rho[found, None]*u[found])
    np.add.at(proper, idx[found & ~kind], rho[found & ~kind, None]*u[found & ~kind])
    n = len(P)
    dens = {'every': np.zeros(n), 'proper': np.zeros(n)}
    np.add.at(dens['every'], idx[found], rho[found])
    np.add.at(dens['proper'], idx[found & ~kind], rho[found & ~kind])
    sheets = {'every': np.bincount(idx, minlength=n), 'proper': np.bincount(idx[~kind], minlength=n)}
    bad = {'proper': (np.bincount(idx[found & ~kind], minlength=n) != sheets['proper']) | (sheets['proper'] == 0),
           'every': near | (np.bincount(idx[found], minlength=n) != sheets['every']) | (sheets['proper'] == 0)}
    res.append({'every': every, 'proper': proper, 'bad': bad, 'sheets': sheets, 'rho': dens})
  return res


def netFlow(orbit, masses, e, t, pool, h=STEP, spacing=0.25, reach=1.5, near=0.1, delta=1e-3):
  """the net flow of space at the moment t: the streams' combined current, j = rho_0 u_0 + rho_1 u_1, at the places of
  a square grid round the bodies (spacing D apart, out to reach D from the centre of mass along the line through the
  bodies and across it, and near D or more from each body), against Newton's pull scaled to the same sources, so that
  for one body alone j is exactly c g, c = D^1.5 sqrt(2/(G MS)). j is added over the streams proper, as the waves and
  docs/rabbit-holes/waves-streams.md take them, and again over every sheet of each stream, for the folded sheets carry
  space too. returns, for each sum, the places where it is complete (currents), and the angle of j from g (degrees),
  |j|/|c g|, and the swirl, |curl j| over the size of j's gradient, from centred differences delta D across each
  place; and the same for j less the current each stream carries along with its body, rho_k V_k. for one body alone
  that is exactly c g, moving or not"""
  motion = PairMotion(pair(orbit, masses, e))
  x0, x1, ex, ey = frame(motion, t)
  cm = (masses[0]*x0 + masses[1]*x1)/sum(masses)
  a = np.arange(-reach, reach + 1e-9, spacing)*D
  A, B = [v.ravel() for v in np.meshgrid(a, a)]
  C = cm + A[:, None]*ex + B[:, None]*ey
  keep = (np.linalg.norm(C - x0, axis=-1) > near*D) & (np.linalg.norm(C - x1, axis=-1) > near*D)
  A, B, C = A[keep], B[keep], C[keep]
  offs = np.array([[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]])*delta*D
  P = (C[:, None, :] + offs[None, :, :1]*ex + offs[None, :, 1:]*ey).reshape(-1, 2)
  cur = currents(orbit, masses, e, t, P, pool, h)
  g = motion.others(-1, C, np.full(len(C), float(t)))[1]
  cg = D**1.5*math.sqrt(2/(G*MS))*g
  strong = np.linalg.norm(cg, axis=-1) > 1e-3*np.median(np.linalg.norm(cg, axis=-1))
  res = {'a': A/D, 'b': B/D, 'sep': np.linalg.norm(x1 - x0), 'moving': orbit != 'still'}
  V = [motion.state(k, np.array([float(t)]))[1][0] for k in (0, 1)]

  def compare(j):
    jc = j[:, 0]
    da = (j[:, 1] - j[:, 2])/(2*delta*D)
    db = (j[:, 3] - j[:, 4])/(2*delta*D)
    return {'angle': np.degrees(np.arctan2(jc[:, 0]*cg[:, 1] - jc[:, 1]*cg[:, 0], np.sum(jc*cg, -1))),
            'size': np.linalg.norm(jc, axis=-1)/np.linalg.norm(cg, axis=-1),
            'swirl': np.abs(da @ ey - db @ ex)/np.sqrt(np.sum(da*da, -1) + np.sum(db*db, -1))}

  for key in ('proper', 'every'):
    bad = (cur[0]['bad'][key] | cur[1]['bad'][key]).reshape(len(C), 5).any(1)
    same = np.all([(c['sheets'][key].reshape(len(C), 5) == c['sheets'][key].reshape(len(C), 5)[:, :1]).all(1)
                   for c in cur], 0)
    folded = (cur[0]['sheets']['every'] + cur[1]['sheets']['every']).reshape(len(C), 5)[:, 0] > 2
    j = cur[0][key] + cur[1][key]
    carried = cur[0]['rho'][key][:, None]*V[0] + cur[1]['rho'][key][:, None]*V[1]
    res[key] = dict(compare(j.reshape(len(C), 5, 2)), ok=~bad & same & strong, folded=folded,
                    relative=compare((j - carried).reshape(len(C), 5, 2)))
  return res


def netLines(name, r, lines):
  lines.append('    %s (the bodies %.4f D apart):' % (name, r['sep']/D))
  for key, what in (('proper', 'the streams proper'), ('every', 'every sheet, the folded ones too')):
    ok = r[key]['ok']
    if not ok.any():
      lines.append('      %s: at no place of %d' % (what, len(ok)))
      continue
    near = ok & (np.hypot(r['a'], r['b']) < 1.0)
    lines.append('      %s, at %d places of %d (a folded sheet passes %d of them):'
                 % (what, ok.sum(), len(ok), (ok & r[key]['folded']).sum()))
    for v, how in ((r[key], 'as it is'), (r[key]['relative'], 'less the current each stream carries along with its '
                                                               'body, rho_k V_k'))[:2 if r['moving'] else 1]:
      ang, size, sw = np.abs(v['angle'][ok]), v['size'][ok], v['swirl'][ok]
      inner = ('within 1 D of the centre of mass, angle within %.2f and size %.4f to %.4f'
               % (np.abs(v['angle'][near]).max(), v['size'][near].min(), v['size'][near].max()) if near.any()
               else 'no place within 1 D of the centre of mass')
      lines.append('        %s: angle from the pull half within %.2f degrees, all within %.2f; size over the pull\'s '
                   '%.4f to %.4f; swirl half within %.4f, all within %.4f (%s)'
                   % (how, np.median(ang), ang.max(), size.min(), size.max(), np.median(sw), sw.max(), inner))
  v = r['proper']
  across = v['ok'] & (np.abs(r['a']) < 1e-9)
  if across.any():
    lines.append('      along the line across, at the centre of mass (the streams proper: angle, size): ' + ', '.join(
      '%+.2f D: %+.2f deg, %.3f' % (b, an, sz) for b, an, sz in zip(r['b'][across], v['angle'][across],
                                                                    v['size'][across])))


def netPart(pool, lines):
  lines.append('the net flow of space: the streams\' combined current, rho_0 u_0 + rho_1 u_1, added over the streams '
               'proper, as the waves take them, and over every sheet of each stream where the family\'s grid resolves '
               'the folded ones, against Newton\'s pull scaled so that the two are the same for one body alone. places on a square grid 0.25 D apart, out to 1.5 D from the centre of mass '
               'and 0.1 D or more from each body. the angle is anticlockwise from the pull to the current, and the '
               'swirl is |curl j| over the size of j\'s gradient (0 for no swirl)')
  for masses in PAIRS:
    t0 = time.time()
    lines.append('  masses %g and %g:' % masses)
    T = period(masses)
    for name, orbit, t in (('held still', 'still', 0.0), ('on circles', 'circle', 0.0),
                           ('on the ellipse, at periastron', 'ellipse', 0.0),
                           ('on the ellipse, a quarter orbit on', 'ellipse', T/4),
                           ('on the ellipse, at apastron', 'ellipse', T/2)):
      netLines(name, netFlow(orbit, masses, ECC, t, pool), lines)
    lines.append('    (%.0f s)' % (time.time() - t0))
  lines.append('')


def main():
  from engine.logger import LOG_DIR
  folder = os.environ.get('WAVES_FOLDER') or os.path.join(LOG_DIR, 'streamsWaves', 'streamsWaves_'
                                                          + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  start = time.time()
  lines = ['streams_waves: each stream as a wave, for bodies that move (stage 4 of notes/moving-streams-design.md)',
           'D = %.0f m, paths from R0 = %.0f m, stopped within %.0f m of the other body; RK4, step %g of the time to '
           'the nearest body (and %g to check); families %d x %d (arrival times x directions); %d Newton steps'
           % (D, R0, STOP, STEP, STEP/2, GRID[0], GRID[1], NEWTON),
           'S in 1e12 m^2/s in the tables; a density of 1 is a solar mass alone at D; s along each line from the '
           'centre of mass, in D; cells: how many cells of each family hold the place, of the stream proper + of its '
           'folded sheets, for body 0\'s stream / body 1\'s (where the stream proper holds it more than once, the '
           'most direct is shown)', '']
  shown = 0
  with Pool(WORKERS) as pool:
    for name, part in (('check', checkPart), ('circle', circlePart), ('ellipse', ellipsePart), ('net', netPart)):
      if name in ONLY:
        part(pool, lines)
        print('\n'.join(lines[shown:]), flush=True)
        shown = len(lines)
        with open(os.path.join(folder, 'summary.log'), 'w') as f:
          f.write('\n'.join(lines) + '\n')
  lines.append('%.0f s in all, on %d processes' % (time.time() - start, WORKERS))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('wrote', os.path.join(folder, 'summary.log'))


if __name__ == '__main__':
  main()
