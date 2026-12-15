"""
step F4a, each body (notes/second-order-flow-design.md): each body's clock read from the carried field, against the
first law, at any mass ratio, exactly (sympy)

F1 (studies/second_order_flow_rule.py): at a body, at a fixed configuration, z^GR - z^alone = -(2 W^TT_ij v^i v^j +
4 X^TT), with W^TT = 4 pi G K * S and lap X^TT = W^TT_ij d_i d_j V (K the TT kernel, S = A1 + A2 + Cx: see
engine/second_order.py). each body's values:

  W^TT at body 1:   2 W^TT_ij v1 v1 = 8 pi G (m2 v1 v1 : K(y1 - y2) : v2 v2 + v1 . T . v1),
                    T = (G m1 m2/r^2)(alpha delta + beta n n); body 1's own part has no finite part
  X^TT at body 1:   X^TT(y1) = -(1/4 pi) integral W^TT_ij d_i d_j V/r1 = -G Q(S, d_i d_j V/r1). only U2 counts (U1's
                    part is centred on body 1 and has no TT part), and, W^TT being transverse,
                      integral (1/r2) d_i d_j(1/r1) W^TT_ij = integral (1/r1) d_i d_j(1/r2) W^TT_ij   (by parts twice)
                    while d_i d_j(1/r2)/r1 + d_i d_j(1/r1)/r2 = d_i d_j(1/(r1 r2)) - 2 d_(i(1/r1) d_j)(1/r2), whose
                    TT part is the cross stress's, -4 pi Cx/(G m1 m2). so
                      m1 X^TT(y1) = m2 X^TT(y2) = 2 pi G Q(S, Cx)
                    (half each of the sum that studies/second_order_clock_field.py checks)

the orbit at a fixed frequency moves under the field's force, and so does each body's distance from the centre: each
body's own equation of motion with L_TT = -H_TT(p = m v), H_TT = -4 pi G Q(S, S), on the circle (every vector turns
rigidly, so d/dt of dL/dv is Omega z x dL/dv). the bodies' radii rho1 and rho2 move by d1 and d2, and the Newtonian
clock 1 - G m_b/r - v_a^2/2 moves with them.

compared with F2 (studies/second_order_redshift.py): z_1^alone - z_1^GR = X1 (1 - X1)^2 (20 - X1 - 18 X1^2 +
9 X1^3)/8 x^3. alpha, beta and c0 are their exact values (3, -9)/(32 pi) and 1/(8 pi), which engine/second_order.py's
quadrature reproduces (studies/second_order_clock_field.py). G = M = c = 1.

writes logs/modelChecks/secondOrderClockBodies_<datetime>/summary.log. no integrator or step: exact

run: python3 studies/second_order_clock_bodies.py      (under a minute)
"""
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import sympy as sp

X1, W = sp.symbols('X1 Omega', positive=True)
PI = sp.pi
ALPHA, BETA, C0 = 3/(32*PI), -9/(32*PI), 1/(8*PI)
I3 = range(3)


def delta(i, j):
  return 1 if i == j else 0


def kernel(d):
  """the TT kernel K_ijkl(d) (engine/second_order.py's ttKernel), d a sympy 3-vector"""
  r = sp.sqrt(sum(c*c for c in d))
  n = [c/r for c in d]
  M = [[(delta(a, b) - n[a]*n[b])/(8*PI*r) for b in I3] for a in I3]
  def K(i, j, k, l):
    one = sp.Rational(1, 2)*(delta(i, k)*delta(j, l) + delta(i, l)*delta(j, k) - delta(i, j)*delta(k, l))/(4*PI*r)
    two = -sp.Rational(1, 2)*(delta(i, k)*M[j][l] + delta(j, l)*M[i][k] + delta(i, l)*M[j][k] + delta(j, k)*M[i][l])
    three = sp.Rational(1, 2)*(delta(i, j)*M[k][l] + delta(k, l)*M[i][j])
    t3 = delta(i, j)*delta(k, l) + delta(i, k)*delta(j, l) + delta(i, l)*delta(j, k)
    six = (delta(i, j)*n[k]*n[l] + delta(i, k)*n[j]*n[l] + delta(i, l)*n[j]*n[k] + delta(j, k)*n[i]*n[l]
           + delta(j, l)*n[i]*n[k] + delta(k, l)*n[i]*n[j])
    four = n[i]*n[j]*n[k]*n[l]
    return one + two + three + sp.Rational(3, 2)/r*(t3 - six + 3*four)/(96*PI)
  return K


def main():
  folder = os.path.join('logs', 'modelChecks', 'secondOrderClockBodies_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  m1, m2 = X1, 1 - X1
  y1 = sp.Matrix(sp.symbols('a1 a2 a3'))
  y2 = sp.Matrix(sp.symbols('b1 b2 b3'))
  v1 = sp.Matrix(sp.symbols('u1 u2 u3'))
  v2 = sp.Matrix(sp.symbols('w1 w2 w3'))
  d = y1 - y2
  r = sp.sqrt(d.dot(d))
  n = d/r
  K = kernel(list(d))
  QA = m1*m2*sum(v1[i]*v1[j]*K(i, j, k, l)*v2[k]*v2[l] for i in I3 for j in I3 for k in I3 for l in I3)
  def QAC(m, v):
    return m*(m1*m2/r**2)*(ALPHA*v.dot(v) + BETA*(n.dot(v))**2)
  QC = C0*m1**2*m2**2/r**3
  L = 4*PI*(2*QA + 2*QAC(m1, v1) + 2*QAC(m2, v2) + QC)            #L_TT = -H_TT

  #the circle: body 1 at rho1 on x, body 2 at -rho2, turning at Omega about z
  r0 = W**sp.Rational(-2, 3)
  rho1, rho2 = m2*r0, m1*r0
  at = {y1[0]: rho1, y1[1]: 0, y1[2]: 0, y2[0]: -rho2, y2[1]: 0, y2[2]: 0,
        v1[0]: 0, v1[1]: W*rho1, v1[2]: 0, v2[0]: 0, v2[1]: -W*rho2, v2[2]: 0}
  def force(y, v):
    """the field's generalized force on a body, dL/dy - d/dt dL/dv, on the circle"""
    g = sp.Matrix([sp.diff(L, c) for c in y]).subs(at)
    p = sp.Matrix([sp.diff(L, c) for c in v]).subs(at)
    rot = sp.Matrix([-W*p[1], W*p[0], 0])                        #Omega z x p
    return (g - rot).applyfunc(sp.simplify)
  F1, F2 = force(y1, v1), force(y2, v2)
  say('step F4a, each body: each body\'s clock read from the carried field, against the first law (F2), exactly')
  say('the field\'s force across the orbit (should be 0): body 1 %s, body 2 %s' % (F1[1], F2[1]))

  #each body's radius at fixed Omega: -m_a Omega^2 rho_a = -m1 m2/r^2 + (force outward)
  d1, d2 = sp.symbols('d1 d2')
  eqs = [sp.Eq(-m1*W**2*d1, 2*m1*m2/r0**3*(d1 + d2) + F1[0]),
         sp.Eq(-m2*W**2*d2, 2*m1*m2/r0**3*(d1 + d2) - F2[0])]
  sol = sp.solve(eqs, [d1, d2])
  dr = sp.simplify(sol[d1] + sol[d2])
  x = W**sp.Rational(2, 3)

  def bodyClock(ma, mb, rho_a, da, Wvv):
    """z^GR - z^alone at one body over x^3"""
    Xtt = 2*PI*(QAC(m1, v1) + QAC(m2, v2) + QC).subs(at)/ma       #m_a X^TT(y_a) = 2 pi Q(S, Cx)
    fixed = -(Wvv + 4*Xtt)
    moved = mb*dr/r0**2 - W**2*rho_a*da
    return sp.simplify(fixed/x**3), sp.simplify(moved/x**3)

  Kat = lambda i, j, k, l: K(i, j, k, l).subs(at)
  vv = lambda a, b: sum(a[i]*a[j]*Kat(i, j, k, l)*b[k]*b[l] for i in I3 for j in I3 for k in I3 for l in I3)
  W1 = 8*PI*(m2*vv(v1.subs(at), v2.subs(at)) + QAC(1, v1).subs(at))   #QAC(1, v) = v . T . v
  W2 = 8*PI*(m1*vv(v2.subs(at), v1.subs(at)) + QAC(1, v2).subs(at))
  f1, o1 = bodyClock(m1, m2, rho1, sol[d1], W1)
  f2, o2 = bodyClock(m2, m1, rho2, sol[d2], W2)
  law1 = -X1*(1 - X1)**2*(20 - X1 - 18*X1**2 + 9*X1**3)/8
  law2 = law1.subs(X1, 1 - X1)
  say()
  say('body 1, z^GR - z^alone over x^3:')
  say('  at a fixed configuration: %s' % sp.factor(f1))
  say('  the orbit and the centre moved: %s' % sp.factor(o1))
  say('  total: %s' % sp.factor(f1 + o1))
  say('  first law (F2): %s' % sp.factor(law1))
  say('  difference: %s' % sp.simplify(f1 + o1 - law1))
  say('body 2: total %s; first law %s; difference %s' % (sp.factor(f2 + o2), sp.factor(law2),
                                                          sp.simplify(f2 + o2 - law2)))
  say()
  say('  X1     body 1 direct   first law    body 2 direct   first law')
  for v in (sp.Rational(1, 2), sp.Rational(1, 5), sp.Rational(4, 5), sp.Rational(1, 20)):
    say('  %.2f   %+.6f       %+.6f    %+.6f       %+.6f' % (v, float((f1 + o1).subs(X1, v)), float(law1.subs(X1, v)),
                                                             float((f2 + o2).subs(X1, v)), float(law2.subs(X1, v))))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
