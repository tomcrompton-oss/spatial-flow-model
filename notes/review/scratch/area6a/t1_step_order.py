"""convergence order of SpecialFlowCalculator (momentum step), MetricCalculator (order 2 and 4), GeodesicCalculator
against an independent RK4-at-tiny-step integration of the Gullstrand-Painleve geodesic with ANALYTIC gradients;
drift of E and L"""
import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.geodesic import GeodesicCalculator
from engine.metric import MetricCalculator, FlowSpacetime, IsotropicSchwarzschild
from engine.constants import *

M = MS
GMm = G*M
rs = 2*GMm/C**2

def rates(y):
  x, q = y[:2], y[2:]
  r = math.hypot(*x)
  s = math.sqrt(2*GMm/r)
  u = -s*x/r
  w = C*q/math.sqrt(C*C + q@q)
  # u_j = -sqrt(2GM) x_j r^-1.5 ; d_i u_j = -sqrt(2GM)(delta_ij r^-1.5 - 1.5 x_i x_j r^-3.5)
  k = math.sqrt(2*GMm)
  grad = -k*(np.eye(2)*r**-1.5 - 1.5*np.outer(x, x)*r**-3.5)
  return np.concatenate([u + w, -grad@q])

def ref(x0, v0, T, n):
  r = math.hypot(*x0); u = -math.sqrt(2*GMm/r)*x0/r
  w = v0 - u
  q = w/math.sqrt(1 - w@w/C**2)
  y = np.concatenate([x0, q]); h = T/n
  for _ in range(n):
    k1 = rates(y); k2 = rates(y + h/2*k1); k3 = rates(y + h/2*k2); k4 = rates(y + h*k3)
    y = y + h/6*(k1 + 2*k2 + 2*k3 + k4)
  return y

# strong-ish field orbit: r = 30 rs..., eccentric
r0 = 40*rs
v0 = np.array([0.0, 0.8*math.sqrt(GMm/r0)])
x0 = np.array([r0, 0.0])
T = 2*math.pi*math.sqrt(r0**3/GMm)*0.6
yref = ref(x0, v0, T, 40000)
yref2 = ref(x0, v0, T, 20000)
print('reference self-difference (m):', np.linalg.norm(yref[:2] - yref2[:2]), ' r0 =', r0)

def run(make, n, init='pv'):
  calc = make()
  p = Particle(); p.pos = x0.copy()
  calc.initPV(p, v0.copy())
  c0 = calc.conserved(p)
  dt = T/n
  for _ in range(n):
    calc.move(p, dt)
  c1 = calc.conserved(p)
  return p, c0, c1

makers = {
 'flow momentum': lambda: SpecialFlowCalculator([Body(M)]),
 'flow velocity o2': lambda: SpecialFlowCalculator([Body(M)], order=2, step='velocity'),
 'flow order 1': lambda: SpecialFlowCalculator([Body(M)], order=1),
 'geodesic rk4': lambda: GeodesicCalculator([Body(M)]),
 'metric o2': lambda: MetricCalculator(FlowSpacetime(SpecialFlowCalculator([Body(M)]))),
 'metric o4': lambda: MetricCalculator(FlowSpacetime(SpecialFlowCalculator([Body(M)])), order=4),
}
for name, mk in makers.items():
  prev = None
  print(name)
  for n in (250, 500, 1000, 2000, 4000):
    p, c0, c1 = run(mk, n)
    err = np.linalg.norm(p.pos - yref[:2])
    dE = (c1['E'] - c0['E'])/abs(c0['E']) if 'E' in c0 else float('nan')
    dL = (c1['L'] - c0['L'])/abs(c0['L']) if 'L' in c0 else float('nan')
    print('  n=%5d  pos err %.3e m  order %s  dE/E %.2e dL/L %.2e' % (n, err, '%.2f' % math.log2(prev/err) if prev else '-', dE, dL))
    prev = err
