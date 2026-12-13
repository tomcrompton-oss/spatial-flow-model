"""
step W5 of notes/second-order-waves.md: the model's flux for a circular binary at the second order beyond Newton,
piece by piece, and what its pieces do to an inspiral's timing (step D of notes/second-order-design.md, redone)

the flux. F = (32/5) nu^2 x^5 [1 + f1 x + 4 pi x^(3/2) + f2 x^2], x = (G M Omega/c^3)^(2/3). step W1
(studies/second_order_flux.py) rebuilt f1 and f2 exactly from Blanchet's review and split f2 into seven pieces. each
piece is set here against the part of the model that supplies it:

  the orbit at the first order                   EIH's circle (Parts 2 to 4)
  the quadrupole at the first order              the seventh experiment (studies/wave_field_pn.py), with the grid's
                                                 retardation
  the octupole and current quadrupole, Newton    the fifth experiment (studies/wave_field_next.py)
  the orbit at the second order                  model 5.3 (engine/second_order.py): ADM's Hamiltonian with the
                                                 carried field's near zone fed back, equal to general relativity's
                                                 coefficient by coefficient (studies/second_order_feedback.py), so its
                                                 circle in harmonic coordinates is the review's eq. 373
  the quadrupole at the second order             steps W3 and W4: 2 (A2 - B1), split as W4 found it
  the octupole and current quadrupole, 1st order not built in the model (zero for equal masses)
  the hexadecapole and current octupole, Newton  carried by the grid in principle (every l up to LMAX, from Newton's
                                                 source), not read

the quadrupole's piece. the quadrupole's oscillating part on a circle goes as mu r^2 (A - B r^2 Omega^2/c^2), and
r^2 Omega^2/c^2 = x at the leading order, so its share of f2 is 2 (A2 - B1). W4's split
(studies/second_order_quadrupole_model.py, each part a quadratic in nu found by a fit through four mass ratios and
agreeing with these fractions to 8e-7) gives, in A2 and B1:

  the bodies and the first-order field   -4685/1512 + 22093 nu/1512 - 18481 nu^2/1512,   1151/378 - 841 nu/378 + 253 nu^2/378
  the carried field's near zone          10/3 - 94 nu/3 + 12 nu^2,                         4/3 - 8 nu/3
  the carried field's source             (4/63)(2 - 7 nu + nu^2),                          -(4/63)(2 - 7 nu + nu^2)
  each body alone                        0,                                                0
  each body's own W at the other         -2/3 + 5 nu,                                      0

the timing. the orbits between two frequencies, TaylorT4 to the second order with the tail, as step D
(studies/second_order_phasing.py), for:
  general relativity
  the model: the flow and the carried field, in the orbit and in the waves' source (every piece above)
  the model without the second solve: the carried field's near zone left out of the waves' source (the field solved
    once, for the waves, but its near zone not put back into the source of the next order)
  the model without the near zone anywhere: step D's IWM orbit, and no second solve

the energy, E = -(1/2) mu c^2 x [1 + e1 x + e2 x^2], e1 = -3/4 - nu/12, e2 = -27/8 + 19 nu/8 - nu^2/24: general
relativity's, which model 5.3 gives (its circle's e2 at nu = 1/4 is -2.783791, the formula's -2.783854, the gap the fit's)

cases: nu = 1/4 (1.4 + 1.4 solar masses) and 0.16 (q = 1/4); from x = 0.005 to 0.02 and from 10 Hz in the waves
(x = 0.00572 for 2.8 solar masses) to x = 1/6, as step D

settings (environment): PHASING_POINTS (the trapezium rule's points, 400001)

expected: the model's f2 is general relativity's, with two pieces taken from general relativity (the first-order odd
moments and the Newtonian l = 4 moments); leaving the near zone out of the waves' source moves f2 by 4 - 172 nu/3 +
24 nu^2

run: python3 studies/second_order_timing.py     (a few seconds; needs sympy)
writes logs/modelChecks/secondOrderTiming_<datetime>/summary.log
"""
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
import sympy as sp
from engine.logger import LOG_DIR

POINTS = int(os.environ.get('PHASING_POINTS', 400001))
nu = sp.symbols('nu')
R = sp.Rational

#f2's pieces (step W1, studies/second_order_flux.py), and the part of the model that supplies each
PIECES = [
  ('the orbit at the first order', R(10, 9)*(3 - nu)**2, 'EIH\'s circle (Parts 2 to 4)'),
  ('the quadrupole at the first order', (11869 - 28458*nu + 8541*nu**2)/R(1764), 'the seventh experiment'),
  ('the octupole and current quadrupole, Newtonian', -R(155, 56)*(3 - nu)*(1 - 4*nu), 'the fifth experiment'),
  ('the orbit at the second order', (65*nu - 12)/R(3), 'model 5.3'),
  ('the quadrupole at the second order', -(6889 + 11671*nu + 1157*nu**2)/R(756), 'steps W3 and W4'),
  ('the octupole and current quadrupole, first order', (1 - 4*nu)*(8152*nu - 7799)/R(3024), 'not built (GR\'s)'),
  ('the hexadecapole and current octupole, Newtonian', R(9280, 3969)*(1 - 3*nu)**2, 'not read (GR\'s)'),
]
F2_REVIEW = -R(44711, 9072) + R(9271, 504)*nu + R(65, 18)*nu**2

#W4's parts of A2 and B1
PARTS = [
  ('the bodies and the first-order field', -R(4685, 1512) + R(22093, 1512)*nu - R(18481, 1512)*nu**2,
   R(1151, 378) - R(841, 378)*nu + R(253, 378)*nu**2),
  ('the carried field\'s near zone', R(10, 3) - R(94, 3)*nu + 12*nu**2, R(4, 3) - R(8, 3)*nu),
  ('the carried field\'s source', R(4, 63)*(2 - 7*nu + nu**2), -R(4, 63)*(2 - 7*nu + nu**2)),
  ('each body alone', 0, 0),
  ('each body\'s own W at the other', -R(2, 3) + 5*nu, 0),
]
NEAR = 2*(PARTS[1][1] - PARTS[1][2])


def coefficients(nuv, model):
  e1, e2 = -0.75 - nuv/12, -27/8 + 19*nuv/8 - nuv*nuv/24
  f1, f15, f2 = -1247/336 - 35*nuv/12, 4*math.pi, float(F2_REVIEW.subs(nu, nuv))
  if model in ('no second solve', 'no near zone'):
    f2 -= float(NEAR.subs(nu, nuv))
  if model == 'no near zone':
    e2 += 2*(5*nuv/4 + 3*nuv*nuv/8)
    f2 += 3*nuv*nuv/2 - 2*nuv
  return e1, e2, f1, f15, f2


def orbits(nuv, x0, x1, model, points=POINTS):
  """the orbits between x0 and x1 (G = M = c = 1), TaylorT4 to the second order with the tail"""
  e1, e2, f1, f15, f2 = coefficients(nuv, model)
  x = np.linspace(x0, x1, points)
  t4 = 1 + (f1 - 2*e1)*x + f15*x**1.5 + (f2 - 2*e1*f1 - 3*e2 + 4*e1*e1)*x*x
  g = x**1.5/(2*math.pi)/(64/5*nuv*x**5*t4)
  return float(np.sum((g[1:] + g[:-1])*np.diff(x))/2)


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderTiming_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['THE MODEL\'S FLUX AT THE SECOND ORDER, AND THE TIMING (step W5 of notes/second-order-waves.md)',
           'method: f2\'s pieces exact (sympy) from steps W1 and W4; the orbits by TaylorT4 to the second order with '
           'the tail, the trapezium rule in x with %d points (checked with half as many)' % POINTS, '']
  def say(t):
    lines.append(t)
    print(t, flush=True)
  say('THE FLUX\'S x^2 COEFFICIENT f2, PIECE BY PIECE, AND WHAT SUPPLIES EACH IN THE MODEL')
  total = 0
  for name, f, src in PIECES:
    total += f
    say('  %-50s %-32s %9.4f   %s' % (name, sp.factor(f), float(f.subs(nu, R(1, 4))), src))
  say('  %-50s %-32s %9.4f' % ('the sum', sp.factor(total), float(total.subs(nu, R(1, 4)))))
  say('  the sum less the review\'s f2 (eq. 483): %s' % sp.simplify(total - F2_REVIEW))
  say('')
  say('THE QUADRUPOLE\'S PIECE, 2 (A2 - B1), SPLIT AS STEP W4 FOUND IT')
  qsum = 0
  for name, a2, b1 in PARTS:
    part = sp.expand(2*(a2 - b1))
    qsum += part
    say('  %-40s %-40s %9.4f' % (name, part, float(sp.sympify(part).subs(nu, R(1, 4)))))
  say('  the sum less W1\'s quadrupole piece: %s' % sp.simplify(qsum - PIECES[4][1]))
  say('')
  say('THE ORBITS between two frequencies (equal masses: 1.4 + 1.4 solar masses; nu = 0.16: q = 1/4)')
  models = ['GR', 'the model', 'no second solve', 'no near zone']
  say('  %-5s %-12s %11s %11s %18s %14s %16s' % ('nu', 'x', 'GR', 'the model', 'no second solve', 'no near zone',
                                                   'half the points'))
  for nuv in (0.25, 0.16):
    say('  nu = %.2f: f2 %.4f (GR and the model), %.4f (no second solve), %.4f (no near zone)' % (
        nuv, coefficients(nuv, 'GR')[4], coefficients(nuv, 'no second solve')[4], coefficients(nuv, 'no near zone')[4]))
    for x0, x1, label in ((0.005, 0.02, '0.005-0.02'), (0.00572, 1/6, '10 Hz-1/6')):
      n = {k: orbits(nuv, x0, x1, 'GR' if k == 'the model' else k) for k in models}
      h = {k: orbits(nuv, x0, x1, k, POINTS//2 + 1) for k in ('GR', 'no second solve')}
      say('  %-5.2f %-12s %11.2f %11.2f %11.2f (%+6.2f) %8.2f (%+6.2f) %+16.4f' % (
          nuv, label, n['GR'], n['the model'], n['no second solve'], n['no second solve'] - n['GR'],
          n['no near zone'], n['no near zone'] - n['GR'],
          (h['no second solve'] - h['GR']) - (n['no second solve'] - n['GR'])))
  say('')
  say('the model\'s column is general relativity\'s because its f2 and e2 are; the brackets are the differences from '
      'general relativity in orbits (the waves have two cycles an orbit); the last column is the change in the '
      'no-second-solve difference with half the points')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
