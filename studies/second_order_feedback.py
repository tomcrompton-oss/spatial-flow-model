"""
the carried field's near zone fed back into the space two bodies move in, at the second order beyond Newton
(notes/second-order-design.md, after step C; engine/second_order.py)

step C found that space from the flow alone lacks the transverse-traceless (TT) part that the field's own stress
makes, so that two bodies move as in Wilson and Mathews' approximation, and that the field the model carries has that
part. here it is fed back: engine/second_order.py finds the TT field's energy from the carried field's source, for any
positions and momenta, as three pure numbers found by quadrature (alpha, beta and c0) and the TT kernel. the bodies then
move by Hamilton's equations with it added to the flow's Hamiltonian

cases:
  the field     alpha, beta and c0 at two quadratures, and the kernel's terms, against what general relativity's ADM
                Hamiltonian less Wilson and Mathews' implies: 3/(32 pi), -9/(32 pi), 1/(8 pi) and (3, 2, 3)/(64 pi).
                beta is the part of the pull that only an eccentric orbit feels (step C, on circles, did not test it)
  the Hamiltonian  flow + field against general relativity's, coefficient by coefficient
  circles       the energy's x^2 coefficient e2 from circular orbits found in each Hamiltonian, against general
                relativity's -27/8 + 19 nu/8 - nu^2/24
  periastron    eccentric orbits (e about 0.3) followed through three radial periods by Runge-Kutta's rule: the advance
                per radial period, k = K - 1, against general relativity's formula,
                k = (3/j^2)[1 + (5/4)(7 - 2 nu)/j^2 + (1/2)(5 - 2 nu) E], and Wilson and Mathews'
                (Damour, Jaranowski and Schafer 2000, eq 59), k = (3/j^2)[1 + (140 - 54 nu - 31 nu^2)/(16 j^2) +
                (60 - 18 nu - 41 nu^2) E/24]. the general relativity formula is quoted from memory; its circular
                limit, 3x + (27/2 - 7 nu) x^2, is checked in studies/second_order_energy.py. what differs from a
                formula at order j^-6 is the next order, so each comparison is made at two j

units G = M = c = 1 (engine/second_order.py)

settings (environment): FEEDBACK_STEPS (Runge-Kutta steps a radial period, 6000)

run: python3 studies/second_order_feedback.py     (about a minute)
writes logs/modelChecks/secondOrderFeedback_<datetime>/summary.log
"""
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
from engine.logger import LOG_DIR
from engine.second_order import (TwoBodies, fieldConstants, kernelTerms, SECOND_GR, SECOND_FLOW, feedbackTerms)

STEPS = int(os.environ.get('FEEDBACK_STEPS', 6000))
MODELS = ('GR', 'flow', 'flow+field')


def e2(model, nu):
  """e2 from circles: (E/(-x/2) - 1 - e1 x)/x^2 at x from 0.001 to 0.01, fitted by e2 + e3 x + e4 x^2"""
  b = TwoBodies(nu, model)
  e1 = -(9 + nu)/12
  xs, ys = [], []
  for x in np.linspace(0.001, 0.01, 12):
    j = 1/math.sqrt(x)
    for _ in range(30):                          #j for this x: x = Omega^(2/3)
      r, E, Om = b.circle(j)
      j *= (Om**(2/3)/x)**0.5
    r, E, Om = b.circle(j)
    xx = Om**(2/3)
    xs.append(xx)
    ys.append((E/(-xx/2) - 1 - e1*xx)/xx**2)
  xs = np.array(xs)
  return np.polyfit(xs, np.array(ys), 2)[-1]


def periastron(model, nu, j2, ecc=0.3, steps=STEPS, turns=3):
  """k = K - 1, the advance per radial period, and the orbit's E and j: started at periastron (Newton's for j, ecc)"""
  b = TwoBodies(nu, model)
  j = math.sqrt(j2)
  rp = j2/(1 + ecc)
  s = np.array([rp, 0.0, 0.0, j/rp])
  E = b.energy(s)
  T = 2*math.pi*(j2/(1 - ecc*ecc))**1.5          #Newton's radial period
  h = T/steps
  angles, rdot0 = [], 0.0
  phi_prev, s_prev = 0.0, s
  unwrapped = 0.0
  t = 0.0
  while len(angles) < turns + 1:
    s_new = b.step(s, h)
    t += h
    rdot = s_new[:2] @ b.derivative(s_new)[:2]
    if t > T/2 and rdot0 < 0 <= rdot:            #periastron passed: interpolate the angle where rdot = 0
      f = -rdot0/(rdot - rdot0)
      a0 = math.atan2(s[1], s[0])
      a1 = math.atan2(s_new[1], s_new[0])
      da = (a1 - a0 + math.pi) % (2*math.pi) - math.pi
      angles.append(unwrapped + da*f)
    a0 = math.atan2(s[1], s[0])
    a1 = math.atan2(s_new[1], s_new[0])
    unwrapped += (a1 - a0 + math.pi) % (2*math.pi) - math.pi
    rdot0, s = rdot, s_new
  K = (angles[-1] - angles[0])/(2*math.pi*(len(angles) - 1))
  jz = s[0]*s[3] - s[1]*s[2]
  return K - 1, E, jz


def formulas(nu, E, j):
  gr = 3/j**2*(1 + 1.25*(7 - 2*nu)/j**2 + 0.5*(5 - 2*nu)*E)
  wm = 3/j**2*(1 + (140 - 54*nu - 31*nu*nu)/(16*j**2) + (60 - 18*nu - 41*nu*nu)*E/24)
  return gr, wm


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderFeedback_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['SECOND-ORDER FEEDBACK: the carried field\'s near zone fed back into the space two bodies move in',
           'method: engine/second_order.py; the orbits by Runge-Kutta\'s rule of fourth order, %d steps a radial '
           'period (checked with half as many); G = M = c = 1' % STEPS, '']
  def say(s):
    lines.append(s)
    print(s, flush=True)
  say('THE FIELD (from the carried field\'s source, by quadrature)')
  for q in (dict(nr=48, nt=48, nphi=96), dict(nr=72, nt=72, nphi=144)):
    c = fieldConstants(**q)
    say('  quadrature %d x %d x %d: alpha 32 pi = %.7f (3), beta 32 pi = %.7f (-9), c0 8 pi = %.7f (1)'
        % (q['nr'], q['nt'], q['nphi'], c['alpha']*32*math.pi, c['beta']*32*math.pi, c['c0']*8*math.pi))
  say('  the kernel\'s terms, 64 pi (k1, k2, k3) = (%.12f, %.12f, %.12f) (3, 2, 3)' % tuple(kernelTerms()*64*math.pi))
  say('')
  say('THE HAMILTONIAN: flow + field against general relativity, the largest difference in a coefficient')
  for nu in (0.25, 0.16, 0.05):
    gr = {(a, b, c): f(nu) for f, a, b, c in SECOND_GR}
    ff = {}
    for f, a, b, c in SECOND_FLOW + feedbackTerms():
      ff[a, b, c] = ff.get((a, b, c), 0.0) + f(nu)
    keys = set(gr) | set(ff)
    say('  nu = %.2f   %.1e   (flow alone: %.3f)' % (nu, max(abs(gr.get(k, 0.0) - ff.get(k, 0.0)) for k in keys),
        max(abs(gr.get(k, 0.0) - sum(f(nu) for f, a, b, c in SECOND_FLOW if (a, b, c) == k)) for k in keys)))
  say('')
  say('CIRCLES: the energy\'s x^2 coefficient e2')
  for nu in (0.25, 0.16):
    say('  nu = %.2f   general relativity %.6f   %s' % (nu, -27/8 + 19*nu/8 - nu*nu/24,
        '   '.join('%s %.6f' % (m, e2(m, nu)) for m in MODELS)))
  say('')
  say('PERIASTRON: k = K - 1 per radial period (e about 0.3), and the second order\'s part, (k - 3/j^2) j^4/3')
  for nu in (0.25, 0.16):
    for j2 in (400.0, 1600.0):
      ks = {}
      for m in MODELS:
        k, E, j = periastron(m, nu, j2)
        kh, _, _ = periastron(m, nu, j2, steps=STEPS//2)
        ks[m] = (k, E, j, kh)
      k, E, j, _ = ks['GR']
      fgr, fwm = formulas(nu, E, j)
      part = lambda v: (v - 3/j**2)*j**4/3
      say('  nu = %.2f  j^2 = %5.0f   formula: GR %.5f, Wilson and Mathews %.5f' % (nu, j2, part(fgr), part(fwm)))
      for m in MODELS:
        k, E, j, kh = ks[m]
        say('      %-11s %.5f   (half the steps: %.1e in k)' % (m, part(k), abs(k - kh)))
      say('      flow + field less GR: %.1e in k (k itself %.4e)' % (ks['flow+field'][0] - ks['GR'][0], ks['GR'][0]))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
