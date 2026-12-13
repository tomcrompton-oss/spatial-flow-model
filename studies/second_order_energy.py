"""
step C of notes/second-order-design.md: what the field-stress part of space does to a circular orbit's energy at the
second order beyond Newton

steps A and B found that general relativity's space at c^-4 has a part, from 4 W_ij, that no change of coordinates or
rescaling removes, and that the model's flow does not make; the field the model carries has it, exactly, in its near
zone. that part is the transverse-traceless (TT) part of space at c^-4, h_TT = 4 W^TT/c^4 (ADM's h^TT_(4)). without it,
space is conformally flat at that order: Isenberg, Wilson and Mathews' approximation (IWM). the energy that drops out
with it is the TT field's, eliminated (its field equation solved and put back), in ADM's Hamiltonian:

  H_TT = (1/2) integral h J^TT,   J = -(1/2) S,   S_ij = sum m v_i v_j delta + d_i U d_j U/(4 pi G)
  (the TT field's energy density is c^4 (grad h)^2/(64 pi G), and its coupling to a body -h_ij p_i p_j/(2m); with these
  the field equation gives h = 4 W^TT, which checks both)

so H_TT = -(4 pi G/c^4) Q(S, S), Q(X, Y) = integral d^3k/(2 pi)^3 X(k)* Pi Y(k)/k^2, Pi the TT projector. each body's
own field stress, d U_a d U_a, has a transform built of delta_ij and k_i k_j alone, which Pi removes. each body alone is
dropped (it is part of its mass). what is left:

  Q = 2 Q(A1, A2) + 2 Q(A1, Cx) + 2 Q(A2, Cx) + Q(Cx, Cx)
  A_a = m_a v_a v_a delta_a,  Cx = (d_i U1 d_j U2 + d_j U1 d_i U2)/(4 pi G)

Q(A_a, .) uses the TT kernel in space, K_ijkl(r) = Pi/k^2 transformed, from k k/k^4 -> (delta - n n)/(8 pi r) and
k k k k/k^6 -> d^4 (r^3/(96 pi)). Q(Cx, Cx) uses Cx's divergence, d_j Cx_ij = d_i D + f_i with D = grad U1 . grad U2/(4 pi G)
and f = -sum m_a a_a delta_a (the bodies' forces), which gives, with x Pi x = x:x - 2|x n|^2 + (n x n)^2 - (tr x - n x n)^2/2,

  Q(Cx, Cx) = integral Cx : W_cross/(4 pi G)                            (i)    W_cross: step B's closed form
            - (3/2) integral D (-lap)^-1 D                              (ii)   (-lap)^-1 D = -U1 U2/(8 pi G) + G m1 m2 (1/r1 + 1/r2)/(8 pi r12)
            + integral D sum_a m_a (a_a . n_a)/(8 pi)                    (iii)
            - r12 f^2/(2 pi) + r12 f^2/(16 pi)                         (iv, v) f = G m1 m2/r12^2

all are integrals of closed forms, done by quadrature in space: a smooth partition into a ball about each body (spherical
rings, symmetric through the body, so that the parts odd about it cancel, the principal value) and the rest (spherical
about the centre, out to infinity).

the energy: H_TT is already of the second order, so it is taken on Newton's circle. at fixed frequency a small change
dH in the Hamiltonian changes the circle's energy by dH - Omega d(dH)/d Omega (the circle extremises H - Omega J). with
dH = -H_TT = mu c^2 kappa x^3, the energy -(1/2) mu c^2 x [1 + e1 x + e2 x^2] gains 2 kappa in e2. so

  IWM's e2 = GR's e2 + 2 kappa,   kappa = -H_TT/(mu c^2 x^3) on the circle

GR's e2 = -27/8 + 19 nu/8 - nu^2/24 is checked here from ADM's two-body Hamiltonian at the second order (Schafer and
Jaranowski's review, eq 6.9), with the periastron's advance as a second check of it.

cases:
  literature  Damour, Jaranowski and Schafer (2000, gr-qc/9912092, eq 57) give Wilson and Mathews' truncated Hamiltonian,
            ADM's with h^TT = 0, at the second order: its difference from ADM's, term by term, against this study's parts;
            its circle's e2 and separation
  checks    the quadrature against two integrals known in closed form; the Hamiltonian against GR's e1, e2 and the
            periastron's k = 1 + 3x + (27/2 - 7 nu) x^2
  kappa     for four mass ratios, each part; then kappa = a nu + b nu^2 (fitted to two, checked on the others) and IWM's
            e2 against GR's
  the third way: with the carried field fed back, its near zone is 4 W^TT (step B), so H_TT is restored and the energy is
            GR's; stated, not computed again

units G = c = M = 1, separation 1, the bodies on the x axis about their centre of mass, moving along y on Newton's circle

run: python3 studies/second_order_energy.py     (a few minutes; needs sympy)
writes logs/modelChecks/secondOrderEnergy_<datetime>/summary.log
"""
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
import sympy as sp
from engine.logger import LOG_DIR

RATIOS = [1.0, 2.0, 4.0, 9.0]          #m1/m2
N_R, N_T, N_P = int(os.environ.get('ENERGY_NR', 48)), int(os.environ.get('ENERGY_NT', 48)), int(os.environ.get('ENERGY_NP', 96))
BALL = 0.2                             #each body's ball: the partition is 1 inside BALL, 0 beyond 2 BALL

X3 = sp.symbols('x y z', real=True)


def smoothStep(t):
  """1 for t <= 1, 0 for t >= 2, smooth (every derivative) between"""
  t = np.clip(t - 1, 0, 1)
  a = np.where(t < 1, np.exp(-1/np.maximum(1 - t, 1e-300)), 0.0)
  b = np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0.0)
  return a/(a + b)


def gauss(n, a, b):
  x, w = np.polynomial.legendre.leggauss(n)
  return (b - a)/2*x + (a + b)/2, (b - a)/2*w


def sphere(nt, np_):
  """unit directions and weights: Gauss-Legendre in cos theta, even in phi (symmetric through the centre)"""
  c, wc = np.polynomial.legendre.leggauss(nt)
  p = 2*math.pi*(np.arange(np_) + 0.5)/np_
  C, P = np.meshgrid(c, p, indexing='ij')
  S = np.sqrt(1 - C*C)
  n = np.column_stack([(S*np.cos(P)).ravel(), (S*np.sin(P)).ravel(), C.ravel()])
  return n, (wc[:, None]*np.full(np_, 2*math.pi/np_)[None, :]).ravel()


def integrate(f, Y, chunk=200000):
  """the integral over all space of f (points (n, 3) -> values (n,) or (n, k)), singular at the bodies Y"""
  n, wn = sphere(N_T, N_P)
  total = 0.0
  def weights(P):
    return [smoothStep(np.linalg.norm(P - y, axis=1)/BALL) for y in Y]
  def run(P, w):
    out = 0.0
    for s in range(0, len(P), chunk):
      v = f(P[s:s + chunk])
      out = out + np.tensordot(w[s:s + chunk], v, axes=(0, 0))
    return out
  #the balls: rings about each body
  for k, y in enumerate(Y):
    for lo, hi in ((0.0, BALL), (BALL, 2*BALL)):
      r, wr = gauss(N_R, lo, hi)
      P = (y[None, None, :] + r[:, None, None]*n[None, :, :]).reshape(-1, 3)
      w = (wr[:, None]*r[:, None]**2*wn[None, :]).ravel()*weights(P)[k]
      total = total + run(P, w)
  #the rest: about the centre, out to infinity (r = t/(1 - t) beyond 2)
  pieces = [gauss(2*N_R, 0.0, 1.0), gauss(2*N_R, 1.0, 2.0)]
  t, wt = gauss(N_R, 2/3, 1.0)
  pieces.append((t/(1 - t), wt/(1 - t)**2))
  for r, wr in pieces:
    P = (r[:, None, None]*n[None, :, :]).reshape(-1, 3)
    w = (wr[:, None]*r[:, None]**2*wn[None, :]).ravel()
    ws = weights(P)
    w = w*(1 - ws[0] - ws[1])
    total = total + run(P, w)
  return total


def ttKernel():
  """K_ijkl(d) = Pi/k^2 in space, as a numpy function of d (n, 3) -> (n, 3, 3, 3, 3)"""
  r = sp.sqrt(sum(v*v for v in X3))
  d = sp.diff
  k2 = 1/(4*sp.pi*r)
  kk = [[d(r, X3[a], X3[b])/(8*sp.pi) for b in range(3)] for a in range(3)]
  r3 = r**3/(96*sp.pi)
  K = {}
  dl = lambda a, b: 1 if a == b else 0
  for i in range(3):
    for j in range(3):
      for k in range(3):
        for l in range(3):
          e = sp.Rational(1, 2)*(dl(i, k)*dl(j, l) + dl(i, l)*dl(j, k) - dl(i, j)*dl(k, l))*k2
          e -= sp.Rational(1, 2)*(dl(i, k)*kk[j][l] + dl(j, l)*kk[i][k] + dl(i, l)*kk[j][k] + dl(j, k)*kk[i][l])
          e += sp.Rational(1, 2)*(dl(i, j)*kk[k][l] + dl(k, l)*kk[i][j])
          e += sp.Rational(1, 2)*d(r3, X3[i], X3[j], X3[k], X3[l])
          K[i, j, k, l] = sp.lambdify(X3, sp.simplify(e), 'numpy')
  def kernel(D):
    out = np.empty((len(D), 3, 3, 3, 3))
    for (i, j, k, l), f in K.items():
      out[:, i, j, k, l] = f(D[:, 0], D[:, 1], D[:, 2])
    return out
  return kernel


def crossW(m1, m2, y1, y2):
  """step B's closed form for W_cross_ij (G = 1), as a numpy function of points (n, 3) -> (n, 3, 3)"""
  a = sp.symbols('a0:3', real=True)
  b = sp.symbols('b0:3', real=True)
  r1 = sp.sqrt(sum((X3[i] - a[i])**2 for i in range(3)))
  r2 = sp.sqrt(sum((X3[i] - b[i])**2 for i in range(3)))
  r12 = sp.sqrt(sum((a[i] - b[i])**2 for i in range(3)))
  g = sp.log(r1 + r2 + r12)
  at = dict(zip(a + b, list(y1) + list(y2)))
  fs = [[sp.lambdify(X3, (-m1*m2*(sp.diff(g, a[i], b[j]) + sp.diff(g, a[j], b[i]))).subs(at), 'numpy')
         for j in range(3)] for i in range(3)]
  def W(P):
    out = np.empty((len(P), 3, 3))
    for i in range(3):
      for j in range(3):
        out[:, i, j] = fs[i][j](P[:, 0], P[:, 1], P[:, 2])
    return out
  return W


class Binary:
  def __init__(self, ratio):
    self.m1, self.m2 = ratio/(1 + ratio), 1/(1 + ratio)
    self.nu = self.m1*self.m2
    self.y1, self.y2 = np.array([self.m2, 0.0, 0.0]), np.array([-self.m1, 0.0, 0.0])
    self.v1, self.v2 = np.array([0.0, self.m2, 0.0]), np.array([0.0, -self.m1, 0.0])
    self.a1, self.a2 = np.array([-self.m2, 0.0, 0.0]), np.array([self.m1, 0.0, 0.0])

  def grads(self, P):
    out = []
    for m, y in ((self.m1, self.y1), (self.m2, self.y2)):
      d = P - y
      r = np.linalg.norm(d, axis=1)
      out.append((-m*d/r[:, None]**3, m/r, d/r[:, None]))      #grad U, U, n
    return out

  def Cx(self, P):
    (g1, _, _), (g2, _, _) = self.grads(P)
    return (g1[:, :, None]*g2[:, None, :] + g2[:, :, None]*g1[:, None, :])/(4*math.pi)

  def D(self, P):
    (g1, _, _), (g2, _, _) = self.grads(P)
    return np.einsum('ni,ni->n', g1, g2)/(4*math.pi)


def parts(b, kernel, W):
  """the parts of Q for binary b"""
  Y = [b.y1, b.y2]
  out = {}
  out['A1 A2'] = b.m1*b.m2*np.einsum('i,j,ijkl,k,l->', b.v1, b.v1, kernel((b.y1 - b.y2)[None])[0], b.v2, b.v2)
  for name, m, y, v in (('A1 Cx', b.m1, b.y1, b.v1), ('A2 Cx', b.m2, b.y2, b.v2)):
    vv = m*np.outer(v, v)
    out[name] = integrate(lambda P: np.einsum('ij,nijkl,nkl->n', vv, kernel(y - P), b.Cx(P)), Y)
  out['(i)'] = integrate(lambda P: np.einsum('nij,nij->n', b.Cx(P), W(P))/(4*math.pi), Y)
  def phiD(P):
    (_, U1, _), (_, U2, _) = b.grads(P)
    return -U1*U2/(8*math.pi) + b.m1*b.m2*(1/np.linalg.norm(P - b.y1, axis=1) + 1/np.linalg.norm(P - b.y2, axis=1))/(8*math.pi)
  out['(ii)'] = -1.5*integrate(lambda P: b.D(P)*phiD(P), Y)
  def iii(P):
    (_, _, n1), (_, _, n2) = b.grads(P)
    return b.D(P)*(b.m1*(n1 @ b.a1) + b.m2*(n2 @ b.a2))/(8*math.pi)
  out['(iii)'] = integrate(iii, Y)
  F = b.m1*b.m2
  out['(iv, v)'] = -F*F/(2*math.pi) + F*F/(16*math.pi)
  out['Q'] = 2*out['A1 A2'] + 2*out['A1 Cx'] + 2*out['A2 Cx'] + out['(i)'] + out['(ii)'] + out['(iii)'] + out['(iv, v)']
  out['kappa'] = 4*math.pi*out['Q']/b.nu
  return out


nu, r, p, pr, e, j, X = sp.symbols('nu r p p_r epsilon j X', positive=True)
H2 = {   #the reduced Hamiltonians' second-order parts (G = M = 1, H/mu), in ADM's coordinates
  'ADM': ((1 - 5*nu + 5*nu**2)*p**6/16 + ((5 - 20*nu - 3*nu**2)*p**4 - 2*nu**2*pr**2*p**2 - 3*nu**2*pr**4)/(8*r)
          + ((5 + 8*nu)*p**2 + 3*nu*pr**2)/(2*r**2) - (1 + 3*nu)/(4*r**3)),        #Schafer and Jaranowski's review, eq 6.9
  'WM': ((1 - 5*nu + 5*nu**2)*p**6/16 + sp.Rational(5, 8)*(1 - 4*nu)*p**4/r + ((10 + 19*nu)*p**2 - 3*nu*pr**2)/(4*r**2)
         - (1 + nu)/(4*r**3)),     #Wilson and Mathews' truncation, h^TT = 0: Damour, Jaranowski and Schafer 2000, eq 57
}


def hamiltonianChecks(which='ADM', periastron=True):
  """e1, e2, the separation r x = 1 + r1 x + r2 x^2 at frequency x, and (if asked) the periastron's k, from a reduced
  two-body Hamiltonian (e counts c^-2)"""
  H = (p**2/2 - 1/r + e*((3*nu - 1)*p**4/8 - ((3 + nu)*p**2 + nu*pr**2)/(2*r) + 1/(2*r**2)) + e**2*H2[which])
  Hc = H.subs(pr, 0).subs(p, j/r)
  a1, a2, b1, b2 = sp.symbols('a1 a2 b1 b2')
  R = j**2 + e*a1 + e**2*a2
  eq = sp.expand(sp.series(sp.diff(Hc, r).subs(r, R), e, 0, 3).removeO())
  s = {}
  for k, a in ((1, a1), (2, a2)):
    s[a] = sp.solve(eq.coeff(e, k).subs(s), a)[0]
  E = sp.series(Hc.subs(r, R.subs(s)), e, 0, 3).removeO()
  Om = sp.diff(E, j)
  J = X**sp.Rational(-1, 2)*(1 + e*b1*X + e**2*b2*X**2)
  eq = sp.expand(sp.simplify(sp.series(Om.subs(j, J)**sp.Rational(2, 3) - X, e, 0, 3).removeO()))
  s2 = {}
  for k, b in ((1, b1), (2, b2)):
    s2[b] = sp.solve(eq.coeff(e, k).subs(s2), b)[0]
  Ex = sp.expand(sp.series(E.subs(j, J.subs(s2)), e, 0, 3).removeO()/(-X/2))
  es = [sp.factor(Ex.coeff(e, k)/X**k) for k in (1, 2)]
  rx = sp.expand(sp.series((R.subs(s)).subs(j, J.subs(s2))*X, e, 0, 3).removeO())
  rs = [sp.factor(rx.coeff(e, k)/X**k) for k in (1, 2)]
  if not periastron:
    return es, rs, None
  #the periastron: k = Omega_phi/Omega_r for near-circular orbits, from the radial oscillation's frequency
  Hp = H.subs(p, sp.sqrt(pr**2 + j**2/r**2))
  rc = R.subs(s)
  d2 = sp.diff(Hp, r, 2).subs(pr, 0)
  dpp = sp.diff(Hp, pr, 2).subs(pr, 0)
  wr2 = sp.series((d2*dpp).subs(r, rc), e, 0, 3).removeO()
  wphi = sp.series(sp.diff(Hp, j).subs(pr, 0).subs(r, rc), e, 0, 3).removeO()
  k2 = sp.series((wphi**2/wr2).subs(j, J.subs(s2)), e, 0, 3).removeO()
  kx = sp.expand(sp.series(sp.sqrt(k2), e, 0, 3).removeO())
  ks = [sp.factor(kx.coeff(e, k)/X**k) for k in (1, 2)]
  return es, rs, ks


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderEnergy_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['SECOND-ORDER ENERGY (step C of notes/second-order-design.md): the TT part of space at c^-4 and a circle\'s '
           'energy', 'method: quadrature in space, %d Gauss-Legendre points a radial piece, rings of %d x %d; '
           'no time step or integrator' % (N_R, N_T, N_P), '']
  def say(s):
    lines.append(s)
    print(s, flush=True)
  es, rs, ks = hamiltonianChecks()
  say('CHECKS')
  say('  ADM\'s Hamiltonian: e1 = %s (GR -3/4 - nu/12), e2 = %s (GR -27/8 + 19 nu/8 - nu^2/24)' % tuple(es))
  say('  the periastron: k = 1 + (%s) x + (%s) x^2 (GR 3 and 27/2 - 7 nu)' % tuple(ks))
  b = Binary(2.0)
  Y = [b.y1, b.y2]
  got = integrate(b.D, Y)
  say('  quadrature: integral of grad U1 . grad U2/(4 pi) = %.10f (exact m1 m2/r12 = %.10f)' % (got, b.m1*b.m2))
  got = integrate(lambda P: b.Cx(P).reshape(-1, 9), Y).reshape(3, 3)
  say('  quadrature: integral of Cx = diag(%.10f, %.10f, %.10f) (exact m1 m2 (delta - n n)/r12: 0, %.10f, %.10f)'
      % (got[0, 0], got[1, 1], got[2, 2], b.m1*b.m2, b.m1*b.m2))
  say('')
  kernel = ttKernel()
  say('KAPPA, the TT part\'s energy on the circle, -H_TT/(mu x^3) = 4 pi Q/nu, and its parts (each Q part as it enters)')
  names = ['A1 A2', 'A1 Cx', 'A2 Cx', '(i)', '(ii)', '(iii)', '(iv, v)']
  say('  %-10s %-8s %s   %s' % ('m1/m2', 'nu', '  '.join('%10s' % s for s in names), 'kappa'))
  rows, groups = [], []
  for ratio in RATIOS:
    b = Binary(ratio)
    W = crossW(b.m1, b.m2, b.y1, b.y2)
    q = parts(b, kernel, W)
    rows.append((b.nu, q['kappa']))
    g = 4*math.pi/b.nu
    groups.append((2*q['A1 A2']*g, 2*(q['A1 Cx'] + q['A2 Cx'])*g, (q['(i)'] + q['(ii)'] + q['(iii)'] + q['(iv, v)'])*g))
    say('  %-10g %-8.5f %s   %.8f' % (ratio, b.nu, '  '.join('%10.6f' % (q[s]*(2 if s in ('A1 A2', 'A1 Cx', 'A2 Cx') else 1))
                                                              for s in names), q['kappa']))
  nus = np.array([r[0] for r in rows])
  ks_ = np.array([r[1] for r in rows])
  A = np.column_stack([nus, nus**2])
  coef = np.linalg.solve(A[[0, 3]], ks_[[0, 3]])
  say('  kappa = a nu + b nu^2 from the first and last: a = %.6f, b = %.6f; the others off by %s'
      % (coef[0], coef[1], ', '.join('%.1e' % v for v in (A @ coef - ks_)[1:3])))
  say('')
  say('THE ENERGY\'S x^2 COEFFICIENT, e2, in E = -(1/2) mu c^2 x [1 + e1 x + e2 x^2]')
  for nv in (0.25, 0.16, 0.0):
    gr = -27/8 + 19*nv/8 - nv*nv/24
    k = coef[0]*nv + coef[1]*nv*nv
    say('  nu = %.2f   GR %.6f   without the TT part (IWM, the model as it stands) %.6f   with the carried field fed '
        'back %.6f' % (nv, gr, gr + 2*k, gr))
  say('')
  say('AGAINST THE LITERATURE: Wilson and Mathews\' truncated Hamiltonian (Damour, Jaranowski and Schafer 2000, eq 57)')
  diff = sp.expand((H2['WM'] - H2['ADM']).subs(pr, 0))
  say('  H_WM - H_ADM on circles (p_r = 0): %s' % diff)
  say('  this study\'s parts as -H_TT/mu: matter-matter %s p^4/r, matter-stress %s p^2/r^2, stress-stress %s/r^3'
      % tuple('%.6f nu + %.6f nu^2' % tuple(np.linalg.solve(A[[0, 3]], np.array([g[i] for g in groups])[[0, 3]]))
              for i in range(3)))
  esW, rsW, _ = hamiltonianChecks('WM', periastron=False)
  pw = sp.Poly(sp.expand(esW[1]), nu)
  say('  from it: e2 = %s = %.6f + %.6f nu + %.6f nu^2; this study\'s GR e2 + 2 kappa = -3.375 + %.6f nu + %.6f nu^2'
      % (sp.factor(esW[1]), float(pw.coeff_monomial(1)), float(pw.coeff_monomial(nu)),
         float(pw.coeff_monomial(nu**2)), 19/8 + 2*coef[0], -1/24 + 2*coef[1]))
  say('  the separation at a given frequency, r x = 1 + r1 x + r2 x^2: GR r2 = %s, WM r2 = %s, shift %s'
      % (rs[1], rsW[1], sp.factor(rsW[1] - rs[1])))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
