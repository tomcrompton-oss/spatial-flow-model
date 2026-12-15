"""
stage 2 of notes/moving-streams-design.md, moving streams on circles. light past Jupiter on its orbit round the Sun:
does it matter which body's stream carries the light, or where it changes from one stream to the other?

the turning flow with Jacobi's constant 0 (engine/turning.py) is one potential's flow, steady in the frame that turns
with the Sun and Jupiter. it has a branch for each body: the paths that end on the Sun, and the paths that end on
Jupiter. each branch is a stream, the design note's option B on circles, and its time is T_k = t + S_k/c^2, with t
harmonic and S_k the branch's action, counted from its own body, in the turning frame. the engine's turning table
stops 3 AU from each body, so the Sun's paths do not reach Jupiter in it, and One Potential's light is carried by
Jupiter's branch all the way. here the table is taken out to 6 AU, so that the Sun's branch reaches the light too.
near the light, Jupiter's branch is the same in both tables

the Sun's stream's flow is minus the gradient of a smooth S_0, fitted round the light to the Sun's own paths, traced
there with steps a hundredth of the table's (StripAction). so it has no curl and no jumps, and its clock,
phi_0 = -S_0, agrees with it exactly. Jupiter's stream's flow is the engine's, as in One Potential. the engine's flow
comes from the table's path directions, which run straight between the table's columns, so it has a curl, and a curl
turns light, by (1/c) times its integral along the ray. near the light Jupiter's columns are close together, and its
curl turns light by well under 0.1 uas. but round Jupiter the Sun's columns are 0.016 AU apart, and with the engine's
flow in the Sun's stream too (STREAMS_FLOWS=table) its curl turns the light by hundreds of uas: with the Sun's stream
beyond 0.3 AU of Jupiter, 289 uas at 10 R_J at the step 0.002, where the curl's integral says 312. a bicubic through
each table's S and its slopes (SmoothAction, STREAMS_FLOWS=bicubic) has no curl either, but its second derivatives
jump between its cells, and then the midpoint rule's error does not shrink as its step is halved: with Jupiter's
stream all the way, +8.7, -10.1 and +1.9 uas at 10 R_J at the three steps

light changes stream by the rule of the design note's step 2, as in stage 1: the event and the momentum p_mu are kept,
and only their description changes (engine/metric.py crossClock). the stream's own time jumps by the change in S/c^2,
the momentum changes by H/c^2 times the jump in the flow, and the energy changes with the jump's rate, because the
bodies move. the changes are made on circles round Jupiter that move with it, on lines that are not seams, and on one
potential's own seam, where the two branches' S, offset to agree at the saddle between the bodies, are equal

the test is studies/light_two_rays.py's, from One Potential: the angle at one observer between a ray passing Jupiter
at 1 or 10 R_J and a ray passing it at 100 R_J, the emitters 0.6 AU before Jupiter and the observer 0.6 AU beyond it,
against general relativity's angle for the same observer (engine/metric.py PostNewtonian, with the bodies on the same
circles). each ray is shot to reach the observer to within 1 cm, which moves the angle by at most 0.01 uas.
light_two_rays.py stops at 5 cm, which can move it by 0.1 uas. one observer, moving with its stream's flow there when
the reference ray arrives, measures both rays, as in general relativity's angle. (light_two_rays.py measured each of
the model's rays with the flow when that ray arrived, up to 1.9 s apart, until this study found that, where the light
ends in Jupiter's stream, as One Potential's does, that alone put it 0.61 uas (1 R_J) and 0.50 uas (10 R_J) further
below general relativity: measured, below)

each stream comes in two forms:
  exact  general relativity's first post-Newtonian metric, written in the stream's own time (engine/carried.py
         FreeFallTurning, its lapse kept). in a fitted stream the time's own rate phi_T stands in for Bernoulli's
         U - |u0|^2/2, so that it is general relativity in that time however well the fit follows the true stream.
         changing stream is then a change of coordinates, so every carrier should give the same angle
  flow   one potential's flow model with space curved, model 3.2 (FlowSpacetime, transverse='constraint'). this is the
         model whose angles One Potential gives, 1.0 and 0.4 uas from general relativity's at the step 0.0005, with
         Jupiter's branch carrying all of the light. it takes its flow to keep Bernoulli's equation. the engine's
         flow keeps it exactly, its speed being worked out at each point, and the Sun's fitted stream keeps it to
         about 1e-18 of c^2 (the fit's checks are in the summary). the bicubic's Sun's stream keeps it only to 4e-12
         of c^2 at 0.1 AU from Jupiter and 2e-8 within 0.05 AU, where the Sun's table holds little of Jupiter's pull
the steps are 0.002, 0.001 and 0.0005 of the distance to the nearest body, by the midpoint rule, as in
light_two_rays.py (the pages' angles are at 0.0005). the midpoint rule's error goes as the step squared, so each angle
is also given extrapolated to no step from the two shortest: 4 times the shorter step's angle, less the longer
step's, over 3

the Sun's stream cannot carry light past Jupiter here. its paths stop within about 7 R_J of Jupiter, where Jupiter
pulls harder than the Sun, and its table's columns are 0.016 AU apart at Jupiter and its rows 0.12 AU, while
Jupiter's pull turns the Sun's stream by about 2 degrees at 0.1 AU from Jupiter and 20 at 0.01 AU. so every carrier
here has Jupiter's stream carry the light past Jupiter, and the Sun's stream carry it only further out, where the
fit's boxes reach: from 0.08 AU before and after Jupiter

settings (environment variables, or KEY=value arguments):
  STREAMS_WORKERS   processes (6)
  STREAMS_FOLDER    where the log goes (logs/streamsTurning/streamsTurning_<datetime>)
  STREAMS_FORMS     exact, flow or both, comma-separated (both)
  STREAMS_CARRIERS  run only the carriers whose names contain one of these, comma-separated (all)
  STREAMS_STEPS     the steps, as fractions of the distance to the nearest body, comma-separated (0.002,0.001,0.0005)
  STREAMS_FLOWS     strips, the Sun's stream's flow from StripAction and Jupiter's the engine's; bicubic, both from
                    SmoothAction; table, both the engine's (strips)
run: python3 studies/streams_turning.py     (writes summary.log and rays.log; it draws nothing, so it has no
     backgrounds file)
"""
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Particle, SpecialFlowCalculator, RAY_TABLES, turn
from engine.metric import MetricCalculator, FlowSpacetime, PostNewtonian, bodyVelocityAt
from engine.carried import FreeFallTurning
from engine.turning import TurningRayField
from engine.eikonal import SUBSTEPS
from engine.logger import LOG_DIR
from engine.constants import AU, C

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
_argv, sys.argv = sys.argv, sys.argv[:1]     #light_two_rays.py reads the ray length and the step from its arguments
import light_two_rays as lr
sys.argv = _argv

WORKERS = int(os.environ.get('STREAMS_WORKERS', '6'))
FORMS = [s.strip() for s in os.environ.get('STREAMS_FORMS', 'exact,flow').split(',') if s.strip()]
ONLY = [s.strip() for s in os.environ.get('STREAMS_CARRIERS', '').split(',') if s.strip()]
STEPS = [float(v) for v in os.environ.get('STREAMS_STEPS', '0.002,0.001,0.0005').split(',')]
FLOWS = os.environ.get('STREAMS_FLOWS', 'strips')
TABLE = 6*AU                 #how far the turning table goes from each body
TOLERANCE = 1e-2             #m: how close each ray must come to the observer (0.01 uas in the angle)
RJ, H, NEAR, REFERENCE = lr.RJ, lr.H, lr.NEAR, lr.REFERENCE
GR_CASE = 'GR, on its orbit'
SUN, JUPITER = 0, 1
FLOWN = {'strips': "the Sun's stream's flow minus the gradient of its S, fitted round the light to its own paths,"
                   " and Jupiter's the engine's",
         'bicubic': "each stream's flow minus the gradient of a bicubic through its table's S",
         'table': "the engine's flows, from the table's directions"}


def turningCalc(bodies, smooth=False):
  """the turning flow with J = 0 for these bodies, its ray table taken out to 6 AU (with smooth, SmoothCalc, whose
  flows its owner sets). the table is built once in each process and shared, through engine/flow.py's RAY_TABLES, by
  every calculator with these bodies, among them the one inside FreeFallTurning"""
  calc = (SmoothCalc if smooth else SpecialFlowCalculator)(bodies, 2, combine='turning')
  calc.jacobi = 0.0
  key = str([(b.mass, b.x, b.y, b.black) for b in calc.bodies] + [calc.direction, 'turning', calc.omega, 0.0])
  if key not in RAY_TABLES:
    RAY_TABLES[key] = TurningRayField(calc.bodies, calc.omega, 0.0, maxR=TABLE)
  if calc.rayField() is not RAY_TABLES[key]:
    raise RuntimeError('the 6 AU table is not the one the flow uses: engine/flow.py rayField has changed its key')
  return calc


class SmoothAction:
  """
  branch k's action S_k, smooth: a bicubic in log distance and angle round body k, through the ray table's values of
  S, its slopes in log distance (the paths' own), and its slopes round the body and the cross slopes, by central
  differences between the table's columns. its gradient is continuous, so a flow made from it has no curl. the
  table's own S is linear between columns, which leaves its gradient 1 to 18 m/s from the table's flow near the light,
  and the table's flow (its directions, also linear between columns) has a curl that turns light by hundreds of uas
  where the Sun's columns are 0.016 AU apart. but this fit's second derivatives jump between its cells, nearly all at
  its columns, by up to 6e-8 /s close to Jupiter in Jupiter's stream, 500 times the table's flow's, and the midpoint
  rule's error then does not shrink as the step is halved (STREAMS_FLOWS=bicubic)
  """

  def __init__(self, field, k):
    self.field, self.k = field, k
    self.S, self.Su = field.actions[k], field.actionSlopes[k]
    self.covered = field.covered[k]
    self.bx, self.by = field.pos[k]
    self.GM = field.GM[k]

  def at(self, y):
    """S_k and its gradient at y in the turning frame (the raw action, 0 at body k), or None where its paths do not
    reach"""
    f = self.field
    dx, dy = y[0] - self.bx, y[1] - self.by
    r2 = dx*dx + dy*dy
    r = math.sqrt(r2)
    if r >= f.maxR:
      return None
    if r <= f.minR:
      v = math.sqrt(2*self.GM/r)
      return 2*math.sqrt(2*self.GM*r), np.array([v*dx/r, v*dy/r])
    kk = math.log(r/f.minR)/f.du
    k0 = min(int(kk), f.rows - 2)
    s = kk - k0
    mm = (math.atan2(dy, dx) % (2*math.pi))/f.dphi
    n = f.angles
    m0 = int(mm) % n
    w = mm - int(mm)
    cols = [(m0 - 1) % n, m0, (m0 + 1) % n, (m0 + 2) % n]
    cov = self.covered
    for row in (k0, k0 + 1):
      for c in cols:
        if not cov[row, c]:
          return None
    S, Su = self.S, self.Su
    #the node values in the cell's own units: s across rows (d/ds = du d/du), w across columns (d/dw = d/dm)
    val, ds, dw, dsw = {}, {}, {}, {}
    for a, row in ((0, k0), (1, k0 + 1)):
      for b in (0, 1):
        c, cm, cp = cols[1 + b], cols[b], cols[2 + b]
        val[a, b] = S[row, c]
        ds[a, b] = Su[row, c]*f.du
        dw[a, b] = (S[row, cp] - S[row, cm])/2
        dsw[a, b] = (Su[row, cp] - Su[row, cm])/2*f.du
    def h(t):
      return (2*t**3 - 3*t*t + 1, -2*t**3 + 3*t*t), (t**3 - 2*t*t + t, t**3 - t*t)
    def dh(t):
      return (6*t*t - 6*t, -6*t*t + 6*t), (3*t*t - 4*t + 1, 3*t*t - 2*t)
    (h0s, h1s), (g0s, g1s) = h(s)
    (d0s, d1s), (e0s, e1s) = dh(s)
    (h0w, h1w), (g0w, g1w) = h(w)
    (d0w, d1w), (e0w, e1w) = dh(w)
    H, G = ((h0s, h1s), (h0w, h1w)), ((g0s, g1s), (g0w, g1w))
    D, E = ((d0s, d1s), (d0w, d1w)), ((e0s, e1s), (e0w, e1w))
    def form(F, P, Q, R):
      #the sum over the cell's corners, with the s functions (value, slope) F, P and the w functions Q, R
      return sum(F[a]*Q[b]*val[a, b] + P[a]*Q[b]*ds[a, b] + F[a]*R[b]*dw[a, b] + P[a]*R[b]*dsw[a, b]
                 for a in (0, 1) for b in (0, 1))
    value = form(H[0], G[0], H[1], G[1])
    S_s = form(D[0], E[0], H[1], G[1])
    S_w = form(H[0], G[0], D[1], E[1])
    Sr, Sphi = S_s/f.du, S_w/f.dphi            #d/d(log distance), d/d(angle)
    return value, np.array([(Sr*dx - Sphi*dy)/r2, (Sr*dy + Sphi*dx)/r2])


def chebyshev(t, n):
  """the Chebyshev polynomials T_0 to T_n at the points t, and their derivatives"""
  T, D = np.zeros((len(t), n + 1)), np.zeros((len(t), n + 1))
  T[:, 0] = 1.0
  T[:, 1], D[:, 1] = t, 1.0
  for m in range(2, n + 1):
    T[:, m] = 2*t*T[:, m - 1] - T[:, m - 2]
    D[:, m] = 2*T[:, m - 1] + 2*t*D[:, m - 1] - D[:, m - 2]
  return T, D


def basis(t, n):
  """chebyshev at one point, as lists"""
  T, D = [1.0, t], [0.0, 1.0]
  for m in range(2, n + 1):
    T.append(2*t*T[m - 1] - T[m - 2])
    D.append(2*T[m - 1] + 2*t*D[m - 1] - D[m - 2])
  return np.array(T), np.array(D)


#the boxes round the light in which the Sun's stream is fitted: x and y (AU) from Jupiter, in the turning frame. the
#light runs from 0.6 AU before Jupiter to 0.6 AU beyond it, within 0.05 AU of it across, and the Sun's stream carries
#it only beyond 0.1 AU of Jupiter, which on the light is beyond 0.085 AU of it along the way
BOXES = (((-0.055, 0.055), (-0.62, -0.08)), ((-0.015, 0.055), (0.08, 0.62)))
STRIPS = {}


class StripAction:
  """
  the Sun's branch's action S_0 near the light, smooth: in each of the two BOXES, a Chebyshev series in x and y,
  fitted by least squares to S and its gradient along 2,400 of the Sun's own paths, traced through the boxes.
  the paths are the ray table's (engine/eikonal.py build: launched straight out of the Sun and followed out in log
  distance by RK4, with the turning frame's Coriolis force and its S, engine/turning.py), but with steps a hundredth of
  the table's from 0.6 AU short of Jupiter's distance from the Sun. a path counts only until it comes within 0.03 AU
  of Jupiter: Jupiter turns those nearer than that so far that they cross the others. a path gives S's gradient as
  well as S: minus the gradient is the flow, u = w + Omega x x, with w of size |w| pointing back down the path.
  the series is smooth, so the flow made from it, minus its gradient, has no curl and no jumps, and the midpoint rule
  converges as its step squared; and it is fitted to the paths themselves, so it keeps Bernoulli's equation as well
  as they do (the fit's checks, on paths it was not fitted to, are in the summary)
  """

  def __init__(self, field, k=SUN, paths=2400, closest=0.03*AU, degrees=(20, 32), fine=1e-4, seed=1):
    self.field, self.k, self.degrees = field, k, degrees
    f, om = field, field.omega
    bx, by = f.pos[k]
    jx, jy = f.pos[1 - k]
    far = math.hypot(jx - bx, jy - by)
    toward = math.atan2(jy - by, jx - bx)
    boxes = [((jx + x0*AU, jx + x1*AU), (jy + y0*AU, jy + y1*AU)) for (x0, x1), (y0, y1) in BOXES]
    end = max(math.hypot(X - bx, Y - by) for xs, ys in boxes for X in xs for Y in ys) + 0.01*AU

    def rates(x, y, psi):
      #engine/eikonal.py build's: d/du of x, y, psi and S, with u the log of the distance from the Sun
      dx, dy = x - bx, y - by
      r = np.sqrt(dx*dx + dy*dy)
      c, s = np.cos(psi), np.sin(psi)
      gx, gy, n2 = f.accel(x, y)
      ds = r*r/(dx*c + dy*s)
      return np.array([c*ds, s*ds, (-gx*s + gy*c + f.turn(x, y, n2))/n2*ds, f.actionRate(x, y, c, s, n2)*ds])

    def rk4(q, h):
      k1 = rates(*q[:3])
      k2 = rates(*(q + k1*h/2)[:3])
      k3 = rates(*(q + k2*h/2)[:3])
      k4 = rates(*(q + k3*h)[:3])
      return q + (k1 + 2*k2 + 2*k3 + k4)*h/6

    def launch(theta):
      return np.array([bx + f.minR*np.cos(theta), by + f.minR*np.sin(theta), theta.copy(),
                       np.full(len(theta), 2*math.sqrt(2*f.GM[k]*f.minR))])

    def run(q, u0, u1, step):
      n = max(1, int(math.ceil((u1 - u0)/step)))
      for _ in range(n):
        q = rk4(q, (u1 - u0)/n)
      return q

    with np.errstate(all='ignore'):
      #which launch angles reach the boxes: the table's 4,096 paths, out to 0.3 AU short of Jupiter's distance
      theta = 2*math.pi*np.arange(4096)/4096
      q = run(launch(theta), math.log(f.minR), math.log(far - 0.3*AU), f.du/SUBSTEPS)
      phi = np.arctan2(q[1] - by, q[0] - bx)
      t = theta[np.abs((phi - toward + math.pi) % (2*math.pi) - math.pi) < 0.2]
      mid = math.atan2(np.sin(t).mean(), np.cos(t).mean())
      rel = (t - mid + math.pi) % (2*math.pi) - math.pi
      theta = mid + np.linspace(rel.min() - 2*math.pi/4096, rel.max() + 2*math.pi/4096, paths)
      #those paths, finely from 0.6 AU short of Jupiter's distance
      q = run(launch(theta), math.log(f.minR), math.log(far - 0.6*AU), f.du/SUBSTEPS)
      n = int(math.ceil(math.log(end/(far - 0.6*AU))/fine))
      h = math.log(end/(far - 0.6*AU))/n
      nearest = np.full(paths, np.inf)
      got = [[] for _ in boxes]
      for _ in range(n):
        q = rk4(q, h)
        x, y = q[0], q[1]
        nearest = np.fmin(nearest, np.hypot(x - jx, y - jy))
        ok = np.isfinite(q[3]) & (nearest >= closest)
        for b, ((x0, x1), (y0, y1)) in enumerate(boxes):
          inside = ok & (x >= x0) & (x <= x1) & (y >= y0) & (y <= y1)
          if inside.any():
            got[b].append(q[:, inside])

    nx, ny = degrees
    rng = np.random.default_rng(seed)
    self.fits, self.checks = [], []
    for ((x0, x1), (y0, y1)), samples in zip(boxes, got):
      X, Y, P, S = np.concatenate(samples, axis=1)
      w = np.sqrt(f.accel(X, Y)[2])
      GX, GY = w*np.cos(P) + om*Y, w*np.sin(P) - om*X
      pick = rng.permutation(len(X))
      use, check = pick[:9000], pick[9000:15000]
      cx, hx, cy, hy = (x0 + x1)/2, (x1 - x0)/2, (y0 + y1)/2, (y1 - y0)/2
      Sref = float(S[use].mean())
      Tx, Dx = chebyshev((X[use] - cx)/hx, nx)
      Ty, Dy = chebyshev((Y[use] - cy)/hy, ny)
      A = np.vstack([np.einsum('si,sj->sij', a, b).reshape(len(use), -1) for a, b in ((Tx, Ty), (Dx, Ty), (Tx, Dy))])
      coef = np.linalg.lstsq(A, np.concatenate([S[use] - Sref, hx*GX[use], hy*GY[use]]), rcond=None)[0]
      self.fits.append((x0, x1, y0, y1, cx, hx, cy, hy, Sref, coef.reshape(nx + 1, ny + 1)))
      #the fit on paths it was not fitted to: S, its gradient, and Bernoulli's equation, |w|^2/2 less its own
      fitted = [self.at(np.array([X[i], Y[i]])) for i in check]
      dS = max(abs(v[0] - S[i]) for v, i in zip(fitted, check))
      dg = max(math.hypot(v[1][0] - GX[i], v[1][1] - GY[i]) for v, i in zip(fitted, check))
      e = max(abs(((v[1][0] - om*Y[i])**2 + (v[1][1] + om*X[i])**2 - w[i]**2)/2) for v, i in zip(fitted, check))
      self.checks.append((len(X), dS, dg, e/C**2))

  @classmethod
  def of(cls, field):
    """the one for this field, made once in each process"""
    if id(field) not in STRIPS:
      STRIPS[id(field)] = cls(field)
    return STRIPS[id(field)]

  def at(self, y):
    """S_0 and its gradient at y in the turning frame (the raw action, 0 at the Sun), or None outside the boxes"""
    nx, ny = self.degrees
    for x0, x1, y0, y1, cx, hx, cy, hy, Sref, coef in self.fits:
      if x0 <= y[0] <= x1 and y0 <= y[1] <= y1:
        Tx, Dx = basis((y[0] - cx)/hx, nx)
        Ty, Dy = basis((y[1] - cy)/hy, ny)
        CT, CD = coef @ Ty, coef @ Dy
        return Tx @ CT + Sref, np.array([(Dx @ CT)/hx, (Tx @ CD)/hy])
    return None


def fitted(field):
  """the streams whose flow is minus the gradient of a smooth S, and that S: with STREAMS_FLOWS=strips the Sun's
  (StripAction), with bicubic both (SmoothAction), with table neither. the others' flows are the engine's"""
  if FLOWS == 'strips':
    return {SUN: StripAction.of(field)}
  if FLOWS == 'bicubic':
    return {k: SmoothAction(field, k) for k in (SUN, JUPITER)}
  if FLOWS == 'table':
    return {}
  raise ValueError('STREAMS_FLOWS is strips, bicubic or table, not %r' % FLOWS)


def jupiterAt(S, t):
  return S.bodies[JUPITER].at(t)


def circle(radius):
  """the Sun's stream more than radius (AU) from Jupiter, as it is at harmonic time t, and Jupiter's within it"""
  return lambda S, x, t: SUN if np.linalg.norm(x - jupiterAt(S, t)) > radius*AU else JUPITER


def line(angle, distance):
  """the Sun's stream on the emitters' side of a line that moves with Jupiter, distance (AU) from it, its normal
  angle degrees from the light's way (+y) towards +x; Jupiter's on the other side"""
  n = np.array([math.sin(math.radians(angle)), math.cos(math.radians(angle))])
  return lambda S, x, t: SUN if (x - jupiterAt(S, t)) @ n < distance*AU else JUPITER


#each carrier: which stream carries the light, at x and harmonic time t
CARRIERS = {
  "Jupiter's stream all the way": lambda S, x, t: JUPITER,
  "one potential's seam": lambda S, x, t: S.calc.region(x, t),
  "the Sun's beyond 0.5 AU of Jupiter": circle(0.5),
  "the Sun's beyond 0.3 AU of Jupiter": circle(0.3),
  "the Sun's beyond 0.2 AU of Jupiter": circle(0.2),
  "the Sun's beyond 0.1 AU of Jupiter": circle(0.1),
  "the Sun's before a line 0.3 AU short of Jupiter": line(0, -0.3),
  "the Sun's after a line 0.3 AU past Jupiter": line(180, -0.3),
  "the Sun's before a line 0.3 AU short of Jupiter, at 45 degrees": line(45, -0.3),
}


class Streams:
  """
  the turning flow's branches as streams that share one clock: the carrier chooses the stream, and each stream's
  clock is phi_k = -S_k, its time being harmonic time less phi_k/c^2, with grad phi the flow the stream's metric is
  built on. in a fitted stream (self.smooth: the Sun's with STREAMS_FLOWS=strips, the default, both with bicubic)
  the flow is exactly minus the fit's gradient, turned to the lab, so the stream has no curl and its clock and flow
  agree exactly. in the others the flow is the engine's, from the paths' directions, and S_k the table's, whose
  gradient is 1 to 18 m/s from that flow near the light: a change of stream then uses the flows' jump, not S's
  gradient
  """

  def streams(self, carrier):
    self.carrier = carrier
    self.commonClock = True
    self.field = self.calc.rayField()
    self.smooth = fitted(self.field)

  def region(self, x, t):
    return self.carrier(self, x, t)

  def unreached(self, x, t, region):
    return ValueError("stream %d's paths do not reach %s AU from Jupiter at %.0f s"
                      % (region, np.round((x - jupiterAt(self, t))/AU, 4), t))

  def action(self, x, t, region):
    """S_k at x, the region's own time t, counted from body k"""
    y = turn(x, -self.omega*t)
    if region in self.smooth:
      got = self.smooth[region].at(y)
      if got is None:
        raise self.unreached(x, t, region)
      return got[0]
    S = self.field.action(y, region)
    if S is None:
      raise self.unreached(x, t, region)
    return S - self.field.offsets[region]

  flowKey = None

  def smoothFlow(self, x, t, region):
    """minus the gradient of the smooth S_k, in the lab, and the rate of phi_k = -S_k at a fixed place (the last
    kept, as the mover asks for the flow at a point more than once)"""
    key = (x[0], x[1], t, region)
    if key != self.flowKey:
      y = turn(x, -self.omega*t)
      got = self.smooth[region].at(y)
      if got is None:
        raise self.unreached(x, t, region)
      g = got[1]
      self.flowKey, self.flowKept = key, (turn(-g, self.omega*t), self.omega*(-g[0]*y[1] + g[1]*y[0]))
    return self.flowKept[0].copy(), self.flowKept[1]

  def clock(self, x, t, region=None):
    region = self.region(x, t) if region is None else region
    return -self.action(x, t, region), self.base(x, t, region)


class SmoothCalc(SpecialFlowCalculator):
  """the turning flow with each fitted branch's flow minus the gradient of its smooth action (Streams.smoothFlow),
  and the others' the engine's"""

  def turningFlow(self, pos, region=None, t=0.0):
    k = self.region(pos, t) if region is None else region
    if k in self.smooth:
      return Streams.smoothFlow(self, pos, t, k)[0]
    return SpecialFlowCalculator.turningFlow(self, pos, k, t)

  unreached = Streams.unreached
  flowKey = None


class ExactStreams(Streams, FreeFallTurning):
  """
  each stream general relativity's first post-Newtonian metric written in its own time (FreeFallTurning). in a
  fitted stream the metric is built for that time exactly: FreeFallPN takes the time's rate from Bernoulli's
  equation, phi_T = U - |u0|^2/2, which a fit keeps only as well as it follows the true stream (the bicubic's Sun's
  stream poorly near Jupiter, where the Sun's table holds little of Jupiter's pull), so here phi_T is the fit's own,
  and N^2 gains 2 (phi_T - U + |u0|^2/2)/c^2. then a fitted stream, however well it follows the true one, is general
  relativity in a time of its own. the other streams are FreeFallTurning's as they stand
  """

  def __init__(self, bodies, carrier):
    FreeFallTurning.__init__(self, bodies, lapse=True)
    self.streams(carrier)
    assert self.chiBody is None and len(self.keep) == 4   #newParts keeps all of GR's pieces, and no chi

  def baseFlow(self, x, t, region):
    if region in self.smooth:
      return self.smoothFlow(x, t, region)[0]
    self.action(x, t, region)            #only where the stream's paths reach
    return FreeFallTurning.baseFlow(self, x, t, region)

  def base(self, x, t, region):
    return self.baseFlow(x, t, region)

  def shift(self, x, t, region):
    """FreeFallTurning's, Delta = phi(x) - phi(body) = -S_k, with the stream's own S_k"""
    if region not in self.smooth:
      return FreeFallTurning.shift(self, x, t, region)
    rate = 0.0
    for o in self.bodies:
      e = x - o.at(t)
      rate += o.GM*(e @ bodyVelocityAt(o, t))/(e @ e)**1.5
    return -rate*self.action(x, t, region)/C**2

  partsKey = None

  def parts3(self, x, t, region):
    """FreeFallPN's, with a fitted stream's own rate phi_T in place of Bernoulli's (as above). the last is kept:
    FreeFallPN's flow, space and lapse each ask for it at the same point"""
    key = (x[0], x[1], t, region)
    if key != self.partsKey:
      self.partsKey, self.partsKept = key, self.newParts(x, t, region)
    u, h, s = self.partsKept
    return u.copy(), h.copy(), s

  def newParts(self, x, t, region):
    if region not in self.smooth:
      return FreeFallTurning.parts3(self, x, t, region)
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
    return u, h, s


class FlowStreams(Streams, FlowSpacetime):
  """each stream one potential's flow model with space curved, model 3.2, in its own branch"""

  def __init__(self, bodies, carrier):
    FlowSpacetime.__init__(self, turningCalc(bodies, True), transverse='constraint')
    self.streams(carrier)
    self.calc.smooth = self.smooth

  def flow(self, x, t, region=None):
    region = self.region(x, t) if region is None else region
    if region not in self.smooth:
      self.action(x, t, region)
    return FlowSpacetime.flow(self, x, t, region)

  def base(self, x, t, region):
    return self.calc.flow(x, region, t)


def spacetime(form, carrier, bodies):
  if form == 'GR':
    return PostNewtonian(bodies)
  turningCalc(bodies)                    #the 6 AU table, before FreeFallTurning builds its calculator
  return (ExactStreams if form == 'exact' else FlowStreams)(bodies, CARRIERS[carrier])


def trace(S, start, angle, fraction):
  """light_two_rays.py's trace: light from start at harmonic time 0, its velocity through the coordinates at angle
  from +y. returns where it crosses y = H, its velocity, its own time and stream there, and the streams it went
  through"""
  calc = MetricCalculator(S)
  p = Particle()
  p.pos = np.array(start, float)
  if getattr(S, 'commonClock', False):
    first = S.region(p.pos, 0.0)
    p.region = first
    p.t = -S.clock(p.pos, 0.0, first)[0]/C**2     #its own time when harmonic time is 0
  calc.initLight(p, np.array([-math.sin(angle), math.cos(angle)]))
  streams = [calc.sideOf(p)]
  while True:
    before = (p.pos.copy(), p.t)
    calc.move(p, min(calc.stepSize(p, fraction, 0.01*AU/C), max((H - p.pos[1])/C, 1.0)))
    if calc.sideOf(p) != streams[-1]:
      streams.append(calc.sideOf(p))
    if p.pos[1] >= H:
      s = (H - before[0][1])/(p.pos[1] - before[0][1])
      return before[0] + s*(p.pos - before[0]), p.v.copy(), before[1] + s*(p.t - before[1]), calc.sideOf(p), streams


def shoot(S, b, fraction, aim=None):
  """the ray from b's emitter that reaches the observer: its velocity, time and stream there, how far it misses, the
  streams it went through and how many tries it took; and the aim, the angle and how fast the miss changes with it,
  for the next step. without an aim it starts along the straight line to the observer, whose change with the angle
  is all but exact for so nearly straight a ray, and then goes on by the secant method"""
  start, target = lr.emitter(b), lr.observer()[0]
  if aim is None:
    d = lr.observer() - start
    a = math.atan2(-d[0], d[1])
    slope = -d[1]/math.cos(a)**2
  else:
    a, slope = aim
  guessed = slope
  x, v, t, side, streams = trace(S, start, a, fraction)
  angles, misses = [a], [x[0] - target]
  while abs(misses[-1]) >= TOLERANCE and len(angles) < 12:
    if len(angles) > 1:
      secant = (misses[-1] - misses[-2])/(angles[-1] - angles[-2])
      if 0.5 < secant/guessed < 2:
        slope = secant
    a = angles[-1] - misses[-1]/slope
    x, v, t, side, streams = trace(S, start, a, fraction)
    angles.append(a)
    misses.append(x[0] - target)
  return (v, t, side, misses[-1], streams, len(angles)), (angles[-1], slope)


def ray(job):
  """for a worker: one ray, at each step from the longest, each aimed where the last one went. job is (form,
  carrier, b in R_J)"""
  form, carrier, b = job
  S = spacetime(form, carrier, lr.bodies(GR_CASE))
  out, aim = {}, None
  for f in STEPS:
    out[f], aim = shoot(S, b*RJ, f, aim)
  return job, out


def measured(S, rays, gr):
  """light_two_rays.py's measured, for a spacetime and general relativity's rays given: the angle from the reference
  ray to each near ray at the observer, in the model (with its space, for an observer moving with its flow there when
  the reference ray arrives) and in general relativity (each ray aberrated by that observer's velocity), the model's
  less general relativity's, in uas. one observer measures both rays. the near rays arrive 1.5 s (10 R_J) and 1.9 s
  (1 R_J) after the reference ray, and Jupiter's stream, which moves with Jupiter, changes there meanwhile by 9e-4 m/s:
  measuring each of the model's rays with the flow when it arrives, as light_two_rays.py did until this study, puts
  the light 0.61 uas (1 R_J) and 0.50 uas (10 R_J) further below general relativity
  (notes/review/scratch/moving-streams/stage2-checks/observer_check.py). each carrier's rays all reach the observer in
  the same stream"""
  vRef, tRef, sideRef = rays[REFERENCE][:3]
  x = lr.observer()
  u = S.flow(x, tRef, sideRef)
  h = S.space(x, tRef, sideRef)
  g = np.eye(2) if h is None else np.eye(2) + h
  beta = u/C
  out = {}
  for b in NEAR:
    v, t, side = rays[b][:3]
    if side != sideRef:
      raise ValueError('the %d R_J ray reaches the observer in stream %s, the reference ray in %s'
                       % (b, side, sideRef))
    model = lr.signedAngle(vRef - u, v - u, g)
    gv, gRef = gr[b][0], gr[REFERENCE][0]
    grAngle = lr.signedAngle(lr.aberrate(gRef/np.linalg.norm(gRef), beta), lr.aberrate(gv/np.linalg.norm(gv), beta))
    out[b] = (model - grAngle)*lr.UAS
  return out


def extrapolated(values):
  """to no step, from the two shortest steps (the midpoint rule's error going as the step squared)"""
  return (4*values[-1] - values[-2])/3 if len(values) > 1 else values[-1]


def path(streams):
  return ' to '.join(("the Sun's", "Jupiter's")[k] for k in streams)


def main():
  folder = os.environ.get('STREAMS_FOLDER') or os.path.join(LOG_DIR, 'streamsTurning', 'streamsTurning_'
                                                            + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  carriers = [c for c in CARRIERS if not ONLY or any(o in c for o in ONLY)]
  bs = NEAR + (REFERENCE,)
  jobs = [('GR', None, b) for b in bs] + [(form, c, b) for form in FORMS for c in carriers for b in bs]
  start = datetime.now()
  rays = {}
  with Pool(WORKERS) as pool, open(os.path.join(folder, 'rays.log'), 'w') as log:
    for job, out in pool.imap_unordered(ray, jobs, chunksize=1):
      for f, r in out.items():
        rays[job + (f,)] = r
        log.write('%s, %s, %s R_J, step %g: v %r, t %.9f, stream %s, misses by %.2e m, streams %s, %d tries\n'
                  % (job[0], job[1], job[2], f, [float(a) for a in r[0]], r[1], r[2], r[3], r[4], r[5]))
      log.flush()
  lines = ["Moving streams on circles: light past Jupiter on its orbit, carried by the Sun's stream or Jupiter's (the"
           ' turning flow with J = 0, its table out to %.0f AU, %s), changing stream by the rule (the event and p_mu'
           ' kept: engine/metric.py crossClock). The angle between a ray passing Jupiter at b and one at %d R_J, as'
           " one observer measures both, moving with its stream's flow when the reference ray arrives, the emitters"
           " and the observer %.1f AU either side, less general relativity's for the same observer, in uas. The"
           ' midpoint rule, at steps of %s of the distance to the nearest body, and extrapolated'
           ' to no step. The rays reach the observer to %.1f mm. %.0f minutes on %d processes.'
           % (TABLE/AU, FLOWN[FLOWS], REFERENCE, H/AU, ' and '.join('%g' % f for f in STEPS),
              max(abs(r[3]) for r in rays.values())*1e3, (datetime.now() - start).total_seconds()/60, WORKERS)]
  if FLOWS == 'strips':
    fit = StripAction.of(turningCalc(lr.bodies(GR_CASE)).rayField())
    lines.append("The Sun's stream's fit (Chebyshev degrees %d in x and %d in y), on paths it was not fitted to: %s."
                 % (fit.degrees + ('; '.join('%s Jupiter, S to %.1g m^2/s, its gradient to %.1g m/s and Bernoulli\'s'
                                             ' equation to %.1g of c^2 (%d samples)' % (where, dS, dg, e, n)
                                             for where, (n, dS, dg, e) in zip(('before', 'after'), fit.checks)),)))
  lines.append('')
  gr = {f: {b: rays[('GR', None, b, f)] for b in bs} for f in STEPS}
  names = {'exact': "General relativity written in each stream's own time (FreeFallTurning, its lapse kept%s):"
                    % {'strips': ", and the Sun's stream's time's own rate", 'bicubic': ", and its time's own rate",
                       'table': ''}[FLOWS],
           'flow': 'One potential\'s flow model, space curved (model 3.2), in each stream:'}
  for form in FORMS:
    lines.append(names[form])
    base = None
    for c in carriers:
      S = spacetime(form, c, lr.bodies(GR_CASE))
      off = {f: measured(S, {b: rays[(form, c, b, f)] for b in bs}, gr[f]) for f in STEPS}
      ext = {b: extrapolated([off[f][b] for f in STEPS]) for b in NEAR}
      if base is None:
        base = ext
      lines.append('  %s' % c)
      for b in NEAR:
        lines.append('    %2d R_J: %+.3f uas extrapolated (%s)%s; light through %s'
                     % (b, ext[b], ', '.join('%+.3f at %g' % (off[f][b], f) for f in STEPS),
                        '' if c == carriers[0] else ', %+.3f from the first carrier' % (ext[b] - base[b]),
                        path(rays[(form, c, b, STEPS[-1])][4])))
      lines.append('    100 R_J: light through %s' % path(rays[(form, c, REFERENCE, STEPS[-1])][4]))
    lines.append('')
  print('\n'.join(lines), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
