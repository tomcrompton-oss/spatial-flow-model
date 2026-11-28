"""reviewer: is 'Painleve-Gullstrand river + swirl 2GJ x r/(c^2 r^3), flat space, N = 1' Kerr to first order in the spin?
Take the model metric (G = c = 1, equatorial-plane-adapted spherical coords), change coordinates back to
Schwarzschild time and a shifted angle, and compare with Kerr (Boyer-Lindquist) expanded to O(a)."""
import sympy as sp
t, r, th, ph, M, a = sp.symbols('t r theta phi M a', positive=True)
J = M*a
# model: ds^2 = -dT^2 + (dr + sqrt(2M/r) dT)^2 + r^2 dth^2 + r^2 sin^2 (dph - (2J/r^3) dT)^2
# (swirl velocity 2 J x r / r^3 has angular velocity 2J/r^3 about the axis)
beta = sp.sqrt(2*M/r)
om = 2*J/r**3
dT, dr, dth, dph = sp.symbols('dT dr dth dph')
ds2_model = -dT**2 + (dr + beta*dT)**2 + r**2*dth**2 + r**2*sp.sin(th)**2*(dph - om*dT)**2
# to Schwarzschild time: T = t + f(r), f' = beta/(1 - beta^2); and phi = phi_BL + h(r), h' to be chosen
dt, dphB = sp.symbols('dt dphB')
hp = sp.Symbol('hp')
fp = beta/(1 - beta**2)
expr = sp.expand(ds2_model.subs({dT: dt + fp*dr, dph: dphB + hp*dr}))
# choose h' to kill the dr dphB term at O(a)
c_rphi = sp.simplify(expr.coeff(dr, 1).coeff(dphB, 1))
hsol = sp.solve(sp.Eq(sp.series(c_rphi, a, 0, 2).removeO(), 0), hp)[0]
print("h'(r) =", sp.simplify(hsol), " (O(a): a function of r only, so apsis-to-apsis angles are unchanged)")
expr = sp.expand(expr.subs(hp, hsol))
# Kerr, Boyer-Lindquist, to O(a)
Sig = r**2 + a**2*sp.cos(th)**2; Del = r**2 - 2*M*r + a**2
kerr = (-(1 - 2*M*r/Sig)*dt**2 - 4*M*a*r*sp.sin(th)**2/Sig*dt*dphB + Sig/Del*dr**2 + Sig*dth**2
        + (r**2 + a**2 + 2*M*a**2*r*sp.sin(th)**2/Sig)*sp.sin(th)**2*dphB**2)
diff = sp.expand(expr - kerr)
for X, Y in [(dt, dt), (dt, dr), (dt, dphB), (dr, dr), (dr, dphB), (dphB, dphB), (dth, dth), (dt, dth), (dr, dth), (dth, dphB)]:
    c = diff.coeff(X, 2) if X == Y else diff.coeff(X, 1).coeff(Y, 1)
    c0 = sp.simplify(sp.series(c, a, 0, 2).removeO())
    c2 = sp.simplify(sp.series(c, a, 0, 3).removeO() - c0)
    print('g_%s%s: model - Kerr to O(a): %s ; O(a^2) part: %s' % (X, Y, c0, sp.simplify(c2)))
