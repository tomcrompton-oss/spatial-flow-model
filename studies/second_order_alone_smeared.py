"""
step F4e (notes/second-order-flow-design.md): the flow alone, without the carried field, on the circle with smeared
bodies. each body's clock z_a(x) through x^3 and e_2, against F2's values for the flow alone (Wilson and Mathews'
truncation, through the first law)

the flow alone's metric is general relativity's harmonic one with W -> W - W^TT and X -> X - X^TT (F1, step E2), so its
bodies' motion is BFP's 8.3 with those parts removed, and its clock at a body differs by 2 W^TT v v + 4 X^TT (F1). all
of it is one Lagrangian: with S = A1 + A2 + Cx (F4a), the flow alone's L less general relativity's is
-4 pi Q(S, S) (G = 1), and
  body 1's momentum   Delta P = (1/m1) d(-4 pi Q)/d v1 = -4 <W^TT> . v1
  body 1's force      Delta F = (1/m1) d(-4 pi Q)/d y1 = -(2 v1 v1 : <d W^TT> + 4 <d X^TT>)
  body 1's clock      Delta z = (8 pi/m1)[Q(A1, S) + Q(S, Cx)] = 2 <W^TT> : v1 v1 + 4 <X^TT>    (F4a)
for smeared bodies each line is exact at every width: the first and last are F4a's identities; in the force, moving
body 1 moves A1 (the W term) and Cx through U1, and the X term's own part, the integral of d_k U1 W^TT : dd U1, is 0
for any transverse traceless W, since the integral of n_k W_nn over any sphere about the body is 0 (W_kj x_j =
d_i(r^2 W_ik/2), and the integral of n_i W_ik over a sphere is 0 because d_i W_ik = 0)

so everything is F4a's Q_w pieces and their derivatives with respect to body 1's velocity and position:
  Q_w(A1, A2) = m1 m2 v1 v1 : K_{sqrt2 w}(y1 - y2) : v2 v2, closed form
  Q_w(A_a, Cx) = m_a v_a . T_a . v_a, T_a = integral Cx_w : K_w(x - y_a), one integral over space each
  Q_w(A_a, A_a), body a alone: a pure pole (F4a), dropped
  Q_w(Cx, Cx): its point value c0 m1^2 m2^2/r^3, as in F4a (it tends to it as w -> 0; no body's density enters it)
the derivatives in y1 are central differences of order four on a step of 0.01, with the quadrature moving with the
bodies; those in v1 are exact (Q is quadratic in v1). each piece is fitted through the widths as c0 + c1 w + c2 w^2.

then the flow alone's z_a(x) is F4d's assembly (studies/second_order_circle_smeared.py) on BFP's exact values for
general relativity, with these differences added: Delta P and Delta F enter the circle's condition at eps^4, Delta z
the clock at eps^6, and nothing else at this order. the same with the point bodies' closed forms must give F2's flow
alone exactly; that checks the Lagrangian, its normalisation and the bookkeeping. F4d showed the smeared general
relativity part separately; its differences are quoted beside these.

settings (environment): RATIOS (default "0.2 0.5", each with its mirror 1 - X1), WIDTHS (default "0.1 0.08 0.064
0.05 0.04 0.032 0.025", as F4a), QUAD (F4a's integrateSpace: nr, nt, nphi, default 48,24,48)
writes logs/modelChecks/secondOrderAloneSmeared_<datetime>/summary.log. no integrator or step: quadrature

run: python3 studies/second_order_alone_smeared.py      (see the opening of the run for its time)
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
from engine.second_order import ttKernel, integrateSpace
from second_order_clock_smeared import smoothKernel, potential, fit
from second_order_clock_whole import Config
import second_order_circle_smeared as circle

ALPHA, BETA, C0 = 3/(32*math.pi), -9/(32*math.pi), 1/(8*math.pi)
H = 0.01
STENCIL = ((-2, 1/12), (-1, -8/12), (1, 8/12), (2, -1/12))


def pointQ(m, y, v):
  """the point bodies' pieces: Q(A1, A2), the tensors T_a (Q(A_a, Cx) = m_a v_a . T_a . v_a), Q(Cx, Cx)"""
  d = y[0] - y[1]
  r = np.linalg.norm(d)
  n = d/r
  K = ttKernel(d)[0]
  T = m[0]*m[1]/r**2*(ALPHA*np.eye(3) + BETA*np.outer(n, n))
  return dict(K=K, T=(T, T), xx=C0*m[0]**2*m[1]**2/r**3)


def smearedQ(m, y, v, w, q):
  def Cx(P):
    (_, g1, _), (_, g2, _) = (potential(ma, ya, w, P) for ma, ya in zip(m, y))
    return (g1[:, :, None]*g2[:, None, :] + g2[:, :, None]*g1[:, None, :])/(4*math.pi)
  T = []
  for a in (0, 1):
    def f(P, a=a):
      return np.einsum('nij,nijkl->nkl', Cx(P), smoothKernel(P - y[a], w)).reshape(len(P), 9)
    T.append(integrateSpace(f, list(y), **q).reshape(3, 3))
  d = y[0] - y[1]
  return dict(K=smoothKernel(d, math.sqrt(2)*w)[0], T=tuple(T),
              xx=C0*m[0]**2*m[1]**2/np.linalg.norm(d)**3)


def lagrangian(m, v, Q):
  """-4 pi [2 Q(A1, A2) + 2 Q(A1, Cx) + 2 Q(A2, Cx) + Q(Cx, Cx)], the parts that depend on body 1"""
  AA = m[0]*m[1]*np.einsum('i,j,ijkl,k,l->', v[0], v[0], Q['K'], v[1], v[1])
  Ax = [m[a]*(v[a] @ Q['T'][a] @ v[a]) for a in (0, 1)]
  return -4*math.pi*(2*AA + 2*Ax[0] + 2*Ax[1] + Q['xx'])


def deltas(cf, Qfun):
  """body 1's Delta P_y, Delta F_x (eps^4) and Delta z (eps^6) at the configuration cf"""
  m, y, v = cf.m, cf.y, cf.v
  Q = Qfun(m, y, v)
  #the clock: (8 pi/m1)[Q(A1, A2) + 2 Q(A1, Cx) + Q(A2, Cx) + Q(Cx, Cx)]
  AA = m[0]*m[1]*np.einsum('i,j,ijkl,k,l->', v[0], v[0], Q['K'], v[1], v[1])
  Ax = [m[a]*(v[a] @ Q['T'][a] @ v[a]) for a in (0, 1)]
  dz = 8*math.pi/m[0]*(AA + 2*Ax[0] + Ax[1] + Q['xx'])
  #the momentum: d/dv1 of the Lagrangian, exactly
  KV = np.einsum('ijkl,k,l->ij', Q['K'], v[1], v[1])
  dLdv = -4*math.pi*(2*2*m[0]*m[1]*KV @ v[0] + 2*2*m[0]*Q['T'][0] @ v[0])
  #the force: d/dy1_x by differences, body 1 moved along n12
  e = np.array([1.0, 0.0, 0.0])
  dLdy = 0.0
  for k, c in STENCIL:
    yk = (y[0] + k*H*e, y[1])
    dLdy += c*lagrangian(m, v, Qfun(m, yk, v))/H
  return dict(P=dLdv[1]/m[0], F=dLdy/m[0], z=dz)


def withDeltas(vals, d):
  """BFP's values at each speed with the flow alone's differences added (at eps^4 and eps^6; their own dependence on
  the speed enters only beyond x^3)"""
  out = {}
  for om, vv in vals.items():
    out[om] = dict(z=[vv['z'][0], vv['z'][1], vv['z'][2] + d['z']],
                   P=[vv['P'][0], vv['P'][1], vv['P'][2] + d['P']*om],
                   F=[vv['F'][0], vv['F'][1], vv['F'][2] + d['F']])
  return out


def f2alone(X1):
  return (-0.5*(1 - X1)*(3 - X1), -(1 - X1)*(27 + 15*X1 - 11*X1**2 + 5*X1**3)/24,
          -(1 - X1)*(27 - 51*X1 + 100*X1**2 + 12*X1**3 - 51*X1**4 + 17*X1**5)/16)


def main():
  ratios = [float(x) for x in os.environ.get('RATIOS', '0.2 0.5').split()]
  widths = [float(x) for x in os.environ.get('WIDTHS', '0.1 0.08 0.064 0.05 0.04 0.032 0.025').split()]
  nr, nt, nphi = (int(x) for x in os.environ.get('QUAD', '48,24,48').split(','))
  q = dict(nr=nr, nt=nt, nphi=nphi, ball=0.2)
  folder = os.path.join('logs', 'modelChecks', 'secondOrderAloneSmeared_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  say('step F4e: the flow alone on the circle, its differences from general relativity read from smeared bodies')
  say('quadrature: %s; widths %s; the force by differences of order four on a step of %g' % (q, widths, H))
  say()
  data = {}
  def get(X1):
    if X1 not in data:
      t0 = time.time()
      cf = Config(X1)
      point = deltas(cf, pointQ)
      rows = [deltas(cf, lambda m, y, v, w=w: smearedQ(m, y, v, w, q)) for w in widths]
      sm = {k: fit(widths, [r[k] for r in rows])[0] for k in ('P', 'F', 'z')}
      exact = {om: circle.exact(Config(X1, om)) for om in circle.SPEEDS}
      data[X1] = (point, sm, exact)
      say('  X1 = %.2f: body 1\'s differences from general relativity, point bodies and smeared (%.0f s)' %
          (X1, time.time() - t0))
      for k, name in (('P', 'Delta P_y at eps^4'), ('F', 'Delta F_x at eps^4'), ('z', 'Delta z at eps^6')):
        say('    %-20s point %+.7f  smeared %+.7f  difference %+.1e' % (name, point[k], sm[k], sm[k] - point[k]))
    return data[X1]
  out = {}
  for X1 in ratios:
    XB = round(1 - X1, 12)
    (pA, sA, eA), (pB, sB, eB) = get(X1), get(XB)
    nu = X1*(1 - X1)
    say('X1 = %.2f, with body 2 from X1 = %.2f mirrored' % (X1, XB))
    for name, dA, dB in (('point bodies', pA, pB), ('smeared', sA, sB)):
      w1, dw1, w2, d, (za, zb) = circle.assemble(withDeltas(eA, dA), withDeltas(eB, dB), X1)
      out[(X1, name)] = (za, zb)
      say('  %s: Omega^2 = 1 %+.7f gamma %+.7f gamma^2; the centre of mass offset %+.7f gamma^2' % (name, w1, w2, d))
      for body, c, Xa in ((1, za, X1), (2, zb, XB)):
        t = f2alone(Xa)
        say('    body %d: z = 1 %+.7f x %+.7f x^2 %+.7f x^3   F2 (the flow alone) %+.7f, %+.7f, %+.7f; '
            'differences %+.1e, %+.1e, %+.1e' % (body, c[0], c[1], c[2], t[0], t[1], t[2],
                                                 c[0] - t[0], c[1] - t[1], c[2] - t[2]))
    say()
  if 0.5 in ratios:
    target = -27/8 + 39/32 + 17/(24*16)
    say('e2 for equal masses, by the first law:')
    for name in ('point bodies', 'smeared'):
      e2 = circle.e2FromClocks(out[(0.5, name)][0][2], 0.25)
      say('  %s: e2 = %+.6f   the flow alone -27/8 + 39 nu/8 + 17 nu^2/24 = %+.6f, difference %+.1e' %
          (name, e2, target, e2 - target))
  say()
  say('no integrator or step: quadrature only, at the resolution shown')
  with open(os.path.join(folder, 'summary.log'), 'w') as fh:
    fh.write('\n'.join(lines) + '\n')
  say('written to %s' % folder)


if __name__ == '__main__':
  main()
