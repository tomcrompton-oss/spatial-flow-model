"""
a white body beside a black body: test particles against three pairs of bodies at rest - two black, two white, and
one white (left) with one black (right) - in every main model that applies to bodies at rest, against general
relativity's first post-Newtonian metric (engine/metric.py PostNewtonian)

GR's static metric doesn't know which way time runs: a white body's outside is a black body's, and PostNewtonian
takes no black or white. so GR's paths and times are the same for all three pairs, and a model that is right must
give the same paths and times in all three. the models (docs/appendix-a/models.md):
  Newton    Newton's gravity (massive particles only)
  2.1       the potential flow, flat space: SpecialFlowCalculator(bodies, 2), its own momentum step and seam rule.
            with bodies at rest, 1.2 (one body) and 3.1 (carried space) are this
  2.2       the potential flow, space curved: MetricCalculator(FlowSpacetime(flow, transverse='flow')). with bodies at
            rest 3.2 (one potential, space from Einstein's constraint) is exactly this: |u|^2 = 2 Phi, so
            (2 Phi delta - u u)/c^2 = (|u|^2 delta - u u)/c^2, and for equal masses its constant (none) is 2.1's
            and its own seam rule (MetricCalculator.crossSeam)
  2.2 seam  2.2 with the seam rule as the Seams section first worded it: the momentum along the seam's own line kept (Rule)
  2.2 v     2.2 with the direction of the coordinate velocity kept across the seam, and the energy (Rule)
  2.2 t     2.2 with the static time carried across the seam instead of the flow's time (Rule): for two of a kind the
            engine's rule; for a white body and a black one the flow's time jumps at the seam
  GR        the reference
3.3 and 4.1 need moving bodies, 1.3 and 4.2 one spinning body, Part 5 a wave: none applies to bodies held at rest

what is measured, each against GR from the same start (the same place, and the same direction of coordinate velocity:
light; GR's v_t and the model's v_T = v_t/(1 - u . v_t/c^2): massive):
  shape     the largest distance from the model's path to GR's path, and the largest angle between their directions
  time      the model's time is the flow's, T = t + sigma S_k(x)/c^2 in body k's region (sigma +1 black, -1 white:
            space falls into a black body, so its observers' clocks run ahead of the static time t by S/c^2; out of
            a white one, behind), so t = T - sigma S_k/c^2 (plus its value at the start). dt: the model's t less GR's,
            at the same place on the path (the largest, and at the end). to first order in u/c; what is left over is
            of order (u/c)^2 S/c^2, a microsecond here
  clock     massive particles: the particle's own proper time less GR's, at the same place on the path
  turn      the change of direction across each step that crosses the seam
the orbit round both bodies is compared at equal proper time (the particle's own clock: shape and clock together) and
at equal static time t (timing), since a path that loops can't be matched by nearest point

each number is worked out at two steps, and the change on halving the step is given with it (the step and the
integrator are in the summary). the conversion of T to t is first order, so dt is good to about a microsecond

settings (environment variables, or KEY=value arguments):
  WB_WORKERS  processes (8)
  WB_ONLY     comma-separated test names to run (all); 'seam' for the seam's checks alone (seam.log)
  WB_SCALE    the step at its coarser size, as a multiple of the default (1)
  WB_FOLDER   where the logs go (logs/whiteBlackPair/whiteBlackPair_<datetime>)
run: python3 studies/white_black_pair.py     (about an hour at 8 processes, most of it the orbit; writes summary.log, a csv and log per
     path for the viewer and studio, and a backgrounds file for each pair, each with a written description)
"""
import csv
import math
import os
import sys
import time
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                     #and studies/
import numpy as np
from engine.flow import Body, Particle, SpecialFlowCalculator, NewtonianCalculator
from engine.metric import MetricCalculator, FlowSpacetime, PostNewtonian
from engine.logger import LOG_DIR
from engine.constants import MS, C

D = 2e8                 #m between two bodies of a solar mass each: the flow at the middle of the seam is 0.8% of c
HALF = 5e8              #light runs from about x = -HALF to |x| = 1.2 HALF
DT_LIGHT = 2e-3         #s: light's step at the coarser size, 600 km
DT_PARTICLE = 0.02      #s: the particles' step at the coarser size (60 km at 3,000 km/s)
ORBIT_FRACTION = 0.002  #the orbit's adaptive step at the coarser size: this share of the distance to the nearest body
ORBIT_MAX = 5.0         #s, its longest step
LIMIT = 5000            #s of computing one path may take before it is stopped (the orbit at the finer step takes ~30 min)

PAIRS = {   #name: (left body black?, right body black?)
  'two black': (True, True),
  'two white': (False, False),
  'white and black': (False, True),
}


def bodies(pair):
  left, right = PAIRS[pair]
  return [Body(MS, -D/2, 0.0, black=left), Body(MS, D/2, 0.0, black=right)]


#(name, label, start, direction, speed (None: light), run until: None for leaving the box, or a time in s)
TESTS = [
  ('L1', 'light across the middle, 30,000 km off the line', (-HALF, 3e7), (1, 0), None, None),
  ('L2', 'light across, 300,000 km off the line', (-HALF, 3e8), (1, 0), None, None),
  ('L3', 'light at 45 degrees to the seam', (-HALF/math.sqrt(2), -HALF/math.sqrt(2) + 5e7), (1, 1), None, None),
  ('L4', 'light grazing both bodies, 20,000 km from each', (-HALF, 2e7), (1, 0), None, None),
  ('L5', 'light along the seam, 1,000 km beside it, never crossing', (-1e6, -HALF), (0, 1), None, None),
  ('L6', 'light across the middle the other way (L1 reversed), 30,000 km off the line', (HALF, 3e7), (-1, 0), None,
   None),
  ('M1', 'a particle at 3,000 km/s, across the middle', (-2e8, 5e7), (1, 0), 3e6, None),
  ('M4', 'a particle at 3,000 km/s, across the middle the other way', (2e8, 5e7), (-1, 0), 3e6, None),
  ('M2', 'a slow particle at 1,000 km/s, across 100,000 km off the line', (-3e7, 1e8), (1, 0), 1e6, 300.0),
  ('M3', 'an orbit round both bodies (5.5 hours)', (-5e6, 1.5e8), (1, 0), 1.4e6, 2e4),
]


def setting(key, default):
  for arg in sys.argv[1:]:
    if arg.startswith(key + '='):
      return arg.split('=', 1)[1]
  return os.environ.get(key, default)


class Rule(MetricCalculator):
  """
  MetricCalculator with another seam rule. the engine's (MetricCalculator.crossSeam) keeps the momentum across the
  jump in the flow and changes the momentum along the jump to keep the energy H, by Newton's method. it had two weak
  points, which only a white body shows:
    - keeping H has two roots. where the flow runs into the seam from both sides (two white bodies) and a particle
      crosses slower than the flow, the momentum kept was nearer the wrong one, which sent the particle back the way
      it came, to cross again at once, over and over. the engine now starts a particle's root from the momentum that
      keeps its coordinate velocity, which fixes this (a run that still bounces is stopped, and says it bounced)
    - with a white body and a black one the jump is along the seam, not across it, so it is the momentum along the
      seam that is found from H. but H changes with that momentum at the velocity along the seam, which is about 0
      for a path crossing it squarely, so the two roots are close. from light's momentum kept, light crossing from
      the black region into the white one found neither and was turned by 4e-4 rad; the engine now starts light from
      the momentum that keeps its direction, which fixes this
  rule 'seam': the Seams section's first wording - the momentum along the seam's own line kept (the seam's normal from the two
  bodies' S, grad(S before - S after)), the momentum across it changed to keep H, from the momentum that keeps the
  coordinate velocity v. for two of a kind this is the engine's rule
  rule 'velocity': the direction of the coordinate velocity kept, and its size set to keep H
  rule 'time': the static time t carried across, not the flow's time T. each region's T is t + f, so at the same event
  the momentum changes by E grad(f after - f before) (E = -p_t, the energy with the rest energy; grad f exactly, from
  the region's flow and space, and the momentum then scaled to keep H exactly) and the clock T by f after - f before
  (f = sigma S/c^2, sigma +1 black, -1 white: first order, good to about 10^-7 s here). for two of a kind f after - f
  before is 0 on the seam and its gradient is across it, so this is the engine's rule; for a white body and a black
  one it is not 0, and the flow's time jumps by it
  """

  def __init__(self, spacetime, rule):
    super().__init__(spacetime)
    self.rule = rule

  def crossSeam(self, p, before):
    after = self.region(p.pos, p.t)
    if after == before:
      return
    p.region = after
    S = self.spacetime
    if not (S.flow(p.pos, p.t, before) - S.flow(p.pos, p.t, after)).any():
      return
    keepH = lambda q, side: S.energy(p.pos, q, p.t, p.light, side)
    target = keepH(p.q, before)
    if self.rule == 'time':
      #the slope of T - t in region k, exactly: the static form has no dt dx term when grad f = -gamma u/(c^2 - |u|^2)
      def slope(k):
        u = S.flow(p.pos, p.t, k)
        h = S.space(p.pos, p.t, k)
        gu = u + (h @ u if h is not None else 0.0)
        return -gu/(C*C - u @ gu)
      field = S.calc.rayField()
      sigma = [1.0 if b.black else -1.0 for b in S.calc.bodies]
      jump = sigma[after]*field.action(p.pos, after)/C**2 - sigma[before]*field.action(p.pos, before)/C**2
      E = target + (0.0 if p.light else C*C)
      q = p.q + E*(slope(after) - slope(before))
      k = target/keepH(q, after) if p.light else 1.0
      if not p.light:   #the energy kept exactly: q scaled, Newton's method on the scale (dH/dk = v . q)
        for _ in range(30):
          change = (keepH(k*q, after) - target)/(S.velocity(p.pos, k*q, p.t, False, after) @ q)
          k -= change
          if abs(change) <= 1e-15*abs(k):
            break
      p.q = k*q
      p.t += jump   #the same moment of static time t: the flow's time T jumps by the two regions' f there
      self.keep(p)
      return
    if p.light:
      start = S.lightMomentum(p.pos, p.v/np.linalg.norm(p.v), p.t, after)[0]
      start = start*target/keepH(start, after)    #H is proportional to the momentum for light
    else:
      start = S.momentum(p.pos, p.v, p.t, after)
    if self.rule == 'velocity':
      if p.light:
        p.q = start
      else:
        k = 1.0     #q = k start: Newton's method on k, dH/dk = v . start
        for _ in range(30):
          q = k*start
          change = (keepH(q, after) - target)/(S.velocity(p.pos, q, p.t, False, after) @ start)
          k -= change
          if abs(change) <= 1e-15*abs(k):
            break
        p.q = k*start
      self.keep(p)
      return
    field = S.calc.rayField()
    h = 1e-6*self.nearest(p.pos, p.t)
    gap = lambda x: field.action(x, before) - field.action(x, after)
    n = np.array([gap(p.pos + (h, 0)) - gap(p.pos - (h, 0)), gap(p.pos + (0, h)) - gap(p.pos - (0, h))])
    n = n/np.linalg.norm(n)
    along = p.q - (p.q @ n)*n
    x = start @ n
    for _ in range(30):
      q = along + x*n
      change = (keepH(q, after) - target)/(S.velocity(p.pos, q, p.t, p.light, after) @ n)
      x -= change
      if abs(change) <= 1e-15*max(abs(x), np.linalg.norm(along)):
        break
    p.q = along + x*n
    self.keep(p)


def calculator(model, pair):
  """(calc, the flow calculator whose S sets its time, or None)"""
  if model == 'GR':
    return MetricCalculator(PostNewtonian(bodies(pair))), None
  if model == 'Newton':
    return NewtonianCalculator(bodies(pair)), None
  flow = SpecialFlowCalculator(bodies(pair), 2)
  if model == '2.1':
    return flow, flow
  space = FlowSpacetime(flow, transverse='flow')
  if model == '2.2':
    return MetricCalculator(space), flow
  return Rule(space, {'2.2 seam': 'seam', '2.2 v': 'velocity', '2.2 t': 'time'}[model]), flow


MODELS = {   #the models run for light, for the particles that cross once, and for the orbit
  'light': ('2.1', '2.2', '2.2 seam', '2.2 v', '2.2 t'),
  'particle': ('Newton', '2.1', '2.2', '2.2 seam', '2.2 v', '2.2 t'),
  'orbit': ('Newton', '2.1', '2.2', '2.2 v', '2.2 t'),
}


def models(test, speed):
  return MODELS['orbit' if test == 'M3' else 'light' if speed is None else 'particle']


def shift(flow, pos, region):
  """sigma S_k(pos)/c^2: how far the flow's time T is ahead of the static time t at pos, in region k"""
  sigma = 1.0 if flow.bodies[region].black else -1.0
  return sigma*flow.rayField().action(pos, region)/C**2


def start(calc, flow, model, p, direction, speed):
  n = np.array(direction, dtype=float)/np.linalg.norm(direction)
  if speed is None:
    if model == '2.1':   #|w| = c, with v along n
      u = calc.flow(p.pos, calc.sideOf(p), p.t)
      s = n @ u + math.sqrt((n @ u)**2 - u @ u + C*C)
      calc.initPW(p, s*n - u)
    else:
      calc.initLight(p, n)
    return
  v = speed*n
  if flow is not None:
    u = flow.flow(p.pos, flow.region(p.pos), p.t)
    v = v/(1 - (u @ v)/C**2)
  if model == 'Newton':
    p.v = v
    return
  calc.initPV(p, v)


def run(job):
  """one path: rows (static time t, x, y, proper time, energy), the crossings (t, turn), and whether it was stopped"""
  model, pair, test, scale = job
  sys.setrecursionlimit(400)   #a step crossing the seam is split there (seamStep), a level deeper each crossing
  name, label, origin, direction, speed, until = next(t for t in TESTS if t[0] == test)
  calc, flow = calculator(model, pair)
  p = Particle()
  p.pos = np.array(origin, dtype=float)
  start(calc, flow, model, p, direction, speed)
  offset = shift(flow, p.pos, flow.region(p.pos)) if flow is not None else 0.0
  energy = (lambda: calc.conserved(p).get('E', float('nan'))) if speed is not None else (lambda: float('nan'))
  E0 = energy()

  def row():
    t = p.t - (shift(flow, p.pos, calc.sideOf(p)) - offset if flow is not None else 0.0)
    return (t, p.pos[0], p.pos[1], p.pt, energy() - E0)

  rows, crossings = [row()], []
  before = calc.sideOf(p) if flow is not None else None
  began = time.time()
  while time.time() - began < LIMIT:
    if until is None:
      if np.linalg.norm(p.pos) > 1.2*HALF:
        break
      dt = (DT_LIGHT if speed is None else DT_PARTICLE)*scale
    else:
      if p.t >= until:
        break
      dt = min(calc.stepSize(p, ORBIT_FRACTION*scale, ORBIT_MAX*scale) if model != 'Newton' else
               ORBIT_FRACTION*scale*calc.nearest(p.pos)/max(np.linalg.norm(p.v), 1.0), until - p.t)
      if test == 'M2' and calc.nearest(p.pos) < 2e7:
        break
    old = p.v/np.linalg.norm(p.v)
    try:
      calc.move(p, dt)
    except RecursionError:   #the seam rule sent it back across the seam, and again, without end
      return job, (np.array(rows), crossings + [(p.t, float('nan'), 0.0)], 'bounced')
    rows.append(row())
    if flow is not None and calc.sideOf(p) != before:
      new = p.v/np.linalg.norm(p.v)
      crossings.append((rows[-1][0], math.acos(max(-1.0, min(1.0, float(old @ new)))), rows[-1][4] - rows[-2][4]))
      before = calc.sideOf(p)
  return job, (np.array(rows), crossings, 'stopped by its limit' if time.time() - began >= LIMIT else '')


def project(gr, x):
  """the point of GR's path nearest x: (distance, segment index, fraction along it), or None past either end"""
  pts = gr[:, 1:3]
  k = int(np.argmin(np.sum((pts - x)**2, axis=1)))
  best = None
  for a in (k - 1, k):
    if a < 0 or a + 1 >= len(pts):
      continue
    seg = pts[a + 1] - pts[a]
    f = float((x - pts[a]) @ seg/(seg @ seg)) if seg @ seg > 0 else 0.0
    if not 0.0 <= f <= 1.0:
      continue
    d = float(np.linalg.norm(x - (pts[a] + f*seg)))
    if best is None or d < best[0]:
      best = (d, a, f)
  return best


def compareByPlace(model, gr, massive):
  """at each model point matched to the nearest place on GR's path: the largest distance, angle, |dt|, |d tau|, and dt
  and d tau at the last matched point"""
  worst = {'distance': 0.0, 'angle': 0.0, 'dt': 0.0, 'dtau': 0.0, 'dt end': 0.0, 'dtau end': 0.0}
  rows = model
  for i in range(1, len(rows) - 1, max(1, len(rows)//4000)):
    x = rows[i, 1:3]
    found = project(gr, x)
    if found is None:
      continue
    d, a, f = found
    g = gr[a] + f*(gr[a + 1] - gr[a])
    dm = rows[i + 1, 1:3] - rows[i - 1, 1:3]
    dg = gr[a + 1, 1:3] - gr[a, 1:3]
    cos = float(dm @ dg)/(np.linalg.norm(dm)*np.linalg.norm(dg))
    dt = rows[i, 0] - g[0]
    dtau = rows[i, 3] - g[3] if massive else 0.0
    worst['distance'] = max(worst['distance'], d)
    worst['angle'] = max(worst['angle'], math.acos(max(-1.0, min(1.0, cos))))
    worst['dt'] = max(worst['dt'], abs(dt))
    worst['dtau'] = max(worst['dtau'], abs(dtau))
    worst['dt end'], worst['dtau end'] = dt, dtau
  return worst


def compareByTime(model, gr, column):
  """the largest distance between the model's place and GR's at the same value of column (0: static time t, 3: proper
  time), over the time both cover"""
  g = gr[np.argsort(gr[:, column])]
  worst = 0.0
  for r in model[::max(1, len(model)//4000)]:
    s = r[column]
    if not g[0, column] <= s <= g[-1, column]:
      continue
    gx = np.interp(s, g[:, column], g[:, 1])
    gy = np.interp(s, g[:, column], g[:, 2])
    worst = max(worst, float(math.hypot(r[1] - gx, r[2] - gy)))
  return worst


def measures(model, test, out, scale):
  """a dict of the numbers for one model's path against GR's"""
  name, label, origin, direction, speed, until = next(t for t in TESTS if t[0] == test)
  rows, crossings, stopped = out
  gr = results[('GR', 'two black', test, scale)][0]
  m = {'crossings': len(crossings), 'turn': max((c[1] for c in crossings), default=0.0),
       'stopped': stopped, 'jumpE': max((abs(c[2]) for c in crossings), default=0.0)}
  if test == 'M3':
    m['by tau'] = compareByTime(rows, gr, 3)
    m['by t'] = compareByTime(rows, gr, 0)
    m['E drift'] = float(np.nanmax(np.abs(rows[:, 4]))) if not np.all(np.isnan(rows[:, 4])) else float('nan')
    m['crossing times'] = [c[0] for c in crossings]
  else:
    m.update(compareByPlace(rows, gr, speed is not None))
  return m


results = {}


def seamTable(pair):
  """the flow either side of the seam at several heights: its jump, the two bodies' S, and the clocks' mismatch"""
  flow = SpecialFlowCalculator(bodies(pair), 2)
  field = flow.rayField()
  lines = []
  for y in (0.0, 3e7, 1e8, 3e8, 1e9):
    lo, hi = -0.49*D, 0.49*D
    for _ in range(60):
      mid = (lo + hi)/2
      if field.region(np.array([mid, y])) == 0:
        lo = mid
      else:
        hi = mid
    P = np.array([lo, y])
    u0, u1 = flow.flow(P, 0), flow.flow(P, 1)
    jump = u0 - u1
    mismatch = shift(flow, P, 0) - shift(flow, P, 1)   #how far the two regions' clocks disagree there
    lines.append('    y = %7.0f km: |u| %.5f c; jump across the seam (u left - u right) %+.5f c across, %+.5f c along;'
                 ' the two regions\' T - t differ by %+.6f s'
                 % (y/1e3, np.linalg.norm(u0)/C, jump[0]/C, jump[1]/C, mismatch))
  return lines


def seamChecks(pair):
  """
  two checks on the seam: the flow's circulation round a loop that crosses it at two heights, against the change in
  S0 + S1 between them (with the two regions' clocks, T - t = sigma S/c^2, their mismatch on the seam is
  (S0 + S1)/c^2 for a white body and a black one, so the circulation is how much it changes); and where S0 + S1 is
  smallest, which says where the two regions' clocks could agree
  """
  flow = SpecialFlowCalculator(bodies(pair), 2)
  field = flow.rayField()
  corners = [np.array(c) for c in ((-5e7, 3e7), (5e7, 3e7), (5e7, 3e8), (-5e7, 3e8))]
  circulation = 0.0
  for a, b in zip(corners, corners[1:] + corners[:1]):
    n = 4000
    circulation += sum(flow.flow(a + (b - a)*(k + 0.5)/n) @ (b - a)/n for k in range(n))
  both = lambda x, y: field.action(np.array([x, y]), 0) + field.action(np.array([x, y]), 1)
  grid = [(both(x, y), x, y) for x in np.linspace(-3e8, 3e8, 61) for y in np.linspace(-3e8, 3e8, 61)
          if min(math.hypot(x + D/2, y), math.hypot(x - D/2, y)) > 1.0]
  low = min(grid)
  line = [both(x, 0.0) for x in np.linspace(-0.9*D/2, 0.9*D/2, 7)]
  return ['    the flow\'s circulation round the loop x = +-50,000 km, y = 30,000 to 300,000 km: %.4e m^2/s (%.5f s'
          ' once divided by c^2); S0 + S1 at (0, 300,000 km) less at (0, 30,000 km): %.4e m^2/s'
          % (circulation, circulation/C**2, both(0.0, 3e8) - both(0.0, 3e7)),
          '    S0 + S1 smallest on a grid 600,000 km across: %.6e m^2/s at (%.0f km, %.0f km); along the line between'
          ' the bodies it is %.6e to %.6e' % (low[0], low[1]/1e3, low[2]/1e3, min(line), max(line))]


DESCRIPTIONS = {
  'two black': ('Two black bodies of a solar mass each, 200,000 km apart and at rest. Space falls into each body down'
                ' the paths of things falling from rest far away, and the dashed seam is where the two regions meet.'
                ' Between the bodies the flow runs away from the seam on both sides, so read as a flow of space the'
                ' seam is where space appears. Arrows show the flow u, and the colour its speed.'),
  'two white': ('Two white bodies of a solar mass each, 200,000 km apart and at rest: the two black bodies with time'
                ' run backwards. Space flows out of each body, and the dashed seam is where the two regions meet.'
                ' Between the bodies the flow runs into the seam from both sides, so read as a flow of space the seam'
                ' is where space disappears. Arrows show the flow u, and the colour its speed.'),
  'white and black': ('A white body on the left and a black body on the right, each of a solar mass, 200,000 km apart'
                      ' and at rest. Space flows out of the white body and into the black one. On the line between them'
                      ' the flow runs straight from the white body to the black one with no break. Off the line the'
                      ' dashed seam is still there, but the flow now goes through it: the part of the flow across the'
                      ' seam is the same on both sides, and the part along it turns round. So the seam makes no space'
                      ' and loses none, but the flow slides past itself there, and the two regions\' clocks disagree'
                      ' on it by an amount that changes along it. Arrows show the flow u, and the colour its speed.'),
}


def writeViewer(folder, scale):
  """for each pair, the curved-space model's paths (solid) and GR's (dashed), with the pair's flow as background"""
  from two_body_escapes import writeViewerFiles
  colours = ['#2a78d6', '#eb6834', '#1baf7a', '#d6a21e', '#8a5cd8', '#d64c7a', '#7a7a74', '#3a3a38', '#2aa6b8',
             '#b8532a']
  for pair in PAIRS:
    made = []
    for i, (test, label, *_rest) in enumerate(TESTS):
      if test == 'M3':
        continue   #the orbit's many loops would hide the rest
      for model, style in (('2.2', 'solid'), ('GR', 'dashed')):
        key = (model, 'two black' if model == 'GR' else pair, test, scale)
        if key not in results:
          continue
        rows = results[key][0]
        rows = rows[::max(1, len(rows)//3000)]
        path = os.path.join(folder, '%s %s %s.csv' % (pair, test, 'GR' if model == 'GR' else 'model'))
        with open(path, 'w', newline='') as f:
          out = csv.writer(f)
          out.writerow(['t', 'pos_x', 'pos_y'])
          out.writerows([(r[0], r[1], r[2]) for r in rows])
        with open(path[:-4] + '.log', 'w') as f:
          bs = bodies(pair)
          f.write('bodies: %d\n' % len(bs))
          for j, b in enumerate(bs):
            f.write('body %d: mass %.6e kg (%.6g MS)  x %.6e m  y %.6e m  %s\n' % (j + 1, b.mass, b.mass/MS, b.x, b.y,
                    'black' if b.black else 'white'))
          f.write('%s, %s: %s\n' % (pair, label, 'general relativity (first post-Newtonian)' if model == 'GR' else
                                    'the potential flow, space curved (2.2)'))
        made.append((path, colours[i], style))
    if made:
      name = pair.replace(' ', '_')
      writeViewerFiles(folder, name, made, frames=SpecialFlowCalculator(bodies(pair), 2),
                       background=('the flow: ' + pair, DESCRIPTIONS[pair]),
                       preferences={'showFlow': True, 'showSeam': True, 'unit': 4})


def main():
  global results
  workers = int(setting('WB_WORKERS', '8'))
  only = setting('WB_ONLY', '')
  only = set(only.split(',')) if only else None
  coarse = float(setting('WB_SCALE', '1'))
  folder = setting('WB_FOLDER', '') or os.path.join(LOG_DIR, 'whiteBlackPair',
                                                     'whiteBlackPair_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  if only == {'seam'}:   #the seam's checks alone, a few minutes
    lines = []
    for pair in PAIRS:
      lines += ['the seam, %s:' % pair] + seamTable(pair) + seamChecks(pair)
    print('\n'.join(lines), flush=True)
    with open(os.path.join(folder, 'seam.log'), 'w') as f:
      f.write('\n'.join(lines) + '\n')
    return
  scales = (coarse, coarse/2)
  jobs = []
  for test, label, origin, direction, speed, until in TESTS:
    if only and test not in only:
      continue
    for scale in scales:
      jobs.append(('GR', 'two black', test, scale))
      for pair in PAIRS:
        for model in models(test, speed):
          jobs.append((model, pair, test, scale))
  jobs.sort(key=lambda j: (j[2] != 'M3', j[3]))   #the orbit first: it is the longest
  began = time.time()
  with Pool(workers) as pool:
    for job, out in pool.imap_unordered(run, jobs):
      results[job] = out
      print('%5.0f s  done %s%s' % (time.time() - began, job, ('  (' + out[2] + ')') if out[2] else ''), flush=True)

  lines = ['A white body beside a black body: test particles against two black bodies, two white bodies, and a white'
           ' body (left) with a black body (right), each pair a solar mass each, %.0f km apart, at rest.' % (D/1e3),
           'Reference: general relativity\'s first post-Newtonian metric (PostNewtonian), the same for all three pairs.',
           'Integrators: GR and 2.2 by MetricCalculator\'s midpoint rule on Hamilton\'s equations; 2.1 by'
           ' SpecialFlowCalculator\'s momentum step (midpoint); Newton by NewtonianCalculator\'s step (first order).',
           'Steps: light %.3g s and %.3g s (%.0f and %.0f km); the particles M1, M2 and M4 %.3g s and %.3g s; the orbit M3 adaptive, %.4g and %.4g of the distance to the nearer body, at most'
           ' %.3g and %.3g s. Each number is given at the finer step, with its change on halving the step in brackets.'
           % (DT_LIGHT*scales[0], DT_LIGHT*scales[1], DT_LIGHT*scales[0]*C/1e3, DT_LIGHT*scales[1]*C/1e3,
              DT_PARTICLE*scales[0], DT_PARTICLE*scales[1],
              ORBIT_FRACTION*scales[0], ORBIT_FRACTION*scales[1], ORBIT_MAX*scales[0], ORBIT_MAX*scales[1]),
           'dt: the model\'s static time (its flow time T less sigma S/c^2 in each region) less GR\'s, at the same'
           ' place on the path; dtau: the particle\'s own proper time less GR\'s there. Both start at 0.',
           '']
  for pair in PAIRS:
    lines.append('the seam, %s:' % pair)
    lines += seamTable(pair)
    lines += seamChecks(pair)
  lines.append('')
  fine = scales[1]
  for test, label, origin, direction, speed, until in TESTS:
    if only and test not in only:
      continue
    lines.append('%s  %s' % (test, label))
    if test == 'M3':
      g0, g1 = results[('GR', 'two black', test, scales[0])][0], results[('GR', 'two black', test, fine)][0]
      lines.append('    GR at the two steps: %.3g m apart at the same proper time' % compareByTime(g0, g1, 3))
    for pair in PAIRS:
      for model in models(test, speed):
        a = measures(model, test, results[(model, pair, test, fine)], fine)
        b = measures(model, test, results[(model, pair, test, scales[0])], scales[0])
        both = lambda key, form: (form % a[key]) + ' (' + ('%.1e' % abs(a[key] - b[key])) + ')'
        head = '    %-16s %-10s' % (pair, model)
        tail = '  crossings %d, largest turn there %.2e rad%s' % (a['crossings'], a['turn'],
                                                                   ('  ' + a['stopped'].upper()) if a['stopped'] else '')
        if test == 'M3':
          lines.append(head + '  at equal proper time %s m;  at equal t %s m;  energy drift %s%s'
                       % (both('by tau', '%.4g'), both('by t', '%.4g'), both('E drift', '%.3g'), tail))
          if pair == 'white and black' and model == '2.2 v':
            lines.append('        crossing times (s): ' + ', '.join('%.0f' % t for t in a['crossing times']))
        else:
          text = head + '  path %s m, angle %s rad;  dt end %s s (largest %s)' % (
            both('distance', '%.4g'), both('angle', '%.3g'), both('dt end', '%+.4g'), both('dt', '%.3g'))
          if speed is not None:
            text += ';  dtau end %s s' % both('dtau end', '%+.4g')
          lines.append(text + tail)
    lines.append('')
  print('\n'.join(lines), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  writeViewer(folder, fine)
  print('written to', folder)


if __name__ == '__main__':
  main()
