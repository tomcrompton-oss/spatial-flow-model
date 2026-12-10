"""
space as one fluid that is dark matter where it is dense and dark energy where it is thin: the rabbit hole page If
Space Were Both. it follows the three pages on space as a real fluid, which took a fluid that keeps its volume, one
that keeps its amount (dark matter's behaviour) and one that keeps its density (dark energy's)

a fluid can do the second when it is squeezed and the third when it is spread. the best known is the generalised
Chaplygin gas (Kamenshchik, Moschella and Pasquier 2001; Bento, Bertolami and Sen 2002), whose density, followed as
its volume V changes, is

  rho^(1 + alpha) = A + B/V^(1 + alpha)

when V is small rho V is kept (its amount, as dust and dark matter keep theirs), and when V is large rho tends to
A^(1/(1 + alpha)) (its density, as dark energy keeps its own). the pressure that goes with it is -A c^2/rho^alpha,
and its speed of sound c_s^2 = -alpha w c^2, w being the pressure over rho c^2. alpha = 0 is dark matter and dark
energy side by side, the standard account; alpha = 1 is the original gas. here the whole of the universe's matter and
dark energy is taken to be this one fluid, A set so that the pressure today is that of the standard account

  1. the fluid. exact (sympy): what the law keeps; the model's rule (space flows at the escape speed from the mass
     inside, u = H r, H^2 = 8 pi G rho/3) gives the push or pull of any such fluid, as general relativity does, from
     how its density changes as it spreads. how much denser each fluid gets when squeezed into half its volume
  2. the universe of it. its age, when it begins to speed up and when its two behaviours are equal, for alpha 0,
     0.2, 0.5 and 1. light sent through its flow and followed by the model's engine (studies/universe_light.py's
     method), against the exact integral; and how bright far supernovae look, against the 40 binned supernovae of
     the Pantheon sample
  3. round the Milky Way. the halo that its flat orbit speed needs, rho = v^2/(4 pi G r^2), made of this fluid: how
     near it is to dust at the Sun, and where the push of its own pressure reaches 1% of the galaxy's pull and all of
     it (where, in the model's terms, it no longer falls freely with the flow)
  4. clumps. a small clump of this fluid, of a given size, from when the universe was a thousandth of its size today
     (with no radiation): the Bardeen potential of one fluid with pressure (Mukhanov, Feldman and Brandenberger
     1992), Phi'' + 3 calH (1 + c_s^2) Phi' + c_s^2 k^2 Phi + [2 calH' + (1 + 3 c_s^2) calH^2] Phi = 0, in conformal
     time; the clump's extra density is k^2 Phi/(4 pi G a^2), so at one size and one time Phi measures it. how big it
     is today, against the standard account, and when pressure first held each size up. the integrator is checked on a
     universe of radiation, where the answer is exact, and on the standard account, against its growth integral
  5. the acceleration that the fluid's thinnest density brings, c sqrt(G rho), against the one at which galaxies'
     halos start to count

prints, and writes logs/unifiedFluid/unifiedFluid_<datetime>/summary.log

run: python3 studies/unified_fluid.py [--step 0.002] [--light-step 0.002]      (needs sympy; about a minute)
--step is part 4's step in the log of the universe's size; --light-step is the engine's step in part 2, as a share of
the time since the Big Bang. each is run again at half of it.

it should give: every sympy check 0; the universe of every alpha speeding up today as fast as the standard account,
the original gas starting to speed up 1 billion years later, and the supernovae fitted by each about equally well
once the pressure today is let free; at the Sun the original gas is dust to a part in 10^10, but its pressure holds
up the Milky Way's halo from about 70,000 parsecs out, and even with alpha 10^-5 from about 560,000; clumps today of
the standard account's size only if alpha is within about 10^-5 of 0 for clumps 100 megaparsecs across and 10^-8
for those that make galaxies, the clumps of the original gas held up by its pressure on every scale below some 20
billion parsecs, and with alpha below 0 clumps that grow without end.
"""
import argparse
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                     #studies/, for the helpers
import numpy as np
import sympy as sp
from engine.metric import MetricCalculator, Spacetime
from engine.logger import LOG_DIR
from engine.constants import G, C, MS
from dark_energy_runs import integral, YEAR, PARSEC, MPC, H0, OMEGA_L
from dark_energy_checks import V_MW, R_MW, KPC
from universe_light import Universe, SUPERNOVAE, fit, follow, GLY, GYR

UNIVERSE = (0.0, 0.2, 0.5, 1.0)                             #part 2's alphas
GALAXY = (1e-5, 1e-3, 0.1, 1.0)                             #part 3's
GROWTH = (-1e-4, 1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 0.1, 1.0)    #part 4's
SIZES = (1.0, 10.0, 100.0)                                  #part 4's clumps: their size (wavelength) today, Mpc
START = 1e-3                                                #part 4 starts when the universe was this share of its size
CRITICAL = 3*H0**2/(8*math.pi*G)                            #the density of the universe today, kg/m^3


class Fluid:
  """the generalised Chaplygin gas as the whole of a flat universe: alpha, and share, the pressure today over -rho c^2
  (dark energy's share of the density, in the standard account); h0 the rate of expansion today"""

  def __init__(self, alpha, share=OMEGA_L, h0=H0):
    self.alpha, self.share, self.h0 = alpha, share, h0

  def sum(self, a):
    """rho^(1 + alpha) over its value today"""
    return self.share + (1 - self.share)*a**(-3*(1 + self.alpha))

  def density(self, a):
    """rho over its value today"""
    return self.sum(a)**(1/(1 + self.alpha))

  def w(self, a):
    """the pressure over rho c^2"""
    return -self.share/self.sum(a)

  def sound2(self, a):
    """the speed of sound squared, over c^2"""
    return -self.alpha*self.w(a)

  def hubble(self, a):
    return self.h0*math.sqrt(self.density(a))

  def thinnest(self):
    """the density it tends to as it spreads without end, kg/m^3"""
    return self.share**(1/(1 + self.alpha))*CRITICAL

  def at(self, ratio):
    """the size at which (1 - share) a^(-3(1 + alpha)) = ratio share"""
    return ((1 - self.share)/(ratio*self.share))**(1/(3*(1 + self.alpha)))

  def time(self, a, n=200):
    """the time since the Big Bang at size a: the integral of da/(a H), taken in s = a^(3/2), in which it is smooth
    down to the Big Bang"""
    return integral(lambda s: (2/3)/(s*self.hubble(s**(2/3))), 0.0, a**1.5, n)

  def reach(self, z, n=200):
    """how far apart today are two places that light reddened by z crosses between: c times the integral of
    da/(a^2 H)"""
    return integral(lambda a: C/(a*a*self.hubble(a)), 1/(1 + z), 1.0, n)

  def bright(self, z):
    return (1 + z)*self.reach(z)


class FluidUniverse(Spacetime):
  """the flow u = H(t) x of a universe made of the fluid, for the engine (as studies/universe_light.py's Universe):
  the size against time is tabled in the log of the size, with H as its slope, and taken between the rows by cubics"""
  static = False

  def __init__(self, fluid, rows=6000, lo=1e-6, hi=1.5):
    self.fluid, self.h0 = fluid, fluid.h0
    self.N = np.linspace(math.log(lo), math.log(hi), rows)
    rates = np.array([fluid.hubble(math.exp(n)) for n in self.N])
    times = [fluid.time(lo)]
    x, w = np.polynomial.legendre.leggauss(8)
    for n0, n1 in zip(self.N[:-1], self.N[1:]):
      mid, half = (n0 + n1)/2, (n1 - n0)/2
      times.append(times[-1] + half*sum(wi/fluid.hubble(math.exp(mid + half*xi)) for xi, wi in zip(x, w)))
    self.t, self.H = np.array(times), rates
    self.age = fluid.time(1.0)

  def describe(self):
    return ('a universe of one fluid, the generalised Chaplygin gas with alpha %g, its pressure today %.3f of -rho c^2: '
            'u = H(t) x' % (self.fluid.alpha, self.fluid.share))

  def logSize(self, t):
    """the log of the size at time t, by cubics between the rows (the value and its slope, H, at each end)"""
    i = min(max(int(np.searchsorted(self.t, t)) - 1, 0), len(self.t) - 2)
    t0, t1 = self.t[i], self.t[i + 1]
    h = t1 - t0
    f = (t - t0)/h
    f2, f3 = f*f, f*f*f
    return ((2*f3 - 3*f2 + 1)*self.N[i] + (f3 - 2*f2 + f)*h*self.H[i] + (-2*f3 + 3*f2)*self.N[i + 1]
            + (f3 - f2)*h*self.H[i + 1])

  def size(self, t):
    return math.exp(self.logSize(t))

  def hubble(self, t):
    return self.fluid.hubble(self.size(t))

  def when(self, z):
    return self.fluid.time(1/(1 + z))

  def flow(self, x, t, region=None):
    return self.hubble(t)*np.asarray(x, dtype=float)


# ---------------------------------------------------------------- 1. the fluid

def fluid(say):
  say('1. the fluid: rho^(1 + alpha) = A + B/V^(1 + alpha) for a volume V followed as it is squeezed or spread, with '
      'pressure p = -A c^2/rho^alpha (c = 1 below)')
  V, A, B, al, a, k = sp.symbols('V A B alpha a kappa', positive=True)
  rho = (A + B*V**(-(1 + al)))**(1/(1 + al))
  p = -A/rho**al
  say('  exact (sympy): the energy in a volume, rho V, changes by the work its pressure does, d(rho V) = -p dV. '
      'd(rho V)/dV + p = %s' % sp.simplify(sp.diff(rho*V, V) + p))
  say('    as V -> 0, rho V -> %s (its amount is kept); as V grows without end, rho -> %s (its density is kept)'
      % (sp.limit((rho*V).subs({al: 1}), V, 0), sp.limit(rho.subs({al: 1}), V, sp.oo)))
  r = rho.subs(V, a**3)
  say('  the universe of it, V going as the size a cubed: a drho/da + 3 (rho + p) = %s'
      % sp.simplify(a*sp.diff(r, a) + 3*(r + p.subs(V, a**3))))
  t, P = sp.symbols('t p')
  density = sp.Function('rho')(t)
  H = sp.sqrt(k*density)                                      #kappa = 8 pi G/3: the model's rule, u = H r
  rate = sp.diff(H, t).subs(sp.diff(density, t), -3*H*(density + P))
  say('  the model\'s rule for any fluid: space flows at the escape speed from the mass inside, u = H r with '
      'H^2 = 8 pi G rho/3. the flow\'s own acceleration, du/dt + u du/dr = (dH/dt + H^2) r, less general '
      'relativity\'s, -(4 pi G/3)(rho + 3p) r, with rho changing as the fluid keeps it: %s'
      % sp.simplify(rate + H**2 + k/2*(density + 3*P)))
  say('  so in the model a fluid\'s push or pull comes from what it keeps as it spreads, and the push of dark energy is '
      'the case where it keeps its density')
  say('  squeezed into half its volume, from a density that is some multiple of the thinnest it can have, its density '
      'is multiplied by:')
  say('    %-34s %s' % ('', '  '.join('%10s' % ('%g x' % m) for m in (1.001, 1.1, 2.0, 10.0, 1000.0))))
  for label, alpha in (('alpha 1, the original gas', 1.0), ('alpha 0.1', 0.1), ('alpha 0, matter and dark energy', 0.0)):
    row = []
    for m in (1.001, 1.1, 2.0, 10.0, 1000.0):
      q = 1 + alpha
      row.append((1 + 2**q*(m**q - 1))**(1/q)/m)          #rho^q = A + 2^q (rho1^q - A), A = 1 (the thinnest)
    say('    %-34s %s' % (label, '  '.join('%10.6f' % v for v in row)))
  say('    (dust doubles at any density, and dark energy stays the same)')
  say()


# ---------------------------------------------------------------- 2. the universe of it

def universe(say, step):
  say('2. a universe made of the fluid, flat, with the rate of expansion today %.1f km/s for each megaparsec and the '
      'pressure today %.3f of -rho c^2, as in the standard account. alpha 0 is the standard account itself'
      % (H0*MPC/1e3, OMEGA_L))
  standard = Universe(H0, OMEGA_L)
  for alpha in UNIVERSE:
    f = Fluid(alpha)
    age, fine = f.time(1.0), f.time(1.0, 400)
    speeding, equal = f.at(2.0), f.at(1.0)        #rho + 3p = 0 where w = -1/3
    say('    alpha %g: age %.4f billion years (with twice the points %.4f); it begins to speed up at %.3f billion years, '
        'when it was %.3f of its size today; its two behaviours are equal at %.3f billion years (%.3f of its size). '
        'H when it was half its size: %.4f of the standard account\'s; the speed of sound today %.3f c'
        % (alpha, age/GYR, fine/GYR, f.time(speeding)/GYR, speeding, f.time(equal)/GYR, equal,
           f.hubble(0.5)/Fluid(0.0).hubble(0.5), math.sqrt(f.sound2(1.0))))
  say('    the standard account\'s age worked out exactly: %.4f billion years' % (standard.age/GYR))
  say('  light sent outward and followed by the model\'s engine until today, in the flow of the original gas (alpha 1), '
      'each step %g of the time since the Big Bang and half that: its reddening against z, and its distance against '
      'the integral of c da/(a^2 H)' % step)
  original = FluidUniverse(Fluid(1.0))
  calc = MetricCalculator(original)
  for z in (0.5, 1.0, 2.0):
    out = []
    for size in (step, step/2):
      p, first, _, _ = follow(calc, 0.0, original.when(z), 1, original.age, size)
      out.append((first/math.hypot(*p.q) - 1, p.pos[0]))
    exact = original.fluid.reach(z)
    say('    z = %g: the engine\'s reddening %.7f (half the step %.7f), %.1e from z; its distance %.5f billion light years '
        '(%.5f), the integral %.5f, ratio - 1 = %.1e (%.1e)'
        % (z, out[0][0], out[1][0], out[1][0]/z - 1, out[0][1]/GLY, out[1][1]/GLY, exact/GLY, out[0][1]/exact - 1,
           out[1][1]/exact - 1))
  say('  how bright far supernovae look, against the %d binned supernovae of the Pantheon sample (statistical errors '
      'alone, the supernovae\'s own brightness fitted; a sum of about %d fits), with the pressure today as the standard '
      'account has it, and with the share that fits best (in steps of 0.005):' % (len(SUPERNOVAE), len(SUPERNOVAE) - 1))
  for alpha in UNIVERSE:
    chi = fit(Fluid(alpha))[0]
    shares = [0.5 + k/200 for k in range(0, 81)]
    chis = [fit(Fluid(alpha, s))[0] for s in shares]
    k = int(np.argmin(chis))
    far = 5*math.log10(Fluid(alpha).bright(1.0)/Fluid(0.0).bright(1.0))
    say('    alpha %g: %.1f; best %.3f, with %.1f. a supernova reddened by 1 is %+.3f magnitudes from the standard '
        'account' % (alpha, chi, shares[k], chis[k], far))
  say('    the standard account by studies/universe_light.py\'s own sums: %.1f' % fit(standard)[0])
  say()


# ---------------------------------------------------------------- 3. round the Milky Way

def galaxy(say):
  say('3. round the Milky Way: the halo its flat orbit speed, %.0f km/s, needs, rho = v^2/(4 pi G r^2), made of the '
      'fluid. the push of its pressure is -dp/dr/(rho + p/c^2) = 2 c_s^2/((1 + w) r), against the pull v^2/r'
      % (V_MW/1e3))
  halo = lambda r: V_MW**2/(4*math.pi*G*r*r)
  for alpha in GALAXY:
    f = Fluid(alpha)
    thin = f.thinnest()
    state = lambda r: -(thin/halo(r))**(1 + alpha)              #w = -A/rho^(1 + alpha), and A = thin^(1 + alpha)
    def ratio(r):
      w = state(r)
      return 2*(-alpha*w)*C*C/((1 + w)*V_MW**2)
    def where(level):
      lo, hi = R_MW/100, 100*MPC
      for _ in range(200):
        mid = math.sqrt(lo*hi)
        lo, hi = (mid, hi) if ratio(mid) < level else (lo, mid)
      return mid
    w = state(R_MW)
    say('    alpha %g: at the Sun the halo is %.3g times the fluid\'s thinnest density, its pressure %.1e of -rho c^2, its '
        'speed of sound %.3g km/s, and its pressure\'s push %.1e of the pull. the push is 1%% of the pull %.0f kpc out, '
        'and all of it %.0f kpc out. the halo falls to the thinnest density %.2f Mpc out'
        % (alpha, halo(R_MW)/thin, -w, math.sqrt(-alpha*w)*C/1e3, ratio(R_MW), where(0.01)/KPC, where(1.0)/KPC,
           V_MW/math.sqrt(4*math.pi*G*thin)/MPC))
  r0 = (G*1.3e12*MS/(H0**2*OMEGA_L))**(1/3)
  say('  for comparison, the zero-gravity radius of the Milky Way as one point of 1.3e12 solar masses is %.2f Mpc, and the '
      'mean density inside it is exactly twice dark energy\'s: %.6f' % (r0/MPC, 1.3e12*MS/(4/3*math.pi*r0**3)/(OMEGA_L*CRITICAL)))
  say()


# ---------------------------------------------------------------- 4. clumps

def propagate(y, b, c, h):
  """y = (Phi, dPhi/dN) after h of Phi'' + b Phi' + c Phi = 0 with b and c held fixed: exact"""
  gamma = b/2
  D = gamma*gamma - c                                        #the roots are -gamma +- sqrt(D)
  if abs(D)*h*h < 1e-4:
    x = D*h*h
    C_, S = 1 + x/2 + x*x/24, h*(1 + x/6 + x*x/120)
  elif D > 0:
    s = math.sqrt(D)
    C_, S = math.cosh(s*h), math.sinh(s*h)/s
  else:
    s = math.sqrt(-D)
    C_, S = math.cos(s*h), math.sin(s*h)/s
  phi, dphi = y
  #exp(M h) = exp(-gamma h) (C + S (M + gamma)), M = [[0, 1], [-c, -b]]
  e = math.exp(-gamma*h)
  return (e*(C_*phi + S*(gamma*phi + dphi)), e*(C_*dphi + S*(-c*phi + (gamma - b)*dphi)))


def potential(coefficients, n0, n1, step):
  """Phi and its slope at n1 from (1, 0) at n0, the coefficients b(N), c(N) taken at the middle of each step; and
  where the term from pressure, c_s^2 (k/calH)^2, first passed 1 (None if it never did)"""
  y, n, crossed = (1.0, 0.0), n0, None
  steps = int(math.ceil((n1 - n0)/step))
  h = (n1 - n0)/steps
  for _ in range(steps):
    b, c, pressure = coefficients(n + h/2)
    if crossed is None and pressure > 1:
      crossed = n
    y = propagate(y, b, c, h)
    n += h
  return y, crossed


def fluidCoefficients(f, wavelength):
  """b(N) and c(N) of the potential's equation in N, the log of the size, for a clump of the fluid of this wavelength
  today (m), and the pressure term c_s^2 (k/calH)^2"""
  k = 2*math.pi/wavelength
  def at(n):
    a = math.exp(n)
    w, s2 = f.w(a), f.sound2(a)
    pressure = s2*(k*C/(a*f.hubble(a)))**2
    return 2.5 - 1.5*w + 3*s2, 3*(s2 - w) + pressure, pressure
  return at


def clumps(say, step):
  say('4. a small clump of the fluid, from when the universe was %g of its size today, Phi = 1 and still. Phi measures '
      'its extra density; the steps are exact for coefficients held fixed, %g of the log of the size, and half that'
      % (START, step))
  #the integrator on a universe of radiation, w = c_s^2 = 1/3: calH = 1/eta, and Phi = 3 (sin x - x cos x)/x^3 with
  #x = k eta/sqrt(3), the growing mode from Phi = 1 at the start
  def radiation(kEta0):
    def at(n):
      x = kEta0*math.exp(n)                                  #k eta grows as a
      return 3.0, x*x/3, x*x/3
    return at
  exact = lambda x: 3*(math.sin(x) - x*math.cos(x))/x**3
  for kEta in (3.0, 30.0, 300.0):
    worst = 0.0
    for size in (step, step/2):
      x0 = 1e-3                                              #start far outside the horizon, where Phi = 1
      (phi, _), _ = potential(radiation(x0), 0.0, math.log(kEta/x0), size)
      worst = abs(phi - exact(kEta/math.sqrt(3)))
    say('    check, a universe of radiation: at k eta = %g Phi is %.6f, exactly %.6f (half the step: out by %.1e)'
        % (kEta, phi, exact(kEta/math.sqrt(3)), worst))
  standard = Fluid(0.0)
  #the standard account: Phi goes as D/a, D the growth integral (5/2)(1 - share) H0^2 H(a) int da/(a H)^3
  growth = lambda a: 2.5*(1 - standard.share)*H0**2*standard.hubble(a)*integral(lambda x: (x*standard.hubble(x))**-3, 1e-9, a, 400)
  expected = (growth(1.0)/1.0)/(growth(START)/START)
  (phi, _), _ = potential(fluidCoefficients(standard, 10*MPC), math.log(START), 0.0, step)
  say('    check, the standard account: Phi today %.6f of its start, by the growth integral %.6f (ratio - 1 = %.1e)'
      % (phi, expected, phi/expected - 1))
  say('  how big each clump is today over the standard account\'s: Phi itself, or, where Phi swings to and fro, the '
      'size of its swing (at half the step in brackets); and the reddening at which pressure first held it up')
  for size in SIZES:
    base, _ = potential(fluidCoefficients(standard, size*MPC), math.log(START), 0.0, step)
    held = (1 - OMEGA_L)*CRITICAL*math.pi/6*(size*MPC)**3/MS
    say('    a clump %g Mpc across today, a ball that holds %.1e solar masses of matter:' % (size, held))
    for alpha in GROWTH:
      f = Fluid(alpha)
      found = []
      for h in (step, step/2):
        (phi, dphi), crossed = potential(fluidCoefficients(f, size*MPC), math.log(START), 0.0, h)
        b, c, pressure = fluidCoefficients(f, size*MPC)(0.0)
        swinging = crossed is not None
        found.append(((math.hypot(phi, dphi/math.sqrt(c)) if swinging else phi)/base[0], crossed))
      (ratio, crossed), (half, _) = found
      if abs(ratio) > 1e6:
        text = '%.1e, growing without end' % ratio
      else:
        text = '%.3g (%.3g)' % (ratio, half)
      say('      alpha %-8g %-34s %s' % (alpha, text, 'pressure never held it up' if crossed is None else
                                          'held up by pressure from z = %.1f' % (math.exp(-crossed) - 1)))
  for alpha in (1e-5, 1.0):
    f = Fluid(alpha)
    say('  alpha %g: the speed of sound today is %.3g c, so pressure holds up every clump smaller than about 2 pi c_s/H0 '
        '= %.3g Mpc today' % (alpha, math.sqrt(f.sound2(1.0)), 2*math.pi*math.sqrt(f.sound2(1.0))*C/H0/MPC))
  say()


# ---------------------------------------------------------------- 5. an acceleration

def acceleration(say):
  say('5. the acceleration that the fluid\'s thinnest density brings with the constant of gravity and the speed of '
      'light, c sqrt(G rho):')
  for alpha in (0.0, 1.0):
    f = Fluid(alpha)
    say('    alpha %g: the thinnest density %.4g kg/m^3, c sqrt(G rho) = %.3g m/s^2' % (alpha, f.thinnest(),
                                                                                    C*math.sqrt(G*f.thinnest())))
  say('  against 1.4e-10 m/s^2, the pull at which galaxies\' halos start to count (the rabbit hole page If Space Piled '
      'Up). nothing in the fluid makes a halo start there')
  say()


def main():
  parser = argparse.ArgumentParser(description='space as one fluid that is dark matter where dense and dark energy where thin')
  parser.add_argument('--step', type=float, default=2e-3, help='part 4: each step in the log of the size')
  parser.add_argument('--light-step', type=float, default=2e-3, help='part 2: each step of the engine, as a share of the time')
  parser.add_argument('--parts', default='12345')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'unifiedFluid', 'unifiedFluid_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(text=''):
    lines.append(text)
    print(text, flush=True)
  say('integrators: part 2, the model\'s engine (MetricCalculator, the momentum step), each step %g of the time since '
      'the Big Bang, and half that; the integrals by Gauss and Legendre\'s rule, with 200 points and 400. part 4, steps '
      'of %g in the log of the size, exact for the coefficients at the middle of each step, and half that'
      % (args.light_step, args.step))
  say()
  for part, run in (('1', lambda: fluid(say)), ('2', lambda: universe(say, args.light_step)), ('3', lambda: galaxy(say)),
                    ('4', lambda: clumps(say, args.step)), ('5', lambda: acceleration(say))):
    if part in args.parts:
      run()
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
