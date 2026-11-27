"""reviewer: the test-particle EIH acceleration (studies/lapse_moon.py eihParticle) against the geodesic acceleration of the
harmonic 1PN metric, derived independently from the Lagrangian with sympy. Two bodies on circles (G = 1), a test particle
at a generic place and velocity. The 1PN coefficient (per 1/c^2) is compared for the term 0.5*(+-d.a_B)."""
import sympy as sp, numpy as np
x, y, t, eps = sp.symbols('x y t epsilon', real=True)
vx, vy = sp.symbols('v_x v_y', real=True)
m = [sp.Rational(7, 10), sp.Rational(3, 10)]; D = 1; om = 1   # G M = 1, a = 1, omega = 1
e = sp.Matrix([sp.cos(t), sp.sin(t)])
paths = [-m[1]*D*e, m[0]*D*e]
X, V = sp.Matrix([x, y]), sp.Matrix([vx, vy])
U, Uj, psi = 0, sp.zeros(2, 1), 0
for b in (0, 1):
    zb = paths[b]; vb = zb.diff(t)
    d = sp.sqrt(((X - zb).T*(X - zb))[0])
    o = 1 - b
    others = m[o]/sp.sqrt(((zb - paths[o]).T*(zb - paths[o]))[0])
    U += m[b]/d; Uj += m[b]*vb/d
    psi += m[b]/d*(sp.Rational(3, 2)*(vb.T*vb)[0] - others) + sp.Rational(1, 2)*sp.diff(m[b]*d, t, 2)
v2 = (V.T*V)[0]
L = v2/2 + U + eps*(v2**2/8 + sp.Rational(3, 2)*U*v2 - U**2/2 + psi - 4*(Uj.T*V)[0])
p = sp.Matrix([L.diff(c) for c in V])
F = sp.Matrix([L.diff(c) for c in X]) - p.jacobian(X)*V - p.diff(t)
M1 = (p.jacobian(V) - sp.eye(2)).applyfunc(lambda q: sp.expand(q).coeff(eps, 1))
F0 = F.applyfunc(lambda q: q.subs(eps, 0))
a1 = F.applyfunc(lambda q: sp.diff(q, eps).subs(eps, 0)) - M1*F0
pt = {x: 0.9, y: 0.35, vx: -0.2, vy: 0.6, t: 0.3}
a1n = np.array([float(a1[i].subs(pt)) for i in (0, 1)])

def eihParticle(xp, v, xs, vs, accs, gms, sign):
    acc = np.zeros(2)
    for b in range(2):
        d = xs[b] - xp; r = np.linalg.norm(d); nBA = d/r
        vb, ab = vs[b], accs[b]
        F_ = sum(gms[c]/np.linalg.norm(xp - xs[c]) for c in range(2) if c != b)
        S_ = sum(gms[c]/np.linalg.norm(xs[b] - xs[c]) for c in range(2) if c != b)
        br = (-4*gms[b]/r - 4*F_ - S_ + v @ v + 2*(vb @ vb) - 4*(v @ vb) - 1.5*(vb @ -nBA)**2 + sign*0.5*(d @ ab))
        acc += gms[b]*nBA/r**2*br + gms[b]/(r*r)*(-nBA @ (4*v - 3*vb))*(v - vb) + 3.5*gms[b]*ab/r
    return acc
tt = 0.3
ee = np.array([np.cos(tt), np.sin(tt)]); ww = np.array([-np.sin(tt), np.cos(tt)])
gm = [0.7, 0.3]
xs = [-0.3*ee, 0.7*ee]; vs = [-0.3*ww, 0.7*ww]; accs = [0.3*ee, -0.7*ee]
xp, v = np.array([0.9, 0.35]), np.array([-0.2, 0.6])
print('geodesic of the 1PN metric (sympy), 1PN coefficient:', a1n)
print('EIH with +0.5 (x_B - x_A).a_B (standard; cross_terms.py):', eihParticle(xp, v, xs, vs, accs, gm, +1))
print('EIH with 0.5*(-d @ ab)  (lapse_moon.py eihParticle):     ', eihParticle(xp, v, xs, vs, accs, gm, -1))
