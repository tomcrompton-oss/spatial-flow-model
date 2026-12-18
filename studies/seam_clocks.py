"""
clocks at a seam: what happens to a clock as it crosses the seam between two bodies' flows, and the same clocks with
the seam moved to the tail behind one body, where none of them crosses it, for Where Relativity Changes Clocks
(docs/rabbit-holes/changing-clocks.md) and the viewer's clock displays. each clock's own time (pt) is set against the
global time (t), the time kept by clocks that fall with the space, which the viewer shows as a dial on the plot's top
edge

the two planets are pictures, like The Seven Dials' (studies/falling_clocks.py): 1.4 solar masses each, 12 km in
radius, as dense as neutron stars, and 183.8 km apart, so that half way between them the space flows at 0.3 c and the
clocks differ enough to see. the flow is the model's relativistic flow round two bodies (SpecialFlowCalculator, with
the eikonal flow's two regions): each planet's space falls into it, at the escape speed for the two planets together

the seam in the middle, the simulation's own: the plane half way between the planets, where the two regions meet. on
the seam the flow on one side is the other side's mirror image: the same along the seam, and across it reversed, so
that it flows away from the seam on both sides. five clocks:

  thrown          from the left planet's surface straight at the right planet, at the escape speed, so that it has
                  the energy of a clock that fell from rest far away (its energy less its rest energy is nothing). it
                  rises through the left planet's falling space, its clock speeding up from 0.46 of the global time's
                  rate to (1 - b^2)/(1 + b^2) = 0.8349 at the seam (b = 0.3, the flow there over c). at the seam its
                  rate jumps to 1: the engine keeps its energy and its momentum along the seam, and with that energy
                  it does not move through the right planet's space at all. its w just before the seam,
                  2b/(1 + b^2) = 0.5505 c, is 0.3 c added to 0.3 c relativistically, the speed at which the two
                  planets' falling clocks pass each other there: so as it reaches the seam it moves just as the right
                  planet's falling clocks do, and the crossing changes only which falling clocks it is compared with.
                  it falls with the right planet's space to its surface, keeping the global time
  held left       held still just either side of the seam, 10% of the gap from it and 20% of the gap below the line
  held right      between the planets: each moves through its space at the flow's speed there, 0.293 c, so both run at
                  sqrt(1 - u^2/c^2) = 0.956. their arrows w are each other's mirror image. a clock held still does
                  not see the seam
  falling left    falling with the space from just either side of the seam, the same distance from it as the held
  falling right   clocks, and a whole gap below the line between the planets, just below the players' frame: rate 1,
                  the global time, on both sides. each runs for as long on its own clock as the thrown clock takes to
                  cross, and ends well clear of its planet

the seam at the tail: the constant between the two planets' S (docs/seams/where.md) is pushed just past the value at
which the left planet's region shrinks to nothing, as studies/flow_superposition.py does. all of space is then the
right planet's flow, and the seam is only its tail: the line behind the left planet where the right planet's paths,
which pass the left planet on both sides, meet again. the same five clocks start at the same places, in the same
states and at the same moments as with the seam in the middle:

  - the same states: a clock that starts on the left, in the left planet's flow, is carried into the right planet's
    by the engine's crossing rule (crossSeam: its energy and its momentum along the seam kept). the thrown clock comes
    out with w = 0, falling with the right planet's space, which it then does all the way: it crosses no seam, and its
    rate is 1 throughout. a held clock stays held (v = 0): its w = -u turns to the right planet's flow, and keeps its
    length. the falling clock on the left comes out moving through the right planet's flow, which passes it at an
    angle
  - the same moments: the right planet's region, and its time, are the same in both cases. on the left the two flows'
    times differ: going from the middle seam towards the left planet, the tail case's time gains on the middle case's
    by (u_left - u_right) . dx/(c^2 - u^2), the change of time that turns the one flow's form, ds^2 =
    -c^2 dt^2 + |dx - u dt|^2, into the other's (ahead). along the line between the planets it does so exactly. off
    that line it does so only to first order, because there Part 2's two flows are not quite the same spacetime (see
    the check). each clock on the left starts that much after 0, taken along the line across from the middle seam at
    its height. the thrown clock checks it: it then arrives when it did with the seam in the middle

the comparison, clock by clock, at the step and half of it: the thrown clock's own time on arrival agrees to the
step's error, and so do the held clocks' rates and the falling clock on the right, where it is after the same time on
its own clock. the falling clock on the left does not quite: along the line between the planets the two flows are the
same spacetime exactly, but off it they are not. with the seam at the tail the clock falls through the right planet's
flow, which crosses the left planet's at an angle, and there Part 2's model differs from general relativity at
second order in u/c, through a shortcut in how it slows clocks in the other body's flow (docs/seams/where.md, A body
in the other body's flow). keeping the clock well clear of the planets makes the difference smaller, not nothing:
here the flow is still 0.2 c a whole gap below the planets. the check (checkRun) runs the same clock with lighter
planets as well, for as much longer as follows the same path (the times scale as one over the square root of the
masses), in Part 2's model and in general relativity's first post-Newtonian metric written exactly in the flow's time
(studies/seam_smallest.py Resliced), which is the same spacetime whichever body's flow it is written in. the model's
difference falls as u^2/c^2. the exact form's is far smaller, and falls as (u^2/c^2)^2: it comes from the terms
beyond first post-Newtonian order that the form leaves out

settings: --step F     each step F of the distance to the nearer planet's centre, over the fastest of |v|, |u| and
                       |w| (default 0.002); everything is run at F/2 as well
          --rows N     a csv row every N steps (default 8), and a row either side of each crossing of the seam
          --workers N  worker processes for the check (default 8)

writes logs/seamClocks/seamClocks_<datetime>/ (the seam in the middle) and logs/seamClocks/seamClocksTail_<datetime>/
(the seam at the tail), each with the same summary.log (the step, the integrator, both cases, the comparison and the
check), a csv and log for each clock, a backgrounds file (the flow, its seam, and the planets' surfaces as lines) and
two viewer files: <name>_marks (bars marked at equal steps of own time) and <name>_bars (bars as long as each clock's
own time). both have clock faces, the global time's clock, paths coloured by clock rate, the flow's arrows and the
seam, and two arrows at each clock: v, its velocity, and w, its velocity through the space. they play once, at twice
the usual speed, framed on the planets. the key and the paths' legend are hidden: the bars name each clock. with the
seam at the tail, the backgrounds file draws the tail as a line itself (Drawn): a seam traced where the regions'
labels change would also follow the line through the left planet, where the tail's two sides start to be labelled
apart, and that is no seam

run: python3 studies/seam_clocks.py      (about two minutes; then python3 scripts/publish_run.py with each folder:
                                          logs/seamClocks/seamClocks_<datetime>, logs/seamClocks/seamClocksTail_<datetime>)
"""
import argparse
import copy
import json
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body, SpecialFlowCalculator, Particle
from engine.metric import MetricCalculator
from engine.logger import LOG_DIR
from engine.constants import *
from part1_examples import write
from two_body_escapes import writeViewerFiles
from seam_smallest import Resliced

MASS = 1.4*MS
GM = G*MASS
MIDDLE = 0.3                        #the flow half way between the planets, over c
D = 8*GM/(MIDDLE*C)**2              #the gap between the planets' centres: |u|^2 = 2GM/(D/2), twice over, is (0.3 c)^2
SURFACE = 12e3                      #each planet's surface, from its centre (m)
LEFT, RIGHT = np.array([-D/2, 0.0]), np.array([D/2, 0.0])
ASIDE = 0.1*D                       #how far the held and falling clocks are from the middle seam
HELD = 0.2*D                        #how far below the line between the planets the held clocks are
BELOW = D                           #how far below the line between the planets the falling clocks start: just below the players' frame
FRAME = [-0.7*D, 0.7*D, -0.85*D, 0.17*D]   #the view (x from, x to, y from, y to): room above the planets for the global time's dial
PLANETS = 'two planets of 1.4 solar masses each, 12 km in radius, %.1f km apart' % (D/1e3)
COLUMNS = ['t', 'pt', 'pos_x', 'pos_y', 'v_x', 'v_y', 'w_x', 'w_y']
NAMES = ('thrown', 'held left', 'held right', 'falling left', 'falling right')
COLOURS = {'thrown': '#c8509b', 'held left': '#8a5cd8', 'held right': '#8c6239', 'falling left': '#2a78d6',
           'falling right': '#22a3c4'}   #not red, yellow or green: the clock displays use those
CASES = {False: 'the seam in the middle', True: 'the seam at the tail'}
BACKGROUNDS = {
  False: ('the flow', 'Space falling into two planets of 1.4 solar masses each, %.1f km apart, at the escape speed for '
                      'the two together (the model\'s relativistic flow round two bodies). Each planet\'s space falls '
                      'into it, and the seam is the line half way between them, where the two flows meet: on it the '
                      'flow on one side is the other side\'s mirror image, and flows away from the seam on both sides. '
                      'Half way between the planets the flow is 0.3 c. The circles are the planets\' surfaces, 12 km '
                      'from their centres. The flow shown inside a surface is a black hole\'s of the same mass, not '
                      'the planet\'s own.' % (D/1e3)),
  True: ('the flow, with the seam at the tail',
         'Space falling into two planets of 1.4 solar masses each, %.1f km apart, at the escape speed for the two '
         'together (the model\'s relativistic flow round two bodies), with the seam moved as far towards the left '
         'planet as it goes, until the left planet has no region of its own. All of space falls into the right planet. '
         'What is left of the seam is the tail: the line behind the left planet, where the right planet\'s paths, '
         'which pass the left planet on both sides, meet again. The flow leaves the tail on both sides. The circles '
         'are the planets\' surfaces, 12 km from their centres. The flow shown inside a surface is that of a point '
         'mass, not the planet\'s own.' % (D/1e3))}
TAIL = ('the seam: the tail behind the left planet, where the right planet\'s paths meet',
        [np.array([[-D/2 - SURFACE, 0.0], [-1e3*D, 0.0]])])


class Calculator(SpecialFlowCalculator):
  """the relativistic flow round the two planets, with the seam in the middle or (tail) at the tail behind the left
  planet, noting each crossing of the seam: the particle's row (COLUMNS) just before the crossing and just after it,
  at the same place and time. scale scales both masses, for the check"""

  def __init__(self, tail=False, scale=1.0):
    super().__init__([Body(MASS*scale, *LEFT), Body(MASS*scale, *RIGHT)], 2)
    self.crossings = []
    if tail:
      #the constant between the planets' S just past the value at which the left planet's region shrinks to nothing:
      #the right planet's S, plus a ten-millionth of the gap's worth of the left planet's, at the left planet
      field = self.rayField()
      r = 1e-7*D
      field.offsets = [0.0, -1.01*(field.sources[1].solve(np.array([-D/2, r]))[1] + 2*math.sqrt(field.GM[0]*r))]

  def crossSeam(self, p, before):
    was = row(p)
    super().crossSeam(p, before)
    if p.region != before:
      self.crossings.append((was, row(p)))


class Drawn(Calculator):
  """the flow with the seam at the tail, for its backgrounds file: no regions, so that the background traces no seam
  (it draws the tail as a line instead: see the module notes). the flow itself takes its regions from the field"""

  def __init__(self):
    super().__init__(True)

  def region(self, pos, t=0.0):
    return None


def row(p):
  return (p.t, p.pt, *p.pos, *p.v, *p.w)


def rate(w):
  """a clock's rate against the global time, moving through its space at w"""
  return math.sqrt(1 - (w @ w)/C**2)


def energy(calc, p):
  """the energy less the rest energy, over c^2"""
  return calc.conserved(p)['E']/C**2


def follow(calc, p, fraction, every, duration=None, planet=None, limit=None, own=None):
  """p moved for duration of the global time, or until it reaches planet's surface, or until its own clock reads own,
  its last step cut to end there (or until limit, if it never does): the rows, every few steps, either side of each
  crossing of the seam, and the last"""
  rows = [row(p)]
  noted = getattr(calc, 'crossings', [])
  n = 0
  while (duration is None or p.t < duration) and (limit is None or p.t < limit) and (own is None or p.pt < own):
    dt = calc.stepSize(p, fraction)
    if duration is not None:
      dt = min(dt, duration - p.t)
    last, crossed = copy.copy(p), len(noted)
    calc.move(p, dt)
    n += 1
    for was, now in noted[crossed:]:
      rows += [was, now]
    if planet is not None and np.linalg.norm(p.pos - planet) <= SURFACE:
      #the step that reaches the surface, taken again cut to end on it (a bisection; it is far from the seam)
      lo, hi = 0.0, dt
      for _ in range(60):
        mid = (lo + hi)/2
        trial = copy.copy(last)
        calc.move(trial, mid)
        lo, hi = (lo, mid) if np.linalg.norm(trial.pos - planet) <= SURFACE else (mid, hi)
      p.__dict__.update(last.__dict__)
      calc.move(p, hi)
      break
    if own is not None and p.pt >= own:
      #the step that takes its own clock past own, taken again cut to end on it (a bisection)
      lo, hi = 0.0, dt
      for _ in range(60):
        mid = (lo + hi)/2
        trial = copy.copy(last)
        calc.move(trial, mid)
        lo, hi = (lo, mid) if trial.pt >= own else (mid, hi)
      p.__dict__.update(last.__dict__)
      calc.move(p, hi)
      break
    if n % every == 0:
      rows.append(row(p))
  if rows[-1] != row(p):
    rows.append(row(p))
  return rows


def thrown(calc):
  """from the left planet's surface, straight at the right planet, at the escape speed: up through the falling space at
  w = 2u/(1 + u^2/c^2), against u, which leaves its energy at its rest energy (the engine's initPAgainstFlow)"""
  p = Particle()
  p.pos = LEFT + np.array([SURFACE, 0.0])
  calc.initPAgainstFlow(p)
  return p


def falling(calc, side, pos=None):
  """falling with the space, from ASIDE to one side of the middle seam (-1 left, 1 right) and BELOW the planets'
  line, or from pos"""
  p = Particle()
  p.pos = np.array([side*ASIDE, -BELOW]) if pos is None else np.array(pos, dtype=float)
  calc.initPFreefall(p)
  return p


def carried(p, calc):
  """p, started in the flow with the seam in the middle, in calc's flow: carried across calc's seam by the crossing
  rule if its place is on the other side of it. its region with the seam in the middle is the planet it starts nearer"""
  before = 0 if p.pos[0] < 0 else 1
  p.region = before
  calc.crossSeam(p, before)
  if hasattr(calc, 'crossings'):
    calc.crossings = []      #a change of description, not a crossing
  return p


def ahead(pos, n=2000):
  """how far the global time with the seam at the tail is ahead of the time with the seam in the middle at pos, a
  place left of the middle seam: (u_left - u_right) . dx/(c^2 - u^2) added up from the middle seam along the line
  across from it at pos's height, by Simpson's rule (see the module notes)"""
  if pos[0] >= 0:
    return 0.0
  calc = Calculator()
  def rise(x):
    q = np.array([x, pos[1]])
    left, right = calc.flow(q, 0, 0.0), calc.flow(q, 1, 0.0)
    return (left - right)[0]/(C*C - left @ left)
  f = np.array([rise(x) for x in np.linspace(0.0, pos[0], n + 1)])
  return pos[0]/n/3*(f[0] + f[-1] + 4*f[1:-1:2].sum() + 2*f[2:-1:2].sum())


def checkRun(job):
  """one run of the check: (form, tail, fraction, scale, own) -> (job, (global time from its start, x, y) when the
  clock's own time reads own), or the error that stopped it. form: 'model', Part 2's model, this study's flow; 'exact', general
  relativity's first post-Newtonian metric for bodies at rest written exactly in the flow's time. the clock is the
  falling clock on the left: it starts in the flow with the seam in the middle and, with tail, is carried into the
  flow with the seam at the tail"""
  form, tail, fraction, scale, own = job
  def make(tail):
    flow = Calculator(tail, scale)
    return flow if form == 'model' else MetricCalculator(Resliced(flow, transverse='flow'))
  try:
    middle = make(False)
    p = falling(middle, -1)
    calc = make(True) if tail else middle
    carried(p, calc)      #its global time left at 0: the flows are steady, and only where it is matters here
    follow(calc, p, fraction, 10**9, planet=LEFT, limit=0.05, own=own)
    if abs(p.pt - own) > 1e-9*own:
      return job, 'reached the planet'
    return job, (p.t, p.pos[0], p.pos[1])
  except (ValueError, ZeroDivisionError, FloatingPointError) as e:
    return job, repr(e)


def main():
  parser = argparse.ArgumentParser(description='clocks at a seam: five clocks round two planets, the seam in the middle and at the tail')
  parser.add_argument('--step', type=float, default=0.002, help='each step is this fraction of the distance to the nearer planet, over the fastest speed')
  parser.add_argument('--rows', type=int, default=8, help='a csv row every this many steps')
  parser.add_argument('--workers', type=int, default=8, help='worker processes for the check')
  args = parser.parse_args()
  stamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
  folders = {tail: os.path.join(LOG_DIR, 'seamClocks', name + '_' + stamp)
             for tail, name in ((False, 'seamClocks'), (True, 'seamClocksTail'))}
  for folder in folders.values():
    os.makedirs(folder)
  steps = (args.step, args.step/2)
  every = lambda fraction: args.rows if fraction == args.step else 10**9
  lines = []
  def say(s=''):
    lines.append(s)
    print(s, flush=True)

  say('five clocks round %s: half way between them the space flows at %.4f c' % (PLANETS, np.linalg.norm(Calculator().flow(np.array([-1.0, 0.0]), None, 0.0))/C))
  say('the global time is the time of clocks falling with the space')
  say('integrator: the relativistic flow\'s momentum step (SpecialFlowCalculator, order 2: the midpoint step on Hamilton\'s equations), '
      'each step %g of the distance to the nearer planet over the fastest of |v|, |u| and |w|, and again at half that; '
      'the seam crossed by halving the step that crosses it (Calculator.seamStep), keeping the energy and the momentum along the seam (crossSeam)' % args.step)

  #with the seam in the middle. the thrown clock sets how long the run is: from one surface to the other
  say('')
  say('THE SEAM IN THE MIDDLE: the plane half way between the planets (x = 0)')
  runs = {}
  for fraction in steps:
    calc = Calculator()
    p = thrown(calc)
    start = (rate(p.w), p.w[0]/C, p.v[0]/C, energy(calc, p))
    rows = follow(calc, p, fraction, every(fraction), planet=RIGHT)
    runs[fraction] = (calc, rows, start, energy(calc, p))
  calc, rows, start, end = runs[args.step]
  half = runs[args.step/2]
  duration = rows[-1][0]
  (before, after), = calc.crossings
  (hBefore, hAfter), = half[0].crossings
  b = MIDDLE
  say('')
  say('thrown: from the left planet\'s surface at the escape speed, straight at the right planet')
  say('  at the start: w = %.6f c, v = %.6f c, rate %.6f, energy less rest energy %.2e c^2' % (start[1], start[2], start[0], start[3]))
  say('  %-28s %14s %14s %14s' % ('', 'step', 'half step', 'exact'))
  say('  %-28s %14.8e %14.8e %14s' % ('reaches the seam (s)', before[0], hBefore[0], ''))
  speed = lambda k: (lambda r: r[k]/C)
  clock = lambda r: rate(np.array(r[6:8]))
  for name, k, exact, r, h in (('before: w (c)', speed(6), 2*b/(1 + b*b), before, hBefore),
                               ('before: v (c)', speed(4), b*(1 - b*b)/(1 + b*b), before, hBefore),
                               ('before: rate', clock, (1 - b*b)/(1 + b*b), before, hBefore),
                               ('after: w (c)', speed(6), 0.0, after, hAfter),
                               ('after: v (c)', speed(4), b, after, hAfter),
                               ('after: rate', clock, 1.0, after, hAfter)):
    say('  %-28s %14.8f %14.8f %14.8f' % (name, k(r), k(h), exact))
  say('  %-28s %14.8e %14.8e %14s' % ('reaches the right surface (s)', duration, half[1][-1][0], ''))
  say('  %-28s %14.8e %14.8e %14s' % ('own time then (s)', rows[-1][1], half[1][-1][1], ''))
  say('  %-28s %14.2e %14.2e %14s' % ('energy at the end (c^2)', end, half[3], '0'))
  say('  so over the run the clock reads %.6f of the global time: %.6f of it up to the seam, and %.10f after it'
      % (rows[-1][1]/duration, before[1]/before[0], (rows[-1][1] - after[1])/(duration - after[0])))
  say('  at the seam the two planets\' falling clocks pass each other at 0.3 c added to 0.3 c relativistically, 2b/(1 + b^2) = %.6f c'
      % (2*b/(1 + b*b)))
  say('  (each moves at b = 0.3 c, away from the seam). the clock\'s w just before the seam is that speed, and just after it nothing:')
  say('  so as it reaches the seam it moves just as the right planet\'s falling clocks do, and the crossing changes only which')
  say('  falling clocks it is compared with, the left planet\'s or the right\'s')
  cases = {False: {'thrown': {f: runs[f][1] for f in steps}}}

  #the falling clocks: from just below the players' frame, either side of the seam, for as long on their own clocks as
  #the thrown clock takes to cross
  say('')
  say('falling: from %.3f km either side of the seam and %.3f km below the planets\' line, just below the players\' frame,'
      % (ASIDE/1e3, BELOW/1e3))
  say('with the space, for %.8e s of their own time: as long as the thrown clock takes to cross' % duration)
  say('  %-14s %14s %14s %22s %18s' % ('', 'rate', 'half step', 'ends at (km)', 'from its planet'))
  for name, side, planet in (('falling left', -1, LEFT), ('falling right', 1, RIGHT)):
    out = {}
    for fraction in steps:
      c = Calculator()
      p = falling(c, side)
      out[fraction] = (follow(c, p, fraction, every(fraction), planet=planet, limit=3*duration, own=duration), len(c.crossings))
    (r, n), (rh, _) = out[args.step], out[args.step/2]
    say('  %-14s %14.10f %14.10f %22s %15.3f km%s' % (name, r[-1][1]/r[-1][0], rh[-1][1]/rh[-1][0], '(%.3f, %.3f)' % (r[-1][2]/1e3, r[-1][3]/1e3),
                                                     math.hypot(r[-1][2] - planet[0], r[-1][3] - planet[1])/1e3,
                                                     '' if n == 0 else ' (crossed the seam %d times)' % n))
    cases[False][name] = {f: out[f][0] for f in steps}

  #the held clocks: not stepped. a clock held still moves through its space at -u, so its rate is sqrt(1 - u^2/c^2)
  say('')
  say('held: %.3f km either side of the seam, %.3f km below the planets\' line' % (ASIDE/1e3, HELD/1e3))
  held = lambda calc, pos, t0, t1: (lambda u: (u, rate(u), [(t, (t - t0)*rate(u), *pos, 0.0, 0.0, *(-u))
                                                             for t in np.linspace(t0, t1, 201)]))(calc.flow(pos, None, 0.0))
  for name, side in (('held left', -1), ('held right', 1)):
    u, k, r = held(Calculator(), np.array([side*ASIDE, -HELD]), 0.0, duration)
    say('  %-14s u = (%+.6f, %+.6f) c, so w = -u; rate %.6f' % (name, u[0]/C, u[1]/C, k))
    cases[False][name] = {f: r for f in steps}

  #with the seam at the tail: the same clocks, from the same places, in the same states, at the same moments
  starts = {'thrown': LEFT + np.array([SURFACE, 0.0]), 'held left': np.array([-ASIDE, -HELD]),
            'held right': np.array([ASIDE, -HELD]), 'falling left': np.array([-ASIDE, -BELOW]),
            'falling right': np.array([ASIDE, -BELOW])}
  late = {name: ahead(pos) for name, pos in starts.items()}
  say('')
  say('THE SEAM AT THE TAIL: all of space the right planet\'s flow, but for the tail, the line behind the left planet')
  say('  (the constant between the planets\' S just past the value at which the left planet\'s region shrinks to nothing)')
  say('the same clocks, from the same places, in the same states (carried into the right planet\'s flow by the crossing rule')
  say('where they start on the left), and at the same moments: the global time with the seam at the tail is ahead of the time')
  say('with it in the middle on the left, where each clock on the left starts that much after 0:')
  for name in ('thrown', 'held left', 'falling left'):
    say('  %-14s %.8e s' % (name, late[name]))
  tail = {}
  for fraction in steps:
    c = Calculator(True)
    p = carried(thrown(Calculator()), c)
    p.t = late['thrown']
    if fraction == args.step:
      say('  the thrown clock in the right planet\'s flow at the start: w = (%.2e, %.2e) c, rate %.10f, energy less rest energy %.2e c^2'
          % (p.w[0]/C, p.w[1]/C, rate(p.w), energy(c, p)))
    tail.setdefault('thrown', {})[fraction] = follow(c, p, fraction, every(fraction), planet=RIGHT)
    crossings = len(c.crossings)
    for name, side, planet in (('falling left', -1, LEFT), ('falling right', 1, RIGHT)):
      c = Calculator(True)
      p = carried(falling(Calculator(), side), c)
      p.t = late[name]
      if fraction == args.step:
        say('  %s in the right planet\'s flow at the start: w = (%+.6f, %+.6f) c, rate %.6f' % (name, p.w[0]/C, p.w[1]/C, rate(p.w)))
      tail.setdefault(name, {})[fraction] = follow(c, p, fraction, every(fraction), planet=planet, limit=3*duration, own=duration)
      crossings += len(c.crossings)
  say('  crossings of the seam by the moving clocks: %d' % crossings)
  finish = max(tail[name][args.step][-1][0] for name in ('thrown', 'falling left', 'falling right'))
  for name, side in (('held left', -1), ('held right', 1)):
    u, k, r = held(Calculator(True), starts[name], late[name], finish)
    say('  %-14s u = (%+.6f, %+.6f) c, so w = -u; rate %.6f' % (name, u[0]/C, u[1]/C, k))
    tail[name] = {f: r for f in steps}
  cases[True] = tail

  #the two, clock by clock
  say('')
  say('THE TWO, CLOCK BY CLOCK (step, then half step)')
  say('  %-14s %-26s %31s   %31s   %s' % ('', '', 'the seam in the middle', 'the seam at the tail', 'at the tail, less in the middle'))
  for name in NAMES:
    for f in (steps[:1] if name.startswith('held') else steps):
      a, z = cases[False][name][f][-1], cases[True][name][f][-1]
      a0, z0 = cases[False][name][f][0], cases[True][name][f][0]
      if name.startswith('held'):
        say('  %-14s %-26s %31.10f   %31.10f   %+.2e' % (name, 'rate (not stepped)', (a[1] - a0[1])/(a[0] - a0[0]), (z[1] - z0[1])/(z[0] - z0[0]),
                                                         (z[1] - z0[1])/(z[0] - z0[0]) - (a[1] - a0[1])/(a[0] - a0[0])))
        continue
      what = ('on arrival', 'arrives') if name == 'thrown' else ('at the end', 'ends')
      say('  %-14s %-26s %31.8e   %31.8e   %+.2e of it' % (name, 'own time %s (s)' % what[0], a[1], z[1], z[1]/a[1] - 1))
      say('  %-14s %-26s %31.8e   %31.8e   %+.2e s' % ('', '%s at the global time' % what[1], a[0], z[0], z[0] - a[0]))
      say('  %-14s %-26s %31s   %31s   %.4f km apart' % ('', '%s at (km)' % what[1], '(%.4f, %.4f)' % (a[2]/1e3, a[3]/1e3),
                                                         '(%.4f, %.4f)' % (z[2]/1e3, z[3]/1e3), math.hypot(z[2] - a[2], z[3] - a[3])/1e3))

  #why the falling clock on the left differs: lighter planets, Part 2's model and general relativity. each runs for as
  #much longer on its own clock as follows the same path: times scale as one over the square root of the masses
  scales = (1.0, 0.25, 0.0625)
  owns = {scale: duration/math.sqrt(scale) for scale in scales}
  jobs = [(form, tail, f, scale, owns[scale]) for form in ('model', 'exact') for scale in scales for tail in (False, True) for f in steps]
  with Pool(args.workers) as pool:
    found = dict(pool.map(checkRun, jobs))
  say('')
  say('THE CHECK: the falling clock on the left, with the seam in the middle and at the tail, in Part 2\'s model and in general')
  say('relativity\'s first post-Newtonian metric written exactly in the flow\'s time (studies/seam_smallest.py Resliced), with the')
  say('planets\' masses as above and lighter, each for as long on its own clock as follows the same path (the time over the square')
  say('root of the masses\' scale). it starts in the flow with the seam in the middle, and is carried into the other by the crossing')
  say('rule. where it is then, and how far apart, also as a share of how far it has come (as the crow flies)')
  say('  %-8s %-7s %-10s %14s %24s %24s %11s %10s' % ('form', 'masses', 'step', 'own time (s)', 'ends at, middle (km)', 'ends at, tail (km)',
                                                      'apart (m)', 'share'))
  for form in ('model', 'exact'):
    for scale in scales:
      for f in steps:
        a, z = found[(form, False, f, scale, owns[scale])], found[(form, True, f, scale, owns[scale])]
        if not (isinstance(a, tuple) and isinstance(z, tuple)):
          say('  %-8s x%-6g %-10g %s | %s' % (form, scale, f, a, z))
          continue
        apart = math.hypot(z[1] - a[1], z[2] - a[2])
        say('  %-8s x%-6g %-10g %14.8e %24s %24s %11.1f %10.2e' % (form, scale, f, owns[scale], '(%.4f, %.4f)' % (a[1]/1e3, a[2]/1e3),
                                                                  '(%.4f, %.4f)' % (z[1]/1e3, z[2]/1e3), apart,
                                                                  apart/math.hypot(a[1] + ASIDE, a[2] + BELOW)))

  #the files: each case's clocks, backgrounds and views, in its own folder
  angles = np.linspace(0.0, 2*math.pi, 181)
  circle = SURFACE*np.column_stack([np.cos(angles), np.sin(angles)])
  surfaces = [('the left planet\'s surface', [circle + LEFT]), ('the right planet\'s surface', [circle + RIGHT])]
  notes = lambda what, extra: ['%s, round %s, with %s' % (what, PLANETS, CASES[tail])] + extra
  for tail, folder in folders.items():
    clocks, made = cases[tail], []
    r = clocks['thrown'][args.step]
    extra = (['it moves through its space at %.4f c at the start (rate %.4f) and %.4f c as it reaches the seam (rate %.4f)'
              % (start[1], start[0], before[6]/C, rate(np.array(before[6:8]))),
              'at the seam, at t = %.6e s, its rate jumps to %.6f: on the far side it falls with the space' % (before[0], rate(np.array(after[6:8]))),
              'the two rows at t = %.6e s are the clock just before the seam and just after it' % before[0]] if not tail else
             ['it starts at t = %.6e s, the moment at which it starts with the seam in the middle (the module notes)' % r[0][0],
              'it falls with the right planet\'s space all the way, and crosses no seam'])
    made.append((write(folder, 'thrown', Calculator(tail), r, COLUMNS,
                       notes('a clock thrown from the left planet\'s surface at the escape speed, straight at the right planet',
                             extra + ['it reaches the right planet\'s surface at t = %.6e s, its own clock reading %.6e s' % (r[-1][0], r[-1][1])])),
                 COLOURS['thrown'], 'dashed'))
    for name in ('held left', 'held right'):
      r = clocks[name][args.step]
      k = (r[-1][1] - r[0][1])/(r[-1][0] - r[0][0])
      made.append((write(folder, name, Calculator(tail), r, COLUMNS,
                         notes('a clock held still %.1f km %s of the middle of the gap' % (ASIDE/1e3, name.split()[1]),
                               ['it moves through its space at %.4f c, so it runs at %.6f of the global time\'s rate' % (math.hypot(r[0][6], r[0][7])/C, k)]
                               + (['it starts at t = %.6e s (the module notes)' % r[0][0]] if r[0][0] else []))),
                   COLOURS[name], 'dashed'))
    for name, planet in (('falling left', LEFT), ('falling right', RIGHT)):
      r = clocks[name][args.step]
      within = math.hypot(*(np.array(r[-1][2:4]) - planet))
      moving = math.hypot(r[0][6], r[0][7])
      extra = (['it does not move through its space, so it keeps the global time (rate %.10f)' % (r[-1][1]/r[-1][0])] if moving == 0 else
               ['it starts at t = %.6e s (the module notes), moving through the right planet\'s space at %.4f c' % (r[0][0], moving/C)])
      made.append((write(folder, name, Calculator(tail), r, COLUMNS,
                         notes('a clock falling with the %s planet\'s space%s, from %.1f km %s of the middle of the gap and %.1f km below the line between the planets'
                               % (name.split()[1], ' (with the seam in the middle)' if tail and name == 'falling left' else '', ASIDE/1e3, name.split()[1], BELOW/1e3),
                               extra + ['it ends when its own clock reads %.6e s, as long as the thrown clock takes to cross, at t = %.6e s, %.4f km from its planet\'s centre'
                                        % (r[-1][1], r[-1][0], within/1e3)])),
                   COLOURS[name], 'dashed'))
    base = os.path.basename(folder).split('_')[0]
    for k, (view, bars) in enumerate(((base + '_marks', 'marks'), (base + '_bars', 'proper'))):
      writeViewerFiles(folder, view, made, preferences={'showFlow': True, 'showSeam': True, 'showFieldKey': False, 'showPathLegend': False,
                                                        'unit': 2, 'replayLoop': False, 'replaySpeed': '2', 'showClocks': True,
                                                        'showGlobalClock': True, 'colourByClock': True, 'clockBars': bars},
                       frames=(Drawn() if tail else Calculator()) if k == 0 else None, background=BACKGROUNDS[tail],
                       lines=([TAIL] if tail else []) + surfaces, entry={'arrowV': True, 'arrowW': True})
      #framed on the planets, not fitted to the paths, so that their surfaces are whole and the global time's dial,
      #on the plot's top edge, is clear of the thrown clock
      config = os.path.join(folder, view + '.config.json')
      with open(config) as f:
        doc = json.load(f)
      doc['view'] = {'mode': 'xy', 'range': FRAME}
      with open(config, 'w') as f:
        json.dump(doc, f, indent=2)
    with open(os.path.join(folder, 'summary.log'), 'w') as f:
      f.write('\n'.join(lines) + '\n')
    print('written to', folder)
  return folders


if __name__ == '__main__':
  main()
