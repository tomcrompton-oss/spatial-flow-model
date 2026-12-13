"""
step W2 of notes/second-order-waves.md: the waves' source density at the second order beyond Newton, from the field's
own equation

in harmonic coordinates Einstein's equations are box h^ab = (16 pi G/c^4) tau^ab, h^ab = sqrt(-g) g^ab - eta^ab, and
tau^ab, the pseudo-tensor, is the waves' source: the bodies' and the field's own energy and stress (Blanchet's review,
arXiv:1310.1528 v6, eqs. 51-56). so the source density that the mass moments need,
  Sigma = (tau^00 + tau^ii)/c^2 = (c^2/16 pi G) box (h^00 + h^ii),
follows from the near-zone metric written in its potentials (eq. 161, to c^-6 in g_00 and g_ij and c^-5 in g_0i),
by applying box and putting in each potential's own wave equation (eqs. 159, 162, 163c):
  box V = -4 pi G sigma,   box V_i = -4 pi G sigma_i,   box W_ij = -4 pi G (sigma_ij - delta_ij sigma_kk) - d_i V d_j V,
  box X = -4 pi G V sigma_ii + W_ij d_ij V + 2 V_i d_t d_i V + V d_t^2 V + (3/2)(d_t V)^2 - 2 d_i V_j d_j V_i,
  box Z_ij = -4 pi G V (sigma_ij - delta_ij sigma_kk) - 2 d_(i V d_t V_j) + d_i V_k d_j V_k + d_k V_i d_k V_j
             - 2 d_(i V_k d_k V_j) - (3/4) delta_ij (d_t V)^2 - delta_ij d_k V_m (d_k V_m - d_m V_k)
(R_i enters h^00 + h^ii only after this order.) this is the carried field solved a second time from its own stress:
the terms of Sigma that are products of the potentials are the field's own energy and stress. everything is symbolic:
the potentials are any functions, so Sigma holds for any source, not only two bodies

the check: Sigma to the first order beyond Newton must give the review's statement that the mass moments then need only
the bodies (eq. 138): its products of potentials must be, at that order, a Laplacian plus compact terms

run: python3 studies/second_order_source.py     (a few minutes; needs sympy)
writes logs/modelChecks/secondOrderSource_<datetime>/summary.log and sigma.txt (Sigma, Sigma_i, Sigma_ab, as srepr)
"""
import itertools
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import sympy as sp
from engine.logger import LOG_DIR

t, x, y, z, s = sp.symbols('t x y z s')        #s = 1/c (G = 1)
X = (x, y, z)
F = lambda name: sp.Function(name)(t, x, y, z)
V = F('V')
Vi = [F('V%d' % i) for i in range(3)]
W = [[None]*3 for _ in range(3)]
Z = [[None]*3 for _ in range(3)]
sg = F('sigma')
sgi = [F('sigma%d' % i) for i in range(3)]
sgij = [[None]*3 for _ in range(3)]
for i in range(3):
  for j in range(i, 3):
    W[i][j] = W[j][i] = F('W%d%d' % (i, j))
    Z[i][j] = Z[j][i] = F('Z%d%d' % (i, j))
    sgij[i][j] = sgij[j][i] = F('sigma%d%d' % (i, j))
Xh = F('X')
Rh = [F('R%d' % i) for i in range(3)]
d = lambda f, v, n=1: sp.diff(f, v, n)
lap = lambda f: sum(d(f, v, 2) for v in X)
PI = sp.pi
ORDER = 6                                        #h to s^6


def trunc(e, n=ORDER):
  e = sp.expand(e)
  return sum(e.coeff(s, k)*s**k for k in range(n + 1))


def metric():
  """eq. 161, to c^-6 in g_00 and g_ij, c^-5 in g_0i (R_i's term, -8 R_i/c^5, cannot reach h^00 + h^ii by s^6 and
  is left out)"""
  VV = sum(v*v for v in Vi)
  g = sp.zeros(4, 4)
  g[0, 0] = -1 + 2*s**2*V - 2*s**4*V**2 + 8*s**6*(Xh + VV + V**3/6)
  for i in range(3):
    g[0, i + 1] = g[i + 1, 0] = -4*s**3*Vi[i] - 8*s**5*Rh[i]
    for j in range(3):
      g[i + 1, j + 1] = ((1 + 2*s**2*V + 2*s**4*V**2 + 8*s**6*(Xh + VV + V**3/6))*(1 if i == j else 0)
                         + 4*s**4*W[i][j] + 16*s**6*(Z[i][j] + V*W[i][j]/2 - Vi[i]*Vi[j]))
  return g


def gothic(g):
  """h^ab = sqrt(-g) g^ab - eta^ab, to s^6: g^-1 and ln(-g) by series in g - eta"""
  eta = sp.diag(-1, 1, 1, 1)
  D = (g - eta).applyfunc(trunc)
  M = (eta*D).applyfunc(trunc)                   #eta^-1 = eta
  M2 = (M*M).applyfunc(trunc)
  M3 = (M2*M).applyfunc(trunc)
  inv = (eta - M*eta + M2*eta - M3*eta).applyfunc(trunc)
  lng = trunc(M.trace() - M2.trace()/2 + M3.trace()/3)
  root = trunc(1 + lng/2 + lng**2/8 + lng**3/48)  #sqrt(-g) = exp(ln(-g)/2); ln(-g) starts at s^2
  return (root*inv - eta).applyfunc(trunc)


def boxSources():
  """each potential's box, as eq. 159, 162, 163c give it"""
  dV = [d(V, v) for v in X]
  tr = sum(sgij[k][k] for k in range(3))
  out = {V: -4*PI*sg}
  for i in range(3):
    out[Vi[i]] = -4*PI*sgi[i]
  for i in range(3):
    for j in range(i, 3):
      out[W[i][j]] = -4*PI*(sgij[i][j] - (tr if i == j else 0)) - dV[i]*dV[j]
      sym = lambda a, b: (a + b)/2
      zs = (-4*PI*V*(sgij[i][j] - (tr if i == j else 0))
            - 2*sym(dV[i]*d(Vi[j], t), dV[j]*d(Vi[i], t))
            + sum(d(Vi[k], X[i])*d(Vi[k], X[j]) + d(Vi[i], X[k])*d(Vi[j], X[k]) for k in range(3))
            - sum(d(Vi[k], X[i])*d(Vi[j], X[k]) + d(Vi[k], X[j])*d(Vi[i], X[k]) for k in range(3)))
      if i == j:
        zs += -sp.Rational(3, 4)*d(V, t)**2 - sum(d(Vi[m], X[k])*(d(Vi[m], X[k]) - d(Vi[k], X[m]))
                                                  for k in range(3) for m in range(3))
      out[Z[i][j]] = zs
  for i in range(3):
    out[Rh[i]] = (-4*PI*(V*sgi[i] - Vi[i]*sg) - 2*sum(dV[k]*d(Vi[k], X[i]) for k in range(3))
                  - sp.Rational(3, 2)*d(V, t)*dV[i])
  out[Xh] = (-4*PI*V*tr + sum(W[i][j]*d(V, X[i], 1).diff(X[j]) for i in range(3) for j in range(3))
             + 2*sum(Vi[i]*d(d(V, t), X[i]) for i in range(3)) + V*d(V, t, 2) + sp.Rational(3, 2)*d(V, t)**2
             - 2*sum(d(Vi[j], X[i])*d(Vi[i], X[j]) for i in range(3) for j in range(3)))
  return out


def replaceLaplacians(e, box):
  """every potential's Laplacian -> its box + s^2 d_t^2 (box = -s^2 d_t^2 + lap): d_xx P -> box P + s^2 d_tt P
  - d_yy P - d_zz P, so that the d_yy and d_zz parts cancel"""
  reps = {}
  for P, src in box.items():
    reps[sp.Derivative(P, (x, 2))] = src + s**2*d(P, t, 2) - sp.Derivative(P, (y, 2)) - sp.Derivative(P, (z, 2))
  return e.xreplace(reps)


def sigma():
  """Sigma to c^-4 (from h^00 + h^ii to s^6), Sigma_i = tau^0i/c to c^-2 (h^0i to s^5) and Sigma_ab = tau^ab at its
  leading order (h^ab to s^4)"""
  h = gothic(metric())
  H = trunc(h[0, 0] + h[1, 1] + h[2, 2] + h[3, 3])
  boxH = trunc(-s**2*d(H, t, 2) + lap(H), ORDER)
  box = boxSources()
  Sig = trunc(sp.expand(replaceLaplacians(sp.expand(boxH), box)), ORDER)
  Sig = sp.expand(Sig/(16*PI*s**2))               #(c^2/16 pi G) box(h^00 + h^ii)
  def boxOf(e, n):
    e = trunc(e, n)
    return trunc(sp.expand(replaceLaplacians(sp.expand(trunc(-s**2*d(e, t, 2) + lap(e), n)), box)), n)
  Sigi = [sp.expand(boxOf(h[0, i + 1], 5)/(16*PI*s**3)) for i in range(3)]       #(c^3/16 pi G) box h^0i
  Sigab = [[sp.expand(boxOf(h[a + 1, b + 1], 4)/(16*PI*s**4)) for b in range(3)] for a in range(3)]
  return sp.expand(trunc(Sig, ORDER - 2)), H, [trunc(q, 2) for q in Sigi], [[trunc(q, 0) for q in r] for r in Sigab]


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderSource_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['SECOND-ORDER SOURCE (step W2 of notes/second-order-waves.md): Sigma = (c^2/16 pi G) box(h^00 + h^ii) from '
           'the near-zone metric (Blanchet\'s review eq. 161) and its potentials\' own equations (eqs. 159, 162, 163c)',
           'method: sympy, exact, with the potentials any functions; no step or integrator', '']
  def say(s_):
    lines.append(s_)
    print(s_, flush=True)
  Sig, H, Sigi, Sigab = sigma()
  say('h^00 + h^ii to c^-6:')
  for k in range(2, ORDER + 1, 2):
    say('  c^-%d: %s' % (k, sp.simplify(H.coeff(s, k))))
  for k in range(0, ORDER - 1, 2):
    say('Sigma at c^-%d: %s' % (k, Sig.coeff(s, k)))
  say('Sigma_0 (tau^0x/c) at c^-0: %s' % Sigi[0].coeff(s, 0))
  say('Sigma_0 (tau^0x/c) at c^-2: %s' % Sigi[0].coeff(s, 2))
  say('Sigma_ab (tau^xy) at c^-0: %s' % Sigab[0][1].coeff(s, 0))
  say('Sigma_ab (tau^xx) at c^-0: %s' % Sigab[0][0].coeff(s, 0))
  #the check: at c^-2, Sigma's field term is a Laplacian, -lap(V^2)/2 pi, once lap V = -4 pi sigma (its c^-2 part,
  #s^2 d_t^2 V, belongs to the next order): so the mass moments need only the bodies at that order (eq. 138)
  first = Sig.coeff(s, 2) - (-lap(V**2)/(2*PI))
  first = sp.expand(first.xreplace({sp.Derivative(V, (x, 2)): -4*PI*sg - sp.Derivative(V, (y, 2))
                                    - sp.Derivative(V, (z, 2))}))
  say('')
  say('CHECK: Sigma at c^-2, less -lap(V^2)/2 pi (with lap V = -4 pi sigma): %s   (0: the moments need only the '
      'bodies at that order, as the review\'s eq. 138 says)' % first)
  with open(os.path.join(folder, 'sigma.txt'), 'w') as f:
    f.write(sp.srepr((Sig, Sigi, Sigab)))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
