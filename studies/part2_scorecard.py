"""
Part 2's scorecard (docs/part2/conclusion.md) for the models that are taken forward: the rows that had a tick, or
"not run", with no run behind them. each is run here with model 2.2 (the potential flow, space stretched across it,
the flow slowed: engine/metric.py FlowSpacetime transverse='flow') and model 2.3 (the flow corrected:
engine/corrected.py), and with model 2.1 (the potential flow in flat space) through the same engine beside them

  falls    the Sun held 1 AU from the Earth, at eight points round the Earth's surface.
           the flow against g (as studies/flow_gravity.py): the flow's change along itself, which is how fast space
           moving with the flow speeds up, less Newton's g. the difference is taken between two points 3e-3 of the
           Earth's radius either side, and again at twice that width (studies/flow_gravity.py's are 1e-4 either
           side, where the rounding of the flow, 1e-13 of it, is 1e-7 m/s^2 in the difference: as large as the
           first correction beyond Newton that is looked for here)
           a ball let go: the acceleration of a mass at rest in the coordinates, from Hamilton's equations, less
           Newton's g and less the same from general relativity's first post-Newtonian metric (PostNewtonian); and
           that last again 3 and 10 Earth radii out
  clocks   the same Sun and Earth: a clock on the equator turning with the Earth and one in GPS orbit, over a day (as
           studies/multi_body_clocks.py). each model's rate is put into general relativity's static time (the two
           times differ by a function of place, T = t + W/c^2 with grad W = -gamma u/A) and compared with the first
           post-Newtonian rate sqrt(A - B v^2/c^2): the steady difference, the swing in the rate, and the swing in
           the time the clock keeps. every rate is kept as its difference from 1, so nothing is lost to rounding
  orbits   the six orbits round two holes of one solar mass 1 AU apart of studies/two_body_tests.py (bothHoles), each
           crossing the seam twice an orbit: how far the closest approach moves on each orbit, against Newton's
           gravity (RK4) from the same start, at the step and at twice the step
  hollow   the faller through the hollow shell of studies/hollow_sphere.py (one solar mass, 10 Schwarzschild radii
           round), on the line through the centre, moving with its space (option A): its clock across the inside,
           against general relativity's. the shell's radius is set by its circumference. space flat; space
           stretched across the flow and the flow left alone (the figure of studies/hollow_sphere_curved.py);
           model 2.2, which also slows the flow by sqrt(1 - u^2/2c^2); and model 2.3, whose flow is
           sqrt(2 Phi + 6 Phi^2/c^2)/(1 + 2 Phi/c^2). at the step and at twice the step
  three    the three orbits and the path through the middle of studies/three_bodies.py, round three holes of one
           solar mass at the corners of a triangle 1 AU across (the flow from engine/eikonal.py), each orbit crossing
           three seams a time round: how far the closest approach moves on each orbit, and where the path through
           the middle ends, against Newton's gravity (RK4) from the same start, at the step and at twice the step.
           with models 2.1 and 2.2 only: model 2.3's correction is built for one body or two

every figure for model 2.3 is worked out twice, with the correction's grids at SCORE_PERFOLD points for each factor
of e in distance and SCORE_ANGLES round the half circle, and with both halved. falls is worked out a third time, with
both doubled, because model 2.3's fall at the Earth's surface does not settle between the first two

what to expect: every model within 1e-6 m/s^2 of Newton's g in falls (model 2.3's figure moves about with its grids
and does not settle); the clocks' rates within 1e-17 of general relativity's for models 2.2 and 2.3; every orbit
within 0.001 degrees an orbit of Newton's at the step, four times as far at twice the step, and the same for every
model; the hollow sphere 5.41% long flat, 2.20% short stretched only, and 0.47% and 0.45% long for models 2.2 and 2.3;
the three bodies' orbits within 0.0005 degrees an orbit of Newton's, with models 2.1 and 2.2 within 0.00002 of each
other, and the path through the middle ending four times closer to Newton's each time the step is halved

settings (environment variables, or KEY=value arguments):
  SCORE_WORKERS  processes (6)
  SCORE_FOLDER   where the log goes (logs/part2Scorecard/part2Scorecard_<datetime>)
  SCORE_CACHE    a folder to keep the correction's grids in between runs (the log's folder)
  SCORE_PERFOLD  the finer grid's points for each factor of e in distance (16)
  SCORE_ANGLES   and round the half circle (48)
  SCORE_STEP     the orbits' step, as a fraction of the distance to the nearer hole (0.002)
  SCORE_PARTS    which parts to run (falls,clocks,orbits,hollow,three)
run: python3 studies/part2_scorecard.py     (about an hour with eight workers, nearly all of it the grids for the Sun
     and the Earth, and two thirds of that the doubled grids; about half an hour once the grids are in the
     cache. writes summary.log)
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
from engine.metric import Spacetime, MetricCalculator, FlowSpacetime, PostNewtonian, potential
from engine.corrected import CorrectedFlow, correction, psi
from engine.integrate import rk4Gravity
from engine.logger import LOG_DIR
from engine.constants import G, MS, ME, AU, REARTH, C
from engine.exact import schwarzschildRadius
from engine.vectors import length
import two_body_tests as holes
import three_bodies as three

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
WORKERS = int(os.environ.get('SCORE_WORKERS', '6'))
FINE = (int(os.environ.get('SCORE_PERFOLD', '16')), int(os.environ.get('SCORE_ANGLES', '48')))
COARSE = (FINE[0]//2, FINE[1]//2)
FINEST = (2*FINE[0], 2*FINE[1])     #for falls only
STEP = float(os.environ.get('SCORE_STEP', '0.002'))
PARTS = os.environ.get('SCORE_PARTS', 'falls,clocks,orbits,hollow,three').split(',')

SETUPS = {   #the bodies of each test, and the reach of the correction's grids: nearest to each body, and furthest
  'earth': (lambda: [Body(MS, -AU, 0.0), Body(ME)], (0.01*AU, 0.5*REARTH), 2*AU),   #as studies/corrected_flow.py's lunar
  'holes': (lambda: [Body(b.mass, float(b.pos[0]), float(b.pos[1])) for b in holes.BODIES], (0.05*AU, 0.05*AU), 7*AU),
}
MODELS = [('2.1', None), ('2.2', None), ('2.3', FINE), ('2.3', COARSE)]
TITLES = {'2.1': '2.1 potential flow, flat space', '2.2': '2.2 curved space', '2.3': '2.3 the flow corrected'}
SIDEREAL_DAY = 86164.1
GPS_RADIUS = 2.656e7
SAMPLES = 2000       #of each clock, over the day
WIDTH = 3e-3         #the flow against g: the two points are this share of the distance to the nearer body either side
MAX_STEPS = 3000000


def title(model, grid):
  return TITLES[model] + ('' if grid is None else ' (grids %d, %d)' % grid)


def spacetime(model, setup, grid, cache):
  """a model's spacetime round a test's bodies (the correction's grids are read back from the cache)"""
  bodies, inner, outer = SETUPS[setup]
  flow = SpecialFlowCalculator(bodies(), 2)
  if model == '2.1':
    return FlowSpacetime(flow)
  if model == '2.2':
    return FlowSpacetime(flow, transverse='flow')
  chis = correction(flow.bodies, inner, outer, perfold=grid[0], angles=grid[1], workers=1, cache=cache)
  return CorrectedFlow(flow, chis)


#---- falls

def newton(bodies, x):
  g = np.zeros(2)
  for b in bodies:
    r = x - b.pos
    g -= b.GM*r/length(r)**3
  return g


def flowAccel(st, x, width):
  """the flow's change along itself at x: the difference between two points on its own path, width of the distance
  to the nearer body either side, and at half that, the two combined to take out the difference's own error"""
  side = st.region(x, 0.0)
  u = st.flow(x, 0.0, side)
  near = min(length(x - b.pos) for b in st.bodies)
  def change(share):
    h = 2*share*near/length(u)
    return (st.flow(x + u*h/2, 0.0, side) - st.flow(x - u*h/2, 0.0, side))/h
  return (4*change(width/2) - change(width))/3


def ballAccel(st, x):
  """the acceleration of a mass at rest in the coordinates at x: d/dt of dx/dt = dH/dp, with dp/dt = -dH/dx (the
  mass is at rest, so dH/dp changes only through p)"""
  side = st.region(x, 0.0)
  p = st.momentum(x, np.zeros(2), 0.0, side)
  near = min(length(x - b.pos) for b in st.bodies)
  force = st.force(x, p, 0.0, False, side, near)
  h = 1.0   #s
  return (st.velocity(x, p + force*h, 0.0, False, side) - st.velocity(x, p - force*h, 0.0, False, side))/(2*h)


def falls(job):
  model, grid, cache = job
  st = spacetime(model, 'earth', grid, cache)
  pn = PostNewtonian(st.bodies)
  earth = st.bodies[1]
  flowErr, wideErr, ballErr, ballGR = [], [], [], []
  for k in range(8):
    a = 2*math.pi*k/8
    x = earth.pos + REARTH*np.array([math.cos(a), math.sin(a)])
    g = newton(st.bodies, x)
    flowErr.append(length(flowAccel(st, x, WIDTH) - g))
    wideErr.append(length(flowAccel(st, x, 2*WIDTH) - g))
    ball = ballAccel(st, x)
    ballErr.append(length(ball - g))
    ballGR.append(length(ball - ballAccel(pn, x)))
  ring = lambda radii: [earth.pos + radii*REARTH*np.array([math.cos(2*math.pi*k/8), math.sin(2*math.pi*k/8)]) for k in range(8)]
  grBall = max(length(ballAccel(pn, x) - newton(st.bodies, x)) for x in ring(1))
  further = [max(length(ballAccel(st, x) - ballAccel(pn, x)) for x in ring(radii)) for radii in (3, 10)]
  return model, grid, max(flowErr), max(wideErr), max(ballErr), max(ballGR), grBall, further


#---- clocks

def ground(t):
  """the equator clock at time t: position and velocity (noon, facing the Sun, at t = 0)"""
  a = math.pi + 2*math.pi/SIDEREAL_DAY*t
  return REARTH*np.array([math.cos(a), math.sin(a)]), REARTH*2*math.pi/SIDEREAL_DAY*np.array([-math.sin(a), math.cos(a)])


def gps(t):
  """the GPS clock at time t, starting between the Earth and the Sun"""
  speed = math.sqrt(G*ME/GPS_RADIUS)
  a = math.pi + speed/GPS_RADIUS*t
  return GPS_RADIUS*np.array([math.cos(a), math.sin(a)]), speed*np.array([-math.sin(a), math.cos(a)])


def rateOffsets(st, x, v):
  """at x, for a clock moving at v in general relativity's static time: the model's rate in that time less 1, and
  the first post-Newtonian rate less 1"""
  side = st.region(x, 0.0)
  u = st.flow(x, 0.0, side)
  h = st.space(x, 0.0, side)
  gamma = np.eye(2) if h is None else np.eye(2) + h
  U = potential(st.bodies, x, 0.0)/C**2
  less = 2*U - 2*U*U + 2*psi(st.bodies, x)/C**4          #1 - A
  gauge = -(v @ gamma @ u)/((1 - less)*C**2)             #dT/dt - 1 = v . grad W/c^2, grad W = -gamma u/A
  w = v/(1 + gauge) - u                                  #the clock's velocity in the model's time, less the flow
  s = (w @ gamma @ w)/C**2
  model = -s/(1 + math.sqrt(1 - s))                      #sqrt(1 - s) - 1: clocks slowed only by their speed
  q = less + (1 + 2*U)*(v @ v)/C**2
  return gauge + model + gauge*model, -q/(1 + math.sqrt(1 - q))


def clocks(job):
  model, grid, cache = job
  st = spacetime(model, 'earth', grid, cache)
  ts = np.linspace(0.0, 86400.0, SAMPLES + 1)
  out = []
  for name, clock in (('equator', ground), ('GPS', gps)):
    diff = np.array([np.subtract(*rateOffsets(st, *clock(t))) for t in ts])
    mean = diff.mean()
    swing = diff - mean
    kept = np.concatenate([[0.0], np.cumsum((swing[1:] + swing[:-1])/2*np.diff(ts))])
    kept = kept - np.polyval(np.polyfit(ts, kept, 1), ts)   #a steady rate is calibration
    out.append((name, mean, (swing.max() - swing.min())/2, (kept.max() - kept.min())/2))
  return model, grid, out


#---- orbits

def orbitTests():
  return [t for t in holes.tests() if t[0] == 'bothHoles']


def precession(apsides, sense):
  found = apsides.summary(sense)
  return (None if found['precession'] is None else math.degrees(found['precession'])), found['orbits']


def orbit(job):
  """one orbit in one model, or under Newton's gravity (model None): how far its closest approach moves on each
  orbit (degrees), the orbits counted, the steps taken and where it ended"""
  model, grid, index, step, cache = job
  group, name, text, kind, pos, vel, centre, limit, round_ = orbitTests()[index]
  pos, vel = np.array(pos, dtype=float), np.array(vel, dtype=float)
  rel = pos - centre
  sense = 1.0 if rel[0]*vel[1] - rel[1]*vel[0] >= 0 else -1.0
  apsides = holes.Apsides(centre)
  apsides.add(pos, 0.0)
  if model is None:
    calc = SpecialFlowCalculator(SETUPS['holes'][0](), 2)
    t, steps = 0.0, 0
    while t < limit*(1 - 1e-12) and steps < MAX_STEPS:
      speed = max(length(vel), length(calc.flow(pos)))   #as the models' steps
      dt = min(step*calc.nearest(pos)/speed, limit - t)
      pos, vel = rk4Gravity(calc, pos, vel, dt)
      t += dt
      steps += 1
      apsides.add(pos, t)
    return (model, grid, index, step) + precession(apsides, sense) + (steps, pos)
  calc = MetricCalculator(spacetime(model, 'holes', grid, cache))
  p = Particle()
  p.pos = pos
  calc.initPV(p, vel)
  steps = 0
  while p.t < limit*(1 - 1e-12) and steps < MAX_STEPS:
    calc.move(p, min(calc.stepSize(p, step), limit - p.t))
    steps += 1
    apsides.add(p.pos, p.t)
  return (model, grid, index, step) + precession(apsides, sense) + (steps, p.pos.copy())


#---- the hollow sphere

SHELL_MASS = MS
RS = schwarzschildRadius(SHELL_MASS)
R = 10*RS                                        #the shell's radius by its circumference
RHO = (math.sqrt(RS**2 + 4*R**2) - RS)/2         #and in the coordinates of a space stretched across the flow: the
                                                 #circumference 2 pi RHO sqrt(1 + rs/RHO) is 2 pi R
FROM = 6*R                                       #the faller starts here, moving with its space


class Shell(Spacetime):
  """the hollow shell on the line through its centre, option A: space inside carries on the way it came in. kind:
  'flat'; 'stretched' (across the flow, the flow left alone); '2.2' (and the flow slowed); '2.3'. outside the shell
  the potential is GM/|x|, and inside it is the same everywhere, GM/radius"""

  def __init__(self, kind):
    self.bodies = [Body(SHELL_MASS)]
    self.kind = kind
    self.radius = R if kind == 'flat' else RHO

  def potential(self, x):
    return G*SHELL_MASS/max(abs(x), self.radius)

  def speed(self, x):
    """the flow's speed at x, in the coordinates"""
    phi = self.potential(x)
    if self.kind == '2.3':
      return math.sqrt(2*phi + 6*phi*phi/C**2)/(1 + 2*phi/C**2)   #|grad W|/B
    raw = math.sqrt(2*phi)
    return raw*math.sqrt(1 - raw*raw/(2*C*C)) if self.kind == '2.2' else raw

  def flow(self, x, t, region=None):
    x = float(x[0])
    return np.array([(1.0 if x < self.radius else -1.0)*self.speed(x), 0.0])   #in to the shell, and on across it

  def space(self, x, t, region=None):
    if self.kind != '2.3':
      return None   #the stretch is across the flow: along the line, lengths are flat space's
    U = self.potential(float(x[0]))/C**2
    along = 2*U - (1 - 2*U + 2*U*U)*(2*U + 6*U*U)   #B - A |grad W|^2/c^2, less 1
    return np.array([[along, 0.0], [0.0, 2*U]])


def hollow(job):
  """the faller's clock across the inside (s), with each step this share of the shell's radius at the speed of
  light; and the same by hand, the inside's width over the flow's speed there"""
  kind, share = job
  st = Shell(kind)
  calc = MetricCalculator(st)
  p = Particle()
  p.pos = np.array([-FROM, 0.0])
  calc.initPV(p, st.flow(p.pos, 0.0))   #moving with the space
  marks = []
  for target in (-st.radius, st.radius):
    while p.pos[0] < target:
      dt = share*st.radius/C
      if p.pos[0] + p.v[0]*dt > target:
        dt = (target - p.pos[0])/p.v[0]
        calc.move(p, dt)
        break
      calc.move(p, dt)
    marks.append(p.pt)
  return kind, share, marks[1] - marks[0], 2*st.radius/st.speed(0.0)


#---- three bodies

def threeTests():
  return [t for t in three.tests() if t[0] != 'fall']   #the fall passes close to a hole, and its end is not settled


def threePath(job):
  """one of studies/three_bodies.py's paths in one model, or under Newton's gravity (model None): for an orbit, how
  far its closest approach to the centre moves on each orbit (degrees) and the orbits counted; the steps taken and
  where it ended"""
  model, index, step = job
  name, text, pos, vel, isOrbit, limit = threeTests()[index]
  flow = SpecialFlowCalculator(three.BODIES, 2, 'eikonal')
  flow.warn = lambda m: None
  apsides = three.Apsides()
  pos, vel = np.array(pos, dtype=float), np.array(vel, dtype=float)
  steps = 0
  if model is None:
    t = 0.0
    while t < limit*(1 - 1e-12) and steps < MAX_STEPS:
      speed = max(length(vel), length(flow.flow(pos)))   #as the models' steps
      dt = min(step*flow.nearest(pos)/speed, limit - t)
      pos, vel = rk4Gravity(flow, pos, vel, dt)
      t += dt
      steps += 1
      apsides.add(t, pos)
  else:
    calc = MetricCalculator(FlowSpacetime(flow) if model == '2.1' else FlowSpacetime(flow, transverse='flow'))
    p = Particle()
    p.pos = pos
    calc.initPV(p, vel)
    while p.t < limit*(1 - 1e-12) and steps < MAX_STEPS:
      calc.move(p, min(calc.stepSize(p, step), limit - p.t))
      steps += 1
      apsides.add(p.t, p.pos)
    pos = p.pos.copy()
  return model, index, step, (apsides.precession() if isOrbit else None), steps, pos


#---- the run

def main():
  stamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
  folder = os.environ.get('SCORE_FOLDER') or os.path.join(LOG_DIR, 'part2Scorecard', 'part2Scorecard_' + stamp)
  cache = os.environ.get('SCORE_CACHE') or folder
  os.makedirs(folder, exist_ok=True)
  lines = ["Part 2's scorecard for models 2.2 and 2.3 (studies/part2_scorecard.py), %s" % stamp,
           'model 2.1 is run beside them through the same engine. paths are moved by the midpoint rule on the'
           ' momentum (engine/metric.py MetricCalculator, order 2), and Newton\'s by RK4',
           "model 2.3's grids: %d points for each factor of e in distance and %d round the half circle, and again"
           ' at %d and %d (and, for falls, at %d and %d)' % (FINE + COARSE + FINEST), '']
  def say(text=''):
    print(text, flush=True)
    lines.append(text)
  for text in lines:
    print(text, flush=True)
  needed = [s for s, parts in (('earth', ('falls', 'clocks')), ('holes', ('orbits',))) if any(p in PARTS for p in parts)]
  for setup in needed:   #the grids, once, in this process: correction shares the work out itself
    bodies, inner, outer = SETUPS[setup]
    for grid in (FINE, COARSE) + ((FINEST,) if setup == 'earth' and 'falls' in PARTS else ()):
      began = datetime.now()
      correction(bodies(), inner, outer, perfold=grid[0], angles=grid[1], workers=WORKERS, cache=cache)
      print('  the correction round the %s, grids %d, %d: %.0f s' % ((setup,) + grid + ((datetime.now() - began).total_seconds(),)), flush=True)
  with Pool(WORKERS) as pool:
    if 'falls' in PARTS:
      say("falls: the Sun held 1 AU from the Earth, at eight points round the Earth's surface; the largest of the"
          ' eight (m/s^2)')
      say('  %-40s %14s %14s %14s %16s %12s %12s' % ('model', 'flow less g', '(twice as wide)', 'ball less g', 'ball less GR 1PN',
                                                     '3 radii out', '10 radii out'))
      found = pool.map(falls, [(m, g, cache) for m, g in MODELS + [('2.3', FINEST)]])
      for model, grid, flowErr, wideErr, ballErr, ballGR, grBall, further in found:
        say('  %-40s %14.2e %14.2e %14.2e %16.2e %12.2e %12.2e' % ((title(model, grid), flowErr, wideErr, ballErr, ballGR) + tuple(further)))
      say("  general relativity's first post-Newtonian metric: a ball let go there, less Newton's g: %.2e m/s^2" % grBall)
      say("  (the flow less g is the flow's change along itself less Newton's g, with the two points %g of the Earth's"
          ' radius either side, and twice that. the last two columns are the ball less GR 1PN again, further out)' % WIDTH)
      say()
    if 'clocks' in PARTS:
      say("clocks: the same Sun and Earth, over a day: each model's rate, in general relativity's static time, less the"
          ' first post-Newtonian rate')
      say('  %-10s %-40s %14s %14s %16s' % ('clock', 'model', 'steady', 'rate (+/-)', 'time (+/- ns)'))
      for model, grid, found in pool.map(clocks, [(m, g, cache) for m, g in MODELS]):
        for name, mean, swing, kept in found:
          say('  %-10s %-40s %14.2e %14.2e %16.2e' % (name, title(model, grid), mean, swing, kept*1e9))
      say()
    if 'orbits' in PARTS:
      tests = orbitTests()
      jobs = [(m, g, i, s, cache) for i in range(len(tests)) for s in (STEP, 2*STEP) for m, g in [(None, None)] + MODELS]
      found = {job[:4]: rest for job, rest in ((r[:4], r[4:]) for r in pool.imap_unordered(orbit, jobs, chunksize=1))}
      say('orbits: round two holes of one solar mass, 1 AU apart, each crossing the seam twice an orbit: how far the'
          ' closest approach moves on each orbit (degrees)')
      for s in (STEP, 2*STEP):
        say('  each step %g of the distance to the nearer hole' % s)
        say('  %-16s %7s %12s %s' % ('orbit', 'orbits', 'Newton', ''.join('%34s' % title(m, g)[:33] for m, g in MODELS)))
        for i, test in enumerate(tests):
          newt, orbits, steps, _ = found[(None, None, i, s)]
          cells = ''
          for m, g in MODELS:
            turn, count, taken, _ = found[(m, g, i, s)]
            cells += '%20.5f (%+.5f)%4s' % (turn, turn - newt, '' if count == orbits else ' %d!' % count)
          say('  %-16s %7d %12.5f %s' % (test[1], orbits, newt, cells))
      say("  (in brackets: less Newton's)")
      say()
    if 'hollow' in PARTS:
      gr = 2*R*math.sqrt(1 - RS/R)/math.sqrt(2*G*SHELL_MASS/R)
      say('hollow: a faller moving with its space through a hollow shell of one solar mass, 10 Schwarzschild radii round'
          " by its circumference: its clock across the inside (s). general relativity's is %.9f s" % gr)
      say('  the shell is %.4f Schwarzschild radii out in the coordinates of a space stretched across the flow' % (RHO/RS))
      kinds = [('flat', '2.1 space flat'), ('stretched', 'space stretched across the flow, the flow left alone'),
               ('2.2', '2.2 the same, the flow slowed'), ('2.3', '2.3 the flow corrected')]
      found = {r[:2]: r[2:] for r in pool.map(hollow, [(k, share) for k, _ in kinds for share in (1e-3, 2e-3)])}
      say('  %-56s %14s %10s %16s %14s' % ('space', 'its clock (s)', 'less GR', 'at twice the step', 'by hand (s)'))
      for kind, text in kinds:
        fine, hand = found[(kind, 1e-3)]
        say('  %-56s %14.9f %+9.2f%% %16.9f %14.9f' % (text, fine, 100*(fine/gr - 1), found[(kind, 2e-3)][0], hand))
      say()
    if 'three' in PARTS:
      tests = threeTests()
      kinds = [None, '2.1', '2.2']
      jobs = [(m, i, s) for i in range(len(tests)) for s in (STEP, 2*STEP) for m in kinds]
      found = {r[:3]: r[3:] for r in pool.imap_unordered(threePath, jobs, chunksize=1)}
      say('three: round three holes of one solar mass at the corners of a triangle 1 AU across, each orbit crossing'
          ' three seams a time round: how far the closest approach to the centre moves on each orbit (degrees), and'
          " for the path through the middle, how far it ends from Newton's (km)")
      for s in (STEP, 2*STEP):
        say('  each step %g of the distance to the nearest hole' % s)
        say('  %-12s %7s %12s %s' % ('path', 'orbits', 'Newton', ''.join('%34s' % TITLES[m][:33] for m in kinds[1:])))
        for i, test in enumerate(tests):
          newt, _, end = found[(None, i, s)]
          cells = ''
          for m in kinds[1:]:
            turn, _, at = found[(m, i, s)]
            if test[4]:
              cells += '%20.5f (%+.5f)%4s' % (turn[0], turn[0] - newt[0], '' if turn[1] == newt[1] else ' %d!' % turn[1])
            else:
              cells += '%30.0f km ' % (length(at - end)/1e3)
          say('  %-12s %7s %12s %s' % (test[0], newt[1] if test[4] else '', '%.5f' % newt[0] if test[4] else '', cells))
      say("  (in brackets: less Newton's. model 2.3 is not run: its correction is built for one body or two)")
      say()
  with open(os.path.join(folder, 'summary.log'), 'w') as out:
    out.write('\n'.join(lines) + '\n')
  print('written to ' + folder)


if __name__ == '__main__':
  main()
