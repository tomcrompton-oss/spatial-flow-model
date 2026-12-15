"""
step F4c (notes/second-order-flow-design.md): the motion at the second order, read the model's way with smeared
bodies, against general relativity's with Hadamard's rule (Blanchet, Faye and Ponsot 1998, gr-qc/9804079, read
through ar5iv)

BFP write each body's motion as dP_1/dt = F_1 (their eqs. 8.3a, 8.3b): P_1 and F_1 are built from the potentials and
their gradients at body 1, regularized by Hadamard's rule. the model moves a body with the space about it averaged
over the body. here the momentum and force densities (8.3a, 8.3b with the fields in place of their values at the body)
are averaged over a Gaussian body 1 of width w, the terms of body 1 alone dropped (pure powers of 1/w) and those with
no field kept, the rest fitted as c_-2/w^2 + c_-1/w + c0 + c1 w + c2 w^2 through small widths, and c0 compared with
P_1 and F_1 from BFP's regularized potentials (B2a to B2e) and gradients (B3a to B3e).

the local fields are studies/second_order_clock_whole.py's (V to eps^4 and V_i to eps^2 with their retardation, the
weights from BFP eq. 4.8, the accelerations from eq. 3.11), their gradients by fourth-order differences on a step of
w/200. the nonlocal ones by Green's function, as there: <R_i>, <W_ij> = -(1/4 pi) int S s0_1, and the gradients
<d_k P> = (1/4 pi) int S d_k s0_1.

checked with sympy before use (the run prints it again): B2 and B3 in 8.3a and 8.3b give BFP's acceleration 8.4
exactly, as F_1 - d/dt(P_1 - v_1) with the accelerations order-reduced, at a general configuration; and 8.4 on a circle
gives their frequency 8.6, Omega^2 = (m/r^3)[1 + (-3 + nu) gamma + (6 + 41 nu/4 + nu^2) gamma^2]. so if the averaged
P_1 and F_1 are Hadamard's, the averaged motion gives the circle's frequency at the second order.

the configuration: as in F4b, masses X1 and 1 - X1 a unit apart on the x axis, G = 1, the velocities along y about the
centre of mass (n12 . v = 0): those of the Newtonian circle, and 1.3 times them. P and F at a fixed configuration.

settings (environment): RATIOS (default "0.2 0.5"), SPEEDS (default "1 1.3": the velocities as multiples of the
Newtonian circle's, so that the check is not only on the circle; the accelerations are the configuration's
order-reduced ones), WIDTHS (default "0.04 0.032 0.025 0.02 0.016 0.0125 0.01
0.008"), QUAD (default 8,32,64,64), LOCAL (default 48,24,48), as in F4b
writes logs/modelChecks/secondOrderMotionSmeared_<datetime>/summary.log. no integrator or step: quadrature, at the
resolutions shown

run: python3 studies/second_order_motion_smeared.py      (a few minutes)
"""
import math
import os
import sys
import time
from datetime import datetime
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np
import sympy as sp
import second_order_clock_whole as whole
from second_order_clock_whole import Config, Fields, SelfW, integrateSpace, fitLaurent, I3
from second_order_clock_smeared import rad

R_ = sp.Rational


def hadamard(cf):
  """P_1 and F_1 from BFP 8.3a, 8.3b with their B2 and B3 values, even orders: lists of 3-vectors at eps^0, 2, 4"""
  e = sp.Symbol('e')
  m1, m2 = (sp.nsimplify(x) for x in cf.m)
  n = sp.Matrix([1, 0, 0])
  v1 = sp.Matrix([sp.nsimplify(x) for x in cf.v[0]])
  v2 = sp.Matrix([sp.nsimplify(x) for x in cf.v[1]])
  r = 1
  d = lambda a, b: (a.T*b)[0]
  nv1, nv2 = d(n, v1), d(n, v2)
  V1s, V2s, v12 = d(v1, v1), d(v2, v2), d(v1, v2)
  dl = lambda i, j: 1 if i == j else 0
  V = (m2/r)*(1 + e**2*(-R_(3, 2)*m1/r + 2*V2s - R_(1, 2)*nv2**2)
              + (m1/r)*e**4*(R_(11, 2)*m1/r + R_(5, 4)*m2/r + R_(15, 8)*V1s - R_(7, 4)*v12 - R_(25, 8)*V2s
                             + R_(1, 8)*nv1**2 - R_(25, 4)*nv1*nv2 + R_(33, 8)*nv2**2)
              + e**4*(2*V2s**2 - R_(3, 2)*nv2**2*V2s + R_(3, 8)*nv2**4))
  Vi = [(m2/r)*(v2[i] + e**2*v2[i]*(-2*m1/r + V2s - R_(1, 2)*nv2**2) + R_(1, 2)*(m1/r)*e**2*v1[i]
                + (m1/r)*e**2*n[i]*(-R_(3, 2)*nv1 + R_(1, 2)*nv2)) for i in range(3)]
  W = lambda i, j: (m2/r)*(v2[i]*v2[j] - dl(i, j)*V2s + (m1/r)*(-2*n[i]*n[j] + dl(i, j))
                          + (m2/(4*r))*(n[i]*n[j] - dl(i, j)))
  Rh = [(m1*m2/r**2)*(-R_(3, 4)*v1[i] + R_(5, 4)*v2[i] - R_(1, 2)*nv1*n[i] - R_(1, 2)*nv2*n[i])
        + (m2**2/r**2)*(-R_(1, 8)*v2[i] + R_(1, 8)*nv2*n[i]) for i in range(3)]
  dV = [-(m2/r**2)*n[i] + (m2/r**2)*e**2*(n[i]*(-2*V2s + R_(3, 2)*nv2**2 + m1/r) - nv2*v2[i])
        + (m2/r**2)*e**4*n[i]*(-2*V2s**2 + R_(9, 2)*V2s*nv2**2 - R_(15, 8)*nv2**4)
        + (m1*m2/r**3)*e**4*n[i]*(-R_(3, 4)*V1s - R_(3, 4)*V2s + R_(7, 2)*v12 - R_(13, 2)*nv1**2 + 7*nv1*nv2
                                  + R_(1, 2)*nv2**2 - R_(1, 4)*m1/r - R_(1, 2)*m2/r)
        + (m2/r**2)*e**4*v2[i]*(-3*V2s*nv2 + R_(3, 2)*nv2**3 - R_(17, 4)*(m1/r)*nv1 + R_(9, 4)*(m1/r)*nv2)
        + (m1*m2/r**3)*e**4*v1[i]*(-R_(9, 4)*nv2 + R_(9, 4)*nv1) for i in range(3)]
  dVi = lambda j, i: (-(m2/r**2)*n[j]*v2[i] + (m2/r**2)*e**2*(n[i]*n[j]*(m1/r)*(-R_(3, 2)*nv1 + R_(5, 2)*nv2)
                      + (m1/(2*r))*n[j]*v1[i] + n[j]*v2[i]*(-V2s + R_(3, 2)*nv2**2 + m1/(2*r))
                      - (m1/r)*n[i]*v2[j] - v2[i]*v2[j]*nv2))
  dW = lambda k, i, j: (m2/r**2)*(-n[k]*v2[i]*v2[j] + dl(i, j)*n[k]*(-m1/(2*r) + m2/(2*r) + V2s)
                                  + R_(1, 2)*(dl(k, i)*n[j] + dl(k, j)*n[i])*(-R_(3, 2)*m1/r + m2/(2*r))
                                  + n[i]*n[j]*n[k]*(2*m1/r - m2/r))
  dR = lambda j, i: (m2/r**2)*(dl(i, j)*(-R_(5, 8)*(m1/r)*nv1 + R_(1, 4)*(m1/r)*nv2 + R_(1, 8)*(m2/r)*nv2)
                               + n[i]*n[j]*(R_(1, 2)*(m1/r)*nv1 + R_(1, 2)*(m1/r)*nv2 - R_(1, 2)*(m2/r)*nv2)
                               + n[i]*(R_(1, 4)*(m1/r)*v1[j] - R_(5, 8)*(m1/r)*v2[j] + R_(1, 8)*(m2/r)*v2[j])
                               + n[j]*(R_(7, 8)*(m1/r)*v1[i] - R_(9, 8)*(m1/r)*v2[i] + R_(1, 4)*(m2/r)*v2[i]))
  dX = [(m1*m2/r**3)*(n[i]*(R_(1, 2)*m1/r - R_(3, 2)*m2/r + R_(9, 2)*nv1**2 - 8*nv1*nv2 + R_(9, 2)*nv2**2
                            + R_(7, 4)*v12 - 2*V2s)
                      - R_(5, 2)*nv1*v1[i] + 3*nv2*v1[i] + R_(5, 4)*nv1*v2[i] - R_(5, 2)*nv2*v2[i])
        + (m2**2/r**3)*(n[i]*(-R_(1, 4)*m2/r - R_(1, 2)*nv2**2 + R_(1, 4)*V2s) + R_(1, 4)*nv2*v2[i]) for i in range(3)]
  vV = sum(v1[j]*Vi[j] for j in range(3))
  P = [v1[i] + e**2*(-4*Vi[i] + 3*V*v1[i] + R_(1, 2)*V1s*v1[i])
       + e**4*(-8*Rh[i] + R_(9, 2)*V**2*v1[i] + 4*sum(W(i, j)*v1[j] for j in range(3)) - 4*V*Vi[i]
               + R_(7, 2)*V*V1s*v1[i] - 2*V1s*Vi[i] - 4*v1[i]*vV + R_(3, 8)*v1[i]*V1s**2) for i in range(3)]
  F = [dV[i] + e**2*(-V*dV[i] + R_(3, 2)*V1s*dV[i] - 4*sum(v1[j]*dVi(i, j) for j in range(3)))
       + e**4*(4*dX[i] + 8*sum(Vi[j]*dVi(i, j) for j in range(3)) - 8*sum(v1[j]*dR(i, j) for j in range(3))
               + R_(9, 2)*V1s*V*dV[i] + 2*sum(v1[j]*v1[k]*dW(i, j, k) for j in range(3) for k in range(3))
               - 2*V1s*sum(v1[j]*dVi(i, j) for j in range(3)) + R_(7, 8)*V1s**2*dV[i] + R_(1, 2)*V**2*dV[i]
               - 4*vV*dV[i] - 4*V*sum(v1[j]*dVi(i, j) for j in range(3))) for i in range(3)]
  coeffs = lambda Q: [np.array([float(sp.expand(q).coeff(e, k)) for q in Q]) for k in (0, 2, 4)]
  return coeffs(P), coeffs(F)


def localPF(F, P, tags, v, W, Rv, dX, dRv, dWv):
  """the momentum and force densities at points P (BFP 8.3a, 8.3b with the fields), at eps^0, 2, 4; the nonlocal
  values (averages, constants) put in linearly"""
  V0, V2, V4, Vi0, Vi2 = F.local(P, tags)
  h = F.w/200
  grads = []
  for k in range(3):
    e = np.zeros(3); e[k] = h
    vals = [F.local(P + s*e, tags) for s in (2, 1, -1, -2)]
    grads.append([(-a + 8*b - 8*c + d)/(12*h) for a, b, c, d in zip(*vals)])
  #grads[k][field] = d_k field
  g0 = np.stack([grads[k][0] for k in range(3)], axis=1)
  g2 = np.stack([grads[k][1] for k in range(3)], axis=1)
  g4 = np.stack([grads[k][2] for k in range(3)], axis=1)
  dVi0 = np.stack([grads[k][3] for k in range(3)], axis=1)              #[n, k, i] = d_k V_i
  dVi2 = np.stack([grads[k][4] for k in range(3)], axis=1)
  vv = v @ v
  n = len(P)
  one = np.ones(n)
  #momentum
  P0 = np.outer(one, v)
  P2 = -4*Vi0 + 3*np.outer(V0, v) + 0.5*vv*np.outer(one, v)
  vVi0 = Vi0 @ v
  P4 = (-4*Vi2 + 3*np.outer(V2, v)
        + np.outer(one, -8*Rv + 4*(W @ v)) + 4.5*np.outer(V0**2, v) - 4*V0[:, None]*Vi0 + 3.5*vv*np.outer(V0, v)
        - 2*vv*Vi0 - 4*np.outer(vVi0, v) + 3/8*vv**2*np.outer(one, v))
  #force: dV + e^2(-V dV + 1.5 v^2 dV - 4 v^j d_i V_j) + e^4(...)
  vdVi0 = np.einsum('j,nij->ni', v, dVi0)
  vdVi2 = np.einsum('j,nij->ni', v, dVi2)
  F0 = g0
  F2 = g2 - V0[:, None]*g0 + 1.5*vv*g0 - 4*vdVi0
  F4 = (g4 - (V0[:, None]*g2 + V2[:, None]*g0) + 1.5*vv*g2 - 4*vdVi2
        + np.outer(one, 4*dX - 8*np.einsum('j,ij->i', v, dRv) + 2*np.einsum('j,k,ijk->i', v, v, dWv))
        + 8*np.einsum('nj,nij->ni', Vi0, dVi0) + 4.5*vv*V0[:, None]*g0 - 2*vv*vdVi0 + 7/8*vv**2*g0
        + 0.5*(V0**2)[:, None]*g0 - 4*vVi0[:, None]*g0 - 4*V0[:, None]*vdVi0)
  return (P0, P2, P4), (F0, F2, F4)


def averages(cf, w, q, loc, tags, nonlocal_=True):
  F = Fields(cf, w)
  y1, v1 = cf.y[0], cf.v[0]
  if nonlocal_:
    def f(Pp):
      SW, SR, SX = F.sources(Pp, tags, whole._SELFW)
      d = Pp - y1
      _, gs, _ = whole.radialDerivs('s0', 2, d, w)
      s0 = rad('s0', 0, np.linalg.norm(d, axis=1), w)
      return np.concatenate([(SW*s0[:, None, None]).reshape(len(Pp), 9), SR*s0[:, None],
                             np.einsum('nij,nk->nkij', SW, gs).reshape(len(Pp), 27),
                             np.einsum('ni,nj->nji', SR, gs).reshape(len(Pp), 9), SX[:, None]*gs], axis=1)
    out = integrateSpace(f, list(cf.y), w, **q)/(4*math.pi)
    W = -out[:9].reshape(3, 3)
    Rv = -out[9:12]
    dWv = out[12:39].reshape(3, 3, 3)                                    #[k, i, j] = d_k W_ij
    dRv = out[39:48].reshape(3, 3)                                       #[j, i] = d_j R_i
    dX = out[48:51]
  else:
    W, Rv, dWv, dRv, dX = np.zeros((3, 3)), np.zeros(3), np.zeros((3, 3, 3)), np.zeros((3, 3)), np.zeros(3)
  nr, nt, nphi = loc
  x, wx = np.polynomial.legendre.leggauss(nr)
  Rb = 10*w
  rr, wr = (x + 1)*Rb/2, wx*Rb/2
  nh, wn = whole._sphere(nt, nphi)
  P = (y1[None, None, :] + rr[:, None, None]*nh[None, :, :]).reshape(-1, 3)
  rho = np.exp(-rr**2/(2*w*w))/((2*math.pi)**1.5*w**3)
  wt = ((wr*rr**2*rho)[:, None]*wn[None, :]).ravel()
  #dRv is [j, i] = d_j R_i, so dRv[i, j] = d_i R_j, as v^j d_i R_j wants
  Ps, Fs = localPF(F, P, tags, v1, W, Rv, dX, dRv, dWv)
  return [wt @ p for p in Ps], [wt @ f_ for f_ in Fs]


def main():
  ratios = [float(x) for x in os.environ.get('RATIOS', '0.2 0.5').split()]
  speeds = [float(x) for x in os.environ.get('SPEEDS', '1 1.3').split()]
  widths = [float(x) for x in os.environ.get('WIDTHS', '0.04 0.032 0.025 0.02 0.016 0.0125 0.01 0.008').split()]
  nr, nt, nphi, nout = (int(x) for x in os.environ.get('QUAD', '8,32,64,64').split(','))
  loc = tuple(int(x) for x in os.environ.get('LOCAL', '48,24,48').split(','))
  q = dict(nr=nr, nt=nt, nphi=nphi, nout=nout, ball=0.2)
  folder = os.path.join('logs', 'modelChecks', 'secondOrderMotionSmeared_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  whole._SELFW = SelfW()
  say('step F4c: body 1\'s momentum and force at the second order, averaged over a Gaussian body, against BFP\'s P_1, F_1')
  say('quadrature: %s; the local average %s; widths %s' % (q, loc, widths))
  say()
  for X1, om in [(a, b) for a in ratios for b in speeds]:
    cf = Config(X1, om)
    PH, FH = hadamard(cf)
    say('X1 = %.2f, the velocities %.2f times the Newtonian circle\'s' % (X1, om))
    rows = []
    t0 = time.time()
    for w in widths:
      Pf, Ff = averages(cf, w, q, loc, (1, 1))
      Ps, Fs = averages(cf, w, q, loc, (1, 0))
      P0, F0 = averages(cf, w, q, loc, (0, 0), nonlocal_=False)
      rows.append(dict(P=[a - b + c for a, b, c in zip(Pf, Ps, P0)], F=[a - b + c for a, b, c in zip(Ff, Fs, F0)]))
      say('  w = %.4f done (%.0f s)' % (w, time.time() - t0))
    for name, H in (('P', PH), ('F', FH)):
      for k, order in enumerate((0, 2, 4)):
        for i in (0, 1):
          c = fitLaurent(widths, [r[name][k][i] for r in rows])
          say('  %s_%s at eps^%d: smeared %+.7f  BFP %+.7f  difference %+.1e   (poles %+.2e/w^2 %+.2e/w)' %
              (name, 'xyz'[i], order, c[2], H[k][i], c[2] - H[k][i], c[0], c[1]))
    say()
  say('no integrator or step: quadrature only, at the resolutions shown')
  with open(os.path.join(folder, 'summary.log'), 'w') as fh:
    fh.write('\n'.join(lines) + '\n')
  say('written to %s' % folder)


if __name__ == '__main__':
  main()
