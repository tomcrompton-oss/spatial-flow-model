"""engine/radiation.py Binary: orbit-averaged da/dt and de/dt with the Burke-Thorne reaction against Peters (1964)"""
import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.radiation import Binary, quadrupole_derivatives
from engine.constants import *
for m1, m2, a, e, per in ((1.4398*MS, 1.3886*MS, 1.9501e9, 0.6171334, 4000), (1.4*MS, 1.4*MS, 1e7, 0.0, 2000), (10*MS, 1*MS, 1e8, 0.3, 4000)):
  res = {}
  for reaction in (True, False):
    b = Binary(m1, m2, a, e, reaction=reaction)
    P = 2*math.pi*math.sqrt(a**3/b.GM)
    N = 3
    b.run(N*P, perOrbit=per)
    s = b.states[-1]
    res[reaction] = (b.semiMajorAxis(s), b.eccentricity(s), b.energy(s))
  da = (res[True][0] - res[False][0])/(N*P)
  de = (res[True][1] - res[False][1])/(N*P)
  M = m1 + m2
  f = (1 + 73/24*e*e + 37/96*e**4)/(1 - e*e)**3.5
  da_p = -64/5*G**3*m1*m2*M/(C**5*a**3)*f
  de_p = -304/15*e*G**3*m1*m2*M/(C**5*a**4*(1-e*e)**2.5)*(1 + 121/304*e*e)
  Pdot = 1.5*da/a*P
  print('a=%.3g e=%.3f: da/dt %.6e  Peters %.6e  ratio %.7f ; de/dt %.4e Peters %.4e ; Pdot %.5e ; step control (no reaction) a drift %.2e /orbit rel' % (
    a, e, da, da_p, da/da_p, de, de_p, Pdot, (res[False][0]-a)/a/N))
# luminosity vs Peters at circular
b = Binary(1.4*MS, 1.4*MS, 1e7, 0.0, reaction=False)
L = b.luminosity(0.0); Lp = 32/5*G**4*(1.4*MS)**2*(1.4*MS)**2*(2.8*MS)/(C**5*1e7**5)
print('circular luminosity / Peters', L/Lp)
