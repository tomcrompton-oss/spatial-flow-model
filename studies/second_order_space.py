"""
step A of notes/second-order-design.md: does space, in the model's slicing, have a part that no change of spatial
coordinates and no rescaling removes, and does general relativity's space at the second order beyond Newton add one?

the measure is the Cotton-York tensor C_ij = eps_ikl d_k (R_lj - R delta_lj / 4) of space's metric. it vanishes for a
conformally flat space, and to first order in a perturbation h of flat space it is unchanged by h -> h + d_i xi_j +
d_j xi_i (a change of coordinates) and by h -> h + f delta (a rescaling). so the linear C of a term says whether the
term is geometry or only coordinates and scale. at the first order (c^-2) the linear C is the whole C. at the second
(c^-4) GR's harmonic-slice space is (1 + 2V + 2V^2) delta + 4 W_ij: the first part is conformally flat to all orders,
so the c^-4 part of C is the linear C of 4 W_ij. W enters the model's free-fall slice in the same way: changing the
slicing adds terms in g_00, g_0i and the slicing's gradient, none of which contain W before c^-6. W solves
lap W_ij = -d_i V d_j V for static bodies away from them (Blanchet, Faye and Ponsot's potentials), the field's own
stress.

the setting: a body of mass m (U1 = m/r, G = c = 1) in a static outside field U2, to first order in U2: a uniform field
(U2 = T z), where the equivalence principle says nothing can show, and a tide (U2 = T (x^2 - y^2)), where something
can. the model's flow is the eikonal one, |grad phi|^2 = 2U, solved along the body's radial rays to first order in
U2, and its space at the first order is 2U delta - u u (Part 2; studies/constraints.py).

cases, each the largest |C_ij| at three points:
  checks     a change of coordinates, a rescaling (both 0), a plane wave's TT part (not 0), one body (0)
  first      the harmonic slice, 2U delta (0); the model's slice, 2U delta - u u, in the uniform field and the tide
  second     4 W_ij's part in m T, in the uniform field and the tide

run: python3 studies/second_order_space.py     (about a minute; needs sympy)
writes logs/modelChecks/secondOrderSpace_<datetime>/summary.log
"""
import itertools
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import sympy as sp
from engine.logger import LOG_DIR

x, y, z = X = sp.symbols('x y z', real=True)
r = sp.sqrt(x*x + y*y + z*z)
m, T = sp.symbols('m T', positive=True)
POINTS = ((0.7, -0.4, 1.1), (-1.3, 0.5, 0.2), (0.3, 0.9, -0.6))


def cotton(h):
  """the linear Cotton-York tensor of delta + h"""
  d = sp.diff
  tr = sum(h[i][i] for i in range(3))
  R = [[sum(d(h[j][k], X[k], X[i]) + d(h[i][k], X[k], X[j]) - d(h[i][j], X[k], X[k]) for k in range(3))/2
        - d(tr, X[i], X[j])/2 for j in range(3)] for i in range(3)]
  Rs = sum(R[i][i] for i in range(3))
  S = [[R[i][j] - (Rs/4 if i == j else 0) for j in range(3)] for i in range(3)]
  return [[sum(sp.LeviCivita(i, k, l)*d(S[l][j], X[k]) for k in range(3) for l in range(3)) for j in range(3)]
          for i in range(3)]


def largest(h):
  C = [[c.subs({m: 1, T: 1}) for c in row] for row in cotton(h)]
  return max(abs(float(sp.N(c.subs(dict(zip(X, p)))))) for p in POINTS for row in C for c in row)


def diag(f):
  return [[f if i == j else 0 for j in range(3)] for i in range(3)]


def flowSpace(U2, dphi):
  """the model's first-order space, 2U delta - u u, to first order in U2: the part in U2. the flow's change dphi
  must meet the eikonal to that order, u1 . grad dphi = U2"""
  u1 = [sp.sqrt(2*m/r)*X[i]/r for i in range(3)]
  du = [sp.diff(dphi, X[i]) for i in range(3)]
  assert sp.simplify(sum(u1[i]*du[i] for i in range(3)) - U2) == 0
  return [[(2*U2 if i == j else 0) - u1[i]*du[j] - du[i]*u1[j] for j in range(3)] for i in range(3)]


def fieldStress(U2):
  """W_ij's part in m U2: lap W_ij = -(d_i U1 d_j U2 + d_i U2 d_j U1), solved with a sum of homogeneous terms
  (polynomials over powers of r); the solution is unique up to harmonic terms linear in x, whose C is 0"""
  U1 = m/r
  deg = sp.Poly(U2, *X).total_degree()
  W = [[None]*3 for _ in range(3)]
  for i in range(3):
    for j in range(i, 3):
      src = -(sp.diff(U1, X[i])*sp.diff(U2, X[j]) + sp.diff(U2, X[i])*sp.diff(U1, X[j]))
      trial, cs = 0, []
      for p, k in ((deg + 2, 3), (deg, 1), (deg - 2, -1)):
        if p < 0:
          continue
        for mono in itertools.combinations_with_replacement(X, p):
          c = sp.Symbol('c%d' % len(cs))
          cs.append(c)
          trial += c*sp.Mul(*mono)/r**k
      lap = lambda f: sp.diff(f, x, 2) + sp.diff(f, y, 2) + sp.diff(f, z, 2)
      resid = sp.expand((lap(trial) - src/(m*T))*r**5)   #every power of r left is even, so this is a polynomial
      eqs = sp.Poly(sp.fraction(sp.together(resid))[0], *X).coeffs()   #a polynomial over a power of r^2
      sol = next(iter(sp.linsolve(eqs, cs)))
      W[i][j] = W[j][i] = m*T*trial.subs(dict(zip(cs, sol))).subs({c: 0 for c in cs})
      for q in POINTS:   #the solution meets the equation
        assert abs(float((lap(W[i][j]) - src).subs({m: 1, T: 1}).subs(dict(zip(X, q))))) < 1e-12
  return W


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderSpace_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['SECOND-ORDER SPACE (step A of notes/second-order-design.md): the largest |C_ij|, the linear Cotton-York'
           ' tensor, at three points', 'method: sympy, exact derivatives, evaluated at the points (m = T = 1); no'
           ' step or integrator', '']
  def row(label, h, expect):
    lines.append('  %-62s %10.3g   %s' % (label, largest(h), expect))
    print(lines[-1], flush=True)
  lines.append('CHECKS')
  xi = [x*y*z, sp.sin(x)*z, y**3]
  row('a change of coordinates, d_i xi_j + d_j xi_i', [[sp.diff(xi[j], X[i]) + sp.diff(xi[i], X[j])
                                                        for j in range(3)] for i in range(3)], '(0)')
  row('a rescaling, f delta', diag(sp.exp(x*y)*z), '(0)')
  wave = diag(0)
  wave[0][0], wave[1][1] = sp.cos(z), -sp.cos(z)
  row('a plane wave\'s TT part', wave, '(not 0)')
  u1 = [sp.sqrt(2*m/r)*X[i]/r for i in range(3)]
  row('one body in the model\'s slicing, 2U delta - u u', [[(2*m/r if i == j else 0) - u1[i]*u1[j]
                                                            for j in range(3)] for i in range(3)], '(0: flat)')
  lines.append('FIRST ORDER (c^-2), the part in the outside field')
  row('the harmonic slice, 2U delta (tide)', diag(2*T*(x*x - y*y)), '(0)')
  row('the model\'s slice, 2U delta - u u, uniform field T z',
      flowSpace(T*z, 2*T/(5*sp.sqrt(2*m))*r**sp.Rational(3, 2)*z), '')
  row('the model\'s slice, 2U delta - u u, tide T (x^2 - y^2)',
      flowSpace(T*(x*x - y*y), 2*T/(7*sp.sqrt(2*m))*r**sp.Rational(3, 2)*(x*x - y*y)), '')
  lines.append('SECOND ORDER (c^-4), the field\'s own stress: 4 W_ij\'s part in m T')
  row('uniform field T z', [[4*w for w in rw] for rw in fieldStress(T*z)], '')
  row('tide T (x^2 - y^2)', [[4*w for w in rw] for rw in fieldStress(T*(x*x - y*y))], '')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
