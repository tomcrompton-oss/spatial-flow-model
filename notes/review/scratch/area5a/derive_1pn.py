"""Reviewer's independent derivation (area 5a). Standard 1PN metric, harmonic gauge (Poisson & Will):
   g_tt = -c^2 + 2U + 2(psi - U^2)/c^2,  g_tj = -4 U_j/c^2,  g_jk = (1 + 2U/c^2) delta_jk
re-sliced by t = T - S(x,T)/c^2  (the page's T = t + S/c^2), S = S0 + S1/c^2. Pointwise algebra: the symbols are the
values of the potentials and of S's first derivatives at a point. e = 1/c."""
import sympy as sp
e = sp.symbols('e', positive=True)
U, psi, S0T, S1T = sp.symbols('U psi S0T S1T')
Ux, Uy, ax, ay, bx, by = sp.symbols('U_x U_y S0x S0y S1x S1y')
c = 1/e
ST = S0T + e**2*S1T
dS = sp.Matrix([ax + e**2*bx, ay + e**2*by])
Uv = sp.Matrix([Ux, Uy])
gtt = -c**2 + 2*U + 2*(psi - U**2)*e**2
gtj = -4*Uv*e**2
gjk = (1 + 2*U*e**2)*sp.eye(2)
# dt = (1 - ST e^2) dT - dS.dx e^2
A = 1 - ST*e**2
GTT = gtt*A**2
GTi = -gtt*A*dS*e**2 + gtj*A
Gij = gjk + gtt*dS*dS.T*e**4 - (gtj*dS.T + dS*gtj.T)*e**2
gam = Gij
ulow = -GTi                      # g_Ti = -gamma_ij u^j
uup = gam.inv()*ulow
N2c2 = -GTT + (ulow.T*uup)[0]    # g_TT = -N^2 c^2 + u_i u^i
ser = lambda x, n: sp.series(sp.simplify(x), e, 0, n).removeO()
N2 = sp.expand(ser(N2c2*e**2, 5))
print('N^2 =', sp.collect(N2, e))
w = ax**2 + ay**2
newt = sp.expand(N2.coeff(e, 2))
print(' O(c^-2):', newt, '  -> N = 1 at Newtonian order iff  S0_T = |grad S0|^2/2 - U  (Bernoulli)')
pn = sp.expand(N2.coeff(e, 4).subs(S0T, w/2 - U))
print(' O(c^-4), with Bernoulli:', sp.factor(pn.subs({bx: 0, by: 0, S1T: 0})), '+', sp.expand(pn - pn.subs({bx: 0, by: 0, S1T: 0})))
# static bodies, |grad S0|^2 = 2U: put ay = 0, ax = sqrt(2U)
st = {S0T: 0, S1T: 0, Ux: 0, Uy: 0, ay: 0, ax: sp.sqrt(2*U)}
print(' static, S1 = 0, psi = 0:  N^2 - 1 =', sp.expand(N2.subs(st).subs({bx: 0, by: 0, psi: 0})) - 1, '   (N = 1 - 3U^2/c^4, NOT 1)')
print(' static: N = 1 at 1PN iff  grad S0 . grad S1 =', sp.solve(sp.expand(N2.subs(st)).coeff(e, 4), bx)[0]*sp.sqrt(2*U), ' (bx*|grad S0|)')
for i in range(2):
  print('u^%d =' % i, sp.collect(sp.expand(ser(uup[i], 3).subs(S0T, w/2 - U)), e))
print('static u^x, S along x, S1 from the N=1 condition (one body):',
      sp.simplify(ser(uup[0].subs(st).subs({psi: 0, by: 0, bx: 3*U**2/sp.sqrt(2*U)}), 3)), '  = -sqrt(2U)(1 - U/2c^2): |u|^2 = 2U(1 - U/c^2)')
G = sp.simplify(ser(gam[0, 0].subs(st), 3)), sp.simplify(ser(gam[1, 1].subs(st), 3))
print('static gamma along, across the flow:', G, '  (1 along, 1 + 2U/c^2 across)')
# what the engine's Part 2 model is: N = 1, u = -(1 - U/2c^2) grad S0, against the exact re-slicing by S0
print('exact re-slicing by S0 alone (static): u^x =', sp.simplify(ser(uup[0].subs(st).subs({bx: 0, by: 0}), 3)),
      ' N^2 =', sp.expand(N2.subs(st).subs({bx: 0, by: 0})))
