"""
step F4a of notes/second-order-flow-design.md: the bodies' clocks read from the carried field directly, against the
first law

step F1 (studies/second_order_flow_rule.py) found that, at a body, the flow alone's clock differs from general
relativity's by 2 W^TT_ij v^i v^j + 4 X^TT, at a fixed configuration (positions and velocities), with
  W^TT = 4 pi G K * S   (S = sum m v v delta + dU dU/(4 pi G), K the TT kernel Pi/k^2: engine/second_order.py)
  lap X^TT = W^TT_ij d_i d_j V
X^TT at one body needs its own integral. the clocks' sum weighted by mass does not: with V = sum G m_a/|x - y_a|,
  sum_a m_a X^TT(y_a) = -(1/(4 pi G)) integral W^TT_ij V d_i d_j V = (1/(4 pi G)) integral W^TT_ij d_i V d_j V
                      = 4 pi G Q(S, Cx)
by parts twice (W^TT is transverse; each body's own field stress has no TT part, and the surface terms vanish), and
  sum_a m_a W^TT_ij(y_a) v_a^i v_a^j = 4 pi G Q(S, A),   A = A1 + A2
so, at a fixed configuration, sum_a m_a (z_a^GR - z_a^alone) = -8 pi G Q(S, A) - 16 pi G Q(S, Cx), with the Q pieces
those of model 5.3 (Q(A1, A2) from the kernel, Q(A_a, Cx) = m_a alpha v_a^2 m1 m2/r^2, Q(Cx, Cx) = c0 m1^2 m2^2/r^3).
at a fixed orbital frequency the orbit also moves, by the field's force (H_TT = -4 pi G Q(S, S)), and the mass-weighted
sum moves with it by mu Omega^2 r dr; a shift of the centre of mass cancels in this sum, since sum m_a v_a = 0.

the first law's answer (F2, studies/second_order_redshift.py): z_1^alone - z_1^GR = X1 (1 - X1)^2 (20 - X1 - 18 X1^2
+ 9 X1^3)/8 x^3, and body 2's with X1 -> 1 - X1.

the study computes the direct sum from alpha, c0 and the kernel, by quadrature (engine/second_order.py's
fieldConstants, at two resolutions) and with their exact values, at several mass ratios, and compares. writes
logs/modelChecks/secondOrderClockField_<datetime>/summary.log

run: python3 studies/second_order_clock_field.py      (a minute or two)
"""
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from engine.second_order import fieldConstants, ttKernel


def firstLaw(X1):
  """z^alone - z^GR at x^3 for body 1, from F2"""
  return X1*(1 - X1)**2*(20 - X1 - 18*X1**2 + 9*X1**3)/8


def pieces(X1, r, Omega, alpha, c0, Kyyyy):
  """Q(A1, A2), Q(A1, Cx) + Q(A2, Cx), Q(Cx, Cx) on a circle (G = M = 1), velocities across the line of the bodies"""
  m1, m2 = X1, 1 - X1
  v = Omega*r
  v1, v2 = m2*v, m1*v
  a = m1*m2*v1*v1*v2*v2*Kyyyy/r                     #K(d) scales as 1/|d|; Kyyyy at unit separation
  b = (m1*v1*v1 + m2*v2*v2)*alpha*m1*m2/r**2
  c = c0*m1**2*m2**2/r**3
  return a, b, c


def directSum(X1, x, alpha, c0, Kyyyy):
  """sum_a m_a (z_a^GR - z_a^alone) at frequency x, over mu x^3: the fixed configuration's part and the orbit's move"""
  Omega = x**1.5
  r = Omega**(-2/3)
  mu = X1*(1 - X1)
  a, b, c = pieces(X1, r, Omega, alpha, c0, Kyyyy)
  fixed = -8*math.pi*(2*a + b) - 16*math.pi*(b + c)
  #H_TT(r, at fixed Omega) and its derivative in r, by a central difference (the pieces are powers of r)
  def H(rr):
    aa, bb, cc = pieces(X1, rr, Omega, alpha, c0, Kyyyy)
    return -4*math.pi*(2*aa + 2*bb + cc)
  h = 1e-4*r
  dHdr = (H(r + h) - H(r - h))/(2*h)
  dr = dHdr/(3*mu*Omega**2)                          #the circle's condition, moved by the field's force
  moved = mu*Omega**2*r*dr
  return fixed/(mu*x**3), moved/(mu*x**3), 3*H(r)/(mu*x**3)


def main():
  folder = os.path.join('logs', 'modelChecks', 'secondOrderClockField_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  say('step F4a (notes/second-order-flow-design.md): the clocks\' mass-weighted sum read from the carried field, '
      'against the first law (F2)')
  Kyyyy = float(ttKernel(np.array([[1.0, 0.0, 0.0]]))[0, 1, 1, 1, 1])
  sets = [('exact (ADM less Wilson and Mathews)', 3/(32*math.pi), 1/(8*math.pi))]
  for q in (dict(nr=48, nt=48, nphi=96), dict(nr=72, nt=72, nphi=144)):
    fc = fieldConstants(**q)
    sets.append(('quadrature %s' % q, fc['alpha'], fc['c0']))
  say('the TT kernel K_yyyy at unit separation along x: %.8f (32 pi K = %.6f)' % (Kyyyy, 32*math.pi*Kyyyy))
  for name, alpha, c0 in sets:
    say()
    say('%s: alpha = %.6f (32 pi alpha = %.5f), c0 = %.6f (8 pi c0 = %.5f)'
        % (name, alpha, 32*math.pi*alpha, c0, 8*math.pi*c0))
    say('  X1     at fixed configuration   orbit moved   direct sum   first law (F2)   3 H_TT   direct - first law')
    for X1 in (0.5, 0.2, 0.8, 0.05):
      fixed, moved, threeH = directSum(X1, 1e-3, alpha, c0, Kyyyy)
      d = fixed + moved
      law = -(X1*firstLaw(X1) + (1 - X1)*firstLaw(1 - X1))/(X1*(1 - X1))
      say('  %.2f   %+.6f                %+.6f     %+.6f    %+.6f        %+.6f %+.2e' % (X1, fixed, moved, d, law,
                                                                                           threeH, d - law))
  say()
  say('each figure is sum_a m_a (z_a^GR - z_a^alone)/(mu x^3), the same at every x (all terms scale as x^3; checked '
      'at x = 1e-3). per body the split needs X^TT at each body, its own integral: not computed here')
  say('no integrator or step: the quadrature is engine/second_order.py\'s, at the two resolutions shown')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
