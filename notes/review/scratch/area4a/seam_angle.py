import sys, math
sys.path.insert(0, '/Users/tom/code')
import numpy as np
from engine.flow import Body, SpecialFlowCalculator
from engine.constants import *
calc = SpecialFlowCalculator([Body(MS, -AU, 0.0), Body(ME)], 2)
DM = 3.844e8
prev = None; best = (0, None)
for d10 in range(0, 1801, 5):
  D = math.radians(d10/10)
  pos = DM*np.array([-math.cos(D), math.sin(D)])
  u = np.array(calc.flow(pos), dtype=float)
  ang = math.degrees(math.atan2(u[1], u[0]))
  if prev is not None and abs(ang - prev) > best[0]: best = (abs(ang - prev), d10/10, prev, ang)
  prev = ang
print('largest change in the flow direction between half-degree steps round the Moon\'s orbit:', best)
prevx = None
for x in np.linspace(-4.0e8, -2.0e8, 4001):
  u = np.array(calc.flow(np.array([x, 1.0])), dtype=float)
  if prevx is not None and u[0]*prevx < 0: print('seam on the line at %.0f km from the Earth' % (-x/1e3))
  prevx = u[0]
