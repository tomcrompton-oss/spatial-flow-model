"""Part 4's argued step, computed: a circular binary's regularized motion in the MODEL'S time, not harmonic time.

studies/binary_regularized.py works each body's acceleration out from GR's first post-Newtonian Lagrangian in
harmonic time t, L(x, v, t), and takes Hadamard's finite part on a small sphere round the body. the model's time is
T, with t = T + eps phi(x, T) (+ eps^2 chi, a total derivative here). a geodesic extremizes the same proper time
whatever the time coordinate, so in T its Lagrangian is L' = L (dt/dT) with v = x'/(dt/dT):

    L'(x, x', T) = L + eps [ D (U - x'^2/2) + phi dU/dT ] + O(eps^2),   D = phi_T + grad phi . x'

(the rest energy's -c^2 dt/dT is a total derivative). near body b the J = 0 flow's potential is, from Bernoulli's
equation phi_T + |grad phi|^2/2 = U with phi constant along the body's path,

    phi = V_b . xi + S_E(|xi|),   xi = x - z_b(T),   dS_E/dr = -sqrt(2 m_b/r + 2 E),   E = U_other(z_b) + V_b^2/2

(the body's inflow carried at its velocity, streaming in equally every way; the other body's tide enters at
r^(7/2) and cannot reach the finite part). S_E is put in as its series to r^(5/2).

the test: Lagrange's equations for L' at points r n round each body, moving with it, at constant T; the finite part
of the acceleration; and omega^2 = 1 + eps k from the two bodies' relative acceleration, as binary_regularized.py
does. the body's place and velocity are the same in the two times (phi and D vanish at the body), and so is the
orbital frequency. if the argued step holds, k is the same as in harmonic time: -3 + eta for GR's whole metric.

run: python3 binary_model_time.py     (sympy)"""
import sys, time
import sympy as sp

x, y, z, t, eps = sp.symbols('x y z t epsilon', real=True)
r, s = sp.symbols('r s', positive=True)
nx, ny, nz = sp.symbols('n_x n_y n_z', real=True)
vx, vy, vz = sp.symbols('v_x v_y v_z', real=True)
q = sp.Symbol('q', positive=True)
X, V = sp.Matrix([x, y, z]), sp.Matrix([vx, vy, vz])
masses = [1/(1 + q), q/(1 + q)]
round_ = sp.Matrix([sp.cos(t), sp.sin(t), 0])
paths = [masses[1]*round_, -masses[0]*round_]
eta = sp.simplify(masses[0]*masses[1])
R = sp.Rational
KAPPA = sp.Symbol('kappa') if 'control' in sys.argv[1:] else 0


def potentials(g, which, binding=True):
  U, Uj, psi = 0, sp.zeros(3, 1), 0
  for b in which:
    zb = paths[b]
    vb = zb.diff(t)
    d = sp.sqrt(((X - zb).T*(X - zb))[0])
    others = sum(masses[o]/sp.sqrt(((zb - paths[o]).T*(zb - paths[o]))[0]) for o in (0, 1) if o != b) if binding else 0
    U += masses[b]/d
    Uj += masses[b]*vb/d
    psi += masses[b]/d*(R(3, 2)*(vb.T*vb)[0] - others) + R(1, 2)*sp.diff(masses[b]*d, t, 2)
  return U, Uj, psi


def lagrangian(g, modelTime=None):
  """GR's 1PN Lagrangian in harmonic time (g = 1), or less 4 U_j (g = 0); modelTime: the body whose local phi takes
  it to the model's time"""
  U, Uj, psi = potentials(g, (0, 1))
  v2 = (V.T*V)[0]
  L = v2/2 + U + eps*(v2**2/8 + R(3, 2)*U*v2 - U**2/2 + psi - 4*g*(Uj.T*V)[0])
  if modelTime is None:
    return L
  b = modelTime
  zb = paths[b]
  vb = zb.diff(t)
  xi = X - zb
  d2 = (xi.T*xi)[0]
  o = 1 - b
  E = masses[o]/sp.sqrt(((zb - paths[o]).T*(zb - paths[o]))[0]) + (vb.T*vb)[0]/2
  E = sp.simplify(E)                       #constant on the circle
  m = masses[b]
  #S_E = -integral of sqrt(2m/r + 2E): -sqrt(2m) (2 r^(1/2) + (E/3m) r^(3/2) - (E^2/20m^2) r^(5/2))
  S = -sp.sqrt(2*m)*(2*d2**R(1, 4) + E/(3*m)*d2**R(3, 4) - E**2/(20*m**2)*d2**R(5, 4))
  phi = (vb.T*xi)[0] + S + KAPPA*t      #KAPPA: a control - the model's clocks set fast by eps kappa, which must move k by 2 kappa
  D = sp.diff(phi, t) + sum(sp.diff(phi, c)*w for c, w in zip(X, V))
  return L + eps*(D*(U - v2/2) + phi*sp.diff(U, t))


def acceleration(L):
  p = sp.Matrix([L.diff(c) for c in V])
  M1 = (p.jacobian(V) - sp.eye(3)).applyfunc(lambda e: sp.expand(e).coeff(eps, 1))
  F = sp.Matrix([L.diff(c) for c in X]) - p.jacobian(X)*V - p.diff(t)
  F0 = F.applyfunc(lambda e: e.subs(eps, 0))
  return F0, F.applyfunc(lambda e: sp.diff(e, eps).subs(eps, 0)) - M1*F0


def sphereAverage(poly):
  double = lambda k: 1 if k <= 0 else k*double(k - 2)
  total = 0
  for (a, b, c), co in sp.Poly(sp.expand(poly), nx, ny, nz).terms():
    if not (a % 2 or b % 2 or c % 2):
      total += co*R(double(a - 1)*double(b - 1)*double(c - 1), double(a + b + c + 1))
  return sp.simplify(total)


def finitePart(expr, body):
  """the r^0 coefficient of expr on the sphere r n round the body, averaged over the sphere; expr may hold half powers
  of the body's own distance (r = s^2)"""
  zb, vb = paths[body].subs(t, 0), paths[body].diff(t).subs(t, 0)
  e = expr.subs(t, 0).subs({vx: vb[0], vy: vb[1], vz: vb[2]})
  e = e.subs({x: zb[0] + r*nx, y: zb[1] + r*ny, z: zb[2] + r*nz})
  N2 = nx**2 + ny**2 + nz**2
  swap = {}
  for P in e.atoms(sp.Pow):
    base = sp.expand(P.base)
    if sp.expand(base - r**2*N2) == 0:
      swap[P] = s**(4*P.exp)                                   #the body's own distance, r = s^2
    else:
      swap[P] = base.subs(nz**2, 1 - nx**2 - ny**2)**P.exp
  e = e.xreplace(swap).subs(r, s**2)
  e = sp.expand(sp.series(sp.expand(e)*s**10, s, 0, 11).removeO())
  return sphereAverage(e.coeff(s, 10))


def k_of(g, modelTime):
  parts = []
  for body in (0, 1):
    L = lagrangian(g, body if modelTime else None)
    a0, a1 = acceleration(L)
    parts.append([finitePart(a0[0], body), finitePart(a1[0], body), finitePart(a1[1], body)])
    print('    body', body, 'done', time.strftime('%H:%M:%S'), flush=True)
  newton = sp.simplify(-(parts[0][0] - parts[1][0]))
  k = sp.simplify(-(parts[0][1] - parts[1][1]))
  across = sp.simplify(parts[0][2] - parts[1][2])
  return newton, k, across


if __name__ == '__main__':
  control = 'control' in sys.argv[1:]
  for name, g in (("GR's whole metric (all five rules)", 1), ('without rule 5 (less 4 U_j)', 0))[:1 if control else 2]:
    for modelTime in ((True,) if control else (False, True)):
      print(name, '- in', "the model's time" if modelTime else 'harmonic time', flush=True)
      newton, k, across = k_of(g, modelTime)
      print('  k = -3 + %s eta   (Newton %s, across the line %s; exactly %s)'
            % (sp.simplify((k + 3)/eta), newton, across, sp.factor(k)), flush=True)
