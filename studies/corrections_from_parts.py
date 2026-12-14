"""
the small corrections of models 2.3 and 3.3, built from the model's own four sources instead of taken from general
relativity's first post-Newtonian metric, and compared with the corrections the models use now
(notes/corrections-from-parts.md; docs/conclusion/from-outside.md, Term by term)

the four sources, each an operation on numbers:
  the flow             one body's field, exactly. space falls at u = sqrt(2GM/r); a clock held still is slowed by its
                       speed through space, so -g_00 = 1 - u^2/c^2, and the static space's radial rulers are
                       1/(1 - u^2/c^2) long. relabelled to harmonic coordinates, R = r - GM/c^2 (oneBody)
  special relativity   a moving body's field is its field at rest, Lorentz-boosted to its velocity (boost)
  the others' rulers   each body's own field measured with the rulers of the other bodies' space where it is: its
                       distances stretched by sqrt(1 + tr h/3), h the others' space at the body
  the ball law         clock rates multiply (ln(-g_00) is the sum of each body's own), the shifts and the spaces add,
                       and each body's field is taken from where it was, and how fast it was moving, when its pull
                       left it, carried on in a straight line to the present (Lienard and Wiechert: state)
these build the metric at any point and time, in harmonic coordinates (harmonic). general relativity's metric is
never used to build it, only to check it. then come the model's own operations:
  model 2.3   the clock condition: in the time T = t + W/c^2, clocks moving with space keep T when
              grad W . gamma^-1 grad W = c^2 (1 - A)/A, so chi's source is q = c^2/2 [c^2 (1 - A)/A - u . gamma^-1 u],
              A = -g_00 and gamma the built ones, u the potential flow; the model has q = 3 Phi^2 + psi. the built
              metric has every order in it, and the model's correction is the first post-Newtonian part, so q is
              worked out with the speed of light made larger, at three sizes, and extrapolated to where the higher
              orders vanish (firstOrder). chi is then integrated along the flow lines as engine/corrected.py does
              (traceWith, a copy of its trace with the source chosen)
  model 3.3   the built metric taken exactly to the time of the J = 0 turning flow, t = T + phi/c^2 (sliced, as
              engine/metric.py SlicedPN), its 3+1 parts read off, and the lapse's first post-Newtonian part carried
              along the flow by the model's own ChiTable (BuiltTurning, in place of FreeFallTurning's parts3)

parts (FROMPARTS_RUN, comma separated):
  metric   the built metric against general relativity's, round the Sun and the Earth on circles, at c and at a
           hundredth and two hundredths of it; each source left out in turn
  rest     model 2.3: the built q against 3 Phi^2 + psi at the points of the correction's grids, for two Suns
           200,000 km apart and for the Sun and the Earth at rest 1 AU apart; chi's grids round the two Suns from the
           built q against the model's, at the model's step and at half of it; each source left out in turn
  masses   model 2.3's test: a mass at 3,000 km/s past the two Suns (docs/part2/corrected-flow.md), in general
           relativity, model 2.2, model 2.3, and model 2.3 with its correction built (and built with a source left
           out): the furthest from general relativity's path at steps of 0.2, 0.1 and 0.05 s
  moving   model 3.3: the Sun and the Earth on circles, the J = 0 flow, round the Earth: the flow slowed, the moving
           potentials, N^2 - 1 and the space, built against the model's, at c and at a tenth and a twentieth of it;
           chi's table along the Moon's orbit, built against the model's, and both twice as fine; each source left
           out in turn

settings (environment variables, or KEY=value arguments):
  FROMPARTS_RUN       which parts (metric,rest,masses,moving)
  FROMPARTS_WORKERS   processes (8)
  FROMPARTS_FOLDER    where the logs go (logs/correctionsFromParts/correctionsFromParts_<datetime>)
  FROMPARTS_CACHE     a folder to keep chi's grids in between runs (the logs' folder)
  FROMPARTS_PERFOLD   model 2.3's grids: points for each factor of e in distance (16, the model's)
  FROMPARTS_ANGLES    and round the half circle (48, the model's)
  FROMPARTS_RADII     model 3.3's table: radii (384, the model's); the fine table has twice as many
  FROMPARTS_TURNS     and angles round the circle (96, the model's); the fine table twice as many
  FROMPARTS_SMALL     the potential U/c^2 at which model 2.3's built q is worked out (1e-4): c is multiplied by S,
                      2S and 4S, S the number that takes U/c^2 at the point to this, and the first post-Newtonian part
                      extrapolated from the three. chi's flow lines are followed to 2 km from a Sun, where U/c^2 is
                      0.74, so S is large there; q is the small difference of two large numbers, which rounds badly
                      where U/c^2 is very small, so far from the bodies S is less than 1
run: python3 studies/corrections_from_parts.py     (about 45 minutes on 8 processes; writes summary.log)

what to expect: the corrections built from the four sources are the models' own to the next order beyond the one
the models are built to. that is about a part in 10^8 at the real c round the Sun and the Earth, where it is at the
level of rounding, so the order is shown at a smaller c, where the difference falls four times when c is doubled. each
source left out puts a correction off by from a part in a million (the delay) to the whole of it. model 2.3's built
q is 3 Phi^2 + psi to about 6e-11; its built grids give the model's slope of chi to about 1.4e-5 of the grids' part,
half of what halving the step does (the rounding left where the flow lines end, 2 km from a Sun); the fast mass
follows model 2.3's own path to a few cm, 94 m and 160 m from general relativity's. model 3.3's built table gives the
model's slope along the Moon's orbit to about 1.5e-7, and 3.5e-7 with both tables twice as fine: the rounding noise
of the built source, against 7.7e-8 for the model's own table made twice as fine. the integration steps are
recorded in summary.log: chi's flow lines by the midpoint rule, chi's table by Runge-Kutta in ln r, the masses by
MetricCalculator's step
"""
import hashlib
import math
import os
import sys
import time
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body, Particle, SpecialFlowCalculator, turn
from engine.metric import MetricCalculator, FlowSpacetime, PostNewtonian, potential, bodyVelocityAt
from engine.corrected import CorrectedFlow, correction, psi, Patch, StreamChi, fill, SWITCH, CLOSE, SHARE
from engine.two_centre import TwoCentreField
from engine.carried import ChiTable, FreeFallTurning
from engine.background_frames import boxAround
from engine.backgrounds import Backgrounds, Frame, polar, steadyBackground, LOG_LINE as BACKGROUNDS_LINE
from engine.logger import LOG_DIR
from engine.constants import MS, ME, AU, REARTH, C
from multi_body_pn import DMOON
from seam_smallest import furthest
from part1_examples import write, COLOURS
from two_body_escapes import writeViewerFiles
from turning_eikonal import bodies as sunAndEarth

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
RUN = os.environ.get('FROMPARTS_RUN', 'metric,rest,masses,moving').split(',')
WORKERS = int(os.environ.get('FROMPARTS_WORKERS', '8'))
GRID = (int(os.environ.get('FROMPARTS_PERFOLD', '16')), int(os.environ.get('FROMPARTS_ANGLES', '48')))
TABLE = (int(os.environ.get('FROMPARTS_RADII', '384')), int(os.environ.get('FROMPARTS_TURNS', '96')))
FINE_TABLE = (2*TABLE[0], 2*TABLE[1])
SMALL = float(os.environ.get('FROMPARTS_SMALL', '1e-4'))

D = 2e8      #m between the two Suns of model 2.3's test (studies/corrected_flow.py)
SETUPS = {   #the bodies at rest, and the reach of the correction's grids: nearest to each body, and furthest
  'masses': (lambda: [Body(MS, -D/2, 0.0), Body(MS, D/2, 0.0)], (1e-3*D, 1e-3*D), 5*D),
  'lunar': (lambda: [Body(MS, -AU, 0.0), Body(ME)], (0.01*AU, 0.5*REARTH), 2*AU),
}
MASSES = [('a mass at 3,000 km/s that stays on one side of the seam', (-0.25, -1.5), (0.0, 1.0), 3e6),
          ('a mass at 3,000 km/s across the middle', (-1.0, 0.25), (1.0, 0.0), 3e6)]
PIECES = {'built': {}, 'no flow': {'flow': False}, 'no boost': {'sr': False}, 'no rulers': {'ep': False},
          'clocks add': {'multiply': False}, 'no delay': {'delay': False}}
LEFT_OUT = ('no flow', 'no boost', 'no rulers', 'clocks add', 'no delay')
SAYS = {'built': 'built from the four sources',
        'no flow': "the flow left out: each body's own field to Newton's order only",
        'no boost': "special relativity left out: each body's field at rest carried along unboosted",
        'no rulers': "the others' rulers left out: each body's distances not stretched",
        'clocks add': "the ball law's clock rates added, not multiplied",
        'no delay': "the ball law's delay left out: each body's field from where it is now"}
RINGS = (1e7, 3e7, 1e8, DMOON, 1e9, 2e9)      #m from the Earth: model 3.3's points


#the four sources

def ownParts(m, R, flow=True):
  """one body's own field at rest, at the harmonic distance R from it (m = GM/c^2): h_00, and the space's offsets from
  flat along the radius and across it. flow: from the flow, exactly; not flow: to Newton's order only, 2m/R"""
  q = m/R
  if not flow:
    return 2*q, 2*q, 2*q
  u2 = 2*m/(R + m)          #(u/c)^2, space falling at u = sqrt(2GM/r), r = R + m the flow's own radius
  #a clock held still is slowed by its speed through space: -g_00 = 1 - u^2/c^2. the radial rulers are 1/(1 - u^2/c^2)
  #long, and dr/dR = 1. across, (r/R)^2 - 1, worked out as 2q + q^2: subtracting nearly equal squares rounds badly
  return u2, u2/(1 - u2), 2*q + q*q


def oneBody(m, X, flow=True):
  """one body's own field at rest, at X (3 numbers, m) from it: the offsets from flat space-time, h (4 x 4, index 0 the
  time ct, in units with c = 1)"""
  R = math.sqrt(X @ X)
  n = X/R
  h00, radial, side = ownParts(m, R, flow)
  h = np.zeros((4, 4))
  h[0, 0] = h00
  h[1:, 1:] = side*np.eye(3) + (radial - side)*np.outer(n, n)
  return h


def boost(beta):
  """the Lorentz boost into the frame of a body moving at beta (3 numbers, v/c): x' = L x, index 0 the time ct"""
  b2 = beta @ beta
  L = np.eye(4)
  if b2 == 0:
    return L
  root = math.sqrt(1 - b2)
  L[0, 0] = 1/root
  L[0, 1:] = L[1:, 0] = -beta/root
  L[1:, 1:] += np.outer(beta, beta)/(root*(1 + root))      #(gamma - 1) beta beta/beta^2, without cancelling
  return L


def state(b, x, t, c, delay=True):
  """where the body's field at x and t is taken from: x less the body's place, and the body's velocity. with the
  delay, the body is where it was when its pull left it for x, and how fast it was moving then, carried on in a
  straight line to t (Lienard and Wiechert). for a body on a circle, worked out from its place at t, as each of its
  small changes over the delay, so that they are not lost in the rounding of its place"""
  z = b.at(t)
  d0 = np.asarray(x, dtype=float) - z
  W = getattr(b, 'circling', 0.0)
  if not delay or not W:
    return d0, bodyVelocityAt(b, t)
  side = np.array([-z[1], z[0]])
  tau = math.sqrt(d0 @ d0)/c
  for _ in range(8):
    th = W*tau
    dz = z*(-2*math.sin(th/2)**2) - side*math.sin(th)          #its place then, less its place at t
    tau = math.sqrt((d0 - dz) @ (d0 - dz))/c
  th = W*tau
  f1 = th*math.sin(th) - 2*math.sin(th/2)**2
  f2 = (-th**3/3 + th**5/30) if th < 1e-3 else th*math.cos(th) - math.sin(th)
  then = z*math.cos(th) - side*math.sin(th)
  return d0 - (z*f1 + side*f2), W*np.array([-then[1], then[0]])   #(its place then, carried on) less its place at t


def harmonic(bodies, x, t, c, flow=True, sr=True, ep=True, multiply=True, delay=True):
  """the metric at x (2 numbers, in the bodies' plane) and t, built from the four sources: -g_00 - 1, and the offsets
  from flat, h (4 x 4, index 0 the time ct, units with c = 1). the keywords leave a source out"""
  ms = [b.GM/c**2 for b in bodies]
  log, h = 0.0, np.zeros((4, 4))
  for k, b in enumerate(bodies):
    ruler = 1.0
    if ep:
      #the other bodies' own space where this body is: its distances measured with their rulers
      here = b.at(t)
      stretch = sum(np.trace(oneBody(ms[j], np.array([*(here - o.at(t)), 0.0]), flow)[1:, 1:])
                    for j, o in enumerate(bodies) if j != k)
      ruler = math.sqrt(1 + stretch/3)
    d, v = state(b, x, t, c, delay)
    D = ruler*np.array([d[0], d[1], 0.0])
    if sr:
      L = boost(np.array([v[0], v[1], 0.0])/c)
      own = L.T @ oneBody(ms[k], L[1:, 1:] @ D, flow) @ L      #the field at rest where x is in the body's frame
    else:
      own = oneBody(ms[k], D, flow)
    log += math.log1p(-own[0, 0]) if multiply else -own[0, 0]
    h += own
  mg = math.expm1(log) if multiply else log
  h[0, 0] = -mg
  return mg, h


def restMetric(GMs, places, p, c, flow=True, sr=True, ep=True, multiply=True, delay=True):
  """harmonic() for bodies at rest, in plain numbers for speed (special relativity and the delay have nothing to do
  there): -g_00 - 1, and the space's offsets in the plane, h_xx, h_xy, h_yy"""
  n = len(GMs)
  ms = [g/(c*c) for g in GMs]
  log = hxx = hxy = hyy = 0.0
  for k in range(n):
    ruler = 1.0
    if ep:
      stretch = 0.0
      for j in range(n):
        if j != k:
          _, radial, side = ownParts(ms[j], math.hypot(places[k][0] - places[j][0], places[k][1] - places[j][1]), flow)
          stretch += radial + 2*side
      ruler = math.sqrt(1 + stretch/3)
    dx, dy = p[0] - places[k][0], p[1] - places[k][1]
    r = math.hypot(dx, dy)
    nx, ny = dx/r, dy/r
    h00, radial, side = ownParts(ms[k], ruler*r, flow)
    log += math.log1p(-h00) if multiply else -h00
    hxx += side + (radial - side)*nx*nx
    hxy += (radial - side)*nx*ny
    hyy += side + (radial - side)*ny*ny
  return (math.expm1(log) if multiply else log), hxx, hxy, hyy


def restSource(GMs, places, p, u, c, **pieces):
  """model 2.3's source from the built metric at the speed of light c: q = c^2/2 [c^2 (1 - A)/A - u . gamma^-1 u], A =
  -g_00 and gamma the built ones, u the potential flow at p (m/s)"""
  mg, hxx, hxy, hyy = restMetric(GMs, places, p, c, **pieces)
  det = (1 + hxx)*(1 + hyy) - hxy*hxy
  ugu = (u[0]*u[0]*(1 + hyy) - 2*u[0]*u[1]*hxy + u[1]*u[1]*(1 + hxx))/det
  return 0.5*c*c*(-c*c*mg/(1 + mg) - ugu)


def firstOrder(f, size, small=None):
  """the first post-Newtonian part of f(c), where the potential U/c^2 is size: f worked out at c times S, 2S and 4S,
  S the number that takes U/c^2 to small, and the polynomial in 1/c^2 through them taken to 1/c^2 = 0 (Richardson's
  extrapolation)"""
  S = math.sqrt(size/(small or SMALL))
  scales = (S, 2*S, 4*S)
  xs = [1/(s*s) for s in scales]
  total = 0.0
  for i, s in enumerate(scales):
    w = 1.0
    for j, x in enumerate(xs):
      if j != i:
        w *= x/(x - xs[i])
    total += w*f(C*s)
  return total


def sliced(mg, h, c, grad, phiT):
  """the built metric in the time t = T + phi/c^2, exactly (engine/metric.py SlicedPN): from -g_00 - 1 (mg) and h at
  the point's harmonic time, and the flow u0 = grad phi with phi_T; returns the flow u, gamma - delta, N^2 - 1, and
  the flow's correction gamma u - u0, worked out without rounding against u0"""
  gw = -c*h[0, 1:3]                        #the harmonic metric's own flow, lowered (m/s)
  K = h[1:3, 1:3] - (1 + mg)*np.outer(grad, grad)/c**2 - (np.outer(grad, gw) + np.outer(gw, grad))/c**2
  a0 = phiT/c**2
  A = 1 + a0
  gu = A*((1 + mg)*grad + gw)
  u = (np.eye(2) - K + K @ K) @ gu
  s = (2*a0 + a0*a0) + A*A*mg + (gu @ u)/c**2
  return u, K, s, (a0 + mg + a0*mg)*grad + A*gw


def grMetric(bodies, x, t, c):
  """general relativity's first post-Newtonian metric (engine/metric.py PostNewtonian), for the checks only: -g_00 - 1,
  h as harmonic() gives it, and -g_00's first post-Newtonian part"""
  U, Uj, psi_ = PostNewtonian(bodies).terms(np.asarray(x, dtype=float), t)
  first = 2*(U*U - psi_)/c**4
  mg = -2*U/c**2 + first
  h = np.zeros((4, 4))
  h[0, 0] = -mg
  h[0, 1:3] = h[1:3, 0] = -4*Uj/c**3
  h[1:, 1:] = 2*U/c**2*np.eye(3)
  return mg, h, first


def setC(scale):
  """c times scale, everywhere it is used in this process (studies/lapse_moon.py setC)"""
  c = 299792458.0
  for name in list(sys.modules):
    m = sys.modules[name]
    if (name.startswith('engine.') or name in ('__main__', '__mp_main__', 'corrections_from_parts')) and hasattr(m, 'C'):
      m.C = c*scale
  globals()['C'] = c*scale


#model 2.3

def traceWith(job):
  """engine/corrected.py's trace, step for step, with chi's source chosen by job's last two items: the variant
  ('model': 3 Phi^2 + psi, as the model has it; 'built', or built with a source left out) and how small U/c^2 is made
  to take the built q's first post-Newtonian part (firstOrder)"""
  specs, i, point, share, end, variant, small = job
  pair = [Body(m, x, y) for m, x, y in specs]
  try:
    source = TwoCentreField(pair).sources[i]
    GM = [b.GM for b in pair]
    where = [np.array(b.pos, dtype=float) for b in pair]
    apart = float(np.linalg.norm(where[1] - where[0]))
    U = lambda p: sum(g/math.hypot(p[0] - w[0], p[1] - w[1]) for g, w in zip(GM, where))
    cross = lambda p: -sum(GM[a]/math.hypot(p[0] - where[a][0], p[1] - where[a][1])*GM[1 - a]/apart for a in (0, 1))
    if variant == 'model':
      def q(p, u):
        Up = U(p)
        return 3*Up*Up + cross(p)
    else:
      pieces = PIECES[variant]
      def q(p, u):
        return firstOrder(lambda c: restSource(GM, where, p, u, c, **pieces), U(p)/C**2, small)

    def rate(p, u):
      #the lone body's part changes along this flow line at the rate u . grad of it (engine/corrected.py)
      d = p - where[i]
      return q(p, u) + 1.5*math.sqrt(2)*GM[i]**1.5*(u @ d)/math.hypot(d[0], d[1])**2.5

    pos, total = np.array(point, dtype=float), 0.0
    for _ in range(400000):
      r = math.hypot(pos[0] - where[i][0], pos[1] - where[i][1])
      if r < end:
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


def layout(bodies, inner, outer, perfold, angles):
  """the grids as engine/corrected.py correction() lays them out: for each body's stream, one round its own body and
  one round the other"""
  apart = float(np.linalg.norm(bodies[1].pos - bodies[0].pos))
  grid = lambda lo, hi: np.linspace(math.log(lo), math.log(hi), int(math.ceil(math.log(hi/lo)*perfold)) + 1)
  patches = []
  for i in (0, 1):
    j = 1 - i
    axis = (bodies[j].pos - bodies[i].pos)/apart
    patches.append((Patch(bodies[i].pos, axis, grid(inner[i], outer), np.zeros((1, angles + 1))),
                    Patch(bodies[j].pos, -axis, grid(inner[j], 2*SWITCH*apart), np.zeros((1, angles + 1)))))
  return patches, apart


def gridJobs(setup, grid, share, variant, small):
  """the flow lines to follow for the grids, as engine/corrected.py correction() makes them (None: no value there),
  and the grids' shapes"""
  make, inner, outer = SETUPS[setup]
  bodies = make()
  patches, apart = layout(bodies, inner, outer, *grid)
  specs = tuple((b.mass, float(b.pos[0]), float(b.pos[1])) for b in bodies)
  jobs, shapes = [], []
  for i, pair in enumerate(patches):
    for which, patch in enumerate(pair):
      pts = patch.points()
      shapes.append((len(pts), len(pts[0])))
      for row in pts:
        for p in row:
          far = math.hypot(*(p - bodies[1 - i].pos))
          skip = which == 0 and far < CLOSE*apart
          jobs.append(None if skip else (specs, i, (float(p[0]), float(p[1])), share, min(1e-4*apart, 0.01*inner[i]),
                                         variant, small))
  return jobs, shapes


def gridPath(setup, grid, share, variant, small, cache):
  make, inner, outer = SETUPS[setup]
  specs = tuple((b.mass, float(b.pos[0]), float(b.pos[1])) for b in make())
  key = repr((specs, inner, outer, tuple(grid), share, SWITCH, CLOSE, variant, small))
  return os.path.join(cache, 'fromparts_%s.npz' % hashlib.md5(key.encode()).hexdigest()[:16])


def keepGrids(jobs, shapes, done, path):
  """the lines' chi into the grids, the missing values filled as engine/corrected.py does, kept at path"""
  done = iter(done)
  flat = np.array([float('nan') if job is None else next(done) for job in jobs])
  found, at = [], 0
  for rows, cols in shapes:
    found.append(fill(flat[at:at + rows*cols].reshape(rows, cols)))
    at += rows*cols
  np.savez(path, **{'v%d' % k: v for k, v in enumerate(found)})


def streams(setup, grid, share, variant, small, cache):
  """each body's stream's chi (engine/corrected.py StreamChi) from the kept grids of a source variant"""
  make, inner, outer = SETUPS[setup]
  bodies = make()
  patches, apart = layout(bodies, inner, outer, *grid)
  data = np.load(gridPath(setup, grid, share, variant, small, cache))
  out = []
  for i, pair in enumerate(patches):
    for which, patch in enumerate(pair):
      patch.values = data['v%d' % (2*i + which)]
    out.append(StreamChi(bodies[i], pair[0], pair[1], SWITCH*apart))
  return out


def lone(chi, pos):
  """the lone body's part of a stream's slope (engine/corrected.py StreamChi)"""
  d = np.asarray(pos, dtype=float) - chi.body.pos
  r = math.hypot(d[0], d[1])
  return 1.5*math.sqrt(2)*chi.body.GM**1.5*d/r**2.5


def massJob(job):
  """one mass past the two Suns (studies/corrected_flow.py massJob). job is (which mass, the model, the source of
  model 2.3's correction, how much the step is cut, the grid, how small U/c^2 is made for the built q, the cache)"""
  which, model, variant, halve, grid, small, cache = job
  make, inner, outer = SETUPS['masses']
  bodies = make()
  if model == 'GR':
    S = PostNewtonian(bodies)
  elif model == '2.2':
    S = FlowSpacetime(SpecialFlowCalculator(bodies, 2), transverse='flow')
  elif variant == 'model':
    S = CorrectedFlow(SpecialFlowCalculator(bodies, 2), correction(bodies, inner, outer, perfold=grid[0], angles=grid[1],
                                                                    workers=1, cache=cache))
  else:
    S = CorrectedFlow(SpecialFlowCalculator(bodies, 2), streams('masses', grid, SHARE, variant, small, cache))
  calc = MetricCalculator(S)
  _, start, direction, speed = MASSES[which]
  p = Particle()
  p.pos = np.array(start)*D
  v = speed*np.array(direction)
  if model != 'GR':
    region = S.region(p.pos, 0.0)
    slope = S.gradW(p.pos, 0.0, region) if model == '2.3' else -S.calc.flow(p.pos, region, 0.0)
    v = v/(1 + (slope @ v)/C**2)
  calc.initPV(p, v)
  pts = [p.pos.copy()]
  while np.linalg.norm(p.pos) < 3.0*D and len(pts) < 400000:
    calc.move(p, 0.2/halve)
    pts.append(p.pos.copy())
  return job[:4], np.array(pts)


#model 3.3

class BuiltTurning:
  """model 3.3's parts from the built metric: the J = 0 turning flow's time, with the model's own flow u0, Bernoulli's
  phi_T = U - |u0|^2/2, its regions, and the point's harmonic time t + Delta/c^2 (FreeFallTurning.shift's Delta), and
  the built metric taken exactly to that time. parts3 is FreeFallTurning's, so the model's ChiTable can use it"""

  def __init__(self, bodies, model=None, **pieces):
    self.model = model or FreeFallTurning(bodies, lapse=True)
    self.bodies = self.model.bodies
    self.pieces = pieces

  def timeOffset(self, x, t, region):
    """Delta = phi(x) - phi(body), the flow's potential, as FreeFallTurning.shift has it"""
    y = turn(x, -self.model.omega*t)
    return -(self.model.field.action(y, region) - self.model.field.offsets[region])

  def pieces3(self, x, t, region, harmonicMetric=None):
    """the flow, gamma - delta, N^2 - 1 and the flow's correction gamma u - u0; harmonicMetric(x, t): -g_00 - 1 and h
    from elsewhere (general relativity's, for check 0)"""
    u0 = self.model.baseFlow(x, t, region)
    phiT = potential(self.bodies, x, t) - (u0 @ u0)/2
    th = t + self.timeOffset(x, t, region)/C**2
    mg, h = (harmonicMetric or (lambda y, s: harmonic(self.bodies, y, s, C, **self.pieces)))(x, th)
    return sliced(mg, h, C, u0, phiT)

  def parts3(self, x, t, region):
    return self.pieces3(x, t, region)[:3]


def tableJob(job):
  """model 3.3's chi table round the Earth (engine/carried.py ChiTable) from a source variant. job is (the variant,
  (radii, angles))"""
  variant, (radii, angles) = job
  start = time.time()
  bs = sunAndEarth()
  source = FreeFallTurning(bs, lapse=True) if variant == 'model' else BuiltTurning(bs, **PIECES[variant])
  return job, ChiTable(source, 1, radii=radii, angles=angles), time.time() - start


def movingParts(model, x, k, pieces='built', harmonicMetric=None):
  """the J = 0 time's flow correction gamma u - u0, gamma - delta and N^2 - 1 at x (t = 0): the model's (its parts3,
  and its correction as parts3 works it out), or built (pieces), or general relativity's metric taken exactly to the
  time (harmonicMetric)"""
  if pieces == 'model':
    u0 = model.baseFlow(x, 0.0, k)
    _, h, s = model.parts3(x, 0.0, k)
    U, Uj, _ = model.pn.terms(x, 0.0)
    return u0*(U - (u0 @ u0)/2 - 2*U)/C**2 + 4*Uj/C**2, h, s
  _, K, s, a = BuiltTurning(model.bodies, model, **PIECES.get(pieces, {})).pieces3(x, 0.0, k, harmonicMetric)
  return a, K, s


#the parts

def fmt(x):
  return '%9.2e' % x


def metricPart(lines):
  """check 1: the built metric against general relativity's, round the Sun and the Earth on circles"""
  bs = sunAndEarth()
  zS, zE = bs[0].at(0.0), bs[1].at(0.0)
  points = [zE + r*np.array([math.cos(a), math.sin(a)]) for r in (1e7, 1e8, DMOON, 1e9) for a in (0.3, 1.9, 3.5, 5.1)]
  points += [zS + f*AU*np.array([math.cos(a), math.sin(a)]) for f in (0.3, 0.6) for a in (1.0, 4.0)]
  lines.append('1. The metric built from the four sources, against general relativity\'s first post-Newtonian metric,'
               ' in harmonic coordinates: the Sun and the Earth on circles, at t = 0, at %d points (four rings round the'
               ' Earth, from 10,000 km to 1,000,000 km, and two round the Sun). The largest difference, as a share of'
               ' general relativity\'s own:' % len(points))
  lines.append('   %-58s %12s %12s %12s' % ('', "-g_00's 1PN", 'g_0i', 'space'))

  def worst(c, pieces):
    e = np.zeros(3)
    for x in points:
      mgG, hG, first = grMetric(bs, x, 0.0, c)
      mgB, hB = harmonic(bs, x, 0.0, c, **pieces)
      U = potential(bs, x, 0.0)
      e = np.maximum(e, [abs(mgB + 2*U/c**2 - first)/abs(first),
                         np.linalg.norm(hB[0, 1:3] - hG[0, 1:3])/np.linalg.norm(hG[0, 1:3]),
                         np.linalg.norm(hB[1:, 1:] - hG[1:, 1:])/np.linalg.norm(hG[1:, 1:])])
    return e

  order = {}
  for scale in (1.0, 0.01, 0.005):
    order[scale] = worst(C*scale, {})
    lines.append('   %-58s %s' % ('built, at c' if scale == 1 else 'built, at c x %g' % scale,
                                  ' '.join('%12.2e' % v for v in order[scale])))
  lines.append('   %-58s %s' % ('the next order: c x 0.01 to c x 0.005 (4 if it is)',
                                ' '.join('%12.2f' % v for v in order[0.005]/order[0.01])))
  for name in LEFT_OUT:
    lines.append('   %-58s %s' % (SAYS[name] + ', at c', ' '.join('%12.2e' % v for v in worst(C, PIECES[name]))))
  #the plain-number build for bodies at rest is the same build
  two = SETUPS['masses'][0]()
  gap = 0.0
  for x in [np.array([0.3*D, 0.4*D]), np.array([-0.49*D, 0.01*D]), np.array([2*D, -3*D])]:
    for name in ('built', 'no flow', 'no rulers', 'clocks add'):
      mg, h = harmonic(two, x, 0.0, C, **PIECES[name])
      mg2, hxx, hxy, hyy = restMetric([b.GM for b in two], [b.pos for b in two], x, C, **PIECES[name])
      gap = max(gap, abs(mg2 - mg)/abs(mg), max(abs(hxx - h[1, 1]), abs(hxy - h[1, 2]), abs(hyy - h[2, 2]))/abs(h[1, 1]))
  lines.append('   the build for bodies at rest in plain numbers (model 2.3\'s), against the general one, two Suns: %.1e'
               % gap)
  lines.append('')
  print('\n'.join(lines[-(len(LEFT_OUT) + 7):]), flush=True)


def sourcePoints(setup, every=4):
  """the points of the correction's grids (every few radii and angles), with the potential flow at each"""
  make, inner, outer = SETUPS[setup]
  bodies = make()
  flow = SpecialFlowCalculator(bodies, 2)
  patches, _ = layout(bodies, inner, outer, *GRID)
  out = []
  for pair in patches:
    for patch in pair:
      for row in patch.points()[::every]:
        for p in row[::every]:
          if min(np.linalg.norm(p - b.pos) for b in bodies) > 0:
            out.append((p, flow.flow(p, flow.region(p, 0.0), 0.0)))
  return bodies, out


def sourcePart(lines):
  """check 2, first half: model 2.3's source q, built, against 3 Phi^2 + psi"""
  lines.append("2. Model 2.3's source q of chi: built (the clock condition on the built metric, its first post-Newtonian"
               ' part taken from q with c changed until U/c^2 is %g, and extrapolated), against the model\'s 3 Phi^2 + psi,'
               ' at the points of the correction\'s grids. The difference, as a share of the size of the model\'s'
               ' terms, 3 Phi^2 + |psi|:' % SMALL)
  for setup, label in (('masses', 'two Suns at rest 200,000 km apart'), ('lunar', 'the Sun and the Earth at rest 1 AU apart')):
    bodies, pts = sourcePoints(setup)
    GMs, places = [b.GM for b in bodies], [b.pos for b in bodies]
    errs = {name: [] for name in ['built', 'no flow', 'no rulers', 'clocks add']}
    raw, ratio = [], []
    for p, u in pts:
      U = potential(bodies, p, 0.0)
      ps = psi(bodies, p)
      model = 3*U*U + ps
      size = 3*U*U + abs(ps)
      for name in errs:
        built = firstOrder(lambda c: restSource(GMs, places, p, u, c, **PIECES[name]), U/C**2)
        errs[name].append(abs(built - model)/size)
      at1, at2 = restSource(GMs, places, p, u, C) - model, restSource(GMs, places, p, u, 2*C) - model
      raw.append(abs(at1)/size)
      if at2 != 0:
        ratio.append(at1/at2)
    lines.append('   %s, %d points' % (label, len(pts)))
    lines.append('     %-62s largest %s, median %s' % ('built', fmt(max(errs['built'])), fmt(np.median(errs['built']))))
    if setup == 'masses':     #round the Sun and the Earth, U/c^2 is 10^-8, and the next order is in the rounding
      lines.append('     %-62s largest %s, median %s; at c x 2, smaller by a median %.2f (4 if it is the next order)'
                   % ('built, q itself at c (every order in it)', fmt(max(raw)), fmt(np.median(raw)), np.median(ratio)))
    for name in ('no flow', 'no rulers', 'clocks add'):
      lines.append('     %-62s largest %s, median %s' % (SAYS[name], fmt(max(errs[name])), fmt(np.median(errs[name]))))
  lines.append('   (special relativity and the delay have nothing to do for bodies at rest)')
  lines.append('')
  print('\n'.join(lines[-12:]), flush=True)


def gridPart(lines, model, other, built, cache):
  """check 0 and check 2, second half: chi's grids round the two Suns from the built q, against the model's. model
  and other: the model's streams at its step and at half of it (engine/corrected.py correction()); built: the built
  variants' streams, by (variant, share)"""
  make, inner, outer = SETUPS['masses']
  bodies = make()
  flow = SpecialFlowCalculator(bodies, 2)
  #check 0: the study's copy of the trace, with the model's source, against the model's own grids, value for value
  jobs, shapes = gridJobs('masses', GRID, SHARE, 'model', SMALL)
  values = np.concatenate([np.ravel(v) for s in model for v in (s.own.values, s.other.values)])
  picks = [k for k in range(0, len(jobs), max(1, len(jobs)//60)) if jobs[k] is not None][:60]
  same = sum(1 for k in picks if traceWith(jobs[k]) == values[k])
  lines.append("3. Model 2.3's correction chi on its grids round the two Suns (%d points for each factor of e in distance,"
               ' %d round the half circle), its flow lines followed by the midpoint rule, each step %g of the distance'
               ' to the nearer body, and %g.' % (GRID + (SHARE, SHARE/2)))
  lines.append("   check 0: the study's copy of the model's trace, with the model's source, gives the model's own grid"
               ' value at %d of %d grid points picked across the grids, to the last digit' % (same, len(picks)))
  #the slopes at points round each body, each in its own stream
  pts = [b.pos + f*D*np.array([math.cos(a), math.sin(a)]) for b in bodies
         for f in (0.002, 0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.35, 0.5, 1, 2, 4) for a in 2*math.pi*(np.arange(36) + 0.5)/36]
  pts = [p for p in pts if min(np.linalg.norm(p - b.pos) for b in bodies) > 1.5e-3*D]
  regions = [flow.region(p, 0.0) for p in pts]

  def slopes(chis):
    return np.array([chis[k].slope(p) for p, k in zip(pts, regions)])

  base = {SHARE: slopes(model), SHARE/2: slopes(other)}
  lones = np.array([lone(model[k], p) for p, k in zip(pts, regions)])
  part = np.max(np.linalg.norm(base[SHARE] - lones, axis=1))
  whole = np.max(np.linalg.norm(base[SHARE], axis=1))
  lines.append("   the slope of chi at %d points round the Suns, from 0.002 to 4 times their distance, each in its own"
               " stream: the grids' part of the model's is up to %.3e m^2/s, a correction to the flow of up to %.2e"
               " m/s (with the lone body's part, %.2e m/s). The largest difference, as a share of the grids' part's"
               " largest:" % (len(pts), part, part/C**2, whole/C**2))
  share = lambda a, b: np.max(np.linalg.norm(a - b, axis=1))/part
  lines.append('     %-66s %s' % ('the model, its step halved, less the model', fmt(share(base[SHARE/2], base[SHARE]))))
  for (variant, step), chis in built.items():
    ref = base[step]
    label = '%s, less the model%s' % (SAYS[variant], '' if step == SHARE else ', both at the step halved')
    lines.append('     %-66s %s' % (label, fmt(share(slopes(chis), ref))))
  lines.append('')
  print('\n'.join(lines[-(len(built) + 5):]), flush=True)


FORMS = [('GR', None), ('2.2', None), ('2.3', 'model'), ('2.3', 'built'), ('2.3', 'no rulers'), ('2.3', 'clocks add')]


def massesPart(lines, runs, folder, cache):
  """model 2.3's test: masses at 3,000 km/s past the two Suns (runs: the pool's massJob results, coming); the
  viewer's files and backgrounds"""
  forms = FORMS
  out = dict(runs.get())
  lines.append("4. Model 2.3's test: a mass at 3,000 km/s past the two Suns, started with the same velocity in general"
               " relativity's time in every model. The furthest it gets from general relativity's path (m), at steps of"
               ' 0.2, 0.1 and 0.05 s (MetricCalculator, as studies/corrected_flow.py):')
  names = {('2.2', None): 'model 2.2, the flow slowed', ('2.3', 'model'): 'model 2.3, its correction as it is',
           ('2.3', 'built'): 'model 2.3, its correction built from the four sources',
           ('2.3', 'no rulers'): "model 2.3, its correction built without the others' rulers",
           ('2.3', 'clocks add'): 'model 2.3, its correction built with clock rates added'}

  def apart(a, b):
    """the largest distance between two paths at the same times (the same step)"""
    n = min(len(a), len(b))
    return float(np.max(np.linalg.norm(a[:n] - b[:n], axis=1)))

  for w, (label, _, _, _) in enumerate(MASSES):
    lines.append('   %s' % label)
    for m, v in forms[1:]:
      lines.append('     %-62s %s' % (names[(m, v)], ', '.join('%10.2f' % furthest(out[(w, m, v, h)], out[(w, 'GR', None, h)])
                                                             for h in (1, 2, 4))))
    lines.append('     %-62s %s' % ("built, from model 2.3's own path at the same times", ', '.join(
      '%10.2e' % apart(out[(w, '2.3', 'built', h)], out[(w, '2.3', 'model', h)]) for h in (1, 2, 4))))
  lines.append('')
  print('\n'.join(lines[-(2 + 7*len(MASSES)):]), flush=True)
  #the viewer: the paths at the finest step, and the built flow behind them
  bodies = SETUPS['masses'][0]()
  notes = lambda w, m, v: ['model: %s' % ({'GR': "general relativity's first post-Newtonian metric",
                                           '2.2': 'model 2.2, the flow slowed'}.get(m) or 'model 2.3, its correction %s'
                                          % ('as it is' if v == 'model' else SAYS[v])),
                           'start: %s' % MASSES[w][0], 'step: 0.05 s (MetricCalculator)']
  made = []
  for w in range(len(MASSES)):
    for (m, v), colour in zip([('GR', None), ('2.2', None), ('2.3', 'model'), ('2.3', 'built')], COLOURS):
      pts = out[(w, m, v, 4)]
      rows = [(0.05*k, x, y) for k, (x, y) in enumerate(pts)]
      name = 'mass%d_%s' % (w + 1, {'GR': 'gr', '2.2': 'model22'}.get(m) or 'model23_' + v)
      made.append((write(folder, name, SpecialFlowCalculator(bodies, 2), rows, ['t', 'pos_x', 'pos_y'], notes(w, m, v)),
                   colour))
  bg = Backgrounds()
  built = CorrectedFlow(SpecialFlowCalculator(bodies, 2), streams('masses', GRID, SHARE, 'built', SMALL, cache))
  model = CorrectedFlow(SpecialFlowCalculator(bodies, 2), correction(bodies, *SETUPS['masses'][1:], perfold=GRID[0],
                                                                     angles=GRID[1], workers=1, cache=cache))

  class FlowOf:
    """a spacetime's flow as engine/backgrounds.py asks a calculator for it"""
    def __init__(self, S):
      self.S, self.bodies = S, S.bodies
    def flow(self, pos, region=None, t=0.0):
      return self.S.flow(np.asarray(pos, dtype=float), t, region)
    def region(self, pos, t=0.0):
      return self.S.calc.region(np.asarray(pos, dtype=float), t)

  steadyBackground(bg, FlowOf(built), boxAround([path for path, _ in made]), "model 2.3's flow, its correction built",
                   'The flow of space u (grey arrows) and its acceleration g (dark arrows) round two bodies of the'
                   " Sun's mass at rest 200,000 km apart: model 2.3's potential flow, corrected so that clocks moving"
                   " with space keep the time, with the correction chi built from the model's four sources (the flow,"
                   " special relativity, the other bodies' rulers and the ball law) instead of taken from general"
                   " relativity's metric. The correction is about U/c^2 of the flow, a few parts in a hundred thousand"
                   " between the bodies, so the arrows look as the potential flow's do.")

  def size(S, other=None):
    def f(X, Y, t):
      out = []
      for x, y in zip(X, Y):
        p = np.array([x, y])
        k = S.calc.region(p, 0.0)
        g = S.chis[k % 2].slope(p) - (other.chis[k % 2].slope(p) if other is not None else 0.0)
        out.append(math.hypot(g[0], g[1])/C**2)
      return np.array(out)
    return f

  frame = Frame([0.0], x=0.0, y=0.0)
  bg.add("the correction's size", "A colour map of how much model 2.3's correction changes the flow, |grad chi|/c^2 in"
         " m/s, with chi built from the model's four sources. It is largest close to each body, where chi's own part"
         " goes as one over the square root of the distance, and it follows the seam between the bodies' regions,"
         ' where the two streams meet.').scalar('|grad chi|/c^2 (m/s)', size(built), polar(1e-3*D, 50*D, 200, 128),
                                               [0.0], frame)
  bg.add("built less the model's", "A colour map of how far model 2.3's correction built from the four sources is from"
         " the one the model uses now, taken from general relativity's metric: the size of the difference between the"
         " two changes to the flow, in m/s. The built correction is the first post-Newtonian part of what the four"
         " sources give, so the two are the same but for the rounding of the numbers, and the map shows how small"
         " that is beside the correction itself.").scalar('|grad chi built - grad chi model|/c^2 (m/s)', size(built, model),
                                         polar(1e-3*D, 50*D, 200, 128), [0.0], frame)
  bg.write(os.path.join(folder, 'fast_masses.backgrounds.json'))
  for path, _ in made:
    with open(path[:-4] + '.log', 'a') as log:
      log.write('%s fast_masses.backgrounds.json\n' % BACKGROUNDS_LINE)
  writeViewerFiles(folder, 'fast_masses', made)


def movingPart(lines, tables):
  """check 3: model 3.3's parts round the Earth, built against the model's; then chi's tables along the Moon's orbit"""
  bs = sunAndEarth()
  zE = bs[1].at(0.0)
  model = FreeFallTurning(bs, lapse=True)
  pts = [(r, zE + r*np.array([math.cos(a), math.sin(a)])) for r in RINGS for a in 2*math.pi*(np.arange(12) + 0.25)/12]
  pts = [(r, x, model.region(x, 0.0)) for r, x in pts]

  def compare(make):
    """per ring, the largest of each difference as a share of the ring's largest model value"""
    worst = np.zeros(5)
    for r in RINGS:
      ring = [(x, k) for q, x, k in pts if q == r]
      ref = [movingParts(model, x, k, 'model') for x, k in ring]
      got = [make(x, k) for x, k in ring]
      U = [model.pn.terms(x, 0.0) for x, k in ring]
      u0 = [model.baseFlow(x, 0.0, k) for x, k in ring]
      slowed = [w*(potential(bs, x, 0.0) - (w @ w)/2 - 2*T[0])/C**2 for w, (x, k), T in zip(u0, ring, U)]
      moving = [4*T[1]/C**2 for T in U]
      noBoost = [movingParts(model, x, k, 'no boost')[0] for x, k in ring] if got[0][3] is not None else None
      big = lambda vals: max(np.linalg.norm(v) for v in vals)
      rows = [max(abs(g[2] - m[2]) for g, m in zip(got, ref))/big([m[2] for m in ref]),
              max(np.linalg.norm(g[0] - m[0]) for g, m in zip(got, ref))/big([m[0] for m in ref]),
              max(np.linalg.norm(g[1] - m[1]) for g, m in zip(got, ref))/big([m[1] for m in ref])]
      if noBoost is not None:
        rows += [max(np.linalg.norm(nb - s) for nb, s in zip(noBoost, slowed))/big(slowed),
                 max(np.linalg.norm(g[0] - nb - mv) for g, nb, mv in zip(got, noBoost, moving))/big(moving)]
      else:
        rows += [0.0, 0.0]
      worst = np.maximum(worst, rows)
    return worst

  built = lambda x, k: movingParts(model, x, k, 'built') + (True,)
  lines.append("5. Model 3.3: the Sun and the Earth on circles, in the time of the J = 0 turning flow, at t = 0, at %d"
               " points round the Earth (12 on each of rings at %s km). Built less the model's, as a share of the"
               " model's largest on the ring (the largest over the rings):"
               % (len(pts), ', '.join('{:,.0f}'.format(r/1e3) for r in RINGS)))
  lines.append('   %-62s %10s %10s %10s %10s %10s' % ('', 'N^2 - 1', 'flow corr.', 'space', 'slowed', 'moving'))
  order = {}
  for scale in (1.0, 0.1, 0.05):
    setC(scale)
    order[scale] = compare(built)
    lines.append('   %-62s %s' % ('built, at c' if scale == 1 else 'built, at c x %g' % scale,
                                  ' '.join('%10.2e' % v for v in order[scale])))
  setC(1.0)
  lines.append('   %-62s %s' % ('the next order: c x 0.1 to c x 0.05 (4 if it is)',
                                ' '.join('%10.2f' % v for v in order[0.05]/order[0.1])))
  #check 0: the exact change of time, applied to general relativity's own metric, gives the model's parts
  gr = lambda x, k: movingParts(model, x, k, 'built', lambda y, s: grMetric(bs, y, s, C)[:2]) + (None,)
  lines.append('   %-62s %s' % ("general relativity's metric taken exactly to the time, at c", ' '.join(
    '%10.2e' % v for v in compare(gr)[:3])))
  for name in LEFT_OUT:
    lines.append('   %-62s %s' % (SAYS[name] + ', at c', ' '.join(
      '%10.2e' % v for v in compare(lambda x, k, n=name: movingParts(model, x, k, n) + (None,))[:3])))
  lines.append("   (slowed: the built flow correction with no boost, against u0 (phi_T - 2U)/c^2; moving: the boost's share"
               ' of it, against 4 U_j/c^2)')
  src = BuiltTurning(bs, model)
  far = [(x, k) for r, x, k in pts if r == RINGS[-1] and k != 1]
  if far:
    lines.append("   (on the ring at {:,.0f} km, {} of the 12 points are in the Sun's region, where the time is counted from the"
                 " Sun and a point's harmonic time is {:.2f} s from T: the model leaves the change of the moving potentials"
                 " over that time to the next order)".format(RINGS[-1]/1e3, len(far),
                                                            np.mean([abs(src.timeOffset(x, 0.0, k))/C**2 for x, k in far])))
  print('\n'.join(lines[-(len(LEFT_OUT) + 8):]), flush=True)
  if tables is None:
    lines.append('')
    return
  #chi's tables: the slope along the Moon's orbit
  got = {job: (table, seconds) for job, table, seconds in tables.get()}
  ring = [DMOON*np.array([math.cos(a), math.sin(a)]) for a in 2*math.pi*np.arange(96)/96]
  slope = {job: np.array([table.at(d, 0.0)[1] for d in ring]) for job, (table, _) in got.items()}
  ref = slope[('model', TABLE)]
  big = np.max(np.linalg.norm(ref, axis=1))
  share = lambda a, b: (np.max(np.linalg.norm(a - b, axis=1))/big, math.sqrt(np.mean(np.sum((a - b)**2, axis=1)))/big)
  lines.append("   chi's table round the Earth (engine/carried.py ChiTable: %d radii from 1,000 km to 3,000,000 km, %d"
               ' angles; each path by Runge-Kutta in ln r, two steps a radius): its slope along the Moon\'s orbit (%d'
               ' angles at %.0f km), a correction to the flow of up to %.2e m/s in the model. The largest difference and'
               " its root mean square, as a share of the model's largest slope:"
               % (TABLE[0], TABLE[1], len(ring), DMOON/1e3, big/C**2))
  rows = [('built, less the model', ('built', TABLE), ('model', TABLE)),
          ('the model, its table twice as fine, less the model', ('model', FINE_TABLE), ('model', TABLE)),
          ('built, less the model, both twice as fine', ('built', FINE_TABLE), ('model', FINE_TABLE))]
  rows += [(SAYS[n] + ', less the model', (n, TABLE), ('model', TABLE)) for n in LEFT_OUT]
  for label, a, b in rows:
    if a in slope and b in slope:
      lines.append('     %-74s %s, %s' % (label, *(fmt(v) for v in share(slope[a], slope[b]))))
  lines.append('   (the tables took %s s)' % ', '.join('%s %.0f' % ('%s %dx%d' % (j[0], *j[1]), s) for j, (_, s) in got.items()))
  lines.append('')
  print('\n'.join(lines[-(len(rows) + 3):]), flush=True)


def main():
  folder = os.environ.get('FROMPARTS_FOLDER') or os.path.join(LOG_DIR, 'correctionsFromParts', 'correctionsFromParts_'
                                                               + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  cache = os.environ.get('FROMPARTS_CACHE') or folder
  os.makedirs(cache, exist_ok=True)
  started = time.time()
  settings = ', '.join('%s=%s' % (k, v) for k, v in sorted(os.environ.items()) if k.startswith('FROMPARTS_'))
  lines = ["The corrections of models 2.3 and 3.3, built from the model's own four sources (the flow, special"
           " relativity, the other bodies' rulers and the ball law), against the corrections the models use now,"
           " which are taken from general relativity's first post-Newtonian metric (notes/corrections-from-parts.md)."
           ' Settings: %s.' % (settings or 'the defaults'), '']
  def keep():
    with open(os.path.join(folder, 'summary.log'), 'w') as f:
      f.write('\n'.join(lines) + '\n')

  if 'metric' in RUN:
    metricPart(lines)
    keep()
  if 'rest' in RUN:
    sourcePart(lines)
    keep()
  model = other = None
  if 'rest' in RUN or 'masses' in RUN:
    #the model's own grids, by the model's own code, before this study's processes start
    make, inner, outer = SETUPS['masses']
    model = correction(make(), inner, outer, perfold=GRID[0], angles=GRID[1], share=SHARE, workers=WORKERS, cache=cache)
    if 'rest' in RUN:
      other = correction(make(), inner, outer, perfold=GRID[0], angles=GRID[1], share=SHARE/2, workers=WORKERS,
                         cache=cache)
    print('the model\'s grids: %.0f s' % (time.time() - started), flush=True)
  with Pool(WORKERS) as pool:
    tables = None
    if 'moving' in RUN:
      jobs = [('model', TABLE), ('built', TABLE)] + [(n, TABLE) for n in LEFT_OUT] + [('model', FINE_TABLE),
                                                                                       ('built', FINE_TABLE)]
      jobs.sort(key=lambda j: -(j[1][0]*j[1][1]*(1 if j[0] == 'model' else 5)))      #the longest first
      tables = pool.map_async(tableJob, jobs, chunksize=1)
    built = {}
    if 'rest' in RUN or 'masses' in RUN:
      variants = [('built', SHARE)] + ([('built', SHARE/2)] if 'rest' in RUN else []) + [('no rulers', SHARE),
                                                                                         ('clocks add', SHARE)]
      todo = []
      for variant, step in variants:
        path = gridPath('masses', GRID, step, variant, SMALL, cache)
        if not os.path.exists(path):
          jobs, shapes = gridJobs('masses', GRID, step, variant, SMALL)
          todo.append((jobs, shapes, path))
      flat = [job for jobs, _, _ in todo for job in jobs if job is not None]
      done = iter(pool.map(traceWith, flat, chunksize=32) if flat else [])
      for jobs, shapes, path in todo:
        keepGrids(jobs, shapes, [next(done) for job in jobs if job is not None], path)
      built = {(v, s): streams('masses', GRID, s, v, SMALL, cache) for v, s in variants}
      print('the built grids: %.0f s' % (time.time() - started), flush=True)
    if 'masses' in RUN:       #started now, to run beside the tables
      runs = pool.map_async(massJob, [(w, m, v, h, GRID, SMALL, cache) for w in range(len(MASSES)) for m, v in FORMS
                                      for h in (1, 2, 4)], chunksize=1)
    if 'rest' in RUN:
      gridPart(lines, model, other, built, cache)
      keep()
    if 'moving' in RUN:
      movingPart(lines, tables)
      keep()
    if 'masses' in RUN:
      massesPart(lines, runs, folder, cache)
  lines.append('The run took %.0f minutes on %d processes.' % ((time.time() - started)/60, WORKERS))
  keep()
  print('written to', folder)


if __name__ == '__main__':
  main()
