"""seam crossing: energy kept across a seam by flow.crossSeam and MetricCalculator.crossSeam, for a slow particle and
light, two bodies at rest (exact two-centre flow)"""
import sys, math, copy, numpy as np
sys.path.insert(0, '.')
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.metric import MetricCalculator, FlowSpacetime
from engine.constants import *

def bodies():
  return [Body(MS, -AU, 0.0), Body(ME, 0.0, 0.0)]

def cross(calc, v, light=False, start=(-4.0e8, 5.0e7), dt=20.0, nmax=3000):
  p = Particle(); p.pos = np.array(start)
  if light: calc.initPW(p, np.array(v))
  else: calc.initPV(p, np.array(v))
  r0 = calc.sideOf(p)
  hist = []
  for i in range(nmax):
    before = (p.region, calc.conserved(p).get('E'), p.pos.copy(), p.v.copy())
    calc.move(p, dt)
    after = (p.region, calc.conserved(p).get('E'), p.pos.copy(), p.v.copy())
    hist.append((before, after))
    if p.region != r0:
      return hist, p
  return hist, p

for name, mk in (('flow', lambda: SpecialFlowCalculator(bodies())),
                 ('metric flat', lambda: MetricCalculator(FlowSpacetime(SpecialFlowCalculator(bodies())))),
                 ('metric curved', lambda: MetricCalculator(FlowSpacetime(SpecialFlowCalculator(bodies()), transverse='flow')))):
  for v in ((1000.0, 30.0), (30000.0, 100.0), (300.0, 1.0)):
    calc = mk()
    # start in the Sun's region just outside the Earth's, moving toward Earth (+x)
    hist, p = cross(calc, v, dt=1e6/np.hypot(*v))
    Es = [h[0][1] for h in hist] + [hist[-1][1][1]]
    # typical per-step change before crossing vs change on the crossing step
    steps = np.diff(Es)
    typical = np.median(np.abs(steps[:-1])) if len(steps) > 1 else float('nan')
    print('%-13s v=%-18s steps %5d crossed at x=%.4e: dE typical step %.3e, crossing step %.3e J/kg  (E=%.6e, v^2/2=%.3e)' % (
      name, v, len(hist), p.pos[0], typical, steps[-1], Es[-1], 0.5*np.hypot(*v)**2))
