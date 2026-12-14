"""
a white body beside a black body, moving: light across the seam between them while the two go round their centre of
mass, through general relativity's first post-Newtonian metric written in each region's own free-fall time (engine/
carried.py FreeFallPN, with a white body's river flowing out), against the same metric in harmonic time (engine/
metric.py PostNewtonian). stage 3 of notes/moving-streams-design.md

at rest, the flow's times can't agree on the seam between a white body and a black one, and light came out right only
with the static time carried across the seam (docs/seams/white-and-black.md, studies/white_black_pair.py). moving
bodies have no static time, so One Time or Many argued that the crossing would then fail. the crossing by one clock
carries harmonic time instead, the time every region shares: the event and the momentum p_mu are kept, and only their
description changes (engine/metric.py crossClock)

the pairs: a white body (left) and a black one; and two black bodies, the control, where the jump in time at the seam
comes from the bodies' motion alone. each body is a solar mass, the two 200,000 km apart (as in studies/
white_black_pair.py), going round their centre of mass on Newton's circle (576 km/s each, a turn in 18 minutes)

the crossings: 'one clock' (crossClock), and 'own times' (each region keeping its own time across the seam:
MetricCalculator.crossSeam's rule, which carried flows have used until now)

the rays, light from an event at harmonic time 0 (in a region's own time, T = -phi/c^2 there: CarriedSpacetime.clock)
going a given way through the coordinates, which is the same ray in any slicing of time:
  L1  across the middle, 30,000 km off the line, from the left body's side to the right's
  L2  across, 300,000 km off the line
  L3  at 45 degrees to the seam
  L6  across the middle the other way, 30,000 km off the line
each is followed until it is 1.1 x 10^9 m along its first direction. there the model's place across that direction and
the angle of its velocity are compared with GR's (the same in any slicing: only the time is changed), and so is its
harmonic time, T + phi/c^2, with GR's t. GR's metric in a region's free-fall time is GR only to the carried flow's
Newtonian error, which is largest at the seam (the tide there is as large as the body's own pull), so 'one clock' is
expected near GR, not on it, and the control shows how near. the time T + phi/c^2 also leaves out each region's clock
drifting against harmonic time at its body's rate, (GM/D + V^2/2)/c^2 (FreeFallPN's lapse has Bernoulli's number in
it), about 34 us over a ray: the same in both regions, so it plays no part in the crossing

run: python3 studies/white_black_moving.py     (about ten minutes on 8 processes; prints, and writes logs/
     whiteBlackMoving/whiteBlackMoving_<datetime>/summary.log. it draws no paths, so it has no backgrounds)
settings (environment variables, or KEY=value arguments):
  WBM_FRACTION  the coarser step, as a share of the distance to the nearest body (0.002); the finer is half of it
  WBM_WORKERS   processes (8)
"""
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
from engine.flow import Body, Particle
from engine.metric import MetricCalculator, PostNewtonian
from engine.carried import FreeFallPN
from engine.logger import LOG_DIR
from engine.constants import G, MS, C

D = 2e8                     #m between the bodies
HALF = 5e8                  #the rays start about this far out
LENGTH = 2.2*HALF           #and are followed this far along their first direction
W = math.sqrt(G*2*MS/D**3)  #Newton's circle

PAIRS = {'white and black': (False, True), 'two black': (True, True)}   #name: (left body black?, right body black?)
RAYS = [   #(name, label, start, direction)
  ('L1', 'across the middle, 30,000 km off the line', (-HALF, 3e7), (1, 0)),
  ('L2', 'across, 300,000 km off the line', (-HALF, 3e8), (1, 0)),
  ('L3', 'at 45 degrees to the seam', (-HALF/math.sqrt(2), -HALF/math.sqrt(2) + 5e7), (1, 1)),
  ('L6', 'across the middle the other way, 30,000 km off the line', (HALF, 3e7), (-1, 0)),
]
CROSSINGS = ('one clock', 'own times')


def setting(key, default):
  for arg in sys.argv[1:]:
    if arg.startswith(key + '='):
      return arg.split('=', 1)[1]
  return os.environ.get(key, default)


FRACTION = float(setting('WBM_FRACTION', '0.002'))
WORKERS = int(setting('WBM_WORKERS', '8'))


def bodies(pair):
  left, right = PAIRS[pair]
  return [Body(MS, -D/2, 0.0, black=left, circling=W), Body(MS, D/2, 0.0, black=right, circling=W)]


def spacetime(pair, crossing):
  if crossing == 'GR':
    return PostNewtonian(bodies(pair))
  return FreeFallPN(bodies(pair), lapse=True, commonClock=(crossing == 'one clock'))


def regionTime(S, x, t):
  """the event at harmonic time t, at x: its region, and its time there, T = t - phi/c^2 (phi at T: two rounds)"""
  k = S.region(x, t)
  T = t
  for _ in range(2):
    T = t - S.clock(x, T, k)[0]/C**2
  return k, T


def trace(job):
  """one ray: where it ends across its first direction (m), the angle of its velocity there (rad), and its harmonic
  time there (s)"""
  pair, crossing, ray, fraction = job
  name, label, start, direction = next(r for r in RAYS if r[0] == ray)
  S = spacetime(pair, crossing)
  calc = MetricCalculator(S)
  n = np.array(direction, float)/math.hypot(*direction)
  side = np.array([-n[1], n[0]])
  p = Particle()
  p.pos = np.array(start, float)
  if crossing != 'GR':
    p.region, p.t = regionTime(S, p.pos, 0.0)
  calc.initLight(p, n)
  crossings = 0
  while True:
    before = (p.pos.copy(), p.t, p.v.copy(), calc.sideOf(p))
    calc.move(p, calc.stepSize(p, fraction, 0.01))
    crossings += calc.sideOf(p) != before[3]
    along = (p.pos - np.array(start)) @ n
    if along >= LENGTH:
      s = (LENGTH - (before[0] - np.array(start)) @ n)/(along - (before[0] - np.array(start)) @ n)
      x = before[0] + s*(p.pos - before[0])
      T = before[1] + s*(p.t - before[1])
      v = before[2] + s*(p.v - before[2])
      t = T if crossing == 'GR' else T + S.clock(x, T, calc.sideOf(p))[0]/C**2
      return job, (x @ side, math.atan2(v @ side, v @ n), t, crossings)


def main():
  folder = os.path.join(LOG_DIR, 'whiteBlackMoving', 'whiteBlackMoving_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  steps = (FRACTION, FRACTION/2)
  jobs = [(pair, crossing, ray[0], f) for f in steps for pair in PAIRS for crossing in CROSSINGS + ('GR',)
          for ray in RAYS]
  with Pool(WORKERS) as pool:
    got = dict(pool.map(trace, jobs))
  lines = ['a white body beside a black one, and two black bodies, each a solar mass, %.0f km apart, going round their'
           ' centre of mass at %.0f km/s each: light across the seam, through GR\'s first post-Newtonian metric in each'
           ' region\'s free-fall time (engine/carried.py FreeFallPN) against the same metric in harmonic time; each ray'
           ' followed %.2g m along its first direction, from harmonic time 0; "one clock": the seam crossed keeping'
           ' the event and the momentum p_mu (engine/metric.py crossClock); "own times": each region keeping its own'
           ' time across it; rays stepped by the midpoint rule, each step %.4g and %.4g of the distance to the'
           ' nearest body (and at most 0.01 s)' % (D/1e3, W*D/2/1e3, LENGTH, *steps)]
  for pair in PAIRS:
    lines.append('%s:' % pair)
    for ray in RAYS:
      lines.append('  %s, %s:' % (ray[0], ray[1]))
      for crossing in CROSSINGS:
        cells = []
        for f in steps:
          off, angle, t, crossed = got[(pair, crossing, ray[0], f)]
          gOff, gAngle, gt, _ = got[(pair, 'GR', ray[0], f)]
          cells.append('%9.3f m  %+.3e rad  %+.3e s' % (off - gOff, angle - gAngle, t - gt))
        lines.append('    %-10s across, angle and time off GR: %s (step %.4g)   %s (step %.4g); seam crossed %d times'
                     % (crossing, cells[0], steps[0], cells[1], steps[1], crossed))
  print('\n'.join(lines), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
