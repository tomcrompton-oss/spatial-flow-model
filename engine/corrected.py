"""
model 2.3: the potential flow for bodies at rest, corrected so that clocks moving with space keep the time to the
first order beyond Newton (docs/part2/corrected-flow.md)

general relativity's first post-Newtonian metric for bodies held at rest is -c^2 A dt^2 + B dx^2, with
A = 1 - 2U + 2U^2 - 2 psi/c^4 and B = 1 + 2U (U = Phi/c^2; psi = -sum_i (GM_i/r_i) sum_others GM_j/r_ij, each body's
potential lessened by the others' at it: engine/metric.py PostNewtonian). in a time T = t + W/c^2 its clocks are
slowed only by their speed (lapse 1) exactly when |grad W|^2 = c^2 B (1 - A)/A = 2 Phi + (6 Phi^2 + 2 psi)/c^2, and it
is then a flow -grad W/B through a space B delta - A grad W grad W/c^2. so W = S + chi/c^2, with S the potential flow's
own (|grad S|^2 = 2 Phi) and chi its correction, which obeys u . grad chi = -(3 Phi^2 + psi) along the flow u = -grad S

chi is counted from each stream's own body, as S is (counted from far away it is singular all along the line between
the bodies). round one body alone it is -3 sqrt(2) (GM)^(3/2)/sqrt(r), which is kept as a formula. the rest is found
by following flow lines down to the body (trace) and kept, for each body's stream, on two grids even in ln r and in
angle: one centred on the stream's own body, and one centred on the other body, used close to that body, where the
first grid is too coarse. each is read off by cubic (Catmull-Rom) interpolation (Patch)

  chis = correction(bodies, inner=(r0, r1), outer=r, cache=folder)     #once, in the main process: it uses a Pool
  calc = MetricCalculator(CorrectedFlow(SpecialFlowCalculator(bodies, 2), chis))

with a cache folder the tables are worked out once and read back after, so worker processes can call correction too.
for two bodies (and for one, where the formula is all of it). each stream's table is good in its own body's region,
and up to the other body's surroundings; not on the stream's tail, behind the other body
"""
import hashlib
import math
import os
from multiprocessing import Pool
import numpy as np
from engine.flow import Body
from engine.metric import FlowSpacetime, potential
from engine.two_centre import TwoCentreField
from engine.constants import C

SHARE = 0.02      #each step back along a flow line, as a share of the distance to the nearer body
SWITCH = 0.25     #a stream's grid round the other body is used within this share of the bodies' distance of it
CLOSE = 0.03      #and its own grid has no value closer to the other body than this share


def psi(bodies, x):
  """psi at x for bodies held at rest: each body's potential times the others' potential at it, with a minus"""
  total = 0.0
  for a, b in enumerate(bodies):
    r = math.hypot(x[0] - b.pos[0], x[1] - b.pos[1])
    total -= b.GM/r*sum(o.GM/math.hypot(b.pos[0] - o.pos[0], b.pos[1] - o.pos[1]) for k, o in enumerate(bodies) if k != a)
  return total


def trace(job):
  """chi of body i's stream at a point, less what body i alone would give, for a worker. job is (the two bodies as
  (mass, x, y), i, the point, the step's share, how close to the body the line is followed).
  3 Phi^2 + psi, less the rate at which the lone body's part changes, added up over time down the flow line from the
  point to body i, by the midpoint rule"""
  specs, i, point, share, end = job
  pair = [Body(m, x, y) for m, x, y in specs]
  try:
    source = TwoCentreField(pair).sources[i]
    GM = [b.GM for b in pair]
    where = [np.array(b.pos, dtype=float) for b in pair]
    apart = float(np.linalg.norm(where[1] - where[0]))
    U = lambda p: sum(g/math.hypot(p[0] - w[0], p[1] - w[1]) for g, w in zip(GM, where))
    cross = lambda p: -sum(GM[a]/math.hypot(p[0] - where[a][0], p[1] - where[a][1])*GM[1 - a]/apart for a in (0, 1))

    def rate(p, u):
      #the lone body's part changes along this flow line at the rate u . grad of it, which is not -3 Phi_i^2: the
      #flow is not the lone body's
      d = p - where[i]
      Up = U(p)
      return 3*Up*Up + cross(p) + 1.5*math.sqrt(2)*GM[i]**1.5*(u @ d)/math.hypot(d[0], d[1])**2.5

    pos, total = np.array(point, dtype=float), 0.0
    for _ in range(400000):
      r = math.hypot(pos[0] - where[i][0], pos[1] - where[i][1])
      if r < end:
        #the rest of the way in: the rate goes as 1/r there, and the fall from r takes dr/sqrt(2 GM_i/r), which adds
        #up to twice the rate times r over the speed. left out, it jitters from one grid point to the next with
        #where the last step happened to stop
        return total + 2*rate(pos, math.sqrt(2*U(pos))*source.solve(pos)[0])*r/math.sqrt(2*GM[i]/r)
      near = min(math.hypot(pos[0] - w[0], pos[1] - w[1]) for w in where)
      speed = math.sqrt(2*U(pos))
      dt = share*near/speed
      mid = pos + speed*source.solve(pos)[0]*dt/2
      u = math.sqrt(2*U(mid))*source.solve(mid)[0]
      pos = pos + u*dt
      total += rate(mid, u)*dt
  except (ValueError, ZeroDivisionError, OverflowError, FloatingPointError):
    pass
  return float('nan')


def cubic(t):
  """the four weights of cubic (Catmull-Rom) interpolation at a share t of the way across a cell, and their slopes"""
  w = np.array([-0.5*t**3 + t*t - 0.5*t, 1.5*t**3 - 2.5*t*t + 1, -1.5*t**3 + 2*t*t + 0.5*t, 0.5*t**3 - 0.5*t*t])
  d = np.array([-1.5*t*t + 2*t - 0.5, 4.5*t*t - 5*t, -4.5*t*t + 4*t + 0.5, 1.5*t*t - t])
  return w, d


class Patch:
  """a function on a grid even in ln r and in angle about a centre, the same on both sides of an axis through it:
  its slope at a place"""

  def __init__(self, centre, axis, us, values):
    self.centre, self.axis = np.array(centre, dtype=float), np.array(axis, dtype=float)
    self.side = np.array([-self.axis[1], self.axis[0]])
    self.us, self.values = np.array(us), np.array(values)        #values[radius][angle], the angles 0 to pi
    self.du, self.n = self.us[1] - self.us[0], len(self.us)
    self.angles = self.values.shape[1] - 1
    self.dth = math.pi/self.angles

  def points(self):
    """the grid's places, [radius][angle]"""
    th = np.arange(self.angles + 1)*self.dth
    return [[self.centre + math.exp(u)*(math.cos(a)*self.axis + math.sin(a)*self.side) for a in th] for u in self.us]

  def slope(self, pos):
    d = np.asarray(pos, dtype=float) - self.centre
    r = math.hypot(d[0], d[1])
    x, y = d @ self.axis, d @ self.side
    sign = 1.0 if y >= 0 else -1.0
    theta = math.atan2(abs(y), x)
    fu = min(max((math.log(r) - self.us[0])/self.du, 0.0), self.n - 1.0)     #beyond the grid: its edge's slope
    ft = theta/self.dth
    ku, kt = min(max(int(math.floor(fu)), 1), self.n - 3), min(int(math.floor(ft)), self.angles - 1)
    wu, du = cubic(fu - ku)
    wt, dt = cubic(ft - kt)
    cols = [abs(kt + j) if kt + j <= self.angles else 2*self.angles - (kt + j) for j in (-1, 0, 1, 2)]   #mirrored
    patch = self.values[np.ix_(range(ku - 1, ku + 3), cols)]
    along, round_ = (du @ patch @ wt)/self.du, (wu @ patch @ dt)/self.dth
    out, turn = d/r, (-abs(y)*self.axis + x*sign*self.side)/r
    return (along*out + round_*turn)/r


class StreamChi:
  """one stream's chi: its slope at a place, from the lone body's formula and the stream's grids"""

  def __init__(self, body, own=None, other=None, switch=0.0):
    self.body, self.own, self.other, self.switch = body, own, other, switch

  def slope(self, pos):
    d = np.asarray(pos, dtype=float) - self.body.pos
    r = math.hypot(d[0], d[1])
    grad = 1.5*math.sqrt(2)*self.body.GM**1.5*d/r**2.5          #the lone body's part: -3 sqrt(2) GM^1.5 r^-1/2
    if self.own is None:
      return grad
    if self.other is not None and math.hypot(*(np.asarray(pos) - self.other.centre)) < self.switch:
      return grad + self.other.slope(pos)
    return grad + self.own.slope(pos)


def fill(values):
  """a grid's missing values (too close to the other body, or on the stream's tail): the nearest value round the
  circle, which nothing in the stream's own region comes near"""
  for row in values:
    bad = np.isnan(row)
    if bad.any() and not bad.all():
      good = np.flatnonzero(~bad)
      for k in np.flatnonzero(bad):
        row[k] = row[good[np.argmin(abs(good - k))]]
  return values


def correction(bodies, inner=None, outer=None, perfold=16, angles=48, share=SHARE, workers=6, cache=None):
  """each body's stream's chi, a list of StreamChi. inner: the smallest distance from each body that is needed (a
  thousandth of the bodies' distance); outer: the largest, from either body (five times their distance). perfold:
  grid points for each factor of e in distance; angles: for the half circle"""
  bodies = list(bodies)
  if len(bodies) == 1:
    return [StreamChi(bodies[0])]
  if len(bodies) != 2:
    raise ValueError('the corrected flow is for one body or two (%d given)' % len(bodies))
  apart = float(np.linalg.norm(bodies[1].pos - bodies[0].pos))
  inner = tuple(inner) if inner is not None else (1e-3*apart, 1e-3*apart)
  outer = 5*apart if outer is None else outer
  specs = tuple((b.mass, float(b.pos[0]), float(b.pos[1])) for b in bodies)
  key = hashlib.md5(repr((specs, inner, outer, perfold, angles, share, SWITCH, CLOSE)).encode()).hexdigest()[:16]
  path = os.path.join(cache, 'corrected_%s.npz' % key) if cache else None
  patches = []
  for i in (0, 1):
    j = 1 - i
    axis = (bodies[j].pos - bodies[i].pos)/apart
    grid = lambda lo, hi: np.linspace(math.log(lo), math.log(hi), int(math.ceil(math.log(hi/lo)*perfold)) + 1)
    patches.append((Patch(bodies[i].pos, axis, grid(inner[i], outer), np.zeros((1, angles + 1))),
                    Patch(bodies[j].pos, -axis, grid(inner[j], 2*SWITCH*apart), np.zeros((1, angles + 1)))))
  if path and os.path.exists(path):
    data = np.load(path)
    found = [data['v%d' % k] for k in range(4)]
  else:
    jobs, shapes = [], []
    for i, pair in enumerate(patches):
      for which, patch in enumerate(pair):
        pts = patch.points()
        shapes.append((len(pts), len(pts[0])))
        for row in pts:
          for p in row:
            far = math.hypot(*(p - bodies[1 - i].pos))
            skip = which == 0 and far < CLOSE*apart
            jobs.append(None if skip else (specs, i, (float(p[0]), float(p[1])), share, min(1e-4*apart, 0.01*inner[i])))
    todo = [job for job in jobs if job is not None]
    if workers > 1:
      with Pool(workers) as pool:
        done = pool.map(trace, todo, chunksize=32)
    else:
      done = [trace(job) for job in todo]
    done = iter(done)
    flat = np.array([float('nan') if job is None else next(done) for job in jobs])
    found, at = [], 0
    for rows, cols in shapes:
      found.append(fill(flat[at:at + rows*cols].reshape(rows, cols)))
      at += rows*cols
    if path:
      os.makedirs(cache, exist_ok=True)
      np.savez(path, **{'v%d' % k: v for k, v in enumerate(found)})
  out = []
  for i, pair in enumerate(patches):
    for which, patch in enumerate(pair):
      patch.values = found[2*i + which]
    out.append(StreamChi(bodies[i], pair[0], pair[1], SWITCH*apart))
  return out


class CorrectedFlow(FlowSpacetime):
  """model 2.3: clocks slowed only by their speed through space, the flow -grad W/B, the space
  B delta - A grad W grad W/c^2, W = S + chi/c^2. calc is the potential flow (SpecialFlowCalculator(bodies, 2)) and
  chis its correction (correction(bodies, ...))"""

  def __init__(self, calc, chis):
    super().__init__(calc, transverse='flow')
    self.chis = chis

  def describe(self):
    return 'the potential flow corrected so that clocks moving with space keep the time (model 2.3)'

  def gradW(self, x, t, region):
    if region is None:
      region = self.calc.region(x, t)
    return -self.calc.flow(x, region, t) + self.chis[(region or 0) % len(self.chis)].slope(x)/C**2

  def lapseOffset(self, x, t):
    return 0.0

  def flow(self, x, t, region=None):
    U = potential(self.bodies, x, t)/C**2
    return -self.gradW(x, t, region)/(1 + 2*U)

  def space(self, x, t, region=None):
    U = potential(self.bodies, x, t)/C**2
    g = self.gradW(x, t, region)
    return 2*U*np.eye(2) - (1 - 2*U + 2*U*U - 2*psi(self.bodies, x)/C**4)*np.outer(g, g)/C**2
