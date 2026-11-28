"""noise of the force (finite differences of the exact two-centre flow) at the Moon's distance from the Earth,
Sun-Earth at rest: force at 41 points 1 km apart; scatter about a cubic fit"""
import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.flow import Body, SpecialFlowCalculator
from engine.metric import FlowSpacetime
from engine.constants import *
for origin in ('earth at 0', 'sun at 0'):
  bodies = [Body(MS, -AU, 0.0), Body(ME, 0.0, 0.0)] if origin == 'earth at 0' else [Body(MS, 0.0, 0.0), Body(ME, AU, 0.0)]
  calc = SpecialFlowCalculator(bodies)
  S = FlowSpacetime(calc, transverse='flow')
  e = bodies[1].pos
  ang = 2.0
  base = e + 3.844e8*np.array([math.cos(ang), math.sin(ang)])
  v = np.array([-math.sin(ang), math.cos(ang)])*1022.0
  u = calc.flow(base, 1)
  q = v - u
  s = np.arange(-20, 21)*1000.0
  for name, F in (('flow.flowForce', lambda x: calc.flowForce(x, 0.0, q, 1)),
                  ('metric.force o4', lambda x: S.force(x, q, 0.0, False, 1, calc.nearest(x))),
                  ('metric.wideForce', lambda x: S.force(x, q, 0.0, False, 1, calc.nearest(x), wide=True))):
    f = np.array([F(base + si*np.array([0.6, 0.8])) for si in s])
    res = []
    for k in range(2):
      c = np.polyfit(s/1e4, f[:, k], 3)
      res.append(np.std(f[:, k] - np.polyval(c, s/1e4)))
    print('%-11s %-17s |F| %.4e m/s^2, scatter %.2e %.2e m/s^2 (%.1e of |F|; GR part of the Moon acc ~1e-11..1e-10 m/s^2)' % (origin, name, np.linalg.norm(f[20]), res[0], res[1], max(res)/np.linalg.norm(f[20])))
