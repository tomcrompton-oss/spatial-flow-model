"""
step D of notes/second-order-design.md, the part within reach: what the field-stress part of space does to a binary's
waves at the second order beyond Newton, through the orbit, and what that does to the phasing

step C (studies/second_order_energy.py) found that without the TT part of space at c^-4, the part the carried field's
near zone supplies, the dynamics are Wilson and Mathews' (IWM), and on circles:

  the energy     e2 = -27/8 + 19 nu/8 - nu^2/24  ->  + 2 kappa,   kappa = 5 nu/4 + 3 nu^2/8
  the separation r x = 1 + r1 x + r2 x^2:  r2 -> r2 + 3 nu^2/8 - nu/2     (at a given frequency)

the flux. the leading wave is the quadrupole's, F = (32/5) G mu^2 r^4 Omega^6/c^5, so at a given frequency a change dr/r
of order x^2 changes the flux's x^2 coefficient by 4 dr/(r x^2):

  f2 -> f2 + 3 nu^2/2 - 2 nu

that is the orbit's part, and the whole of it if the waves' source moments are GR's. they are not built here: at this
order the mass quadrupole has non-compact parts, the field's energy and stress at the first order beyond Newton,
in which W_ij enters (Blanchet's review), and the carried field would supply them only through a second iteration
(solve, form the field's stress, solve again). so the model's own f2 is not computed. GR's f2 is taken as
-44711/9072 + 9271 nu/504 + 65 nu^2/18, from memory: it could not be read in a copy of Blanchet's review, and must be
checked before a page quotes it. the difference below depends on it only weakly

the phasing. the orbits between two frequencies, N = integral (Omega/2 pi) dt, with dx/dt = -F/(dE/dx) expanded to the
second order (TaylorT4) and its tail term 4 pi x^(3/2), by the trapezium rule in x, for GR and for the IWM orbit
(e2 and f2 changed as above)

cases: nu = 1/4 (1.4 + 1.4 solar masses) and 0.16 (q = 1/4); from x = 0.005 to 0.02 (the inspiral of
wave_field_chirp.py) and from 10 Hz in the waves (x = 0.00572 for 2.8 solar masses) to x = 1/6

settings (environment): PHASING_POINTS (the trapezium rule's points, 400001)

run: python3 studies/second_order_phasing.py     (a second)
writes logs/modelChecks/secondOrderPhasing_<datetime>/summary.log
"""
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
from engine.logger import LOG_DIR

POINTS = int(os.environ.get('PHASING_POINTS', 400001))


def coefficients(nu, iwm):
  e1, e2 = -0.75 - nu/12, -27/8 + 19*nu/8 - nu*nu/24
  f1, f15, f2 = -1247/336 - 35*nu/12, 4*math.pi, -44711/9072 + 9271*nu/504 + 65*nu*nu/18
  if iwm:
    e2 += 2*(5*nu/4 + 3*nu*nu/8)
    f2 += 3*nu*nu/2 - 2*nu
  return e1, e2, f1, f15, f2


def orbits(nu, x0, x1, iwm, points=POINTS):
  """the orbits between x0 and x1 (G = M = c = 1)"""
  e1, e2, f1, f15, f2 = coefficients(nu, iwm)
  x = np.linspace(x0, x1, points)
  t4 = 1 + (f1 - 2*e1)*x + f15*x**1.5 + (f2 - 2*e1*f1 - 3*e2 + 4*e1*e1)*x*x     #F/(-dE/dx) over its leading term
  xdot = 64/5*nu*x**5*t4
  g = x**1.5/(2*math.pi)/xdot
  return float(np.sum((g[1:] + g[:-1])*np.diff(x))/2)


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderPhasing_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['SECOND-ORDER PHASING (step D of notes/second-order-design.md, the orbit\'s part)',
           'method: TaylorT4 to the second order with the tail, the trapezium rule in x with %d points (checked with '
           'half as many)' % POINTS, '']
  def say(s):
    lines.append(s)
    print(s, flush=True)
  say('THE FLUX\'S x^2 COEFFICIENT, f2, through the orbit (F = (32/5) nu^2 x^5 [1 + ... + f2 x^2])')
  for nu in (0.25, 0.16):
    gr = coefficients(nu, False)[4]
    say('  nu = %.2f   GR %.6f   the IWM orbit %.6f   (change 3 nu^2/2 - 2 nu = %.6f)'
        % (nu, gr, coefficients(nu, True)[4], 1.5*nu*nu - 2*nu))
  say('')
  say('THE ORBITS between two frequencies')
  say('  %-6s %-22s %12s %12s %10s %14s' % ('nu', 'x', 'GR', 'IWM', 'IWM - GR', 'half the points'))
  for nu in (0.25, 0.16):
    for x0, x1, label in ((0.005, 0.02, '0.005 to 0.02'), (0.00572, 1/6, '10 Hz (0.00572) to 1/6')):
      a, b = orbits(nu, x0, x1, False), orbits(nu, x0, x1, True)
      h = orbits(nu, x0, x1, True, POINTS//2 + 1) - orbits(nu, x0, x1, False, POINTS//2 + 1)
      say('  %-6.2f %-22s %12.2f %12.2f %10.3f %14.3f' % (nu, label, a, b, b - a, h))
  say('')
  say('the wave has two cycles an orbit, so the IWM orbit is about twice these in the waves\' cycles')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
