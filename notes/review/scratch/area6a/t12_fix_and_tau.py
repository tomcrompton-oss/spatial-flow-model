"""(a) a corrected MetricCalculator.crossSeam (kinetic energy without the rest energy; absolute tolerance from the
kinetic scale) tried as a subclass; (b) proper time on a circular orbit against sqrt(1 - 3GM/rc^2)"""
import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.metric import MetricCalculator, FlowSpacetime
from engine.constants import *

class Fixed(MetricCalculator):
  def crossSeam(self, p, before):
    after = self.region(p.pos, p.t)
    if after == before:
      return
    p.region = after
    S = self.spacetime
    jump = S.flow(p.pos, p.t, before) - S.flow(p.pos, p.t, after)
    if not jump.any():
      return
    n = S.seamNormal(p.pos, p.t) if hasattr(S, 'seamNormal') else jump/np.linalg.norm(jump)
    moving = S.seamVelocity(p.pos, p.t) if getattr(S, 'timedSeams', False) else self.seamVelocity(p.pos)
    keepH = lambda q, side: S.energy(p.pos, q, p.t, p.light, side) - moving @ q     #no rest energy in it
    target = keepH(p.q, before)
    along, x = p.q - (p.q @ n)*n, p.q @ n
    for _ in range(30):
      q = along + x*n
      miss = keepH(q, after) - target
      slope = (S.velocity(p.pos, q, p.t, p.light, after) - moving) @ n
      dx = miss/slope
      x -= dx
      if abs(dx) <= 1e-15*max(abs(x), np.linalg.norm(along)):
        break
    p.q = along + x*n
    self.keep(p)

bod = lambda: [Body(MS, -AU, 0.0), Body(ME, 0.0, 0.0)]
for cls in (MetricCalculator, Fixed):
  for v in ((1000.0, 30.0), (30000.0, 100.0)):
    calc = cls(FlowSpacetime(SpecialFlowCalculator(bod()), transverse='flow'))
    S = calc.spacetime
    p = Particle(); p.pos = np.array([-2.7e8, 5e7]); calc.initPV(p, np.array(v))
    r0 = calc.sideOf(p); dt = 2e5/np.hypot(*v)
    for _ in range(400):
      E0 = S.energy(p.pos, p.q, p.t, False, p.region); v0 = p.v.copy()
      calc.move(p, dt)
      if p.region != r0:
        print('%-16s v=%-17s crossing step: dE %.3e J/kg, dv %s' % (cls.__name__, v, S.energy(p.pos, p.q, p.t, False, p.region) - E0, p.v - v0)); break
  # light, to see the fix does not hurt it
  calc = cls(FlowSpacetime(SpecialFlowCalculator(bod()), transverse='flow'))
  p = Particle(); p.pos = np.array([-2.7e8, 5e7]); calc.initLight(p, np.array([1.0, 0.0]))
  r0 = calc.sideOf(p)
  for _ in range(400):
    d0 = p.v/np.linalg.norm(p.v); calc.move(p, 2e5/C)
    if p.region != r0:
      d1 = p.v/np.linalg.norm(p.v)
      print('%-16s light: turn across the crossing step %.6e rad' % (cls.__name__, d0[0]*d1[1]-d0[1]*d1[0])); break

# (b) proper time
r = 20*2*G*MS/C**2
for name, calc in (('flow momentum', SpecialFlowCalculator([Body(MS)])), ('metric o4', MetricCalculator(FlowSpacetime(SpecialFlowCalculator([Body(MS)])), order=4))):
  # circular orbit: coordinate angular velocity^2 = GM/r^3 (Schwarzschild t and GP t agree on circles)
  p = Particle(); p.pos = np.array([r, 0.0]); calc.initPV(p, np.array([0.0, math.sqrt(G*MS/r)]))
  T = 2*math.pi*math.sqrt(r**3/(G*MS)); n = 4000
  for _ in range(n): calc.move(p, T/n)
  print('%-14s circular orbit at 20 rs: r drift %.2e, tau/t %.12f  exact sqrt(1-3GM/rc^2) %.12f' % (name, math.hypot(*p.pos)/r - 1, p.pt/p.t, math.sqrt(1 - 3*G*MS/(r*C*C))))
