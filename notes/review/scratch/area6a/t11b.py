import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.radiation import Binary
from engine.constants import *
m1, m2, a, e = 1.4398*MS, 1.3886*MS, 1.9501e9, 0.6171334
M = m1+m2
f = (1 + 73/24*e*e + 37/96*e**4)/(1 - e*e)**3.5
da_p = -64/5*G**3*m1*m2*M/(C**5*a**3)*f
for N, per in ((1, 4000), (2, 4000), (2, 16000), (5, 4000)):
  res = {}
  for reaction in (True, False):
    b = Binary(m1, m2, a, e, reaction=reaction)
    P = 2*math.pi*math.sqrt(a**3/b.GM)
    b.run(N*P, perOrbit=per)
    s = b.states[-1]
    res[reaction] = (b.semiMajorAxis(s), b.energy(s), math.hypot(s[0], s[1]))
  da = (res[True][0]-res[False][0])/(N*P)
  dE = (res[True][1]-res[False][1])/(N*P)
  E = -G*m1*m2/(2*a)
  print(N, per, 'da ratio %.7f   via energy %.7f   end r/rp %.6f' % (da/da_p, (dE/E*(-a))/da_p*(-1) if False else (-(dE/E)*a)/da_p*(-1), res[True][2]/(a*(1-e))))
