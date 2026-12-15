"""
stage 4 of notes/moving-streams-design.md, streams off circles. each body's stream is worked out from the body's own
path, for bodies on any orbit, and light past Jupiter on an ellipse is carried by either stream, changing from one to
the other by the rule of the design note's step 2

a body's stream is the flow whose clocks all reach the body showing harmonic time: its action S_k is 0 all along the
body's path, and it keeps the Hamilton-Jacobi equation dS/dt = |grad S|^2/2 - Phi, Phi = sum GM/r (positive), the flow
being u = -grad S and the stream's time T_k = t + S_k/c^2. its paths are the flow's, run back in time from the body:
one arrives at the body at each time and from each direction. S being 0 along the body's path, the paths arrive with
H - p.V = 0 (V the body's velocity, H = |p|^2/2 - Phi, p = u), which near the body is |w|^2/2 = Phi + |V|^2/2 - A.d,
w = u - V the flow relative to the body, d the place from it and A its acceleration. on circles this is the turning
flow with Jacobi's constant 0 (engine/turning.py), which stage 2's streams were. near the body S is the action of a
body's own inflow, with |w|^2 = 2 GM/r + 2 E and E = U_other + |V|^2/2 the energy of the other bodies' pull and the
body's motion, less V.d (inflowAction)

each stream is kept as that near part, worked out exactly, and the rest R = S - S_near fitted by least squares to its
own paths (S and its gradient, as studies/streams_turning.py's StripAction does for the Sun's stream on circles): round
the body, a Chebyshev series in log distance of Fourier series in angle; along the light, Chebyshev series in x and y
in boxes. each fit is made at three moments across the light's crossing and taken between them by the quadratic
through all three, the places measured from the body, which moves with them. the flow is minus the fit's gradient, so
it has no curl, and its time's rate at a fixed place is the fit's, so the stream's clock and its flow agree exactly

the paths start 1000 km from Jupiter's centre and a million km from the Sun's, by the arrival condition carried out
that far (launch), and are followed back by fourth-order Runge-Kutta in places and velocities measured from the body,
at steps of 0.001 of the time to the nearest body at the speed relative to it (0.0005 within 1e8 m of Jupiter and
1e10 m of the Sun). in coordinates from the Sun, the places' rounding alone would put the paths' Jacobi constant off
by thousands of m^2/s^2. 15% of each family's paths are held back, and each fit is checked against them

the test is studies/streams_turning.py's (stage 2's), from studies/light_two_rays.py: the angle between a ray passing
Jupiter at 1 or 10 R_J and one passing it at 100 R_J, as one observer measures both, moving with its stream's flow when
the reference ray arrives, with the emitters and the observer 0.6 AU either side of Jupiter, less general relativity's
angle for the same observer. by the midpoint rule, at steps of 0.002, 0.001 and 0.0005 of the distance to the nearest
body, and extrapolated to no step from the last two. each stream in two forms, as in stage 2: the exact form, general
relativity's first post-Newtonian metric written in the stream's own time (FreeFallPN, its lapse kept, the time's rate
the fit's own, so that it is general relativity in some time however well the fit follows the true stream), and the
flow form, One Potential's flow model with space curved (model 3.2) on the stream's flow. light changes stream by the
rule (engine/metric.py crossClock). the carriers are stage 2's, less one potential's seam, which has no meaning off
circles

what to expect (the runs of 15 December 2026): whichever stream carries the light, the angle the same to within about
0.06 uas, on circles and on the ellipse, in both forms; stage 2's carriers, on circles, agreed to within 0.17 uas.
in the exact form every carrier within 0.05 uas of general relativity; in the flow form, model 3.2's own error, about
+0.8 uas at 1 R_J on circles and +0.95 on the ellipse, and +0.1 at 10 R_J. extrapolated from the two coarser steps
instead, the carriers agree to within 0.07 uas on circles but only 0.16 uas on the ellipse. building the streams takes
about 6 minutes on circles and 16 on the ellipse, on one process; the rays, both forms, every carrier and the three
steps, took 80 minutes on circles on 4 processes and 73 on the ellipse on 5, on a machine another study was also
using, so perhaps 30 to 40 minutes on 8 free processes

settings (environment variables, or KEY=value arguments):
  STREAMS4_ORBIT     ellipse, Jupiter on studies/eccentric_light.py's ellipse with the Sun held still, passing
                     periastron as the light passes it; or circle, the Sun and Jupiter on stage 2's circles (ellipse)
  STREAMS4_ECC       the ellipse's eccentricity (0.5)
  STREAMS4_FITS      a streams file (streams.npz) from an earlier run of the same orbit, to use instead of building them
  STREAMS4_FORMS     the forms, of exact and flow (both)
  STREAMS4_CARRIERS  only the carriers whose names contain one of these, comma-separated (all)
  STREAMS4_STEPS     the steps (0.002,0.001,0.0005)
  STREAMS4_RAYS      the rays' distances from Jupiter in R_J, among them the reference ray's (1,10,100)
  STREAMS4_DENSE     each box's family of paths: this many times before arrival, and this many directions at each (80)
  STREAMS4_WORKERS   processes for the rays (8)
  STREAMS4_FOLDER    where the run goes (logs/streamsEccentric/streamsEccentric_<datetime>)
it writes build.log (the streams' building and their checks), streams.npz (the fitted streams), rays.log (each ray at
each step) and summary.log
run: python3 studies/streams_eccentric.py
"""
import math
import os
import sys
import time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body
from engine.metric import FlowSpacetime, PostNewtonian, bodyVelocityAt
from engine.carried import FreeFallPN
from engine.constants import AU, C, G, MS

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
_argv, sys.argv = sys.argv, sys.argv[:1]     #light_two_rays.py reads the ray length and the step from its arguments
import light_two_rays as lr
import streams_turning as st
sys.argv = _argv

ORBIT = os.environ.get('STREAMS4_ORBIT', 'ellipse')
ECC = float(os.environ.get('STREAMS4_ECC', '0.5'))
SUN, JUPITER = 0, 1
H = lr.H                                   #the rays' ends, 0.6 AU either side of Jupiter
CROSSING = 2*H/C                           #the light's time from its emitters to the observer
NODES = (-0.05*CROSSING, 0.5*CROSSING, 1.05*CROSSING)   #the moments at which each stream is fitted


class Kepler(Body):
  """studies/eccentric_light.py's: a body on an ellipse round a fixed one of mass central at the origin, passing
  periastron (rp along +x) at t0. (copied: importing that study sets light_two_rays.py's H to 0.3 AU)"""

  def __init__(self, mass, central, rp, e, t0):
    super().__init__(mass, rp, 0.0)
    self.GMc = G*(central + mass)
    self.e, self.t0 = e, t0
    self.a = rp/(1 - e)
    self.n = math.sqrt(self.GMc/self.a**3)

  last = (None, None)

  def anomaly(self, t):
    """the eccentric anomaly at t (the last one kept: a ray's step asks at one time many times)"""
    if t == self.last[0]:
      return self.last[1]
    m = self.n*(t - self.t0)
    E = m + self.e*math.sin(m)
    for _ in range(30):
      E -= (E - self.e*math.sin(E) - m)/(1 - self.e*math.cos(E))
    self.last = (t, E)
    return E

  def at(self, t):
    E = self.anomaly(t)
    return np.array([self.a*(math.cos(E) - self.e), self.a*math.sqrt(1 - self.e**2)*math.sin(E)])

  def velocityAt(self, t):
    E = self.anomaly(t)
    dE = self.n/(1 - self.e*math.cos(E))
    return np.array([-self.a*math.sin(E)*dE, self.a*math.sqrt(1 - self.e**2)*math.cos(E)*dE])

  pathVelocityAt = velocityAt

  def accelerationAt(self, t):
    x = self.at(t)
    return -self.GMc*x/(x @ x)**1.5

  pathAccelerationAt = accelerationAt

  @property
  def moving(self):
    return True


def bodies(orbit=ORBIT, e=ECC):
  """the Sun and Jupiter: on stage 2's circles round their centre of mass, or the Sun held at the origin and Jupiter on
  stage 3's ellipse (studies/eccentric_light.py), at periastron (XJ, 0) when the light passes, at T0"""
  if orbit == 'circle':
    return lr.bodies(st.GR_CASE)
  if orbit == 'ellipse':
    return [Body(MS), Kepler(lr.MJ, MS, lr.XJ, e, lr.T0)]
  raise ValueError('STREAMS4_ORBIT is circle or ellipse, not %r' % orbit)


class Motion:
  """the bodies' places, velocities and accelerations at many times at once"""

  def __init__(self, bodies):
    self.bodies = list(bodies)
    self.GM = np.array([b.GM for b in self.bodies])

  def state(self, i, t):
    b, t = self.bodies[i], np.asarray(t, float)
    if isinstance(b, Kepler):
      m = b.n*(t - b.t0)
      E = m + b.e*np.sin(m)
      for _ in range(8):
        E = E - (E - b.e*np.sin(E) - m)/(1 - b.e*np.cos(E))
      c, s = np.cos(E), np.sin(E)
      q = math.sqrt(1 - b.e**2)
      x = np.stack([b.a*(c - b.e), b.a*q*s], -1)
      rate = b.n/(1 - b.e*c)
      v = np.stack([-b.a*s*rate, b.a*q*c*rate], -1)
      r3 = np.sum(x*x, -1)**1.5
      return x, v, -b.GMc*x/r3[..., None]
    if b.circling:
      W = b.circling
      c, s = np.cos(W*t), np.sin(W*t)
      x = np.stack([c*b.pos[0] - s*b.pos[1], s*b.pos[0] + c*b.pos[1]], -1)
      v = W*np.stack([-x[..., 1], x[..., 0]], -1)
      return x, v, -W*W*x
    if b.moving:
      raise ValueError('only bodies held still, circling or on a Kepler ellipse')
    x = np.broadcast_to(np.array(b.pos, float), t.shape + (2,)).copy()
    return x, np.zeros_like(x), np.zeros_like(x)

  def others(self, k, x, t):
    """the potential (positive) and the pull at the places x, times t, of every body but k"""
    U, g = np.zeros(len(x)), np.zeros_like(x)
    for i in range(len(self.bodies)):
      if i != k:
        e = x - self.state(i, t)[0]
        r2 = np.sum(e*e, -1)
        r = np.sqrt(r2)
        U += self.GM[i]/r
        g -= (self.GM[i]/(r2*r))[:, None]*e
    return U, g

  def othersRate(self, k, t):
    """how fast the other bodies' potential changes at body k, following it"""
    z, V, _ = self.state(k, t)
    rate = np.zeros(len(z))
    for i in range(len(self.bodies)):
      if i != k:
        zi, Vi, _ = self.state(i, t)
        e = z - zi
        rate += self.GM[i]*np.sum(e*(Vi - V), -1)/np.sum(e*e, -1)**1.5
    return rate

  def energy(self, k, t):
    """E = U_other + |V|^2/2 at body k, and its rate"""
    z, V, A = self.state(k, t)
    return self.others(k, z, t)[0] + np.sum(V*V, -1)/2, self.othersRate(k, t) + np.sum(V*A, -1)


def inflowAction(GM, E, r):
  """the integral of sqrt(2 GM/rho + 2 E) from 0 to r, the action of a body's own inflow with the energy E relative
  to it (E > 0), and its derivative in E, the integral of 1/sqrt(2 GM/rho + 2 E), the time to fall from r"""
  a, b = 2*GM, 2*E
  z = np.sqrt(b*r/a)
  root = np.sqrt(1 + z*z)
  return a/np.sqrt(b)*(np.arcsinh(z) + z*root), a/b**1.5*(z*root - np.arcsinh(z))


def launch(motion, k, ta, theta, r0):
  """body k's paths arriving at it at the times ta from the directions theta (arrays): each one's place d and
  velocity w relative to the body, and its action S, at r0 from it. the arrival condition H - p.V = 0 carried out to
  r0 over the fall from there, tau: |w|^2/2 = Phi + |V|^2/2 - A.d + tau (dU_other/dt + A.V), and S the inflow's action
  less V.d, with (3/5) tau (g_other - A).d for the uniform pull the body does not share (on circles, none)"""
  z, V, A = motion.state(k, ta)
  n = np.stack([np.cos(theta), np.sin(theta)], -1)
  d = r0*n
  GM = motion.GM[k]
  tau = (2/3)*r0**1.5/math.sqrt(2*GM)
  Uz, gz = motion.others(k, z, ta)
  Ux, _ = motion.others(k, z + d, ta)
  E = Uz + np.sum(V*V, -1)/2
  half = GM/r0 + Ux + np.sum(V*V, -1)/2 - np.sum(A*d, -1) + tau*(motion.othersRate(k, ta) + np.sum(A*V, -1))
  w = -np.sqrt(2*half)[:, None]*n
  S = inflowAction(GM, E, r0)[0] - np.sum(V*d, -1) + 0.6*tau*np.sum((gz - A)*d, -1)
  return d, w, S


def run(motion, k, d, w, S, ta, nodes, h=1e-3, near=0.0, hNear=5e-4):
  """body k's paths run back in time from ta, each recorded at every node time below its ta. returns, for each node,
  (mask, d, w, S, nearest): place and velocity relative to body k, action, and the least distance from another body
  between the node and ta. the paths are followed relative to the body, whose own pull is worked out from d: at 1e6 m
  from Jupiter, 7.8e11 m from the Sun, the place itself would keep d only to 1e-4 m. RK4 in time, each step h (hNear
  within near of the body) of the time to the nearest body at the speed relative to it, cut to land on the nodes"""
  d, w, S, t = d.copy(), w.copy(), S.copy(), np.array(ta, float)
  nodes = sorted(nodes, reverse=True)
  out = [[np.zeros(len(t), bool), np.zeros_like(d), np.zeros_like(d), np.zeros(len(t)), np.zeros(len(t))]
         for _ in nodes]
  nxt = np.zeros(len(t), int)
  for j, tn in enumerate(nodes):                     #skip the nodes at or after each path's arrival
    nxt = np.where((tn >= t) & (nxt == j), j + 1, nxt)
  nearest = np.full(len(t), np.inf)
  GM = motion.GM[k]
  others = [i for i in range(len(motion.bodies)) if i != k]

  def rates(d, w, t):
    z, V, A = motion.state(k, t)
    r2 = np.sum(d*d, -1)
    r = np.sqrt(r2)
    U, g = motion.others(k, z + d, t)
    v = V + w
    return w, g - (GM/(r2*r))[:, None]*d - A, -(np.sum(v*v, -1)/2 + U + GM/r)

  live = nxt < len(nodes)
  nodeTimes = np.array(nodes)
  while live.any():
    idx = np.where(live)[0]
    di, wi, ti = d[idx], w[idx], t[idx]
    r = np.linalg.norm(di, axis=-1)
    scale = r/np.maximum(np.linalg.norm(wi, axis=-1), 1.0)
    z, V, _ = motion.state(k, ti)
    for i in others:
      zo, Vo, _ = motion.state(i, ti)
      far = np.linalg.norm(z + di - zo, axis=-1)
      nearest[idx] = np.minimum(nearest[idx], far)
      scale = np.minimum(scale, far/np.maximum(np.linalg.norm(V + wi - Vo, axis=-1), 1.0))
    step = np.where(r < near, hNear, h)*scale
    target = nodeTimes[nxt[idx]]
    landing = ti - target <= step
    dt = np.where(landing, target - ti, -step)
    k1 = rates(di, wi, ti)
    k2 = rates(di + dt[:, None]/2*k1[0], wi + dt[:, None]/2*k1[1], ti + dt/2)
    k3 = rates(di + dt[:, None]/2*k2[0], wi + dt[:, None]/2*k2[1], ti + dt/2)
    k4 = rates(di + dt[:, None]*k3[0], wi + dt[:, None]*k3[1], ti + dt)
    d[idx] = di + dt[:, None]/6*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0])
    w[idx] = wi + dt[:, None]/6*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1])
    S[idx] = S[idx] + dt/6*(k1[2] + 2*k2[2] + 2*k3[2] + k4[2])
    t[idx] = np.where(landing, target, ti + dt)
    for p in idx[landing]:
      rec = out[nxt[p]]
      rec[0][p], rec[1][p], rec[2][p], rec[3][p], rec[4][p] = True, d[p], w[p], S[p], nearest[p]
      nxt[p] += 1
    live = nxt < len(nodes)
  return {tn: tuple(r) for tn, r in zip(nodes, out)}


def fourier(theta, m):
  """1, cos theta, sin theta, ... cos m theta, sin m theta at the angles theta, and their derivatives"""
  F, D = np.ones((len(theta), 2*m + 1)), np.zeros((len(theta), 2*m + 1))
  for j in range(1, m + 1):
    c, s = np.cos(j*theta), np.sin(j*theta)
    F[:, 2*j - 1], F[:, 2*j] = c, s
    D[:, 2*j - 1], D[:, 2*j] = -j*s, j*c
  return F, D


class PolarFit:
  """R round a body, at d from it: a Chebyshev series in log distance (rlo to rhi) of Fourier series in angle"""

  def __init__(self, rlo, rhi, degree, harmonics):
    self.rlo, self.rhi, self.degree, self.harmonics = rlo, rhi, degree, harmonics
    self.uc, self.uh = math.log(rlo*rhi)/2, math.log(rhi/rlo)/2

  def covers(self, d):
    r = np.linalg.norm(d, axis=-1)
    return (r >= self.rlo) & (r <= self.rhi)

  def design(self, d):
    r = np.linalg.norm(d, axis=-1)
    th = np.arctan2(d[:, 1], d[:, 0])
    T, Dt = st.chebyshev((np.log(r) - self.uc)/self.uh, self.degree)
    F, Df = fourier(th, self.harmonics)
    rows = lambda a, b: np.einsum('si,sj->sij', a, b).reshape(len(r), -1)
    return r, th, rows(T, F), rows(Dt/self.uh, F), rows(T, Df)

  def fit(self, d, R, gR):
    """least squares to R and to its gradient times r, along and across the radius"""
    r, th, A0, Au, At = self.design(d)
    c, s = np.cos(th), np.sin(th)
    rhs = np.concatenate([R, r*(gR[:, 0]*c + gR[:, 1]*s), r*(-gR[:, 0]*s + gR[:, 1]*c)])
    return np.linalg.lstsq(np.vstack([A0, Au, At]), rhs, rcond=None)[0]

  def values(self, coefs, d):
    """R and its gradient at the places d (n, 2), for each set of coefficients (m, K): (m, n) and (m, n, 2)"""
    r, th, A0, Au, At = self.design(d)
    c, s = np.cos(th), np.sin(th)
    R, Ru, Rt = coefs @ A0.T, coefs @ Au.T, coefs @ At.T
    return R, np.stack([(Ru*c - Rt*s)/r, (Ru*s + Rt*c)/r], -1)


class BoxFit:
  """R in a box of places d from the body, x0 to x1 and y0 to y1: a Chebyshev series in x and y"""

  def __init__(self, x0, x1, y0, y1, degrees=(20, 32)):
    self.box, self.degrees = (x0, x1, y0, y1), degrees
    self.cx, self.hx, self.cy, self.hy = (x0 + x1)/2, (x1 - x0)/2, (y0 + y1)/2, (y1 - y0)/2

  def covers(self, d):
    x0, x1, y0, y1 = self.box
    return (d[:, 0] >= x0) & (d[:, 0] <= x1) & (d[:, 1] >= y0) & (d[:, 1] <= y1)

  def design(self, d):
    Tx, Dx = st.chebyshev((d[:, 0] - self.cx)/self.hx, self.degrees[0])
    Ty, Dy = st.chebyshev((d[:, 1] - self.cy)/self.hy, self.degrees[1])
    rows = lambda a, b: np.einsum('si,sj->sij', a, b).reshape(len(d), -1)
    return rows(Tx, Ty), rows(Dx, Ty), rows(Tx, Dy)

  def fit(self, d, R, gR):
    """least squares to R and to its gradient times the box's half-widths"""
    A0, Ax, Ay = self.design(d)
    rhs = np.concatenate([R, self.hx*gR[:, 0], self.hy*gR[:, 1]])
    return np.linalg.lstsq(np.vstack([A0, Ax, Ay]), rhs, rcond=None)[0]

  def values(self, coefs, d):
    A0, Ax, Ay = self.design(d)
    return coefs @ A0.T, np.stack([(coefs @ Ax.T)/self.hx, (coefs @ Ay.T)/self.hy], -1)


def lagrange(nodes, t):
  """the quadratic (or higher) through the nodes: each node's weight at t, and its rate"""
  n = len(nodes)
  w, dw = np.zeros(n), np.zeros(n)
  for i in range(n):
    others = [nodes[j] for j in range(n) if j != i]
    den = np.prod([nodes[i] - o for o in others])
    w[i] = np.prod([t - o for o in others])/den
    dw[i] = sum(np.prod([t - o for o in others if o != skip]) for skip in others)/den
  return w, dw


class Stream:
  """
  body k's stream: S = S_near + R, S_near = inflowAction(GM, E(t), r) - V(t).d, with d = x - z_k(t), and R fitted at
  each node time, round the body (within the polar fit's reach, and inside rswitch) and in boxes beyond; R and its
  rate at a fixed d from the quadratic through the nodes
  """

  def __init__(self, motion, k, nodes, parts, rswitch=np.inf):
    """parts: [(fit, coefs per node)], the polar fit first if there is one"""
    self.motion, self.k, self.nodes, self.parts, self.rswitch = motion, k, tuple(nodes), parts, rswitch

  def at(self, x, t):
    """S, its gradient and its rate at a fixed place, at the places x (n, 2), time t: (n,), (n, 2), (n,); nan where no
    part of the fit reaches"""
    m, k = self.motion, self.k
    z, V, A = (a[0] for a in m.state(k, np.array([t])))
    E, Erate = (a[0] for a in m.energy(k, np.array([t])))
    d = x - z
    r = np.linalg.norm(d, axis=-1)
    action, fall = inflowAction(m.GM[k], E, r)
    speed = np.sqrt(2*m.GM[k]/r + 2*E)
    S, grad, rate = action - d @ V, (speed/r)[:, None]*d - V, fall*Erate - d @ A     #S_near's, its rate at fixed d
    w, dw = lagrange(self.nodes, t)
    done = np.zeros(len(x), bool)
    for j, (fit, coefs) in enumerate(self.parts):
      use = ~done & fit.covers(d)
      if isinstance(fit, PolarFit):
        use &= r <= self.rswitch
      if not use.any():
        continue
      R, gR = fit.values(coefs, d[use])
      S[use] += w @ R
      grad[use] += np.einsum('m,mnj->nj', w, gR)
      rate[use] += dw @ R
      done |= use
    S[~done], grad[~done], rate[~done] = np.nan, np.nan, np.nan
    #the rate at a fixed place, the fit's places d moving with the body
    return S, grad, rate - grad @ V

  def prepared(self, t):
    """what one time shares (the light asks for the flow at a few points at each of a few times): the body's place,
    velocity and acceleration, E and its rate, and each part's coefficients and their rate at t"""
    cache = self.__dict__.setdefault('times', {})
    if t not in cache:
      m, k = self.motion, self.k
      z, V, A = (a[0] for a in m.state(k, np.array([t])))
      E, Erate = (a[0] for a in m.energy(k, np.array([t])))
      w, dw = lagrange(self.nodes, t)
      parts = []
      for fit, coefs in self.parts:
        shape = ((fit.degree + 1, 2*fit.harmonics + 1) if isinstance(fit, PolarFit)
                 else (fit.degrees[0] + 1, fit.degrees[1] + 1))
        parts.append((fit, (w @ coefs).reshape(shape), (dw @ coefs).reshape(shape)))
      if len(cache) > 8:
        cache.clear()
      cache[t] = (z, V, A, E, Erate, parts)
    return cache[t]

  def point(self, x, t):
    """at for one place, quickly: S, its gradient and its rate at the fixed place x, or None where no part reaches"""
    z, V, A, E, Erate, parts = self.prepared(t)
    GM = self.motion.GM[self.k]
    d = x - z
    r = math.sqrt(d @ d)
    action, fall = inflowAction(GM, E, r)
    speed = math.sqrt(2*GM/r + 2*E)
    S, grad, rate = action - d @ V, (speed/r)*d - V, fall*Erate - d @ A
    for fit, C, Ct in parts:
      if isinstance(fit, PolarFit):
        if not (fit.rlo <= r <= fit.rhi and r <= self.rswitch):
          continue
        T, D = st.basis((math.log(r) - fit.uc)/fit.uh, fit.degree)
        c, s = d[0]/r, d[1]/r
        e = np.cumprod(np.full(fit.harmonics, complex(c, s)))
        F = np.concatenate([[1.0], np.stack([e.real, e.imag], -1).ravel()])
        m = np.arange(1, fit.harmonics + 1)
        Fd = np.concatenate([[0.0], np.stack([-m*e.imag, m*e.real], -1).ravel()])
        CF = C @ F
        Ru, Rt = (D @ CF)/fit.uh, T @ (C @ Fd)
        S += T @ CF
        grad = grad + np.array([Ru*c - Rt*s, Ru*s + Rt*c])/r
        rate += T @ (Ct @ F)
      else:
        x0, x1, y0, y1 = fit.box
        if not (x0 <= d[0] <= x1 and y0 <= d[1] <= y1):
          continue
        Tx, Dx = st.basis((d[0] - fit.cx)/fit.hx, fit.degrees[0])
        Ty, Dy = st.basis((d[1] - fit.cy)/fit.hy, fit.degrees[1])
        CT = C @ Ty
        S += Tx @ CT
        grad = grad + np.array([(Dx @ CT)/fit.hx, (Tx @ (C @ Dy))/fit.hy])
        rate += Tx @ (Ct @ Ty)
      return S, grad, rate - grad @ V
    return None

  def save(self):
    out = {'k': self.k, 'nodes': np.array(self.nodes), 'rswitch': self.rswitch}
    for j, (fit, coefs) in enumerate(self.parts):
      if isinstance(fit, PolarFit):
        out['part%d' % j] = np.array(['polar', fit.rlo, fit.rhi, fit.degree, fit.harmonics], dtype=object)
      else:
        out['part%d' % j] = np.array(['box'] + list(fit.box) + list(fit.degrees), dtype=object)
      out['coefs%d' % j] = coefs
    return out


#the boxes along the light, x and y (AU) from Jupiter when the light passes it: the light runs from 0.6 AU before
#Jupiter to 0.6 AU beyond it, within 0.05 AU of it across, and the observer is 0.048 AU across. the Sun's stream is
#fitted from 0.08 AU of Jupiter, as in stage 2 (it carries the light only beyond 0.1 AU of Jupiter, and its paths that
#pass within 0.03 AU of Jupiter are left out: Jupiter turns them across the others), Jupiter's from 0.06 AU, inside the
#reach of its polar fit (0.1 AU), which takes over from it within RSWITCH
SUN_BOXES = (((-0.06, 0.06), (-0.64, -0.08)), ((-0.02, 0.06), (0.08, 0.64)))
JUPITER_BOXES = (((-0.06, 0.06), (-0.64, -0.06)), ((-0.02, 0.06), (0.06, 0.64)))
RSWITCH = 0.09*AU
CLOSEST = 0.03*AU
SETTINGS = {
  #body: launch distance r0 (m), steps h and hNear within near (m), polar fit (rlo, rhi, degree, harmonics) or None
  JUPITER: dict(r0=1e6, h=1e-3, hNear=5e-4, near=1e8, polar=(3e7, 0.1*AU, 24, 12), angles=80, times=80,
                tauLo=60.0, tauHi=1.2e6, boxes=JUPITER_BOXES),
  SUN: dict(r0=1e9, h=1e-3, hNear=5e-4, near=1e10, polar=None, boxes=SUN_BOXES),
}
DENSE = int(os.environ.get('STREAMS4_DENSE', '80'))      #each box's family: DENSE times and DENSE angles at each


def boxesFrom(motion, k, boxes):
  """the boxes in places d from body k: x and y from Jupiter when the light passes it (lr.T0), less body k's place then"""
  t0 = np.array([lr.T0])
  off = motion.state(JUPITER, t0)[0][0] - motion.state(k, t0)[0][0]
  return [(off[0] + x0*AU, off[0] + x1*AU, off[1] + y0*AU, off[1] + y1*AU) for (x0, x1), (y0, y1) in boxes]


def relative(motion, k, t, d, w, S):
  """R = S - S_near and its gradient, at places d from body k, velocities w relative to it, time t"""
  E = motion.energy(k, np.array([t]))[0][0]
  V = motion.state(k, np.array([t]))[1][0]
  r = np.linalg.norm(d, axis=-1)
  return S - (inflowAction(motion.GM[k], E, r)[0] - d @ V), -w - (np.sqrt(2*motion.GM[k]/r + 2*E)/r)[:, None]*d


def survey(motion, k, boxes, cfg, thetas, taus, node, log):
  """which arrival directions reach each box, for each time before arrival: a coarse family's paths at the middle
  node, and for each of its times the range of directions that land in the box, widened by two columns each way, and
  a time more each way, so that the family made from it covers the box to its edges"""
  TA, TH = np.meshgrid(node + taus, thetas, indexing='ij')
  d0, w0, S0 = launch(motion, k, TA.ravel(), TH.ravel(), cfg['r0'])
  mask, d, _, _, nearest = run(motion, k, d0, w0, S0, TA.ravel(), [node], h=2*cfg['h'], near=cfg['near'],
                               hNear=2*cfg['hNear'])[node]
  out = []
  for x0, x1, y0, y1 in boxes:
    inside = (mask & (d[:, 0] >= x0) & (d[:, 0] <= x1) & (d[:, 1] >= y0) & (d[:, 1] <= y1)
              & (nearest >= (CLOSEST if k == SUN else 0.0))).reshape(TA.shape)
    step = thetas[1] - thetas[0]
    hit = [i for i in range(len(taus)) if inside[i].any()]
    rows = [(taus[i], thetas[inside[i]].min() - 2*step, thetas[inside[i]].max() + 2*step) for i in hit]
    if hit[0] > 0:
      rows.insert(0, (taus[hit[0] - 1],) + rows[0][1:])
    if hit[-1] < len(taus) - 1:
      rows.append((taus[hit[-1] + 1],) + rows[-1][1:])
    log('  body %d, box x %.3g to %.3g AU, y %.3g to %.3g AU: %d of the %d surveyed paths land in it, at %d times'
        % (k, x0/AU, x1/AU, y0/AU, y1/AU, inside.sum(), inside.size, len(hit)))
    out.append(np.array(rows))
  return out


def boxFamily(rows, n):
  """n times (log-spaced between the surveyed ones that reach the box) and n directions at each, spread over the
  directions that reach it then"""
  tau = np.exp(np.linspace(math.log(rows[0, 0]), math.log(rows[-1, 0]), n))
  lo = np.interp(np.log(tau), np.log(rows[:, 0]), rows[:, 1])
  hi = np.interp(np.log(tau), np.log(rows[:, 0]), rows[:, 2])
  frac = (np.arange(n) + 0.5)/n
  return np.repeat(tau, n), (lo[:, None] + (hi - lo)[:, None]*frac[None, :]).ravel()


def fitBoxes(motion, k, cfg, nodes, log, seed=1):
  """body k's stream in its boxes: a survey, then each box's own family of paths, fitted at each node. returns the
  parts [(BoxFit, coefs per node)] and the paths held out, per node"""
  boxes = boxesFrom(motion, k, cfg['boxes'])
  mid = nodes[len(nodes)//2]
  if k == JUPITER:
    thetas = 2*math.pi*np.arange(360)/360
    taus = np.exp(np.linspace(math.log(5e4), math.log(1.5e7), 80))
  else:
    #the Sun's paths come nearly straight in: the times from the boxes' nearest and furthest corners, by a radial fall
    zJ = motion.state(JUPITER, np.array([mid]))[0][0] - motion.state(k, np.array([mid]))[0][0]
    toward = math.atan2(zJ[1], zJ[0])
    corners = [math.hypot(X, Y) for b in boxes for X in b[:2] for Y in b[2:]]
    fall = lambda R: (2/3)*R**1.5/math.sqrt(2*motion.GM[k])
    thetas = toward + np.linspace(-0.2, 0.2, 241)
    taus = np.exp(np.linspace(math.log(0.98*fall(min(corners))), math.log(1.02*fall(max(corners))), 60))
  parts, held = [], {tn: [] for tn in nodes}
  rng = np.random.default_rng(seed)
  for box, rows in zip(boxes, survey(motion, k, boxes, cfg, thetas, taus, mid, log)):
    tau, theta = boxFamily(rows, DENSE)
    ta = mid + tau
    d0, w0, S0 = launch(motion, k, ta, theta, cfg['r0'])
    got = run(motion, k, d0, w0, S0, ta, nodes, h=cfg['h'], near=cfg['near'], hNear=cfg['hNear'])
    fit = BoxFit(*box)
    coefs = []
    hold = rng.random(len(ta)) < 0.15
    for tn in nodes:
      mask, d, w, S, nearest = got[tn]
      ok = mask & fit.covers(d) & (nearest >= (CLOSEST if k == SUN else 0.0))
      R, gR = relative(motion, k, tn, d, w, S)
      use = ok & ~hold
      coefs.append(fit.fit(d[use], R[use], gR[use]))
      held[tn].append((d[ok & hold], w[ok & hold], S[ok & hold]))
      #how well the paths cover the box: the furthest any point of a 25 by 49 grid over it is from a path fitted
      x0, x1, y0, y1 = box
      gx, gy = np.meshgrid(np.linspace(x0, x1, 25), np.linspace(y0, y1, 49))
      grid = np.stack([gx.ravel(), gy.ravel()], -1)
      gap = max(np.min(np.linalg.norm(grid[i:i + 100, None, :] - d[use][None, :, :], axis=-1), axis=1).max()
                for i in range(0, len(grid), 100))
      log('    node %.0f s: %d of its %d paths in the box, fitted to %d; no point of it further than %.3g AU from'
          ' one' % (tn, ok.sum(), len(ta), use.sum(), gap/AU))
    parts.append((fit, np.array(coefs)))
  return parts, held


def fitPolar(motion, k, cfg, nodes, log, seed=1):
  """body k's stream round it: at each node, paths arriving over the next tauHi from every direction"""
  pf = PolarFit(*cfg['polar'])
  coefs, held = [], {}
  rng = np.random.default_rng(seed)
  n, m = cfg['angles'], cfg['times']
  for tn in nodes:
    taus = np.exp(np.linspace(math.log(cfg['tauLo']), math.log(cfg['tauHi']), m))
    TA, J = np.meshgrid(tn + taus, np.arange(n), indexing='ij')
    TH = 2*math.pi*(J + (0.618034*np.arange(m)[:, None]) % 1)/n          #each time's directions staggered
    TA, TH = TA.ravel(), TH.ravel()
    d0, w0, S0 = launch(motion, k, TA, TH, cfg['r0'])
    mask, d, w, S, _ = run(motion, k, d0, w0, S0, TA, [tn], h=cfg['h'], near=cfg['near'], hNear=cfg['hNear'])[tn]
    ok = mask & pf.covers(d)
    R, gR = relative(motion, k, tn, d, w, S)
    hold = ok & (rng.random(len(ok)) < 0.15)
    use = ok & ~hold
    coefs.append(pf.fit(d[use], R[use], gR[use]))
    held[tn] = [(d[hold], w[hold], S[hold])]
    log('  body %d round it, node %.0f s: %d of %d paths within %.3g to %.3g m, fitted to %d'
        % (k, tn, ok.sum(), len(TA), pf.rlo, pf.rhi, use.sum()))
  return (pf, np.array(coefs)), held


def build(motion, k, nodes=NODES, log=print):
  """body k's stream, fitted, and its checks on the paths held out: for each node, the most its flow is off theirs
  (m/s), its S (m^2/s), and how far it is from keeping Hamilton-Jacobi (of c^2)"""
  cfg = SETTINGS[k]
  parts, held = [], {tn: [] for tn in nodes}
  if cfg['polar']:
    part, h = fitPolar(motion, k, cfg, nodes, log)
    parts.append(part)
    for tn in nodes:
      held[tn] += h[tn]
  boxParts, h = fitBoxes(motion, k, cfg, nodes, log)
  parts += boxParts
  for tn in nodes:
    held[tn] += h[tn]
  stream = Stream(motion, k, nodes, parts, RSWITCH if cfg['polar'] else np.inf)
  checks = []
  for tn in nodes:
    z, V, _ = (a[0] for a in motion.state(k, np.array([tn])))
    d = np.concatenate([a for a, _, _ in held[tn]])
    w = np.concatenate([b for _, b, _ in held[tn]])
    S = np.concatenate([c for _, _, c in held[tn]])
    x = z + d
    Sf, gf, rate = stream.at(x, tn)
    ok = np.isfinite(Sf)
    Phi = motion.others(-1, x[ok], np.full(ok.sum(), tn))[0]
    checks.append((tn, int(ok.sum()), float(np.max(np.linalg.norm(-gf[ok] - (V + w[ok]), axis=-1))),
                   float(np.max(np.abs(Sf[ok] - S[ok]))),
                   float(np.max(np.abs(rate[ok] - (np.sum(gf[ok]**2, -1)/2 - Phi))))/C**2))
  return stream, checks


def load(path, motion):
  """the streams saved by save(): {body: Stream}"""
  got = np.load(path, allow_pickle=True)
  out = {}
  for k in (SUN, JUPITER):
    pre = '%d_' % k
    if pre + 'k' not in got:
      continue
    parts, j = [], 0
    while pre + 'part%d' % j in got:
      desc = list(got[pre + 'part%d' % j])
      if desc[0] == 'polar':
        fit = PolarFit(float(desc[1]), float(desc[2]), int(desc[3]), int(desc[4]))
      else:
        fit = BoxFit(*[float(v) for v in desc[1:5]], degrees=(int(desc[5]), int(desc[6])))
      parts.append((fit, got[pre + 'coefs%d' % j]))
      j += 1
    out[k] = Stream(motion, k, tuple(got[pre + 'nodes']), parts, float(got[pre + 'rswitch']))
  return out


def save(path, streams):
  np.savez(path, **{'%d_%s' % (k, key): v for k, s in streams.items() for key, v in s.save().items()})


#each carrier: which stream carries the light, at x and harmonic time t (stage 2's, but for one potential's seam, which
#has no meaning off circles)
CARRIERS = {name: rule for name, rule in st.CARRIERS.items() if name != "one potential's seam"}


class Streams4:
  """
  the two streams, each fitted, as one spacetime: the carrier chooses the stream, and each stream's clock is
  phi_k = -S_k, its time being harmonic time less phi_k/c^2, with grad phi_k = -grad S_k the flow its metric is built
  on, exactly (the flow is minus the fit's gradient). light changes stream by the rule (engine/metric.py crossClock)
  """

  def streams(self, carrier, fits):
    self.carrier, self.fits, self.commonClock = carrier, fits, True
    self.key = None

  def region(self, x, t):
    return self.carrier(self, x, t)

  def evaluate(self, x, t, region):
    """S_k, its gradient and its rate at a fixed place (the last kept: the mover asks at a point more than once)"""
    key = (x[0], x[1], t, region)
    if key != self.key:
      got = self.fits[region].point(np.asarray(x, float), t)
      if got is None:
        raise ValueError("stream %d's fit does not reach %s AU from Jupiter at %.1f s"
                         % (region, np.round((x - st.jupiterAt(self, t))/AU, 4), t))
      self.key, self.kept = key, got
    return self.kept

  def action(self, x, t, region):
    return self.evaluate(x, t, region)[0]

  def smoothFlow(self, x, t, region):
    """minus S_k's gradient, and the rate of phi_k = -S_k at a fixed place"""
    S, g, rate = self.evaluate(x, t, region)
    return -g, -rate

  def base(self, x, t, region):
    return self.smoothFlow(x, t, region)[0]

  def clock(self, x, t, region=None):
    region = self.region(x, t) if region is None else region
    return -self.action(x, t, region), self.base(x, t, region)


class ExactStreams4(Streams4, FreeFallPN):
  """each stream general relativity's first post-Newtonian metric written in its own time: studies/streams_turning.py's
  ExactStreams, both streams fitted, the time's rate phi_T the fit's own, so that each is general relativity in a time
  of its own however well its fit follows the true stream"""

  def __init__(self, bodies, carrier, fits):
    FreeFallPN.__init__(self, bodies, lapse=True)
    self.streams(carrier, fits)
    assert self.chiBody is None and len(self.keep) == 4

  def baseFlow(self, x, t, region):
    return self.base(x, t, region)

  def shift(self, x, t, region):
    """FreeFallPN's, Delta = phi(x) - phi(body) = -S_k"""
    rate = 0.0
    for o in self.bodies:
      e = x - o.at(t)
      rate += o.GM*(e @ bodyVelocityAt(o, t))/(e @ e)**1.5
    return -rate*self.action(x, t, region)/C**2

  partsKey = None

  def parts3(self, x, t, region):
    key = (x[0], x[1], t, region)
    if key != self.partsKey:
      u0, phiT = self.smoothFlow(x, t, region)
      U, Uj, psi = self.pn.terms(x, t)
      v2 = u0 @ u0
      h = (2*U*np.eye(2) - np.outer(u0, u0))/C**2
      k = -h + h @ h
      a = u0*(phiT - 2*U)/C**2 + 4*Uj/C**2
      u = u0 + a + k @ (u0 + a)
      extra = u0 @ k @ u0 + 2*(a @ (u0 + k @ u0)) + a @ a
      s = (2*(phiT - U + v2/2) + extra + (phiT*phiT - 4*U*phiT - 2*psi + 2*U*U)/C**2)/C**2
      if self.retarded:
        s -= 2*self.shift(x, t, region)/C**2
      self.partsKey, self.partsKept = key, (u, h, s)
    u, h, s = self.partsKept
    return u.copy(), h.copy(), s


class StreamCalc:
  """the streams' flows, for FlowSpacetime"""
  combine, moving, wave = 'streams', True, None

  def __init__(self, owner):
    self.owner, self.bodies = owner, owner.bodies

  def region(self, x, t=0.0):
    return self.owner.region(x, t)

  def flow(self, x, region=None, t=0.0):
    return self.owner.smoothFlow(x, t, self.region(x, t) if region is None else region)[0]

  def __repr__(self):
    return 'the two streams, fitted to their own paths'


class FlowStreams4(Streams4, FlowSpacetime):
  """each stream one potential's flow model with space curved, model 3.2, on its own flow"""

  def __init__(self, bodies, carrier, fits):
    self.bodies = list(bodies)
    self.streams(carrier, fits)
    FlowSpacetime.__init__(self, StreamCalc(self), transverse='constraint')


def spacetime(form, carrier, fits, B):
  if form == 'GR':
    return PostNewtonian(B)
  return (ExactStreams4 if form == 'exact' else FlowStreams4)(B, CARRIERS[carrier], fits)


WORKERS = int(os.environ.get('STREAMS4_WORKERS', '8'))
FORMS = [s.strip() for s in os.environ.get('STREAMS4_FORMS', 'exact,flow').split(',') if s.strip()]
ONLY = [s.strip() for s in os.environ.get('STREAMS4_CARRIERS', '').split(',') if s.strip()]
STEPS = [float(v) for v in os.environ.get('STREAMS4_STEPS', '0.002,0.001,0.0005').split(',')]
RAYS = [int(v) for v in os.environ.get('STREAMS4_RAYS', '1,10,100').split(',')]
FITTED = {}


def ray(job):
  """for a worker: one ray, at each step from the longest, each aimed where the last one went. job is (form, carrier,
  b in R_J, the streams' file)"""
  form, carrier, b, path = job
  B = bodies()
  if path not in FITTED:
    FITTED[path] = load(path, Motion(B))
  S = spacetime(form, carrier, FITTED[path], B)
  out, aim = {}, None
  for f in STEPS:
    out[f], aim = st.shoot(S, b*lr.RJ, f, aim)
  return job, out


def main():
  from datetime import datetime
  from multiprocessing import Pool
  from engine.logger import LOG_DIR
  folder = os.environ.get('STREAMS4_FOLDER') or os.path.join(LOG_DIR, 'streamsEccentric', 'streamsEccentric_'
                                                             + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  start = datetime.now()
  B = bodies()
  M = Motion(B)
  lines = []
  with open(os.path.join(folder, 'build.log'), 'a') as blog:
    def log(s):
      blog.write('%s  (%.0f s)\n' % (s, (datetime.now() - start).total_seconds()))
      blog.flush()
    path = os.environ.get('STREAMS4_FITS')
    if path:
      log('the streams from %s' % path)
      fits = load(path, M)
    else:
      fits = {}
      path = os.path.join(folder, 'streams.npz')
      for k in (JUPITER, SUN):
        fits[k], checks = build(M, k, log=log)
        for tn, n, dg, dS, hj in checks:
          lines.append("%s stream's fit at %.0f s, on %d of its paths it was not fitted to: its flow within %.1g m/s"
                       " of theirs, S within %.1g m^2/s, and Hamilton-Jacobi kept to %.1g of c^2"
                       % (("The Sun's", "Jupiter's")[k], tn, n, dg, dS, hj))
          log(lines[-1])
      save(path, fits)
  carriers = [c for c in CARRIERS if not ONLY or any(o in c for o in ONLY)]
  near = [b for b in RAYS if b != lr.REFERENCE]
  jobs = ([('GR', None, b, path) for b in RAYS]
          + [(form, c, b, path) for form in FORMS for c in carriers for b in RAYS])
  rays = {}
  with Pool(WORKERS) as pool, open(os.path.join(folder, 'rays.log'), 'w') as log:
    for job, out in pool.imap_unordered(ray, jobs, chunksize=1):
      for f, r in out.items():
        rays[job[:3] + (f,)] = r
        log.write('%s, %s, %s R_J, step %g: v %r, t %.9f, stream %s, misses by %.2e m, streams %s, %d tries\n'
                  % (job[0], job[1], job[2], f, [float(a) for a in r[0]], r[1], r[2], r[3], r[4], r[5]))
      log.flush()
  head = ("Moving streams off circles (notes/moving-streams-design.md, stage 4): light past Jupiter %s, carried by the"
          " Sun's stream or Jupiter's, each worked out from its own body's path and fitted round the light, changing"
          ' stream by the rule (the event and p_mu kept: engine/metric.py crossClock). The angle between a ray passing'
          ' Jupiter at b and one at %d R_J, as one observer measures both, moving with its stream\'s flow when the'
          ' reference ray arrives, the emitters and the observer %.1f AU either side, less general relativity\'s for'
          ' the same observer, in uas. The midpoint rule, at steps of %s of the distance to the nearest body, and'
          ' extrapolated to no step. The rays reach the observer to %.1f mm. %.0f minutes on %d processes.'
          % ({'circle': 'on its circle round the Sun (stage 2\'s)',
              'ellipse': 'on an ellipse, e = %g, at periastron as the light passes, the Sun held still' % ECC}[ORBIT],
             lr.REFERENCE, H/AU, ' and '.join('%g' % f for f in STEPS), max(abs(r[3]) for r in rays.values())*1e3,
             (datetime.now() - start).total_seconds()/60, WORKERS))
  out = [head, "The streams: %s. Each stream's paths by fourth-order Runge-Kutta, back in time from its body, at"
         " steps of %g of the time to the nearest body (%g within %.0e m of Jupiter and %.0e m of the Sun), fitted at"
         " %s s." % (path, SETTINGS[JUPITER]['h'], SETTINGS[JUPITER]['hNear'], SETTINGS[JUPITER]['near'],
                     SETTINGS[SUN]['near'], ', '.join('%.0f' % tn for tn in NODES))] + lines + ['']
  gr = {f: {b: rays[('GR', None, b, f)] for b in RAYS} for f in STEPS}
  names = {'exact': "General relativity written in each stream's own time (FreeFallPN, its lapse kept, the time's"
                    " rate the fit's own):",
           'flow': "One potential's flow model, space curved (model 3.2), on each stream's flow:"}
  for form in FORMS:
    out.append(names[form])
    base = None
    for c in carriers:
      S = spacetime(form, c, fits, B)
      off = {f: measured(S, {b: rays[(form, c, b, f)] for b in RAYS}, gr[f], near) for f in STEPS}
      ext = {b: st.extrapolated([off[f][b] for f in STEPS]) for b in near}
      if base is None:
        base = ext
      out.append('  %s' % c)
      for b in near:
        out.append('    %2d R_J: %+.3f uas extrapolated (%s)%s; light through %s'
                   % (b, ext[b], ', '.join('%+.3f at %g' % (off[f][b], f) for f in STEPS),
                      '' if c == carriers[0] else ', %+.3f from the first carrier' % (ext[b] - base[b]),
                      st.path(rays[(form, c, b, STEPS[-1])][4])))
      out.append('    %d R_J: light through %s' % (lr.REFERENCE, st.path(rays[(form, c, lr.REFERENCE, STEPS[-1])][4])))
    out.append('')
  print('\n'.join(out), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(out) + '\n')
  print('written to', folder)


def measured(S, rays, gr, near):
  """studies/streams_turning.py's measured, for the near rays given"""
  keep = st.NEAR
  try:
    st.NEAR = tuple(near)
    return st.measured(S, rays, gr)
  finally:
    st.NEAR = keep


if __name__ == '__main__':
  main()
