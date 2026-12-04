"""
a seam put anywhere, with clocks slowed only by their speed: model 3.3's correction for bodies at rest. Part 2's model
(2.2) follows general relativity less well when a body sits in the other body's flow - a seam closed round one body,
or the whole of space taken as one body's stream (studies/seam_smallest.py, studies/flow_superposition.py) - because
of a shortcut in how it slows its flow. general relativity written exactly in the flow's time has no such trouble,
but its clocks are not slowed only by their speed (its lapse is not 1). this study builds the form that has both

general relativity's first post-Newtonian metric for bodies held at rest is -c^2 A dt^2 + B dx^2, with
A = 1 - 2U + 2U^2 - 2 psi/c^4 and B = 1 + 2U (U = Phi/c^2; psi = -sum_i (GM_i/r_i) sum_others GM_j/r_ij, each body's
potential lessened by the others' at it: engine/metric.py PostNewtonian). in a time T = t + W/c^2 it is a flow
-A grad W/(B - A |grad W|^2/c^2) through a space B delta - A grad W grad W/c^2, with lapse^2 = A B/(B - A |grad W|^2/c^2).
its clocks are slowed only by their speed (lapse 1) exactly when |grad W|^2 = c^2 B (1 - A)/A = 2 Phi + (6 Phi^2 + 2 psi)/c^2,
and the flow is then -grad W/B. so W = S + chi/c^2, with S the flow's own (|grad S|^2 = 2 Phi) and chi its correction,
which obeys u . grad chi = -(3 Phi^2 + psi) along the flow u = -grad S. that is model 3.3's second correction
(docs/part3/one-potential.md), for bodies at rest

chi is counted from each stream's own body, as S is: at a place it is 3 Phi^2 added up over time along the flow line
from the body out to the place. (counting it instead from far away, where the falling clocks start, gives another
time with lapse 1, but one that is singular all along the line between the bodies: the flow lines there have passed
close to the other body.) it is worked out for each body's stream over the whole plane by following flow lines down
to the body (the midpoint rule), less the part one body alone would give, -3 sqrt(2) (GM)^(3/2)/sqrt(r), which is
kept as a formula. the rest is kept on a grid and read off by cubic interpolation

light is then sent past both bodies, against general relativity's first post-Newtonian metric from the same start
(engine/metric.py PostNewtonian), with the seam in four places - the simulation's, closed round the left body, and
with all of space the left body's stream or the right body's - in three forms:
  model   Part 2's model with space curved (FlowSpacetime, transverse 'flow')
  exact   general relativity written exactly in the flow's time, W = S, its lapse not 1 (ExactTime)
  unit    the form above: lapse 1, the flow corrected by chi (UnitLapse)
and masses are sent past the two equal bodies with the simulation's seam, in the same three forms: for a mass the
lapse's part is of the first order beyond Newton, where for light it is of the next

settings (environment variables, or KEY=value arguments):
  UNIT_WORKERS  processes (6)
  UNIT_FOLDER   where the logs go (logs/seamUnitLapse/seamUnitLapse_<datetime>)
  UNIT_CACHE    a folder to keep chi's tables in between runs (none)
  UNIT_SPACING  the spacing of chi's grid, in D (0.02; at 0.04 a fast mass on one side of the seam is 560 m out, not 127 m)
  UNIT_PAIRS    the left body's mass over the right's, for each pair to run (1,10)
run: python3 studies/seam_unit_lapse.py     (about fifty minutes, most of it chi's two tables; writes summary.log)
"""
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.metric import MetricCalculator, FlowSpacetime, PostNewtonian, potential
from engine.two_centre import TwoCentreField
from engine.logger import LOG_DIR
from engine.constants import MS, G, C
import seam_smallest as ss

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
WORKERS = int(os.environ.get('UNIT_WORKERS', '6'))

D = ss.D
GRID = (4.4, float(os.environ.get('UNIT_SPACING', '0.02')))   #chi's grid: its reach along the line and away from it, and its spacing, in D
PAIRS = [float(v) for v in os.environ.get('UNIT_PAIRS', '1,10').split(',')]   #the left body's mass over the right's
END = 1e-4                  #a flow line is followed down to this many D from its body
SHARE = 0.05                #each step back along a flow line, as a share of the distance to the nearer body
CLOSE = 0.03                #no value closer to a body than this many D
PATHS = [("along the line's direction, 0.2 D from it", (-3.0, 0.2), (1.0, 0.0)),
         ("along the line's direction, 0.5 D from it", (-3.0, 0.5), (1.0, 0.0)),
         ('across the line between the bodies, 0.1 D right of the middle', (0.1, -3.0), (0.0, 1.0)),
         ('across the line 0.3 D behind the left body', (-0.8, -3.0), (0.0, 1.0))]
SEAMS = [('seam', "the simulation's seam"), ('closed', 'closed round the left body'),
         ('left', "all the left body's stream"), ('right', "all the right body's stream")]


def bodies(q):
  return [Body(MS*q, -D/2, 0.0), Body(MS, D/2, 0.0)]


def lone(GM, r):
  """chi round one body alone: -3 times (GM/r)^2 added up over the fall from far away to r"""
  return -3*math.sqrt(2)*GM**1.5/math.sqrt(r)


def chiAt(job):
  """chi of body i's stream at (x, s), less what body i alone would give, for a worker. job is (q, i, x, s).
  3 Phi^2 + psi, less the rate at which the lone body's part changes, added up over time down the flow line from
  (x, s) to body i, by the midpoint rule"""
  q, i, x, s = job
  pair = bodies(q)
  source = TwoCentreField(pair).sources[i]
  GM = [b.GM for b in pair]
  where = [b.pos[0] for b in pair]
  U = lambda p: sum(g/math.hypot(p[0] - bx, p[1]) for g, bx in zip(GM, where))
  psi = lambda p: -sum(GM[a]/math.hypot(p[0] - where[a], p[1])*GM[1 - a]/abs(where[1] - where[0]) for a in (0, 1))
  pos, total = np.array([x, max(s, 1e-9*D)], dtype=float), 0.0
  if min(math.hypot(x - bx, s) for bx in where) < CLOSE*D:
    return float('nan')
  for _ in range(100000):
    if math.hypot(pos[0] - where[i], pos[1]) < END*D:
      break
    near = min(math.hypot(pos[0] - bx, pos[1]) for bx in where)
    speed = math.sqrt(2*U(pos))
    dt = SHARE*near/speed
    mid = pos + speed*source.solve(pos)[0]*dt/2
    mid[1] = abs(mid[1])
    Umid = U(mid)
    u = math.sqrt(2*Umid)*source.solve(mid)[0]
    pos = pos + u*dt
    pos[1] = abs(pos[1])
    #the lone body's part changes along this flow line at the rate u . grad of it, which is not -3 Phi_i^2: the flow
    #is not the lone body's
    d = np.array([mid[0] - where[i], mid[1]])
    alone = 1.5*math.sqrt(2)*GM[i]**1.5*(u @ d)/math.hypot(d[0], d[1])**2.5
    total += (3*Umid*Umid + psi(mid) + alone)*dt
  return total


def tables(q, cache=None):
  """chi's grids for both streams: {'x', 's', 0: grid, 1: grid}, each grid [s index][x index]"""
  path = os.path.join(cache, 'chi_%g_%g.npz' % (q, GRID[1])) if cache else None
  if path and os.path.exists(path):
    data = np.load(path)
    return {'x': data['x'], 's': data['s'], 0: data['c0'], 1: data['c1']}
  reach, h = GRID
  n = int(round(reach/h))
  xs, ss_ = np.arange(-n, n + 1)*h*D, np.arange(0, n + 1)*h*D
  out = {'x': xs, 's': ss_}
  with Pool(WORKERS) as pool:
    for i in (0, 1):
      values = pool.map(chiAt, [(q, i, float(x), float(s)) for s in ss_ for x in xs], chunksize=64)
      grid = np.array(values).reshape(len(ss_), len(xs))
      #inside the bodies' excluded discs: the nearest value outward, which no path here comes near
      bad = np.argwhere(np.isnan(grid))
      for j, k in bad:
        for step in range(1, 6):
          if j + step < grid.shape[0] and not math.isnan(grid[j + step, k]):
            grid[j, k] = grid[j + step, k]
            break
      out[i] = grid
  if path:
    os.makedirs(cache, exist_ok=True)
    np.savez(path, x=xs, s=ss_, c0=out[0], c1=out[1])
  return out


def cubic(t):
  """the four weights of cubic (Catmull-Rom) interpolation at a share t of the way across a cell, and their slopes"""
  w = np.array([-0.5*t**3 + t*t - 0.5*t, 1.5*t**3 - 2.5*t*t + 1, -1.5*t**3 + 2*t*t + 0.5*t, 0.5*t**3 - 0.5*t*t])
  d = np.array([-1.5*t*t + 2*t - 0.5, 4.5*t*t - 5*t, -4.5*t*t + 4*t + 0.5, 1.5*t*t - t])
  return w, d


class Chi:
  """one stream's chi, from its grid and the lone body's formula: its slope at a place in the plane"""

  def __init__(self, table, i, pair):
    self.x0, self.h = table['x'][0], table['x'][1] - table['x'][0]
    self.grid, self.body = table[i], pair[i]
    self.ns, self.nx = self.grid.shape

  def slope(self, pos):
    x, s, sign = pos[0], abs(pos[1]), (1.0 if pos[1] >= 0 else -1.0)
    fx, fs = (x - self.x0)/self.h, s/self.h
    kx, ks = int(math.floor(fx)), int(math.floor(fs))
    kx, ks = min(max(kx, 1), self.nx - 3), min(ks, self.ns - 3)
    wx, dx = cubic(fx - kx)
    ws, ds = cubic(fs - ks)
    rows = [abs(ks + j) for j in (-1, 0, 1, 2)]          #below the line: the mirror image
    patch = self.grid[np.ix_(rows, range(kx - 1, kx + 3))]
    grad = np.array([ws @ patch @ dx, sign*(ds @ patch @ wx)])/self.h
    d = np.asarray(pos, dtype=float) - self.body.pos
    r = math.hypot(d[0], d[1])
    return grad + 1.5*math.sqrt(2)*self.body.GM**1.5*d/r**2.5      #and the lone body's part: -3 sqrt(2) GM^1.5 r^-1/2


def others(pair, x):
  """psi/c^4 at x for bodies held at rest: each body's potential times the others' potential at it, with a minus"""
  total = 0.0
  for a, b in enumerate(pair):
    r = math.hypot(x[0] - b.pos[0], x[1] - b.pos[1])
    total -= b.GM/r*sum(o.GM/math.hypot(b.pos[0] - o.pos[0], b.pos[1] - o.pos[1]) for k, o in enumerate(pair) if k != a)
  return total/C**4


class ExactTime(FlowSpacetime):
  """general relativity's first post-Newtonian metric for bodies held at rest, written exactly in the flow's time
  T = t + S/c^2: its lapse is not 1"""

  def factors(self, x, t):
    U = potential(self.bodies, x, t)/C**2
    A, B = 1 - 2*U + 2*U*U - 2*others(self.bodies, x), 1 + 2*U
    return U, A, B

  def lapseOffset(self, x, t):
    U, A, B = self.factors(x, t)
    return math.sqrt(A*B/(B - 2*U*A)) - 1

  def flow(self, x, t, region=None):
    U, A, B = self.factors(x, t)
    return self.calc.flow(x, region, t)*A/(B - 2*U*A)

  def space(self, x, t, region=None):
    U, A, B = self.factors(x, t)
    u = self.calc.flow(x, self.calc.region(x, t) if region is None else region, t)
    return 2*U*np.eye(2) - A*np.outer(u, u)/C**2


class UnitLapse(FlowSpacetime):
  """general relativity's first post-Newtonian metric for bodies at rest in a time whose clocks are slowed only by
  their speed through space: the flow -grad W/B, the space B delta - A grad W grad W/c^2, W = S + chi/c^2"""

  def __init__(self, calc, chis):
    super().__init__(calc, transverse='flow')
    self.chis = chis

  def gradW(self, x, t, region):
    region = self.calc.region(x, t) if region is None else region
    return -self.calc.flow(x, region, t) + self.chis[region % 2].slope(x)/C**2

  def lapseOffset(self, x, t):
    return 0.0

  def flow(self, x, t, region=None):
    U = potential(self.bodies, x, t)/C**2
    return -self.gradW(x, t, region)/(1 + 2*U)

  def space(self, x, t, region=None):
    U = potential(self.bodies, x, t)/C**2
    g = self.gradW(x, t, region)
    return 2*U*np.eye(2) - (1 - 2*U + 2*U*U - 2*others(self.bodies, x))*np.outer(g, g)/C**2


def calculator(q, seam, form, table):
  pair = bodies(q)
  if form == 'GR':
    return MetricCalculator(PostNewtonian(pair))
  flow = SpecialFlowCalculator(pair, 2)
  f = flow.rayField()
  r = 1e-7*D
  left = f.sources[1].solve(np.array([-D/2, r]))[1] + 2*math.sqrt(f.GM[0]*r)     #the right body's S at the left body
  right = f.sources[0].solve(np.array([D/2, r]))[1] + 2*math.sqrt(f.GM[1]*r)
  if seam == 'closed':
    f.offsets = [0.0, -(1 - ss.TAIL[q])*left]
  elif seam == 'right':
    f.offsets = [0.0, -1.01*left]
  elif seam == 'left':
    f.offsets = [0.0, 1.01*right]
  if form == 'unit':
    return MetricCalculator(UnitLapse(flow, [Chi(table, i, pair) for i in (0, 1)]))
  return MetricCalculator((ExactTime if form == 'exact' else FlowSpacetime)(flow, transverse='flow'))


def lightJob(job):
  """for a worker: one light path. job is (q, which path, the seam, the form, how much the step is cut, chi's cache)"""
  q, which, seam, form, halve, cache = job
  calc = calculator(q, seam, form, tables(q, cache) if form == 'unit' else None)
  _, start, direction = PATHS[which]
  p = Particle()
  p.pos = np.array(start)*D
  calc.initLight(p, np.array(direction))
  pts = [p.pos.copy()]
  while np.linalg.norm(p.pos) < 4.0*D:
    calc.move(p, 2e-3/halve)
    pts.append(p.pos.copy())
  return job[:5], np.array(pts)


MASSES = [('a mass at 3,000 km/s that stays on one side of the seam', (-0.25, -1.5), (0.0, 1.0), 3e6),
          ('a mass at 3,000 km/s across the middle', (-1.0, 0.25), (1.0, 0.0), 3e6)]


def massJob(job):
  """for a worker: one mass past two equal bodies, the simulation's seam. job is (which mass, the form, how much the
  step is cut, chi's cache). it starts with the same velocity in general relativity's own time in every form"""
  which, form, halve, cache = job
  calc = calculator(1.0, 'seam', form, tables(1.0, cache) if form == 'unit' else None)
  _, start, direction, speed = MASSES[which]
  p = Particle()
  p.pos = np.array(start)*D
  v = speed*np.array(direction)
  if form != 'GR':
    S = calc.spacetime
    region = S.region(p.pos, 0.0)
    slope = S.gradW(p.pos, 0.0, region) if form == 'unit' else -S.calc.flow(p.pos, region, 0.0)
    v = v/(1 + (slope @ v)/C**2)
  calc.initPV(p, v)
  pts = [p.pos.copy()]
  while np.linalg.norm(p.pos) < 3.0*D and len(pts) < 400000:
    calc.move(p, 0.2/halve)
    pts.append(p.pos.copy())
  return job[:3], np.array(pts)


def masses(lines, cache):
  jobs = [(which, form, halve, cache) for which in range(len(MASSES)) for form in ('GR', 'model', 'exact', 'unit') for halve in (1, 2, 4)]
  with Pool(WORKERS) as pool:
    out = dict(pool.map(massJob, jobs, chunksize=1))
  lines.append('masses past two equal bodies, the simulation\'s seam: furthest from general relativity\'s path (m), at steps'
               ' of 0.2, 0.1 and 0.05 s')
  for which, (label, _, _, _) in enumerate(MASSES):
    lines.append('    %s' % label)
    for form, words in (('model', "Part 2's model"), ('exact', "general relativity in the flow's time, lapse not 1"),
                        ('unit', 'clocks slowed only by their speed, the flow corrected')):
      lines.append('      %-52s %s' % (words, ',  '.join('%10.2f' % ss.furthest(out[(which, form, h)], out[(which, 'GR', h)]) for h in (1, 2, 4))))
  lines.append('')


def main():
  folder = os.environ.get('UNIT_FOLDER') or os.path.join(LOG_DIR, 'seamUnitLapse', 'seamUnitLapse_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  cache = os.environ.get('UNIT_CACHE') or folder
  lines = ['A seam put anywhere, with clocks slowed only by their speed. D = %.0f km. chi on a grid %.2f D apart out to'
           ' %.1f D, from flow lines followed down to %.0e D from the body by the midpoint rule, each step %.2f of the distance'
           ' to the nearer body. Light by the midpoint rule, steps of 2 ms and 1 ms.' % (D/1e3, GRID[1], GRID[0], END, SHARE), '']
  for q in PAIRS:
    start = len(lines)
    table = tables(q, cache)
    pair = bodies(q)
    lines.append('%s' % ('two equal bodies' if q == 1 else 'the left body ten times the right'))
    #how large the correction to the flow is, and which way it points
    lines.append('  the correction to the flow, grad chi/c^2, in each stream: place (D); its size (m/s) and as a share of the'
                 ' flow; its angle from the flow (degrees)')
    flow = SpecialFlowCalculator(pair, 2)
    for px, ps in ((-0.3, 0.2), (0.0, 0.2), (0.3, 0.2), (-0.8, 0.2), (0.8, 0.2)):
      x = np.array([px, ps])*D
      for i in (0, 1):
        g = Chi(table, i, pair).slope(x)/C**2
        u = flow.flow(x, i, 0.0)
        cos = (g @ u)/(np.linalg.norm(g)*np.linalg.norm(u))
        lines.append('    (%+.1f, %.1f)  %s stream  %10.3f  %.3e  %7.2f' % (px, ps, 'left ' if i == 0 else 'right', np.linalg.norm(g),
                     np.linalg.norm(g)/np.linalg.norm(u), math.degrees(math.acos(max(-1.0, min(1.0, cos))))))
    jobs = []
    for which in range(len(PATHS)):
      for halve in (1, 2):
        jobs.append((q, which, None, 'GR', halve, cache))
        jobs += [(q, which, seam, form, halve, cache) for seam, _ in SEAMS for form in ('model', 'exact', 'unit')]
    with Pool(WORKERS) as pool:
      out = dict(pool.map(lightJob, jobs, chunksize=1))
    lines.append('  furthest from general relativity\'s path (m), over about %.1f million km; at half the step in brackets' % (7*D/1e9))
    for which, (label, _, _) in enumerate(PATHS):
      lines.append('    %s' % label)
      for form, words in (('model', "Part 2's model"), ('exact', "general relativity in the flow's time, lapse not 1"),
                          ('unit', 'clocks slowed only by their speed, the flow corrected')):
        cells = []
        for seam, name in SEAMS:
          d = [ss.furthest(out[(q, which, seam, form, h)], out[(q, which, None, 'GR', h)]) for h in (1, 2)]
          cells.append('%s: %9.2f (%9.2f)' % (name, d[0], d[1]))
        lines.append('      %-52s %s' % (words, ';  '.join(cells)))
    lines.append('')
    print('\n'.join(lines[start:]), flush=True)
  if 1.0 in PAIRS:
    start = len(lines)
    masses(lines, cache)
    print('\n'.join(lines[start:]), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
