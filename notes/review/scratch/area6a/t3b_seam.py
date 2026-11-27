"""isolate crossSeam: wrap it and compare the energy (computed without the rest energy) at the same place just before
and just after the call, on each side's own flow"""
import sys, time, copy, numpy as np
sys.path.insert(0,'.')
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.metric import MetricCalculator, FlowSpacetime
from engine.constants import *
bod=lambda:[Body(MS, -AU, 0.0), Body(ME, 0.0, 0.0)]
def wrap(calc):
  orig = calc.crossSeam
  rec = []
  def cs(p, before):
    after = calc.region(p.pos, p.t)
    if after == before:
      return orig(p, before)
    E0 = calc.conserved(p)['E'] if not getattr(p, 'light', False) else None
    if isinstance(calc, MetricCalculator):
      S = calc.spacetime
      E0 = S.energy(p.pos, p.q, p.t, p.light, before); q0 = p.q.copy()
    v0 = p.v.copy()
    orig(p, before)
    if isinstance(calc, MetricCalculator):
      E1 = S.energy(p.pos, p.q, p.t, p.light, after)
    else:
      E1 = calc.conserved(p)['E']
    rec.append((E0, E1, v0, p.v.copy()))
  calc.crossSeam = cs
  return rec
for v in ((1000.0, 30.0), (30000.0, 100.0), (100.0, 3.0)):
  for name, mk in (('flow', lambda: SpecialFlowCalculator(bod())),
                   ('metric flat', lambda: MetricCalculator(FlowSpacetime(SpecialFlowCalculator(bod())))),
                   ('metric curved', lambda: MetricCalculator(FlowSpacetime(SpecialFlowCalculator(bod()), transverse='flow')))):
    calc = mk(); rec = wrap(calc)
    p=Particle(); p.pos=np.array([-2.7e8,5e7]); calc.initPV(p,np.array(v))
    t=time.time(); n=0
    dt = 2e5/np.hypot(*v)
    while not rec and n<400 and time.time()-t<25:
      calc.move(p,dt); n+=1
    if rec:
      E0,E1,v0,v1 = rec[0]
      print('%-13s v=%-16s E before %.9e after %.9e  dE %.3e J/kg  -> dv ~ dE/|v| = %.2e m/s ; actual v change across seam %s' % (name, v, E0, E1, E1-E0, abs(E1-E0)/np.hypot(*v1), v1-v0))
    else:
      print(name, v, 'no crossing', n, p.pos)
