"""
a bound pair falling in a third body's field, with each body moving with its own space (model 4.1, docs Moving With
Its Own Space): does the pair fall as a single body of its mass does? general relativity says it does (no Nordtvedt
effect), and lunar laser ranging confirms it for the Earth and the Moon falling round the Sun, to eta = (4.4 +- 4.5) x
10^-4. model 4.A, each body in the others' flow alone, fails it (eta = -0.76, studies/carried_bodies.py nordtvedt)

part 1, the rule for three bodies. at one instant of a pair falling towards a third body, each body's acceleration
read from the river spacetime as studies/binary_through_flow.py reads it for two (rings of test particles moving with
it, its own field averaged away, in GR's time; engine/metric.py SlicedPN round each body, with all three bodies in
it), against Einstein, Infeld and Hoffmann's equations for N bodies (EIH, below), and the same with GR's harmonic
metric as the check. the rule for three bodies is the rule for two: nothing in the averaging is special to two

part 2, the fall. the pair stepped with EIH's equations for three bodies (the equations part 1 shows the rule gives),
the third body moving too, against a single body of the pair's mass (its two masses added) at the pair's centre, from
the same start; the gap between the two centres of mass, fitted with a parabola in time, gives the pair's extra
acceleration towards the third body, in units of g E/(M c^2), E the pair's binding energy: Nordtvedt's eta. the setup is
studies/carried_bodies.py's: a pair of 0.01 solar masses each, 1e7 m apart on a circle, let fall from rest 1e10 m from a
sun, for 40 of the pair's orbits. Newton's tides move the pair's centre too (by g (r/D)^2, more than eta = 1 would), so
the runs are at c and at c x 1000, and the gap's difference is taken, as carried_bodies.py does. the centre of mass is
Newton's, m1 x1 + m2 x2: the first post-Newtonian centre differs from it by a part that goes round with the pair and
averages out over whole orbits (equal masses). RK4 at P/200 and P/400 (P the pair's period), and the two runs
extrapolated to zero step (Richardson, the step error going as the step^4)

a control: the same with EIH's terms in three bodies (the double sums: how the third body's potential at a, and at b,
changes b's pull on a) left out. those are what give the pair's binding energy its weight, so without them the pair
must fall differently from a single body - eta of order 1 - which shows the test can see an eta that is not zero

EIH for N bodies (harmonic coordinates; Poisson and Will, Gravity, eq. 9.127):
  a_a = - sum_b G m_b n_ab/r_ab^2
        + (1/c^2) { sum_b (G m_b n_ab/r_ab^2) [ -v_a^2 - 2 v_b^2 + 4 v_a.v_b + (3/2)(n_ab.v_b)^2 + 5 G m_a/r_ab
                                               + 4 G m_b/r_ab ]
                    + sum_b (G m_b/r_ab^2) n_ab.(4 v_a - 3 v_b) (v_a - v_b)
                    + sum_b sum_(c != a, b) (G m_b n_ab/r_ab^2) G m_c [ 4/r_ac + 1/r_bc - r_ab (n_ab.n_bc)/(2 r_bc^2) ]
                    - (7/2) sum_b sum_(c != a, b) G m_b G m_c n_bc/(r_ab r_bc^2) }
  n_ab = (x_a - x_b)/r_ab

run: python3 studies/falling_pair.py     (about two minutes on 10 cores; prints, and writes
     logs/modelChecks/fallingPair_<datetime>/summary.log and gap.csv, the gap at c less the gap at c x 1000, in time)
"""
import csv
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.constants import G, MS
from engine.logger import LOG_DIR
import binary_through_flow as B

C0 = 299792458.0
D, M, R = 1e10, 0.01*MS, 1e7         #the sun's distance, each of the pair's masses, their separation
ORBITS = 40


def eih(masses, xs, vs, c, three=True):
  """EIH's accelerations for N bodies (the module notes); three=False leaves out the terms in three bodies"""
  n = len(masses)
  GM = [G*m for m in masses]
  out = []
  for a in range(n):
    acc = np.zeros(2)
    pn = np.zeros(2)
    for b in range(n):
      if b == a:
        continue
      d = xs[a] - xs[b]
      r = math.sqrt(d @ d)
      nab = d/r
      va, vb = vs[a], vs[b]
      acc = acc - GM[b]*nab/r**2
      pn = pn + GM[b]*nab/r**2*(-(va @ va) - 2*(vb @ vb) + 4*(va @ vb) + 1.5*(nab @ vb)**2 + 5*GM[a]/r + 4*GM[b]/r)
      pn = pn + GM[b]/r**2*(nab @ (4*va - 3*vb))*(va - vb)
      for cc in (range(n) if three else ()):
        if cc in (a, b):
          continue
        dac = xs[a] - xs[cc]
        dbc = xs[b] - xs[cc]
        rac, rbc = math.sqrt(dac @ dac), math.sqrt(dbc @ dbc)
        nbc = dbc/rbc
        pn = pn + GM[b]*nab/r**2*GM[cc]*(4/rac + 1/rbc - r*(nab @ nbc)/(2*rbc**2))
        pn = pn - 3.5*GM[b]*GM[cc]*nbc/(r*rbc**2)
    out.append(acc + pn/c**2)
  return out


#part 1: the rule for three bodies, at one instant

def instant(pool, lines):
  masses = [MS, M, M]
  vorb = math.sqrt(G*2*M/R)/2
  fall = np.array([-0.3, 0.2])*math.sqrt(G*MS/D)               #the pair already falling, and moving across
  xs = [np.zeros(2), np.array([D, R/2]), np.array([D, -R/2])]
  vs = [np.zeros(2), fall + [vorb, 0.15*vorb], fall + [-vorb, -0.15*vorb]]
  #the sun moving so that the three's momentum is zero
  vs[0] = -(masses[1]*vs[1] + masses[2]*vs[2])/masses[0]
  #c set so that G 2m/(r c^2) between the pair is EPS of binary_through_flow (5e-5): the finite part is read best there
  scale = math.sqrt(G*2*M/(R*C0**2)/B.EPS)
  newton = B.newton(masses, xs, vs)[0]
  ref = eih(masses, xs, vs, C0*scale)
  lines.append('part 1: one instant, a sun and a pair of %g solar masses each %.0e m apart, %.0e m from it, moving;'
               ' c set to %.3g of its value so that G 2m/(r c^2) = %.0e; each body\'s relativistic acceleration (m/s^2) read'
               ' from rings in GR\'s time, against EIH\'s for three bodies' % (M/MS, R, D, scale, B.EPS))
  for how in ('river', 'harmonic'):
    for k in range(3):
      near = min(math.sqrt((xs[k] - xs[j]) @ (xs[k] - xs[j])) for j in range(3) if j != k)
      rs = B.radii(near)
      jobs = [(masses, xs, vs, k, r, s*scale, how) for r in rs for s in B.SCALES]
      got = iter(pool.map(B.ringAverage, jobs))
      rel = np.array([B.relativistic([next(got) for _ in B.SCALES]) for _ in rs])
      fp, resid = B.finitePart(rs/near, rel)
      want = ref[k] - newton[k]
      lines.append('  %-8s body %d (%s): finite part (%+.6e, %+.6e), EIH\'s (%+.6e, %+.6e): off by %.1e of it'
                   % (how, k, 'the sun' if k == 0 else 'the pair', fp[0], fp[1], want[0], want[1],
                      np.linalg.norm(fp - want)/np.linalg.norm(want)))
      print(lines[-1], flush=True)


#part 2: the fall

def rk4(f, s, h):
  k1 = f(s)
  k2 = f(s + h/2*k1)
  k3 = f(s + h/2*k2)
  k4 = f(s + h*k3)
  return s + h/6*(k1 + 2*k2 + 2*k3 + k4)


def fall(job):
  """the movers' centre of mass after each of the pair's orbits: (pair or single, steps an orbit, c's scale, three)"""
  which, steps, scale, three = job
  vorb = math.sqrt(G*2*M/R)/2
  if which == 'pair':
    masses = [MS, M, M]
    xs = [np.zeros(2), np.array([D, R/2]), np.array([D, -R/2])]
    vs = [np.zeros(2), np.array([vorb, 0.0]), np.array([-vorb, 0.0])]
  else:
    masses = [MS, 2*M]
    xs = [np.zeros(2), np.array([D, 0.0])]
    vs = [np.zeros(2), np.zeros(2)]
  n = len(masses)
  c = C0*scale

  def f(s):
    x = [s[2*i:2*i + 2] for i in range(n)]
    v = [s[2*n + 2*i:2*n + 2*i + 2] for i in range(n)]
    return np.concatenate(v + eih(masses, x, v, c, three))

  s = np.concatenate(xs + vs)
  P = 2*math.pi*(R/2)/vorb
  h = P/steps
  out = []
  for i in range(ORBITS*steps):
    s = rk4(f, s, h)
    if (i + 1) % steps == 0:
      x = [s[2*j:2*j + 2] for j in range(1, n)]
      out.append(sum(m*xi for m, xi in zip(masses[1:], x))/sum(masses[1:]))
  return job, np.array(out)


def nordtvedt(pool, lines, folder):
  vorb = math.sqrt(G*2*M/R)/2
  P = 2*math.pi*(R/2)/vorb
  T = ORBITS*P
  binding = G*M*M/(2*R)/(2*M*C0**2)        #|E|/(M c^2): the pair's binding energy on a circle, G m m/(2 r)
  g = G*MS/D**2
  steps = (200, 400)
  jobs = [(w, s, sc, three) for three in (True, False) for w in ('pair', 'single') for s in steps for sc in (1.0, 1e3)]
  found = dict(pool.map(fall, jobs))
  lines.append('part 2: the pair (%g solar masses each, %.0e m apart, |E|/Mc^2 = %.2e) let fall from rest %.0e m from'
               ' a sun, %d of its orbits (%.0f s), EIH for three bodies, RK4 at P/%d and P/%d; the pair\'s centre less'
               ' a single body\'s, at c less at c x 1000' % (M/MS, R, binding, D, ORBITS, T, *steps))
  rows = []
  for three in (True, False):
    acc, gaps = {}, {}
    for s in steps:
      gap = {sc: found[('pair', s, sc, three)] - found[('single', s, sc, three)] for sc in (1.0, 1e3)}
      gaps[s] = gap[1.0] - gap[1e3]
      t = P*np.arange(1, ORBITS + 1)
      acc[s] = 2*np.polyfit(t, gaps[s][:, 0], 2)[0]   #along x, towards (-) or away from (+) the sun
    a = (16*acc[steps[1]] - acc[steps[0]])/15
    eta = a/(g*binding)                             #as studies/carried_bodies.py has it: falling faster, eta < 0
    name = 'EIH' if three else 'control: no terms in three bodies'
    lines.append('  %-33s the pair falls faster by %+.3e m/s^2 (steps: %+.3e, %+.3e): eta = %+.2e (GR 0)'
                 % (name, -a, -acc[steps[0]], -acc[steps[1]], eta))
    print(lines[-1], flush=True)
    if three:
      rows = [(P*(i + 1), *gaps[steps[1]][i]) for i in range(ORBITS)]
  with open(os.path.join(folder, 'gap.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['t (s)', 'gap x (m)', 'gap y (m)'])
    w.writerows([['%.6g' % t, '%.6e' % x, '%.6e' % y] for t, x, y in rows])


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'fallingPair_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['integrator: RK4 at a fixed step (part 2); part 1 as studies/binary_through_flow.py (rings of %d points at %d'
           ' radii from %g to %g of the nearest body, fitted with r^%s)' % (B.ANGLES, B.RADII[2], B.RADII[0], B.RADII[1],
                                                                           B.FIT)]
  with Pool(10) as pool:
    instant(pool, lines)
    nordtvedt(pool, lines, folder)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
