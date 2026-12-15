"""
stage 1 of notes/moving-streams-design.md, the carrier at rest. past two bodies held at rest, does it matter which
body's stream carries a thing, or where the thing changes from one stream to the other?

each body's stream fills the whole plane: its S_k from the exact paths of engine/two_centre.py, and its correction
chi_k from the grid of studies/seam_unit_lapse.py. with them a stream is general relativity's first post-Newtonian
metric for bodies at rest written in the stream's own time, T_k = t + W_k/c^2 with W_k = S_k + chi_k/c^2, its clocks
slowed only by their speed (seam_unit_lapse.py's UnitLapse). behind the other body a stream has a tail, where its
paths from the two sides meet; its two sides are two regions, as in engine/two_centre.py. each side keeps its own
paths, and their chi (Chi below), across the line as well

a thing changes stream by the rule of the design note's step 2: the event and the momentum p_mu are kept, and only
their description changes. T_k = T_j + (W_k - W_j)/c^2, the energy is kept (the bodies are at rest), and the momentum
changes by H grad(W_k - W_j)/c^2, along the whole gradient. this is engine/metric.py's crossClock, which the engine
uses for a spacetime whose regions share one clock. the changes are made on surfaces that are not seams: lines
through the middle at three angles, and circles round each body, with each body in its own stream or in the other's.
(for two equal bodies the line across the middle at 90 degrees is the seam, and is there for comparison)

each path is judged against general relativity's first post-Newtonian metric for bodies at rest (engine/metric.py
PostNewtonian), from the same start:
  light   studies/seam_unit_lapse.py's four paths, and one straight down each stream's tail, outwards along the line
          through the bodies from 0.15 D behind the other body. steps of 2 ms and 1 ms, by the midpoint rule
  masses  studies/corrected_flow.py's two masses at 3,000 km/s, each started at the same velocity in general
          relativity's time, past two equal bodies only, as there: they are bound to the ten to one pair, whose escape
          speed 1.5 D out is about 3,100 km/s. steps of 0.2, 0.1, 0.05 and 0.025 s
a path that is still within reach of the bodies after 20 s (light) or 2,000 s (a mass) is stopped there, and marked

two figures for each path:
  - the furthest it gets from general relativity's path at the same step (studies/seam_smallest.py's furthest), as
    the pages give them. these are mostly the step's own error, which is not the same in every carrier
  - the same with the step's error taken out: the distance across general relativity's path, point by point, at the
    two shortest steps, extrapolated to no step (4 times the shorter step's less the longer's, over 3, the points
    matched at the same time in their own streams), and measured from general relativity's path by Runge and
    Kutta's rule at a step of 0.5 ms (light) or 0.05 s (masses), whose own error is far smaller. that path is drawn
    through its points by a parabola through each three, not a straight line, which near a body would put it 2 cm
    (light) to tens of metres (a mass) to one side. what is left is the carrier's: the switches, and chi's grid
and how much later in harmonic time the path ends than general relativity's at the same place, at the shortest step
and extrapolated: the stream's own time at the end, less the change in W/c^2 from the start (W of the region it ends
in, less W of the region it started in)

a last check sets chi_k's grid against chi_k worked out directly (seam_unit_lapse.py's chiAt, its slope by central
differences 0.002 D apart), along the first light path, for each stream

the form STREAMS_FORM=exact is the check with no grid. each stream is general relativity's first post-Newtonian metric
written exactly in its own flow's time, T_k = t + S_k/c^2, so W_k = S_k: its lapse is not 1, and it has no chi
(seam_unit_lapse.py's ExactTime). changing stream is then an exact change of coordinates, if the rule is right, and
whatever is left is the step's, the paths', or the rule's. it needs no tables, and it has no check of chi's grid

what to expect, with the step's error taken out (logs/streamsCarrier/streamsCarrier_2026-12-14_18-42-42, and
_20-21-35 with no grid). with chi's grid, light past two equal bodies is within 0.62 m with every carrier, and within
4.3 cm where each body's stream carries round it. for ten to one it is within 1.8 m where each body's stream carries
round it, but 47 to 49 m where the light body's stream carries round the heavy body (the pages' 42 m, at the step of
1 ms). the masses are 21 to 277 m off, and about 900 m with the two circles round the left body, where the
right body's stream's grid is out by 0.9 m/s. with no grid, every carrier leaves light within 0.4 m and a mass within
0.9 m, and most of that is the step's next order, which the extrapolation leaves: with a third step, 0.5 ms or
0.0125 s, the worst come within 5 cm

settings (environment variables, or KEY=value arguments):
  STREAMS_WORKERS   processes (6)
  STREAMS_FOLDER    where the logs go (logs/streamsCarrier/streamsCarrier_<datetime>)
  UNIT_CACHE        the folder that keeps chi's tables, as for studies/seam_unit_lapse.py (built there if they are
                    missing, which takes about fifty minutes)
  STREAMS_PAIRS     the left body's mass over the right's, for each pair (1,10)
  STREAMS_CARRIERS  run only the carriers whose names contain one of these, comma-separated (all)
  STREAMS_KINDS     light, mass or both, comma-separated (both)
  STREAMS_FORM      unit: each stream's clocks slowed only by their speed, with chi from the grid; exact: the check
                    with no grid, above (unit)
  STREAMS_QUICK     1: the longest step alone, for a check (0)
run: UNIT_CACHE=<folder> python3 studies/streams_carrier.py     (writes summary.log; it draws nothing, so it has no
     backgrounds file. about 55 minutes on 6 cores, with chi's tables already built, and with STREAMS_FORM=exact
     about 50 minutes)
"""
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Particle, SpecialFlowCalculator
from engine.metric import MetricCalculator, PostNewtonian
from engine.logger import LOG_DIR
from engine.constants import C
import seam_smallest as ss
import seam_unit_lapse as ul

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
WORKERS = int(os.environ.get('STREAMS_WORKERS', '6'))
PAIRS = [float(v) for v in os.environ.get('STREAMS_PAIRS', '1,10').split(',')]
ONLY = [s.strip() for s in os.environ.get('STREAMS_CARRIERS', '').split(',') if s.strip()]
KINDS = [s.strip() for s in os.environ.get('STREAMS_KINDS', 'light,mass').split(',')]
FORM = os.environ.get('STREAMS_FORM', 'unit')

D = ss.D
LIGHT = ul.PATHS + [("straight down the right body's stream's tail, out from 0.15 D behind the left body", (-0.65, 0.0), (-1.0, 0.0)),
                    ("straight down the left body's stream's tail, out from 0.15 D behind the right body", (0.65, 0.0), (1.0, 0.0))]
MASSES = [('a mass at 3,000 km/s that passes between the bodies', (-0.25, -1.5), (0.0, 1.0), 3e6),
          ('a mass at 3,000 km/s along the line, 0.25 D from it', (-1.0, 0.25), (1.0, 0.0), 3e6)]
QUICK = os.environ.get('STREAMS_QUICK', '0') == '1'
STEPS = {'light': [2e-3, 1e-3][:1 if QUICK else 2], 'mass': [0.2, 0.1, 0.05, 0.025][:1 if QUICK else 4]}
LIMIT = {'light': 20.0, 'mass': 2000.0}        #s: a path still within reach of the bodies after this is stopped
REFERENCE = {'light': 5e-4, 'mass': 0.05}     #general relativity's step by Runge and Kutta's rule, for the extrapolated figures
RADIUS = 0.3                #the circles' radius, in D


def length(v):
  return math.hypot(v[0], v[1])


def carriers(pair):
  """name -> (description, which stream carries at a place). 0 is the left body's stream, 1 the right body's"""
  mid = (pair[0].pos + pair[1].pos)/2
  out = {'left alone': ("the left body's stream everywhere", lambda x: 0),
         'right alone': ("the right body's stream everywhere", lambda x: 1)}
  for angle in (90, 45, 20):
    a = math.radians(angle)
    n = np.array([-math.sin(a), math.cos(a)])          #across the line; the left body is on the side it points to
    out['line %d' % angle] = ("each body's stream on its own side of a line through the middle, at %d degrees to the"
                              " line between the bodies" % angle, lambda x, n=n: 0 if (x - mid) @ n > 0 else 1)
    out['line %d swapped' % angle] = ("each body's stream on the other body's side of the same line",
                                      lambda x, n=n: 1 if (x - mid) @ n > 0 else 0)
  for i, name in ((0, 'left'), (1, 'right')):
    c = pair[i].pos
    out['circle %s' % name] = ("the %s body's stream within %.1f D of it, the other body's beyond" % (name, RADIUS),
                               lambda x, c=c, i=i: i if length(x - c) < RADIUS*D else 1 - i)
    out['circle %s swapped' % name] = ("the other body's stream within %.1f D of the %s body, the %s body's beyond"
                                       % (RADIUS, name, name), lambda x, c=c, i=i: 1 - i if length(x - c) < RADIUS*D else i)
  if ONLY:
    out = {k: v for k, v in out.items() if any(s in k for s in ONLY)}
  return out


class Chi(ul.Chi):
  """
  one stream's chi, from its grid and the lone body's formula, as seam_unit_lapse.py's, with its value as well.
  side: on a side of the stream's tail, +1 for the paths that came round the other body above the line through the
  bodies and -1 for those that came round below. those paths' chi is read from the grid on their own side, by a cubic
  through the four rows nearest the line, and carried on across it. seam_unit_lapse.py reads the grid as a mirror
  image there, which smooths away the kink where the two sides' paths meet: on the line itself their chi has no
  slope across it, which no side's paths have. elsewhere chi has no such kink, and the mirror is kept
  """

  def weights(self, pos, side=None):
    """the grid's patch for pos, the weights along the line and across it, their slopes, and the sign of the slope
    across"""
    x = pos[0]
    s = abs(pos[1]) if side is None else side*pos[1]
    fx, fs = (x - self.x0)/self.h, s/self.h
    kx = min(max(int(math.floor(fx)), 1), self.nx - 3)
    wx, dx = ul.cubic(fx - kx)
    if side is not None and fs < 1:
      t = fs
      ws = np.array([-(t - 1)*(t - 2)*(t - 3)/6, t*(t - 2)*(t - 3)/2, -t*(t - 1)*(t - 3)/2, t*(t - 1)*(t - 2)/6])
      ds = np.array([-(3*t*t - 12*t + 11)/6, (3*t*t - 10*t + 6)/2, -(3*t*t - 8*t + 3)/2, (3*t*t - 6*t + 2)/6])
      rows = [0, 1, 2, 3]
    else:
      ks = min(int(math.floor(fs)), self.ns - 3)
      ws, ds = ul.cubic(fs - ks)
      rows = [abs(ks + j) for j in (-1, 0, 1, 2)]                 #below the line: the mirror image
    sign = (1.0 if pos[1] >= 0 else -1.0) if side is None else float(side)
    return self.grid[np.ix_(rows, range(kx - 1, kx + 3))], wx, dx, ws, ds, sign

  def lone(self, pos):
    d = np.asarray(pos, dtype=float) - self.body.pos
    r = math.hypot(d[0], d[1])
    return ul.lone(self.body.GM, r), 1.5*math.sqrt(2)*self.body.GM**1.5*d/r**2.5

  def slope(self, pos, side=None):
    patch, wx, dx, ws, ds, sign = self.weights(pos, side)
    return np.array([ws @ patch @ dx, sign*(ds @ patch @ wx)])/self.h + self.lone(pos)[1]

  def value(self, pos, side=None):
    patch, wx, dx, ws, ds, sign = self.weights(pos, side)
    return float(ws @ patch @ wx) + self.lone(pos)[0]


class Streams(ul.UnitLapse):
  """
  UnitLapse with each region keeping its own stream's time, the streams sharing one clock (commonClock), so that
  MetricCalculator crosses from one to the other by crossClock. choose(x) says which stream carries at x. behind the
  other body a stream's region is a side of its tail: 2 + k above the line through the bodies and 4 + k below it, as
  in engine/two_centre.py
  """
  commonClock = True

  def __init__(self, calc, chis, choose):
    super().__init__(calc, chis)
    self.choose = choose
    self.field = calc.rayField()

  def region(self, x, t):
    k = self.choose(x)
    behind, below = self.field.sources[k].behind(x)
    return ((4 if below else 2) + k) if behind else k

  def side(self, region):
    """on a side of a stream's tail, +1 for the paths that came round above the line through the bodies and -1 for
    those below (engine/two_centre.py's above and below are in each source's own axes, which for the left body's
    stream point the other way); elsewhere None"""
    if region is None or region < 2:
      return None
    return (1 if region < 4 else -1)*(1 if region % 2 == 1 else -1)

  def gradW(self, x, t, region):
    region = self.region(x, t) if region is None else region
    return -self.calc.flow(x, region, t) + self.chis[region % 2].slope(x, self.side(region))/C**2

  def branch(self, x, region):
    """S of region's stream at x, from the paths that region takes (across the tail from a side, the paths carried
    on past the line through the bodies)"""
    k = region % 2
    over = False
    if region >= 2:
      behind, below = self.field.sources[k].behind(x)
      over = behind and below != (region >= 4)
    return self.field.sources[k].solve(x, over=over)[1]

  def W(self, x, region):
    return self.branch(x, region) + self.chis[region % 2].value(x, self.side(region))/C**2

  def clock(self, x, t, region):
    """phi and grad phi, where the region's time is t - phi/c^2: phi = -W"""
    return -self.W(x, region), -self.gradW(x, t, region)


class ExactStreams(ul.ExactTime):
  """
  the check with no grid (STREAMS_FORM=exact): each stream general relativity's first post-Newtonian metric written
  exactly in its own flow's time, T_k = t + S_k/c^2, so W_k = S_k, with its lapse not 1 and no chi (seam_unit_lapse.py's
  ExactTime). its regions are Streams', the sides of each tail keeping their own paths, and the streams share one clock
  """
  commonClock = True

  def __init__(self, calc, choose):
    super().__init__(calc, transverse='flow')
    self.choose = choose
    self.field = calc.rayField()

  region, side, branch = Streams.region, Streams.side, Streams.branch

  def gradW(self, x, t, region):
    region = self.region(x, t) if region is None else region
    return -self.calc.flow(x, region, t)

  def W(self, x, region):
    return self.branch(x, region)

  def clock(self, x, t, region):
    """phi and grad phi, where the region's time is t - phi/c^2: phi = -W"""
    return -self.W(x, region), -self.gradW(x, t, region)


def calculator(q, carrier, table):
  pair = ul.bodies(q)
  if carrier in ('GR', 'GR4'):
    return MetricCalculator(PostNewtonian(pair), order=4 if carrier == 'GR4' else 2)
  flow = SpecialFlowCalculator(pair, 2)
  choose = carriers(pair)[carrier][1]
  if FORM == 'exact':
    return MetricCalculator(ExactStreams(flow, choose))
  return MetricCalculator(Streams(flow, [Chi(table, i, pair) for i in (0, 1)], choose))


def run(job):
  """for a worker: one path. job is (q, the carrier or 'GR', 'light' or 'mass', which path, the step, chi's cache).
  returns the job, the path's points, its harmonic times at them, the regions it went through, and whether it got
  out of reach of the bodies"""
  q, carrier, kind, which, dt, cache = job
  gr = carrier in ('GR', 'GR4')
  calc = calculator(q, carrier, None if gr or FORM == 'exact' else ul.tables(q, cache))
  S = calc.spacetime
  p = Particle()
  if kind == 'light':
    _, start, direction = LIGHT[which]
    p.pos = np.array(start, dtype=float)*D
    calc.initLight(p, np.array(direction, dtype=float))
    reach = 4.0*D
  else:
    _, start, direction, speed = MASSES[which]
    p.pos = np.array(start, dtype=float)*D
    v = speed*np.array(direction, dtype=float)
    if not gr:
      #the same velocity in general relativity's time: dT/dt = 1 + grad W . v/c^2 at rest
      v = v/(1 + (S.gradW(p.pos, 0.0, S.region(p.pos, 0.0)) @ v)/C**2)
    calc.initPV(p, v)
    reach = 3.0*D
  first = calc.sideOf(p)
  shift = 0.0 if gr else S.W(p.pos, first)/C**2      #harmonic time t = T - W/c^2, less t at the start
  pts, times, regions = [p.pos.copy()], [0.0], [first]
  most = int(LIMIT[kind]/dt) + 1
  while length(p.pos) < reach and len(pts) < most:
    calc.move(p, dt)
    pts.append(p.pos.copy())
    times.append(p.t if gr else p.t - S.W(p.pos, calc.sideOf(p))/C**2 + shift)
    if calc.sideOf(p) != regions[-1]:
      regions.append(calc.sideOf(p))
  return job[:5], (np.array(pts), np.array(times), regions, length(p.pos) >= reach)


def later(model, gr):
  """how much later in harmonic time the model's path ends than general relativity's at the same place (s)"""
  (mp, mt), (gp, gt) = model, gr
  x = mp[-1]
  k = int(np.argmin(np.sum((gp - x)**2, axis=1)))
  k = min(max(k, 1), len(gp) - 2)
  seg = gp[k + 1] - gp[k - 1]
  f = (x - gp[k - 1]) @ seg/(seg @ seg)
  return float(mt[-1] - (gt[k - 1] + f*(gt[k + 1] - gt[k - 1])))


def across(model, gr):
  """the distance of each of the model's points across general relativity's path, with a sign (nan past its ends).
  the path between its points is the parabola through each three: a straight line from one point to the next but one
  would put it, near a body, 2 cm (light passing 0.2 D away, points 150 km apart) to tens of metres (a mass) to one
  side"""
  out = np.full(len(model), np.nan)
  for n, x in enumerate(model):
    k = int(np.argmin(np.sum((gr - x)**2, axis=1)))
    if k == 0 or k == len(gr) - 1:
      continue
    a, b, c = gr[k - 1], gr[k], gr[k + 1]
    half, bend = (c - a)/2, (c - 2*b + a)/2          #the parabola b + half s + bend s^2, s from -1 to 1
    s = float((x - b) @ half/(half @ half))
    for _ in range(3):                               #Newton's method on the distance's square
      d = b + half*s + bend*s*s - x
      t = half + 2*bend*s
      s -= float(d @ t)/float(t @ t + 2*(d @ bend))
    d = x - (b + half*s + bend*s*s)
    t = half + 2*bend*s
    out[n] = (t[0]*d[1] - t[1]*d[0])/math.hypot(t[0], t[1])
  return out


def extrapolated(longer, shorter, gr):
  """the furthest across general relativity's path, extrapolated to no step from two steps, the second half the
  first: the points matched at the same time in their own streams, every other one of the shorter step's"""
  a, b = across(longer, gr), across(shorter[::2], gr)
  n = min(len(a), len(b))
  return float(np.nanmax(abs((4*b[:n] - a[:n])/3)))


def chiCheck(job):
  """for a worker: chi's grid against chi worked out directly, at one place. job is (q, stream, x, s in D, cache).
  returns the slope of each, less the lone body's part, as a speed (grad chi/c^2, m/s)"""
  q, i, x, s, cache = job
  pair = ul.bodies(q)
  table = ul.tables(q, cache)
  grid = Chi(table, i, pair)
  pos = np.array([x, s])*D
  lone = grid.lone(pos)[1]
  h = 0.002*D
  direct = np.array([(ul.chiAt((q, i, pos[0] + h, pos[1])) - ul.chiAt((q, i, pos[0] - h, pos[1])))/(2*h),
                     (ul.chiAt((q, i, pos[0], pos[1] + h)) - ul.chiAt((q, i, pos[0], pos[1] - h)))/(2*h)])
  return job[:4], ((grid.slope(pos) - lone)/C**2, direct/C**2)


#the regions. engine/two_centre.py's sides of a tail are above and below the line in each source's own axes, which
#for the left body's stream point the other way
NAMES = {0: 'left', 1: 'right', 2: "left's tail, below", 4: "left's tail, above", 3: "right's tail, above",
         5: "right's tail, below"}


def main():
  folder = os.environ.get('STREAMS_FOLDER') or os.path.join(LOG_DIR, 'streamsCarrier', 'streamsCarrier_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  cache = os.environ.get('UNIT_CACHE') or folder
  if FORM == 'exact':
    form = ("Each stream is general relativity's first post-Newtonian metric written exactly in its own flow's time,"
            ' T_k = t + S_k/c^2: its lapse is not 1, and it has no chi (studies/seam_unit_lapse.py ExactTime). This is'
            ' the check with no grid.')
  else:
    form = ("Each stream is general relativity's first post-Newtonian metric in its own time, its lapse 1, with chi on"
            ' a grid %.2f D apart (studies/seam_unit_lapse.py; the tables from %s).' % (ul.GRID[1], cache))
  lines = ['The carrier at rest: light and masses past two bodies held at rest, carried by one stream or by each in part,'
           ' changing stream by the rule (the event and p_mu kept: engine/metric.py crossClock). D = %.0f km. %s The'
           ' midpoint rule: light at steps of %s ms, masses at %s s.'
           % (D/1e3, form, ', '.join('%g' % (s*1e3) for s in STEPS['light']), ', '.join('%g' % s for s in STEPS['mass'])), '']
  for q in PAIRS:
    start = len(lines)
    pair = ul.bodies(q)
    if FORM != 'exact':
      ul.tables(q, cache)            #built here once if missing, not in every worker
    names = carriers(pair)
    jobs = []
    kinds = [(k, paths) for k, paths in (('light', LIGHT), ('mass', MASSES)) if k in KINDS and (k == 'light' or q == 1)]
    for kind, paths in kinds:
      for which in range(len(paths)):
        if len(STEPS[kind]) > 1:       #the reference, for the step's error taken out
          jobs.append((q, 'GR4', kind, which, REFERENCE[kind], cache))
        for dt in STEPS[kind]:
          jobs += [(q, c, kind, which, dt, cache) for c in ['GR'] + list(names)]
    checks = [] if FORM == 'exact' else [(q, i, x, 0.2, cache) for i in (0, 1)
                                          for x in (-2.5, -1.5, -1.0, -0.8, -0.6, -0.3, 0.0, 0.3, 0.6, 1.0)]
    with Pool(WORKERS) as pool:
      found = pool.map_async(chiCheck, checks, chunksize=1)
      #the longest first: about 5 s of light, and 200 s of a mass, over each step
      out = dict(pool.map(run, sorted(jobs, key=lambda j: -(5 if j[2] == 'light' else 200)/j[4]), chunksize=1))
      found = dict(found.get())
    lines.append('two equal bodies' if q == 1 else 'the left body %g times the right' % q)
    lines.append('  the carriers:')
    for name, (words, _) in names.items():
      lines.append('    %-20s %s' % (name, words))
    for kind, paths in kinds:
      steps = STEPS[kind]
      said = ', '.join(('%g ms' % (s*1e3)) if kind == 'light' else ('%g s' % s) for s in steps)
      if len(steps) > 1:
        lines.append("  %s: the furthest from general relativity's path (m) at steps of %s, and with the step's error"
                     ' taken out; how much later it ends in harmonic time than general relativity (ns) at %s, and with'
                     " the step's error taken out" % (kind if kind == 'light' else 'masses', said, said.split(', ')[-1]))
      else:
        lines.append("  %s: the furthest from general relativity's path (m) at the step %s" % (kind if kind == 'light' else 'masses', said))
      for which, path in enumerate(paths):
        lines.append('    %s' % path[0])
        ref = out.get((q, 'GR4', kind, which, REFERENCE[kind]))
        for name in names:
          runs = [out[(q, name, kind, which, dt)] for dt in steps]
          far = [ss.furthest(r[0], out[(q, 'GR', kind, which, dt)][0]) for r, dt in zip(runs, steps)]
          cells = '  '.join('%9.2f' % f for f in far)
          if len(steps) > 1:
            cells += '  ->  %8.3f' % extrapolated(runs[-2][0], runs[-1][0], ref[0])
            late = [later(r[:2], ref[:2])*1e9 for r in runs[-2:]]
            cells += '   later %+8.3f  ->  %+8.3f' % (late[1], (4*late[1] - late[0])/3)
          went = [NAMES[r] for r in runs[-1][2]]
          if len(went) > 8:
            went = went[:4] + ['(%d changes in all)' % (len(went) - 1)] + went[-2:]
          stuck = [dt for r, dt in zip(runs, steps) if not r[3]]
          if stuck:
            cells += '   STILL WITHIN REACH after %g s at the step %s' % (LIMIT[kind], ', '.join('%g' % dt for dt in stuck))
          lines.append('      %-20s %s   regions: %s' % (name, cells, ' > '.join(went)))
    if checks:
      lines.append("  chi's grid against chi worked out directly, along the first light path (0.2 D from the line):"
                   " grad chi/c^2 less the lone body's part, from the grid and directly (m/s)")
    for i in (0, 1) if checks else ():
      for x in (-2.5, -1.5, -1.0, -0.8, -0.6, -0.3, 0.0, 0.3, 0.6, 1.0):
        g, d = found[(q, i, x, 0.2)]
        lines.append('    %s stream at (%+.1f, 0.2):  grid (%9.3f, %9.3f)  direct (%9.3f, %9.3f)  apart %8.3f'
                     % ('left ' if i == 0 else 'right', x, g[0], g[1], d[0], d[1], length(g - d)))
    lines.append('')
    print('\n'.join(lines[start:]), flush=True)
    with open(os.path.join(folder, 'summary.log'), 'w') as f:     #after each pair, so that one pair's results are kept
      f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
