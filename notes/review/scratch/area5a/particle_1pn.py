"""Reviewer check (area 5a): is the Part 2 curved-space model (FlowSpacetime transverse='flow') first-post-Newtonian GR
for a MASSIVE particle round two bodies at rest?  Compare with PostNewtonian (harmonic), and with my own exact
re-slicing of the static 1PN metric by T = t + S0/c^2 (|grad S0|^2 = 2 Phi):
   N = 1 - 3 Phi^2/c^4,  u^i = -(1 - 2 Phi/c^2) dS0,  gamma = (1+2Phi/c^2) delta - (1-2Phi/c^2) dS0 dS0/c^2
Paths' shapes in space must agree with GR's (same spatial coordinates)."""
import sys, math, os
sys.path.insert(0, '/Users/tom/code'); sys.path.insert(0, '/Users/tom/code/studies')
import numpy as np
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.metric import MetricCalculator, FlowSpacetime, PostNewtonian, potential
from engine.constants import MS, C

D = 2e8
BODIES = lambda: [Body(MS, -D/2, 0.0), Body(MS, D/2, 0.0)]

class Exact(FlowSpacetime):
  """static 1PN GR re-sliced exactly by the leading-order S0"""
  def __init__(self, calc):
    super().__init__(calc, transverse='flow', slower=False)
  def lapseOffset(self, x, t):
    P = potential(self.bodies, x, t)/C**2
    return -3*P*P
  def flow(self, x, t, region=None):
    u0 = self.calc.flow(x, region, t)
    return u0*(1 - 2*potential(self.bodies, x, t)/C**2)
  def space(self, x, t, region=None):
    u0 = self.calc.flow(x, self.calc.region(x, t) if region is None else region, t)
    P = potential(self.bodies, x, t)/C**2
    return 2*P*np.eye(2) - (1 - 2*P)*np.outer(u0, u0)/C**2

def run(kind, start, direction, speed, dt, reach=6e8):
  if kind == 'GR':
    S = PostNewtonian(BODIES())
  else:
    calc0 = SpecialFlowCalculator(BODIES(), 2)
    S = {'model': lambda: FlowSpacetime(calc0, transverse='flow'),
         'model-notslowed': lambda: FlowSpacetime(calc0, transverse='flow', slower=False),
         'flat': lambda: FlowSpacetime(calc0),
         'exact': lambda: Exact(calc0)}[kind]()
  calc = MetricCalculator(S)
  p = Particle(); p.pos = np.array(start, float)
  n = np.array(direction, float); n /= np.linalg.norm(n)
  if speed is None:
    calc.initLight(p, n)
  else:
    v = speed*n
    if kind != 'GR':
      u0 = calc0.flow(p.pos, calc0.region(p.pos, 0.0), 0.0)    # -grad S0, exactly
      v = v/(1 - (u0 @ v)/C**2)                                 # dT/dt = 1 + grad S0 . v_t / c^2
    calc.initPV(p, v)
  pts = [p.pos.copy()]
  crossings = 0; before = calc.sideOf(p)
  while np.linalg.norm(p.pos) < reach and len(pts) < 400000:
    calc.move(p, dt); pts.append(p.pos.copy())
    r = getattr(p, 'region', None)
    if r is not None and r != before:
      crossings += 1; before = r
  return np.array(pts), crossings

def dist(mp, gp):
  worst = 0.0
  for x in mp[::5]:
    k = int(np.argmin(np.sum((gp - x)**2, axis=1)))
    if k == 0 or k == len(gp) - 1: continue
    a, b = k - 1, k + 1
    seg = gp[b] - gp[a]
    t = np.clip((x - gp[a]) @ seg/(seg @ seg), 0, 1)
    worst = max(worst, float(np.linalg.norm(x - (gp[a] + t*seg))))
  return worst

if __name__ == '__main__':
  cases = [('particle 3000 km/s, one side (never crossing)', (-5e7, -3e8), (0, 1), 3e6),
           ('particle 3000 km/s across the middle', (-2e8, 5e7), (1, 0), 3e6),
           ('light along seam 1000 km beside', (-1e6, -5e8), (0, 1), None)]
  which = sys.argv[1:] or ['0']
  for i in map(int, which):
    label, start, d, speed = cases[i]
    for dt0 in (2e-3, 1e-3):
      dt = dt0 if speed is None else dt0*C/speed
      gr, _ = run('GR', start, d, speed, dt)
      out = []
      for kind in ('model', 'exact', 'flat'):
        pts, nc = run(kind, start, d, speed, dt)
        out.append('%s %.4g m (%d crossings)' % (kind, dist(pts, gr), nc))
      print(label, '| dt %.3g s |' % dt, ' | '.join(out), flush=True)
