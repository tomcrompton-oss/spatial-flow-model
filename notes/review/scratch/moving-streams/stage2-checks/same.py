"""is Jupiter's branch the same in the 3 AU and the 6 AU turning tables, near the light?"""
import sys, math
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import light_two_rays as lr
from engine.flow import SpecialFlowCalculator, turn
from engine.turning import TurningRayField
from engine.constants import AU
B = lr.bodies('GR, on its orbit')
calc = SpecialFlowCalculator(B, 2, combine='turning'); calc.jacobi = 0.0
f3 = TurningRayField(calc.bodies, calc.omega, 0.0)
f6 = TurningRayField(calc.bodies, calc.omega, 0.0, maxR=6*AU)
worstB, worstS = 0.0, 0.0
for b in (1, 10, 100):
  start = lr.emitter(b*lr.RJ)
  for s in np.linspace(0, 1, 301):
    p = start + (lr.observer() - start)*s
    y = turn(p, -calc.omega*lr.T0)
    d3, d6 = f3.direction(y, 1), f6.direction(y, 1)
    a3, a6 = f3.action(y, 1) - f3.offsets[1], f6.action(y, 1) - f6.offsets[1]
    worstB = max(worstB, abs(math.atan2(d3[0]*d6[1] - d3[1]*d6[0], d3 @ d6)))
    worstS = max(worstS, abs(a3 - a6))
print('rows %d and %d; Jupiter\'s branch along the three rays: directions differ by at most %.2e rad, actions (less offsets) by %.2e m^2/s^2' % (f3.rows, f6.rows, worstB, worstS))
