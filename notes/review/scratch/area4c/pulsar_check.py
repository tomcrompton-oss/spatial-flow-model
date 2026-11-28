"""reviewer's check of studies/binary_inspiral.py pulsar(): step sensitivity and choice of comparator"""
import sys, math
sys.path.insert(0, '/Users/tom/code'); sys.path.insert(0, '/Users/tom/code/studies')
import numpy as np
from engine.radiation import EIHBinary
from engine.constants import *
from binary_inspiral import oneOrbit
mp, mc = 1.438*MS, 1.390*MS
P0, e0 = 27906.98, 0.6171340
M = mp + mc
a0 = (G*M*(P0/(2*math.pi))**2)**(1/3)
f = lambda e: (1 + 73/24*e*e + 37/96*e**4)/(1 - e*e)**3.5
pet = lambda P, e, GMs=G*MS: -192*math.pi/(5*C**5)*(P/(2*math.pi))**(-5/3)*f(e)*(GMs)**(5/3)*1.438*1.390/(1.438+1.390)**(1/3)
print('Peters, nominal P,e, repo constants (G*MS=%.6e): %.5e' % (G*MS, pet(P0, e0)))
print('Peters, nominal P,e, IAU GM_sun 1.32712440e20:        %.5e' % pet(P0, e0, 1.32712440018e20))
print('published GR (Weisberg & Huang 2016):                 -2.40263e-12')
for steps in [int(s) for s in sys.argv[1:]] or [50000, 100000]:
  b = EIHBinary(mp, mc, a0, e0)
  dEdt, torque, drain, a, e, P = oneOrbit(b, P0, steps)
  E = -G*mp*mc/(2*a)
  Pdot = -1.5*P/E*dEdt
  Pdot_drain = -1.5*P/E*drain
  print('steps %d: own P %.3f e %.7f a/a0-1 %.3e' % (steps, P, e, a/a0 - 1))
  print('   Pdot(work) %.5e  /Peters(own P,e) %.6f  /Peters(nominal P,e) %.6f  /published %.6f' % (Pdot, Pdot/pet(P, e), Pdot/pet(P0, e0), Pdot/-2.40263e-12))
  print('   Pdot(EIH energy drain) %.5e  /Peters(own) %.6f' % (Pdot_drain, Pdot_drain/pet(P, e)))
  # the nominal Keplerian relation with the work and nominal P
  E0 = -G*mp*mc/(2*a0)
  print('   with nominal a0,P0: %.5e /Peters(nominal) %.6f' % (-1.5*P0/E0*dEdt, -1.5*P0/E0*dEdt/pet(P0, e0)))
