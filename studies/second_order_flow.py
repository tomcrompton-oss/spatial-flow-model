"""
step E1 of notes/second-order-design.md: what the flow's rule asks of the flow at the second order beyond Newton, for
one body in a static tide

the setting is step A's: a body of mass m (U1 = m/r, G = c = 1) in a static tide U2 = T (2z^2 - x^2 - y^2), to first
order in T. general relativity's near-zone metric for it, in the harmonic slice, to the order the bodies' motion at the
second order needs, is (Blanchet's potentials, static)

  g_00 = -1 + 2V - 2V^2 + 8 (X + V^3/6),   g_ij = (1 + 2V + 2V^2) delta_ij + 4 W_ij,   V = U1 + U2
  lap W_ij = -d_i V d_j V,                 lap X = W_ij d_i d_j V                    (away from the body)

W and X are found here from these Poisson equations by matching coefficients (exactly, sympy), and the metric is then
checked to be vacuum: R_00 to c^-6 and R_ij to c^-4, at three points. this checks the metric, quoted from memory in
the note. the same check with W or X left out shows what each field equation demands

then the free-fall time, T' = t + S(x), from Hamilton and Jacobi's equation for observers falling from rest far away,
g^ij d_i S d_j S = 1/A - 1 (A = -g_00), solved order by order: S = S1 + S3 + S5 (orders c^-1, c^-3, c^-5 in the flow),
each one body's part (exact) plus a part in T, counted along the body's radial rays from the body (model 2.3's rule).
in that time the lapse is 1, the flow is u = -A grad S (lowered) and space is g_ij - A d_i S d_j S. S5 is the flow's
second correction, chi_4. its equation, 2 g^rr S1' S5' = source, has its source split by where each part comes from:
  local     the potentials V, V^2, V^3 and the flow's lower orders S1 and S3: products, as at the first order
  X         the c^-6 part of the clocks, from the field's energy (Poisson's equation)
  W         the field's stress, through g^ij (Poisson's equation; its TT part is the carried field's)

run: python3 studies/second_order_flow.py     (about a minute; needs sympy)
writes logs/modelChecks/secondOrderFlow_<datetime>/summary.log
"""
import itertools
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import sympy as sp
from engine.logger import LOG_DIR

x, y, z = X = sp.symbols('x y z', real=True)
r = sp.sqrt(x*x + y*y + z*z)
m, T, e = sp.symbols('m T epsilon', positive=True)
R = sp.Symbol('r', positive=True)
POINTS = ((2, 3, 6), (1, 4, 8), (6, 2, 9))     #r = 7, 9, 11: exact
U1, U2 = m/r, T*(2*z*z - x*x - y*y)
ANG = (2*z*z - x*x - y*y)/r**2                 #the tide's angular shape: 2 on the z axis


def lap(f):
  return sum(sp.diff(f, v, 2) for v in X)


def solvePoisson(src, terms):
  """a particular solution of lap f = src as a sum of the trial terms (exact): coefficient matching"""
  cs = sp.symbols('c0:%d' % len(terms))
  trial = sum(c*t for c, t in zip(cs, terms))
  resid = sp.together(sp.expand(lap(trial) - src))
  num = sp.expand(sp.fraction(resid)[0])
  num = sp.expand(num.subs(sp.sqrt(x*x + y*y + z*z), sp.Symbol('rr')))
  eqs = sp.Poly(num, x, y, z, sp.Symbol('rr')).coeffs()
  sol = sp.linsolve(eqs, cs)
  if not sol:
    raise ValueError('no solution in these terms')
  s = next(iter(sol))
  f = trial.subs(dict(zip(cs, s))).subs({c: 0 for c in cs})
  for p in POINTS:
    assert sp.simplify((lap(f) - src).subs(dict(zip(X, p)))) == 0
  return f


def monomials(deg, k):
  return [sp.Mul(*mono)/r**k for mono in itertools.combinations_with_replacement(X, deg)] if deg >= 0 else []


def fieldW():
  """W_ij: the body's own part (m^2) and its part in m T"""
  W = [[0]*3 for _ in range(3)]
  for i in range(3):
    for j in range(i, 3):
      own = solvePoisson(-sp.diff(U1, X[i])*sp.diff(U1, X[j]), [m*m*X[i]*X[j]/r**4, m*m*(1 if i == j else 0)/r**2])
      cross = solvePoisson(-(sp.diff(U1, X[i])*sp.diff(U2, X[j]) + sp.diff(U2, X[i])*sp.diff(U1, X[j])),
                           [m*T*t for t in monomials(4, 3) + monomials(2, 1) + monomials(0, -1)])
      W[i][j] = W[j][i] = own + cross
  return W


def fieldX(W):
  """X: lap X = W_ij d_i d_j V, its parts in m^3 and m^2 T"""
  src = sum(W[i][j]*sp.diff(U1 + U2, X[i], X[j]) for i in range(3) for j in range(3))
  src = sp.expand(src)
  own = src.subs(T, 0)
  cross = sp.expand(sp.diff(src, T).subs(T, 0))*T         #first order in T: W's part in m T against U2 is T^2
  Xo = solvePoisson(own, [m**3/r**3])
  Xc = solvePoisson(cross, [m*m*T*ANG])     #the tide's shape only: a constant m^2 T, a uniform change of the
                                            #clocks' rate, is the far bodies' to fix, and is left out
  return Xo + Xc


def firstOrderT(f):
  """f to first order in T"""
  return f.subs(T, 0) + T*sp.diff(f, T).subs(T, 0)


def metric(W, Xh, lw=1, lx=1):
  """A = -g_00 and g_ij, with the PN parameter e (m and T ~ e^2); lw, lx scale W and X (1: general relativity's)"""
  V = e*e*(U1 + U2)
  A = 1 - 2*V + 2*V**2 - 8*(lx*e**6*Xh + V**3/6)
  g = [[(1 + 2*V + 2*V**2)*(1 if i == j else 0) + 4*lw*e**4*W[i][j] for j in range(3)] for i in range(3)]
  return A, g


def trunc(f, n):
  """f as a polynomial in e (and to first order in T), terms to e^n"""
  f = sp.expand(f)
  return sum(f.coeff(e, k)*e**k for k in range(n + 1))


def ricci(A, g, p):
  """at the point p: R_00 = N lap_g N (to e^6) and R_ij = R_ij[g] - (D_i D_j N)/N (to e^4) of the static metric,
  each as a polynomial in e, first order in T (m = 1)"""
  at = dict(zip(X, p))
  a = A - 1
  N = 1 + a/2 - a**2/8 + a**3/16                 #sqrt(A) to e^6
  def val(f):
    return trunc(firstOrderT(sp.expand(f.subs(at).subs(m, 1))), 6)
  G = [[val(g[i][j]) for j in range(3)] for i in range(3)]
  dG = [[[val(sp.diff(g[i][j], X[k])) for k in range(3)] for j in range(3)] for i in range(3)]
  ddG = [[[[val(sp.diff(g[i][j], X[k], X[l])) for l in range(3)] for k in range(3)] for j in range(3)]
         for i in range(3)]
  Nv, dN = val(N), [val(sp.diff(N, v)) for v in X]
  ddN = [[val(sp.diff(N, X[i], X[j])) for j in range(3)] for i in range(3)]
  H = sp.Matrix(G) - sp.eye(3)
  inv = sp.eye(3) - H + H*H - H*H*H
  inv = inv.applyfunc(lambda f: trunc(f, 6))
  Gl = [[[(dG[k][j][i] + dG[k][i][j] - dG[i][j][k])/2 for j in range(3)] for i in range(3)] for k in range(3)]
  dGl = [[[[(ddG[k][j][i][l] + ddG[k][i][j][l] - ddG[i][j][k][l])/2 for l in range(3)] for j in range(3)]
          for i in range(3)] for k in range(3)]
  Gu = [[[sum(inv[k, q]*Gl[q][i][j] for q in range(3)) for j in range(3)] for i in range(3)] for k in range(3)]
  dinv = [[[-sum(inv[k, a1]*dG[a1][b][l]*inv[b, q] for a1 in range(3) for b in range(3)) for l in range(3)]
           for q in range(3)] for k in range(3)]
  dGu = [[[[sum(dinv[k][q][l]*Gl[q][i][j] + inv[k, q]*dGl[q][i][j][l] for q in range(3)) for l in range(3)]
           for j in range(3)] for i in range(3)] for k in range(3)]
  Ric = [[sum(dGu[k][i][j][k] - dGu[k][i][k][j] + sum(Gu[k][k][l]*Gu[l][i][j] - Gu[k][j][l]*Gu[l][i][k]
                                                      for l in range(3)) for k in range(3))
          for j in range(3)] for i in range(3)]
  DDN = [[ddN[i][j] - sum(Gu[k][i][j]*dN[k] for k in range(3)) for j in range(3)] for i in range(3)]
  R00 = trunc(Nv*sum(inv[i, j]*DDN[i][j] for i in range(3) for j in range(3)), 6)
  Rij = [[trunc(sp.expand(Ric[i][j] - DDN[i][j]*(1 - (Nv - 1) + (Nv - 1)**2)), 4) for j in range(3)]
         for i in range(3)]
  return R00, Rij


def largest(f):
  """the largest coefficient, with m = 1 and T = 1, of a polynomial in e and T"""
  f = sp.expand(firstOrderT(f))
  if f == 0:
    return 0.0
  return max(abs(float(c)) for c in sp.Poly(f, e, T).coeffs())


def radial(f):
  """a scalar of the form a(r) + T b(r) ANG, as (a, b), read on the z axis, and checked at another point"""
  on = sp.simplify(firstOrderT(f).subs({x: 0, y: 0}).subs(z, R))
  a = sp.simplify(on.subs(T, 0))
  b = sp.simplify(sp.diff(on, T)/2)
  for p in POINTS:
    rr = sp.sqrt(sum(c*c for c in p))
    want = (a + T*b*ANG.subs(dict(zip(X, p)))).subs(R, rr)
    assert sp.simplify(firstOrderT(f).subs(dict(zip(X, p))) - want) == 0
  return a, b


def freeFall(A, g):
  """S = S1 + S3 + S5 (powers of e: 1, 3, 5) from g^ij d_i S d_j S = 1/A - 1, each as (one body's part S'(r),
  the tide's part b(r) with S's tide part b(r) ANG); the sources of S5's tide part, split"""
  H = sp.Matrix(g) - sp.eye(3)
  inv = sp.eye(3) - H + H*H
  n = [v/r for v in X]
  grr = sum(inv[i, j]*n[i]*n[j] for i in range(3) for j in range(3))
  rhs = 1/A - 1
  grr0, grrT = radial(trunc(sp.expand(grr), 4))
  rhs0, rhsT = radial(trunc(sp.series(rhs, e, 0, 7).removeO(), 6))
  #S = F(r) + T G(r) ANG: g^rr (F' + T G' ANG)^2 = rhs, to first order in T (grad S's angular part is first order
  #in T, so its square drops; at T^0, g^ij has no part between n and the directions across it)
  def order(expr, k):
    return sp.expand(expr).coeff(e, k)
  #one body: grr0 Fp^2 = rhs0
  f1 = sp.sqrt(2*m/R)
  sol = {1: f1}
  for k in (3, 5):
    eq = order(grr0*(sum(e**i*sol[i] for i in sol) + e**k*sp.Symbol('q'))**2 - rhs0, k + 1)
    q = sp.solve(eq, sp.Symbol('q'))[0]
    sol[k] = sp.simplify(q)
  #the tide: grr0 2 F' G' + grrT F'^2 = rhsT (the T ANG parts), G' to e^5
  Fs = sum(e**k*sol[k] for k in sol)
  Gsol = {}
  for k in (1, 3, 5):
    Gp = sum(e**i*Gsol[i] for i in Gsol) + e**k*sp.Symbol('q')
    eq = order(2*grr0*Fs*Gp + grrT*Fs**2 - rhsT, k + 1)
    Gsol[k] = sp.simplify(sp.solve(eq, sp.Symbol('q'))[0])
  return sol, Gsol, (grr0, grrT, rhs0, rhsT)


def integrateFromBody(gp):
  """G = integral from 0 to r of G' (each term a power of r, which must be above -1 to count from the body)"""
  gp = sp.expand(gp)
  total = 0
  for term in sp.Add.make_args(gp):
    total += sp.integrate(term, (R, 0, R), conds='none')
  return sp.simplify(total)


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderFlow_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['SECOND-ORDER FLOW (step E1 of notes/second-order-design.md): one body in a static tide, first order in '
           'the tide', 'method: sympy, exact; W and X by coefficient matching; checks at three points (m = T = 1); '
           'no step or integrator', '']
  def say(s):
    lines.append(s)
    print(s, flush=True)
  W = fieldW()
  Xh = fieldX(W)
  say('THE FIELDS (lap W_ij = -d_i V d_j V, lap X = W_ij d_i d_j V)')
  say('  W_ij, on the z axis: W_zz = %s, W_xx = %s' % (sp.simplify(W[2][2].subs({x: 0, y: 0}).subs(z, R)),
                                                       sp.simplify(W[0][0].subs({x: 0, y: 0}).subs(z, R))))
  say('  X, on the z axis: %s' % sp.simplify(Xh.subs({x: 0, y: 0}).subs(z, R)))
  say('')
  say('VACUUM: the largest coefficient left in R_00 (to c^-6) and R_ij (to c^-4), over three points')
  for label, lw, lx in (('general relativity\'s metric', 1, 1), ('without X (the clocks\' c^-6 part)', 1, 0),
                        ('without W (the field\'s stress in space)', 0, 1), ('without either', 0, 0)):
    A, g = metric(W, Xh, lw, lx)
    w00 = wij = 0.0
    for p in POINTS:
      R00, Rij = ricci(A, g, p)
      w00 = max(w00, largest(R00))
      wij = max(wij, max(largest(Rij[i][j]) for i in range(3) for j in range(3)))
    say('  %-48s R_00 %.3g   R_ij %.3g' % (label, w00, wij))
  say('')
  A, g = metric(W, Xh)
  sol, Gsol, _ = freeFall(A, g)
  say('THE FREE-FALL TIME: grad S = S\'(r) n + T (G\'(r) ANG n + G(r) grad ANG), ANG = (2z^2 - x^2 - y^2)/r^2')
  for k in (1, 3, 5):
    say('  order c^-%d   one body S\' = %s' % (k, sol[k]))
    say('              the tide G\' = %s' % Gsol[k])
  Gs = {k: integrateFromBody(Gsol[k]) for k in Gsol}
  for k in Gs:
    say('              G, counted from the body = %s' % Gs[k])
  say('')
  say('THE SECOND CORRECTION\'S SOURCE (the tide\'s part of S5\'s equation, 2 g^rr S1\' G5\' = source): by origin')
  pieces = {}
  for label, lw, lx in (('all', 1, 1), ('no X', 1, 0), ('no W', 0, 1), ('neither', 0, 0)):
    A2, g2 = metric(W, Xh, lw, lx)
    s2, G2, _ = freeFall(A2, g2)
    pieces[label] = sp.simplify(G2[5])
  say('  G5\' whole:                     %s' % pieces['all'])
  say('  local (no X, no W):            %s' % pieces['neither'])
  say('  from X, the clocks\' c^-6 part: %s' % sp.simplify(pieces['all'] - pieces['no X']))
  say('  from W directly, through g^ij:  %s   (n.W.n is 0 here: W enters only through X, whose source it is)'
      % sp.simplify(pieces['all'] - pieces['no W']))
  say('  X\'s part in m^2 T is -U1^2 U2/4; with V^3/6 the clocks\' c^-6 cross term is 8(X + V^3/6) = 2 U1^2 U2')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
