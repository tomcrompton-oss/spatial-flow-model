"""the ray tables (engine/eikonal.py, the flow for three or more bodies) against the exact two-body flow: direction
error, and (u.grad)u against g with the engine's own difference widths"""
import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.flow import Body, SpecialFlowCalculator
from engine.constants import *
rng = np.random.default_rng(3)
for name, mk, scale in (('Sun-Earth', lambda: [Body(MS, -AU, 0.0), Body(ME, 0.0, 0.0)], 6e8), ('equal 2e8 apart', lambda: [Body(MS, -1e8, 0.0), Body(MS, 1e8, 0.0)], 3e8)):
  ex = SpecialFlowCalculator(mk(), direction='eikonal-exact'); tb = SpecialFlowCalculator(mk(), direction='eikonal')
  wd, wg = 0.0, {1e-5: [], 1e-3: []}
  for _ in range(200):
    x = ex.bodies[1].pos + scale*(rng.random(2)*2 - 1)
    reg = ex.region(x)
    if tb.region(x) != reg: continue
    a, b = ex.flow(x, reg), tb.flow(x, reg)
    wd = max(wd, abs(a[0]*b[1] - a[1]*b[0])/(a@a))
    for hf in wg:
      h = hf*tb.nearest(x)
      J = np.array([(tb.flow(x+e, reg) - tb.flow(x-e, reg))/(2*h) for e in (np.array([h,0.0]), np.array([0.0,h]))])
      g = tb.gravity(x)
      wg[hf].append(np.linalg.norm(b@J - g)/np.linalg.norm(g))
  print('%-16s tables vs exact: worst direction error %.2e rad; |(u.grad)u - g|/g with h=1e-5 d: median %.1e worst %.1e; h=1e-3 d: median %.1e worst %.1e; crossings %s' % (
    name, wd, np.median(wg[1e-5]), max(wg[1e-5]), np.median(wg[1e-3]), max(wg[1e-3]), [len(c) for c in tb.rayField().crossings]))
