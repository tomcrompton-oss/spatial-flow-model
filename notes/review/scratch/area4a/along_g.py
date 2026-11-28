import sys, os, math
sys.path.insert(0, '/Users/tom/code'); sys.path.insert(0, '/Users/tom/code/studies')
import numpy as np
from engine.flow import Body, SpecialFlowCalculator
from engine.constants import *
import multi_body_rules as m
bodies = [Body(MS, -AU, 0.0), Body(ME)]
for name, calc in (('along g', SpecialFlowCalculator(bodies, 2, direction='g')), ('vectors', SpecialFlowCalculator(bodies, 2, combine='vectors')), ('potential', SpecialFlowCalculator(bodies, 2))):
  out = []
  for deg in range(0, 360, 45):
    a = math.radians(deg)
    pos = REARTH*np.array([-math.cos(a), math.sin(a)])
    acc = m.released(calc, pos)
    out.append(np.linalg.norm(acc - m.newton(bodies, pos)))
  print(name, ' '.join('%.3g' % o for o in out))
