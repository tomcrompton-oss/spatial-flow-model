"""
a halo that forms (the rabbit hole page A Halo That Forms; it follows Streams That Cross, whose halo was steady and
had two free numbers, and Dark Energy Round a Galaxy, whose shells thrown out at the Big Bang were said to need space
that is not flat)

matter is spread evenly through a universe of matter and dark energy, all of it flying apart. one small extra mass,
the seed, is put at one place early on. the matter round it is slowed a little more than the rest, shell after
shell stops, falls back, passes the centre and climbs out again, and from then on it crosses the matter still
falling in. that is the halo of Streams That Cross, arrived at over time, and it is the standard account called
secondary infall (Gunn and Gott 1972; Fillmore and Goldreich 1984; Bertschinger 1985)

  1. by algebra (sympy), Einstein's equations for the model's metric with a clock rate, both changing with time:
     ds^2 = -N^2 dt^2 + (dr - N beta dt)^2 + r^2 (angles). for any matter at all, the flow by its own clocks, beta,
     is the escape speed from the mass inside (with dark energy's H^2 r^2 added), and the clock rate has
     d ln N/dr = -4 pi G r S/(beta c^2), S the matter's momentum through space. so space stays flat, matter that
     moves with the flow needs no clock rate, and matter that does not is carried by the clocks
  2. the shells. the matter as thin shells of equal mass, each moving along its radius under Newton's pull of the
     mass inside it and dark energy's push, and passing freely through the others. the runs, and how the answer
     changes with the number of shells, the step, the softening at the centre and the time the seed is put in
  3. the halo today, with the one free number (the seed's size) set by the Milky Way's orbit speed at 36 kpc
  4. the flow and the clocks: the clock rate through the halo and beyond it, and the three shares of the pull on
     a slow body (the flow's change with distance, its change with time, and the clocks)
  5. the Local Group: the same run sized to put its matter at rest today where the galaxies are, 0.96 Mpc, against
     the 30 galaxies of studies/dark_energy_checks.py part 4; and how fast those galaxies move through space
  6. dark energy in the halo: the same run with dark energy switched off, the halo's edge against the zero-gravity
     radius, and the far future
  7. the place where the matter is at rest, from 1 billion years to 45 billion: where the flow can turn from
     inward to outward if it is to follow the matter, against the place where pull and push balance

run: python3 studies/forming_halo.py [--shells 80000] [--step 3e-4] [--soften 1.0]      (about five minutes on eight
     processes; needs sympy. --step is the longest step in billions of years and --soften the softening length in
     kpc, both before the run is sized. the step is also run at half, the softening at half with a third of the step, and
     the shells at twice as many. prints, and
     writes logs/formingHalo/formingHalo_<datetime>/summary.log)

it should give: zeros for the algebra; a halo whose orbit speed falls slowly outward, about as the distance to the
power -1/5; once sized to the Milky Way, its matter at rest today 975 kpc out with 1.8e12 solar masses inside and its
edge at about 460 kpc; the clocks carrying most of the pull inside the halo and less of it further out; the Local
Group's 30 galaxies missed by 34 km/s; and the place of rest moving out to the zero-gravity radius, which it reaches
by 45 billion years, with about 2e12 solar masses inside.
"""
import argparse
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                     #studies/, for the helpers
import numpy as np
from engine.logger import LOG_DIR
from engine.constants import C, G, MS
from dark_energy_runs import YEAR, PARSEC, MPC, H0, OMEGA_L, H_REAL
from halo_inflow import MW_OUTER, R_SUN_ORBIT, RHO_SATURN

KPC = 1e3*PARSEC
GYR = 1e9*YEAR
GU = G*MS*GYR**2/KPC**3            #G in kpc^3 for each solar mass and (billion years)^2: the shells' units
HL = H_REAL*GYR                    #dark energy's rate, for each billion years
KMS = 1e3*GYR/KPC                  #1 km/s in kpc for each billion years
CU = C*GYR/KPC                     #c in those units
AGE = 2/(3*HL)*math.atanh(math.sqrt(OMEGA_L))   #the universe's age, billions of years
GEV = 1.78266e-27*1e6              #1 GeV/c^2 in each cm^3, as kg/m^3
SEED = 4e9                         #the seed's mass before sizing, solar masses, put in when the universe was
SEED_SIZE = 1e-3                   #this share of its size today
R_ZERO = 960.0                     #where the Local Group's galaxies are at rest, kpc (Karachentsev and others 2009)


def simulate(job):
  """the shells from the time the seed is put in: job = (shells, softening in kpc, longest step, dark energy or
  not, the times to keep, the universe's size when the seed goes in, the seed's mass, the mass of all the shells).
  each shell has the same mass. it is pulled by the mass inside it (softened at the centre) and pushed by dark
  energy, by leapfrog steps, and a shell that reaches the centre comes out the other side. the softening and the
  step grow with the halo, as time^(8/9) and as time, until 0.4 billion years, and are fixed after.
  returns ([(time, radii, speeds, times through the centre)], a shell's mass, the seed's, the steps taken)"""
  n, soften, longest, energy, keep, size, seed, whole = job
  early = 0.4
  start = math.asinh(math.sinh(1.5*HL*AGE)*size**1.5)/(1.5*HL)
  density = 3*HL**2/(8*math.pi*GU)/math.sinh(1.5*HL*start)**2
  m = whole/n
  r = (3*(np.arange(n) + 0.5)*m/(4*math.pi*density))**(1/3)
  v = (HL/math.tanh(1.5*HL*start) if energy else math.sqrt(8*math.pi*GU*density/3))*r
  push = HL**2 if energy else 0.0
  rank = seed + m*(np.arange(n) + 0.5)
  inside = np.empty(n)
  passes = np.zeros(n, dtype=int)
  def pull(r, t):
    eps = soften*min(1.0, (t/early)**(8/9))
    inside[np.argsort(r, kind='stable')] = rank
    return -GU*inside*r/(r*r + eps*eps)**1.5 + push*r
  t, steps, kept = start, 0, []
  a = pull(r, t)
  for stop in keep:
    while t < stop*(1 - 1e-12):
      dt = min(longest*min(1.0, t/early), stop - t)
      v += a*dt/2
      r += v*dt
      through = r < 0
      if through.any():
        r[through], v[through] = -r[through], -v[through]
        passes[through] += 1
      t += dt
      steps += 1
      a = pull(r, t)
      v += a*dt/2
    kept.append((stop, r.copy(), v.copy(), passes.copy()))
  return kept, m, seed, steps


class Halo:
  """the shells at one time, sized by scale: lengths and speeds times scale, masses times its cube (Newton's
  gravity with the push H^2 r allows that, the times staying the same). lengths in kpc, speeds in kpc for each
  billion years, masses in solar masses"""

  def __init__(self, t, r, v, passes, m, seed, scale=1.0, energy=True):
    self.t, self.r, self.v, self.passes = t, r*scale, v*scale, passes
    self.m, self.seed, self.push = m*scale**3, seed*scale**3, HL**2 if energy else 0.0
    order = np.argsort(self.r)
    self.sorted, self.order = self.r[order], order
    self.within = self.seed + self.m*(np.arange(len(r)) + 0.5)

  def sized(self, scale):
    return Halo(self.t, self.r, self.v, self.passes, self.m, self.seed, scale, self.push > 0)

  def mass(self, x):
    return float(np.interp(x, self.sorted, self.within))

  def orbit(self, x):
    """the speed of a circular orbit at x from the mass inside, km/s"""
    return math.sqrt(GU*self.mass(x)/x)/KMS

  def rest(self):
    """where the matter still on its first way out is at rest: from the outside in, in the order the shells started
    in, the first shell moving inward. None once that shell has already been through the centre: then no shell
    is near rest any longer"""
    k = len(self.r) - 1
    while k > 0 and self.v[k] > 0:
      k -= 1
    if self.passes[k] > 0:
      return None
    return float(np.interp(0.0, [self.v[k], self.v[k + 1]], [self.r[k], self.r[k + 1]]))

  def edge(self):
    """the halo's edge: the furthest that matter gets after its first pass through the centre. of the shells that
    have been through once, in the order they started, the latest are still climbing and the earliest are falling
    again, and the edge is the greatest distance among them, taken from running means over a fiftieth of them so
    that one stray shell does not set it. nothing that has been through the centre should be beyond it"""
    once = np.nonzero(self.passes == 1)[0]
    if len(once) < 100:
      return 0.0
    width = max(5, len(once)//50)
    return float(np.max(np.convolve(self.r[once], np.ones(width)/width, 'valid')))

  def strays(self):
    """the share of the matter that has been through the centre and is now beyond the halo's edge by more than a
    twentieth: there should be none, and what there is was scattered there by the calculation"""
    been = self.passes > 0
    return float(np.sum(been & (self.r > 1.05*self.edge()))/max(1, np.sum(been)))

  def streams(self, x, width=0.05):
    """about how many streams pass through the distance x: one falling in for the first time, and one in and one
    out for each number of times through the centre that the shells near x have made. the shells that left their
    turn latest have made the fewest, and the count is taken up to the number that 9 in 10 of them are within"""
    near = self.passes[np.abs(self.r/x - 1) < width]
    near = near[near > 0]
    return 1 if len(near) == 0 or x > self.edge() else 1 + 2*int(np.percentile(near, 90))

  def infall(self):
    """the matter that has never passed the centre: (distance, speed) in order of distance"""
    first = self.passes == 0
    order = np.argsort(self.r[first])
    return self.r[first][order], self.v[first][order]

  def flow(self, x, turn):
    """the flow at each distance of x: the escape speed from the mass inside with dark energy's part, inward within
    turn and outward beyond it"""
    size = np.sqrt(2*GU*np.interp(x, self.sorted, self.within)/x + self.push*x*x)
    return np.where(x < turn, -size, size)

  def clocks(self, turn):
    """ln N at each shell, in order of distance: the sum over the shells further out of
    G m (1 - v/u)/(c^2 r), u the flow there; and each shell's term"""
    r, v = self.sorted, self.v[self.order]
    term = GU*self.m*(1 - v/self.flow(r, turn))/(CU**2*r)
    return -(np.cumsum(term[::-1])[::-1] - term), term

  def shares(self, x, turn, width=0.1):
    """the three shares of the matter's pull G M/r^2 on a slow body at x: from the flow's change with distance,
    from its change with time and from the clocks, taken over the shells within width of x. (dark energy's push
    comes wholly from the flow's change with distance.) also the matter's mean speed there, the flow, and the
    number of shells used"""
    near = np.abs(self.sorted/x - 1) < width
    r, v = self.sorted[near], self.v[self.order][near]
    grows = self.m*len(r)/(2*width*self.mass(x))                   #d ln M/d ln r
    mean = float(np.mean(v))
    u = float(self.flow(np.array([x]), turn)[0])
    return 1 - grows, grows*mean/u, grows*(1 - mean/u), mean, u, len(r)

  def balance(self):
    """where the pull of the mass inside and dark energy's push are equal, or None if the pull wins everywhere"""
    pull = GU*self.within/self.sorted**2 - self.push*self.sorted
    out = np.nonzero(pull < 0)[0]
    return None if len(out) == 0 else float(self.sorted[out[0]])


def algebra(say):
  import sympy as sp
  from space_as_substance import einstein
  say('1. Einstein\'s equations, by algebra, for ds^2 = -N^2 dt^2 + (dr - N beta dt)^2 + r^2 (angles): space flat, N(t, r) '
      'the clock rate, beta(t, r) the flow\'s speed outward by the flow\'s own clocks, G = c = 1, m = r beta^2/2. the '
      'observers who move with the flow measure a density, a momentum outward S and a pressure along the radius P. '
      'each of these is 0 if the statement holds:')
  t, r = sp.symbols('t r', positive=True)
  n, beta = sp.Function('N', positive=True)(t, r), sp.Function('beta')(t, r)
  up, g, _, _ = einstein(n*beta, lapse=n)
  low = g*up*g
  with_flow, along = sp.Matrix([1/n, beta, 0, 0]), sp.Matrix([0, 1, 0, 0])
  density = sp.simplify((with_flow.T*low*with_flow)[0])
  momentum = sp.simplify(-(with_flow.T*low*along)[0])
  pressure = sp.simplify((along.T*low*along)[0])
  m = r*beta**2/2
  say('  the clock rate is set by the matter\'s momentum through space: 8 pi S + 2 beta N_r/(N r) = %s'
      % sp.simplify(momentum + 2*beta*sp.diff(n, r)/(n*r)))
  say('  the flow is the escape speed from the mass inside: 8 pi (density + beta S) - 2 m_r/r^2 = %s'
      % sp.simplify(density + beta*momentum - 2*sp.diff(m, r)/r**2))
  say('  and that mass changes as matter crosses the sphere: 2 m_t/(N r^2) + 8 pi (S (1 + beta^2) + beta (density + P)) '
      '= %s' % sp.simplify(2*sp.diff(m, t)/(n*r**2) + momentum*(1 + beta**2) + beta*(density + pressure)))
  say('  dark energy has a density and no momentum in anyone\'s frame, so it adds H^2 r^2 to beta^2 and nothing to N')
  say('  for slow matter of density rho moving at v, with the flow u = N beta: S = rho (v - u), so '
      'd ln N/dr = G (dM/dr)(1 - v/u)/(r c^2), which is 0 for matter that moves with the flow and Streams That '
      'Cross\'s G (dM/dr)/(r c^2) for matter at rest. the pull on a slow body is then '
      'its acceleration outward, du/dt + u du/dr - c^2 d ln N/dr = -G M/r^2 + H^2 r, Newton\'s with the push, whichever '
      'way the flow runs')
  say()


def runs(say, args):
  n, step, soften = args.shells, args.step, args.soften
  whole = 8e12
  today = [1.0, 3.0, 7.7, AGE]
  later = [AGE, 20.0, 30.0, 45.0]
  jobs = {'the run used': (n, soften, step, True, today, SEED_SIZE, SEED, whole),
          'half the step': (n, soften, step/2, True, [AGE], SEED_SIZE, SEED, whole),
          'half the softening and a third of the step': (n, soften/2, step/3, True, [AGE], SEED_SIZE, SEED, whole),
          'twice the shells': (2*n, soften, step, True, [AGE], SEED_SIZE, SEED, whole),
          'the seed put in when the universe was 1/300 of its size, 10/3 as heavy':
              (n, soften, step, True, [AGE], 1/300, SEED*10/3, whole),
          'no dark energy': (n, soften, step, False, today, SEED_SIZE, SEED, whole),
          'to 45 billion years': (n, soften, 2*step, True, later, SEED_SIZE, SEED, whole),
          'to 45 billion years, no dark energy': (n, soften, 2*step, False, later, SEED_SIZE, SEED, whole)}
  with Pool(min(len(jobs), os.cpu_count() or 1)) as pool:
    done = dict(zip(jobs, pool.map(simulate, list(jobs.values()))))
  halos = {name: [Halo(t, r, v, p, m, seed, energy=jobs[name][3]) for t, r, v, p in kept]
           for name, (kept, m, seed, _) in done.items()}
  say('2. the shells: evenly spread matter of %.3g solar masses in all, as shells of equal mass, moving with the '
      'universe\'s own flow when a seed of %.3g solar masses is put at the centre, at the time the universe was 1/%g of '
      'its size. Newton\'s pull of the mass inside each shell, softened within %g kpc of the centre, and dark energy\'s '
      'push; leapfrog steps of at most %g billion years. all before sizing' % (whole, SEED, 1/SEED_SIZE, soften, step))
  say('  today, %.3f billion years (the orbit speed is that of a circle round the mass inside):' % AGE)
  for name in list(jobs)[:5]:
    h = halos[name][-1]
    say('    %s (%d shells, %d steps): matter at rest at %.1f kpc with %.4g solar masses inside; the halo\'s edge %.0f '
        'kpc, with %.4f of the matter that has been through the centre scattered beyond it; orbit speed at 8, 36, '
        '119, 358 kpc: %.1f, %.1f, %.1f, %.1f km/s'
        % (name, len(h.r), done[name][3], h.rest(), h.mass(h.rest()), h.edge(), h.strays(),
           *(h.orbit(x) for x in (8, 36, 119, 358))))
  say()
  return halos


def today(say, halos, soften):
  base = halos['the run used'][-1]
  scale = 1.0
  for _ in range(60):                                              #the scale that gives the Milky Way's speed at 36 kpc
    scale *= (MW_OUTER/1e3/(scale*base.orbit(36/scale)))**0.8
  h = base.sized(scale)
  h.softening = soften
  say('3. the halo today, sized to the Milky Way: lengths and speeds times %.4f and masses times %.4f, which gives '
      'an orbit speed of %.1f km/s at 36 kpc. the seed is then %.3g solar masses' % (scale, scale**3, h.orbit(36), h.seed))
  turn, edge = h.rest(), h.edge()
  say('  the matter is at rest %.0f kpc out, with %.4g solar masses inside. the halo, the part where streams cross, '
      'ends at about %.0f kpc, with %.4g solar masses inside' % (turn, h.mass(turn), edge, h.mass(edge)))
  say('  distance, orbit speed, about how many streams pass there, and the mass inside:')
  for at in (8, 20, 36, 119, 200, 358, 717):
    say('    %4d kpc: %6.1f km/s, %3d streams, %.3e solar masses' % (at, h.orbit(at), h.streams(at), h.mass(at)))
  lo, hi = h.mass(20), h.mass(200)
  power = math.log(hi/lo)/math.log(10)
  say('  between 20 and 200 kpc the mass inside grows as the distance to the power %.3f, so the density falls as the '
      'power %.3f and the orbit speed as the power %.3f. Bertschinger\'s halo, with no dark energy and after a long '
      'time, has -9/4 and -1/8' % (power, power - 3, (power - 1)/2))
  near = np.abs(h.sorted/8.122 - 1) < 0.1
  density = h.m*np.sum(near)*MS/(4*math.pi*(8.122*KPC)**2*0.2*8.122*KPC)
  say('  the density at the Sun, %.3f kpc out: %.3e kg/m^3 = %.2f GeV/cm^3 (measured for dark matter: 0.30 to 0.38), '
      'which is %.1e of the most the planets allow at Saturn\'s orbit. the softening, %.2f kpc after sizing, and the '
      'runs above say how far in the halo can be trusted'
      % (R_SUN_ORBIT/KPC, density, density/GEV, density/RHO_SATURN, scale*h.softening))
  say('  the Milky Way\'s own orbit speed is about 229 km/s at the Sun and 198 at 36 kpc, and its stars and gas give '
      'much of the first. its whole mass is put at 1.3e12 solar masses (McMillan 2017); this halo has %.3g inside 250 '
      'kpc' % h.mass(250))
  say()
  return h, scale


def clocks(say, h):
  turn = h.rest()
  say('4. the flow and the clocks, for that halo. the flow is the escape speed from the mass inside, with dark '
      'energy\'s part; it is taken inward within %.0f kpc, where the matter is at rest, and outward beyond' % turn)
  inner, _ = h.clocks(turn)
  outward, _ = h.clocks(0.0)
  say('  distance; 1 - N with the flow turned there, and with the flow outward everywhere; the matter\'s mean speed '
      'and the flow\'s; and the shares of the matter\'s pull on a slow body, G M/r^2, from the flow\'s change with '
      'distance, from its change with time and from the clocks (dark energy\'s push comes wholly from the first):')
  for at in (8, 36, 119, 358, 717, 0.9*turn, 1.1*turn, 1500, 2500):
    k = int(np.searchsorted(h.sorted, at))
    space, change, clock, mean, u, count = h.shares(at, turn)
    say('    %5.0f kpc: 1 - N %.3e (%.3e); matter %+7.1f km/s, flow %+7.1f km/s; flow in space %+.3f, flow in time '
        '%+.3f, clocks %+.3f (%d shells)' % (at, -inner[k], -outward[k], mean/KMS, u/KMS, space, change, clock, count))
  say('  inside the halo the matter is at rest on average and the clocks carry the weight of the matter further out, '
      'as in Streams That Cross. far outside, the matter moves with the flow, the clock rate has nothing to carry, '
      'and the flow\'s change with time takes its place')
  k = int(np.searchsorted(h.sorted, 8.122))
  say('  a clock moving with the flow at the Sun\'s distance runs slow by %.2e against one far away, %.1f seconds a '
      'year, over and above the slowing the flow gives it. which way the flow is taken changes that by %.1e'
      % (-inner[k], -inner[k]*YEAR, abs(inner[k] - outward[k])))
  say()


def localGroup(say, halos):
  from dark_energy_checks import GALAXIES, shellsToday, M_GROUP
  base = halos['the run used'][-1]
  D = np.array([d for _, d, _ in GALAXIES])*1e3
  V = np.array([v for _, _, v in GALAXIES], dtype=float)
  def model(scale):
    r, v = base.sized(scale).infall()
    return np.interp(D, r, v/KMS)
  rms = lambda speeds: math.sqrt(float(np.mean((V - speeds)**2)))
  scale = R_ZERO/base.rest()
  h = base.sized(scale)
  say('5. the Local Group: the same run sized to put its matter at rest %.0f kpc out, where the galaxies round the '
      'Group are at rest (Karachentsev and others 2009). lengths times %.4f' % (R_ZERO, scale))
  say('  the mass inside that distance is then %.4g solar masses (Karachentsev and others, from shells with no '
      'weight round a point: 1.9e12; van der Marel and others 2012, from the two galaxies\' motion: 3.17e12)'
      % h.mass(R_ZERO))
  say('  the %d galaxies\' measured speeds less each account\'s, root mean square (their own scatter is about 25 km/s):'
      % len(GALAXIES))
  point = shellsToday(G*M_GROUP, H_REAL, AGE*GYR)
  light = np.interp(D*KPC, [r for r, _ in point], [v for _, v in point])/1e3
  scales = np.linspace(0.7, 1.5, 161)
  scores = [rms(model(s)) for s in scales]
  k = int(np.argmin(scores))
  best = base.sized(scales[k])
  say('    the matter of this run still on its first way out: %.1f km/s. at its best size, at rest at %.0f kpc with '
      '%.3g solar masses inside: %.1f km/s' % (rms(model(scale)), best.rest(), best.mass(best.rest()), scores[k]))
  say('    shells with no weight thrown out round a point of 1.9e12 solar masses (Dark Energy Round a Galaxy): %.1f '
      'km/s. Hubble\'s law alone: %.1f km/s' % (rms(light), rms(H0*MPC/1e3*D/1e3)))
  say('  at set distances: the galaxies\' mean speed (those within 0.25 Mpc), this run\'s matter, the weightless '
      'shells, the outward flow of space there, and how fast this run\'s matter moves back through that space:')
  r, v = h.infall()
  for at in (1.0, 1.5, 2.0, 2.5, 2.8):
    near = [s for _, d, s in GALAXIES if abs(d - at) <= 0.25]
    x = at*1e3
    matter = float(np.interp(x, r, v))/KMS
    u = float(h.flow(np.array([x]), 0.0)[0])/KMS
    say('    %.1f Mpc: measured %.0f km/s (%d galaxies); this run %.0f; weightless shells %.0f; space %.0f; the '
        'matter falls back through space at %.0f km/s'
        % (at, sum(near)/len(near), len(near), matter, np.interp(x*KPC, [a for a, _ in point], [b for _, b in point])/1e3,
           u, u - matter))
  say('  so the shells need no space that is not flat. space flows outward at the escape speed from the mass inside, '
      'and the matter, thrown out with less than that, moves back through it. far out the two agree')
  say()


def darkEnergy(say, halos, scale):
  say('6. dark energy in the halo, at the Milky Way\'s size (lengths times %.4f)' % scale)
  say('  the same start with dark energy switched off, at the same age:')
  for name in ('the run used', 'no dark energy'):
    h = halos[name][-1].sized(scale)
    turn, edge = h.rest(), h.edge()
    say('    %s: orbit speed at 36, 119, 358 kpc %.1f, %.1f, %.1f km/s; matter at rest at %.0f kpc with %.4g solar '
        'masses inside; the halo\'s edge %.0f kpc, %.3f of the way to the place of rest'
        % (name, h.orbit(36), h.orbit(119), h.orbit(358), turn, h.mass(turn), edge, edge/turn))
  say('    Bertschinger\'s halo, with no dark energy and after a long time, has its edge 0.364 of the way to the place '
      'of rest')
  h = halos['the run used'][-1].sized(scale)
  edge, turn = h.edge(), h.rest()
  zero = lambda mass: (GU*mass/HL**2)**(1/3)
  say('  the zero-gravity radius of the mass inside the halo\'s edge is %.0f kpc, so the edge is at %.2f of it and '
      'dark energy\'s push there is %.3f of the pull. at the place of rest it is %.3f of the pull'
      % (zero(h.mass(edge)), edge/zero(h.mass(edge)), HL**2*edge**3/(GU*h.mass(edge)), HL**2*turn**3/(GU*h.mass(turn))))
  say('  the steady halo of Streams That Cross ended at 1,194 kpc with 2.543e13 solar masses inside: its zero-gravity '
      'radius is %.0f kpc, and the push at its edge is %.3f of the pull'
      % (zero(2.543e13), HL**2*1194.4**3/(GU*2.543e13)))
  say('  the far future (twice the step): the time, the place of rest and the '
      'mass inside it, and the mass that has been through the centre:')
  for name in ('to 45 billion years', 'to 45 billion years, no dark energy'):
    say('    %s:' % name)
    for snap in halos[name]:
      h = snap.sized(scale)
      turn = h.rest()
      been = h.seed + h.m*int(np.sum(h.passes > 0))
      if turn is None:
        say('      %5.1f billion years: no shell is near rest; %.4g solar masses have been through the centre%s'
            % (h.t, been, ', whose zero-gravity radius is %.0f kpc' % zero(been) if h.push else ''))
      else:
        say('      %5.1f billion years: at rest at %6.0f kpc, %.4g solar masses inside%s; the halo\'s edge %.0f kpc; %.4g '
            'have been through the centre, %.4f of them scattered beyond the edge'
            % (h.t, turn, h.mass(turn), ', whose zero-gravity radius is %.0f kpc' % zero(h.mass(turn)) if h.push else '',
               h.edge(), been, h.strays()))
  say('  with dark energy the halo stops growing: nothing beyond the zero-gravity radius ever falls in. with none it '
      'grows for ever. the runs stop at 45 billion years because the shells scatter a little off one another, which '
      'is the calculation\'s doing and not nature\'s, and later than that the scattered matter spoils the figures. '
      'with dark energy it already spoils two of them: the edge at 30 and 45 billion years is set by shells scattered '
      'over the zero-gravity radius and pushed away, and the mass inside the place of rest at 45 billion years has '
      'lost them')
  say()


def moving(say, halos, scale):
  say('7. the place where the matter is at rest, over time, at the Milky Way\'s size. in a universe of matter alone it '
      'moves out as the time to the power 8/9')
  rows = [h.sized(scale) for h in halos['the run used']] + [h.sized(scale) for h in halos['to 45 billion years'][1:]]
  first = rows[0]
  for h in rows:
    turn = h.rest()
    balance = h.balance()
    where = 'nowhere' if balance is None else 'at %.0f kpc' % balance
    if turn is None:
      say('    %5.1f billion years: no shell is near rest; pull and push balance %s' % (h.t, where))
      continue
    say('    %5.1f billion years: at rest at %6.0f kpc (%.0f by the 8/9 power from the first); the flow there %.0f km/s '
        'each way; pull and push balance %s%s'
        % (h.t, turn, first.rest()*(h.t/first.t)**(8/9), math.sqrt(2*GU*h.mass(turn)/turn + HL**2*turn**2)/KMS,
           where, '' if balance is None else ', so it is %.3f of the way there' % (turn/balance)))
  say('  before 7.7 billion years the pull wins everywhere and there is no zero-gravity radius, but there is always a '
      'place where the matter is at rest. a flow that follows the matter turns from inward to outward there. that '
      'place moves outward, more and more slowly, towards the zero-gravity radius, and the shell that would stop exactly '
      'there takes for ever to do it')
  say()


def main():
  parser = argparse.ArgumentParser(description='a halo that forms')
  parser.add_argument('--shells', type=int, default=80000)
  parser.add_argument('--step', type=float, default=3e-4, help='the longest step, billions of years')
  parser.add_argument('--soften', type=float, default=1.0, help='the softening at the centre, kpc')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'formingHalo', 'formingHalo_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(text=''):
    lines.append(text)
    print(text, flush=True)
  say('integrator: shells by leapfrog steps (kick, drift, kick) of at most %g billion years, and of half that; %d '
      'shells, and twice as many; softening %g kpc, and half. the universe: H0 = %.1f km/s for each megaparsec, dark '
      'energy %.3f of the density today, age %.3f billion years' % (args.step, args.shells, args.soften, H0*MPC/1e3,
                                                                   OMEGA_L, AGE))
  say()
  algebra(say)
  halos = runs(say, args)
  h, scale = today(say, halos, args.soften)
  clocks(say, h)
  localGroup(say, halos)
  darkEnergy(say, halos, scale)
  moving(say, halos, scale)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
