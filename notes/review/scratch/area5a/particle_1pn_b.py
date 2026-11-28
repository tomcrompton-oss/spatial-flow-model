"""as particle_1pn.py, separating the two differences between the Part 2 model and PostNewtonian:
 (a) PostNewtonian's cross term psi = -sum GM_a/r_a * sum_b GM_b/r_ab (a mass renormalisation), absent from the page's metric
 (b) the flow's 1PN direction: u = -(1-2Phi/c^2) grad S0 with N = 1 - 3Phi^2/c^4, against the engine's -(1-Phi/2c^2) grad S0, N = 1"""
import sys
sys.path.insert(0, '/Users/tom/code')
import numpy as np
from particle_1pn import *
import particle_1pn as P1

def psi(bodies, x):
  out = 0.0
  for i, b in enumerate(bodies):
    others = sum(o.GM/np.linalg.norm(b.pos - o.pos) for j, o in enumerate(bodies) if j != i)
    out += -b.GM/np.linalg.norm(x - b.pos)*others
  return out

class ExactPsi(P1.Exact):
  def lapseOffset(self, x, t):
    P = potential(self.bodies, x, t)/C**2
    return -3*P*P - psi(self.bodies, x)/C**4

class ModelPsi(FlowSpacetime):
  def lapseOffset(self, x, t):
    return -psi(self.bodies, x)/C**4

def run2(kind, start, direction, speed, dt, reach=6e8):
  calc0 = SpecialFlowCalculator(BODIES(), 2)
  S = ExactPsi(calc0) if kind == 'exact+psi' else ModelPsi(calc0, transverse='flow')
  calc = MetricCalculator(S)
  p = Particle(); p.pos = np.array(start, float)
  n = np.array(direction, float); n /= np.linalg.norm(n)
  if speed is None:
    calc.initLight(p, n)
  else:
    v = speed*n
    u0 = calc0.flow(p.pos, calc0.region(p.pos, 0.0), 0.0)
    calc.initPV(p, v/(1 - (u0 @ v)/C**2))
  pts = [p.pos.copy()]
  while np.linalg.norm(p.pos) < reach and len(pts) < 400000:
    calc.move(p, dt); pts.append(p.pos.copy())
  return np.array(pts)

cases = [('particle 3000 km/s, one side (never crossing)', (-5e7, -3e8), (0, 1), 3e6),
         ('particle 3000 km/s across the middle', (-2e8, 5e7), (1, 0), 3e6),
         ('particle 10000 km/s across near a body', (-3e8, 2e7), (1, 0), 1e7),
         ('light along seam 1000 km beside', (-1e6, -5e8), (0, 1), None),
         ('light at 45 deg', (-5e8/2**.5, -5e8/2**.5 + 5e7), (1, 1), None)]
for i in map(int, sys.argv[2:] or ['0']):
  label, start, d, speed = cases[i]
  for dt0 in [float(s) for s in sys.argv[1].split(',')]:
    dt = dt0 if speed is None else dt0*C/speed
    gr, _ = run('GR', start, d, speed, dt)
    out = ['model %.4g' % dist(run('model', start, d, speed, dt)[0], gr)]
    for kind in ('model+psi', 'exact+psi'):
      out.append('%s %.4g' % (kind, dist(run2(kind, start, d, speed, dt), gr)))
    print(label, '| dt %.3g s | distance from GR (m):' % dt, ' | '.join(out), flush=True)
