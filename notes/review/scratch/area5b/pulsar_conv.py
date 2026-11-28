"""reviewer: Hulse-Taylor number against steps per orbit, and what the comparator is"""
import sys, math
sys.path.insert(0, '/Users/tom/code')
import numpy as np
from engine.radiation import EIHBinary, Binary
from engine.constants import *
from studies.binary_inspiral import oneOrbit
mp, mc = 1.438*MS, 1.390*MS
P0, e0 = 27906.98, 0.6171340
M = mp + mc
print('G*MS used: %.10e (IAU nominal 1.3271244e20); G %.6e MS %.6e C %.1f' % (G*MS, G, MS, C))
f = lambda e: (1 + 73/24*e*e + 37/96*e**4)/(1 - e*e)**3.5
grfun = lambda P, e: -192*math.pi*G**(5/3)/(5*C**5)*(P/(2*math.pi))**(-5/3)*f(e)*mp*mc/M**(1/3)
print('Peters-Mathews with the catalogue P, e: %.6e (Weisberg-Huang 2016 quote -2.40263e-12)' % grfun(P0, e0))
a0 = (G*M*(P0/(2*math.pi))**2)**(1/3)
print('GM/c^2 a = %.3e' % (G*M/C**2/a0))
for cls, name in ((EIHBinary, 'EIH + Burke-Thorne'), (Binary, 'Newton + Burke-Thorne')):
  for steps in (25000, 50000, 100000):
    b = cls(mp, mc, a0, e0)
    try:
      dEdt, _, drain, a, e, P = oneOrbit(b, P0, steps)
    except Exception as ex:
      print(name, steps, 'failed', repr(ex)); break
    E = -G*mp*mc/(2*a)
    Pdot = -1.5*P/E*dEdt
    print('%s steps %d: P %.4f e %.8f a/a0-1 %.3e  Pdot %.6e  ratio to PM(own P,e) %.7f  ratio to PM(catalogue) %.7f  drain-based ratio %.7f'
          % (name, steps, P, e, a/a0-1, Pdot, Pdot/grfun(P, e), Pdot/grfun(P0, e0), (-1.5*P/E*drain)/grfun(P, e)), flush=True)
