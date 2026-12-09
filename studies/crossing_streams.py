"""
a halo of streams that cross (the rabbit hole page Streams That Cross; it follows If Space Piled Up, whose single
stream fails, and Two Flows at Once, which keeps two streams of space at each place)

the halo is made of matter that falls in from rest at an edge, passes the centre, climbs out to the edge on the far
side and falls back. at every place there is a stream going in and a stream coming out, so on average the halo is
at rest. its mass profile is the one studies/halo_inflow.py part 5d solves (otherRule), with both ways counted:
dM/dr = F/s, s ds/dr = -G M/r^2, s the streams' speed

  1. by algebra (sympy), Einstein's equations for the model's metric with a clock rate added,
     ds^2 = -N^2 dt^2 + (dr + N u dt)^2 + r^2 (angles): the flow u is still the escape speed from the mass inside,
     no energy flows, and the clock rate has d ln N/dr = 4 pi G r (density + pressure along the radius)/(1 - u^2).
     so for matter at rest the flow carries the gravity of the mass inside, and the clocks that of the mass outside
  2. the halo, sized to the Milky Way: the streams' speed, the flow's speed, the clock rate, and the two shares of
     the pull on a body (the flow's and the clocks')
  3. the engine's orbits in it (engine/metric.py, a flow with a lapse): circles at the speed the mass inside
     gives, with the clock rate and without it, with the step halved
  4. the engine's light through it, against the exact integral for the same metric, with the step halved twice;
     and the bending with and without the clock rate
  5. the streams themselves: one piece of a stream followed by the engine from 0.98 of the edge, past the centre
     and back. the time it spends at each distance against the halo's mass there (which is what makes the halo),
     and its speed against the profile's
  6. the two streams as two waves (Two Flows at Once): psi = sqrt(density) exp(-+ i S/kappa), S = int s dr. added,
     they are a wave that stands still, with shells of no density spaced pi kappa/s apart. the leftover term of
     the wave equation, q r^2. and round one body with no halo, the inward and the outward stream added: the wave
     J1(z)/sqrt(r), z = 2 sqrt(2 G M r)/kappa, which carries no space in or out and is finite at the centre

run: python3 studies/crossing_streams.py [--steps 4000] [--orbit-step 0.004] [--light-step 0.004]
     [--stream-step 0.002]      (about a minute; needs sympy. --steps is the number of steps to each factor of ten of
     distance in the halo's profile, also solved with half as many. the engine's steps are each also run at a half,
     and light's at a quarter: orbits' in radians, light's as a share of the distance from the centre, the stream's
     as a share of its time to cross that distance. prints, and writes
     logs/crossingStreams/crossingStreams_<datetime>/summary.log)

it should give: zeros for the algebra; orbits that stay on their circles to a part in 100,000 with the clock rate
and leave without it; light within a few parts in 10,000 of the integral at the smallest step, the difference
falling as the step is halved, and bent by close to 2 pi v^2/c^2; the
stream's time at each distance within a few parts in 1,000 of the halo's mass there; a leftover term much smaller than
one body's -3/16; and the standing wave's equation kept to the differences' rounding.
"""
import argparse
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                     #studies/, for the helpers
import numpy as np
from engine.flow import Body, SpecialFlowCalculator, Particle
from engine.metric import MetricCalculator, FlowSpacetime
from engine.logger import LOG_DIR
from engine.constants import C, G, MS, GM
from halo_inflow import otherRule, bend, MW_BARYONS, MW_OUTER, KPC, YEAR, R_SUN_ORBIT, RHO_SATURN, M_HOLE

ENERGY = 9.0                       #otherRule's energy for the halo used: its streams start from rest 1.2 Mpc out
HBAR = 1.054571817e-34             #J s
EV = 1.602176634e-19               #J
GEV = 1.78266e-27*1e6              #1 GeV/c^2 in each cm^3, as kg/m^3
AU = 1.495978707e11                #m


class StreamHalo(SpecialFlowCalculator):
  """a halo at rest made of streams that cross, round a body m0: from otherRule's rows (r, M, s^2), rt the unit of
  distance. the flow is inward at N times the escape speed from the mass inside, and the clock rate N has
  d ln N/dr = G (dM/dr)/(r c^2) inside the edge and is 1 beyond it (clocks=False: N = 1 everywhere)"""

  def __init__(self, rows, m0, rt, clocks=True):
    super().__init__([Body(m0)], order=2)
    self.radius, self.inside, self.square = rows[:, 0]*rt, rows[:, 1]*m0, rows[:, 2]*G*m0/rt
    self.flux = math.sqrt(2)*m0*math.sqrt(G*m0/rt)/rt          #F: dM/dr = F/s, both ways together
    #between the last row and the edge the streams are nearly at rest, s^2 = fall (edge - r) with fall = 2 G M/edge^2,
    #and the mass there is 2 F sqrt(edge - r)/sqrt(fall) short of the whole
    self.total, self.edge = self.inside[-1], self.radius[-1]
    for _ in range(50):
      self.fall = 2*G*self.total/self.edge**2
      self.edge = self.radius[-1] + self.square[-1]/self.fall
      self.total = self.inside[-1] + 2*self.flux*math.sqrt(self.square[-1])/self.fall
    self.clocks = clocks
    self.slope = self.flux/np.sqrt(self.square)                 #dM/dr at the rows
    self.rateSlope = G*self.slope/(self.radius*C**2)            #d ln N/dr at the rows
    steps = (self.rateSlope[1:] + self.rateSlope[:-1])/2*np.diff(self.radius)
    last = -G*(self.total - self.inside[-1])/(self.edge*C**2)   #ln N at the last row
    self.rate = last - np.concatenate([np.cumsum(steps[::-1])[::-1], [0.0]])   #ln N at the rows

  def between(self, r, values, slopes):
    """values at r, by the cubic through the rows either side that has their slopes"""
    k = min(max(int(np.searchsorted(self.radius, r)) - 1, 0), len(self.radius) - 2)
    width = self.radius[k + 1] - self.radius[k]
    t = (r - self.radius[k])/width
    return ((2*t**3 - 3*t*t + 1)*values[k] + (t**3 - 2*t*t + t)*width*slopes[k]
            + (3*t*t - 2*t**3)*values[k + 1] + (t**3 - t*t)*width*slopes[k + 1])

  def mass(self, r):
    if r >= self.edge:
      return self.total
    if r >= self.radius[-1]:
      return self.total - 2*self.flux*math.sqrt((self.edge - r)/self.fall)
    return self.inside[0] if r <= self.radius[0] else self.between(r, self.inside, self.slope)

  def stream2(self, r):
    """the square of the streams' speed at r"""
    if r >= self.edge:
      return 0.0
    if r >= self.radius[-1]:
      return self.fall*(self.edge - r)
    return self.between(r, self.square, -2*G*self.inside/self.radius**2)

  def logRate(self, r):
    if not self.clocks or r >= self.edge:
      return 0.0
    if r >= self.radius[-1]:
      return -G*(self.total - self.mass(r))/(self.edge*C**2)
    return self.rate[0] if r <= self.radius[0] else self.between(r, self.rate, self.rateSlope)

  def lapse(self, x, t):
    return math.expm1(self.logRate(math.hypot(x[0], x[1])))

  def flow(self, pos, region=None, t=0.0):
    r = math.hypot(pos[0], pos[1])
    return -math.exp(self.logRate(r))*math.sqrt(2*G*self.mass(r)/r)*np.asarray(pos, dtype=float)/r

  def metric(self, r):
    """(-g_TT, g_rr) of the same spacetime written with no flow"""
    hold = 1 - 2*G*self.mass(r)/(r*C**2)
    return math.exp(2*self.logRate(r))*hold, 1/hold

  def engine(self):
    return MetricCalculator(FlowSpacetime(self, lapse=self.lapse if self.clocks else None))


def algebra(say):
  import sympy as sp
  from space_as_substance import einstein
  say('1. Einstein\'s equations, by algebra, for ds^2 = -N^2 dt^2 + (dr + N u dt)^2 + r^2 (angles), N(r) the clock rate '
      'and u(r) the inward flow, with G = c = 1 and m = r u^2/2. each of these is 0 if the statement holds:')
  r = sp.symbols('r', positive=True)
  u, n = sp.Function('u', positive=True)(r), sp.Function('N', positive=True)(r)
  up, g, _, _ = einstein(-n*u, lapse=n)
  mixed = sp.simplify(up*g)
  m = r*u**2/2
  say('  the density is that of the mass between the spheres, as with no clock rate: G^t_t + 2 m_r/r^2 = %s'
      % sp.simplify(mixed[0, 0] + 2*sp.diff(m, r)/r**2))
  say('  no energy flows through any sphere: G^r_t = %s' % sp.simplify(mixed[1, 0]))
  say('  density + pressure along the radius, times 8 pi, is 2 (1 - u^2) N_r/(r N): G^r_r - G^t_t less that = %s'
      % sp.simplify(mixed[1, 1] - mixed[0, 0] - 2*(1 - u**2)*sp.diff(n, r)/(r*n)))
  rest = sp.Matrix([1/(n*sp.sqrt(1 - u**2)), 0, 0, 0])            #matter at rest
  low = g*rest
  say('  and the matter is at rest: G^t_r less 8 pi (density + pressure) U^t U_r for U along t alone = %s'
      % sp.simplify(mixed[0, 1] - (mixed[1, 1] - mixed[0, 0])*rest[0]*low[1]))
  say('  so d ln N/dr = 4 pi G r (density + pressure along the radius/c^2)/(c^2 - u^2). for slow matter that is '
      'G (dM/dr)/(r c^2): ln N at r is the potential of the matter outside r, over c^2. the flow is set by the mass '
      'inside, and the clocks by the mass outside')
  say('  the pull on a slow body is u du/dr\'s -G (M - r dM/dr)/r^2 from the flow and -c^2 d ln N/dr = -G (dM/dr)/r from '
      'the clocks: together Newton\'s -G M/r^2')
  say()


def build(steps, clocks=True):
  rows = otherRule(ENERGY, steps)
  k = int(np.searchsorted(rows[:, 0], 30))
  rt = G*MW_BARYONS/(MW_OUTER**2/(rows[k, 1]/rows[k, 0]))        #so that the orbit speed at 30 rt is the Milky Way's
  return StreamHalo(rows, MW_BARYONS, rt, clocks)


def profile(say, steps):
  halo, coarse = build(steps), build(steps//2)
  say('2. the halo, sized to the Milky Way: a body of %.3g solar masses (its stars and gas), streams that start from '
      'rest %.4f Mpc out (%.4f with half the steps), %.4g solar masses inside the edge (%.4g)'
      % (MW_BARYONS/MS, halo.edge/KPC/1e3, coarse.edge/KPC/1e3, halo.total/MS, coarse.total/MS))
  say('  the matter passing through each sphere, both ways together: %.0f solar masses a year. one fall and climb, '
      '2 M(halo)/F: %.3f billion years' % (halo.flux/MS*YEAR, 2*(halo.total - MW_BARYONS)/halo.flux/YEAR/1e9))
  say('  distance, orbit speed, the streams\' speed, the flow\'s speed (escape speed from the mass inside), 1 - N, and '
      'the shares of the pull from the flow and from the clocks:')
  for at in (2, 10, 36, 119, 358, 717, 1100):
    r = at*KPC
    k = int(np.searchsorted(halo.radius, r))
    pull = G*halo.mass(r)/r**2
    clocks = G*halo.slope[k]/r
    say('    %5d kpc: %6.1f km/s  %6.1f km/s  %6.1f km/s  %.3e   flow %.3f, clocks %.3f'
        % (at, math.sqrt(G*halo.mass(r)/r)/1e3, math.sqrt(halo.stream2(r))/1e3, math.sqrt(2*G*halo.mass(r)/r)/1e3,
           -halo.lapse((r, 0.0), 0.0), 1 - clocks/pull, clocks/pull))
  say('  a clock moving with the flow at the centre of the halo runs slow by %.2e against one beyond the edge, %.1f '
      'seconds a year, over and above the slowing the flow gives it' % (-halo.lapse((2*KPC, 0.0), 0.0),
                                                                        -halo.lapse((2*KPC, 0.0), 0.0)*YEAR))
  k = int(np.searchsorted(halo.radius, R_SUN_ORBIT))
  rho = halo.slope[k]/(4*math.pi*R_SUN_ORBIT**2)
  say('  the halo\'s density at the Sun, %.3f kpc out: %.3e kg/m^3 = %.2f GeV/cm^3 (measured for dark matter: 0.30 to '
      '0.38), which is %.1e of the most the planets allow at Saturn\'s orbit' % (R_SUN_ORBIT/KPC, rho, rho/GEV,
                                                                               rho/RHO_SATURN))
  speed = math.sqrt(halo.stream2(KPC))
  say('  the black hole at the centre (%.3g solar masses) catches matter that is aimed within 4 G M/(c v) of it: '
      '%.0f astronomical units for the streams\' speed at 1 kpc, %.0f km/s' % (M_HOLE/MS, 4*G*M_HOLE/(C*speed)/AU,
                                                                            speed/1e3))
  say()
  return halo


def circuit(calc, r, speed, dt):
  """a body started at (r, 0) moving at speed along y, stepped until it has gone once round, is within 0.1 r or is
  beyond 5 r: (its least and greatest distance over r, the turns made, the steps)"""
  p = Particle()
  p.pos = np.array([r, 0.0])
  calc.initPV(p, np.array([0.0, speed]))
  low = high = r
  turned, steps = 0.0, 0
  while turned < 2*math.pi and 0.1*r < math.hypot(*p.pos) < 5*r:
    old = p.pos.copy()
    calc.move(p, dt)
    steps += 1
    turned += math.atan2(old[0]*p.pos[1] - old[1]*p.pos[0], old[0]*p.pos[0] + old[1]*p.pos[1])
    now = math.hypot(*p.pos)
    low, high = min(low, now), max(high, now)
  return low/r, high/r, turned/(2*math.pi), steps


def orbits(say, steps, step):
  say('3. the engine\'s orbits in the halo: bodies started on circles at the speed the mass inside gives, '
      'sqrt(G M/r). midpoint steps of %g and %g of a radian' % (step, step/2))
  for clocks in (True, False):
    halo = build(steps, clocks)
    calc = halo.engine()
    say('  %s:' % ('with the clock rate' if clocks else 'with the flow alone, N = 1'))
    for at in (10, 36, 119, 358):
      r = at*KPC
      speed = math.sqrt(G*halo.mass(r)/r)
      for size in (step, step/2):
        low, high, turns, n = circuit(calc, r, speed, size*r/speed)
        say('    %4d kpc at %.2f km/s, step %g: distance from %.6f to %.6f of the start, %s'
            % (at, speed/1e3, size, low, high, 'once round in %d steps' % n if turns >= 1 else
               'gone beyond 5 times the start after %.2f of a turn' % turns))
  say()


def lightRun(calc, halo, aim, out, step):
  """light started at the distance out, aimed to miss the centre by aim, stepped until it is at out again:
  (the angle it swept about the centre, its impact parameter, the steps)"""
  p = Particle()
  p.pos = np.array([-math.sqrt(out*out - aim*aim), aim])
  first = math.atan2(p.pos[1], p.pos[0])
  calc.initLight(p, np.array([1.0, 0.0]))
  miss = abs(calc.conserved(p)['b'])
  swept, steps = 0.0, 0
  while True:
    old = p.pos.copy()
    calc.move(p, step*max(math.hypot(*p.pos), aim)/C)
    steps += 1
    if math.hypot(*p.pos) >= out and steps > 2:
      a, b = math.hypot(*old), math.hypot(*p.pos)
      end = old + (p.pos - old)*(out - a)/(b - a)
      swept += math.atan2(end[0]*old[1] - end[1]*old[0], end[0]*old[0] + end[1]*old[1])
      return swept, miss, steps
    swept += math.atan2(p.pos[0]*old[1] - p.pos[1]*old[0], p.pos[0]*old[0] + p.pos[1]*old[1])


def light(say, steps, step):
  halo, bare = build(steps), build(steps, False)
  out = 0.5*halo.edge
  say('4. light through the halo, from half way to the edge on one side to half way on the other (at the edge itself '
      'the streams are at rest and their density is sharp, which the engine\'s step cannot cross cleanly). the angle '
      'swept about the centre, less what a straight line with the same closest approach sweeps: the engine (midpoint '
      'steps of %g, %g and %g of the distance from the centre) against the integral for the same metric over the same '
      'stretch (800 points)' % (step, step/2, step/4))
  for at in (10, 36, 119):
    aim = at*KPC
    for size in (step, step/2, step/4):
      swept, miss, n = lightRun(halo.engine(), halo, aim, out, size)
      r0 = miss
      for _ in range(60):
        r0 = miss*math.sqrt(halo.metric(r0)[0])
      exact = bend(halo.metric, r0, (), 800, out)
      extra = swept - (math.pi - 2*math.asin(r0/out))
      say('    aimed to miss by %4d kpc, step %g: %.5e rad in %d steps; the integral %.5e; ratio - 1 = %.1e'
          % (at, size, extra, n, exact, extra/exact - 1))
  say('  the whole angle light turns by (the integral, from far away to far away), with the clock rate and with the '
      'flow alone; for scale, 2 pi v^2/c^2 at the closest approach:')
  for at in (2, 10, 36, 119, 358, 717):
    r0 = at*KPC
    full = [bend(halo.metric, r0, (halo.edge,), n) for n in (400, 800)]
    flow = bend(bare.metric, r0, (halo.edge,), 800)
    say('    closest approach %4d kpc: %.4e rad (%.4e with 400 points); the flow alone %.4e, which is %.3f of it; '
        '2 pi v^2/c^2 = %.3e' % (at, full[1], full[0], flow, flow/full[1], 2*math.pi*G*halo.mass(r0)/(r0*C**2)))
  say('  with the clock rate this is general relativity for matter at rest with these masses, so the mass that light '
      'tells of and the mass that orbits tell of are the same (gamma = 1)')
  say()


def stream(say, steps, step):
  halo = build(steps)
  calc = halo.engine()
  top = 0.98*halo.edge
  say('5. one piece of a stream, followed by the engine from %.0f kpc (0.98 of the edge) on its way in, past the centre at '
      'about 1 kpc and back out to the same distance. the last fiftieth of the way to the edge is left out, because '
      'the streams come to rest there and their density is sharp. midpoint steps of %g and %g of the time to cross its '
      'distance from the centre' % (top/KPC, step, step/2))
  marks = [m*KPC for m in (20, 50, 100, 200, 400, 800)]
  for size in (step, step/2):
    p = Particle()
    p.pos = np.array([top, 0.0])
    sideways = KPC*math.sqrt(halo.stream2(KPC))/top            #enough to pass the centre at about 1 kpc
    calc.initPV(p, np.array([-math.sqrt(halo.stream2(top) - sideways**2), sideways]))
    spent = [0.0]*(len(marks) - 1)
    closest, n, speeds = top, 0, {}
    while True:
      r = math.hypot(*p.pos)
      dt = size*r/math.hypot(*p.v)
      old = r
      calc.move(p, dt)
      n += 1
      r = math.hypot(*p.pos)
      if r >= top:                                             #back where it started: only the part of the step to there
        p.t -= dt*(r - top)/(r - old)
        break
      a, b = sorted((old, r))
      for k in range(len(marks) - 1):                          #the share of this step spent between the marks
        spent[k] += dt*max(0.0, min(b, marks[k + 1]) - max(a, marks[k]))/(b - a)
      for at in (36, 119, 358):
        if old > at*KPC >= r:
          speeds[at] = math.hypot(*p.v)
      closest = min(closest, r)
    say('  step %g: %d steps. closest to the centre %.2f kpc; back at %.0f kpc after %.4f billion years; twice the mass '
        'between those distances over F: %.4f' % (size, n, closest/KPC, top/KPC, p.t/YEAR/1e9,
                                                  2*(halo.mass(top) - halo.mass(closest))/halo.flux/YEAR/1e9))
    say('    its speed on the way in, against the profile\'s: ' + ', '.join(
        '%d kpc %.2f km/s (%.2f)' % (at, speeds[at]/1e3, math.sqrt(halo.stream2(at*KPC))/1e3) for at in sorted(speeds)))
    say('    the time it spends between two distances, in and out together, against twice the halo\'s mass there over F:')
    for k in range(len(marks) - 1):
      due = 2*(halo.mass(marks[k + 1]) - halo.mass(marks[k]))/halo.flux
      say('      %4.0f to %4.0f kpc: %.5f billion years, %.5f from the mass, ratio %.4f'
          % (marks[k]/KPC, marks[k + 1]/KPC, spent[k]/YEAR/1e9, due/YEAR/1e9, spent[k]/due))
  say('  so the halo is what its own streams make it: the mass at each distance is the time the streams spend there')
  say()


def bessel1(z, n=400):
  """J1(z), from (1/pi) int_0^pi cos(theta - z sin theta) d theta"""
  x, w = np.polynomial.legendre.leggauss(n)
  theta = (x + 1)*math.pi/2
  return float(np.sum(w*np.cos(theta - z*np.sin(theta)))/2)


def waves(say, steps):
  halo = build(steps)
  say('6. the two streams as two waves, psi = sqrt(density) exp(-+ i S/kappa), S = int s dr (Two Flows at Once)')
  say('  added, with equal strengths, they are 2 sqrt(density of one) cos(S/kappa): a wave that stands still, with no '
      'current, whose density averages to the halo\'s and falls to nothing on shells pi kappa/s apart')
  kappa = HBAR/(1e-22*EV/C**2)
  say('  the leftover term of the wave equation, q r^2 = r^2 (del^2 sqrt(density))/sqrt(density) (one body alone: '
      '-3/16 = -0.1875), and the spacing of the shells for kappa = %.3e m^2/s, which is hbar over a mass of 1e-22 eV:'
      % kappa)
  for at in (10, 36, 119, 358):
    r = at*KPC
    lift = 1e-3
    def root(x):                                               #sqrt(density) times x: 1/sqrt(s), up to a constant
      return halo.stream2(x)**-0.25
    q = (root(r*(1 + lift)) - 2*root(r) + root(r*(1 - lift)))/(lift*r)**2/root(r)
    speed = math.sqrt(halo.stream2(r))
    say('    %4d kpc: q r^2 = %+.4f; streams at %.1f km/s, shells %.3f kpc apart' % (at, q*r*r, speed/1e3,
                                                                                     math.pi*kappa/speed/KPC))
  say('  the size of that term against the wave\'s own, q/k^2 with k = s/kappa: %.1e at 36 kpc for that kappa'
      % (-0.0505/(math.sqrt(halo.stream2(36*KPC))*36*KPC/kappa)**2))
  say('  the streams of Two Flows at Once fall from rest far away. given weight, streams cannot do that. the distance '
      'at which their own weight turns them back, in units of the distance r_t where the halo begins to count (%.2f '
      'kpc here, and the same flux in each case), for streams that round the body alone would have:' % (halo.radius[0]/1e-4/KPC))
  for energy, what in ((-1.0, 'fallen from rest at 2 r_t'), (0.0, 'fallen from rest far away'),
                       (3.0, 'arrived from far away at 1.7 sqrt(G M0/r_t)'),
                       (ENERGY, 'arrived from far away at 3 sqrt(G M0/r_t), the halo above')):
    rows = otherRule(energy, steps)
    edge = rows[-1, 0] + rows[-1, 2]*rows[-1, 0]**2/(2*rows[-1, 1])
    say('    %s: turned back at %.2f r_t, with %.2f times the body\'s mass inside' % (what, edge, rows[-1, 1]))
  say('  round one body with no halo, the inward stream\'s exact wave is H2_1(z)/sqrt(r) and the outward stream\'s is '
      'H1_1(z)/sqrt(r), z = 2 sqrt(2 G M r)/kappa. added: 2 J1(z)/sqrt(r)')
  scale = 8.0                                                  #z = scale sqrt(r), in units where 8 G M/kappa^2 = scale^2
  wave = lambda x: bessel1(scale*math.sqrt(x))/math.sqrt(x)
  for x in (0.05, 0.5, 5.0, 50.0):
    lift = 1e-3*x
    second = (wave(x + lift) - 2*wave(x) + wave(x - lift))/lift**2
    first = (wave(x + lift) - wave(x - lift))/(2*lift)
    left = second + 2*first/x + scale*scale/(4*x)*wave(x)       #psi'' + 2 psi'/r + (2 G M/kappa^2 r) psi
    say('    z = %6.3f: the wave equation\'s two sides differ by %.1e of its largest term' %
        (scale*math.sqrt(x), abs(left)/(scale*scale/(4*x)*abs(wave(x)) + abs(second))))
  say('    at the centre it is finite: J1(z)/sqrt(r) at z = 1e-3 is %.6f of its limit, z/(2 sqrt(r))'
      % (bessel1(1e-3)/(1e-3/2)))
  say('    it is real, so it carries no space in or out; its density falls to nothing where J1 does, at z = 3.8317, '
      '7.0156, 10.1735 ..., which far out are pi kappa/u apart, u the escape speed')
  say('    J1 at those: %.1e, %.1e, %.1e' % (bessel1(3.8317059702), bessel1(7.0155866698), bessel1(10.1734681351)))
  say()


def main():
  parser = argparse.ArgumentParser(description='a halo of streams that cross')
  parser.add_argument('--steps', type=int, default=4000, help='steps to each factor of ten of distance in the profile')
  parser.add_argument('--orbit-step', type=float, default=4e-3, help='the engine\'s step for orbits, in radians')
  parser.add_argument('--light-step', type=float, default=4e-3,
                      help='the engine\'s step for light, as a share of the distance from the centre')
  parser.add_argument('--stream-step', type=float, default=2e-3,
                      help='the engine\'s step for the stream, as a share of its time to cross its distance')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'crossingStreams', 'crossingStreams_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(text=''):
    lines.append(text)
    print(text)
  say('integrator: the profile by fourth-order Runge-Kutta, %d and %d steps to each factor of ten of distance; the '
      'engine\'s midpoint rule (engine/metric.py) for orbits (%g and %g of a radian), light (%g, %g and %g of the '
      'distance from the centre) and the stream (%g and %g of its crossing time); Gauss-Legendre integrals with 400 '
      'and 800 points' % (args.steps//2, args.steps, args.orbit_step, args.orbit_step/2, args.light_step,
                          args.light_step/2, args.light_step/4, args.stream_step, args.stream_step/2))
  say()
  algebra(say)
  profile(say, args.steps)
  orbits(say, args.steps, args.orbit_step)
  light(say, args.steps, args.light_step)
  stream(say, args.steps, args.stream_step)
  waves(say, args.steps)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
