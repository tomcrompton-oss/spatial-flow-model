"""
step F4a with smeared bodies (notes/second-order-flow-design.md): each body's clock read from the carried field the
way the model reads it, with the bodies Gaussian-smeared to width w, the fields averaged over each body's density, and
w taken to zero with the pole in 1/w taken away by its exact coefficient, against the point bodies' split
(studies/second_order_clock_bodies.py)

F1 (studies/second_order_flow_rule.py): at a body, at a fixed configuration, the flow alone's clock less general
relativity's is 2 W^TT_ij v^i v^j + 4 X^TT, with W^TT = 4 pi K * S and lap X^TT = W^TT_ij d_i d_j V (G = 1, K the TT
kernel Pi/k^2, S = A1 + A2 + Cx, A_a = m_a v_a v_a rho_a, Cx = (dU1 dU2 + dU2 dU1)/4 pi; each body's own stress has no
TT part, smeared or not, being spherical). smeared, each body's density rho_a is a Gaussian of width w and each U_a its
potential; the clock is averaged over body a's density, (1/m_a) integral rho_a (...). two identities hold exactly at
every width, because every field is smooth:

  the field          (1/m_a) integral rho_a W^TT_ij v_a v_a = (4 pi/m_a) Q_w(A_a, S), Q_w the TT-bilinear
                     Q(X, Y) = integral d^3k/(2 pi)^3 X* Pi Y/k^2 of the smeared sources
  the clocks' part   (1/m_a) integral rho_a X^TT = -(1/4 pi m_a) integral W^TT_ij d_i d_j V U_a (Green's function
                     averaged over rho_a is U_a). body a's own potential gives 0: integral W_ij d_i d_j U_a U_a =
                     -integral W_ij d_i U_a d_j U_a (the rest is a total second derivative against a transverse W), and
                     d_i U_a d_j U_a = f(r) n n about body a, while the integral of W_nn over any sphere about it is 0
                     (d_i(x_j W_ij) = 0 inside). the other's, by parts twice (W transverse), is the same for both
                     bodies, and U1 dd U2 + U2 dd U1 = dd(U1 U2) - 4 pi Cx, so
                       m1 <X^TT>_1 = m2 <X^TT>_2 = 2 pi Q_w(S, Cx)
                     the point bodies' split, now at every width

so each body's averaged clock difference is (8 pi/m_a)[Q_w(A_a, S) + Q_w(S, Cx)], and every piece is a Q_w:
  Q_w(A_a, A_a)   m_a^2 v_a v_a : K_{sqrt2 w}(0) : v_a v_a = m_a^2 v_a^4/(15 pi^1.5 w) exactly: a pure pole with no
                  finite part, the term Hadamard's rule drops (the angular mean of v v : Pi : v v is (4/15) v^4)
  Q_w(A1, A2)     m1 m2 v1 v1 : K_{sqrt2 w}(y1 - y2) : v2 v2, the kernel smoothed by a Gaussian of width sqrt2 w
  Q_w(A_a, Cx)    m_a integral Cx_w : K_w(x - y_a) : v_a v_a, one integral over space (integrateSpace)
  Q_w(Cx, Cx)     not computed: no body's density enters it, only the smeared potentials, and it tends to the point
                  value c0 m1^2 m2^2/r^3 as w -> 0 (|grad U_a| <= m_a/r_a^2 smeared or not, so Cx_w -> Cx dominated
                  in L^(6/5), and Q is bounded on L^(6/5) by Hardy, Littlewood and Sobolev's inequality)
the smoothed kernel K_s is Pi/k^2 times exp(-k^2 s^2/2) in space: 1/r, r and r^3 replaced by their Gaussian averages
(sympy) and differentiated in closed form, by a series within half a width.

two checks: K_s far from its centre approaches ttKernel as s^2 (Pi is not local, so not exponentially); and the clocks' identity is checked directly for each velocity piece,
-(1/4 pi m1) integral W^TT_{A_b} : (dd U1 + dd U2) U1 against 2 pi Q_w(A_b, Cx)/m1, with W^TT_{A_b} = 4 pi m_b K_w :
v_b v_b in closed form, body 1's own potential included.

each regular piece is computed at the widths WIDTHS and fitted as c0 + c1 w + c2 w^2, read at w = 0, and compared
with the point values (Q_w(A1, A2), a smooth function smoothed, as c0 + c1 w^2 + c2 w^4): Q(A1, A2) = m1 m2 v1 v1 : K : v2 v2, Q(A_a, Cx) = alpha m_a v_a^2 m1 m2 (alpha = 3/32 pi).

settings (environment): RATIOS (X1 values, default "0.2 0.5"), WIDTHS (default "0.1 0.07 0.05 0.035 0.025"),
QUAD (integrateSpace's nr, nt, nphi, default 64,32,64), CHECK (1, the default: also rerun the smallest width at
1.5 times QUAD's resolution)
G = M = r12 = Omega = 1, the bodies on the x axis about their centre of mass, on the circle.
writes logs/modelChecks/secondOrderClockSmeared_<datetime>/summary.log. no integrator or step: quadrature, at the
resolutions shown

run: python3 studies/second_order_clock_smeared.py      (a few minutes)
"""
import math
import os
import sys
import time
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import sympy as sp
from engine.second_order import integrateSpace, ttKernel

ALPHA, C0 = 3/(32*math.pi), 1/(8*math.pi)
_erfc = np.frompyfunc(math.erfc, 1, 1)


def _radial():
  """D^n of the Gaussian averages (width 1) of 1/r, r and r^3, D = (1/r) d/dr: numeric functions of r, each with a
  series for r < 1/2"""
  r, t = sp.symbols('r t', positive=True)
  E = sp.Function('E')(r)                            #erfc(r/sqrt2)
  g = sp.sqrt(2/sp.pi)*sp.exp(-r**2/2)
  s0 = (1 - E)/r
  s1 = r*(1 - E) + g + (1 - E)/r
  s3 = r**3*(1 - E) + r**2*g + 6*r*(1 - E) + 5*g + 3*(1 - E)/r
  dE = -sp.sqrt(2/sp.pi)*sp.exp(-r**2/2)             #d/dr erfc(r/sqrt2)
  def D(f):
    return sp.expand(sp.diff(f, r).subs(sp.Derivative(E, r), dE)/r)
  exact = sp.erfc(r/sp.sqrt(2))
  out = {}
  for name, f, top in (('s0', s0, 2), ('s1', s1, 2), ('s3', s3, 4)):
    fs = sp.series(f.subs(E, exact), r, 0, 22).removeO()
    for n in range(top + 1):
      expr = f
      ser = fs
      for _ in range(n):
        expr = D(expr)
        ser = sp.expand(sp.diff(ser, r)/r)
      big = sp.lambdify((r, E), expr, 'numpy')
      small = sp.lambdify(r, ser, 'numpy')
      out[(name, n)] = (big, small)
  return out


_RAD = _radial()


def rad(name, n, x, s):
  """D^n of the Gaussian average of width s of 1/r (s0), r (s1) or r^3 (s3) at radii x: scaled from width 1"""
  power = {'s0': -1, 's1': 1, 's3': 3}[name]
  u = x/s
  big, small = _RAD[(name, n)]
  us = np.where(u < 0.5, 0.75, u)
  E = _erfc(us/math.sqrt(2)).astype(float)
  v = np.where(u < 0.5, small(np.minimum(u, 0.5)), big(us, E))
  return v*s**(power - 2*n)


def smoothKernel(d, s):
  """K_ijkl smoothed by a Gaussian of width s, at separations d (n, 3): (n, 3, 3, 3, 3); ttKernel's terms with
  1/(4 pi r) -> s0/(4 pi), k k/k^4 -> d d s1/(8 pi), k k k k/k^6 -> d^4 s3/(96 pi), where for a radial f,
  d_i d_j f = delta D f + x x D^2 f and d_i d_j d_k d_l f = (delta delta, three) D^2 f + (delta x x, six) D^3 f +
  x x x x D^4 f"""
  d = np.atleast_2d(d)
  x = np.linalg.norm(d, axis=1)
  I = np.eye(3)
  xx = np.einsum('na,nb->nab', d, d)
  G0 = rad('s0', 0, x, s)/(4*math.pi)
  M = (I[None]*rad('s1', 1, x, s)[:, None, None] + xx*rad('s1', 2, x, s)[:, None, None])/(8*math.pi)
  one = 0.5*(np.einsum('ik,jl->ijkl', I, I) + np.einsum('il,jk->ijkl', I, I) - np.einsum('ij,kl->ijkl', I, I))
  K = one[None]*G0[:, None, None, None, None]
  K = K - 0.5*(np.einsum('ik,xjl->xijkl', I, M) + np.einsum('jl,xik->xijkl', I, M) + np.einsum('il,xjk->xijkl', I, M)
               + np.einsum('jk,xil->xijkl', I, M))
  K = K + 0.5*(np.einsum('ij,xkl->xijkl', I, M) + np.einsum('kl,xij->xijkl', I, M))
  three = (np.einsum('ij,kl->ijkl', I, I) + np.einsum('ik,jl->ijkl', I, I) + np.einsum('il,jk->ijkl', I, I))
  six = (np.einsum('ij,xkl->xijkl', I, xx) + np.einsum('ik,xjl->xijkl', I, xx) + np.einsum('il,xjk->xijkl', I, xx)
         + np.einsum('jk,xil->xijkl', I, xx) + np.einsum('jl,xik->xijkl', I, xx) + np.einsum('kl,xij->xijkl', I, xx))
  four = np.einsum('xi,xj,xk,xl->xijkl', d, d, d, d)
  D2, D3, D4 = (rad('s3', n, x, s) for n in (2, 3, 4))
  K = K + 0.5*(three[None]*D2[:, None, None, None, None] + six*D3[:, None, None, None, None]
               + four*D4[:, None, None, None, None])/(96*math.pi)
  return K


def potential(m, y, s, P):
  """a Gaussian-smeared body's potential (G = 1): U, grad U (n, 3), Hessian (n, 3, 3)"""
  d = P - y
  x = np.linalg.norm(d, axis=1)
  U = m*rad('s0', 0, x, s)
  D1, D2 = m*rad('s0', 1, x, s), m*rad('s0', 2, x, s)
  return U, d*D1[:, None], np.eye(3)[None]*D1[:, None, None] + np.einsum('na,nb->nab', d, d)*D2[:, None, None]


class Pair:
  def __init__(self, X1):
    self.m = (X1, 1 - X1)
    self.y = (np.array([1 - X1, 0.0, 0.0]), np.array([-X1, 0.0, 0.0]))
    self.v = (np.array([0.0, 1 - X1, 0.0]), np.array([0.0, -X1, 0.0]))

  def Cx(self, w, P):
    (_, g1, _), (_, g2, _) = (potential(m, y, w, P) for m, y in zip(self.m, self.y))
    return (g1[:, :, None]*g2[:, None, :] + g2[:, :, None]*g1[:, None, :])/(4*math.pi)

  def QAA(self, w):
    """Q_w(A1, A2)"""
    K = smoothKernel(self.y[0] - self.y[1], math.sqrt(2)*w)[0]
    return self.m[0]*self.m[1]*np.einsum('i,j,ijkl,k,l->', self.v[0], self.v[0], K, self.v[1], self.v[1])

  def QAx(self, a, w, q):
    """Q_w(A_a, Cx)"""
    m, y, v = self.m[a], self.y[a], self.v[a]
    def f(P):
      Kv = np.einsum('nijkl,k,l->nij', smoothKernel(P - y, w), v, v)
      return m*np.einsum('nij,nij->n', self.Cx(w, P), Kv)
    return integrateSpace(f, list(self.y), **q)

  def Xdirect(self, b, w, q):
    """(1/m1) integral rho1 X^TT_{A_b} = -(1/4 pi m1) integral W_{A_b} : (dd U1 + dd U2) U1, W_{A_b} = 4 pi m_b K_w : v v"""
    mb, yb, vb = self.m[b], self.y[b], self.v[b]
    def f(P):
      W = 4*math.pi*mb*np.einsum('nijkl,k,l->nij', smoothKernel(P - yb, w), vb, vb)
      (U1, _, H1), (_, _, H2) = (potential(m, y, w, P) for m, y in zip(self.m, self.y))
      return -np.einsum('nij,nij->n', W, H1 + H2)*U1/(4*math.pi*self.m[0])
    return integrateSpace(f, list(self.y), **q)

  def point(self):
    m1, m2 = self.m
    v1, v2 = self.v
    K = ttKernel(self.y[0] - self.y[1])[0]
    return dict(AA=m1*m2*np.einsum('i,j,ijkl,k,l->', v1, v1, K, v2, v2),
                Ax=[ALPHA*self.m[a]*(self.v[a] @ self.v[a])*m1*m2 for a in (0, 1)], xx=C0*m1**2*m2**2)


def fit(ws, vals, even=False):
  """c0 + c1 w + c2 w^2, or with even=True c0 + c1 w^2 + c2 w^4"""
  ws = np.asarray(ws)
  A = np.column_stack([np.ones(len(ws)), ws**2, ws**4] if even else [np.ones(len(ws)), ws, ws**2])
  c, *_ = np.linalg.lstsq(A, np.array(vals), rcond=None)
  return c


def main():
  ratios = [float(x) for x in os.environ.get('RATIOS', '0.2 0.5').split()]
  widths = [float(x) for x in os.environ.get('WIDTHS', '0.1 0.07 0.05 0.035 0.025').split()]
  nr, nt, nphi = (int(x) for x in os.environ.get('QUAD', '64,32,64').split(','))
  check = os.environ.get('CHECK', '1') == '1'
  folder = os.path.join('logs', 'modelChecks', 'secondOrderClockSmeared_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  def quad(w, scale=1.0):
    return dict(nr=int(nr*scale), nt=int(nt*scale), nphi=int(nphi*scale), ball=0.2)

  say('step F4a with smeared bodies: each body\'s clock averaged over its Gaussian density, width w -> 0')
  say('quadrature: integrateSpace, nr, nt, nphi = %d, %d, %d, ball 0.2; widths %s' % (nr, nt, nphi, widths))
  say()
  #the smoothed kernel, far from its centre, against ttKernel; and its value at the centre against the exact pole
  d = np.array([[0.7, 0.3, -0.2], [1.0, 0.0, 0.0], [0.0, 0.4, 0.5]])
  errs = [np.max(np.abs(smoothKernel(d, s) - ttKernel(d))) for s in (0.025, 0.05, 0.1)]
  say('the smoothed kernel 7 widths and more from its centre, less ttKernel, at widths 0.025, 0.05, 0.1: %.2e, %.2e, '
      '%.2e (the TT projection is not local, so the difference falls as s^2/r^3, not exponentially)' % tuple(errs))
  v = np.array([0.0, 1.0, 0.0])
  for s in (0.05, 0.1):
    K0 = smoothKernel(np.array([[1e-9, 0.0, 0.0]]), s)[0]
    w = s/math.sqrt(2)
    say('v v : K_s(0) : v v against 1/(15 pi^1.5 w) at s = sqrt2 w = %.2f: %.8f, %.8f' %
        (s, np.einsum('i,j,ijkl,k,l->', v, v, K0, v, v), 1/(15*math.pi**1.5*w)))
  say()

  for X1 in ratios:
    p = Pair(X1)
    m1, m2 = p.m
    pt = p.point()
    say('X1 = %.2f (m1 = %.2f, m2 = %.2f)' % (X1, m1, m2))
    rows = []
    t0 = time.time()
    for w in widths:
      q = quad(w)
      row = dict(w=w, AA=p.QAA(w), A1x=p.QAx(0, w, q), A2x=p.QAx(1, w, q),
                 X1=p.Xdirect(0, w, q), X2=p.Xdirect(1, w, q))
      rows.append(row)
      say('  w = %.4f: Q(A1,A2) %+.8f  Q(A1,Cx) %+.8f  Q(A2,Cx) %+.8f  direct <X>_1 from A1 %+.7f (identity %+.7f), '
          'from A2 %+.7f (identity %+.7f)' % (w, row['AA'], row['A1x'], row['A2x'], row['X1'],
                                              2*math.pi*row['A1x']/m1, row['X2'], 2*math.pi*row['A2x']/m1))
    say('  (%.0f s)' % (time.time() - t0))
    if check:
      w = widths[-1]
      q = quad(w, 1.5)
      a1, a2 = p.QAx(0, w, q), p.QAx(1, w, q)
      say('  check, w = %.4f at 1.5 times the resolution: Q(A1,Cx) %+.8f (%+.1e)  Q(A2,Cx) %+.8f (%+.1e)' %
          (w, a1, a1 - rows[-1]['A1x'], a2, a2 - rows[-1]['A2x']))
    ws = [r['w'] for r in rows]
    zero = {}
    for key, target in (('AA', pt['AA']), ('A1x', pt['Ax'][0]), ('A2x', pt['Ax'][1])):
      c = fit(ws, [r[key] for r in rows], even=key == 'AA')
      zero[key] = c[0]
      say('  %-9s at w = 0: %+.8f (fit c1 %+.2e, c2 %+.2e); point bodies %+.8f; difference %+.1e (%.1e of it)' %
          ({'AA': 'Q(A1,A2)', 'A1x': 'Q(A1,Cx)', 'A2x': 'Q(A2,Cx)'}[key], c[0], c[1], c[2], target, c[0] - target,
           abs(c[0] - target)/abs(target)))
    gap = max(max(abs(r['X1'] - 2*math.pi*r['A1x']/m1), abs(r['X2'] - 2*math.pi*r['A2x']/m1)) for r in rows)
    say('  the clocks\' identity, direct less 2 pi Q_w(A_b, Cx)/m1, largest at any width: %.1e' % gap)
    #each body's averaged clock difference, the pole taken away, Q(Cx, Cx) at its point value
    QS = dict(AA=zero['AA'], A1x=zero['A1x'], A2x=zero['A2x'], xx=pt['xx'])
    QSp = dict(AA=pt['AA'], A1x=pt['Ax'][0], A2x=pt['Ax'][1], xx=pt['xx'])
    for a in (0, 1):
      def total(Q):
        own = Q['AA'] + (Q['A1x'] if a == 0 else Q['A2x'])
        clocks = Q['A1x'] + Q['A2x'] + Q['xx']
        return 8*math.pi/p.m[a]*(own + clocks)
      Xa = p.m[a]
      target = Xa*(1 - Xa)**2*(20 - 3*Xa - 3*Xa**2)/8
      pole = 8*math.pi/p.m[a]*p.m[a]**2*(p.v[a] @ p.v[a])**2/(15*math.pi**1.5)
      say('  body %d: 2 W^TT v v + 4 X^TT, smeared and taken to w = 0 %+.7f; point bodies %+.7f; F2 at a fixed '
          'configuration %+.7f; the pole taken away %.6f/w' % (a + 1, total(QS), total(QSp), target, pole))
    say()
  say('no integrator or step: quadrature only, at the resolutions shown; Q(Cx, Cx) at its point value (see the notes)')
  with open(os.path.join(folder, 'summary.log'), 'w') as fh:
    fh.write('\n'.join(lines) + '\n')
  say('written to %s' % folder)


if __name__ == '__main__':
  main()
