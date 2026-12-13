"""
the waves' flux of a circular binary at the second order beyond Newton (notes/second-order-waves.md, step W1):
general relativity's, rebuilt from its pieces, and split by where each part of it comes from

general relativity's flux for circles is F = (32/5)(c^5/G) nu^2 x^5 [1 + f1 x + 4 pi x^(3/2) + f2 x^2 + ...], with
f1 = -1247/336 - 35 nu/12 and f2 = -44711/9072 + 9271 nu/504 + 65 nu^2/18 (Blanchet's review, arXiv:1310.1528 v6,
eq. 483). here it is rebuilt from the review's pieces (equation numbers of that version):
  the flux in the source moments (457): G/c^5 { (1/5) I3_ij^2 + c^-2 [ (1/189) I4_ijk^2 + (16/45) J3_ij^2 ]
                                               + c^-4 [ (1/9072) I5_ijkl^2 + (1/84) J4_ijk^2 ] }   (In: n-th rate)
  the circle's moments, to the order each needs (448)-(454):
    I_ij   = mu (A x<ij> + B r^2/c^2 v<ij>),  A = 1 + g (-1/42 - 13 nu/14) + g^2 (-461/1512 - 18395 nu/1512
             - 241 nu^2/1512),  B = 11/21 - 11 nu/7 + g (1607/378 - 1681 nu/378 + 229 nu^2/378)
    I_ijk  = -mu Delta (D x<ijk> + F r^2/c^2 v<ij x k>),  D = 1 - g nu,  F = 1 - 2 nu
    J_ij   = -mu Delta H L<i x j>,  H = 1 + g (67/28 - 2 nu/7),  L = x cross v
    I_ijkl = mu (1 - 3 nu) x<ijkl>,  J_ijk = mu (1 - 3 nu) eps_ab<i x_jk> a v_b
  the orbit (373): Omega^2 = G m/r^3 [1 + (-3 + nu) g + (6 + 41 nu/4 + nu^2) g^2],  g = G m/(r c^2)
the tail, 4 pi x^(3/2), is at 1.5PN and has no part at x^2. the radiation reaction's part of I_ij (C) and the terms
the review lists beyond these orders enter the flux after x^2

the split. the x^2 coefficient is built up by switching the pieces on one at a time (as wave_field_pn.py does for the
x term): each part is what it adds. the parts are named for what the model needs to make each of them its own

run: python3 studies/second_order_flux.py     (a few seconds; needs sympy)
writes logs/modelChecks/secondOrderFlux_<datetime>/summary.log
"""
import itertools
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import sympy as sp
from engine.logger import LOG_DIR

R = sp.Rational
nu, x, t, eps = sp.symbols('nu x t epsilon', positive=True)   #eps = 1/c^2 (G = m = 1)
DELTA2 = 1 - 4*nu                                              #Delta^2


def stf(T):
  """the symmetric trace-free part of a rank-n array (sympy, 3 dims)"""
  n = len(T.shape)
  idx = list(itertools.product(range(3), repeat=n))
  sym = sp.MutableDenseNDimArray.zeros(*([3]*n))
  perms = list(itertools.permutations(range(n)))
  for I in idx:
    sym[I] = sum(T[tuple(I[p] for p in perm)] for perm in perms)/len(perms)
  #remove traces: for rank <= 4 the formulas below are enough (rank 2, 3, 4)
  d = lambda a, b: 1 if a == b else 0
  out = sp.MutableDenseNDimArray.zeros(*([3]*n))
  if n == 2:
    tr = sum(sym[k, k] for k in range(3))
    for i, j in idx:
      out[i, j] = sym[i, j] - d(i, j)*tr/3
  elif n == 3:
    tr = [sum(sym[k, k, i] for k in range(3)) for i in range(3)]
    for i, j, k in idx:
      out[i, j, k] = sym[i, j, k] - R(1, 5)*(d(i, j)*tr[k] + d(i, k)*tr[j] + d(j, k)*tr[i])
  elif n == 4:
    tr = [[sum(sym[k, k, i, j] for k in range(3)) for j in range(3)] for i in range(3)]
    tt = sum(tr[i][i] for i in range(3))
    for i, j, k, l in idx:
      out[i, j, k, l] = (sym[i, j, k, l]
                         - R(1, 7)*(d(i, j)*tr[k][l] + d(i, k)*tr[j][l] + d(i, l)*tr[j][k] + d(j, k)*tr[i][l]
                                    + d(j, l)*tr[i][k] + d(k, l)*tr[i][j])
                         + R(1, 35)*tt*(d(i, j)*d(k, l) + d(i, k)*d(j, l) + d(i, l)*d(j, k)))
  return out


def outer(*vs):
  n = len(vs)
  T = sp.MutableDenseNDimArray.zeros(*([3]*n))
  for I in itertools.product(range(3), repeat=n):
    T[I] = sp.Mul(*[vs[k][I[k]] for k in range(n)])
  return T


def flux(pieces):
  """F/F_N - 1 to x^2 (without the tail), with the pieces switched on: a set of names"""
  on = lambda name: 1 if name in pieces else 0
  #the orbit: r (as g = m/r c^2) at a given Omega; x = (m Omega)^(2/3) eps
  g = x*(1 + on('orbit1')*(1 - nu/3)*x + on('orbit2')*(1 - R(65, 12)*nu)*x**2)
  r = 1/(g/eps)                                                 #m/(r c^2) = g  ->  r = eps/g (G = m = 1)
  Om = (x/eps)**R(3, 2)
  n = [sp.cos(Om*t), sp.sin(Om*t), 0]
  lam = [-sp.sin(Om*t), sp.cos(Om*t), 0]
  X = [r*c for c in n]
  V = [r*Om*c for c in lam]
  Lv = [X[1]*V[2] - X[2]*V[1], X[2]*V[0] - X[0]*V[2], X[0]*V[1] - X[1]*V[0]]
  mu = nu
  A = 1 + on('quad1')*g*(-R(1, 42) - R(13, 14)*nu) + on('quad2')*g**2*(-R(461, 1512) - R(18395, 1512)*nu
                                                                       - R(241, 1512)*nu**2)
  B = on('quad1')*(R(11, 21) - R(11, 7)*nu) + on('quad2')*g*(R(1607, 378) - R(1681, 378)*nu + R(229, 378)*nu**2)
  Iij = stf(outer(X, X))*A*mu + stf(outer(V, V))*B*mu*r**2*eps
  D = 1 - on('odd1')*g*nu
  F = on('odd1')*(1 - 2*nu)
  H = 1 + on('odd1')*g*(R(67, 28) - R(2, 7)*nu)
  sumsq = lambda T: sum(T[I]**2 for I in itertools.product(range(3), repeat=len(T.shape)))
  def rate(T, k):
    return T.applyfunc(lambda f: sp.diff(f, t, k).subs(t, 0))
  F2 = R(1, 5)*sumsq(rate(Iij, 3))
  if on('odd0'):
    #the odd moments carry Delta: their squares carry Delta^2 = 1 - 4 nu, written in directly
    Iijk = stf(outer(X, X, X))*D + stf(outer(V, V, X))*F*r**2*eps
    Jij = stf(outer(Lv, X))*H
    F2 += eps*mu**2*DELTA2*(R(1, 189)*sumsq(rate(Iijk, 4)) + R(16, 45)*sumsq(rate(Jij, 3)))
  if on('high0'):
    Iijkl = stf(outer(X, X, X, X))*mu*(1 - 3*nu)
    E = sp.MutableDenseNDimArray.zeros(3, 3, 3)
    for i, j, k in itertools.product(range(3), repeat=3):
      E[i, j, k] = sum(sp.LeviCivita(a, b, i)*X[j]*X[k]*X[a]*V[b] for a in range(3) for b in range(3))
    Jijk = stf(E)*mu*(1 - 3*nu)
    F2 += eps**2*(R(1, 9072)*sumsq(rate(Iijkl, 5)) + R(1, 84)*sumsq(rate(Jijk, 4)))
  #G/c^5 F2 over (32/5) nu^2 x^5 c^5/G, with G = m = 1 and c^2 = 1/eps
  ratio = sp.series(sp.simplify(F2/(R(32, 5)*nu**2*x**5/eps**5)), x, 0, 3).removeO()
  return sp.expand(sp.simplify(ratio))


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderFlux_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['SECOND-ORDER FLUX (step W1 of notes/second-order-waves.md): general relativity\'s flux for circles, '
           'rebuilt from its pieces (Blanchet\'s review, arXiv:1310.1528 v6, eqs. 373, 448-457), and split',
           'method: sympy, exact; no step or integrator', '']
  def say(s):
    lines.append(s)
    print(s, flush=True)
  steps = [('the Newtonian quadrupole, on Newton\'s circle', set()),
           ('the orbit at the first order (Kepler\'s law)', {'orbit1'}),
           ('the quadrupole at the first order (A1, B0)', {'orbit1', 'quad1'}),
           ('the octupole and current quadrupole, Newtonian', {'orbit1', 'quad1', 'odd0'}),
           ('the orbit at the second order', {'orbit1', 'orbit2', 'quad1', 'odd0'}),
           ('the quadrupole at the second order (A2, B1)', {'orbit1', 'orbit2', 'quad1', 'quad2', 'odd0'}),
           ('the octupole and current quadrupole at the first order', {'orbit1', 'orbit2', 'quad1', 'quad2', 'odd0',
                                                                      'odd1'}),
           ('the hexadecapole and current octupole, Newtonian', {'orbit1', 'orbit2', 'quad1', 'quad2', 'odd0', 'odd1',
                                                               'high0'})]
  prev = (0, 0)
  say('PART BY PART: what each adds to the x and x^2 coefficients of F/F_N')
  results = []
  for label, pieces in steps:
    f = flux(pieces)
    c1, c2 = sp.simplify(f.coeff(x, 1)), sp.simplify(f.coeff(x, 2))
    d1, d2 = sp.factor(sp.simplify(c1 - prev[0])), sp.factor(sp.simplify(c2 - prev[1]))
    results.append((label, d1, d2))
    say('  %-58s x: %-26s x^2: %s' % (label, d1, d2))
    prev = (c1, c2)
  f1 = -R(1247, 336) - R(35, 12)*nu
  f2 = -R(44711, 9072) + R(9271, 504)*nu + R(65, 18)*nu**2
  say('')
  say('THE SUM')
  say('  x:   %s   (general relativity: %s; difference %s)' % (sp.expand(prev[0]), f1, sp.simplify(prev[0] - f1)))
  say('  x^2: %s   (general relativity: %s; difference %s)' % (sp.expand(prev[1]), f2, sp.simplify(prev[1] - f2)))
  say('')
  say('EQUAL MASSES (nu = 1/4): each part of f2')
  for label, d1, d2 in results:
    say('  %-58s %+.5f' % (label, float(d2.subs(nu, R(1, 4)))))
  say('  %-58s %+.5f' % ('f2', float(f2.subs(nu, R(1, 4)))))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
