"""
the model's inspiral with the waves the grid carries: the binary moved by the model's motion (EIH) and drained of its
EIH energy at the flux the wave field carries to the first order beyond Newton and the tail, against GR's rate and
phasing and against the model's inspiral as it stands (binary_inspiral.py: EIH plus Burke and Thorne's reaction, whose
rate is Peters' times 1 + (2 - 2 nu) x, where GR's is 1 - (743/336 + 11 nu/4) x + 4 pi x^(3/2))

the flux, F = F_N [1 + c1 x + c_{3/2} x^(3/2)], F_N = (32/5) (c^5/G) nu^2 x^5, with x = (G M Omega/c^3)^(2/3), from the
wave-field runs (notes/trace-free-field-design.md):
  c1       the n = 2 wave's x term, carried from the bodies' sigma on EIH's circle (wave_field_pn.py: -4.44047 at
           nu = 1/4, -4.67619 at 0.16), plus the odd harmonics' (1 - 4 nu) (25/896 + 1215/896), carried from Newton's
           source (wave_field_next.py: n = 3 1.00000 and n = 1 1 + 0.11 sqrt(x) of these shares as x -> 0; the
           shares are used)
  c_{3/2}  the tail, from the model's flowing space (wave_field_tail.py): 0.9992 of 4 pi
GR's: c1 = -1247/336 - 35 nu/12, c_{3/2} = 4 pi

the drain: the binary is drained at the flux, a balance, as wave_field_inspiral.py did at the leading order: an
acceleration a = -F grad_v E/|grad_v E|^2 (E the EIH orbit's energy, grad_v its slope in the relative velocity), so
dE/dt = -F exactly. a local reaction at this order (the field's standing part to its next term in kr, with the source
beyond Newton) is not built. on a circle this changes nothing in the rate: the rate is set by the flux and dE/dx

checks:
  the rate   circular orbits at x = 0.0005 to 0.01, 40 orbits each from EIH's exact circle (its own acceleration's, so
             the orbit starts round; the relation truncated at the first order starts it eccentric by x^2, and the
             wobble, averaged over the wrong period, drifts x by 1e-4 of the rate), less a control without the drain:
             x's rate over Peters'. its x term, from x <= 0.002 (less the carried tail, fitted as a + c x), against
             GR's -(743/336 + 11 nu/4); the same harness with binary_inspiral.py's reaction (EIH + Burke-Thorne) for
             the model as it stands, against its 2 - 2 nu. the expectation -F/(dE/dx) on EIH's exact circles is shown
             too: the run departs from it by order x^2, since EIH's equations keep their energy only to the first order
             beyond Newton
  the chirp  equal masses from x = 0.005 to 0.02 (about 11000 orbits): the orbits, for this inspiral, the model as it
             stands, and GR's to the same order (dx/dt from GR's E(x) and F(x) at this order, their ratio expanded,
             TaylorT4, or not, TaylorT1: the two differ by the order after, which sets how closely any two of these
             can agree)

settings (environment): WAVE_PER_ORBIT (the rate's steps an orbit: 2000; halved too), WAVE_CHIRP (the chirp's x
range: 0.005,0.02), WAVE_CHIRP_STEPS (its steps an orbit: 500; halved too)

writes logs/modelChecks/waveFieldChirp_<datetime>/summary.log

run: python3 studies/wave_field_chirp.py      (about 50 minutes on 9 cores, most of it the chirp)
"""
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
from engine.constants import C, G, MS
from engine.logger import LOG_DIR
from engine.radiation import EIHBinary

PER_ORBIT = int(os.environ.get('WAVE_PER_ORBIT', 2000))
TAIL = 0.9992*4*math.pi                                       #wave_field_tail.py, the flowing space
N2 = {0.25: -4.44047, 0.16: -4.67619}                         #wave_field_pn.py, the n = 2 wave's x term
MASSES = {0.25: (1.4, 1.4), 0.16: (1.4, 0.35)}
XS = (0.0005, 0.001, 0.002, 0.005, 0.01)
CHIRP = tuple(float(q) for q in os.environ.get('WAVE_CHIRP', '0.005,0.02').split(','))
CHIRP_STEPS = int(os.environ.get('WAVE_CHIRP_STEPS', 500))


def carried(nu):
  """the flux's coefficients as the wave field carries them: (c1, c_{3/2})"""
  return N2[nu] + (1 - 4*nu)*(25/896 + 1215/896), TAIL


def gr(nu):
  return -1247/336 - 35*nu/12, 4*math.pi


class DrainedBinary(EIHBinary):
  """EIH, drained of its EIH energy at F = F_N [1 + c1 x + c_{3/2} x^(3/2)] (coefficients None: Burke and Thorne's
  reaction, binary_inspiral.py's; False: no reaction)"""

  def __init__(self, m1, m2, a, coefficients):
    super().__init__(m1, m2, a, 0.0, reaction=coefficients is None)
    self.coefficients = coefficients

  def gradV(self, s):
    """the EIH energy's slope in the relative velocity"""
    x, v = s[:2], s[2:]
    r = math.hypot(*x)
    rdot = (x @ v)/r
    v2, GM, eta = v @ v, self.GM, self.eta
    n = x/r
    return self.mu*(v + (1.5*(1 - 3*eta)*v2*v + GM/(2*r)*(2*(3 + eta)*v + 2*eta*rdot*n))/C**2)

  def acceleration(self, s):
    if self.coefficients is None or self.coefficients is False:
      return super().acceleration(s)
    x, v = s[:2], s[2:]
    Om = (x[0]*v[1] - x[1]*v[0])/(x @ x)
    xx = (self.GM*Om/C**3)**(2/3)
    c1, c32 = self.coefficients
    F = 32/5*C**5/G*self.eta**2*xx**5*(1 + c1*xx + c32*xx**1.5)
    g = self.gradV(s)
    return self.conservative(s) - F*g/(g @ g)


def exactCircle(b, x):
  """EIH's circle at x exactly (the acceleration's own, not its relation truncated at the first order): r and Omega"""
  def at(r):
    Om = math.sqrt(b.GM/r**3)
    for _ in range(40):
      Om = math.sqrt(-b.conservative(np.array([r, 0.0, 0.0, Om*r]))[0]/r)
    return Om
  r = b.GM/(C*C*x)
  for _ in range(40):
    Om = at(r)
    r *= ((b.GM*Om/C**3)**(2/3)/x)
  return r, at(r)


def expected(nu, x, coefficients):
  """what the drained binary's equations give on EIH's exact circles: x's rate, -F/(dE/dx), over Peters', less 1"""
  m1, m2 = (q*MS for q in MASSES[nu])
  b = DrainedBinary(m1, m2, 1.0, coefficients)
  def point(xx):
    r, Om = exactCircle(b, xx)
    return b.energy(np.array([r, 0.0, 0.0, Om*r]))
  h = 1e-4*x
  dEdx = (point(x + h) - point(x - h))/(2*h)
  c1, c32 = coefficients
  F = 32/5*C**5/G*nu*nu*x**5*(1 + c1*x + c32*x**1.5)
  return (-F/dEdx)/(64/5*nu*C**3/b.GM*x**5) - 1


def xRate(job):
  """a circular orbit at x0 for 40 orbits, started on EIH's exact circle and averaged over its own period: x averaged
  orbit by orbit, its fitted rate, and its mean"""
  nu, x0, kind, steps = job
  m1, m2 = (q*MS for q in MASSES[nu])
  coefficients = {'carried': carried(nu), 'as it stands': None, 'control': False}[kind]
  b = DrainedBinary(m1, m2, 1.0, coefficients)
  r0, Om = exactCircle(b, x0)
  b.states[0] = np.array([r0, 0.0, 0.0, Om*r0])
  period = 2*math.pi/Om
  b.run(40*period, steps)
  ts, xs = [], []
  for k in range(1, 41):
    t0 = (k - 1)*period
    st = [b.state(t0 + j*period/64) for j in range(64)]
    xs.append(np.mean([(b.GM*(q[0]*q[3] - q[1]*q[2])/(q[:2] @ q[:2]))**(2/3)/C**2 for q in st]))
    ts.append(t0 + period/2)
  return job, np.polyfit(ts[1:], xs[1:], 1)[0], float(np.mean(xs[1:]))


def chirp(job):
  """equal masses from x = CHIRP[0] to CHIRP[1]: the orbits and the wave's phase (2 x the orbit's angle) between the
  two crossings of x, started on EIH's exact circle just below the first"""
  kind, steps = job
  m = 1.4*MS
  coefficients = {'carried': carried(0.25), 'as it stands': None}[kind]
  x0, x1 = CHIRP
  b = DrainedBinary(m, m, 1.0, coefficients)
  r0, Om = exactCircle(b, 0.99*x0)
  s = np.array([r0, 0.0, 0.0, Om*r0])
  xOf = lambda q: (b.GM*(q[0]*q[3] - q[1]*q[2])/(q[:2] @ q[:2]))**(2/3)/C**2
  ang, start = 0.0, None
  while True:
    s2 = b.rk4(s, b.stepFor(s, steps))
    ang += (math.atan2(s2[1], s2[0]) - math.atan2(s[1], s[0]) + math.pi) % (2*math.pi) - math.pi
    if start is None and xOf(s2) >= x0:
      start = ang
    if xOf(s2) >= x1:
      return kind, steps, (ang - start)/(2*math.pi), 2*(ang - start)
    s = s2


def quadrature(rate, n=20000):
  """the orbits from x0 to x1 for dx/dt = Peters' (1 + rate(x)): the integral of Omega/(2 pi)/(dx/dt) over x
  (Simpson's rule)"""
  xs = np.linspace(CHIRP[0], CHIRP[1], n + 1)
  f = np.array([x**1.5/(64/5*0.25*x**5*(1 + rate(x))) for x in xs])
  w = np.ones(n + 1)
  w[1:-1:2], w[2:-1:2] = 4, 2
  return float(np.sum(w*f)*(xs[1] - xs[0])/3)/(2*math.pi)


def taylor(nu, expanded):
  """GR's rate to this order, over Peters', less 1: E = -(1/2) mu c^2 x [1 + e1 x], so dE/dx's factor is 1 + 2 e1 x;
  the ratio F/(dE/dx) expanded (TaylorT4) or not (TaylorT1)"""
  c1, c32 = gr(nu)
  e1 = -(3/4 + nu/12)
  if expanded:
    return lambda x: (c1 - 2*e1)*x + c32*x**1.5
  return lambda x: (1 + c1*x + c32*x**1.5)/(1 + 2*e1*x) - 1


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'waveFieldChirp_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['the model\'s inspiral with the waves the grid carries: EIH, drained of its EIH energy at the carried flux'
           ' (the first order beyond Newton and the tail), against GR\'s rate and phasing and the model as it stands',
           'integrators: RK4, %d steps an orbit and half that (40 orbits a radius from EIH\'s exact circle, x averaged'
           ' orbit by orbit over its own period and fitted, less a control without the drain); the orbits by Simpson\'s'
           ' rule in x' % PER_ORBIT,
           'the carried flux: c1 = the n = 2 term (wave_field_pn.py) + (1 - 4 nu) 1395/1008 (wave_field_next.py),'
           ' c_{3/2} = 0.9992 x 4 pi (wave_field_tail.py)', '']
  jobs = [(nu, x0, kind, s) for nu in MASSES for x0 in XS for kind in ('carried', 'as it stands', 'control')
          for s in (PER_ORBIT, PER_ORBIT//2)]
  with Pool(min(9, os.cpu_count() or 2)) as pool:
    chirpJobs = pool.map_async(chirp, [(k, s) for k in ('carried', 'as it stands') for s in (CHIRP_STEPS, CHIRP_STEPS//2)])
    rates = {job: (rate, x) for job, rate, x in pool.imap_unordered(xRate, jobs)}
    chirps = {(k, s): (o, p) for k, s, o, p in chirpJobs.get()}
  for nu in MASSES:
    c1, c32 = carried(nu)
    g1, g32 = gr(nu)
    lines.append('nu = %g (%g + %g solar masses): the carried flux c1 = %+.5f (GR %+.5f), c_{3/2} = %.4f (GR %.4f)' %
                 (nu, *MASSES[nu], c1, g1, c32, g32))
    lines.append('  x\'s rate over Peters\', less 1, over x, less a control without the drain [%d steps an orbit]'
                 % PER_ORBIT)
    lines.append('  %8s %12s %12s %12s %12s %14s' % ('x', 'carried', 'expected', 'as it stands', 'its formula',
                                                    'GR (to x^1.5)'))
    change = 0.0
    for x0 in XS:
      row = {}
      for kind in ('carried', 'as it stands'):
        for s in (PER_ORBIT, PER_ORBIT//2):
          rate, x = rates[(nu, x0, kind, s)]
          control, _ = rates[(nu, x0, 'control', s)]
          y = ((rate - control)/(64/5*nu*C**3/(G*sum(MASSES[nu])*MS)*x**5) - 1)/x
          if s == PER_ORBIT:
            row[kind], xm = y, x
          else:
            change = max(change, abs(y - row[kind])*x)
      lines.append('  %8.4f %12.5f %12.5f %12.5f %12.5f %14.5f' % (
        xm, row['carried'], expected(nu, xm, carried(nu))/xm, row['as it stands'], 2 - 2*nu,
        -(743/336 + 11*nu/4) + 4*math.pi*math.sqrt(xm)))
    for kind, formula in (('carried', -(743/336 + 11*nu/4)), ('as it stands', 2 - 2*nu)):
      pts = []
      for x0 in XS[:3]:
        rate, x = rates[(nu, x0, kind, PER_ORBIT)]
        control, _ = rates[(nu, x0, 'control', PER_ORBIT)]
        y = ((rate - control)/(64/5*nu*C**3/(G*sum(MASSES[nu])*MS)*x**5) - 1)/x
        pts.append((x, y - (c32*math.sqrt(x) if kind == 'carried' else 0.0)))
      xs_, ys_ = np.array(pts).T
      c, a = np.polyfit(xs_, ys_, 1)
      lines.append('  %-13s the x term (from x = %s: the rate less 1, %sover x, fitted as a + c x): a = %+.4f, against'
                   ' %s %+.4f' % (kind, ', '.join('%g' % q for q in XS[:3]),
                                  'less the carried tail c_{3/2} x^1.5, ' if kind == 'carried' else '', a,
                                  'GR\'s -(743/336 + 11 nu/4)' if kind == 'carried' else 'binary_inspiral.py\'s 2 - 2 nu',
                                  formula))
    lines.append('  the expectation column: -F/(dE/dx) on EIH\'s exact circles; the run departs from it by order x^2'
                 ' (EIH\'s equations keep their energy only to the first order beyond Newton). the steps\' largest'
                 ' change %.0e' % change)
    lines.append('')
  #the chirp
  lines.append('THE CHIRP: equal masses (1.4 + 1.4), x from %g to %g (the wave\'s phase is 4 pi times the orbits)' % CHIRP)
  for kind in ('carried', 'as it stands'):
    o, p = chirps[(kind, CHIRP_STEPS)]
    o2, _ = chirps[(kind, CHIRP_STEPS//2)]
    lines.append('  %-40s %10.2f orbits (%d steps an orbit; with half: %.0e different)' % ('the model, ' + kind, o,
                                                                                         CHIRP_STEPS, abs(o - o2)))
  for expanded, label in ((True, 'GR to this order, TaylorT4'), (False, 'GR to this order, TaylorT1')):
    lines.append('  %-40s %10.2f orbits' % (label, quadrature(taylor(0.25, expanded))))
  lines.append('  %-40s %10.2f orbits' % ('Peters\' leading order alone', quadrature(lambda x: 0.0)))
  print('\n'.join(lines), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
