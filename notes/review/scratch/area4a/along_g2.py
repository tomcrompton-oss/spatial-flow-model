import sys, os, math
sys.path.insert(0, '/Users/tom/code'); sys.path.insert(0, '/Users/tom/code/studies')
import numpy as np
from engine.flow import Body, SpecialFlowCalculator, NewtonianCalculator
from engine.constants import *
bodies = [Body(MS, -AU, 0.0), Body(ME)]
newt = NewtonianCalculator(bodies)
for name, calc in (('along g', SpecialFlowCalculator(bodies, 2, direction='g')), ('vectors', SpecialFlowCalculator(bodies, 2, combine='vectors')), ('potential', SpecialFlowCalculator(bodies, 2))):
  out = []
  for deg in range(0, 360, 45):
    a = math.radians(deg)
    pos = REARTH*np.array([-math.cos(a), math.sin(a)])
    h = 10.0
    u = np.array(calc.flow(pos), dtype=float)
    J = np.zeros((2, 2))
    for j in range(2):
      e = np.zeros(2); e[j] = h
      J[:, j] = (np.array(calc.flow(pos + e), dtype=float) - np.array(calc.flow(pos - e), dtype=float))/(2*h)
    conv = J @ u
    out.append(np.linalg.norm(conv - newt.gravity(pos)))
  print(name, ' '.join('%.3g' % o for o in out))
