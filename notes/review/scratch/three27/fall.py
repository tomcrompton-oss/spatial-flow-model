"""
the review's finding 7: Multiple Bodies' fall from rest 3 AU out ends 0.83 AU from Newton's path, and the page puts
that down to relativity. the test: the same start run five ways, and how far apart they are before, at and after the
close pass of a hole -
  the flow model (studies/three_bodies.py's, flat space) at the study's step and at half of it
  general relativity's first post-Newtonian metric for the three bodies (engine/metric.py PostNewtonian) at both steps
  Newton's gravity (RK4)
run: python3 notes/review/scratch/three27/fall.py
"""
import os, sys, math
from multiprocessing import Pool
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, 'studies'))
import numpy as np
from engine.flow import Particle, SpecialFlowCalculator
from engine.metric import MetricCalculator, PostNewtonian
from engine.integrate import rk4Gravity
from engine.constants import *
import three_bodies as tb

START = np.array([0.02*AU, -3*AU])
LIMIT = 3*tb.YEAR
TIMES = np.linspace(0, LIMIT, 3001)

def job(arg):
  kind, step = arg
  flow = SpecialFlowCalculator(tb.BODIES, 2, 'eikonal'); flow.warn = lambda m: None
  rows, closest = [], (1e99, 0.0, 0)
  if kind == 'newton':
    pos, v, t = START.copy(), np.zeros(2), 0.0
    while t < LIMIT*(1 - 1e-12):
      rows.append((t, *pos))
      d = min(np.linalg.norm(pos - b.pos) for b in tb.BODIES)
      if d < closest[0]: closest = (d, t)
      speed = max(np.linalg.norm(v), np.linalg.norm(flow.flow(pos)))
      dt = min(step*flow.nearest(pos)/speed, LIMIT - t)
      pos, v = rk4Gravity(flow, pos, v, dt); t += dt
    rows.append((t, *pos))
  else:
    calc = flow if kind == 'flow' else MetricCalculator(PostNewtonian(tb.BODIES))
    p = Particle(); p.pos = START.copy()
    calc.initPV(p, np.zeros(2))
    while p.t < LIMIT*(1 - 1e-12):
      rows.append((p.t, *p.pos))
      d = min(np.linalg.norm(p.pos - b.pos) for b in tb.BODIES)
      if d < closest[0]: closest = (d, p.t)
      if d < 2*tb.RS or not np.all(np.isfinite(p.pos)): break
      speed = max(np.linalg.norm(p.v), np.linalg.norm(flow.flow(p.pos)))
      dt = min(flow.stepSize(p, step) if kind == 'flow' else step*flow.nearest(p.pos)/speed, LIMIT - p.t)
      calc.move(p, dt)
    rows.append((p.t, *p.pos))
  r = np.array(rows)
  return arg, np.column_stack([np.interp(TIMES, r[:, 0], r[:, k]) for k in (1, 2)]), closest, len(rows)

if __name__ == '__main__':
  jobs = [('flow', 1e-3), ('flow', 5e-4), ('pn', 1e-3), ('pn', 5e-4), ('newton', 1e-3), ('newton', 5e-4)]
  with Pool(6) as pool:
    out = {a: (path, c, n) for a, path, c, n in pool.map(job, jobs)}
  for a in jobs:
    path, c, n = out[a]
    print('%-6s step %.0e: %d steps, closest to a hole %.1f km at %.5f yr, ends (%.5f, %.5f) AU'
          % (*a, n, c[0]/1e3, c[1]/tb.YEAR, *(path[-1]/AU)), flush=True)
  tc = out[('newton', 5e-4)][1][1]
  print('how far apart (km), at times before and after the close pass at %.4f yr' % (tc/tb.YEAR))
  pairs = [(('flow', 1e-3), ('flow', 5e-4)), (('pn', 1e-3), ('pn', 5e-4)), (('newton', 1e-3), ('newton', 5e-4)),
           (('flow', 5e-4), ('newton', 5e-4)), (('pn', 5e-4), ('newton', 5e-4)), (('flow', 5e-4), ('pn', 5e-4))]
  print('%10s' % 'yr' + ''.join('%22s' % ('%s %.0e-%s %.0e' % (a[0][:2], a[1], b[0][:2], b[1])) for a, b in pairs))
  for frac in (0.5, 0.9, 0.99, 0.999, 1.001, 1.01, 1.1, 1.3):
    k = min(int(np.searchsorted(TIMES, frac*tc)), len(TIMES) - 1)
    print('%10.4f' % (TIMES[k]/tb.YEAR) + ''.join('%22.4g' % (np.linalg.norm(out[a][0][k] - out[b][0][k])/1e3) for a, b in pairs))
  k = len(TIMES) - 1
  print('%10s' % 'end' + ''.join('%22.4g' % (np.linalg.norm(out[a][0][k] - out[b][0][k])/1e3) for a, b in pairs))
