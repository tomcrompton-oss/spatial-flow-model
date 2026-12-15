"""
step F1 of notes/second-order-flow-design.md: the model's variables at the second order beyond Newton, written out
from general relativity's near-zone metric by changing to the model's time, algebraically and exactly (sympy)

the model writes spacetime as ds^2 = -c^2 dT^2 + gamma_ij (dx^i - u^i dT)(dx^j - u^j dT): clocks moving with space
keep the time (lapse 1), u is the flow and gamma is space. general relativity's metric in harmonic coordinates, to the
second order (Blanchet's review eq 161; checked to be vacuum for a body in a tide by studies/second_order_flow.py), is

  g_00 = -1 + 2V/c^2 - 2V^2/c^4 + 8(X + V_k V_k + V^3/6)/c^6,  g_0i = -4V_i/c^3 - 8R_i/c^5,
  g_ij = delta_ij (1 + 2V/c^2 + 2V^2/c^4) + 4W_ij/c^4

the model's time is T = t + S(x, t)/c, with S the free-fall time's offset, and the spatial coordinates are kept: the
model's space is general relativity's harmonic space seen on the free-fall slices. (conformally flat space plus the
carried field, the design's first proposal, is not available: step A found that the model's first-order space,
2U delta - u u, is already not conformally flat in a tide.) with s_i = d_i S and sigma = dS/d(ct), counted in powers of
eps = 1/c,

  s_i = eps a_i + eps^3 b_i + eps^5 c_i,   sigma = eps^2 p + eps^4 q + eps^6 r

the study finds, at a point (all of it is algebra; no derivatives of the potentials are needed):
  lapse 1     g^{mu nu} d_mu (cT) d_nu (cT) = -1, order by order: the free-fall time's equation (Hamilton and
              Jacobi's; Bernoulli's at the first order, which is the model's ball law u^2/2 = Phi)
  the flow    u^i = -c gamma^ij g'_0j, to eps^5 (velocity units: to the second order beyond its Newtonian size)
  space       gamma_ij = g'_ij, to eps^4
  the clock   for a body moving at v through the point, (d tau/dT)^2 = 1 - gamma_ij w^i w^j/c^2 with w = v - u, to
              eps^6 (the redshift through x^3), checked against general relativity's (d tau/dt)^2 (dt/dT)^2, and the
              rate dT/dt = 1 + sigma + s.v/c written out
  the flow alone  the same with W -> W - W^TT and X -> X - X^TT (notes/second-order-design.md, step E2): what changes

writes logs/modelChecks/secondOrderFlowRule_<datetime>/summary.log. no integrator or step: everything is exact

run: python3 studies/second_order_flow_rule.py      (about a minute)
"""
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sympy as sp

eps = sp.Symbol('epsilon', positive=True)
V, X, p, q, r = sp.symbols('V X p q r')
I3 = range(3)
Vi = sp.symbols('V_x V_y V_z')
Ri = sp.symbols('R_x R_y R_z')
a = sp.symbols('a_x a_y a_z')
b = sp.symbols('b_x b_y b_z')
c = sp.symbols('c_x c_y c_z')
v = sp.symbols('v_x v_y v_z')
Wsym = sp.symbols('W_xx W_xy W_xz W_yy W_yz W_zz')
W = sp.Matrix([[Wsym[0], Wsym[1], Wsym[2]], [Wsym[1], Wsym[3], Wsym[4]], [Wsym[2], Wsym[4], Wsym[5]]])
N = 6                                          #orders of eps kept


def tr(f, n=N):
  f = sp.expand(f)
  return sum(f.coeff(eps, k)*eps**k for k in range(n + 1))


def recip(f, n=N):
  """1/f for f = 1 + (terms of order eps and above), as a polynomial in eps"""
  d = tr(f - 1, n)
  out, term = 1, 1
  for _ in range(n):
    term = tr(-term*d, n)
    out += term
  return tr(out, n)


def harmonic():
  """the harmonic metric g_{mu nu}, mu = 0 the time ct, to eps^6 in g_00, eps^5 in g_0i, eps^4 in g_ij"""
  VV = sum(x*x for x in Vi)
  g = sp.zeros(4, 4)
  g[0, 0] = -1 + 2*V*eps**2 - 2*V**2*eps**4 + 8*(X + VV + V**3/6)*eps**6
  for i in I3:
    g[0, i + 1] = g[i + 1, 0] = -4*Vi[i]*eps**3 - 8*Ri[i]*eps**5
    for j in I3:
      g[i + 1, j + 1] = (1 if i == j else 0)*(1 + 2*V*eps**2 + 2*V**2*eps**4) + 4*W[i, j]*eps**4
  return g


def inverse(g):
  """the inverse of a metric close to Minkowski's, as a series in eps"""
  eta = sp.diag(-1, 1, 1, 1)
  H = g - eta
  inv, term = eta, eta
  for _ in range(N):
    term = (-term*H*eta).applyfunc(lambda f: tr(f))
    if term == sp.zeros(4, 4):
      break
    inv = inv + term
  return inv.applyfunc(lambda f: tr(f))


def main():
  folder = os.path.join('logs', 'modelChecks', 'secondOrderFlowRule_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  say('step F1 (notes/second-order-flow-design.md): the model\'s free-fall time, flow, space and clocks at the second '
      'order, from the harmonic metric, exactly')
  g = harmonic()
  gi = inverse(g)
  s = [eps*a[i] + eps**3*b[i] + eps**5*c[i] for i in I3]
  sig = eps**2*p + eps**4*q + eps**6*r
  dT = [1 + sig] + s                             #d(cT) in the harmonic coordinates (ct, x)

  #lapse 1: g^{mu nu} dT_mu dT_nu = -1
  hj = tr(sum(gi[m, n]*dT[m]*dT[n] for m in range(4) for n in range(4)) + 1)
  say()
  say('LAPSE 1: the free-fall time\'s equation, g^{mu nu} d_mu(cT) d_nu(cT) + 1 = 0, order by order (a, b, c: the '
      'gradients of S at eps, eps^3, eps^5; p, q, r its rate at eps^2, eps^4, eps^6):')
  for k in range(0, N + 1):
    co = sp.factor_terms(sp.expand(hj.coeff(eps, k)))
    if co != 0:
      say('  eps^%d: %s = 0' % (k, co))

  #the metric in the model's coordinates (cT, x): dx0 = (d(cT) - s_i dx^i)/(1 + sigma)
  J = sp.zeros(4, 4)                             #dx^mu = J[mu, nu] dX^nu
  k1 = recip(1 + sig)
  J[0, 0] = k1
  for i in I3:
    J[0, i + 1] = tr(-s[i]*k1)
    J[i + 1, i + 1] = 1
  gp = (J.T*g*J).applyfunc(lambda f: tr(f))
  gamma = gp[1:, 1:].applyfunc(lambda f: tr(f, 4))
  H = gamma - sp.eye(3)
  ginv = (sp.eye(3) - H + H*H).applyfunc(lambda f: tr(f, 4))
  beta_low = [gp[0, i + 1] for i in I3]
  u = [tr(-sum(ginv[i, j]*beta_low[j] for j in I3), 5) for i in I3]     #u/c
  say()
  say('THE FLOW, u^i/c, order by order (x component; the others alike):')
  for k in (1, 3, 5):
    say('  eps^%d: %s' % (k, sp.factor_terms(sp.expand(u[0].coeff(eps, k)))))
  say()
  say('SPACE, gamma_ij, order by order (xx and xy components):')
  for k in (2, 4):
    say('  eps^%d: xx %s;  xy %s' % (k, sp.factor_terms(sp.expand(gamma[0, 0].coeff(eps, k))),
                                     sp.factor_terms(sp.expand(gamma[0, 1].coeff(eps, k)))))

  #the lapse from the transformed metric, as a check that the equation above is what makes it 1
  g00up = tr(inverse(gp)[0, 0])
  say()
  say('check: g\'^00 + 1 against the free-fall equation\'s left side: difference %s' % sp.expand(g00up + 1 - hj))

  #the clock of a body moving at v through the point (dx^i/dt = c eps v^i)
  vel = [1] + [eps*v[i] for i in I3]
  dtau_dt2 = tr(-sum(g[m, n]*vel[m]*vel[n] for m in range(4) for n in range(4)))
  rate = tr(1 + sig + sum(s[i]*eps*v[i] for i in I3))             #dT/dt along the path
  irate = recip(rate)
  w = [tr(eps*v[i]*irate - u[i], 5) for i in I3]                   #(dx/dT - u)/c
  model2 = tr(1 - sum(gamma[i, j]*w[i]*w[j] for i in I3 for j in I3))
  gr2 = tr(dtau_dt2*irate*irate)
  diff = sp.expand(model2 - gr2)
  #on the free-fall equation the two agree; use it to eliminate p, q, r
  sols = {}
  for k in (2, 4, 6):
    eq = sp.expand(hj.coeff(eps, k).subs(sols))
    var = {2: p, 4: q, 6: r}[k]
    sols[var] = sp.solve(eq, var)[0]
  diff = sp.simplify(sp.expand(diff.subs(sols)))
  say('check: the model\'s clock, 1 - gamma_ij w^i w^j, against general relativity\'s (d tau/dt)^2 (dt/dT)^2, with the '
      'free-fall equation used: difference %s' % diff)
  say()
  say('THE CLOCK in the model\'s terms: (d tau/dT)^2 = 1 - gamma_ij w^i w^j/c^2, w = v - u, with the free-fall rate '
      'dT/dt = 1 + sigma + s.v/c along the path. the redshift through x^3 needs:')
  say('  u to eps^5 (the c_i, fixed at eps^6 by the free-fall equation, which holds X), gamma to eps^4 (which holds W)')
  say('  on a circle with the configuration turning rigidly, the offset S is fixed in the turning frame, so dT/dt = 1 '
      'along each body and z_a = d tau/dT = sqrt(1 - gamma w w) at the body')

  say()
  say('THE FLOW, with the free-fall equation used for the rates p, q, r (x component):')
  for k in (1, 3, 5):
    say('  eps^%d: %s' % (k, sp.factor_terms(sp.expand(u[0].coeff(eps, k).subs(sols)))))
  say('SPACE, likewise (xx, xy):')
  for k in (2, 4):
    say('  eps^%d: xx %s;  xy %s' % (k, sp.factor_terms(sp.expand(gamma[0, 0].coeff(eps, k).subs(sols))),
                                     sp.factor_terms(sp.expand(gamma[0, 1].coeff(eps, k).subs(sols)))))

  #what enters where: which potentials reach u and gamma at each order
  say()
  say('WHAT ENTERS (the potentials in each order of u and gamma, after the free-fall equation fixes p, q, r):')
  pots = {'V': [V], 'V_i': list(Vi), 'W_ij': list(Wsym), 'R_i': list(Ri), 'X': [X]}
  for name, expr, ks in (('u', u[0], (1, 3, 5)), ('gamma_xx', gamma[0, 0], (2, 4)), ('gamma_xy', gamma[0, 1], (2, 4))):
    for k in ks:
      co = sp.expand(expr.coeff(eps, k).subs(sols))
      have = [nm for nm, syms in pots.items() if any(co.has(x) for x in syms)]
      say('  %s at eps^%d: %s' % (name, k, ', '.join(have) if have else 'none (only the gradients of S)'))
  hjhas = {k: [nm for nm, syms in pots.items() if any(sp.expand(hj.coeff(eps, k)).has(x) for x in syms)]
           for k in (2, 4, 6)}
  for k in (2, 4, 6):
    say('  the free-fall equation at eps^%d: %s' % (k, ', '.join(hjhas[k])))

  #the flow alone: W -> W - W^TT, X -> X - X^TT. W^TT and X^TT enter only where W and X do
  say()
  say('THE FLOW ALONE (W -> W - W^TT, X -> X - X^TT): W enters space at eps^4 additively and the free-fall equation at '
      'eps^6 through g^ij; X enters the free-fall equation at eps^6 only. so removing them changes gamma at eps^4 by '
      '-4 W^TT and the flow at eps^5, directly (+4 W_ij a_j) and through c_i, and nothing at lower order')
  dW = sp.expand(gamma[0, 1].coeff(eps, 4)).coeff(Wsym[1])
  say('  check: d gamma_xy/d W_xy at eps^4 = %s; d(free-fall eq at eps^6)/dX = %s' %
      (dW, sp.expand(hj.coeff(eps, 6)).coeff(X)))

  #the clock's change, derived: W -> W - WT (WT traceless), X -> X - XT, and c -> c + dc with the free-fall equation
  #at eps^6 kept (it fixes a.dc); the rate p, q, r as before
  WTs = sp.symbols('T_xx T_xy T_xz T_yy T_yz')
  WT = sp.Matrix([[WTs[0], WTs[1], WTs[2]], [WTs[1], WTs[3], WTs[4]], [WTs[2], WTs[4], -WTs[0] - WTs[3]]])
  XT = sp.Symbol('X_TT')
  dc = sp.symbols('dc_x dc_y dc_z')
  sub = {Wsym[0]: W[0, 0] - WT[0, 0], Wsym[1]: W[0, 1] - WT[0, 1], Wsym[2]: W[0, 2] - WT[0, 2],
         Wsym[3]: W[1, 1] - WT[1, 1], Wsym[4]: W[1, 2] - WT[1, 2], Wsym[5]: W[2, 2] - WT[2, 2], X: X - XT}
  sub.update({c[i]: c[i] + dc[i] for i in I3})
  alone = sp.expand(model2.subs(sub, simultaneous=True).subs(sols) - model2.subs(sols)).coeff(eps, 6)
  hjAlone = sp.expand(hj.coeff(eps, 6).subs(sub, simultaneous=True) - hj.coeff(eps, 6))
  #hjAlone = 0 fixes a.dc; eliminate dc_x
  dcx = sp.solve(hjAlone, dc[0])[0]
  alone = sp.simplify(sp.expand(alone.subs(dc[0], dcx)))
  want = sp.expand(4*sum(WT[i, j]*v[i]*v[j] for i in I3 for j in I3) + 8*XT
                   - 2*sum(v[i]*dc[i] for i in I3).subs(dc[0], dcx))
  say()
  say('THE FLOW ALONE\'S CLOCK. with W -> W - W^TT, X -> X - X^TT and the free-fall equation kept, the change in '
      '(d tau/dT)^2 at eps^6, less 4 W^TT_ij v^i v^j + 8 X^TT - 2 v.dc: %s' % sp.simplify(alone - want))
  say('  so the inflow a drops out, and z_alone - z_GR = 2 W^TT_ij v^i v^j + 4 X^TT - v.dc at each point. on a circle '
      'the offset S is fixed in the turning frame along the body, so the rate dT/dt is 1 there with or without the '
      'field, and -v.dc is the change in sigma, which cancels it: at the body, z_alone - z_GR = 2 W^TT_ij v^i v^j + '
      '4 X^TT, as in harmonic time (there: g_ij loses 4 W^TT/c^4 and g_00 loses 8 X^TT/c^6)')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
