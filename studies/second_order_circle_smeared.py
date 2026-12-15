"""
step F4d (notes/second-order-flow-design.md): the assembly. each body's clock on the circle, z_1 = d tau_1/dt, as a
function of x = (G m Omega/c^3)^(2/3) through x^3, built from smeared bodies alone: the clock read the model's way
(F4b, studies/second_order_clock_whole.py) at the frequency the averaged motion gives (F4c,
studies/second_order_motion_smeared.py). compared with F2's general relativity (studies/second_order_redshift.py; BDLW
2010 eq. 63), and e_2 rebuilt by the first law

the units: G = m = 1, the bodies a unit apart in harmonic coordinates, eps = 1/c, so gamma = eps^2. at speed om the
velocities are om times the Newtonian circle's, v_a = om X_b (perpendicular to n12), with the configuration's own
order-reduced accelerations; om is the frequency of the rigid turn those velocities make

the steps
- at each of three speeds, om^2 = s = 0.64, 1, 1.69, the smeared clock's coefficients z2, z4, z6 (F4b) and body 1's
  momentum P_y and force F_x at eps^0, 2, 4 (F4c), each the finite part through the widths
- each coefficient is a polynomial in s of low degree (z2 and the eps^2 parts of F and P/om are linear in s, z4
  quadratic: the velocities enter in pairs, the jerk as -v and the snap as (3s - 2) y), so the quadratic through the
  three speeds gives its value and slope at s = 1 exactly; the eps^4 parts and z6 are needed only at s = 1
- the circle: the momentum turns rigidly, so dP/dt = -om P_y n and each body's condition is F_x + om P_y = 0. at the
  second order the centre of mass sits a distance delta (of order eps^4) from the Newtonian split, so body 1's radius
  is X2 + delta and body 2's X1 - delta; delta enters only the Newtonian momentum. the two bodies' conditions (body 2
  as body 1 of the mirrored share 1 - X1) are solved together, order by order, for s = 1 + w1 eps^2 + w2 eps^4 and
  delta, against BFP eq. 8.6, w1 = -3 + nu, w2 = 6 + 41 nu/4 + nu^2
- the clock: delta also enters z2's v^2, at eps^6
- z_1 = 1 + z2(s) eps^2 + z4(s) eps^4 + z6(s) eps^6 on that circle, with x = s^(1/3) eps^2, re-expanded in x, against
  F2's coefficients for general relativity
- the same assembly is run on BFP's exact values (eqs. 7.6, B2, B3 in 8.3): it must give F2's coefficients exactly,
  which checks the bookkeeping apart from the smearing
- e_2: the first law's Euler relation on the circle, M - 2 Omega J = m1 z1 + m2 z2 (Le Tiec, Blanchet and Whiting
  2012), with E = -(mu x/2)(1 + e1 x + e2 x^2) and dE = Omega dJ, fixes e2 from the x^3 coefficient of m1 z1 + m2 z2.
  for equal masses z1 = z2, by symmetry; general relativity's is -27/8 + 19 nu/8 - nu^2/24 = -2.7842 there

settings (environment): RATIOS (default "0.2 0.5": 0.2 is 0.35 and 1.4; each ratio is computed with its mirror 1 - X1, which
gives body 2),
WIDTHS, QUAD, LOCAL as in F4b and F4c (defaults "0.04 0.032 0.025 0.02 0.016 0.0125 0.01 0.008", 8,32,64,64,
48,24,48)
writes logs/modelChecks/secondOrderCircleSmeared_<datetime>/summary.log. no integrator or step: quadrature, at the
resolution shown

run: python3 studies/second_order_circle_smeared.py      (about half an hour; run it in the background)
"""
import os
import sys
import time
from datetime import datetime
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np
import sympy as sp
import second_order_clock_whole as whole
import second_order_motion_smeared as motion
from second_order_clock_whole import Config, SelfW, fitLaurent

SPEEDS = (0.8, 1.0, 1.3)


def smeared(cf, widths, q, loc):
  """the finite parts at w = 0: the clock (z2, z4, z6) and body 1's P_y, F_x at eps^0, 2, 4"""
  rows = []
  for w in widths:
    zf, Wf, Rf, Xf = whole.averages(cf, w, q, loc, (1, 1))
    zs, Ws, Rs, Xs = whole.averages(cf, w, q, loc, (1, 0))
    z0, _, _, _ = whole.averages(cf, w, q, loc, (0, 0), nonlocal_=False)
    Pf, Ff = motion.averages(cf, w, q, loc, (1, 1))
    Ps, Fs = motion.averages(cf, w, q, loc, (1, 0))
    P0, F0 = motion.averages(cf, w, q, loc, (0, 0), nonlocal_=False)
    rows.append(dict(z=[a - b + c for a, b, c in zip(zf, zs, z0)], W=Wf - Ws, R=Rf - Rs, X=Xf - Xs,
                     P=[a[1] - b[1] + c[1] for a, b, c in zip(Pf, Ps, P0)],
                     F=[a[0] - b[0] + c[0] for a, b, c in zip(Ff, Fs, F0)]))
  fit = lambda get: fitLaurent(widths, [get(r) for r in rows])[2]
  zc = [fit(lambda r, k=k: r['z'][k]) for k in range(3)]
  Wc = np.array([[fit(lambda r: r['W'][i, j]) for j in range(3)] for i in range(3)])
  Rc = np.array([fit(lambda r: r['R'][i]) for i in range(3)])
  Xc = fit(lambda r: r['X'])
  v1 = cf.v[0]
  zc[2] = zc[2] + 0.5*(-8*Xc + 16*(Rc @ v1) - 4*(v1 @ Wc @ v1))
  return dict(z=zc, P=[fit(lambda r, k=k: r['P'][k]) for k in range(3)],
              F=[fit(lambda r, k=k: r['F'][k]) for k in range(3)])


def exact(cf):
  PH, FH = motion.hadamard(cf)
  return dict(z=list(cf.bfpClock()), P=[p[1] for p in PH], F=[f[0] for f in FH])


def assemble(valsA, valsB, X1):
  """valsA[speed] = dict(z, P, F) for body 1 at share X1, valsB the same at share 1 - X1 (body 2, mirrored). the two
  bodies' circle conditions together give s = 1 + w1 eps^2 + w2 eps^4 and the centre of mass's offset: at the second
  order body 1 turns about a point delta = d eps^4 from where the Newtonian split puts it, so its radius is X2 + delta
  and body 2's X1 - delta. delta enters only through the Newtonian momentum, P_y += om delta, and through v^2 in the
  clock's z2, so the configurations computed (without it) serve. returns w1, w2, d and each body's z coefficients
  of x, x^2, x^3"""
  s, e, x = sp.symbols('s e x')
  ss = [om*om for om in SPEEDS]
  def interp(vals, get):
    #the quadratic in s through the three speeds
    return sp.interpolate(list(zip(ss, [get(vals[om], om) for om in SPEEDS])), s)
  w1, w2, d = sp.symbols('w1 w2 d')
  S = 1 + w1*e + w2*e**2                               #e stands for eps^2 here
  conds, zs = [], []
  for vals, sign in ((valsA, 1), (valsB, -1)):
    Pom = [interp(vals, lambda v, om, k=k: v['P'][k]/om) for k in range(3)]
    F = [interp(vals, lambda v, om, k=k: v['F'][k]) for k in range(3)]
    #F_x + om (P_y + om delta) = F_x + s (P_y/om + delta)
    cond = sum(e**k*(F[k] + s*Pom[k]) for k in range(3)) + s*sign*d*e**2
    conds.append(sp.expand(sp.series(cond.subs(s, S), e, 0, 3).removeO()))
    zs.append([interp(vals, lambda v, om, k=k: v['z'][k]) for k in range(3)])
  a1 = sp.solve(conds[0].coeff(e, 1), w1)[0]
  a1b = sp.solve(conds[1].coeff(e, 1), w1)[0]
  sol = sp.solve([c.coeff(e, 2).subs(w1, a1) for c in conds], [w2, d], dict=True)[0]
  Sv = 1 + a1*e + sol[w2]*e**2
  b1, b2 = sp.symbols('b1 b2')
  E = x*(1 + b1*x + b2*x**2)
  inv = sp.expand(sp.series((Sv**sp.Rational(1, 3)*e).subs(e, E), x, 0, 4).removeO() - x)
  sb = sp.solve([inv.coeff(x, 2), inv.coeff(x, 3)], [b1, b2], dict=True)[0]
  out = []
  for z, sign, X2 in ((zs[0], 1, 1 - X1), (zs[1], -1, X1)):
    #z2 = -V - v^2/2 with v^2 = s (X2 + sign delta)^2: the offset adds -s X2 sign delta at eps^6
    zser = 1 + sum(e**(k + 1)*z[k] for k in range(3)) - s*X2*sign*sol[d]*e**3
    zser = sp.series(zser.subs(s, Sv), e, 0, 4).removeO()
    zx = sp.expand(sp.series(zser.subs(e, E.subs(sb)), x, 0, 4).removeO())
    out.append([float(zx.coeff(x, k)) for k in (1, 2, 3)])
  return float(a1), float(a1b - a1), float(sol[w2]), float(sol[d]), out


def f2(X1):
  """F2's general relativity, z_1's coefficients of x, x^2, x^3"""
  return (-0.5*(1 - X1)*(3 - X1), -(1 - X1)*(27 + 15*X1 - 11*X1**2 + 5*X1**3)/24,
          (1 - X1)*(-27 + 11*X1 - 58*X1**2 + 22*X1**3 - 3*X1**4 + X1**5)/16)


def e2FromClocks(c3, nu):
  """e2 from the x^3 coefficient of m1 z1 + m2 z2 (m = 1), by M - 2 Omega J = sum m z with E = M - 1 and dE = Omega dJ"""
  x, e1, E2 = sp.symbols('x e1 E2')
  En = -(nu*x/2)*(1 + e1*x + E2*x**2)
  Om = x**sp.Rational(3, 2)
  J = sp.integrate(sp.expand(sp.diff(En, x)/Om), x)       #the constant of integration has no power of x to meet
  lhs = sp.expand(1 + En - 2*Om*J)
  sol = sp.solve(lhs.coeff(x, 3) - c3, E2)[0]
  return float(sol.subs(e1, -sp.Rational(3, 4) - nu/12))


def main():
  ratios = [float(x) for x in os.environ.get('RATIOS', '0.2 0.5').split()]
  widths = [float(x) for x in os.environ.get('WIDTHS', '0.04 0.032 0.025 0.02 0.016 0.0125 0.01 0.008').split()]
  nr, nt, nphi, nout = (int(x) for x in os.environ.get('QUAD', '8,32,64,64').split(','))
  loc = tuple(int(x) for x in os.environ.get('LOCAL', '48,24,48').split(','))
  q = dict(nr=nr, nt=nt, nphi=nphi, nout=nout, ball=0.2)
  folder = os.path.join('logs', 'modelChecks', 'secondOrderCircleSmeared_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  whole._SELFW = SelfW()
  say('step F4d: z_1(x) on the circle from smeared bodies (F4b\'s clock at F4c\'s frequency), against F2, and e2')
  say('quadrature: %s; the local average %s; widths %s; speeds %s' % (q, loc, widths, SPEEDS))
  say()
  out = {}
  data = {}
  def get(X1):
    if X1 not in data:
      t0 = time.time()
      ex, sm = {}, {}
      for om in SPEEDS:
        cf = Config(X1, om)
        ex[om] = exact(cf)
        sm[om] = smeared(cf, widths, q, loc)
      data[X1] = (ex, sm)
      say('  (X1 = %.2f computed at the three speeds, %.0f s)' % (X1, time.time() - t0))
    return data[X1]
  for X1 in ratios:
    nu = X1*(1 - X1)
    XB = round(1 - X1, 12)
    (exA, smA), (exB, smB) = get(X1), get(XB)
    say('X1 = %.2f, with body 2 from X1 = %.2f mirrored' % (X1, XB))
    for name, A, B in (('BFP\'s values', exA, exB), ('smeared', smA, smB)):
      w1, dw1, w2, d, (za, zb) = assemble(A, B, X1)
      out[(X1, name)] = (za, zb)
      say('  %s: Omega^2 = 1 %+.7f gamma %+.7f gamma^2   (8.6: %+.7f, %+.7f; differences %+.1e, %+.1e; the two '
          'bodies\' gamma terms differ by %.1e); the centre of mass offset %+.7f gamma^2' %
          (name, w1, w2, -3 + nu, 6 + 41*nu/4 + nu*nu, w1 - (-3 + nu), w2 - (6 + 41*nu/4 + nu*nu), dw1, d))
      for body, c, Xa in ((1, za, X1), (2, zb, XB)):
        target = f2(Xa)
        say('    body %d: z = 1 %+.7f x %+.7f x^2 %+.7f x^3   F2 (general relativity) %+.7f, %+.7f, %+.7f; '
            'differences %+.1e, %+.1e, %+.1e' % (body, c[0], c[1], c[2], target[0], target[1], target[2],
                                                 c[0] - target[0], c[1] - target[1], c[2] - target[2]))
    say()
  if 0.5 in ratios:
    say('e2 for equal masses, by the first law from 2 m1 z1 (z1 = z2 by symmetry):')
    for name in ('BFP\'s values', 'smeared'):
      e2 = e2FromClocks(out[(0.5, name)][0][2], 0.25)
      say('  %s: e2 = %+.6f   general relativity -27/8 + 19 nu/8 - nu^2/24 = %+.6f, difference %+.1e' %
          (name, e2, -27/8 + 19/32 - 1/384, e2 - (-27/8 + 19/32 - 1/384)))
  say()
  say('no integrator or step: quadrature only, at the resolution shown')
  with open(os.path.join(folder, 'summary.log'), 'w') as fh:
    fh.write('\n'.join(lines) + '\n')
  say('written to %s' % folder)


if __name__ == '__main__':
  main()
