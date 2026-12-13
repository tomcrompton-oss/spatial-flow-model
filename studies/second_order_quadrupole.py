"""
step W3 of notes/second-order-waves.md, its first part: the waves' quadrupole at the second order beyond Newton, built
from the source densities of step W2, in the test-mass limit (a light body, m2, on a circle around a heavy one, m)

the target: Blanchet's review (arXiv:1310.1528 v6, eqs. 448-449) gives the circle's quadrupole as
  I_ij = mu (A y<ij> + B r^2/c^2 v<ij>),  A = 1 - (1/42) g - (461/1512) g^2 + ...,  B = 11/21 + (1607/378) g + ...
when nu -> 0, with g = G m/(r c^2), in harmonic coordinates. here I_ij is built from the source densities alone

how. Theorem 7 of the review (eqs. 135a, 137), for l = 2, to c^-4:
  I_ij = FP int { y<ij> [Sigma + r^2/(14 c^2) d_t^2 Sigma + r^4/(504 c^4) d_t^4 Sigma]
                  - (20/21 c^2) x<ijk> [d_t Sigma_k + r^2/(18 c^2) d_t^3 Sigma_k] + (5/54 c^4) x<ijab> d_t^2 Sigma_ab }
with W2's densities (studies/second_order_source.py). to first order in m2 the heavy body sits still at the centre:
its own field is round, and anything it carries against x<ij> is of order m2^2. so the time derivatives act on the
light body's fields only, the potentials V_i enter only through Sigma_k, and what is left is
  Sigma   = sigma - lap(V^2)/(2 pi c^2) + c^-4 [8 V^2 sigma + 2 W_kk sigma - (7/2pi) V |grad V|^2
                                              - W_ab d_ab V/pi - grad V . grad W_kk/pi]
  Sigma_k = sigma_k + c^-2 [4 V sigma_k + (3/4pi) d_t V d_k V + (1/pi) d_m V (d_k V_m - d_m V_k)]
  Sigma_ab = sigma_ab + (d_a V d_b V - delta_ab |grad V|^2/2)/(4 pi)
(the c^-2 part of Sigma is a Laplacian plus V d_t^2 V/(pi c^2), which cancels the c^-4 part's -V d_t^2 V/pi.) the
Laplacian gives nothing in the first integral and -(1/2pi c^4) d_t^2 FP int y<ij> V^2 in the second. W_ij has three
parts at first order in m2: the heavy body's own, W1 = (m^2/4r^2)(n_i n_j - delta_ij); the light body's from its
motion, W2 = m2 (v_i v_j - delta_ij v^2)/r_2; and the cross part, W12 = -m m2 (d1_i d2_j + d1_j d2_i) ln(r1 + r2 + r12)
(Fock's function; d1, d2 are derivatives with respect to the bodies' positions). the light body's density is the
point particle's, sigma = m2 (1 + v^2/c^2)/(sqrt(-g) sqrt(-g_ab v^a v^b/c^2)), with the heavy body's metric at it

the integrals. those with the light body's field only (U2 = m2/r2, W2) are done exactly: U2 is expanded in Legendre
multipoles about the centre, the angles are integrated by sympy, and the radial powers are integrated with the finite
part (analytic continuation in r^B) at both ends. second derivatives of U2 are taken as distributions, as the field
equation requires; in the one place they enter (W1_ab d_ab U2) the shells at r = d cancel, so the multipoles give the
distributional value. the two terms with W12 are integrated numerically: Gauss-Legendre in r and cos(theta), graded
towards the light body, and the step is halved to show convergence

run: python3 studies/second_order_quadrupole.py     (about ten seconds; needs sympy)
     LMAX=8 python3 studies/second_order_quadrupole.py   keeps more multipoles, to show the answer does not change
writes logs/modelChecks/secondOrderQuadrupole_<datetime>/summary.log
"""
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
import sympy as sp
from engine.logger import LOG_DIR

R = sp.Rational
x, y, z = sp.symbols('x y z', real=True)
r, th, ph, B = sp.symbols('r theta phi B', positive=True)
m, eps, w, g = sp.symbols('m epsilon omega gamma', positive=True)   #heavy mass, 1/c^2, the orbit's rate, G m/(d c^2)
PI = sp.pi
LMAX = int(os.environ.get('LMAX', '6'))  #U2's multipoles kept: more than any term needs (LMAX=8 gives the same)
#units: G = 1, the separation d = 1, m2 = 1. the light body at (1, 0, 0), moving along +y with speed v = omega
rr = r                                   #fields are written in x, y, z and r; D() applies the chain rule
v = w


def D(f, q, n=1):
  """d f/d q for q one of x, y, z, with r = |x|"""
  for _ in range(n):
    f = sp.diff(f, q) + sp.diff(f, r)*q/r
  return f


def dfact2(k):
  return sp.factorial2(k) if k > 0 else 1


def U2(region):
  """the light body's potential 1/r2, as Legendre multipoles about the centre: 'in' for r < 1, 'out' for r > 1"""
  mu = x/rr
  if region == 'in':
    return sum(rr**l*sp.legendre(l, mu) for l in range(LMAX + 1))
  return sum(sp.legendre(l, mu)/rr**(l + 1) for l in range(LMAX + 1))


def grad(f):
  return [D(f, q) for q in (x, y, z)]


PROJ = {'Y': x**2 - z**2, 'V': y**2 - z**2, 'M': x*y}   #J_xx - J_zz = alpha, J_yy - J_zz = beta v^2, J_xy = gam v/2


def angular(f):
  """integrate f(x, y, z, r) over the angles: each monomial x^a y^b z^c gives
  4 pi r^(a+b+c) (a-1)!! (b-1)!! (c-1)!!/(a+b+c+1)!! when a, b and c are even, and nothing otherwise"""
  P = sp.Poly(sp.expand(f), x, y, z)
  out = 0
  for (a, b, c), coef in P.terms():
    if a % 2 or b % 2 or c % 2:
      continue
    out += coef*4*PI*r**(a + b + c)*dfact2(a - 1)*dfact2(b - 1)*dfact2(c - 1)/dfact2(a + b + c + 1)
  return sp.expand(out)


def radial(f, region):
  """FP int r^2 f dr over the region, f a sum of powers of r: analytic continuation in r^B"""
  e = sp.expand(f*r**2)
  terms = sp.Add.make_args(e)
  total = 0
  for t in terms:
    c, k = t.as_coeff_exponent(r)
    if c.has(r):
      raise ValueError('not a power of r: %s' % t)
    if k == -1:
      raise ValueError('a logarithm at the finite part: %s' % t)   #none is expected at this order
    total += c*(1/(k + 1) if region == 'in' else -1/(k + 1))   #int_0^1 r^k, and FP int_1^oo r^k
  return sp.simplify(total)


def exact(builder):
  """FP int over space of builder(U2, region) (a dict of projector -> integrand), by multipoles"""
  out = {}
  for key in builder('in'):
    out[key] = 0
  for region in ('in', 'out'):
    parts = builder(region)
    for key, f in parts.items():
      out[key] += radial(angular(f), region)
  return {k: sp.nsimplify(sp.simplify(val)) for k, val in out.items()}


def coeffs(J):
  """(alpha, beta, gam) of J = alpha Y + beta Vt + gam M, Y = <y y>, Vt = <v v>, M = <y v>, from the projections"""
  return (J.get('Y', 0), J.get('V', 0)/v**2, 2*J.get('M', 0)/v)


#each piece of I_ij as (alpha, beta, gam) and the number of time derivatives applied to it, with its factor
def ddt(c, n):
  """n time derivatives of alpha Y + beta Vt + gam M on the circle: dY = 2M, dVt = -2 w^2 M, dM = Vt - w^2 Y"""
  a, b, k = c
  for _ in range(n):
    a, b, k = -w**2*k, k, 2*a - 2*w**2*b
  return (a, b, k)


def compact():
  """the light body's own terms: its density, its density's products with the fields at it, and Theorem 7's
  compact terms"""
  U = m                                       #the heavy body's potential at the light body (d = 1)
  Wn = sp.Matrix(3, 3, lambda i, j: (m**2/4)*((1 if i == 0 else 0)*(1 if j == 0 else 0) - (1 if i == j else 0)))
  vel = sp.Matrix([0, v, 0])
  g00 = -1 + 2*U*eps - 2*U**2*eps**2
  gij = sp.eye(3)*(1 + 2*U*eps + 2*U**2*eps**2) + 4*Wn*eps**2
  detg = -g00*gij.det()
  vv = g00 + eps*(vel.T*gij*vel)[0]
  s = (1 + v**2*eps)/(sp.sqrt(detg)*sp.sqrt(-vv))
  sk = 1/(sp.sqrt(detg)*sp.sqrt(-vv))
  s = sp.series(s, eps, 0, 3).removeO()
  sk = sp.series(sk, eps, 0, 2).removeO()
  #on the circle at t = 0: y<ijk> v^k = -(2/5) M, and y<ijab> v^a v^b as stf4vv gives it
  Yijab = stf4vv()
  pieces = {
    'the density (sigma)': ((s, 0, 0), 0, 1),
    'V^2 sigma and W_kk sigma': ((8*U**2 + 2*Wn.trace(), 0, 0), 0, eps**2),
    'r^2 sigma (Theorem 7)': ((s, 0, 0), 2, eps/14),
    'r^4 sigma (Theorem 7)': ((1, 0, 0), 4, eps**2/504),
    'sigma_k (Theorem 7)': ((0, 0, -R(2, 5)*(sk + 4*U*eps)), 1, -R(20, 21)*eps),
    'r^2 sigma_k (Theorem 7)': ((0, 0, -R(2, 5)), 3, -R(10, 189)*eps**2),
    'sigma_ab (Theorem 7)': (Yijab, 2, R(5, 54)*eps**2),
  }
  return pieces


def stf4vv():
  """y<ijab> v^a v^b for y = (1,0,0), v = (0,v,0), as (alpha, beta, gam)"""
  Xv = [sp.Integer(1), 0, 0]
  Vv = [0, v, 0]
  d = lambda i, j: 1 if i == j else 0
  T = {}
  import itertools
  for i, j in itertools.product(range(3), repeat=2):
    tot = 0
    for a, b in itertools.product(range(3), repeat=2):
      idx = (i, j, a, b)
      xs = [Xv[q] for q in idx]
      #STF of x x x x (|x| = 1): x_ijab - (1/7)(6 delta x x) + (1/35)(3 delta delta)
      val = xs[0]*xs[1]*xs[2]*xs[3]
      pairs = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)), ((1, 2), (0, 3)), ((1, 3), (0, 2)),
               ((2, 3), (0, 1))]
      val -= R(1, 7)*sum(d(idx[p[0]], idx[p[1]])*xs[q[0]]*xs[q[1]] for p, q in pairs)
      val += R(1, 35)*(d(i, j)*d(a, b) + d(i, a)*d(j, b) + d(i, b)*d(j, a))
      tot += val*Vv[a]*Vv[b]
    T[(i, j)] = sp.simplify(tot)
  J = {'Y': T[(0, 0)] - T[(2, 2)], 'V': T[(1, 1)] - T[(2, 2)], 'M': T[(0, 1)]}
  return coeffs(J)


def stf(n):
  """the symmetric trace-free product of n copies of (x, y, z), as a function of its n indices"""
  X = (x, y, z)
  d = lambda i, j: 1 if i == j else 0
  r2 = x**2 + y**2 + z**2
  if n == 2:
    return lambda i, j: X[i]*X[j] - r**2*d(i, j)/3
  if n == 3:
    return lambda i, j, k: X[i]*X[j]*X[k] - r**2/5*(d(i, j)*X[k] + d(i, k)*X[j] + d(j, k)*X[i])
  if n == 4:
    def f(i, j, a, b):
      idx = (i, j, a, b)
      pairs = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)), ((1, 2), (0, 3)), ((1, 3), (0, 2)),
               ((2, 3), (0, 1))]
      return (X[i]*X[j]*X[a]*X[b] - r**2/7*sum(d(idx[p[0]], idx[p[1]])*X[idx[q[0]]]*X[idx[q[1]]] for p, q in pairs)
              + r**4/35*(d(i, j)*d(a, b) + d(i, a)*d(j, b) + d(i, b)*d(j, a)))
    return f


def project(Jij):
  """the three projections of a rank-2 integrand given as a function of (i, j)"""
  return {'Y': Jij(0, 0) - Jij(2, 2), 'V': Jij(1, 1) - Jij(2, 2), 'M': Jij(0, 1)}


def fieldTerms():
  """the non-compact terms with the light body's field only, exactly. each: (builder, time derivatives, factor)"""
  U1 = m/rr
  gU1 = grad(U1)
  x2, x3, x4 = stf(2), stf(3), stf(4)
  vel = [0, v, 0]
  dot = lambda a, b: sum(a[i]*b[i] for i in range(3))
  def W1(a, b):
    X = (x, y, z)
    return m**2/4*(X[a]*X[b]/rr**4 - (1 if a == b else 0)/rr**2)
  def scalar(fn):
    """a builder for FP int y<ij> f"""
    return lambda region: project(lambda i, j: x2(i, j)*fn(U2(region)))
  terms = {}
  terms['V |grad V|^2'] = (scalar(lambda u: u*dot(gU1, gU1) + 2*U1*dot(gU1, grad(u))), 0, -R(7, 2)/PI*eps**2)
  terms['W1_ab d_ab V'] = (scalar(lambda u: sum(W1(a, b)*D(D(u, (x, y, z)[a]), (x, y, z)[b])
                                                for a in range(3) for b in range(3))), 0, -eps**2/PI)
  terms['grad V . grad W1_kk'] = (scalar(lambda u: dot(grad(u), grad(-m**2/(2*rr**2)))), 0, -eps**2/PI)
  terms['W2_ab d_ab V'] = (scalar(lambda u: sum((vel[a]*vel[b] - (v**2 if a == b else 0))*u
                                                *D(D(U1, (x, y, z)[a]), (x, y, z)[b])
                                                for a in range(3) for b in range(3))), 0, -eps**2/PI)
  terms['grad V . grad W2_kk'] = (scalar(lambda u: dot(gU1, grad(-2*v**2*u))), 0, -eps**2/PI)
  terms['V^2 (Theorem 7, r^2 Sigma)'] = (scalar(lambda u: 2*U1*u), 2, -eps**2/(2*PI))
  def sigmaK(u):
    gu = grad(u)
    dtU2 = -v*gu[1]
    V2 = [0, v*u, 0]
    return [R(3, 4)/PI*dtU2*gU1[k] + 1/PI*sum(gU1[mm]*(D(V2[mm], (x, y, z)[k]) - D(V2[k], (x, y, z)[mm]))
                                                for mm in range(3)) for k in range(3)]
  def bK(region):
    F = sigmaK(U2(region))
    return project(lambda i, j: sum(x3(i, j, k)*F[k] for k in range(3)))
  terms['Sigma_k field (Theorem 7)'] = (bK, 1, -R(20, 21)*eps**2)
  def bAB(region):
    gu = grad(U2(region))
    return project(lambda i, j: sum(x4(i, j, a, b)*gU1[a]*gu[b] for a in range(3) for b in range(3)))
  terms['Sigma_ab field (Theorem 7)'] = (bAB, 2, R(5, 54)/(2*PI)*eps**2)
  return terms


def assemble(pieces):
  """sum the pieces, apply their time derivatives, put in the orbit, and read off A and B as series in gamma"""
  tot = [0, 0, 0]
  for c, n, f in pieces.values():
    dc = ddt(tuple(sp.sympify(q) for q in c), n)
    for i in range(3):
      tot[i] += f*dc[i]
  orbit = {w: sp.sqrt(m*(1 - 3*g + 6*g**2)), eps: g/m}    #Kepler's law at the second order (eq. 373, nu -> 0)
  A = sp.series(sp.expand(tot[0]).subs(orbit), g, 0, 3).removeO()
  Bc = sp.series(sp.expand(tot[1]/eps).subs(orbit), g, 0, 2).removeO()
  Mc = sp.series(sp.expand(tot[2]).subs(orbit), g, 0, 3).removeO()
  return sp.expand(A), sp.expand(Bc), sp.expand(Mc)


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderQuadrupole_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['SECOND-ORDER QUADRUPOLE (step W3 of notes/second-order-waves.md, the test-mass limit): I_ij from the source '
           'densities of step W2 by Theorem 7 of Blanchet\'s review',
           'method: sympy, exact, for the light body\'s field (multipoles to l = %d, finite part by analytic continuation);'
           ' the cross part of W numerically (Gauss-Legendre, graded panels; see the convergence table)' % LMAX, '']
  def say(t):
    lines.append(t)
    print(t, flush=True)
  pieces = compact()
  for name, (b, n, f) in fieldTerms().items():
    pieces[name] = (coeffs(exact(b)), n, f)
  say('THE CROSS PART OF W (W12_ab d_ab V + grad V . grad W12_kk), numerically')
  val = crossTerm(say)
  pieces['W12_ab d_ab V and grad V . grad W12_kk (numerical)'] = ((sp.nsimplify(round(val, 9))*m**2, 0, 0), 0,
                                                                  eps**2)
  say('')
  say('EACH PIECE: what it adds to A (at gamma and gamma^2) and to B (at gamma^0 and gamma)')
  rows = []
  for name, pc in pieces.items():
    A, Bc, Mc = assemble({name: pc})
    rows.append((name, A, Bc))
    say('  %-52s A: %-10s %-12s B: %-8s %s' % (name, A.coeff(g, 1), A.coeff(g, 2), Bc.coeff(g, 0), Bc.coeff(g, 1)))
  FIELD = ['V |grad V|^2', 'W1_ab d_ab V', 'grad V . grad W1_kk', 'W2_ab d_ab V', 'grad V . grad W2_kk',
           'V^2 (Theorem 7, r^2 Sigma)', 'Sigma_k field (Theorem 7)', 'Sigma_ab field (Theorem 7)',
           'W12_ab d_ab V and grad V . grad W12_kk (numerical)']
  say('')
  say('GROUPED: the bodies (compact terms) and the field\'s own energy and stress (the rest)')
  for label, names in [('the bodies', [k for k in pieces if k not in FIELD]), ('the field', FIELD)]:
    A, Bc, Mc = assemble({k: pieces[k] for k in names})
    say('  %-12s A at gamma^2: %-12s (%+.4f)   B at gamma: %-10s (%+.4f)' % (label, A.coeff(g, 2),
        float(A.coeff(g, 2)), Bc.coeff(g, 1), float(Bc.coeff(g, 1))))
  A, Bc, Mc = assemble(pieces)
  say('')
  say('THE SUM, with Kepler\'s law to the second order (eq. 373, nu -> 0)')
  say('  A = %s     (the review, eq. 449 with nu -> 0: 1 - (1/42) gamma - (461/1512) gamma^2)' % A)
  say('  B = %s     (the review: 11/21 + (1607/378) gamma)' % Bc)
  say('  the y<i v j> part (it must vanish: it begins at the radiation reaction): %s' % Mc)
  okA = sp.simplify(A - (1 - g/42 - R(461, 1512)*g**2)) == 0
  okB = sp.simplify(Bc - (R(11, 21) + R(1607, 378)*g)) == 0
  say('  A agrees exactly: %s.  B agrees exactly: %s' % (okA, okB))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


def crossTerm(say):
  """FP int y<ij> [W12_ab d_ab U1 + grad U1 . grad W12_kk] (-1/pi), m = m2 = d = 1, projected on Y, by Gauss-Legendre;
  the integrand's angular part tends to a constant (8/5) at large r, which the finite part removes"""
  Y1 = sp.symbols('a1 b1 c1', real=True)
  Y2 = sp.symbols('a2 b2 c2', real=True)
  X = (x, y, z)
  q1 = sp.sqrt(sum((X[i] - Y1[i])**2 for i in range(3)))
  q2 = sp.sqrt(sum((X[i] - Y2[i])**2 for i in range(3)))
  q12 = sp.sqrt(sum((Y1[i] - Y2[i])**2 for i in range(3)))
  Gf = sp.log(q1 + q2 + q12)
  at = {Y1[0]: 0, Y1[1]: 0, Y1[2]: 0, Y2[0]: 1, Y2[1]: 0, Y2[2]: 0}
  W = [[(-(sp.diff(Gf, Y1[i], Y2[j]) + sp.diff(Gf, Y1[j], Y2[i]))).subs(at) for j in range(3)] for i in range(3)]
  u1 = 1/sp.sqrt(x**2 + y**2 + z**2)
  u2 = 1/sp.sqrt((x - 1)**2 + y**2 + z**2)
  pt = {x: R(3, 10), y: R(7, 10), z: R(-2, 5)}
  worst = max(abs(sp.N((sum(sp.diff(W[i][j], q, 2) for q in X)
                        + sp.diff(u1, X[i])*sp.diff(u2, X[j]) + sp.diff(u1, X[j])*sp.diff(u2, X[i])).subs(pt), 20))
              for i, j in [(0, 0), (0, 1), (1, 1), (1, 2)])
  say('  check of Fock\'s form: lap W12 + (d_i U1 d_j U2 + d_j U1 d_i U2) at a point: %.1e' % worst)
  f = -(sum(W[a][b]*sp.diff(u1, X[a], X[b]) for a in range(3) for b in range(3))
        + sum(sp.diff(u1, X[k])*sp.diff(W[0][0] + W[1][1] + W[2][2], X[k]) for k in range(3)))/sp.pi
  fn = sp.lambdify((x, y, z), f, 'numpy')
  def gl(a, b, n):
    t, wt = np.polynomial.legendre.leggauss(n)
    return (a + b)/2 + (b - a)/2*t, (b - a)/2*wt
  def panels(a, b, k, q=0.35):
    edges = sorted(set([0.0] + [1 - q**(i + 1) for i in range(k)] + [1.0]))
    return [(a + (b - a)*edges[i], a + (b - a)*edges[i + 1]) for i in range(len(edges) - 1)]
  def F(rv, n, k):
    ms = np.concatenate([gl(a, b, n)[0] for a, b in panels(-1, 1, k)])
    mw = np.concatenate([gl(a, b, n)[1] for a, b in panels(-1, 1, k)])
    Rm, Mm = np.meshgrid(np.atleast_1d(rv), ms, indexing='ij')
    proj = Rm**2*Mm**2 - Rm**2*(1 - Mm**2)/2
    return np.sum(2*np.pi*Rm**2*proj*fn(Rm*Mm, Rm*np.sqrt(1 - Mm**2), 0*Rm)*mw[None, :], axis=1)
  tail = F(1e5, 24, 20)[0]
  say('  the angular part at r = 1e3, 1e4, 1e5: %.10f %.10f %.10f (taken as 8/5)' % (F(1e3, 24, 20)[0],
                                                                                    F(1e4, 24, 20)[0], tail))
  def fp(n, k):
    tot = 0
    for a, b in panels(0, 1, k):
      p, wt = gl(a, b, n)
      tot += np.sum(F(p, n, k)*wt)
      tot += np.sum((F(1/p, n, k) - 1.6)/p**2*wt)            #r = 1/t outside
    return tot - 1.6                                          #FP int_1^oo (8/5) dr = -8/5
  vals = []
  with np.errstate(all='ignore'):
    for n, k in [(12, 12), (16, 16), (24, 22)]:
      vals.append(fp(n, k))
      say('  Gauss-Legendre order %2d, %2d graded panels: %.12f' % (n, k, vals[-1]))
  say('  change on the last refinement: %.1e' % abs(vals[-1] - vals[-2]))
  return vals[-1]


if __name__ == '__main__':
  main()
