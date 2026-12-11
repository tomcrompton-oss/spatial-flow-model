"""
a binary moved step by step through the model's spacetime: each body's acceleration read, at every step, from test
particles moving with it on small rings round it, its own field averaged away (Hadamard's finite part, the rule of
docs Moving With Its Own Space), and the pair stepped by fourth-order Runge-Kutta. until this, the binary's motion came
from computer algebra (studies/binary_regularized.py, binary_any_orbit.py) and the equations that came out
(binary_eccentric_orbit.py): nothing had been moved through the flow itself

the spacetimes, each with both bodies in it, so that each body's own flow is in its space:
  river     round body k, GR's first post-Newtonian metric in the time of k's own river carried at its velocity,
            exactly (engine/metric.py SlicedPN, phi = V . d - 2 sqrt(2 GM r)): the flow is the river at the body's
            velocity, and the other body's gravity is in the lapse. the stepped binary uses this one
  gr        engine/carried.py FreeFallPN: the same metric in the time of the carried flow (each body's river carried at
            its velocity with the other's tide in it), the lapse kept. this needs phi to keep Bernoulli's equation with
            U alone; the carried flow keeps it less a number that changes only with time (U_other at the body +
            V^2/2), whose integral is added to phi. its tide is worked to first order only (engine/carried.py notes)
  harmonic  GR's metric in harmonic coordinates (engine/metric.py PostNewtonian): the check
  model     the river's spacetime, its rings taken in its own time (see below)
the model's lapse is 1, from a further shift of the time by chi/c^4; that moves bodies only at the second order beyond
Newton (studies/binary_regularized.py notes), so the lapse is kept here instead

a test particle's acceleration at a point: from MetricCalculator's Hamiltonian (engine/metric.py), dv/dt = dv/dt at
fixed (x, p) + (dv/dx) v + (dv/dp) F, each by fourth-order differences, F the engine's force. the relativistic part is
taken by Richardson in 1/c^2 from runs at c, sqrt 2 c, 2 c and 1000 c (cancelling the 1/c^4 and 1/c^6 parts, and the
carried flow's Newtonian error, which the c x 1000 run holds too: engine/carried.py notes); Newton's part is added
exactly

the finite part: rings of 8 points (opposite pairs, so whatever is odd in the direction cancels exactly) at RADII[2]
radii from RADII[0] to RADII[1] of the separation; the ring averages are fitted with r^FIT and the constant kept. in
the plane a ring stands for the sphere: the parts the two average differently are the body's own field times the
other's, and those have no constant part (they are odd in the direction, or a power of r other than 0). closer in,
the 1/c^8 parts and rounding grow as r^-4 and spoil the rings inside 0.02 of the separation

the time the finite part is taken in. in the model's time T, a ring at one T has terms that grow as r^-5/2 as the ring
shrinks: its points are at different times in GR's coordinates (t = T + phi/c^2, and phi = -2 sqrt(2 GM r) on the
ring), so the body's own pull is felt from where the body was at a time sqrt(r) away. they are half powers, with no
constant part, so the finite part is the same; but they are 10^4 times the constant at the smallest rings, and no fit
reads it under them (part 1 shows it). so the rings are put at one time t of GR's: each particle at its own model time
T = t - phi/c^2, at the body's place at t plus r n, moving at the body's velocity at t, and its acceleration taken to
t through phi (d^2x/dt^2 = (a - v lam'/lam)/lam^2, lam = dt/dT along its path). each step of that is the flow's own
(phi is its potential), but it means the run reads the finite part in GR's time, and only argues that the model's own
time gives the same one (binary_any_orbit.py's computer algebra shows it on any orbit)

parts:
  1  one instant of an eccentric binary (masses 1.2 and 0.8 solar, the relative velocity (0.15, 1.1) of the circular
     speed): each body's ring averages against the ring's size, in each spacetime, and the finite part against
     Einstein, Infeld and Hoffmann's (EIH) acceleration
  2  the binary stepped through the river's spacetime: G(m1 + m2)/(a c^2) = EPS, e = 0.5, mass ratios 1 and 0.25,
     ORBITS orbits at STEPS and 2 STEPS steps an orbit (RK4, fixed step); against EIH's equations stepped the same way
     from the same start (so the integrator's error cancels) and against Newton's: the relative orbit's distance from
     EIH's, as a share of the first post-Newtonian displacement (EIH less Newton), the periastron's turn per orbit
     against EIH's and GR's formula, and the centre of mass's drift. --carried steps it through the carried flow
     (gr) instead

units SI: two bodies of 2 solar masses in all

run: python3 studies/binary_through_flow.py [1] [2] [--quick] [--carried]     (default both; part 1 takes about a
     minute, part 2 about 1.5 hours on 10 cores - run it in the background. writes
     logs/modelChecks/binaryThroughFlow_<datetime>/: summary.log, part 1's ring averages (rings.csv) and part 2's
     orbits (orbit_<case>.csv))
     --quick: part 2 for one orbit at mass ratio 1 only, at 100 and 200 steps
"""
import csv
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
import engine.metric
import engine.carried
from engine.carried import FreeFallPN, NODES, WEIGHTS
from engine.metric import PostNewtonian, SlicedPN
from engine.flow import Body
from engine.constants import G, MS
from engine.logger import LOG_DIR

C0 = 299792458.0
SCALES = (1.0, math.sqrt(2), 2.0, 1e3)   #c times these
MTOTAL = 2*MS
EPS = 5e-5                               #G M/(a c^2)
A = G*MTOTAL/(EPS*C0**2)                 #the semi-major axis: 5.9e7 m
RADII = (0.02, 0.3, 16)                  #the rings: from, to (of the separation), how many
ANGLES = 8
FIT = (-1, 0, 1, 2, 3, 4)
E, ORBITS, STEPS = 0.5, 3, 100


def setC(c):
  engine.metric.C = c
  engine.carried.C = c


class Path(Body):
  """a body on its path near the instant t0: place, velocity, Newton's acceleration and jerk there (the metric needs a
  body's acceleration only at Newton's order)"""

  def __init__(self, mass, x, v, a, j, t0):
    super().__init__(mass, x[0], x[1])
    self.x0, self.v0, self.a0, self.j0, self.t0 = (np.array(x, float), np.array(v, float), np.array(a, float),
                                                   np.array(j, float), t0)

  def at(self, t):
    q = t - self.t0
    return self.x0 + self.v0*q + self.a0*q*q/2 + self.j0*q**3/6

  def velocityAt(self, t):
    q = t - self.t0
    return self.v0 + self.a0*q + self.j0*q*q/2

  pathVelocityAt = velocityAt

  def accelerationAt(self, t):
    return self.a0 + self.j0*(t - self.t0)

  pathAccelerationAt = accelerationAt

  @property
  def moving(self):
    return True


def newton(masses, xs, vs):
  """each body's Newtonian acceleration and jerk"""
  acc, jerk = [], []
  for i in range(len(masses)):
    a, j = np.zeros(2), np.zeros(2)
    for o in range(len(masses)):
      if o != i:
        d, dv = xs[o] - xs[i], vs[o] - vs[i]
        r = math.sqrt(d @ d)
        a = a + G*masses[o]*d/r**3
        j = j + G*masses[o]*(dv/r**3 - 3*d*(d @ dv)/r**5)
    acc.append(a)
    jerk.append(j)
  return acc, jerk


def paths(masses, xs, vs):
  acc, jerk = newton(masses, xs, vs)
  return [Path(masses[i], xs[i], vs[i], acc[i], jerk[i], 0.0) for i in range(len(masses))]


class Flow(FreeFallPN):
  """FreeFallPN, its three parts worked out once a point (the base class asks for each separately)"""

  def parts(self, x, t, region):
    u, h, s = self.parts3(x, t, region)
    lapse = s/(1 + math.sqrt(1 + s)) if self.useLapse else 0.0
    return lapse, u, np.linalg.inv(np.eye(2) + h) - np.eye(2)

  def timePotential(self, k, y, T):
    """phi, the flow's potential in body k's region: its river carried at its velocity, and the tide's sigma
    (engine/carried.py: u0 = V + river + grad sigma, sigma = -integral of Phi_T/|s| out along the radius)"""
    b = self.bodies[k]
    d = y - b.at(T)
    r = math.sqrt(d @ d)
    rr = r*(NODES + 1)/2
    PT = self.carried.tidalPotential(k, np.outer(rr, d/r), np.full(len(rr), T))
    sigma = -np.sum(WEIGHTS*r/2*PT/np.sqrt(2*b.GM/rr))
    return b.velocityAt(T) @ d - 2*math.sqrt(2*b.GM*r) + sigma + T*self.bernoulli(k, T/2)

  def bernoulli(self, k, T):
    """the carried flow keeps d phi/dT + |u0|^2/2 = U - (U_others at the body + V^2/2): less than U by a number that
    changes only with time. FreeFallPN's metric is GR's in the time of the phi that keeps it with U alone, so phi here
    has that number's integral from T = 0 added (by the midpoint rule, exact to the order the steps need)"""
    b = self.bodies[k]
    X, V = b.at(T), b.velocityAt(T)
    return sum(o.GM/math.sqrt((X - o.at(T)) @ (X - o.at(T))) for j, o in enumerate(self.bodies) if j != k) + V @ V/2


class Harmonic(PostNewtonian):
  """GR's harmonic metric (the check), its parts worked out once a point"""

  def parts(self, x, t, region):
    c = engine.metric.C
    U, Uj, psi = self.terms(x, t)
    s = 2*U/c**2 + 2*(psi - U*U)/c**4 - 16*(Uj @ Uj)/c**6
    h = 2*U/c**2
    return -s/(1 + math.sqrt(1 - s)), 4*Uj/c**2/(1 + h), (1/(1 + h) - 1)*np.eye(2)


class River(SlicedPN):
  """GR's harmonic metric in the time of body k's river carried at its velocity, exactly (engine/metric.py SlicedPN):
  round body k, the flow is its river at its velocity and Newton's gravity of the other is in the lapse"""

  def parts(self, x, t, region=None):
    u, K, s, k = self.pieces(x, t)
    return s/(1 + math.sqrt(1 + s)), u, k

  def timePotential(self, k, y, T):
    return SlicedPN.potential(self, y, T)[0]


def d4(f, h):
  return (8*(f(h) - f(-h)) - (f(2*h) - f(-2*h)))/(12*h)


def timeStep(st, y, v, k):
  """the step for differences in time along a particle's path at y moving at v: 1e-3 of the time it takes to cross
  its distance from body k, or of the quickest time in the bodies' own motion (a body moving slowly, as a sun does,
  feels bodies that go round in much less)"""
  bs = st.bodies
  d = y - bs[k].at(0.0)
  tau = math.sqrt(d @ d)/math.sqrt(v @ v) if v @ v > 0 else math.inf
  for i in range(len(bs)):
    for j in range(i + 1, len(bs)):
      r = bs[i].x0 - bs[j].x0
      w = bs[i].v0 - bs[j].v0
      tau = min(tau, math.sqrt(r @ r)/math.sqrt(w @ w), math.sqrt((r @ r)**1.5/(bs[i].GM + bs[j].GM)))
  return 1e-3*tau


def particleAcceleration(st, x, v, t, k):
  """a test particle's coordinate acceleration at x moving at v, in the spacetime st (body k's region)"""
  p = st.momentum(x, v, t, k)
  near = min(math.sqrt((x - b.at(t)) @ (x - b.at(t))) for b in st.bodies)
  F = st.force(x, p, t, False, k, near)
  vel = lambda X, P, T: st.velocity(X, P, T, False, k)
  h = timeStep(st, x, v, k)
  hp = 1e-3*math.sqrt(p @ p)/math.sqrt(F @ F)
  return (d4(lambda e: vel(x, p, t + e), h) + d4(lambda e: vel(x + e*v, p, t), h)
          + d4(lambda e: vel(x, p + e*F, t), hp))


def toGRTime(st, k, y, v, acc, T, c):
  """the acceleration in t = T + phi/c^2: with lam = dt/dT along the path, d^2x/dt^2 = (acc - v lam'/lam)/lam^2"""
  h = timeStep(st, y, v, k)
  f = lambda e: st.timePotential(k, y + e*v + e*e/2*acc, T + e)
  f0 = f(0.0)
  d1 = d4(f, h)
  d2 = (-(f(2*h) + f(-2*h)) + 16*(f(h) + f(-h)) - 30*f0)/(12*h*h)
  lam = 1 + d1/c**2
  return (acc - v*d2/c**2/lam)/lam**2


def grVelocity(st, k, y, T, c):
  """the velocity in T that is the body's velocity in GR's time t = T + phi/c^2 (where the particle's t is): v =
  lam V(t), lam = dt/dT = 1 + (d phi/dT along v)/c^2"""
  b = st.bodies[k]
  w = b.velocityAt(T + st.timePotential(k, y, T)/c**2)
  v = w
  h = timeStep(st, y, w, k)
  for _ in range(3):
    v = w*(1 + d4(lambda e: st.timePotential(k, y + e*v, T + e), h)/c**2)
  return v


def ringPoint(st, k, n, r, c):
  """a ring particle r n from body k at GR's time 0: its place (GR's and the model's places are the same) and its
  model time T, where T + phi/c^2 = 0"""
  y = st.bodies[k].at(0.0) + r*n
  T = 0.0
  for _ in range(4):
    T = -st.timePotential(k, y, T)/c**2
  return y, T


def ringAverage(job):
  """one ring's average acceleration, for a pool: (masses, xs, vs, k, r, scale, how) -> 2-vector.
  how: 'model' (the model's time), 'gr' (taken to GR's time through the flow's potential), 'harmonic' (GR's metric)"""
  masses, xs, vs, k, r, scale, how = job
  c = C0*scale
  setC(c)
  #body k at the origin: places 10^10 m out are rounded to 2e-6 m, which the river's speed (3,600 km/s on the
  #smallest rings) turns into noise in the differences in time
  bodies = paths(masses, [x - xs[k] for x in xs], vs)
  if how == 'harmonic':
    st = Harmonic(bodies)
  elif how.startswith('river'):
    st = River(bodies, around=k)
  else:
    st = Flow(bodies, lapse=True)
  v = bodies[k].v0
  total = np.zeros(2)
  for i in range(ANGLES):
    th = 2*math.pi*(i + 0.5)/ANGLES
    n = np.array([math.cos(th), math.sin(th)])
    if how in ('gr', 'river'):
      y, T = ringPoint(st, k, n, r, c)
      w = grVelocity(st, k, y, T, c)
      total = total + toGRTime(st, k, y, w, particleAcceleration(st, y, w, T, k), T, c)
    else:
      total = total + particleAcceleration(st, bodies[k].x0 + r*n, v, 0.0, k)
  return total/ANGLES


def relativistic(values):
  """the 1/c^2 part, from runs at c times SCALES: f(s) = f0 + e/s^2 + e2/s^4 + e3/s^6 + ..., with f0 from c x 1000"""
  f1, f2, f4, f0 = values
  #solve e A1 + e^2 A2 + e^3 A3 at e = 1, 1/2, 1/4 (s^2 = 1, 2, 4)
  M = np.array([[1, 1, 1], [0.5, 0.25, 0.125], [0.25, 0.0625, 0.015625]])
  co = np.linalg.solve(M, np.array([f1 - f0, f2 - f0, f4 - f0]))
  return co[0]


def finitePart(radii, averages):
  """the constant in a fit of the ring averages with r^FIT"""
  M = np.array([radii**p for p in FIT]).T
  co = np.linalg.lstsq(M, averages, rcond=None)[0]
  return co[FIT.index(0)], np.abs(M @ co - averages).max()


def radii(sep):
  return sep*np.geomspace(*RADII)


def accelerations(pool, masses, xs, vs, how='river'):
  """both bodies' accelerations: Newton's, exactly, and the finite part of the relativistic part of the ring
  averages"""
  sep = math.sqrt((xs[0] - xs[1]) @ (xs[0] - xs[1]))
  rs = radii(sep)
  jobs = [(masses, xs, vs, k, r, s, how) for k in range(2) for r in rs for s in SCALES]
  got = iter(pool.map(ringAverage, jobs))
  acc, _ = newton(masses, xs, vs)
  out = []
  for k in range(2):
    rel = np.array([relativistic([next(got) for _ in SCALES]) for _ in rs])
    out.append(acc[k] + finitePart(rs/sep, rel)[0])
  return out


def eih(masses, xs, vs, c=C0):
  """Einstein, Infeld and Hoffmann's accelerations (harmonic coordinates, first post-Newtonian)"""
  out = []
  for i in range(2):
    o = 1 - i
    d = xs[i] - xs[o]
    r = math.sqrt(d @ d)
    n = d/r
    v1, v2 = vs[i], vs[o]
    Gm1, Gm2 = G*masses[i], G*masses[o]
    a = -Gm2*n/r**2 + ((5*Gm1*Gm2/r**3 + 4*Gm2**2/r**3
                        + Gm2/r**2*(1.5*(n @ v2)**2 - v1 @ v1 + 4*(v1 @ v2) - 2*(v2 @ v2)))*n
                       + Gm2/r**2*(4*(n @ v1) - 3*(n @ v2))*(v1 - v2))/c**2
    out.append(a)
  return out


#part 1: one instant

def instant(pool, lines, folder):
  masses = [1.2*MS, 0.8*MS]
  sep = A
  vrel = np.array([0.15, 1.1])*math.sqrt(G*MTOTAL/sep)
  xs = [np.array([masses[1]/MTOTAL*sep, 0.0]), np.array([-masses[0]/MTOTAL*sep, 0.0])]
  vs = [masses[1]/MTOTAL*vrel, -masses[0]/MTOTAL*vrel]
  ref = eih(masses, xs, vs)
  newt = newton(masses, xs, vs)[0]
  lines.append('part 1: one instant, masses 1.2 and 0.8 solar, %.3g m apart (G M/(r c^2) = %.1e), relative velocity'
               ' (0.15, 1.1) of the circular speed; the relativistic part of each body\'s ring averages, m/s^2,'
               ' against the ring\'s radius (of the separation), %d points a ring' % (sep, EPS, ANGLES))
  rs = sep*np.geomspace(0.005, 0.3, 14)
  rows = []
  for how in ('model', 'river', 'gr', 'harmonic'):
    jobs = [(masses, xs, vs, k, r, s, how) for k in range(2) for r in rs for s in SCALES]
    got = iter(pool.map(ringAverage, jobs))
    for k in range(2):
      rel = np.array([relativistic([next(got) for _ in SCALES]) for _ in rs])
      for r, a in zip(rs, rel):
        rows.append((how, k, r/sep, a[0], a[1]))
      want = ref[k] - newt[k]
      lines.append('  %-8s body %d   r = %s' % (how, k, ' '.join('%9.3g' % (r/sep) for r in rs)))
      lines.append('  %-8s          x: %s' % ('', ' '.join('%9.3g' % a for a in rel[:, 0])))
      lines.append('  %-8s          y: %s' % ('', ' '.join('%9.3g' % a for a in rel[:, 1])))
      keep = (rs >= RADII[0]*sep*0.999) & (rs <= RADII[1]*sep*1.001)
      fp, resid = finitePart(rs[keep]/sep, rel[keep])
      lines.append('  %-8s          finite part (%+.5f, %+.5f), EIH\'s (%+.5f, %+.5f): off by %.1e of it; fit residual'
                   ' %.1e' % ('', fp[0], fp[1], want[0], want[1], np.linalg.norm(fp - want)/np.linalg.norm(want),
                              resid))
      print('\n'.join(lines[-4:]), flush=True)
  with open(os.path.join(folder, 'rings.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['time', 'body', 'r/separation', 'ax relativistic (m/s^2)', 'ay relativistic (m/s^2)'])
    w.writerows(rows)


#part 2: the binary stepped

def rk4(f, state, h):
  k1 = f(state)
  k2 = f(state + h/2*k1)
  k3 = f(state + h/2*k2)
  k4 = f(state + h*k3)
  return state + h/6*(k1 + 2*k2 + 2*k3 + k4)


def orbit(pool, ratio, steps, orbits, rule, how):
  """the binary from periastron, stepped with rule ('flow', through the spacetime how; 'eih'; 'newton'): times,
  places and velocities"""
  masses = [MTOTAL/(1 + ratio), MTOTAL*ratio/(1 + ratio)]
  rp = A*(1 - E)
  vp = math.sqrt(G*MTOTAL*(1 + E)/rp)
  xs = [np.array([masses[1]/MTOTAL*rp, 0.0]), np.array([-masses[0]/MTOTAL*rp, 0.0])]
  vs = [np.array([0.0, masses[1]/MTOTAL*vp]), np.array([0.0, -masses[0]/MTOTAL*vp])]
  state = np.concatenate(xs + vs)

  def f(s):
    x, v = [s[0:2], s[2:4]], [s[4:6], s[6:8]]
    if rule == 'flow':
      a = accelerations(pool, masses, x, v, how)
    elif rule == 'eih':
      a = eih(masses, x, v)
    else:
      a = newton(masses, x, v)[0]
    return np.concatenate(v + a)

  period = 2*math.pi*math.sqrt(A**3/(G*MTOTAL))
  h = period/steps
  out = [(0.0, state.copy())]
  for i in range(orbits*steps):
    state = rk4(f, state, h)
    out.append(((i + 1)*h, state.copy()))
    if rule == 'flow' and (i + 1) % 20 == 0:
      print('    mass ratio %g, %d steps an orbit: step %d of %d' % (ratio, steps, i + 1, orbits*steps), flush=True)
  return masses, period, out


def periastra(rel):
  """the direction of each closest approach (rel: the separation at each step, from periastron at the first), by
  Kepler's ellipse fitted to the five steps round it, 1/r = alpha + beta cos theta + gamma sin theta, least squares:
  exact for Newton's orbit, so what is left is the first post-Newtonian change of the orbit's shape, which is the same
  at every periastron and cancels from the turn"""
  r = np.hypot(rel[:, 0], rel[:, 1])
  theta = np.unwrap(np.arctan2(rel[:, 1], rel[:, 0]))
  out = []
  for i in range(len(r)):
    if (i == 0 or r[i] < r[i - 1]) and (i == len(r) - 1 or r[i] <= r[i + 1]):
      k = min(max(i - 2, 0), len(r) - 5)
      th = theta[k:k + 5]
      M = np.stack([np.ones(5), np.cos(th), np.sin(th)], axis=1)
      _, beta, gamma = np.linalg.lstsq(M, 1/r[k:k + 5], rcond=None)[0]
      out.append(theta[i] + math.remainder(math.atan2(gamma, beta) - theta[i], 2*math.pi))
  return np.array(out)


def turns(folder):
  """the periastron's turn per orbit again, from a run's orbit CSVs: python3 studies/binary_through_flow.py turns
  <folder> (appends to its summary.log)"""
  formula = 6*math.pi*EPS/(1 - E*E)
  lines = ['periastron turned per orbit, by Kepler\'s ellipse fitted round each closest approach (GR\'s formula'
           ' 6 pi G M/(a (1 - e^2) c^2) = %.6e rad)' % formula]
  for name in sorted(os.listdir(folder)):
    if name.startswith('orbit_') and name.endswith('.csv'):
      data = np.loadtxt(os.path.join(folder, name), delimiter=',', skiprows=1)
      turn = {}
      for rule, cols in (('flow', (1, 2)), ('eih', (3, 4)), ('newton', (5, 6))):
        p = periastra(data[:, cols])
        p = p[1:] if len(p) > 2 else p   #from the first closest approach of the stepped orbit, not the start
        turn[rule] = (p[-1] - p[0])/(len(p) - 1) - 2*math.pi
      lines.append('  %s: flow %.6e, EIH %.6e, Newton %.1e rad; (flow - Newton)/(EIH - Newton) %.6f, (EIH - Newton)/formula %.4f'
                   % (name[:-4], turn['flow'], turn['eih'], turn['newton'],
                      (turn['flow'] - turn['newton'])/(turn['eih'] - turn['newton']), (turn['eih'] - turn['newton'])/formula))
  print('\n'.join(lines))
  with open(os.path.join(folder, 'summary.log'), 'a') as f:
    f.write('\n'.join(lines) + '\n')


def stepped(pool, lines, folder, quick, how):
  ratios = (1.0,) if quick else (1.0, 0.25)
  steps = (100, 200) if quick else (STEPS, 2*STEPS)
  orbits = 1 if quick else ORBITS
  lines.append('part 2: the binary stepped through the %s spacetime, 2 solar masses, a = %.3g m (G M/(a c^2) ='
               ' %.0e), e = %.1f, %d orbits from periastron, RK4 at a fixed step; the flow\'s bodies against EIH\'s and Newton\'s stepped the same way'
               % (how, A, EPS, E, orbits))
  for ratio in ratios:
    for n in steps:
      runs = {rule: orbit(pool, ratio, n, orbits, rule, how) for rule in ('newton', 'eih', 'flow')}
      masses, period, _ = runs['flow']
      rel = {rule: np.array([s[0:2] - s[2:4] for _, s in run[2]]) for rule, run in runs.items()}
      off = np.linalg.norm(rel['flow'] - rel['eih'], axis=1)
      pn = np.linalg.norm(rel['eih'] - rel['newton'], axis=1)
      centre = np.array([(masses[0]*s[0:2] + masses[1]*s[2:4])/MTOTAL for _, s in runs['flow'][2]])
      ts = np.array([t for t, _ in runs['flow'][2]])
      turn = {}
      for rule in ('flow', 'eih', 'newton'):
        p = periastra(rel[rule])
        p = p[1:] if len(p) > 2 else p
        turn[rule] = (p[-1] - p[0])/(len(p) - 1) - 2*math.pi if len(p) > 1 else float('nan')
      formula = 6*math.pi*EPS/(1 - E*E)
      lines.append('  mass ratio %-4g %3d steps an orbit: the flow\'s orbit off EIH\'s by at most %.2e m, %.1e of the'
                   ' first post-Newtonian displacement (%.3g m at the end); periastron turned per orbit %.6e rad, EIH'
                   ' stepped %.6e, Newton stepped %.1e, GR\'s formula %.6e: (flow - Newton)/(EIH - Newton) %.6f;'
                   ' centre of mass moved %.2e m'
                   % (ratio, n, off.max(), off.max()/pn[-1], pn[-1], turn['flow'], turn['eih'], turn['newton'], formula,
                      (turn['flow'] - turn['newton'])/(turn['eih'] - turn['newton']),
                      np.linalg.norm(centre - centre[0], axis=1).max()))
      print(lines[-1], flush=True)
      if n == steps[-1] and ratio == ratios[-1]:
        viewer(folder, runs, masses, period, how)
      with open(os.path.join(folder, 'orbit_%s_ratio%g_steps%d.csv' % (how, ratio, n)), 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['t (s)', 'flow x (m)', 'flow y (m)', 'EIH x (m)', 'EIH y (m)', 'Newton x (m)', 'Newton y (m)',
                    'centre x (m)', 'centre y (m)'])
        for i, t in enumerate(ts):
          w.writerow(['%.6g' % t] + ['%.10g' % q for q in (*rel['flow'][i], *rel['eih'][i], *rel['newton'][i],
                                                          *centre[i])])


class SpaceFlow:
  """the carried flow's corrected spacetime as a flow for engine/backgrounds.py (flow(pos, region, t))"""

  def __init__(self, spacetime):
    self.spacetime = spacetime

  def flow(self, pos, region=None, t=0.0):
    return self.spacetime.flow(np.asarray(pos, float), t)


class Moving:
  """a body on a stepped path, read between the steps by cubic Hermite interpolation (for the background)"""

  def __init__(self, mass, ts, xs, vs):
    self.mass, self.GM = mass, G*mass
    self.ts, self.xs, self.vs = np.asarray(ts), np.asarray(xs), np.asarray(vs)
    self.pos = self.xs[0]
    self.moving = True

  def at(self, t):
    i = min(max(np.searchsorted(self.ts, t) - 1, 0), len(self.ts) - 2)
    h = self.ts[i + 1] - self.ts[i]
    q = (t - self.ts[i])/h
    x0, x1, v0, v1 = self.xs[i], self.xs[i + 1], self.vs[i]*h, self.vs[i + 1]*h
    return ((2*q**3 - 3*q**2 + 1)*x0 + (q**3 - 2*q**2 + q)*v0 + (-2*q**3 + 3*q**2)*x1 + (q**3 - q**2)*v1)

  def velocityAt(self, t):
    i = min(max(np.searchsorted(self.ts, t) - 1, 0), len(self.ts) - 2)
    q = (t - self.ts[i])/(self.ts[i + 1] - self.ts[i])
    return (1 - q)*self.vs[i] + q*self.vs[i + 1]

  pathVelocityAt = velocityAt

  def accelerationAt(self, t):
    i = min(max(np.searchsorted(self.ts, t) - 1, 0), len(self.ts) - 2)
    return (self.vs[i + 1] - self.vs[i])/(self.ts[i + 1] - self.ts[i])

  pathAccelerationAt = accelerationAt


def viewer(folder, runs, masses, period, how):
  """for the viewer: each body's path, stepped through the flow and by EIH, in the centre of mass's frame, over the
  flow of space round them (engine/carried.py's carried flow, corrected) through the first orbit"""
  sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
  from two_body_escapes import writeViewerFiles
  from engine.backgrounds import Backgrounds, box, LOG_LINE
  name = 'binaryThroughFlow'
  made = []
  colours = {'flow': ('#2a78d6', '#eb6834'), 'eih': ('#7a7a74', '#7a7a74')}
  for rule, title in (('flow', 'stepped through the flow'), ('eih', "by EIH's equations")):
    for k in range(2):
      path = os.path.join(folder, 'body %d, %s.csv' % (k + 1, title))
      with open(path, 'w') as f:
        f.write('t,pos_x,pos_y\n')
        for t, st in runs[rule][2]:
          f.write('%.9g,%.12g,%.12g\n' % (t, st[2*k], st[2*k + 1]))
      with open(path[:-4] + '.log', 'w') as f:
        f.write('a binary of %.2f and %.2f solar masses, a = %.3g m (G M/(a c^2) = %.0e), e = %.1f, from periastron:'
                ' body %d %s (each body\'s acceleration from rings of test particles round it, its own field averaged'
                ' away, in the %s spacetime)\n' % (masses[0]/MS, masses[1]/MS, A, EPS, E, k + 1, title, how)
                if rule == 'flow' else
                'the same binary, body %d %s from the same start: general relativity\'s two-body motion\n'
                % (k + 1, title))
        f.write('%s %s.backgrounds.json\n' % (LOG_LINE, name))
      made.append((path, colours[rule][k], 'solid' if rule == 'flow' else 'dashed'))
  ts = [t for t, _ in runs['flow'][2]]
  bodies = [Moving(masses[k], ts, [st[2*k:2*k + 2] for _, st in runs['flow'][2]],
                   [st[4 + 2*k:6 + 2*k] for _, st in runs['flow'][2]]) for k in range(2)]
  setC(C0)
  bg = Backgrounds()
  b = bg.add('The flow of space round the pair',
             'Space round the two bodies through their first orbit, flowing as the carried flow does: each body\'s '
             'inflow at the escape speed, carried along at the body\'s velocity, with the other body\'s tide in it, '
             'and its first post-Newtonian corrections (engine/carried.py FreeFallPN). Each region belongs to the body '
             'whose pull beats the other\'s tide there. The orbit is drawn in the frame of the pair\'s centre of '
             'mass.')
  edge = 1.6*A*(1 + E)
  b.field('the flow of space', SpaceFlow(Flow(bodies, lapse=True)), box(-edge, edge, -edge, edge, 36, 36),
          times=np.linspace(0, period, 25))
  bg.write(os.path.join(folder, name + '.backgrounds.json'))
  writeViewerFiles(folder, name, made, styles=lambda colour, style='solid': {'pos': [colour, style, colour]},
                   preferences={'showPathLegend': True, 'showFlow': True, 'showBodies': False})


def main():
  args = sys.argv[1:]
  if args[:1] == ['turns']:
    return turns(args[1])
  parts = [a for a in args if a in ('1', '2')] or ['1', '2']
  quick = '--quick' in args
  folder = os.path.join(LOG_DIR, 'modelChecks', 'binaryThroughFlow_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['integrator: RK4 at a fixed step (part 2); particle accelerations by fourth-order differences of the engine\'s'
           ' Hamiltonian (engine/metric.py); relativistic part by Richardson in 1/c^2 from c x %s; rings of %d points'
           ' at %d radii from %g to %g of the separation, fitted with r^%s' % (', '.join('%g' % s for s in SCALES),
                                                                           ANGLES, RADII[2], RADII[0], RADII[1], FIT)]
  with Pool(10) as pool:
    if '1' in parts:
      instant(pool, lines, folder)
    if '2' in parts:
      stepped(pool, lines, folder, quick, 'gr' if '--carried' in args else 'river')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
