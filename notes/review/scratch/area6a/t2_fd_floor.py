"""how much does flowForce's 2nd-order centred difference (h = 1e-5 d) bias a Mercury orbit?  same RK4, same steps,
analytic gradient vs engine flowForce; compare the Runge-Lenz angle after N orbits. also direct force error."""
import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.flow import Body, SpecialFlowCalculator
from engine.constants import *
GMm = G*MS
calc = SpecialFlowCalculator([Body(MS)])
def u_of(x):
  r = math.hypot(*x); return -math.sqrt(2*GMm/r)*x/r
def force_exact(x, q):
  r = math.hypot(*x); k = math.sqrt(2*GMm)
  grad = -k*(np.eye(2)*r**-1.5 - 1.5*np.outer(x, x)*r**-3.5)
  return -grad@q
def force_fd(x, q):
  return calc.flowForce(x, 0.0, q, None)
def rates(y, force):
  x, q = y[:2], y[2:]
  w = C*q/math.sqrt(C*C + q@q)
  return np.concatenate([u_of(x) + w, force(x, q)])
def lrl_angle(y):
  x, q = y[:2], y[2:]
  v = u_of(x) + C*q/math.sqrt(C*C+q@q)
  L = x[0]*v[1]-x[1]*v[0]
  e = np.array([v[1]*L, -v[0]*L])/GMm - x/math.hypot(*x)
  return math.atan2(e[1], e[0])
x0 = np.array([MERCURY_MAX, 0.0]); v0 = np.array([0.0, MERCURY_SPEED_AT_MAX])
q0 = (v0 - u_of(x0)); q0 = q0/math.sqrt(1 - q0@q0/C**2)
# direct force error
fe, ff = force_exact(x0, q0), force_fd(x0, q0)
print('force exact', fe, 'fd', ff, 'rel err', (ff-fe)/np.linalg.norm(fe))
T = 87.969*86400
for norb in (2, 6):
  n = 1500*norb; h = norb*T/n
  out = {}
  for name, force in (('exact', force_exact), ('fd', force_fd)):
    y = np.concatenate([x0, q0])
    for _ in range(n):
      k1 = rates(y, force); k2 = rates(y+h/2*k1, force); k3 = rates(y+h/2*k2, force); k4 = rates(y+h*k3, force)
      y = y + h/6*(k1+2*k2+2*k3+k4)
    out[name] = y
  d = lrl_angle(out['fd']) - lrl_angle(out['exact'])
  print('%d orbits: pos diff %.3e m; Runge-Lenz angle diff %.3e rad = %.3e of GR precession (%.3e rad/orbit)' % (
    norb, np.linalg.norm(out['fd'][:2]-out['exact'][:2]), d, d/norb/5.019e-7, 5.019e-7))
