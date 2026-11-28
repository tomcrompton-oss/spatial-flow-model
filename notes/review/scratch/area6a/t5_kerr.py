"""KerrFlowCalculator against an independent RK4 integration of the equatorial Doran metric's geodesics
(Hamiltonian from the inverse metric, autograd by complex-step-free central differences of a closed-form H at high
accuracy), and its convergence order; conserved E, L drift"""
import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.flow import Body, Particle
from engine.kerr import KerrFlowCalculator
from engine import exact
from engine.constants import *
M = G*MS/C**2

def make_H(a):
  # ds^2 = -c^2 dt^2 + |dx - u (dt + alpha.dx/c)|^2 ; lagrangian approach: solve velocities.
  # Use Hamiltonian: with e = dx - u(dt + alpha.dx/c): p_x = W - (W.u) alpha/c, -p_t = gamma c^2 + W.u, W = gamma w.
  # alpha.u = 0 -> W.alpha = p.alpha ... W = p + (W.u) alpha/c ; W.u = p.u + (W.u)(alpha.u)/c = p.u. So W = p + (p.u) alpha/c
  # H = c sqrt(c^2 + |W|^2) + u.p
  def parts(x):
    R = math.hypot(*x); r = math.sqrt(R*R - a*a)
    u = -C*math.sqrt(2*M/r)*x/R
    al = np.array([a*x[1], -a*x[0]])/(R*R)
    return u, al
  def H(x, p):
    u, al = parts(x)
    W = p + (p@u)*al/C
    return C*math.sqrt(C*C + W@W) + u@p
  def rates(y):
    x, p = y[:2], y[2:]
    u, al = parts(x)
    W = p + (p@u)*al/C
    g = math.sqrt(C*C + W@W)
    # dH/dp = c W/g + c (W.al/c) u / g ... dW_j/dp_i = delta_ij + u_i al_j/c
    dHdp = C*(W + u*(W@al)/C)/g + u
    h = 1e-4*math.hypot(*x)
    dHdx = np.zeros(2)
    for i in range(2):
      e = np.zeros(2); e[i] = h
      dHdx[i] = (8*(H(x+e, p) - H(x-e, p)) - (H(x+2*e, p) - H(x-2*e, p)))/(12*h)
    return np.concatenate([dHdp, -dHdx])
  return parts, H, rates

def reference(a, x0, w0, T, n):
  parts, H, rates = make_H(a)
  u, al = parts(x0)
  W = w0/math.sqrt(1 - w0@w0/C**2)
  p = W - (W@u)*al/C
  y = np.concatenate([x0, p]); h = T/n
  for _ in range(n):
    k1 = rates(y); k2 = rates(y+h/2*k1); k3 = rates(y+h/2*k2); k4 = rates(y+h*k3)
    y = y + h/6*(k1+2*k2+2*k3+k4)
  return y, H(y[:2], y[2:]) - H(x0, p)

for spin, r0f, vfac in ((0.5, 20.0, 0.9), (0.9, 12.0, 0.95), (0.0, 20.0, 0.9)):
  a = spin*M
  x0 = np.array([r0f*M, 0.0])
  calc = KerrFlowCalculator([Body(MS, spin=spin)])
  p = Particle(); p.pos = x0.copy()
  v0 = np.array([0.0, vfac*C*math.sqrt(M/(r0f*M))])
  calc.initPV(p, v0.copy())
  w0 = p.w.copy()
  T = 2*math.pi*math.sqrt((r0f*M)**3/(G*MS))*1.0
  yref, dH = reference(a, x0, w0, T, 8000)
  yref2, _ = reference(a, x0, w0, T, 4000)
  print('spin %.1f r0 %g M: reference self-diff %.2e m (dH/c^2 %.1e), end r = %.3f M' % (spin, r0f, np.linalg.norm(yref[:2]-yref2[:2]), dH/C**2, math.hypot(*yref[:2])/M))
  prev = None
  for n in (1000, 2000, 4000, 8000, 16000):
    calc = KerrFlowCalculator([Body(MS, spin=spin)])
    p = Particle(); p.pos = x0.copy(); calc.initPV(p, v0.copy())
    c0 = calc.conserved(p)
    for _ in range(n): calc.move(p, T/n)
    c1 = calc.conserved(p)
    err = np.linalg.norm(p.pos - yref[:2])
    print('   n=%6d  err %.3e m (%.2e of r0) order %s   dE/c^2 %.2e  dL/L %.2e' % (n, err, err/(r0f*M), '%.2f' % math.log2(prev/err) if prev else '-', (c1['E']-c0['E'])/C**2, (c1['L']-c0['L'])/c0['L']))
    prev = err
