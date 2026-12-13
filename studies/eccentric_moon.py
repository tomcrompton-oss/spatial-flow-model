"""
the Moon round an Earth on an eccentric orbit, through the flow with its first post-Newtonian corrections, against
general relativity. until this the corrected flows were run only with the Earth on a circle (studies/lapse_moon.py)

the flow: as studies/eccentric_light.py's, engine/carried.py FreeFallPN, GR's first post-Newtonian metric in the time
of the carried flow (the Earth's river carried at its velocity with the Sun's tide in it; on the Earth's side of the
seam, the J = 0 flow once the Bernoulli number's integral is added to its potential), with the corrections of steps
3.2 to 4.2 and its lapse kept (the model's chi, which takes the lapse to 1, is built only along the turning flow, for
circles: engine/carried.py ChiTable). GR: engine/metric.py PostNewtonian. the Sun and the Earth move on the same
Kepler ellipse in both (bodies on given paths, as in lapse_moon.py); the Moon is a test particle, stepped by the engine
(MetricCalculator, Runge-Kutta's rule)

the comparison. the two are in different times: the flow's T and GR's harmonic t = T + phi/c^2, phi the flow's
potential in the Earth's region (the Earth's river at its velocity, V . d - 2 sqrt(2 GM r), the Sun's tide, sigma, and
the Bernoulli number's integral, as studies/binary_through_flow.py's Flow.timePotential); places are the same in both.
so the GR Moon starts at the same event as the flow's (t0 = phi(x0, 0)/c^2, its velocity dx/dt = (dx/dT)/(dt/dT)),
and each of the flow's samples (T, x) is compared with GR's Moon at t = T + phi(x, T)/c^2. the Sun and the Earth must
be on the same worldlines in both: the flow's are on their paths in T, and at the Earth t - T is the Bernoulli number's
integral over c^2, which grows (dt/dT = 1 + N/c^2, N = GM_Sun/r + V^2/2), so GR's bodies are put on the paths at
T = t - I(t)/c^2 (Retimed). left on them in t, the Earth's phase drifts from the flow's by N/c^2 of its rate, the Sun's
tide on the Moon turns with it, and the two Moons part as the cube of the time (8 cm in half a day). the carried flow keeps
Newton's equation only approximately (its tide to first order: engine/carried.py notes), so each is run at c and at
c x 1000 and the difference taken - what is left is how far the flow's relativistic part is from GR's - and set
against GR's relativistic part itself (GR's Moon at c less at c x 1000)

cases: the Earth's orbit with e = 0 (the check, as lapse_moon.py's circle) and e = 0.3 (a much more eccentric orbit
than the Earth's 0.017, so that what changes off circles shows), 30 days by default, at two steps (240 s and 120 s)

run: python3 studies/eccentric_moon.py [days step ...]     (default 30 days at 240 and 120 s: about two hours on 8
     cores; MOON_ECCS='0.3' for other orbits, MOON_DISTANCE=1.922e8 for the Moon at another distance, its speed
     scaled to keep its orbit's shape; prints, and writes
     logs/modelChecks/eccentricMoon_<datetime>/summary.log and the differences by day, differences_e<e>_<step>.csv)
"""
import csv
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body, Particle
from engine.logger import LOG_DIR
from engine.constants import G, MS, ME, AU, DAY
from engine.carried import NODES, WEIGHTS

C0 = 299792458.0
DMOON = float(os.environ.get('MOON_DISTANCE', 3.844e8))   #the Moon's distance from the Earth at the start (m)
DAYS = 30
SAMPLE = 6*3600.0
STEPS = (240.0, 120.0)
ECCS = tuple(float(e) for e in os.environ.get('MOON_ECCS', '0 0.3').split())


def setC(scale):
  """c times scale, everywhere it is used (as studies/carried_bodies.py's)"""
  for name in list(sys.modules):
    m = sys.modules[name]
    if (name.startswith('engine.') or name == '__main__') and hasattr(m, 'C'):
      m.C = C0*scale


class OnEllipse(Body):
  """one of two bodies on a Kepler ellipse about their centre of mass: the relative orbit has periastron rp along +x at
  t = 0, and this body is share of it from the centre (+m_other/M for the first, -m_first/M for the second)"""

  def __init__(self, mass, total, a, e, share):
    super().__init__(mass)
    self.GMt, self.a, self.e, self.share = G*total, a, e, share
    self.n = math.sqrt(self.GMt/a**3)
    self.pos = self.at(0.0)

  def rel(self, t):
    m = self.n*t
    E = m + self.e*math.sin(m)
    for _ in range(30):
      E -= (E - self.e*math.sin(E) - m)/(1 - self.e*math.cos(E))
    b = math.sqrt(1 - self.e**2)
    dE = self.n/(1 - self.e*math.cos(E))
    return (np.array([self.a*(math.cos(E) - self.e), self.a*b*math.sin(E)]),
            np.array([-self.a*math.sin(E)*dE, self.a*b*math.cos(E)*dE]))

  def at(self, t):
    return self.share*self.rel(t)[0]

  def velocityAt(self, t):
    return self.share*self.rel(t)[1]

  pathVelocityAt = velocityAt

  def accelerationAt(self, t):
    x = self.rel(t)[0]
    return -self.share*self.GMt*x/(x @ x)**1.5

  pathAccelerationAt = accelerationAt

  @property
  def moving(self):
    return True


class Retimed(Body):
  """a body on the flow's worldline in GR's time t: the flow's body is on its path in the flow's time T, and at the
  Earth T = t - I(t)/c^2, I the Bernoulli number's integral (the flow's potential there: its river and sigma vanish
  at the Earth). without this GR's Earth is on the same path in t, a different worldline - its phase drifts from the
  flow's at N/c^2 = 1.5e-8 of its rate, and the Sun's tide on the Moon with it"""

  def __init__(self, base, table, c):
    super().__init__(base.mass)
    self.base, self.table, self.c2 = base, table, c*c
    self.pos = self.at(0.0)

  def tau(self, t):
    I, N, dN = self.table(t)
    return t - I/self.c2, 1 - N/self.c2, -dN/self.c2

  def at(self, t):
    return self.base.at(self.tau(t)[0])

  def velocityAt(self, t):
    s, ds, _ = self.tau(t)
    return self.base.velocityAt(s)*ds

  pathVelocityAt = velocityAt

  def accelerationAt(self, t):
    s, ds, dds = self.tau(t)
    return self.base.accelerationAt(s)*ds**2 + self.base.velocityAt(s)*dds

  pathAccelerationAt = accelerationAt

  @property
  def moving(self):
    return True


def number(B, s):
  """the Bernoulli number at the Earth, GM_Sun/|Earth - Sun| + V^2/2, and its rate"""
  sun, earth = B
  d, w = earth.at(s) - sun.at(s), earth.velocityAt(s) - sun.velocityAt(s)
  V, A = earth.velocityAt(s), earth.accelerationAt(s)
  r = math.sqrt(d @ d)
  return sun.GM/r + V @ V/2, -sun.GM*(d @ w)/r**3 + V @ A


def integralTable(B, span, h=1800.0):
  """I(t) = the integral of the Bernoulli number from 0, tabulated by Gauss-Legendre every h and read between by
  Hermite's cubic (I' = the number): (I, N, dN/dt) at t"""
  grid = np.arange(-2*h, span + 3*h, h)
  i0 = 2
  I = np.zeros(len(grid))
  for j in range(i0 + 1, len(grid)):
    a, b = grid[j - 1], grid[j]
    I[j] = I[j - 1] + sum(w*(b - a)/2*number(B, (a + b)/2 + (b - a)/2*x)[0] for x, w in zip(NODES, WEIGHTS))
  for j in range(i0 - 1, -1, -1):
    a, b = grid[j], grid[j + 1]
    I[j] = I[j + 1] - sum(w*(b - a)/2*number(B, (a + b)/2 + (b - a)/2*x)[0] for x, w in zip(NODES, WEIGHTS))
  Ns = np.array([number(B, s) for s in grid])

  def read(t):
    k = min(max(int((t - grid[0])//h), 0), len(grid) - 2)
    q = (t - grid[k])/h
    h00, h10, h01, h11 = 2*q**3 - 3*q**2 + 1, q**3 - 2*q**2 + q, -2*q**3 + 3*q**2, q**3 - q**2
    value = h00*I[k] + h10*h*Ns[k, 0] + h01*I[k + 1] + h11*h*Ns[k + 1, 0]
    rate, change = number(B, t)
    return value, rate, change
  return read


def bodies(e):
  """the Sun and the Earth, the relative orbit's semi-major axis 1 AU"""
  total = MS + ME
  return [OnEllipse(MS, total, AU, e, ME/total), OnEllipse(ME, total, AU, e, -MS/total)]


def phi(st, x, T, c):
  """the flow's potential in the Earth's region, its Bernoulli number's integral added (by Simpson's rule from 0)"""
  sun, earth = st.bodies
  d = x - earth.at(T)
  r = math.sqrt(d @ d)
  rr = r*(NODES + 1)/2
  PT = st.carried.tidalPotential(1, np.outer(rr, d/r), np.full(len(rr), T))
  sigma = -np.sum(WEIGHTS*r/2*PT/np.sqrt(2*earth.GM/rr))
  number = lambda s: sun.GM/math.sqrt((earth.at(s) - sun.at(s)) @ (earth.at(s) - sun.at(s))) + \
    earth.velocityAt(s) @ earth.velocityAt(s)/2
  pieces = max(2, 2*int(abs(T)/DAY) + 2)
  ss = np.linspace(0.0, T, pieces + 1)
  w = np.ones(pieces + 1)
  w[1:-1:2], w[2:-1:2] = 4, 2
  integral = (T/pieces/3)*sum(wi*number(s) for wi, s in zip(w, ss)) if T else 0.0
  return earth.velocityAt(T) @ d - 2*math.sqrt(2*earth.GM*r) + sigma + integral


def start(e):
  """the Moon from the Earth at first (lapse_moon.py's: behind it on its orbit, going round anticlockwise), in the lab"""
  B = bodies(e)
  earth = B[1]
  return earth.at(0.0) + np.array([0.0, -DMOON]), earth.velocityAt(0.0) + np.array([1022.0*math.sqrt(3.844e8/DMOON),
                                                                                     0.0])


def run(job):
  """the Moon's track: (which, e, step, scale, days) -> times, places, velocities"""
  which, e, dt, scale, days = job
  setC(scale)
  from engine.metric import MetricCalculator, PostNewtonian
  from engine.carried import FreeFallPN
  B = bodies(e)
  x0, v0 = start(e)
  c = C0*scale
  p = Particle()
  p.pos = x0.copy()
  p.t = 0.0
  if which == 'flow':
    calc = MetricCalculator(FreeFallPN(B, lapse=True), order=4)
  else:
    #GR's Moon from the flow's first event: t0 = T + phi/c^2 at T = 0, its velocity dx/dt = (dx/dT)/(dt/dT)
    st = FreeFallPN(B, lapse=True)
    h = 10.0
    f = lambda q: phi(st, x0 + q*v0, q, c)
    p.t = f(0.0)/c**2
    lam = 1 + (8*(f(h) - f(-h)) - (f(2*h) - f(-2*h)))/(12*h)/c**2
    v0 = v0/lam
    table = integralTable(B, (days + 2)*DAY)
    calc = MetricCalculator(PostNewtonian([Retimed(b, table, c) for b in B]), order=4)
  calc.initPV(p, v0)
  ts, xs, vs = [p.t], [p.pos.copy()], [p.v.copy()]
  end = p.t + days*DAY + (DAY if which == 'gr' else 0.0)    #GR's a day longer, to cover the flow's mapped times
  every = int(round(SAMPLE/dt))
  n = 0
  while p.t < end - 1e-6:
    calc.move(p, dt)
    n += 1
    if n % every == 0:
      ts.append(p.t)
      xs.append(p.pos.copy())
      vs.append(p.v.copy())
  return job[:4], (np.array(ts), np.array(xs), np.array(vs))


def hermite(track, t):
  ts, xs, vs = track
  i = min(max(np.searchsorted(ts, t) - 1, 0), len(ts) - 2)
  h = ts[i + 1] - ts[i]
  q = (t - ts[i])/h
  return ((2*q**3 - 3*q**2 + 1)*xs[i] + (q**3 - 2*q**2 + q)*vs[i]*h + (-2*q**3 + 3*q**2)*xs[i + 1]
          + (q**3 - q**2)*vs[i + 1]*h)


def offsets(flow, gr, e, scale):
  """the flow's Moon less GR's at the same event, at each of the flow's samples"""
  from engine.carried import FreeFallPN
  setC(scale)
  st = FreeFallPN(bodies(e), lapse=True)
  c = C0*scale
  out = []
  for T, x in zip(flow[0], flow[1]):
    t = T + phi(st, x, T, c)/c**2
    out.append(x - hermite(gr, t))
  return np.array(out)


def main(days=DAYS, steps=STEPS):
  folder = os.path.join(LOG_DIR, 'modelChecks', 'eccentricMoon_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  jobs = [(w, e, dt, s, days) for e in ECCS for dt in steps for w in ('flow', 'gr') for s in (1.0, 1e3)]
  with Pool(8) as pool:
    tracks = dict(pool.map(run, jobs))
  lines = ['the Moon (%.4g m from the Earth) round an Earth on an ellipse (the Sun and the Earth on given Kepler'
           ' paths), %g days, through the corrected carried flow (engine/carried.py FreeFallPN, its lapse kept) and'
           ' GR\'s metric; Runge-Kutta\'s rule at %s s; the flow\'s Moon less GR\'s at the same event, at c less at'
           ' c x 1000 (its Newtonian error out), against GR\'s own relativistic part (its Moon at c less at c x 1000)'
           % (DMOON, days, ' and '.join('%g' % q for q in steps))]
  for e in ECCS:
    for dt in steps:
      rel = offsets(tracks[('flow', e, dt, 1.0)], tracks[('gr', e, dt, 1.0)], e, 1.0) - \
        offsets(tracks[('flow', e, dt, 1e3)], tracks[('gr', e, dt, 1e3)], e, 1e3)
      grT, grX = tracks[('gr', e, dt, 1.0)][0], tracks[('gr', e, dt, 1.0)][1]
      newton = tracks[('gr', e, dt, 1e3)]
      grRel = np.array([x - hermite(newton, t) for t, x in zip(grT, grX) if t <= newton[0][-1]])
      days = (tracks[('flow', e, dt, 1.0)][0])/DAY
      size = np.linalg.norm(rel, axis=1)
      lines.append('  e %.1f, step %3g s: the flow\'s relativistic part off GR\'s by at most %.3f m (%.3f m at the end);'
                   ' GR\'s relativistic part itself up to %.0f m' % (e, dt, size.max(), size[-1],
                                                                   np.linalg.norm(grRel, axis=1).max()))
      print(lines[-1], flush=True)
      with open(os.path.join(folder, 'differences_e%g_%gs.csv' % (e, dt)), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['day', 'flow less GR, relativistic part, x (m)', 'y (m)'])
        w.writerows([['%.4f' % d, '%.4f' % a, '%.4f' % b] for d, (a, b) in zip(days, rel)])
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  args = sys.argv[1:]
  main(float(args[0]) if args else DAYS, tuple(float(a) for a in args[1:]) if len(args) >= 2 else STEPS)
