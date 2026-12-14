"""
two flows at once, taken to moving bodies: which rule for joining two bodies' streams, and which clock for counting
each body's intake of space, give a pair of bodies general relativity's motion with none of models 2.3 and 3.3's terms
copied from general relativity's metric (notes/moving-streams-design.md, the first study)

the wave picture (docs/rabbit-holes/superposition.md) keeps each body's stream everywhere, and draws both streams'
waves on one clock, general relativity's harmonic time (docs/rabbit-holes/waves-harmonic-time.md). here the field
the pair moves in is built the wave picture's way, to the first order beyond Newton, in harmonic coordinates, G = c = 1:

  each body's own field   the one-body flow of Part 1, which in these coordinates is g_00 = -1 + 2m/R - 2m^2/R^2,
                          g_ij = (1 + 2m/R) delta
  a body that moves       that field Lorentz-boosted to the body's present velocity (special relativity). by
                          studies/field_from_bodies.py's part A it is U = m/r, g_0i = -4 U v_i and
                          g_00 = -1 + 2U - 2U^2 + 2 psi_b, psi_b = U (3/2 v^2) + (U/2)(v^2 - (n.v)^2), n from the body.
                          the field follows the body's present place and velocity, so its rate of change carries the
                          body's acceleration through v, but not through the delay (psi_b is the steady one)
  two bodies joined       g_0i and g_ij add (they are linear at this order). g_00 by one of two rules:
                            K  the squares of the bodies' own flow speeds add, as at Newton's order:
                               -g_00 = 1 - sum_b u_b^2, so g_00 = -1 + sum_b (2U_b - 2U_b^2 + 2 psi_b)
                            L  each body's slowing of the clocks multiplies the others': -g_00 = prod_b (-g_00 of b
                               alone), so the logarithm of the clocks' rate adds. it has the products -4 U_1 U_2
                          c scales those products: c = 0 is K, c = 1 is L
  each body as a source   its mass m~ in its field, by one of three rules for its intake of space:
                            0    its rest mass, m~ = m
                            T    its intake, fixed in its own time, counted on the common clock of the frame in which
                                 it is at rest: m~ = m (1 - U_others(z)), the others' slowing of its clock there
                                 (Tolman's redshifted mass)
                            Lab  the same, counted on the common clock of the frame in which it moves:
                                 m~ = m (1 - U_others(z) - v^2/2)
                          beta scales the others' slowing and lam the body's own speed's: (beta, lam) = (0, 0) is 0,
                          (1, 0) is T and (1, 1) is Lab. m~ - m is of the first order beyond Newton, so it is kept in
                          psi as (m~ - m)/r, which acts as it would in U

four judges, which the rules were not fitted to:
  EP    near body 2, its own field must be its field at rest set in the clocks and rulers of body 1's field there
        (studies/field_from_bodies.py part B): g_00's term in m_2 a/r_2, a = U_1 at body 2, must be -6
  ball  the vacuum ball law for observers at rest, between two bodies at rest: lap_gamma N = 0, N^2 = -g_00,
        gamma = (1 + 2U) delta (part C), to eps^4 at three points, for any binding constants
  pair  body 1's acceleration as the regularized geodesic of the joined field: Lagrange's equations for a test body
        moving with it, on a small sphere round it, and the part that does not depend on the sphere's size, averaged
        over it (Hadamard's finite part, as studies/binary_regularized.py and part D of studies/field_from_bodies.py on
        branch pn-term-split). two bodies at general places and velocities in three dimensions, mass ratios 3/2 and
        1/3, against Einstein, Infeld and Hoffmann's acceleration: the difference along the line from body 2 to body 1,
        in units of m_1 m_2/r^3, and its size across
  circle  the same for each body of a pair on Newton's circle round their centre of mass, which gives A in
        omega^2 = (GM/a^3)(1 + A GM/(a c^2)), the number Part 4 compares (docs/part4/moving-with-its-own-space.md):
        general relativity's is -3 + nu, nu = m_1 m_2/M^2. equal masses, and one three times the other

symbolic (sympy), so the results are exact and there is no step to halve. it draws nothing, so it writes no
backgrounds. it checks an argument; it cannot test the waves themselves, which are not built here (the note's later
stages build them)

run: python3 studies/streams_pair.py     (needs sympy: pip install sympy; about a minute. prints, and writes
     logs/streamsPair/streamsPair_<datetime>/summary.log)
"""
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                    #studies/, for field_from_bodies
import sympy as sp
from engine.logger import LOG_DIR

Q = sp.Rational
RULES = (('K, 0: squares add, rest mass', 0, 0, 0), ('K, T: squares add, intake on its own clock', 0, 1, 0),
         ('L, 0: slowings multiply, rest mass', 1, 0, 0), ('L, T: slowings multiply, intake on its own clock', 1, 1, 0),
         ('L, Lab: slowings multiply, intake on the lab clock', 1, 1, 1))
#(name, c, beta, lam)
PAIRS = ((Q(1), Q(3, 2), (Q(5, 2), Q(-1, 3), Q(2, 3)), (Q(1, 5), Q(-1, 7), Q(1, 3)), (Q(-1, 4), Q(2, 9), Q(-1, 6))),
         (Q(1), Q(1, 3), (Q(-3, 2), Q(2), Q(-1, 2)), (Q(-1, 3), Q(1, 4), Q(1, 6)), (Q(2, 7), Q(1, 5), Q(-1, 3))))
#(m_1, m_2, body 2's place, body 1's velocity, body 2's velocity), body 1 at the origin: arbitrary, as part D's
CIRCLES = ((Q(1), Q(1)), (Q(1), Q(3)))                                              #(m_1, m_2) on Newton's circle


def equivalence():
  """EP: body 2's static field in body 1's clocks and rulers where body 2 is (part B), against each rule's g_00 near
  body 2, for two bodies at rest: the coefficient of m_2 a/r_2 in g_00 (a = U_1 there)"""
  r2, m2, a, eps, c, beta = sp.symbols('r_2 m_2 a epsilon c beta', positive=True)
  M2, A = eps**2*m2, eps**2*a
  clock, ruler = 1 - 2*A + 2*A**2, 1 + 2*A                   #-g_00 and g_ij of body 1's field at body 2
  rho = sp.sqrt(ruler)*r2                                     #the distance from body 2 in local rulers
  ep = (-1 + 2*M2/rho - 2*M2**2/rho**2)*clock
  U1, U2 = A, M2/r2
  psi = -beta*A*M2/r2                                         #(m~_2 - m_2)/r_2 at rest: the binding, scaled
  rule = -1 + 2*(U1 + U2) - 2*(U1**2 + U2**2 + 2*c*U1*U2) + 2*psi
  coef = lambda g: sp.expand(sp.series(g, eps, 0, 5).removeO()).coeff(eps, 4).coeff(m2).coeff(a)*r2
  return coef(ep), sp.expand(coef(rule))


def ballLaw():
  """ball: the vacuum ball law for observers at rest, lap_gamma N = 0, gamma = (1 + 2U) delta, two bodies at rest,
  with each joining rule; binding constants c_b arbitrary (any harmonic sum c_b/r_b in psi). largest residual at
  three points, to eps^4"""
  x, y, z, eps = sp.symbols('x y z epsilon', real=True)
  P = sp.Matrix([x, y, z])
  bodies = [(Q(1), sp.Matrix([Q(-1, 3), Q(1, 5), 0])), (Q(1, 2), sp.Matrix([Q(2, 3), Q(-1, 4), Q(1, 7)]))]
  dist = lambda zb: sp.sqrt(((P - zb).T*(P - zb))[0])
  Us = [eps**2*m/dist(zb) for m, zb in bodies]
  U = Us[0] + Us[1]
  c1, c2 = sp.symbols('c_1 c_2')
  psi = eps**4*(c1/dist(bodies[0][1]) + c2/dist(bodies[1][1]))
  points = ({x: Q(1, 2), y: Q(3, 2), z: Q(-1, 3)}, {x: Q(-2), y: Q(1, 3), z: Q(1, 2)}, {x: Q(5, 4), y: Q(-1), z: Q(2)})
  out = []
  for label, prods in (('K', 0), ('L', 1)):
    N = sp.sqrt(1 - 2*U + 2*(Us[0]**2 + Us[1]**2 + 2*prods*Us[0]*Us[1]) - 2*psi)
    gam = 1 + 2*U
    lap = sum(sp.diff(gam**Q(1, 2)*sp.diff(N, v), v) for v in (x, y, z))/gam**Q(3, 2)
    worst = 0
    for p in points:
      e = lap.subs(p).subs({c1: Q(3, 7), c2: Q(-5, 11)})
      e = sp.series(e, eps, 0, 5).removeO().subs(eps, 1)
      worst = max(worst, abs(sp.N(e, 30)))
    out.append((label, worst))
  return out


def show(e):
  """a number for the log: exact if it is a fraction, else to four figures; a difference below 1e-25 is 0"""
  if e.is_Rational:
    return str(e)
  f = float(sp.N(e, 30))
  return '0' if abs(f) < 1e-25 else '%.4g' % f


def finitePart(e, sym):
  """Hadamard's finite part at the origin: e on the sphere x = r n, its r^0 coefficient averaged over n (part D's)"""
  x, y, z, t, r, nx, ny, nz = sym
  e = e.subs(t, 0).subs({x: r*nx, y: r*ny, z: r*nz}, simultaneous=True)
  e = e.replace(lambda q: q.is_Pow and q.base.has(nx),                              #|r n|^2 = r^2
                lambda q: sp.Pow(sp.expand(sp.expand(q.base).subs(nx**2, 1 - ny**2 - nz**2)), q.exp))
  c = sp.series(sp.expand(e*r**3), r, 0, 4).removeO().coeff(r, 3)                   #its singular parts go to r^-3
  avg = 0
  for (i, j, l), coef in sp.Poly(sp.expand(c), nx, ny, nz).terms():                 #the sphere's average of each term
    if not (i % 2 or j % 2 or l % 2):
      avg += coef*sp.factorial2(i - 1)*sp.factorial2(j - 1)*sp.factorial2(l - 1)/sp.factorial2(i + j + l + 1)
  return avg


def pairMotion(m1, m2, sep, vel1, vel2):
  """pair: body 1's first post-Newtonian acceleration in the joined field, its finite part, less EIH's. c, beta and
  lam as in the notes above. returns, for each scale and for each rule, the difference along the line from body 2 to
  body 1 in units of m_1 m_2/r^3 and its size across"""
  x, y, z, t = sp.symbols('x y z t', real=True)
  r = sp.Symbol('r', positive=True)
  nx, ny, nz = sp.symbols('n_x n_y n_z', real=True)
  c, beta, lam = sp.symbols('c beta lam')
  X = sp.Matrix([x, y, z])
  v1, v2 = sp.Matrix(vel1), sp.Matrix(vel2)
  d = -sp.Matrix(sep)
  R = sp.sqrt(d.dot(d))
  n = d/R                                                                           #from body 2 to body 1
  a1, a2 = -m2*n/R**2, m1*n/R**2                                                    #Newton's accelerations
  p1, p2 = v1*t, sp.Matrix(sep) + v2*t                                              #the bodies' places
  u1, u2 = v1 + a1*t, v2 + a2*t                                                     #their present velocities
  r1, r2 = sp.sqrt((X - p1).dot(X - p1)), sp.sqrt((X - p2).dot(X - p2))
  n1, n2 = (X - p1)/r1, (X - p2)/r2
  U1, U2 = m1/r1, m2/r2
  U = U1 + U2
  Uj = U1*u1 + U2*u2                                                                #each body's potential carried at its velocity
  r12 = sp.sqrt((p1 - p2).dot(p1 - p2))
  boost = lambda Ub, ub, nb: Ub*Q(3, 2)*ub.dot(ub) + Ub/2*(ub.dot(ub) - nb.dot(ub)**2)   #the boost's psi_b
  intake = lambda mb, mo, ub, rb: -mb*(beta*mo/r12 + lam*ub.dot(ub)/2)/rb           #(m~_b - m_b)/r_b
  psi = boost(U1, u1, n1) + boost(U2, u2, n2) + intake(m1, m2, u1, r1) + intake(m2, m1, u2, r2)
  W = U1**2 + U2**2 + 2*c*U1*U2                                                     #-2W in g_00
  grad = lambda f: sp.Matrix([sp.diff(f, q) for q in (x, y, z)])
  gU = grad(U)
  along = lambda F: sp.Matrix([sum(v1[j]*sp.diff(F[i], q) for j, q in enumerate((x, y, z))) for i in range(3)])
  #per unit mass L = v^2/2 + U + v^4/8 + 3/2 U v^2 + U^2/2 - W + psi - 4 U_j v_j (part D's); Lagrange's equations at
  #body 1's velocity, its own acceleration inside the first post-Newtonian part being Newton's
  pn = (Q(3, 2)*v1.dot(v1)*gU + U*gU - grad(W) + grad(psi) - 4*grad(Uj.dot(v1)) - v1.dot(a1)*v1 - v1.dot(v1)*a1/2
        - 3*(sp.diff(U, t) + v1.dot(gU))*v1 - 3*U*a1 + 4*(sp.diff(Uj, t) + along(Uj)))
  fp = sp.Matrix([finitePart(pn[i], (x, y, z, t, r, nx, ny, nz)) for i in range(3)])
  eih = ((5*m1*m2/R**3 + 4*m2**2/R**3 + (m2/R**2)*(Q(3, 2)*n.dot(v2)**2 - v1.dot(v1) + 4*v1.dot(v2) - 2*v2.dot(v2)))*n
         + (m2/R**2)*(4*n.dot(v1) - 3*n.dot(v2))*(v1 - v2))                         #EIH's first post-Newtonian part
  def split(vec):
    vec = vec.applyfunc(sp.simplify)
    return sp.simplify(vec.dot(n)/(m1*m2/R**3)), sp.sqrt(sum(q**2 for q in vec - vec.dot(n)*n))
  out = {}
  for p in (c, beta, lam):
    out[str(p)] = split(fp.diff(p))
  for name, cv, bv, lv in RULES:
    out[name] = split(fp.subs({c: cv, beta: bv, lam: lv}) - eih)
  out['EIH'] = sp.simplify(eih.dot(n))                                              #EIH's own, along n
  return out, R*v2.dot(v2)/(2*m1)


def circle(m1, m2):
  """circle: the two bodies on Newton's circle round their centre of mass, R = M so that their relative speed is 1.
  A in omega^2 = (M/R^3)(1 + A M/R), from each body's finite part along its own n, for EIH and for each rule"""
  M = m1 + m2
  R = M
  v1, v2 = (0, m2/M, 0), (0, -m1/M, 0)
  out1, _ = pairMotion(m1, m2, (R, 0, 0), v1, v2)
  out2, _ = pairMotion(m2, m1, (-R, 0, 0), v2, v1)
  #the relative acceleration along n (from body 2 to body 1) is body 1's along its n plus body 2's along its own, and
  #omega^2 R = M/R^2 less its first post-Newtonian part, so A = -(that part) R^3/M^2
  A = {'EIH': -(out1['EIH'] + out2['EIH'])*R**3/M**2}
  for name, cv, bv, lv in RULES:
    A[name] = A['EIH'] - (out1[name][0] + out2[name][0])*m1*m2/M**2
  return m1*m2/M**2, A


def main():
  from field_from_bodies import boosted
  folder = os.path.join(LOG_DIR, 'streamsPair', 'streamsPair_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []
  def say(s):
    lines.append(s)
    print(s, flush=True)
  say('the pair in the two streams\' own field, first order beyond Newton, harmonic coordinates, G = c = 1')
  say('symbolic (sympy): every figure is exact, so there is no step or integrator to converge')
  say('boost. one body\'s static field Lorentz-boosted to v, less U = m/r, g_0i = -4 U v, g_00 = -1 + 2U - 2U^2 + 2 psi_b')
  say('   (studies/field_from_bodies.py part A, whose psi is this psi_b), largest at three points, m = 3/2, v = 2/7:')
  for label, order, worst in boosted():
    say('   %-5s to eps^%d: %.1e' % (label, order, worst))
  ep, rule = equivalence()
  say('EP. g_00\'s term in m_2 a / r_2 near body 2 (a = U_1 there): its field at rest in body 1\'s clocks and rulers')
  say('   gives %s. the rules give %s, with c = 1 for L and 0 for K, beta = 1 for T and Lab and 0 for 0:' % (ep, rule))
  passed = {}
  for name, cv, bv, lv in RULES:
    value = rule.subs({sp.Symbol('c', positive=True): cv, sp.Symbol('beta', positive=True): bv})
    passed[name] = ['EP'] if value == ep else []
    say('   %-52s %s' % (name, value))
  say('ball. the vacuum ball law for observers at rest between two bodies at rest, largest residual at three points to')
  say('   eps^4, binding constants arbitrary:')
  for label, worst in ballLaw():
    say('   %s (%s): %.1e' % (label, 'squares add' if label == 'K' else 'slowings multiply', worst))
    for name, cv, bv, lv in RULES:
      if name[0] == label and worst < 1e-20:
        passed[name].append('ball')
  say('pair. body 1\'s finite-part acceleration in the joined field less EIH\'s, along the line from body 2 to body 1')
  say('   in units of m_1 m_2/r^3, and its size across')
  pairPass = {name: True for name, cv, bv, lv in RULES}
  fmt = lambda pair: (show(pair[0]), show(pair[1]))
  for m1, m2, sep, v1, v2 in PAIRS:
    out, lamUnit = pairMotion(m1, m2, sep, v1, v2)
    say('   m_2/m_1 = %s' % (m2/m1))
    say('     %-61s %s, across %s' % ('what c adds (the products, L against K):', *fmt(out['c'])))
    say('     %-61s %s, across %s' % ('what beta adds (the others\' slowing of the clock):', *fmt(out['beta'])))
    say('     %-61s %s, across %s' % ('what lam adds (the body\'s own speed\'s slowing):', *fmt(out['lam'])))
    say('       (r v_2^2/(2 m_1) here: %s, so lam\'s along is a velocity term, not a binding one)' % show(lamUnit))
    for name, cv, bv, lv in RULES:
      say('     %-61s %s, across %s' % (name + ', less EIH:', *fmt(out[name])))
      pairPass[name] = pairPass[name] and fmt(out[name]) == ('0', '0')
  say('(EIH has 5 m_1 m_2/r^3 along the line: 4 from body 2\'s moving potential changing as body 2 accelerates, and 1')
  say(' from the binding (part D). products average to zero over the sphere, so the pair cannot tell K from L)')
  say('circle. the pair on Newton\'s circle: A in omega^2 = (GM/a^3)(1 + A GM/(a c^2)), written -3 + k nu, nu = m_1 m_2/M^2')
  say('   (docs/part4/moving-with-its-own-space.md: general relativity -3 + nu; the other body\'s field alone -3 + 3 nu)')
  ks = {}
  for m1, m2 in CIRCLES:
    nu, A = circle(m1, m2)
    say('   m_2/m_1 = %s, nu = %s:' % (m2/m1, nu))
    for name in ['EIH'] + [rule[0] for rule in RULES]:
      k = sp.nsimplify(sp.simplify((A[name] + 3)/nu))
      ks.setdefault(name, set()).add(k)
      say('     %-52s A = %s = -3 + %s nu' % (name, show(A[name]), k))
  say('verdict. the judges each rule passes:')
  for name, cv, bv, lv in RULES:
    judges = passed[name] + (['pair'] if pairPass[name] else []) + (['circle'] if ks[name] == ks['EIH'] else [])
    say('   %-52s %s%s' % (name, ', '.join(judges) if judges else 'none', ' - all four' if len(judges) == 4 else ''))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
