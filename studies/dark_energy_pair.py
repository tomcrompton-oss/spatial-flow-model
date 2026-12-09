"""
two galaxies in dark energy: where the outward flow begins (the rabbit hole page Dark Energy Round a Galaxy, its
section Two galaxies; it follows studies/dark_energy_checks.py part 5, which left the question open)

the Milky Way and Andromeda at rest where they are today, with dark energy, and the model's rule for two bodies with
dark energy's part added: u^2 = 2GM1/d1 + 2GM2/d2 + H^2 r^2. the earlier study asked where the flow could simply
turn round, and found no surface that fits. this one treats the far universe as the model treats a body: as a place
that space flows to. there are then three such places, the two galaxies and the far universe, and three flows:

  S1, S2   the first arrival from each galaxy, |grad S| = u (as the earlier study's)
  T        the first arrival from far away, marched inward from a far sphere: its paths are straight out far away

and the model's rule for a seam, that the flow along it is the same on both sides, holds between two flows wherever
their arrivals differ by a constant. so the seam between a galaxy's inflow and the universe's outflow is a surface
S - T = K

  1. a check of the marching on one body, where every such surface is a sphere
  2. the points of balance, where a body at rest feels no pull at all: one between the galaxies and one beyond each
  3. the seams the rule allows, S - T = K: where they lie, against the surface of no pull of the earlier study; the
     flow along them from each side; and the jump across
  4. the constant. the seam between the two galaxies was fixed by making it pass through the point of balance
     between them. the same rule for the outer seam asks it to pass through the point of balance beyond each galaxy:
     two conditions on one constant. how nearly both can be met, for these two galaxies and for two equal ones
  5. the space made at the outer seam, against one body's
  6. the two galaxies' own motion: a straight orbit from the Big Bang with dark energy's push, which is the timing
     argument (Kahn and Woltjer 1959) with dark energy. the mass that brings them to 780 kpc apart, closing at
     109 km/s, today; and their distance at other times

run: python3 studies/dark_energy_pair.py [--grid 5] [--reach 3200] [--coarse]      (about three minutes. --grid is the grid's
     spacing and --reach the far sphere's radius, both in kpc; --coarse runs part 3 again on a grid twice as coarse.
     prints, and writes logs/darkEnergyPair/darkEnergyPair_<datetime>/summary.log)

it should give: one body's surfaces round to about 1.5%; seams S - T = K on which the flow along the seam agrees
from the two sides to a part in a thousand of its speed, within 7% of the surface of no pull; the seam through the
point of balance beyond one galaxy passing 9 kpc from the point beyond the other, by the integrals; and a timing mass
of 4.85e12 solar masses, against 4.27e12 with no dark energy.
"""
import argparse
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                     #studies/, for the helpers
import numpy as np
from engine.logger import LOG_DIR
from engine.constants import G, MS
from dark_energy_runs import integral, YEAR, MPC, H_REAL
from dark_energy_checks import Pair, march, KPC, AGE, M_GROUP, M_GROUP_HIGH, D_M31, SHARE_M31

V_M31 = -109.3e3                   #Andromeda's speed towards us along the line between, m/s (van der Marel et al. 2012)


class Three(Pair):
  """Pair with the far universe's flow as well: T, the first arrival from the sphere of radius 0.95 reach, where it
  is set to 0 and the flow is taken to be straight out"""

  def solve(self):
    super().solve()
    zs = -self.reach + self.grid*np.arange(self.nz)
    rs = self.grid*np.arange(self.nr)
    Z, R = np.meshgrid(zs, rs, indexing='ij')
    with np.errstate(divide='ignore'):
      speed = np.sqrt(self.speed2(Z, R))
    far = 0.95*self.reach
    whole = sum(self.gm)
    one = lambda r: math.sqrt(2*whole/r + (self.h*r)**2)
    sources = []
    for i in range(self.nz):
      for j in range(self.nr):
        r = math.hypot(zs[i], rs[j])
        if r >= far:
          sources.append((i, j, -integral(one, far, r, 12)))
    self.T = march(speed.tolist(), self.nz, self.nr, self.grid, sources)
    return self

  def force(self, z):
    """the pull along the axis on a body at rest at z, with the push"""
    return sum(-gm*(z - zb)/abs(z - zb)**3 for gm, zb in zip(self.gm, self.z)) + self.h**2*z

  def beyond(self, k):
    """the point of balance on the axis beyond body k"""
    sign = -1 if k == 0 else 1
    lo, hi = abs(self.z[k]) + 50.0, 0.9*self.reach
    for _ in range(100):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if sign*self.force(sign*mid) < 0 else (lo, mid)
    return sign*(lo + hi)/2

  def gap(self, z, rho):
    """the galaxies' first arrival less the far universe's, at a point"""
    return self.first(z, rho) - self.at(self.T, z, rho)

  def seam(self, level, theta):
    """the distance along theta (from Andromeda's direction) at which the gap is level"""
    lo, hi = 1.05*max(abs(z) for z in self.z), 0.9*self.reach
    for _ in range(60):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if self.gap(mid*math.cos(theta), mid*math.sin(theta)) < level else (lo, mid)
    return (lo + hi)/2

  def slope(self, field, z, rho):
    d = 2*self.grid
    return np.array([(field(z + d, rho) - field(z - d, rho))/(2*d),
                     (field(z, rho + d) - field(z, max(rho - d, 0.0)))/(d + min(d, rho))])


def surface(pair, level, n=360):
  """the seam at level: angles, distances, and at each the flow's part along the seam from the two sides over the
  flow's speed, and the flow's part across it over its speed"""
  thetas = [math.pi*(k + 0.5)/n for k in range(n)]
  radii = [pair.seam(level, th) for th in thetas]
  rows = []
  for k in range(2, n - 2):
    r, th = radii[k], thetas[k]
    z, rho = r*math.cos(th), r*math.sin(th)
    inward = -pair.slope(pair.first, z, rho)                       #the galaxies' flow, towards them
    outward = -pair.slope(lambda a, b: pair.at(pair.T, a, b), z, rho)   #the universe's flow, away
    dr = (radii[k + 2] - radii[k - 2])/(thetas[k + 2] - thetas[k - 2])
    along = np.array([dr*math.cos(th) - r*math.sin(th), dr*math.sin(th) + r*math.cos(th)])
    along /= math.hypot(*along)
    across = np.array([along[1], -along[0]])                       #outward
    u = math.sqrt(pair.speed2(z, rho))
    rows.append((th, r, inward @ along/u, outward @ along/u, outward @ across/u, -(inward @ across)/u, u))
  return thetas, radii, rows


def onebody(say, grid, reach):
  say('1. a check of the marching on one body of the Local Group\'s mass (the second body a millionth of it): every '
      'surface S - T = K should be a sphere')
  pair = Three(M_GROUP*(1 - 1e-6), M_GROUP*1e-6, D_M31, H_REAL, grid, reach).solve()
  r0 = (G*M_GROUP/H_REAL**2)**(1/3)/KPC
  level = pair.gap(r0, 0.0)
  radii = [pair.seam(level, math.pi*(k + 0.5)/36) for k in range(36)]
  say('  the surface through the zero-gravity radius, %.1f kpc, on the axis: from %.1f to %.1f kpc round the half '
      'circle, a spread of %.2f%%' % (r0, min(radii), max(radii), 100*(max(radii)/min(radii) - 1)))
  exact = integral(lambda r: math.sqrt(2*sum(pair.gm)/r + (pair.h*r)**2), 0.5*r0, 1.5*r0, 40)
  marched = pair.at(pair.T, 0.5*r0*math.cos(1.0), 0.5*r0*math.sin(1.0)) - pair.at(pair.T, 1.5*r0*math.cos(1.0), 1.5*r0*math.sin(1.0))
  say('  the far universe\'s arrival between half and one and a half times that radius: marched %.5g kpc km/s, the '
      'integral %.5g, ratio - 1 = %.1e' % (marched, exact, marched/exact - 1))
  say()


def seams(say, grid, reach, coarse):
  m1, m2 = (1 - SHARE_M31)*M_GROUP, SHARE_M31*M_GROUP
  pair = Three(m1, m2, D_M31, H_REAL, grid, reach).solve()
  say('2. the Milky Way (%.3g solar masses, at %.1f kpc) and Andromeda (%.3g, at %+.1f kpc), at rest, with H = %.4e /s. '
      'the points where a body at rest feels no pull at all:' % (m1/MS, pair.z[0], m2/MS, pair.z[1], H_REAL))
  points = {'between the two': pair.balance, 'beyond the Milky Way': pair.beyond(0), 'beyond Andromeda': pair.beyond(1)}
  for name, z in points.items():
    say('    %s: %+.1f kpc along the line, where the flow is %.1f km/s' % (name, z, math.sqrt(pair.speed2(z, 0.0))))
  say('  there are no others: off the line a body at rest is always pulled sideways, towards the line')
  say()
  say('3. the seams the rule allows between the galaxies\' inflow and the universe\'s outflow, S - T = K, on a grid of '
      '%g kpc with the far sphere at %g kpc' % (grid, 0.95*reach))
  levels = {'the seam through the point beyond Andromeda': pair.gap(points['beyond Andromeda'], 0.0),
            'the seam through the point beyond the Milky Way': pair.gap(points['beyond the Milky Way'], 0.0)}
  shapes = {}
  for name, level in levels.items():
    thetas, radii, rows = surface(pair, level)
    shapes[name] = (thetas, radii, rows)
    at = lambda deg: radii[min(range(len(thetas)), key=lambda k: abs(math.degrees(thetas[k]) - deg))]
    say('  %s:' % name)
    say('    its distance from the centre of mass, by the angle from Andromeda\'s direction: '
        + '; '.join('%d deg %.0f kpc' % (deg, at(deg)) for deg in (0, 30, 60, 90, 120, 150, 180)))
    say('    it is %.1f%% longer along the line through the two than across it' % (100*(max(radii[0], radii[-1])/min(radii) - 1)))
    ring = pair.seamAngle(lambda th: pair.seam(level, th))
    clear = [row for row in rows if ring is None or abs(row[0] - ring) > math.radians(5)]
    differ = sorted(abs(a - b) for _, _, a, b, _, _, _ in clear)
    leave = [(c, d) for _, _, _, _, c, d, _ in clear]
    say('    the flow along the seam, as a share of the flow\'s speed, more than 5 degrees from the ring where the '
        'seam between the galaxies meets it: the two sides differ by %.4f at the middle of the range and by at most '
        '%.4f. it reaches %.3f, so the flow does not meet the seam squarely: it is up to %.1f degrees off. across the '
        'seam the flow leaves both ways at %.3f to %.3f of its speed'
        % (differ[len(differ)//2], differ[-1], max(abs(a) for _, _, a, _, _, _, _ in clear),
           math.degrees(math.asin(min(1.0, max(abs(a) for _, _, a, _, _, _, _ in clear)))),
           min(min(c, d) for c, d in leave), max(max(c, d) for c, d in leave)))
    say('    the flow\'s speed on it runs from %.1f to %.1f km/s' % (min(u for *_, u in rows), max(u for *_, u in rows)))
  none = [pair.zeroGravity(th) for th in shapes['the seam through the point beyond Andromeda'][0]]
  radii = shapes['the seam through the point beyond Andromeda'][1]
  say('  the surface of no pull towards or away from the centre of mass (the earlier study\'s) is at %.0f kpc beyond '
      'Andromeda, %.0f across and %.0f beyond the Milky Way. the first seam is within %.1f%% of it everywhere'
      % (none[0], none[len(none)//2], none[-1], 100*max(abs(a/b - 1) for a, b in zip(radii, none))))
  angle = pair.seamAngle(lambda th: pair.seam(levels['the seam through the point beyond Andromeda'], th))
  if angle is not None:
    say('  the seam between the two galaxies meets it on a ring %.1f degrees round from Andromeda\'s direction, %.0f '
        'kpc from the centre of mass: three flows meet there' % (math.degrees(angle), pair.seam(
            levels['the seam through the point beyond Andromeda'], angle)))
  if coarse:
    rough = Three(m1, m2, D_M31, H_REAL, 2*grid, reach).solve()
    level = rough.gap(rough.beyond(1), 0.0)
    _, other, _ = surface(rough, level, 90)
    fine = [pair.seam(levels['the seam through the point beyond Andromeda'], math.pi*(k + 0.5)/90) for k in range(90)]
    say('  on a grid twice as coarse the first seam moves by at most %.2f%% of its distance'
        % (100*max(abs(a/b - 1) for a, b in zip(other, fine))))
  say()
  say('4. the constant K. the seam between the two galaxies passes through the point of balance between them, which '
      'fixes one constant. for the outer seam the same rule asks for the point beyond each galaxy, with one more '
      'constant to meet both')
  a, b = levels['the seam through the point beyond Andromeda'], levels['the seam through the point beyond the Milky Way']
  typical = pair.gap(1.1*points['beyond Andromeda'], 0.0) - pair.gap(points['beyond Andromeda'], 0.0)
  say('  on the grid: K through the point beyond Andromeda %.5g kpc km/s; through the point beyond the Milky Way %.5g; '
      'they differ by %.3g, which is the change in S - T over %.1f kpc of distance there. the marching is rough close '
      'to the galaxies, where the constants are set, so the integrals below are the figure to trust'
      % (a, b, b - a, abs(b - a)/typical*0.1*points['beyond Andromeda']))
  say('  the seam through Andromeda\'s point passes the Milky Way\'s at %.1f kpc from it (its distance there %.1f kpc, '
      'the point at %.1f); the seam through the Milky Way\'s point passes Andromeda\'s at %.1f kpc from it'
      % (pair.seam(a, math.pi) + points['beyond the Milky Way'], pair.seam(a, math.pi), -points['beyond the Milky Way'],
         pair.seam(b, 0.0) - points['beyond Andromeda']))
  #the same difference with no grid: along the line through the two every path is straight, so each arrival is an
  #integral of the flow's speed along it (taken in the square root of the distance from a body, where it is smooth)
  u = lambda z: math.sqrt(pair.speed2(z, 0.0))
  def along(a, b, body=None):
    if body is None:
      return abs(integral(u, a, b, 200))
    sign = 1.0 if b > body else -1.0
    return integral(lambda q: 2*q*u(body + sign*q*q), 0.0, math.sqrt(abs(b - body)), 200)
  mw, m31, far = pair.z[0], pair.z[1], 200*reach
  zb, za, mid = points['beyond the Milky Way'], points['beyond Andromeda'], points['between the two']
  shift = along(mw, mid, mw) - along(m31, mid, m31)               #Andromeda's constant, from the point between
  ka = along(m31, za, m31) + shift - along(za, far)
  kb = along(mw, zb, mw) - along(zb, -far)
  say('  the same difference by integrals along the line, with the far sphere %g times further out: %.4g kpc km/s, '
      'which is %.2f kpc of distance (S - T changes by twice the flow\'s speed for each kpc there, %.1f km/s)'
      % (200, kb - ka, abs(kb - ka)/(2*u(za)), u(za)))
  for share in (0.5, 0.55, 0.6, 0.7, 0.8):
    other = Pair((1 - share)*M_GROUP, share*M_GROUP, D_M31, H_REAL, grid, reach)
    three = Three.__new__(Three); three.__dict__.update(other.__dict__)
    uo = lambda z: math.sqrt(three.speed2(z, 0.0))
    def run(a, b, body=None):
      if body is None:
        return abs(integral(uo, a, b, 200))
      sign = 1.0 if b > body else -1.0
      return integral(lambda q: 2*q*uo(body + sign*q*q), 0.0, math.sqrt(abs(b - body)), 200)
    lo, hi = three.z[0] + 1e-6, three.z[1] - 1e-6
    for _ in range(100):
      m = (lo + hi)/2
      lo, hi = (m, hi) if three.force(m) < 0 else (lo, m)
    between, b0, b1 = (lo + hi)/2, three.beyond(0), three.beyond(1)
    c = run(three.z[0], between, three.z[0]) - run(three.z[1], between, three.z[1])
    k1 = run(three.z[1], b1, three.z[1]) + c - run(b1, far)
    k0 = run(three.z[0], b0, three.z[0]) - run(b0, -far)
    say('    with the heavier galaxy %.2f of the whole mass: the two constants differ by %.2f kpc of distance, the '
        'points being %.0f and %.0f kpc out' % (share, abs(k0 - k1)/(2*uo(b1)), -b0, b1))
  equal = Three(M_GROUP/2, M_GROUP/2, D_M31, H_REAL, grid, reach).solve()
  ea, eb = equal.gap(equal.beyond(1), 0.0), equal.gap(equal.beyond(0), 0.0)
  say('  for two equal galaxies of the same whole mass the two constants are %.5g and %.5g, the same by symmetry (the '
      'marching\'s difference: %.1e of them)' % (ea, eb, abs(ea/eb - 1)))
  say()
  say('5. the space made at the outer seam: the flow leaving it both ways, summed over the seam')
  for name, (thetas, radii, rows) in shapes.items():
    made = 0.0
    for k, (th, r, _, _, c, d, u) in enumerate(rows):
      dth = math.pi/len(thetas)
      dr = (radii[k + 3] - radii[k + 1])/(2*dth)
      made += (c + d)*u*2*math.pi*r*math.sin(th)*math.hypot(r, dr)*dth
    r0 = (G*M_GROUP/H_REAL**2)**(1/3)/KPC
    one = 2*math.sqrt(3)*pair.h*r0*4*math.pi*r0*r0                 #one body: 2 u(r0) on the sphere r0, u(r0) = sqrt(3) H r0
    say('  %s: %.4g kpc^2 km/s, which is %.3f of what one body of the whole mass makes at its zero-gravity radius'
        % (name, made, made/one))
  say()


def orbit(gm, energy, age, h, fraction=1e-3):
  """two bodies on a straight line from the Big Bang with the push: their distance apart and its rate after age, and
  the furthest they have been and when (fourth-order Runge-Kutta)"""
  r = first = 1e-4*(gm*age*age)**(1/3)
  v = math.sqrt(2*gm/r + 2*energy)
  t = (2/3)*r**1.5/math.sqrt(2*gm)
  rate = lambda r, v: (v, -gm/r**2 + h*h*r)
  far = (r, t)
  while t < age:
    dt = min(fraction*math.sqrt(r**3/gm), age - t)
    a = rate(r, v); b = rate(r + a[0]*dt/2, v + a[1]*dt/2); c = rate(r + b[0]*dt/2, v + b[1]*dt/2)
    d = rate(r + c[0]*dt, v + c[1]*dt)
    r, v, t = r + (a[0] + 2*b[0] + 2*c[0] + d[0])*dt/6, v + (a[1] + 2*b[1] + 2*c[1] + d[1])*dt/6, t + dt
    if r > far[0]:
      far = (r, t)
    if v < 0 and r < first:
      return None
  return r, v, far


def timing(say):
  say('6. the two galaxies\' own motion: a straight orbit from the Big Bang under their pull on each other and dark '
      'energy\'s push, to %.2f Mpc apart today, %.1f billion years' % (D_M31/MPC, AGE/YEAR/1e9))
  def closing(mass, h=H_REAL, fraction=1e-3):
    """the orbit of this mass that is D_M31 apart today and coming back: (its rate today, the orbit) or None"""
    gm = G*mass
    scale = (gm/AGE)**(2/3)
    lo, hi = -40.0, 0.0                                           #energies over scale: lo falls back sooner
    def miss(e):
      out = orbit(gm, e*scale, AGE, h, fraction)
      if out is None:
        return -1.0                                               #already back together
      r, v, _ = out
      return 1.0 if v > 0 else r - D_M31                          #still going out counts as too far
    if miss(lo) > 0 or miss(hi) < 0:
      return None
    for _ in range(60):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if miss(mid) < 0 else (lo, mid)
    out = orbit(gm, lo*scale, AGE, h, fraction)
    return None if out is None or out[1] > 0 or abs(out[0]/D_M31 - 1) > 1e-3 else out
  for name, mass in (('1.9e12 solar masses (from the galaxies round the Group)', M_GROUP),
                     ('3.17e12 (van der Marel and others)', M_GROUP_HIGH)):
    out = closing(mass)
    if out is None:
      gm = G*mass
      lo, hi = 0.0, 40.0
      scale = (gm/AGE)**(2/3)
      for _ in range(60):
        mid = (lo + hi)/2
        r, v, _ = orbit(gm, -mid*scale, AGE, H_REAL) or (0.0, 0.0, None)
        lo, hi = (mid, hi) if r > D_M31 else (lo, mid)
      r, v, _ = orbit(gm, -lo*scale, AGE, H_REAL)
      say('  with %s they cannot be on their way back yet. the orbit that has them %.2f Mpc apart today has them '
          'still moving apart, at %+.1f km/s' % (name, r/MPC, v/1e3))
    else:
      say('  with %s they are closing at %.1f km/s today, having been furthest apart, %.2f Mpc, at %.1f billion years'
          % (name, -out[1]/1e3, out[2][0]/MPC, out[2][1]/YEAR/1e9))
  lo, hi = 3e12*MS, 1e13*MS
  for _ in range(40):
    mid = math.sqrt(lo*hi)
    out = closing(mid)
    lo, hi = (mid, hi) if out is None or out[1] > V_M31 else (lo, mid)
  out = closing(hi)
  say('  closing at the measured %.1f km/s needs %.3g solar masses: the two were furthest apart, %.2f Mpc, at %.1f '
      'billion years' % (-V_M31/1e3, hi/MS, out[2][0]/MPC, out[2][1]/YEAR/1e9))
  half = closing(hi, fraction=5e-4)
  say('  with steps half as long that orbit closes at %.4f km/s today, against %.4f, and was furthest apart at %.5f '
      'Mpc, against %.5f' % (-half[1]/1e3, -out[1]/1e3, half[2][0]/MPC, out[2][0]/MPC))
  lo, top = 2e12*MS, 1e13*MS
  for _ in range(40):
    mid = math.sqrt(lo*top)
    bare = closing(mid, 0.0)
    lo, top = (mid, top) if bare is None or bare[1] > V_M31 else (lo, mid)
  say('  the same sum with no dark energy, for the same age: %.3g solar masses' % (top/MS))
  h = H_REAL
  say('  one body of that mass has its zero-gravity radius at %.2f Mpc; of 1.9e12, at %.2f'
      % ((G*hi/h**2)**(1/3)/MPC, (G*M_GROUP/h**2)**(1/3)/MPC))
  say()


def main():
  parser = argparse.ArgumentParser(description='two galaxies in dark energy: where the outward flow begins')
  parser.add_argument('--grid', type=float, default=5.0, help='the grid\'s spacing, kpc')
  parser.add_argument('--reach', type=float, default=3200.0, help='half the grid\'s length, kpc')
  parser.add_argument('--coarse', action='store_true', help='part 3 again on a grid twice as coarse')
  parser.add_argument('--parts', default='123456')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'darkEnergyPair', 'darkEnergyPair_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(text=''):
    lines.append(text)
    print(text, flush=True)
  say('integrator: the fast marching method (first-order upwind differences) on a grid of %g kpc reaching %g kpc along '
      'the line and across it; the straight orbit by fourth-order Runge-Kutta steps of 1/1000 of sqrt(r^3/GM)'
      % (args.grid, args.reach))
  say()
  if '1' in args.parts:
    onebody(say, args.grid, args.reach)
  if any(k in args.parts for k in '2345'):
    seams(say, args.grid, args.reach, args.coarse)
  if '6' in args.parts:
    timing(say)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
