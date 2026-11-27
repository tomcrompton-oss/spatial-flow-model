"""adaptive steps (Calculator.stepSize): order of convergence in the step fraction, and Richardson extrapolation,
for light's bending at the Sun and at 30 rs, and an eccentric orbit's precession-size position error"""
import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.metric import MetricCalculator, FlowSpacetime, IsotropicSchwarzschild
from engine import exact
from engine.constants import *
rs = exact.schwarzschildRadius(MS)
def bend(calc, b0, fraction, dtMax, far=10*AU):
  p = Particle(); p.pos = np.array([-far, b0])
  calc.initPW(p, np.array([float(C), 0.0]))
  b = exact.impactParameter(p.pos, p.w, p.u) if not isinstance(calc, MetricCalculator) else abs(calc.conserved(p)['b'])
  c0 = calc.conserved(p)['b']; n = 0
  while p.pos[0] < far:
    calc.move(p, calc.stepSize(p, fraction, dtMax)); n += 1
  # direction relative to space far away (w); the residual flow direction changes are tiny at 10 AU
  ang = math.atan2(-p.w[1], p.w[0])
  return ang, b, n, (calc.conserved(p)['b'] - c0)/c0
for label, b0, far, dtMax in (('Sun limb', 7e8, 10*AU, 1000.0), ('30 rs', 30*rs, 1e4*rs, None)):
  for cname, mk in (('flow', lambda: SpecialFlowCalculator([Body(MS)])),):
    prev = None; vals = []
    for f in (0.04, 0.02, 0.01, 0.005):
      ang, b, n, db = bend(mk(), b0, f, dtMax, far)
      ex = exact.grDeflectionExact(b)
      err = ang/ex - 1
      vals.append(ang)
      print('%-9s %-5s fraction %.3f steps %6d  bend/exact - 1 = %+.3e  ratio to previous %s   drift of b %.1e' % (label, cname, f, n, err, '%.2f' % (prev/err) if prev else '-', db))
      prev = err
    rich = (4*vals[-1] - vals[-2])/3
    print('     Richardson from the last two: %+.3e ; from infinity-to-infinity exact (finite start: expect ~ -b/far terms)' % (rich/ex - 1))
