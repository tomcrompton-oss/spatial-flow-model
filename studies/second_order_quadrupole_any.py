"""
step W3 of notes/second-order-waves.md, its second part: the waves' quadrupole at the second order beyond Newton, built
from the source densities of step W2, for two bodies of any masses on a circle

the target: Blanchet's review (arXiv:1310.1528 v6, eqs. 448-449),
  I_ij = mu (A x<ij> + B r^2/c^2 v<ij>),  A = 1 + g (-1/42 - 13nu/14) + g^2 (-461/1512 - 18395nu/1512 - 241nu^2/1512),
                                          B = 11/21 - 11nu/7 + g (1607/378 - 1681nu/378 + 229nu^2/378)
in harmonic coordinates, g = G m/(r c^2). studies/second_order_quadrupole.py does the test-mass limit exactly; this
study does any mass ratio, partly numerically, and compares A's g^2 and B's g coefficients at several ratios

how. Theorem 7 (eqs. 135a, 137) for l = 2 with W2's densities, as in the test-mass study, but now both bodies move and
neither sits at the centre (the origin is the centre of mass; in it, on a circle, y1 = X2 x and y2 = -X1 x are enough
at this order). the terms:
  the bodies' own (exact, sympy): each body's density sigma_a in the other's metric to c^-4 (V to c^-2 with its
    retardation, V_i, W_kk with the cross part's Hadamard value m_a m_b/r12^2), 8 V^2 sigma + 2 W_kk sigma, Theorem 7's
    compact terms, and the point terms of the second derivatives in -W_ab d_ab V/pi and -2 V_i d_t d_i V/pi at the
    other body ((4/3) m_a W_kk and -(8/3) m_a V_b.v_a), as the field equation gives them
  the field's (numerical): Sigma's c^-4 field terms (-(7/2pi) V|grad V|^2 - W_ab d_ab V/pi - grad V.grad W_kk/pi
    - (2/pi) V_i d_t d_i V - (d_t V)^2/2pi + (2/pi) d_a V_b d_b V_a, with W = both self parts + the motion part + Fock's
    cross part), Sigma_k's c^-2 field terms, Sigma_ab's field stress, and FP int x<ij> V^2. self terms are included
  regularization: Hadamard's partie finie at each body and the finite part at infinity with r^B about the centre of
    mass. both are taken from exact expansions: inside a ball about each body (rho < 0.2) and outside r = 4, the
    integrand's angular integral is expanded in powers of rho or 1/r by a Cauchy sum on a circle in the complex plane,
    and the partie finie and finite part of each power are taken exactly; a logarithm would show as a 1/rho or 1/r
    term, and none appears. between them, a smooth partition of unity and Gauss-Legendre in spherical coordinates
    about the centre of mass, with the grid refined to show convergence

run: python3 studies/second_order_quadrupole_any.py     (about ten minutes; needs sympy)
     RATIOS="0.5 0.7" SCALE=1.25 ... picks the mass ratios (X1 = m1/m) and refines the grid between the balls
writes logs/modelChecks/secondOrderQuadrupoleAny_<datetime>/summary.log
"""
import itertools
import os
import sys
import time
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
import sympy as sp
from engine.logger import LOG_DIR

#----- the bodies' own terms, exactly, for any X1 = m1/m (G = m = r12 = 1)
R = sp.Rational
X1, eps, w, g, nu = sp.symbols('X1 epsilon omega gamma nu', positive=True)
X2 = 1 - X1
m = {1: X1, 2: X2}
ypos = {1: sp.Matrix([X2, 0, 0]), 2: sp.Matrix([-X1, 0, 0])}
vel = {1: sp.Matrix([0, X2*w, 0]), 2: sp.Matrix([0, -X1*w, 0])}
d = lambda i, j: 1 if i == j else 0
def stf2(a): return lambda i, j: a[i]*a[j] - a.dot(a)*d(i, j)/3
def stf3(a): return lambda i, j, k: a[i]*a[j]*a[k] - a.dot(a)/5*(d(i,j)*a[k]+d(i,k)*a[j]+d(j,k)*a[i])
def stf4(a):
  def f(i, j, p, q):
    idx = (i, j, p, q)
    pairs = [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)),((1,2),(0,3)),((1,3),(0,2)),((2,3),(0,1))]
    return (a[i]*a[j]*a[p]*a[q] - a.dot(a)/7*sum(d(idx[P[0]],idx[P[1]])*a[idx[Q[0]]]*a[idx[Q[1]]] for P,Q in pairs)
            + a.dot(a)**2/35*(d(i,j)*d(p,q)+d(i,p)*d(j,q)+d(i,q)*d(j,p)))
  return f
def coeffs(T):  # T(i,j) -> (alpha, beta, gam) on basis Y=<xx>, Vt=<vv>, M=<xv>, x=(1,0,0), v=(0,w,0)
  return (sp.simplify(T(0,0)-T(2,2)), sp.simplify((T(1,1)-T(2,2))/w**2), sp.simplify(2*T(0,1)/w))
def ddt(c, n):
  a, b, k = c
  for _ in range(n):
    a, b, k = -w**2*k, k, 2*a - 2*w**2*b
  return (a, b, k)
pieces = {}
for a in (1, 2):
  b = 3 - a
  ya, va, ma, mb = ypos[a], vel[a], m[a], m[b]
  r12 = 1
  Ub = mb/r12
  vb = vel[b]
  # V at a to c^-2: m_b s_b / r12 + (m_b/2c^2) d_t^2 r_b at a
  sb1 = 1 + eps*(R(3,2)*vb.dot(vb) - ma/r12)
  ab = ma*(ya - ypos[b])/r12**3
  nab = (ya - ypos[b])/r12
  dt2rb = -ab.dot(nab) + (vb.dot(vb) - nab.dot(vb)**2)/r12
  Va = mb*sb1/r12 + eps*mb*dt2rb/2
  Vi = mb*vb/r12
  Wkk = -mb**2/(2*r12**2) + ma*mb/r12**2 - 2*mb*vb.dot(vb)/r12
  g00 = -1 + 2*Va*eps - 2*Va**2*eps**2
  g0i = -4*Vi*eps**R(3,2)
  gsp = (1 + 2*Va*eps + 2*Va**2*eps**2)
  detij = gsp**3 + 4*Wkk*eps**2       # det of gij to c^-4 (trace part only)
  mdet = -g00*detij
  vv = g00 + 2*eps**R(1,2)*g0i.dot(va) + eps*gsp*va.dot(va)
  s = (1 + va.dot(va)*eps)/(sp.sqrt(mdet)*sp.sqrt(-vv))
  s = sp.series(s, eps, 0, 3).removeO()
  s1 = sp.series(s, eps, 0, 2).removeO()
  sk = sp.series(1/(sp.sqrt(mdet)*sp.sqrt(-vv)), eps, 0, 2).removeO()
  Y = stf2(ya); Y3 = stf3(ya); Y4 = stf4(ya)
  pieces['sigma %d' % a] = (coeffs(lambda i, j: ma*s*Y(i, j)), 0, 1)
  pieces['V^2 sigma, W_kk sigma %d' % a] = (coeffs(lambda i, j: ma*(8*(mb/r12)**2 + 2*Wkk)*Y(i, j)), 0, eps**2)
  # delta terms at body a (from second derivatives of U_a): (4/3) m_a (W_kk)_a and -(8/3) m_a V_b(y_a).v_a
  pieces['delta terms %d' % a] = (coeffs(lambda i, j: ma*(R(4,3)*Wkk - R(8,3)*Vi.dot(va))*Y(i, j)), 0, eps**2)
  pieces['r^2 sigma %d' % a] = (coeffs(lambda i, j: ma*s1*ya.dot(ya)*Y(i, j)), 2, eps/14)
  pieces['r^4 sigma %d' % a] = (coeffs(lambda i, j: ma*ya.dot(ya)**2*Y(i, j)), 4, eps**2/504)
  pieces['sigma_k %d' % a] = (coeffs(lambda i, j: ma*(sk + 4*eps*mb/r12)*sum(Y3(i, j, k)*va[k] for k in range(3))), 1, -R(20,21)*eps)
  pieces['r^2 sigma_k %d' % a] = (coeffs(lambda i, j: ma*ya.dot(ya)*sum(Y3(i, j, k)*va[k] for k in range(3))), 3, -R(10,189)*eps**2)
  pieces['sigma_ab %d' % a] = (coeffs(lambda i, j: ma*sum(Y4(i, j, p, q)*va[p]*va[q] for p in range(3) for q in range(3))), 2, R(5,54)*eps**2)

#----- the field's terms, numerically
x, y, z, R1, R2, v = sp.symbols('x y z R1 R2 v')
X = (x, y, z)

def build(X1v):
  X1v = sp.nsimplify(X1v); X2v = 1 - X1v
  m = {1: X1v, 2: X2v}
  yp = {1: (X2v, 0, 0), 2: (-X1v, 0, 0)}
  vl = {1: (0, X2v*v, 0), 2: (0, -X1v*v, 0)}
  Rs = {1: R1, 2: R2}
  def D(f, q):
    i = X.index(q)
    return sp.diff(f, q) + sp.diff(f, R1)*(q - yp[1][i])/R1 + sp.diff(f, R2)*(q - yp[2][i])/R2
  grad = lambda f: [D(f, q) for q in X]
  U = {a: m[a]/Rs[a] for a in (1, 2)}
  V = U[1] + U[2]
  gU = {a: grad(U[a]) for a in (1, 2)}
  gV = [gU[1][i] + gU[2][i] for i in range(3)]
  dtU = {a: -sum(vl[a][i]*gU[a][i] for i in range(3)) for a in (1, 2)}
  dtV = dtU[1] + dtU[2]
  Vi = [m[1]*vl[1][i]/R1 + m[2]*vl[2][i]/R2 for i in range(3)]
  # W: self parts, sigma part, cross part (Fock)
  def Wself(a, i, j):
    q = [X[k] - yp[a][k] for k in range(3)]
    return m[a]**2/4*(q[i]*q[j]/Rs[a]**4 - d(i, j)/Rs[a]**2)
  def Wsig(i, j):
    return sum(m[a]*(vl[a][i]*vl[a][j] - d(i, j)*sum(c**2 for c in vl[a]))/Rs[a] for a in (1, 2))
  # cross: -m1 m2 (d1_i d2_j + d1_j d2_i) ln(R1 + R2 + r12), with r12 = 1, n12 = (y1 - y2)/r12 = (1,0,0)
  Y1 = sp.symbols('p1 p2 p3'); Y2 = sp.symbols('q1 q2 q3')
  r1s = sp.sqrt(sum((X[k]-Y1[k])**2 for k in range(3))); r2s = sp.sqrt(sum((X[k]-Y2[k])**2 for k in range(3)))
  r12s = sp.sqrt(sum((Y1[k]-Y2[k])**2 for k in range(3)))
  G = sp.log(r1s + r2s + r12s)
  at = {Y1[k]: yp[1][k] for k in range(3)}; at.update({Y2[k]: yp[2][k] for k in range(3)})
  back = {}
  def Wcross(i, j):
    e = -m[1]*m[2]*(sp.diff(G, Y1[i], Y2[j]) + sp.diff(G, Y1[j], Y2[i]))
    e = e.subs(at)
    q1 = sp.expand(sum((X[k]-yp[1][k])**2 for k in range(3))); q2 = sp.expand(sum((X[k]-yp[2][k])**2 for k in range(3)))
    def fix(p):
      b, ex = p.args
      if ex.is_Rational and ex.q == 2:
        bb = sp.expand(b)
        if bb == q1: return R1**(ex.p)
        if bb == q2: return R2**(ex.p)
      return p
    e = e.replace(lambda p: p.is_Pow and p.exp.is_Rational and p.exp.q == 2, fix)
    return e
  Wc = [[Wcross(i, j) for j in range(3)] for i in range(3)]
  assert not any(any(p.exp.q == 2 for p in Wc[i][j].atoms(sp.Pow) if p.exp.is_Rational) for i in range(3) for j in range(3)), 'half powers left in Wcross'
  W = [[Wself(1, i, j) + Wself(2, i, j) + Wsig(i, j) + Wc[i][j] for j in range(3)] for i in range(3)]
  Wkk = W[0][0] + W[1][1] + W[2][2]
  PI = sp.pi
  dot = lambda a_, b_: sum(a_[i]*b_[i] for i in range(3))
  FS = (-R(7, 2)/PI*V*dot(gV, gV)
        - 1/PI*sum(W[a_][b_]*D(gV[a_], X[b_]) for a_ in range(3) for b_ in range(3))
        - 1/PI*dot(gV, grad(Wkk))
        - 2/PI*sum(Vi[i]*D(dtV, X[i]) for i in range(3))
        - 1/(2*PI)*dtV**2
        + 2/PI*sum(D(Vi[b_], X[a_])*D(Vi[a_], X[b_]) for a_ in range(3) for b_ in range(3)))
  FK = [R(3, 4)/PI*dtV*gV[k] + 1/PI*sum(gV[mm]*(D(Vi[mm], X[k]) - D(Vi[k], X[mm])) for mm in range(3)) for k in range(3)]
  r2 = x**2 + y**2 + z**2
  x2 = lambda i, j: X[i]*X[j] - r2*d(i, j)/3
  x3 = lambda i, j, k: X[i]*X[j]*X[k] - r2/5*(d(i,j)*X[k]+d(i,k)*X[j]+d(j,k)*X[i])
  def x4(i, j, p, q):
    idx = (i, j, p, q)
    pairs = [((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2)),((1,2),(0,3)),((1,3),(0,2)),((2,3),(0,1))]
    return (X[i]*X[j]*X[p]*X[q] - r2/7*sum(d(idx[P[0]],idx[P[1]])*X[idx[Q[0]]]*X[idx[Q[1]]] for P,Q in pairs)
            + r2**2/35*(d(i,j)*d(p,q)+d(i,p)*d(j,q)+d(i,q)*d(j,p)))
  ints = {
    'S.Y': (x2(0,0)-x2(2,2))*FS, 'S.V': (x2(1,1)-x2(2,2))*FS,
    'K.M': sum(x3(0,1,k)*FK[k] for k in range(3)),
    'AB.Y': sum((x4(0,0,p,q)-x4(2,2,p,q))*gV[p]*gV[q] for p in range(3) for q in range(3))/(4*PI),
    'VV.Y': (x2(0,0)-x2(2,2))*V**2,
  }
  fns = {k: sp.lambdify((x, y, z, R1, R2, v), e, modules='numpy', cse=True) for k, e in ints.items()}
  return fns, {a: tuple(float(c) for c in yp[a]) for a in (1, 2)}

# ---------- numerics
def gl(a, b, n):
  t, wt = np.polynomial.legendre.leggauss(n)
  return (a + b)/2 + (b - a)/2*t, (b - a)/2*wt
def chi(rho, r1, r2):
  s = np.clip((rho - r1)/(r2 - r1), 0, 1)
  f = lambda u: np.where(u > 0, np.exp(-1/np.where(u > 0, u, 1)), 0.0)
  return 1 - f(s)/(f(s) + f(1 - s))
def angles(nm, nph):
  mu, wm = np.polynomial.legendre.leggauss(nm)
  ph = 2*np.pi*np.arange(nph)/nph; wp = np.full(nph, 2*np.pi/nph)
  M, P = np.meshgrid(mu, ph, indexing='ij')
  W = np.outer(wm, wp)
  s = np.sqrt(1 - M**2)
  return np.stack([M, s*np.cos(P), s*np.sin(P)]), W

class Integrator:
  def __init__(self, fns, yp, rho1=0.2, rho2=0.4, R0=4.0):
    self.fns, self.yp, self.rho1, self.rho2, self.R0 = fns, yp, rho1, rho2, R0
  def F(self, key, X_, R1_, R2_, vv):
    return self.fns[key](X_[0], X_[1], X_[2], R1_, R2_, vv)
  def dist(self, X_, a):
    return np.sqrt(sum((X_[k] - self.yp[a][k])**2 for k in range(3)))
  def local(self, key, a, vv, N=64, nm=28, nph=24, rc=0.32):
    """Pf over the ball rho < rho1 about body a: Taylor coefficients of H = rho^5 int dOmega F, by a Cauchy sum"""
    n, W = angles(nm, nph)
    th = 2*np.pi*np.arange(N)/N
    rho = rc*np.exp(1j*th)
    H = np.zeros(N, complex)
    b = 3 - a
    for j, p in enumerate(rho):
      Xc = [self.yp[a][k] + p*n[k] for k in range(3)]
      # distance to the other body, analytic in p: sqrt(1 + 2 p n.(ya - yb) + p^2) with |ya - yb| = 1
      e = np.array(self.yp[a]) - np.array(self.yp[b])
      Rb = np.sqrt(1 + 2*p*(n[0]*e[0] + n[1]*e[1] + n[2]*e[2]) + p**2)
      Ra = p*np.ones_like(Rb)
      R1_, R2_ = (Ra, Rb) if a == 1 else (Rb, Ra)
      H[j] = p**5*np.sum(W*self.F(key, Xc, R1_, R2_, vv))
    h = np.fft.fft(H)/N/rc**np.arange(N)            # H = sum h_k rho^k
    h = h.real
    tot, logc = 0.0, h[2]
    for k in range(N//2):
      if k != 2:
        tot += h[k]*self.rho1**(k - 2)/(k - 2)       # Pf int_0^rho1 rho^(k-3)
    return tot + logc*np.log(self.rho1), logc, h[N//2 - 4:N//2]
  def shell(self, key, a, vv, nr=20, nm=32, nph=24):
    n, W = angles(nm, nph)
    tot = 0.0
    for (lo, hi) in [(self.rho1, (self.rho1 + self.rho2)/2), ((self.rho1 + self.rho2)/2, self.rho2)]:
      rs, wr = gl(lo, hi, nr)
      for p, wp in zip(rs, wr):
        Xc = [self.yp[a][k] + p*n[k] for k in range(3)]
        R1_, R2_ = self.dist(Xc, 1), self.dist(Xc, 2)
        tot += wp*p**2*np.sum(W*chi(p, self.rho1, self.rho2)*self.F(key, Xc, R1_, R2_, vv))
    return tot
  def middle(self, key, vv, nr=24, npanel_r=48, nm=24, npanel_m=24, nph=64):
    rs, wr = [], []
    edges = np.linspace(0, self.R0, npanel_r + 1)
    for lo, hi in zip(edges[:-1], edges[1:]):
      p_, w_ = gl(lo, hi, nr); rs.append(p_); wr.append(w_)
    rs = np.concatenate(rs); wr = np.concatenate(wr)
    mus, wms = [], []
    edges = np.linspace(-1, 1, npanel_m + 1)
    for lo, hi in zip(edges[:-1], edges[1:]):
      p_, w_ = gl(lo, hi, nm); mus.append(p_); wms.append(w_)
    mus = np.concatenate(mus); wms = np.concatenate(wms)
    ph = 2*np.pi*np.arange(nph)/nph
    tot = 0.0
    for r_, w_ in zip(rs, wr):
      M, P = np.meshgrid(mus, ph, indexing='ij')
      s = np.sqrt(1 - M**2)
      Xc = [r_*M, r_*s*np.cos(P), r_*s*np.sin(P)]
      R1_, R2_ = self.dist(Xc, 1), self.dist(Xc, 2)
      cut = 1 - chi(R1_, self.rho1, self.rho2) - chi(R2_, self.rho1, self.rho2)
      val = np.where(cut > 0, self.F(key, Xc, R1_, R2_, vv), 0.0)*cut
      tot += w_*r_**2*np.sum(val*wms[:, None])*(2*np.pi/nph)
    return tot
  def far(self, key, vv, N=64, nm=28, nph=24, tc=1.4):
    """FP over r > R0: r = R0/t, Laurent coefficients of t^2 J(t), J = r^2 int dOmega F, by a Cauchy sum"""
    n, W = angles(nm, nph)
    th = 2*np.pi*np.arange(N)/N
    T = tc*np.exp(1j*th)
    Q = np.zeros(N, complex)
    for j, t in enumerate(T):
      r = self.R0/t
      Xc = [r*n[k] for k in range(3)]
      Rr = {}
      for a in (1, 2):
        ya = self.yp[a]
        Rr[a] = r*np.sqrt(1 - 2*(n[0]*ya[0] + n[1]*ya[1] + n[2]*ya[2])/r + (ya[0]**2 + ya[1]**2 + ya[2]**2)/r**2)
      Q[j] = t**2*r**2*np.sum(W*self.F(key, Xc, Rr[1], Rr[2], vv))
    q = (np.fft.fft(Q)/N/tc**np.arange(N)).real
    tot, logc = 0.0, q[3]
    for k in range(N//2):
      if k != 3:
        tot += q[k]/(k - 3)
    return self.R0*tot, self.R0*logc, q[N//2 - 4:N//2]
  def total(self, key, vv, verbose=False):
    loc = [self.local(key, a, vv) for a in (1, 2)]
    sh = [self.shell(key, a, vv) for a in (1, 2)]
    mid = self.middle(key, vv)
    fr = self.far(key, vv)
    if verbose:
      print('   %s v=%g: local %s %s | logs %.2e %.2e (far %.2e) | shells %.6f %.6f | middle %.8f | far %.8f' % (
        key, vv, '%.8f' % loc[0][0], '%.8f' % loc[1][0], loc[0][1], loc[1][1], fr[1], sh[0], sh[1], mid, fr[0]),
        flush=True)
    return loc[0][0] + loc[1][0] + sh[0] + sh[1] + mid + fr[0], (loc[0][1], loc[1][1], fr[1])


#----- the assembly

def fieldPieces(X1v, scale, say):
  fns, yp = build(X1v)
  I = Integrator(fns, yp)
  mid = I.middle
  I.middle = lambda key, vv: mid(key, vv, nr=int(24*scale), npanel_r=int(48*scale), nm=int(24*scale),
                                 npanel_m=int(24*scale), nph=int(64*scale))
  val, logs = {}, []
  for key, vv in [('S.Y', 0.0), ('S.Y', 1.0), ('S.V', 1.0), ('K.M', 1.0), ('AB.Y', 0.0), ('VV.Y', 0.0)]:
    t, lg = I.total(key, vv)
    val[(key, vv)] = t
    logs += list(lg)
  S0 = val[('S.Y', 0.0)]
  c2 = val[('S.Y', 1.0)] - S0
  P = {'field S': ((sp.Float(S0) + w**2*sp.Float(c2), sp.Float(val[('S.V', 1.0)]), 0), 0, eps**2),
       'field Sigma_k': ((0, 0, 2*sp.Float(val[('K.M', 1.0)])), 1, -R(20, 21)*eps**2),
       'field Sigma_ab': ((sp.Float(val[('AB.Y', 0.0)]), 0, 0), 2, R(5, 54)*eps**2),
       'field V^2': ((sp.Float(val[('VV.Y', 0.0)]), 0, 0), 2, -eps**2/(2*sp.pi))}
  return P, max(abs(q) for q in logs)


def coefficients(X1v, scale, say):
  P, lg = fieldPieces(X1v, scale, say)
  X1r = sp.nsimplify(X1v)
  comp = {k: (tuple(sp.sympify(c).subs(X1, X1r) for c in val[0]), val[1], val[2]) for k, val in pieces.items()}
  comp.update(P)
  nuv = X1r*(1 - X1r)
  tot = [0, 0, 0]
  for c, n, f in comp.values():
    dc = ddt(c, n)
    for i in range(3):
      tot[i] += f*dc[i]
  orbit = {w: sp.sqrt(1 + (-3 + nuv)*g + (6 + R(41, 4)*nuv + nuv**2)*g**2), eps: g}   #eq. 373
  A = sp.series(sp.expand(tot[0]/nuv).subs(orbit), g, 0, 3).removeO()
  Bc = sp.series(sp.expand(tot[1]/nuv/eps).subs(orbit), g, 0, 2).removeO()
  Mc = sp.series(sp.expand(tot[2]/nuv).subs(orbit), g, 0, 3).removeO()
  return float(nuv), float(A.coeff(g, 2)), float(Bc.coeff(g, 1)), float(sp.Abs(Mc.coeff(g, 2))), lg


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks',
                        'secondOrderQuadrupoleAny_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  ratios = [float(q) for q in os.environ.get('RATIOS', '0.5 0.6 0.7 0.85').split()]
  scale = float(os.environ.get('SCALE', '1'))
  lines = ['SECOND-ORDER QUADRUPOLE FOR ANY MASS RATIO (step W3 of notes/second-order-waves.md): I_ij from the source '
           'densities of step W2 by Theorem 7 of Blanchet\'s review',
           'method: the bodies\' terms exact (sympy); the field\'s terms numerical: Hadamard partie finie in balls rho < '
           '0.2 about the bodies and the finite part outside r = 4, both from Cauchy sums (64 points, 28 x 24 angles), '
           'a smooth partition between (rho 0.2 to 0.4), Gauss-Legendre in spherical coordinates about the centre of '
           'mass (%d x %d in r, %d x %d in cos theta, %d in phi)' % (int(48*scale), int(24*scale), int(24*scale),
                                                                    int(24*scale), int(64*scale)), '']
  def say(t):
    lines.append(t)
    print(t, flush=True)
  A1, B0 = None, None
  say('THE FIRST ORDER (exact, the bodies only): A at g, B at g^0, for any X1')
  Aall, Ball, Mall = assemblePieces()
  say('  A1 = %s   B0 = %s   (the review: -1/42 - 13nu/14 and 11/21 - 11nu/7, nu = X1 (1 - X1))' % (
      sp.factor(Aall.coeff(g, 1)), sp.factor(Ball.coeff(g, 0))))
  say('  difference from the review: %s, %s' % (
      sp.simplify(Aall.coeff(g, 1).subs(nu, X1*(1 - X1)) - (-R(1, 42) - R(13, 14)*X1*(1 - X1))),
      sp.simplify(Ball.coeff(g, 0).subs(nu, X1*(1 - X1)) - (R(11, 21) - R(11, 7)*X1*(1 - X1)))))
  say('')
  say('THE SECOND ORDER: A at g^2 and B at g, with the field\'s terms numerical')
  say('  %-6s %-7s %-14s %-14s %-10s %-14s %-14s %-10s %s' % ('X1', 'nu', 'A2', 'review', 'diff', 'B1', 'review',
                                                             'diff', 'largest log'))
  rows = []
  for X1v in ratios:
    t0 = time.time()
    nuv, A2, B1, M2, lg = coefficients(X1v, scale, say)
    A2t = -461/1512 - 18395*nuv/1512 - 241*nuv**2/1512
    B1t = 1607/378 - 1681*nuv/378 + 229*nuv**2/378
    rows.append((nuv, A2, B1))
    say('  %-6.3f %-7.4f %-14.9f %-14.9f %-10.1e %-14.9f %-14.9f %-10.1e %.0e   (%.0fs)' % (
        X1v, nuv, A2, A2t, A2 - A2t, B1, B1t, B1 - B1t, lg, time.time() - t0))
  if len(rows) >= 2:
    #fit the nu and nu^2 coefficients, with the nu -> 0 values fixed at the test-mass study's exact ones
    Mx = np.array([[r[0], r[0]**2] for r in rows])
    a = np.linalg.lstsq(Mx, np.array([r[1] + 461/1512 for r in rows]), rcond=None)[0]
    b = np.linalg.lstsq(Mx, np.array([r[2] - 1607/378 for r in rows]), rcond=None)[0]
    say('')
    say('FITTED IN nu (with the nu -> 0 values from the test-mass study, -461/1512 and 1607/378):')
    say('  A2: nu %.5f (review -18395/1512 = %.5f), nu^2 %.5f (review -241/1512 = %.5f)' % (
        a[0], -18395/1512, a[1], -241/1512))
    say('  B1: nu %.5f (review -1681/378 = %.5f), nu^2 %.5f (review 229/378 = %.5f)' % (
        b[0], -1681/378, b[1], 229/378))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


def assemblePieces():
  tot = [0, 0, 0]
  for c, n, f in pieces.values():
    dc = ddt(c, n)
    for i in range(3):
      tot[i] += f*dc[i]
  mu_ = X1*X2
  orbit = {w: sp.sqrt(1 + (-3 + nu)*g + (6 + R(41, 4)*nu + nu**2)*g**2), eps: g}
  A = sp.series(sp.expand(tot[0]/mu_).subs(orbit), g, 0, 3).removeO()
  Bc = sp.series(sp.expand(tot[1]/mu_/eps).subs(orbit), g, 0, 2).removeO()
  return A, Bc, None


if __name__ == '__main__':
  with np.errstate(all='ignore'):
    main()
