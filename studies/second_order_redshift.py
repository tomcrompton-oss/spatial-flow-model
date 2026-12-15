"""
step F2 of notes/second-order-flow-design.md: the targets for the flow's two-body solve at the second order beyond
Newton. each body's redshift on a circle, z_a = d tau_a/dt (Detweiler's redshift, the inverse of u^t_a), as a function
of x = (G M Omega/c^3)^(2/3), for general relativity and for Wilson and Mathews' truncation (the flow alone), found
three ways, exactly (sympy):

  hamiltonian  z_1 = dH/dm_1 at fixed canonical variables, on the circle, from the Hamiltonians the model already
               uses (engine/second_order.py: ADM's, Schafer and Jaranowski's eq 6.9, and Wilson and Mathews',
               Damour, Jaranowski and Schafer's eq 57; Newton's and the first order are the same in both). the
               Hamiltonian is H = M c^2 + mu c^2 Hhat(r c^2/GM, P/mu c; nu) in the centre of mass, P the first body's
               momentum, so dH/dm_1 at fixed r and P is well defined
  first law    the first law of binary mechanics, dM - Omega dJ = z_1 dm_1 + z_2 dm_2 (Le Tiec, Blanchet and
               Whiting 2012; Le Tiec, Barausse and Buonanno 2012 eq 1), applied to the circle's energy E(x) alone:
               with calM = M - Omega J, dcalM/dOmega = -J and E = calM - (2x/3) dcalM/dx fix calM(x) from E(x) (no
               x^(3/2) term at these orders), and z_1 = dcalM/dm_1 at fixed Omega
  literature   general relativity's u^t_1 for any mass ratio, from the regularized harmonic metric at the body:
               Blanchet, Detweiler, Le Tiec and Whiting 2010 (arXiv:0910.0207) eq 63, with their Delta = (m2 - m1)/m
               and nu = m1 m2/m^2, read from the paper's text through x^3

the first two must agree for each Hamiltonian (the first law holds for any point-particle Hamiltonian; this checks it
and the algebra), and for general relativity both must give the literature's 1/u^t_1, which is the metric's redshift
at the body with Hadamard's finite part. that last equality is what step F4 relies on: it reads the model's redshift
from its flow and space at each body and compares it with these targets. the circle's energy is checked too, against
Part 5's e_2 (-27/8 + 19/8 nu - nu^2/24 for general relativity, -27/8 + 39/8 nu + 17/24 nu^2 for the flow alone)

expected: all three agree for general relativity through x^3; the Hamiltonian and the first law agree for Wilson and
Mathews; Wilson and Mathews' z_1 differs from general relativity's first at x^3, by a part that vanishes for a light
body (one body's space is exactly a rescaled flat space)

writes logs/modelChecks/secondOrderRedshift_<datetime>/summary.log. no integrator or step: everything is exact

run: python3 studies/second_order_redshift.py      (a few seconds)
"""
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import sympy as sp
from engine.second_order import NEWTON, FIRST, SECOND_GR, SECOND_FLOW

m1, m2, R, P, nu, x, u, j = sp.symbols('m1 m2 R P nu x u j', positive=True)
X1 = sp.Symbol('X1', positive=True)        #body 1's share of the mass, m1/M
ORDER = 3                                   #through x^3, the second order beyond Newton in the redshift


def exact(term):
  """an engine term (coefficient function, a, b, c) with nu symbolic and its floats made rational"""
  f, a, b, c = term
  return sp.nsimplify(sp.expand(f(nu)), rational=True), a, b, c


def reduced(second):
  """the reduced Hamiltonian on a circle (n.p = 0) as a function of P^2 = p2 and 1/r = s"""
  p2, s = sp.symbols('p2 s', positive=True)
  H = 0
  for k, a, b, c in map(exact, NEWTON + FIRST + second):
    if b == 0:
      H += k*p2**a*s**c
  return H, p2, s


def circleSeries(Hhat, p2, s):
  """on a circle in reduced units (M = 1): p^2, Omega and x as series in u = 1/r. the circle is dH/dr = 0 at fixed j,
  p = j/r, so with p^2 = j^2 u^2 it is dH/du = 0 at fixed j; Omega = dH/dj"""
  Hj = Hhat.subs({p2: j**2*u**2, s: u})
  cond = sp.diff(Hj, u)                      #zero on the circle
  #j^2 = (1/u)(1 + c1 u + c2 u^2 + ...): Newton's circle has j^2 = r
  cs = sp.symbols('c1:%d' % (ORDER + 1))
  J2 = (1 + sum(ci*u**(i + 1) for i, ci in enumerate(cs)))/u
  e = sp.series(sp.expand(cond.subs(j, sp.sqrt(J2))*u**0), u, 0, ORDER + 2).removeO()
  sol = {}
  for k in range(ORDER + 1):
    co = sp.expand(e.coeff(u, k + 1).subs(sol))
    free = [cc for cc in cs if co.has(cc)]
    if free:
      sol[free[0]] = sp.solve(co, free[0])[0]
  J2 = sp.expand(J2.subs(sol))
  pp2 = sp.expand(sp.series(J2*u**2, u, 0, ORDER + 2).removeO())
  Om = sp.diff(Hj, j)
  Om = sp.series(Om.subs(j, sp.sqrt(J2)), u, 0, ORDER + 3).removeO()
  return pp2, sp.expand(Om)


def asX(seriesInU, Om):
  """re-express a series in u as one in x = Omega^(2/3)"""
  xs = sp.expand(sp.series(Om**sp.Rational(2, 3), u, 0, ORDER + 2).removeO())     #x as a series in u
  us = sp.symbols('d1:%d' % (ORDER + 2))
  U = x*(1 + sum(d*x**(i + 1) for i, d in enumerate(us)))                         #u as a series in x
  e = sp.expand(sp.series(xs.subs(u, U), x, 0, ORDER + 2).removeO()) - x
  sol = {}
  for k in range(2, ORDER + 2):
    co = sp.expand(e.coeff(x, k).subs(sol))
    d = [dd for dd in us if co.has(dd)][0]
    sol[d] = sp.solve(co, d)[0]
  U = U.subs(sol)
  return sp.expand(sp.series(seriesInU.subs(u, U), x, 0, ORDER + 1).removeO())


def viaHamiltonian(second):
  """z_1 = dH/dm_1 at fixed r and P, on the circle, and the circle's energy, both as series in x (reduced: M = 1)"""
  Hhat, p2, s = reduced(second)
  M, mu = m1 + m2, m1*m2/(m1 + m2)
  Hfull = M + mu*Hhat.subs({p2: (P/mu)**2, s: M/R, nu: mu/M})
  z1 = sp.diff(Hfull, m1)
  pp2, Om = circleSeries(Hhat, p2, s)
  NU = X1*(1 - X1)
  zr = z1.subs({m1: X1, m2: 1 - X1}).subs({R: 1/u, P: NU*sp.sqrt(pp2.subs(nu, NU))})
  zr = sp.series(zr, u, 0, ORDER + 1).removeO()
  out = sp.expand(asX(zr, Om.subs(nu, NU)))
  E = asX(sp.series(Hhat.subs({p2: pp2, s: u}), u, 0, ORDER + 2).removeO(), Om)
  return out, sp.expand(E)


def viaFirstLaw(Ehat):
  """z_1 from the circle's reduced energy Ehat(x, nu) alone, by the first law"""
  a = {}
  for k in range(1, ORDER + 1):
    a[k] = sp.expand(Ehat.coeff(x, k))/(1 - sp.Rational(2, 3)*k)           #calM = M + mu sum a_k x^k
  Om, M = sp.symbols('Omega M', positive=True)
  mu = m1*m2/(m1 + m2)
  xx = ((m1 + m2)*Om)**sp.Rational(2, 3)
  calM = (m1 + m2) + mu*sum(a[k].subs(nu, mu/(m1 + m2))*xx**k for k in a)
  z1 = sp.diff(calM, m1)
  return sp.expand(sp.simplify(z1.subs({m1: X1, m2: 1 - X1}).subs(Om, x**sp.Rational(3, 2))))


def literature():
  """1/u^t_1 from Blanchet, Detweiler, Le Tiec and Whiting 2010 eq 63, through x^3. their Delta = (m2 - m1)/m, so
  body 1 is the lighter when Delta = +sqrt(1 - 4 nu)"""
  D, nu_ = 1 - 2*X1, X1*(1 - X1)
  if True:
    R_ = sp.Rational
    ut = (1 + (R_(3, 4) + R_(3, 4)*D - nu/2)*x
          + (R_(27, 16) + R_(27, 16)*D - R_(5, 2)*nu - R_(5, 8)*D*nu + nu**2/24)*x**2
          + (R_(135, 32) + R_(135, 32)*D - R_(37, 4)*nu - R_(67, 16)*D*nu + R_(115, 32)*nu**2 + R_(5, 32)*D*nu**2
             + nu**3/48)*x**3)
    z = sp.series(1/ut.subs(nu, nu_), x, 0, ORDER + 1).removeO()
  return sp.expand(z)


def coefficients(z):
  return [sp.simplify(sp.expand(z).coeff(x, k)) for k in range(ORDER + 1)]


def same(a, b):
  """the exact difference of two series in x and X1"""
  return sp.factor(sp.simplify(sp.expand(a - b)))


def main():
  folder = os.path.join('logs', 'modelChecks', 'secondOrderRedshift_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  say('step F2 (notes/second-order-flow-design.md): each body\'s redshift z_a = 1/u^t_a on a circle, through x^3, '
      'exactly (sympy)')
  say('body 1 has mass X1 M; nu = X1 (1 - X1); x = (G M Omega/c^3)^(2/3)')
  lit = literature()
  res = {}
  for name, second in (('GR', SECOND_GR), ('WM', SECOND_FLOW)):
    zH, E = viaHamiltonian(second)
    zF = viaFirstLaw(sp.expand(E))
    res[name] = (zH, zF, E)
  say()
  e2 = {'GR': -sp.Rational(27, 8) + sp.Rational(19, 8)*nu - nu**2/24,
        'WM': -sp.Rational(27, 8) + sp.Rational(39, 8)*nu + sp.Rational(17, 24)*nu**2}
  for name, (zH, zF, E) in res.items():
    title = {'GR': 'general relativity (ADM\'s Hamiltonian)', 'WM': 'the flow alone (Wilson and Mathews\')'}[name]
    say(title)
    Ehat = sp.expand(E)
    e1v = sp.simplify(Ehat.coeff(x, 2)/(-sp.Rational(1, 2)))
    e2v = sp.simplify(Ehat.coeff(x, 3)/(-sp.Rational(1, 2)))
    say('  the circle\'s energy: E/mu c^2 = -x/2 [1 + e1 x + e2 x^2], e1 = %s, e2 = %s (Part 5\'s: %s; difference %s)'
        % (e1v, sp.expand(e2v), sp.expand(e2[name]), sp.simplify(e2v - e2[name])))
    say('  z_1, body 1 of mass X1 M:')
    for k, cH in enumerate(coefficients(zH)):
      say('    x^%d  %s' % (k, sp.factor(cH)))
    say('  the first law from E(x) against dH/dm_1: difference %s' % same(zH, zF))
    if name == 'GR':
      say('  Blanchet, Detweiler, Le Tiec and Whiting eq 63 against dH/dm_1: difference %s' % same(zH, lit))
    say()
  d = sp.expand(res['WM'][0] - res['GR'][0])
  say('the flow alone against general relativity, z_1(WM) - z_1(GR): %s' %
      ', '.join('x^%d %s' % (k, sp.factor(d.coeff(x, k))) for k in range(ORDER + 1)))
  cases = (('equal masses', sp.Rational(1, 2)), ('1.4 and 0.35, the lighter', sp.Rational(1, 5)),
           ('1.4 and 0.35, the heavier', sp.Rational(4, 5)))
  for label, X in cases:
    say('  %s (X1 = %s): x^3 coefficient GR %s, WM %s, difference %s' %
        (label, X, sp.nsimplify(coefficients(res['GR'][0])[3].subs(X1, X)),
         sp.nsimplify(coefficients(res['WM'][0])[3].subs(X1, X)), sp.nsimplify(d.coeff(x, 3).subs(X1, X))))
  say()
  root = sp.series(sp.sqrt(1 - 3*x), x, 0, ORDER + 1).removeO()
  say('a light body 1 (X1 -> 0), against sqrt(1 - 3x): GR %s, WM %s' %
      (same(res['GR'][0].subs(X1, 0), root), same(res['WM'][0].subs(X1, 0), root)))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
