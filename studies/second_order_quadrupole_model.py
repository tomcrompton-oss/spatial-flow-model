"""
step W4 of notes/second-order-waves.md: the waves' quadrupole at the second order beyond Newton, split by the part of
the model that supplies each piece

the quadrupole is step W3's (studies/second_order_quadrupole_any.py): Theorem 7 of Blanchet's review with the source
densities of step W2, for two bodies on a circle, which gives the review's A2 and B1 (eq. 449). here the same terms
are sorted by where the model gets them:

  the bodies and the first-order field    each body's density in the other's metric, and products of the first-order
                                          potentials V and V_i between the bodies (the model's first order, Parts 2-4)
  the carried field's near zone           W's cross part (Fock's) and its motion part, sum m v v/r: the near zone of the
                                          field the model carries, G psi_ij = W_ij - (1/2) delta_ij W_kk (step B of
                                          notes/second-order-design.md, an identity)
  the carried field's source              Sigma_ab's cross stress, (dU1 dU2 + dU2 dU1 - delta dU1.dU2)/4 pi G, the
                                          source engine/wave_source.py and engine/wave_field.py use
  each body alone                         anything made of one body's fields alone: its own first-order products, its
                                          self part of W with its own potential, and its own stress in Sigma_ab (which
                                          the carried field's source leaves out: "it moves rigidly with the body and
                                          radiates nothing")
  each body's own W at the other          the self part of W, (G m_a)^2 (n n - delta)/4 r_a^2, the body's own field at
                                          the second order in harmonic coordinates, met by the other body's fields
                                          and at the other body

each group's share of A2 and B1 is found with step W3's integrator (Hadamard's partie finie at the bodies, the finite
part at infinity with r^B about the centre of mass). the groups add up to W3's total, which is the review's

expected: the parts add up to the review's A2 and B1 at every ratio; each body alone gives 0; and each part is a simple
quadratic in nu (the fractions the run prints)

run: python3 studies/second_order_quadrupole_model.py     (about ten minutes; needs sympy)
     RATIOS="0.5 0.7" picks the mass ratios (X1 = m1/m)
writes logs/modelChecks/secondOrderQuadrupoleModel_<datetime>/summary.log
"""
import importlib.util
import os
import sys
import time
from datetime import datetime
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))   #the project folder, for engine/
import numpy as np
import sympy as sp
from engine.logger import LOG_DIR

_spec = importlib.util.spec_from_file_location('w3any', os.path.join(HERE, 'second_order_quadrupole_any.py'))
w3 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(w3)
R, X1, eps, w, g, nu = w3.R, w3.X1, w3.eps, w3.w, w3.g, w3.nu
stf2, stf3, stf4, coeffs, ddt, d = w3.stf2, w3.stf3, w3.stf4, w3.coeffs, w3.ddt, w3.d

GROUPS = ['the bodies and the first-order field', 'the carried field\'s near zone', 'the carried field\'s source',
          'each body alone', 'each body\'s own W at the other']

#----- the bodies' own terms, exactly, with W_kk at each body tagged by its part
tS, tC, tM = sp.symbols('tS tC tM')
X2 = 1 - X1
m = {1: X1, 2: X2}
ypos = {1: sp.Matrix([X2, 0, 0]), 2: sp.Matrix([-X1, 0, 0])}
vel = {1: sp.Matrix([0, X2*w, 0]), 2: sp.Matrix([0, -X1*w, 0])}
compact = []
for a in (1, 2):
  b = 3 - a
  ya, va, ma, mb, vb = ypos[a], vel[a], m[a], m[b], vel[b]
  sb1 = 1 + eps*(R(3, 2)*vb.dot(vb) - ma)
  ab = ma*(ya - ypos[b])
  nab = ya - ypos[b]
  dt2rb = -ab.dot(nab) + (vb.dot(vb) - nab.dot(vb)**2)
  Va = mb*sb1 + eps*mb*dt2rb/2
  Vi = mb*vb
  Wkk = -tS*mb**2/2 + tC*ma*mb - tM*2*mb*vb.dot(vb)       #body b's self part, Fock's cross part, the motion part
  g00 = -1 + 2*Va*eps - 2*Va**2*eps**2
  g0i = -4*Vi*eps**R(3, 2)
  gsp = 1 + 2*Va*eps + 2*Va**2*eps**2
  mdet = -g00*(gsp**3 + 4*Wkk*eps**2)
  vv = g00 + 2*eps**R(1, 2)*g0i.dot(va) + eps*gsp*va.dot(va)
  s = sp.series((1 + va.dot(va)*eps)/(sp.sqrt(mdet)*sp.sqrt(-vv)), eps, 0, 3).removeO()
  s1 = sp.series(s, eps, 0, 2).removeO()
  sk = sp.series(1/(sp.sqrt(mdet)*sp.sqrt(-vv)), eps, 0, 2).removeO()
  Y, Y3, Y4 = stf2(ya), stf3(ya), stf4(ya)
  compact += [(coeffs(lambda i, j: ma*s*Y(i, j)), 0, 1),
              (coeffs(lambda i, j: ma*(8*mb**2 + 2*Wkk)*Y(i, j)), 0, eps**2),
              (coeffs(lambda i, j: ma*(R(4, 3)*Wkk - R(8, 3)*Vi.dot(va))*Y(i, j)), 0, eps**2),
              (coeffs(lambda i, j: ma*s1*ya.dot(ya)*Y(i, j)), 2, eps/14),
              (coeffs(lambda i, j: ma*ya.dot(ya)**2*Y(i, j)), 4, eps**2/504),
              (coeffs(lambda i, j: ma*(sk + 4*eps*mb)*sum(Y3(i, j, k)*va[k] for k in range(3))), 1, -R(20, 21)*eps),
              (coeffs(lambda i, j: ma*ya.dot(ya)*sum(Y3(i, j, k)*va[k] for k in range(3))), 3, -R(10, 189)*eps**2),
              (coeffs(lambda i, j: ma*sum(Y4(i, j, p, q)*va[p]*va[q] for p in range(3) for q in range(3))), 2,
               R(5, 54)*eps**2)]


def compactTotals():
  """the bodies' terms as (alpha, beta, gamma) totals, split by the tag of W_kk at the bodies"""
  tot = [0, 0, 0]
  for c, n, f in compact:
    dc = ddt(c, n)
    for i in range(3):
      tot[i] += sp.expand(f*dc[i])
  out = {}
  for name, sub in (('rest', {tS: 0, tC: 0, tM: 0}), ('S', {tS: 1, tC: 0, tM: 0}), ('C', {tS: 0, tC: 1, tM: 0}),
                    ('M', {tS: 0, tC: 0, tM: 1})):
    out[name] = [t.subs(sub) for t in tot]
  for name in ('S', 'C', 'M'):
    out[name] = [sp.expand(out[name][i] - out['rest'][i]) for i in range(3)]
  return out


#----- the field's terms, with each body's fields and W's parts tagged
x, y, z, R1, R2, v = w3.x, w3.y, w3.z, w3.R1, w3.R2, w3.v
X = (x, y, z)
s1, s2, wS1, wS2, wC, wM = sp.symbols('s1 s2 wS1 wS2 wC wM')


def buildTagged(X1v):
  """the integrands of step W3 (keys S.Y, S.V, K.M, AB.Y, VV.Y) with tags: s_a on body a's first-order fields, wS_a on
  its self part of W, wC on W's cross part and wM on its motion part"""
  X1v = sp.nsimplify(X1v); X2v = 1 - X1v
  mm = {1: X1v, 2: X2v}
  yp = {1: (X2v, 0, 0), 2: (-X1v, 0, 0)}
  vl = {1: (0, X2v*v, 0), 2: (0, -X1v*v, 0)}
  Rs = {1: R1, 2: R2}
  tag = {1: s1, 2: s2}
  def D(f, q):
    i = X.index(q)
    return sp.diff(f, q) + sp.diff(f, R1)*(q - yp[1][i])/R1 + sp.diff(f, R2)*(q - yp[2][i])/R2
  grad = lambda f: [D(f, q) for q in X]
  U = {a: tag[a]*mm[a]/Rs[a] for a in (1, 2)}
  V = U[1] + U[2]
  gU = {a: grad(U[a]) for a in (1, 2)}
  gV = [gU[1][i] + gU[2][i] for i in range(3)]
  dtV = sum(-sum(vl[a][i]*gU[a][i] for i in range(3)) for a in (1, 2))
  Vi = [tag[1]*mm[1]*vl[1][i]/R1 + tag[2]*mm[2]*vl[2][i]/R2 for i in range(3)]
  wSt = {1: wS1, 2: wS2}
  def Wself(a, i, j):
    q = [X[k] - yp[a][k] for k in range(3)]
    return wSt[a]*mm[a]**2/4*(q[i]*q[j]/Rs[a]**4 - d(i, j)/Rs[a]**2)
  def Wsig(i, j):
    return wM*sum(mm[a]*(vl[a][i]*vl[a][j] - d(i, j)*sum(c**2 for c in vl[a]))/Rs[a] for a in (1, 2))
  #Fock's cross part, as in step W3 (with r1 and r2 themselves, not half powers of their squares)
  Y1 = sp.symbols('p1 p2 p3'); Y2 = sp.symbols('q1 q2 q3')
  r1s = sp.sqrt(sum((X[k] - Y1[k])**2 for k in range(3))); r2s = sp.sqrt(sum((X[k] - Y2[k])**2 for k in range(3)))
  G = sp.log(r1s + r2s + sp.sqrt(sum((Y1[k] - Y2[k])**2 for k in range(3))))
  at = {Y1[k]: yp[1][k] for k in range(3)}; at.update({Y2[k]: yp[2][k] for k in range(3)})
  q1 = sp.expand(sum((X[k] - yp[1][k])**2 for k in range(3))); q2 = sp.expand(sum((X[k] - yp[2][k])**2 for k in range(3)))
  def fix(p):
    b_, ex = p.args
    bb = sp.expand(b_)
    if bb == q1: return R1**ex.p
    if bb == q2: return R2**ex.p
    return p
  def Wcross(i, j):
    e = (-mm[1]*mm[2]*(sp.diff(G, Y1[i], Y2[j]) + sp.diff(G, Y1[j], Y2[i]))).subs(at)
    return wC*e.replace(lambda p: p.is_Pow and p.exp.is_Rational and p.exp.q == 2, fix)
  W = [[Wself(1, i, j) + Wself(2, i, j) + Wsig(i, j) + Wcross(i, j) for j in range(3)] for i in range(3)]
  Wkk = W[0][0] + W[1][1] + W[2][2]
  PI = sp.pi
  dot = lambda a_, b_: sum(a_[i]*b_[i] for i in range(3))
  FS = (-R(7, 2)/PI*V*dot(gV, gV)
        - 1/PI*sum(W[a_][b_]*D(gV[a_], X[b_]) for a_ in range(3) for b_ in range(3))
        - 1/PI*dot(gV, grad(Wkk))
        - 2/PI*sum(Vi[i]*D(dtV, X[i]) for i in range(3))
        - 1/(2*PI)*dtV**2
        + 2/PI*sum(D(Vi[b_], X[a_])*D(Vi[a_], X[b_]) for a_ in range(3) for b_ in range(3)))
  FK = [R(3, 4)/PI*dtV*gV[k] + 1/PI*sum(gV[q]*(D(Vi[q], X[k]) - D(Vi[k], X[q])) for q in range(3)) for k in range(3)]
  r2 = x**2 + y**2 + z**2
  x2 = lambda i, j: X[i]*X[j] - r2*d(i, j)/3
  x3 = lambda i, j, k: X[i]*X[j]*X[k] - r2/5*(d(i, j)*X[k] + d(i, k)*X[j] + d(j, k)*X[i])
  def x4(i, j, p, q):
    idx = (i, j, p, q)
    pairs = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)), ((1, 2), (0, 3)), ((1, 3), (0, 2)), ((2, 3), (0, 1))]
    return (X[i]*X[j]*X[p]*X[q] - r2/7*sum(d(idx[P[0]], idx[P[1]])*X[idx[Q[0]]]*X[idx[Q[1]]] for P, Q in pairs)
            + r2**2/35*(d(i, j)*d(p, q) + d(i, p)*d(j, q) + d(i, q)*d(j, p)))
  ints = {'S.Y': (x2(0, 0) - x2(2, 2))*FS, 'S.V': (x2(1, 1) - x2(2, 2))*FS,
          'K.M': sum(x3(0, 1, k)*FK[k] for k in range(3)),
          'AB.Y': sum((x4(0, 0, p, q) - x4(2, 2, p, q))*gV[p]*gV[q] for p in range(3) for q in range(3))/(4*PI),
          'VV.Y': (x2(0, 0) - x2(2, 2))*V**2}
  return ints, {a: tuple(float(c) for c in yp[a]) for a in (1, 2)}


def split(e):
  """the parts of a tagged integrand, as {group: expression}. with no part of W (all w tags 0) the expression is a
  polynomial in s1 and s2: one body's alone (s2 = 0 or s1 = 0) is that body's own, the rest the cross products. W
  enters linearly: its cross and motion parts are the carried field's near zone; a self part is that body's own
  field (whether it meets its own body's fields or the other's)"""
  zero = {wS1: 0, wS2: 0, wC: 0, wM: 0}
  F0 = e.subs(zero)
  own1, own2 = F0.subs({s1: 1, s2: 0}), F0.subs({s1: 0, s2: 1})
  F0 = F0.subs({s1: 1, s2: 1})
  out = {'first': F0 - own1 - own2, 'own': own1 + own2}
  ones = {s1: 1, s2: 1}
  near = (e.subs({wS1: 0, wS2: 0, wC: 1, wM: 1}).subs(ones) - F0)
  ownW = (e.subs({wS1: 1, wS2: 1, wC: 0, wM: 0}).subs(ones) - F0)
  zero1, zero2 = {wS2: 0, wC: 0, wM: 0, s1: 1, s2: 0}, {wS1: 0, wC: 0, wM: 0, s1: 0, s2: 1}
  ownSame = (e.subs({wS1: 1}).subs(zero1) - e.subs({wS1: 0}).subs(zero1)
             + e.subs({wS2: 1}).subs(zero2) - e.subs({wS2: 0}).subs(zero2))
  out['near'] = near
  out['own'] = out['own'] + ownSame
  out['ownW'] = ownW - ownSame
  return out


def fieldGroups(X1v, say):
  ints, yp = buildTagged(X1v)
  exprs = {}
  for key, e in ints.items():
    if key == 'AB.Y':
      F0 = e.subs({s1: 1, s2: 1})
      own = e.subs({s1: 1, s2: 0}) + e.subs({s1: 0, s2: 1})
      exprs[(key, 'source')] = F0 - own
      exprs[(key, 'own')] = own
    else:
      for grp, ex in split(e).items():
        if sp.simplify(ex) != 0:
          exprs[(key, grp)] = ex
  fns = {k: sp.lambdify((x, y, z, R1, R2, v), ex, modules='numpy', cse=True) for k, ex in exprs.items()}
  I = w3.Integrator(fns, yp)
  val, logs = {}, {}
  for (key, grp) in exprs:
    for vv in ((0.0, 1.0) if key == 'S.Y' else (1.0,) if key in ('S.V', 'K.M') else (0.0,)):
      t, lg = I.total((key, grp), vv)
      val[(key, grp, vv)] = t
      logs[(key, grp, vv)] = max(abs(q) for q in lg)
  groups = {}
  for grp in ('first', 'near', 'source', 'own', 'ownW'):
    get = lambda key, vv: val.get((key, grp, vv), 0.0)
    S0 = get('S.Y', 0.0)
    c2 = get('S.Y', 1.0) - S0
    groups[grp] = [((sp.Float(S0) + w**2*sp.Float(c2), sp.Float(get('S.V', 1.0)), 0), 0, eps**2),
                   ((0, 0, 2*sp.Float(get('K.M', 1.0))), 1, -R(20, 21)*eps**2),
                   ((sp.Float(get('AB.Y', 0.0)), 0, 0), 2, R(5, 54)*eps**2),
                   ((sp.Float(get('VV.Y', 0.0)), 0, 0), 2, -eps**2/(2*sp.pi))]
  return groups, logs


def AB(tot, nuv):
  """A's g^2 and B's g coefficients from (alpha, beta, gamma) totals, with Kepler's law at the second order"""
  orbit = {w: sp.sqrt(1 + (-3 + nuv)*g + (6 + R(41, 4)*nuv + nuv**2)*g**2), eps: g}
  A = sp.series(sp.expand(tot[0]/nuv).subs(orbit), g, 0, 3).removeO()
  Bc = sp.series(sp.expand(tot[1]/nuv/eps).subs(orbit), g, 0, 2).removeO()
  return float(A.coeff(g, 2)), float(Bc.coeff(g, 1))


def ledger(X1v, say):
  X1r = sp.nsimplify(X1v)
  nuv = X1r*(1 - X1r)
  ct = compactTotals()
  fg, logs = fieldGroups(X1v, say)
  def total(parts):
    tot = [0, 0, 0]
    for c, n, f in parts:
      dc = ddt(tuple(sp.sympify(q) for q in c), n)
      for i in range(3):
        tot[i] += f*dc[i]
    return tot
  def plus(a_, b_):
    return [a_[i] + b_[i] for i in range(3)]
  sub = lambda T: [sp.sympify(t).subs(X1, X1r) for t in T]
  #the bodies' rest carries every lower order, so A2 and B1 come out of the whole; the other groups are pure eps^2
  rest = plus(sub(ct['rest']), total(fg['first']))
  rows = {GROUPS[0]: rest,
          GROUPS[1]: plus(plus(sub(ct['C']), sub(ct['M'])), total(fg['near'])),
          GROUPS[2]: total(fg['source']),
          GROUPS[3]: total(fg['own']),
          GROUPS[4]: plus(sub(ct['S']), total(fg['ownW']))}
  out = {k: AB(T, nuv) for k, T in rows.items() if k != GROUPS[0]}
  #the bodies' rest also holds the orbit's and the lower orders' share; take the others away from the whole for it
  whole = AB([sum(T[i] for T in rows.values()) for i in range(3)], nuv)
  out[GROUPS[0]] = (whole[0] - sum(out[k][0] for k in GROUPS[1:]), whole[1] - sum(out[k][1] for k in GROUPS[1:]))
  return float(nuv), out, whole, max(logs.values())


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks',
                        'secondOrderQuadrupoleModel_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  ratios = [float(q) for q in os.environ.get('RATIOS', '0.5 0.6 0.7 0.85').split()]
  lines = ['SECOND-ORDER QUADRUPOLE, SPLIT BY THE MODEL\'S PARTS (step W4 of notes/second-order-waves.md)',
           'method: step W3\'s (studies/second_order_quadrupole_any.py): the bodies\' terms exact (sympy), the '
           'field\'s by its integrator (partie finie at the bodies, finite part at infinity about the centre of '
           'mass, Gauss-Legendre between at its base grid); each term tagged by the part it comes from', '']
  def say(t):
    lines.append(t)
    print(t, flush=True)
  table = []
  for X1v in ratios:
    t0 = time.time()
    nuv, out, whole, lg = ledger(X1v, say)
    table.append((nuv, out))
    A2t = -461/1512 - 18395*nuv/1512 - 241*nuv**2/1512
    B1t = 1607/378 - 1681*nuv/378 + 229*nuv**2/378
    say('X1 = %.3f, nu = %.4f   (%.0fs; largest log coefficient in any part %.0e)' % (X1v, nuv, time.time() - t0, lg))
    say('  %-40s %14s %14s' % ('part', 'A2', 'B1'))
    for k in GROUPS:
      say('  %-40s %14.6f %14.6f' % (k, out[k][0], out[k][1]))
    say('  %-40s %14.6f %14.6f' % ('the whole', whole[0], whole[1]))
    say('  %-40s %14.6f %14.6f' % ('the review (eq. 449)', A2t, B1t))
    say('')
  if len(table) >= 4:
    #each part fitted as a + b nu + c nu^2 (one point more than the fit needs, as a check), against the simple
    #fractions the fits point to; the bodies' part is the review's less the others
    guess = {GROUPS[1]: ((R(10, 3), -R(94, 3), 12), (R(4, 3), -R(8, 3), 0)),
             GROUPS[2]: ((R(8, 63), -R(4, 9), R(4, 63)), (-R(8, 63), R(4, 9), -R(4, 63))),
             GROUPS[3]: ((0, 0, 0), (0, 0, 0)),
             GROUPS[4]: ((-R(2, 3), 5, 0), (0, 0, 0))}
    rev = ((-R(461, 1512), -R(18395, 1512), -R(241, 1512)), (R(1607, 378), -R(1681, 378), R(229, 378)))
    guess[GROUPS[0]] = tuple(tuple(rev[j][i] - sum(guess[k][j][i] for k in GROUPS[1:]) for i in range(3))
                             for j in range(2))
    say('EACH PART AS a + b nu + c nu^2: the fit through the %d ratios, the fractions it points to, and the largest '
        'difference of any ratio from those fractions' % len(table))
    nus = np.array([t[0] for t in table])
    Mx = np.vstack([np.ones_like(nus), nus, nus**2]).T
    for k in GROUPS:
      for j, name in ((0, 'A2'), (1, 'B1')):
        vals = np.array([t[1][k][j] for t in table])
        c = np.linalg.lstsq(Mx, vals, rcond=None)[0]
        gq = guess[k][j]
        exact = np.array([float(gq[0] + gq[1]*n_ + gq[2]*n_**2) for n_ in nus])
        say('  %-36s %s: fit %9.5f %+10.5f nu %+10.5f nu^2   fractions %s %s nu %s nu^2   largest difference %.0e' % (
            k, name, c[0], c[1], c[2], gq[0], gq[1], gq[2], np.abs(vals - exact).max()))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  with np.errstate(all='ignore'):
    main()
