"""
the cross stress against itself with smeared bodies (notes/second-order-flow-design.md, after step F4e): Q_w(Cx, Cx)
computed for Gaussian bodies, where F4a and F4e took its point value c0 m1^2 m2^2/r^3, c0 = 1/(8 pi), on an argument

Q(X, Y) = integral d^3k/(2 pi)^3 X* Pi Y/k^2 = integral X : (K * Y), K the TT kernel, and Cx = (g1 g2 + g2 g1)/4 pi
with g_a the gradient of body a's potential (G = 1). with point bodies K * Cx = Pi W/(4 pi), W Fock's cross field
-m1 m2 (d1_i d2_j + d1_j d2_i) ln(r1 + r2 + r12), and Pi W has a closed form. W's divergence is
d_j W_ij = d_i T/2 + D_i, T = W_kk = -U1 U2 + (m1 m2/r12)(1/r1 + 1/r2) and D_i = c1_i/r1 + c2_i/r2,
c1 = -m1 g2(y1), c2 = -m2 g1(y2) (the bodies' sources meeting the other's field), so projecting gives

  Pi W = W - delta T/4 - dd (lap^-1 T)/4 - (d_i E_j + d_j E_i) + delta (div E)/2 + dd (div F)/2,
  lap^-1 T = -m1 m2 ln(r1 + r2 + r12) + (m1 m2/2 r12)(r1 + r2), E = sum c_a r_a/2, F = sum c_a r_a^3/24

checked here against engine/second_order.py's crossField (the same field by quadrature) at two points, and by
(1/4 pi) integral Cx : Pi W = c0 for two unit masses a unit apart

smeared, with dCx = Cx_w - Cx (it lives within a few widths of each body):
  Q_w(Cx, Cx) - Q(Cx, Cx) = (2/4 pi) integral dCx : Pi W + Q(dCx, dCx)
- near body 1, dCx = sym(dg1 g2(y1))/4 pi + sym(dg1 (xi . grad) g2)/4 pi + ..., dg1 the change in body 1's own
  gradient. the first term's transform is proportional to k G + G k, which Pi removes, so it gives nothing in either
  piece. the next is of size m1 |grad g2| over a region of size w, so the first piece is of order w^2 and Q(dCx, dCx)
  of order w^3 (a field of size 1/w over a volume w^3, met through 1/r: w^-2 w^6 w^-1)
- so Q_w(Cx, Cx) tends to the point value with no finite part beside it. the first piece, and its derivative in body
  1's position (which F4e's force uses), are computed here at four widths: each should fall as w^2

settings (environment): RATIOS (default "0.2 0.5"), WIDTHS (default "0.04 0.02 0.01 0.005"), QUAD (the balls about the
bodies: Gauss points per radial panel, nt, nphi; default 12,32,64; the panels grow by 1.5 from w/8 to 12 w)
writes logs/modelChecks/secondOrderCrossSelf_<datetime>/summary.log. no integrator or step: quadrature

run: python3 studies/second_order_cross_self.py      (about two minutes)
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
from engine.second_order import CrossStress, crossField, integrateSpace, _sphere, _gauss
from second_order_clock_smeared import potential

C0 = 1/(8*math.pi)
STENCIL = ((-2, 1/12), (-1, -8/12), (1, 8/12), (2, -1/12))


def _correction():
  """Pi W - W as numpy functions of the point, the bodies on the x axis at a and b"""
  X = sp.symbols('x0 x1 x2')
  a, b, m1, m2 = sp.symbols('a b m1 m2')
  x = sp.Matrix(X)
  r1 = sp.sqrt(((x - sp.Matrix([a, 0, 0])).T*(x - sp.Matrix([a, 0, 0])))[0])
  r2 = sp.sqrt(((x - sp.Matrix([b, 0, 0])).T*(x - sp.Matrix([b, 0, 0])))[0])
  r12 = a - b
  T = -(m1/r1)*(m2/r2) + (m1*m2/r12)*(1/r1 + 1/r2)
  LT = -m1*m2*sp.log(r1 + r2 + r12) + (m1*m2/(2*r12))*(r1 + r2)
  c1 = [m1*m2/r12**2, 0, 0]                     #-m1 g2(y1)
  c2 = [-m1*m2/r12**2, 0, 0]                    #-m2 g1(y2)
  E = [c1[i]*r1/2 + c2[i]*r2/2 for i in range(3)]
  F = [c1[i]*r1**3/24 + c2[i]*r2**3/24 for i in range(3)]
  divE = sum(sp.diff(E[i], X[i]) for i in range(3))
  divF = sum(sp.diff(F[i], X[i]) for i in range(3))
  C = [[(-T/4 if i == j else 0) - sp.diff(LT, X[i], X[j])/4 - (sp.diff(E[j], X[i]) + sp.diff(E[i], X[j]))
        + (divE/2 if i == j else 0) + sp.diff(divF, X[i], X[j])/2 for j in range(3)] for i in range(3)]
  return sp.lambdify((X, a, b, m1, m2), sp.Matrix(C), 'numpy')


_C = None


def piW(P, m, y):
  """the point bodies' TT cross field, Pi W = 4 pi K * Cx, at points P (n, 3); the bodies on the x axis"""
  global _C
  if _C is None:
    _C = _correction()
  cs = CrossStress(m[0], m[1], y[0], y[1])
  Cn = _C((P[:, 0], P[:, 1], P[:, 2]), y[0][0], y[1][0], m[0], m[1])
  out = np.empty((len(P), 3, 3))
  for i in range(3):
    for j in range(3):
      out[:, i, j] = np.broadcast_to(np.asarray(Cn[i, j], float), (len(P),))
  return cs.W(P) + out


def correction(m, y, w, nr, nt, nphi):
  """(2/4 pi) integral (Cx_w - Cx) : Pi W, over balls of 12 widths about each body"""
  cs = CrossStress(m[0], m[1], y[0], y[1])
  n, wn = _sphere(nt, nphi)
  edges = [0.0, w/8]
  while edges[-1] < 12*w:
    edges.append(edges[-1]*1.5)
  total = 0.0
  for yb in y:
    for lo, hi in zip(edges[:-1], edges[1:]):
      r, wr = _gauss(nr, lo, hi)
      P = (yb[None, None, :] + r[:, None, None]*n[None, :, :]).reshape(-1, 3)
      wt = (wr[:, None]*r[:, None]**2*wn[None, :]).ravel()
      (_, g1, _), (_, g2, _) = (potential(ma, ya, w, P) for ma, ya in zip(m, y))
      Cw = (g1[:, :, None]*g2[:, None, :] + g2[:, :, None]*g1[:, None, :])/(4*math.pi)
      total += wt @ np.einsum('nij,nij->n', Cw - cs.Cx(P), piW(P, m, y))
  return 2*total/(4*math.pi)


def main():
  ratios = [float(x) for x in os.environ.get('RATIOS', '0.2 0.5').split()]
  widths = [float(x) for x in os.environ.get('WIDTHS', '0.04 0.02 0.01 0.005').split()]
  nr, nt, nphi = (int(x) for x in os.environ.get('QUAD', '12,32,64').split(','))
  folder = os.path.join('logs', 'modelChecks', 'secondOrderCrossSelf_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  say('the cross stress against itself, Q_w(Cx, Cx), with smeared bodies, against its point value c0 m1^2 m2^2/r^3')
  say('the balls about the bodies: %d Gauss points per radial panel, %d x %d on the sphere; widths %s' %
      (nr, nt, nphi, widths))
  say()
  m, y = (0.3, 0.7), (np.array([0.7, 0.0, 0.0]), np.array([-0.3, 0.0, 0.0]))
  say('the closed form of Pi W against crossField\'s quadrature (masses 0.3 and 0.7, a unit apart):')
  for p in ([0.2, 0.9, 0.4], [1.6, -0.5, 0.3]):
    p = np.array(p)
    closed = piW(p[None], m, y)[0]
    quad = crossField(m[0], m[1], y[0], y[1], p, tt=True, ball=0.08, nr=48, nt=32, nphi=64)
    say('  at %s: largest difference %.1e, of a largest component %.4f' % (p, np.max(np.abs(closed - quad)),
                                                                          np.max(np.abs(closed))))
  m1, y1 = (1.0, 1.0), (np.array([0.5, 0.0, 0.0]), np.array([-0.5, 0.0, 0.0]))
  cs = CrossStress(1.0, 1.0, y1[0], y1[1])
  Q0 = integrateSpace(lambda P: np.einsum('nij,nij->n', cs.Cx(P), piW(P, m1, y1))/(4*math.pi), list(y1),
                      nr=48, nt=32, nphi=64)
  say('  (1/4 pi) integral Cx : Pi W, two unit masses a unit apart: %.7f; c0 = 1/(8 pi) = %.7f; difference %.1e' %
      (Q0, C0, Q0 - C0))
  say()
  for X1 in ratios:
    mm = (X1, 1 - X1)
    yy = (np.array([1 - X1, 0.0, 0.0]), np.array([-X1, 0.0, 0.0]))
    say('X1 = %.2f: the point value %.7f, and its derivative in body 1\'s position %.7f' %
        (X1, C0*mm[0]**2*mm[1]**2, -3*C0*mm[0]**2*mm[1]**2))
    for w in widths:
      t0 = time.time()
      c = correction(mm, yy, w, nr, nt, nphi)
      h = 0.01
      d = sum(k*correction(mm, (yy[0] + j*h*np.array([1.0, 0, 0]), yy[1]), w, nr, nt, nphi)
              for j, k in STENCIL)/h
      say('  w = %.4f: Q_w less the point value %+.3e (%+.4f w^2); its derivative %+.3e (%+.4f w^2)  (%.0f s)' %
          (w, c, c/w**2, d, d/w**2, time.time() - t0))
    say()
  say('each falls as w^2, so Q_w(Cx, Cx) and its derivative tend to the point values with no finite part beside them')
  say('no integrator or step: quadrature only, at the resolution shown')
  with open(os.path.join(folder, 'summary.log'), 'w') as fh:
    fh.write('\n'.join(lines) + '\n')
  say('written to %s' % folder)


if __name__ == '__main__':
  main()
