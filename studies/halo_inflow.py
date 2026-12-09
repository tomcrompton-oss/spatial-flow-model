"""
space that piles up, with weight (the rabbit hole page If Space Piled Up; studies/space_as_substance.py part B): is
the inflow a body draws in tied to the body's mass?

a steady inflow F round a body M0 builds the halo M(r) = M0 [1 + (r/rt)^(3/2)]^(2/3), rt = (M0 sqrt(2GM0)/F)^(2/3),
with a flat orbit speed v far out, F = sqrt(2) v^3/G. the model leaves F free. measurement does not: galaxies' flat
speeds and the mass of their stars and gas keep close to one law, the baryonic Tully-Fisher relation.

  1. the model's own relations, exact, and checked by stepping the halo outward. the body's own pull at rt,
     a = G M0/rt^2, ties the three together: v^4 = G M0 a, F = sqrt(2) (G M0 a)^(3/4)/G, the momentum the flow
     carries in each second far out, F sqrt(2) v, is 2 M0 a, and the halo's density at rt times rt is
     a/(2^(1/3) 4 pi G)
  2. the galaxies: McGaugh's 47 gas rich galaxies (2012, table 1), whose masses are mostly gas and so do not
     lean on a guess at what the stars weigh. for each, the inflow its flat speed needs, and the pull a at rt. the
     law between inflow and mass (a straight-line fit in the logs), and how nearly a is one number
  3. rules that would tie the inflow to the mass, each against those galaxies: the seam's (2.6 M H, Dark Energy
     Round a Galaxy), any inflow in proportion to the mass, Bondi's (as the mass squared), the halo starting at
     the same distance, and the halo starting at the same pull, with that pull free and with it set to c H in
     four forms. for each, the typical miss in the flat speed
  4. what a three-quarter power would mean: it cannot be a rule for each piece of matter (the pieces' inflows do
     not add up to the whole's); what it gives for the Sun alone, against the planets' limit; and the
     accelerations that the flow with dark energy has to offer, against the measured pull

  5. if matter uses the space up, so that nothing is added to the body and the halo is steady for good:
     a. by algebra (sympy), Einstein's equations for the model's metric with a flow u(t, r): the flow's speed is the
        escape speed from the mass inside whether the halo is steady or not; a halo of falling dust needs the mass
        inside every sphere to grow by the inflow; a steady halo is instead the gravity of something with a pull
        along the radius as great as its density, through which no energy flows
     b. the pull on a body in the flow, -du/dt + u du/dr. with the mass inside growing it is Newton's, G M(r)/r^2.
        with the flow steady it is G (M - r dM/dr)/r^2, which for the halo is less than the body's own pull
     c. the engine's own orbits in the steady halo's flow, at the two speeds, with the step halved
     d. another rule, in which the mass inside sets the flow's acceleration (Newton's law) and not its speed: a
        steady inflow that arrives with some energy to spare. its orbit speeds, and what fixes them
     and the figures the page quotes for the Milky Way and the Sun
  6. light through the halo of 5d. in the model light is bent by the flow's speed and orbits are held by its
     acceleration, and general relativity needs the two to tell of the same mass
     a. the mass that the shape of space tells of, r u^2/(2G), against the mass the orbits tell of
     b. the angle light turns by, from the exact integral for the flow's own metric, against general relativity
        for ordinary matter with the same orbit speeds; for three halos sized to the Milky Way, each ending where
        its flow starts from rest, with still space beyond
     c. the engine's own light through one of them, with the step halved twice, against the same integral. the
        flow's edge is smoothed for this, since the engine's step cannot cross a flow that starts as a square root

run: python3 studies/halo_inflow.py [--steps 4000] [--orbit-step 0.002] [--light-step 0.004]      (about fifteen
     seconds; needs sympy. --steps is the number of steps in part 1's halo, which is also stepped with twice as
     many, and half the number of steps to each factor of ten of distance in part 5d. --orbit-step is the engine's
     step in part 5c, in radians of the orbit, also run at half. --light-step is the engine's step for light in part
     6c, as a share of the distance from the centre, also run at a half and a quarter. prints, and writes
     logs/haloInflow/haloInflow_<datetime>/summary.log)

it should give: part 1's relations to twelve digits; the inflow going as the mass to the power 0.76 to 0.84; the
pull at rt close to 1.4e-10 m/s^2 in every galaxy, spread by no more than the measurements' own errors; a chi
squared near 1 for the three-quarter power and above 2 for an inflow in proportion to the mass; in part 5, zeros
for the algebra, orbits in the steady halo that stay on their circles at the lower speed and fly out at the flat
speed, and under the other rule an orbit speed that is level to a few parts in a hundred over a hundredfold range
of distance; in part 6, light bent by 1.5 to 2.8 times general relativity's angle in the inner tenth of the halo
and by less than it in the outer two thirds, with the engine within a few parts in 100,000 of the integral.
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
from engine.logger import LOG_DIR
from engine.constants import C, G, MS, GM, AU

YEAR = 365.25*86400
PARSEC = 3.0856776e16
KPC = 1e3*PARSEC
H0 = 67.4e3/(1e6*PARSEC)           #Hubble's constant today, /s (Planck Collaboration 2018)
OMEGA_L = 0.685                    #dark energy's share of the critical density (the same paper)
H_L = H0*math.sqrt(OMEGA_L)        #the rate dark energy alone makes space grow at, /s
V_MW = 229.0e3                     #circular speed at the Sun, m/s (Eilers et al. 2019, ApJ 871, 120)
M_STARS = 5.43e10*MS               #the Milky Way's stars (McMillan 2017, MNRAS 465, 76)
RHO_SATURN = 1.1e-17               #the most dark matter allowed at Saturn's orbit, kg/m^3 (Pitjev and Pitjeva 2013)
R_SATURN = 9.5826*AU
R_SUN_ORBIT = 8.122*KPC            #the Sun's distance from the galaxy's centre (Eilers et al.)
MW_BARYONS = (60.8e9 + 12.2e9)*MS   #the Milky Way's stars and gas (McGaugh et al. 2021, arXiv:2109.03251, table 1)
MW_OUTER = 197.9e3                 #and its orbit speed in its outer parts, m/s (the same table)
M_HOLE = 4.3e6*MS                  #the black hole at the Milky Way's centre (GRAVITY Collaboration 2022)
SEAM = 1.5*math.sqrt(3)            #the seam's inflow is this times M H (studies/dark_energy_checks.py part 3)

#McGaugh 2012, AJ 143, 40 (arXiv:1107.2934), table 1: the 47 gas rich galaxies. name, flat rotation speed and its
#error (km/s), log10 of the mass of the stars and its error, log10 of the mass of the gas and its error (solar
#masses). the mass used is the two together
GAS_RICH = (
  ('DDO 210', 17, 4, 5.88, 0.15, 6.64, 0.20), ('Cam B', 20, 12, 6.99, 0.15, 7.33, 0.20),
  ('UGC 8215', 20, 6, 6.81, 0.15, 7.45, 0.20), ('DDO 183', 25, 3, 7.24, 0.15, 7.54, 0.20),
  ('UGC 8833', 27, 4, 6.94, 0.15, 7.30, 0.20), ('D564-8', 29, 5, 6.76, 0.20, 7.32, 0.13),
  ('DDO 181', 30, 6, 7.26, 0.15, 7.56, 0.20), ('P51659', 31, 4, 6.67, 0.15, 7.85, 0.20),
  ('KK98 246', 35, 6, 7.72, 0.15, 7.93, 0.20), ('UGCA 92', 37, 4, 7.78, 0.15, 8.32, 0.20),
  ('D512-2', 37, 7, 7.58, 0.20, 7.96, 0.06), ('UGCA 444', 38, 5, 7.34, 0.15, 7.75, 0.20),
  ('KK98 251', 38, 5, 7.34, 0.15, 8.02, 0.20), ('UGC 7242', 40, 4, 7.57, 0.15, 7.78, 0.20),
  ('UGC 6145', 41, 4, 7.20, 0.15, 7.56, 0.20), ('NGC 3741', 44, 3, 7.24, 0.15, 8.45, 0.20),
  ('D500-3', 45, 6, 6.97, 0.20, 7.94, 0.05), ('D631-7', 53, 5, 6.88, 0.20, 8.29, 0.15),
  ('DDO 168', 54, 3, 8.07, 0.15, 8.74, 0.20), ('KKH 11', 56, 5, 7.28, 0.15, 7.85, 0.20),
  ('UGC 8550', 58, 3, 8.25, 0.37, 8.46, 0.39), ('D575-2', 59, 7, 7.63, 0.20, 8.62, 0.07),
  ('UGC 4115', 59, 6, 7.77, 0.15, 8.58, 0.20), ('UGC 3851', 60, 5, 8.45, 0.15, 9.09, 0.20),
  ('UGC 9211', 64, 5, 8.12, 0.39, 9.21, 0.41), ('NGC 3109', 66, 3, 7.41, 0.15, 8.79, 0.20),
  ('UGC 8055', 66, 7, 8.09, 0.15, 9.02, 0.20), ('D500-2', 68, 7, 7.41, 0.20, 9.06, 0.05),
  ('IC 2574', 68, 5, 8.94, 0.15, 9.20, 0.20), ('UGC 6818', 72, 6, 9.22, 0.16, 9.28, 0.20),
  ('UGC 4499', 74, 3, 8.75, 0.27, 9.32, 0.29), ('NGC 1560', 77, 3, 8.70, 0.15, 9.23, 0.20),
  ('UGC 8490', 78, 3, 8.36, 0.15, 8.96, 0.20), ('UGC 5721', 79, 3, 8.17, 0.37, 9.05, 0.39),
  ('F565-V2', 83, 8, 8.30, 0.21, 9.04, 0.24), ('F571-V1', 83, 5, 9.00, 0.19, 9.33, 0.22),
  ('IC 2233', 84, 5, 8.96, 0.15, 9.32, 0.20), ('NGC 2915', 84, 10, 7.99, 0.15, 8.78, 0.20),
  ('NGC 5585', 90, 3, 8.98, 0.38, 9.27, 0.40), ('UGC 3711', 95, 3, 8.92, 0.15, 9.01, 0.17),
  ('UGC 6983', 108, 3, 9.53, 0.16, 9.74, 0.20), ('F563-V2', 111, 5, 9.41, 0.17, 9.63, 0.21),
  ('F568-1', 118, 4, 9.50, 0.18, 9.87, 0.22), ('F568-3', 120, 6, 9.62, 0.18, 9.71, 0.22),
  ('F568-V1', 124, 5, 9.38, 0.18, 9.65, 0.22), ('NGC 2403', 134, 3, 9.61, 0.15, 9.77, 0.20),
  ('NGC 3198', 149, 3, 10.12, 0.15, 10.29, 0.20),
)


def haloMass(m0, rt, r):
  """the steady halo's mass inside r"""
  return m0*(1 + (r/rt)**1.5)**(2/3)


def haloByStep(m0, flux, r0, r1, n):
  """M(<r1) from dM/dr = flux/u, u = sqrt(2GM/r), from the exact mass at r0, in n steps of ln r (fourth-order
  Runge-Kutta)"""
  rate = lambda x, m: math.exp(x)*flux/math.sqrt(2*G*m/math.exp(x))
  x, m, h = math.log(r0), haloMass(m0, (m0*math.sqrt(2*G*m0)/flux)**(2/3), r0), math.log(r1/r0)/n
  for _ in range(n):
    a = rate(x, m); b = rate(x + h/2, m + h/2*a); c = rate(x + h/2, m + h/2*b); d = rate(x + h, m + h*c)
    m, x = m + h/6*(a + 2*b + 2*c + d), x + h
  return m


def fit(x, y):
  """the straight line y = a + b x by least squares: (a, b, the root mean square miss)"""
  b, a = np.polyfit(x, y, 1)
  return float(a), float(b), float(np.sqrt(np.mean((y - a - b*x)**2)))


def relations(say, steps):
  say('1. the model\'s own relations, for a body M0 with a steady inflow F')
  m0, v = M_STARS, V_MW
  flux = math.sqrt(2)*v**3/G
  rt = (m0*math.sqrt(2*G*m0)/flux)**(2/3)
  a = G*m0/rt**2                                       #the body's own pull where the halo starts to count
  say('  the Milky Way\'s stars, %.3g solar masses, with a flat speed of %.0f km/s: F = %.1f solar masses a year, rt = '
      '%.3f kpc, and the stars\' own pull at rt is a = G M0/rt^2 = %.3e m/s^2' % (m0/MS, v/1e3, flux/MS*YEAR, rt/KPC, a))
  far = 1e4*rt
  for n in (steps, 2*steps):
    mass = haloByStep(m0, flux, 1e-3*rt, far, n)
    say('    stepped out to 10,000 rt in %d steps: the mass inside is %.9f of the formula\'s, and the orbit speed there '
        '%.6f km/s' % (n, mass/haloMass(m0, rt, far), math.sqrt(G*mass/far)/1e3))
  ut = math.sqrt(2*G*haloMass(m0, rt, rt)/rt)
  rhot = flux/(4*math.pi*rt*rt*ut)
  say('  each of these is 1 if the relation holds:')
  say('    v^4 / (G M0 a): %.12f' % (v**4/(G*m0*a)))
  say('    F / (sqrt(2) (G M0 a)^(3/4)/G): %.12f' % (flux/(math.sqrt(2)*(G*m0*a)**0.75/G)))
  say('    F sqrt(2) v / (2 M0 a), the momentum the flow carries in each second far out, against twice the body\'s mass '
      'times a: %.12f' % (flux*math.sqrt(2)*v/(2*m0*a)))
  say('    density at rt times rt / (a/(2^(1/3) 4 pi G)): %.12f' % (rhot*rt/(a/(2**(1/3)*4*math.pi*G))))
  say('    F v^2 / (sqrt(2) (G M0 a)^(5/4)/G), the energy of motion the flow carries in each second far out, half F times '
      'the square of sqrt(2) v: %.12f' % (flux*v*v/(math.sqrt(2)*(G*m0*a)**1.25/G)))
  say('  so with a fixed a, the mass arriving each second goes as M0 to the power 3/4, its momentum as M0 itself, and its '
      'energy of motion as M0 to the power 5/4. only the momentum is in direct proportion to the mass')
  say('  so a fixed a is the same thing as: flat speed as the fourth root of the mass, inflow as the mass to the power '
      '3/4, and one column of halo, density times distance, where the halo starts to count: a/(2^(1/3) 4 pi G) = %.4g '
      'kg/m^2 for each 1e-10 m/s^2 of a (%.2f solar masses a square parsec)'
      % (1e-10/(2**(1/3)*4*math.pi*G), 1e-10/(2**(1/3)*4*math.pi*G)/MS*PARSEC**2))
  say('  the energy of the Milky Way\'s inflow, F c^2: %.3e W; the inflow equals the mass of the stars every %.2f million '
      'years' % (flux*C*C, m0/flux/YEAR/1e6))
  say()


def galaxies(say):
  say('2. the galaxies: %d gas rich galaxies (McGaugh 2012, table 1)' % len(GAS_RICH))
  v = np.array([g[1] for g in GAS_RICH])*1e3
  m = np.array([10**g[3] + 10**g[5] for g in GAS_RICH])*MS
  flux = math.sqrt(2)*v**3/G
  pull = v**4/(G*m)
  say('  flat speeds from %.0f to %.0f km/s, masses from %.2e to %.2e solar masses (a range of %.0f times)'
      % (v.min()/1e3, v.max()/1e3, m.min()/MS, m.max()/MS, m.max()/m.min()))
  say('  the inflow each flat speed needs, F = sqrt(2) v^3/G: from %.3g to %.3g solar masses a year (%.2e to %.2e W as '
      'F c^2)' % (flux.min()/MS*YEAR, flux.max()/MS*YEAR, flux.min()*C*C, flux.max()*C*C))
  say('    name, flat speed km/s, mass, inflow a year, the pull a at rt (m/s^2), rt (kpc), years for the inflow to equal '
      'the mass:')
  order = np.argsort(m)
  for k in [order[0], order[len(order)//4], order[len(order)//2], order[3*len(order)//4], order[-1]]:
    say('      %-12s %6.1f  %.2e  %9.4g  %.2e  %7.3f  %.2e'
        % (GAS_RICH[k][0], v[k]/1e3, m[k]/MS, flux[k]/MS*YEAR, pull[k], G*m[k]/v[k]**2/KPC, m[k]/flux[k]/YEAR))
  lm, lv, lf = np.log10(m/MS), np.log10(v/1e3), np.log10(flux/MS*YEAR)
  a, b, miss = fit(lm, lf)
  say('  the inflow against the mass, a straight line in the logs (least squares on the inflow): F goes as M to the power '
      '%.3f, with a miss of %.3f in the log (a factor of %.2f)' % (b, miss, 10**miss))
  a2, b2, _ = fit(lf, lm)
  say('    fitted the other way round (least squares on the mass): the power is %.3f. so between %.2f and %.2f'
      % (1/b2, min(b, 1/b2), max(b, 1/b2)))
  say('    the same as the flat speed against the mass: M goes as v to the power %.2f to %.2f'
      % (3/max(b, 1/b2), 3/min(b, 1/b2)))
  la = np.log10(pull)
  say('  the pull at rt, a = v^4/(G M): its middle value %.3e m/s^2, its mean in the log %.3e, with a spread of %.3f in the '
      'log (a factor of %.2f) over a range of %.0f times in mass' % (np.median(pull), 10**la.mean(), la.std(), 10**la.std(),
                                                                    m.max()/m.min()))
  say('    as M = A v^4: A = 1/(G a) = %.1f solar masses for each (km/s)^4 (McGaugh gives 47 +- 6)'
      % (1/(G*10**la.mean())*1e12/MS))
  _, slope, _ = fit(lm, la)
  say('    and a against the mass: it goes as M to the power %.3f' % slope)
  sv = np.array([g[2]/g[1] for g in GAS_RICH])/math.log(10)               #the error in log v
  sm = np.array([math.hypot(10**g[3]*g[4], 10**g[5]*g[6])/(10**g[3] + 10**g[5]) for g in GAS_RICH])   #and in log M
  say('    the published errors: a typical %.3f in the log of the speed and %.3f in the log of the mass, which together '
      'would spread a by %.3f in the log. the spread found is %.3f, so one value of a is all the measurements can show'
      % (math.sqrt(np.mean(sv**2)), math.sqrt(np.mean(sm**2)), math.sqrt(np.mean(16*sv**2 + sm**2)), la.std()))
  say()
  return m, v, sv, sm


def chi2(m, v, sv, sm, power):
  """how well F as M^power fits, with the rule's one constant free: chi squared for each degree of freedom, from
  the miss in log M at each galaxy's speed against its errors in mass and in speed"""
  x = 3/power                                          #M goes as v to this power
  miss, weight = np.log10(m) - x*np.log10(v), 1/(sm**2 + (x*sv)**2)
  miss = miss - np.sum(weight*miss)/np.sum(weight)
  return float(np.sum(weight*miss**2))/(len(m) - 1)


def rules(say, m, v, sv, sm):
  say('3. rules that would tie the inflow to the mass, against those galaxies. each gives F(M), and so a flat speed '
      '(G F/sqrt(2))^(1/3); the miss is the root mean square of log10(measured speed / the rule\'s)')
  lv = np.log10(v)
  speed = lambda flux: (G*flux/math.sqrt(2))**(1/3)
  def score(flux):
    """(the miss as it stands, the miss with the rule's one constant set to do its best, the factor that constant
    has to change the inflow by)"""
    d = lv - np.log10(speed(flux))
    return float(np.sqrt(np.mean(d*d))), float(d.std()), 10**(3*d.mean())
  aBest = 10**np.mean(np.log10(v**4/(G*m)))
  samePull = lambda a: math.sqrt(2)*(G*m*a)**0.75/G
  table = (('the seam\'s, F = 2.598 M H', SEAM*m*H_L, 'M', 3.0),
           ('Bondi\'s, F as M^2 (scaled to a 1e10 solar mass galaxy drawing 1 solar mass a year)',
            (m/(1e10*MS))**2*MS/YEAR, 'M^2', 1.5),
           ('the halo starting at the same distance, rt = 1 kpc', m*np.sqrt(2*G*m)/KPC**1.5, 'M^1.5', 2.0),
           ('the halo starting at the same pull, a = c H (dark energy\'s H)', samePull(C*H_L), 'M^0.75', 4.0),
           ('the same, a = c H0', samePull(C*H0), 'M^0.75', 4.0),
           ('the same, a = c H0/(2 pi)', samePull(C*H0/(2*math.pi)), 'M^0.75', 4.0),
           ('the same, a = c H0/6', samePull(C*H0/6), 'M^0.75', 4.0),
           ('the same, a = %.3e m/s^2, the galaxies\' own' % aBest, samePull(aBest), 'M^0.75', 4.0))
  for name, flux, power, law in table:
    asItIs, best, factor = score(flux)
    say('  %s: F as %s, so M as v^%g. miss %.3f (a factor of %.2f in speed); with its constant at its best, %.3f (a '
        'factor of %.2f), the inflow changed by a factor of %.3g' % (name, power, law, asItIs, 10**asItIs, best, 10**best, factor))
  say('  with the constant free, the miss depends only on the power:')
  for p in (0.5, 0.6, 0.75, 1.0, 1.5, 2.0):
    _, best, _ = score((m/MS)**p)
    say('    F as M^%g (M as v^%.3g): %.3f, a factor of %.2f in speed. chi squared for each degree of freedom, against '
        'the published errors: %.2f' % (p, 3/p, best, 10**best, chi2(m, v, sv, sm, p)))
  powers = np.arange(0.5, 1.2001, 0.001)
  scores = np.array([chi2(m, v, sv, sm, p) for p in powers])
  low = powers[scores <= scores.min() + 1/(len(m) - 1)]
  say('    the power that fits best: %.3f (M as v^%.2f), chi squared %.2f; chi squared stays within 1 of its least, over '
      'all the galaxies, for powers from %.3f to %.3f' % (powers[scores.argmin()], 3/powers[scores.argmin()], scores.min(),
                                                          low.min(), low.max()))
  say('    (a rule that fits as well as the errors allow has a chi squared of about 1 for each degree of freedom. '
      'McGaugh, weighing the errors his own way, gets 0.99 for the fourth power of the speed)')
  say()
  return aBest


def meaning(say, a):
  say('4. what a three-quarter power would mean, with a = %.3e m/s^2' % a)
  inflow = lambda mass: math.sqrt(2)*(G*mass*a)**0.75/G
  n = M_STARS/MS
  say('  it does not add up. the Milky Way\'s stars as one body of %.3g solar masses: %.4g solar masses a year. as that '
      'many Suns, each drawing in its own: %.4g, which is %.0f times as much (the number of pieces to the power 1/4)'
      % (n, inflow(M_STARS)/MS*YEAR, n*inflow(MS)/MS*YEAR, n**0.25))
  say('    an inflow in proportion to the mass adds up, whatever the pieces')
  v = (G*M_STARS*a)**0.25
  say('  the Milky Way\'s stars alone would have a flat speed of %.1f km/s by this rule (measured at the Sun: %.0f km/s, '
      'which needs %.3g solar masses, or a pull of %.3e m/s^2)' % (v/1e3, V_MW/1e3, V_MW**4/(G*a)/MS, V_MW**4/(G*M_STARS)))
  v = (G*MW_BARYONS*a)**0.25
  say('  the Milky Way\'s stars and gas, %.3g solar masses (McGaugh et al. 2021): a flat speed of %.1f km/s by this rule, '
      'against %.1f measured in its outer parts; an inflow of %.0f solar masses a year (%.3e W as F c^2); rt = %.2f kpc'
      % (MW_BARYONS/MS, v/1e3, MW_OUTER/1e3, inflow(MW_BARYONS)/MS*YEAR, inflow(MW_BARYONS)*C*C,
         math.sqrt(G*MW_BARYONS/a)/KPC))
  say('    the inflow its measured outer speed needs: %.0f solar masses a year' % (math.sqrt(2)*MW_OUTER**3/G/MS*YEAR))
  say('  the column of halo where it starts to count, density times rt = a/(2^(1/3) 4 pi G): %.1f solar masses a square '
      'parsec, the same for every body' % (a/(2**(1/3)*4*math.pi*G)/MS*PARSEC**2))
  rt = math.sqrt(GM/a)
  flux = inflow(MS)
  rho = flux/(4*math.pi*R_SATURN**2*math.sqrt(2*GM/R_SATURN))
  say('  the Sun alone: rt = sqrt(GM/a) = %.0f AU (%.4f pc), inflow %.3e solar masses a year, and a density at Saturn\'s '
      'orbit of %.2e kg/m^3: %.3g times the most the planets allow (%.1e, Pitjev and Pitjeva 2013)'
      % (rt/AU, rt/PARSEC, flux/MS*YEAR, rho, rho/RHO_SATURN, RHO_SATURN))
  say('    the galaxy\'s own pull at the Sun, v^2/r, is %.3e m/s^2, %.2f of a: the Sun is nowhere near alone'
      % (V_MW**2/R_SUN_ORBIT, V_MW**2/R_SUN_ORBIT/a))
  say('  the accelerations the flow has to offer:')
  say('    G, c and a mass give only c^4/(G M), which depends on the mass: %.2e m/s^2 for the Sun' % (C**4/GM))
  say('    with dark energy there is c H, dark energy\'s push at the universe\'s horizon, the same for every body: '
      '%.3e m/s^2, %.2f times a' % (C*H_L, C*H_L/a))
  say('    with Hubble\'s constant today, c H0 = %.3e m/s^2, %.2f times a; c H0/(2 pi) = %.3e, %.2f; c H0/6 = %.3e, %.2f'
      % (C*H0, C*H0/a, C*H0/(2*math.pi), C*H0/(2*math.pi)/a, C*H0/6, C*H0/6/a))
  say('    and the pull at the zero-gravity radius, (G M H^4)^(1/3), which depends on the mass: %.2e m/s^2 for the Milky '
      'Way\'s stars' % ((G*M_STARS*H_L**4)**(1/3)))
  say('  the seam\'s inflow, 2.598 M H, as a pull: it gives v^3 = %.3f G M H, so a = v^4/(G M) = %.3f H v, which grows '
      'with the flat speed: %.2e m/s^2 at 20 km/s and %.2e at 200' % (SEAM/math.sqrt(2), SEAM/math.sqrt(2),
                                                                     SEAM/math.sqrt(2)*H_L*20e3, SEAM/math.sqrt(2)*H_L*200e3))
  say()


class HaloFlow(SpecialFlowCalculator):
  """the steady halo's flow round a body m0 with an inflow flux: inward at the escape speed from the mass inside"""

  def __init__(self, m0, flux):
    super().__init__([Body(m0)], order=2)
    self.m0, self.rt = m0, (m0*math.sqrt(2*G*m0)/flux)**(2/3)

  def flow(self, pos, region=None, t=0.0):
    r = math.hypot(pos[0], pos[1])
    return -math.sqrt(2*G*haloMass(self.m0, self.rt, r)/r)*np.asarray(pos, dtype=float)/r


def circuit(calc, r, speed, dt):
  """a body started at (r, 0) moving at speed along y, stepped by the engine until it has gone once round or is 50
  times as far out: (its least and greatest distance over r, the angle turned, the number of steps)"""
  p = Particle()
  p.pos = np.array([r, 0.0])
  calc.initPV(p, np.array([0.0, speed]))
  low = high = r
  turned, steps = 0.0, 0
  while turned < 2*math.pi and high < 50*r:
    old = p.pos.copy()
    calc.move(p, dt)
    steps += 1
    turned += math.atan2(old[0]*p.pos[1] - old[1]*p.pos[0], old[0]*p.pos[0] + old[1]*p.pos[1])
    now = math.hypot(*p.pos)
    low, high = min(low, now), max(high, now)
  return low/r, high/r, turned, steps


def otherRule(energy, per):
  """a steady inflow in which the mass inside sets the flow's acceleration, u du/dr = -G M/r^2, with dM/dr = F/u. in
  units G = M0 = rt = 1, so F = sqrt(2); close in, u^2 = 2/r + energy. stepped outward from r = 1e-4 by fourth-order
  Runge-Kutta, per steps to each factor of ten of distance, to r = 1e4 or to where the flow comes to rest:
  rows of (r, M, u^2)"""
  flux = math.sqrt(2)
  rate = lambda x, s: np.array([math.exp(x)*flux/math.sqrt(s[1]), -2*s[0]/math.exp(x)])
  x, s, h = math.log(1e-4), np.array([1.0, 2e4 + energy]), math.log(10)/per
  rows = [(math.exp(x), s[0], s[1])]
  while x < math.log(1e4):
    a = rate(x, s)
    if (s + h/2*a)[1] <= 0: break
    b = rate(x + h/2, s + h/2*a)
    if (s + h/2*b)[1] <= 0: break
    c = rate(x + h/2, s + h/2*b)
    if (s + h*c)[1] <= 0: break
    d = rate(x + h, s + h*c)
    new = s + h/6*(a + 2*b + 2*c + d)
    if new[1] <= 0: break
    x, s = x + h, new
    rows.append((math.exp(x), s[0], s[1]))
  return np.array(rows)


def usedUp(say, steps, orbitStep):
  import sympy as sp
  from space_as_substance import einstein
  say('5. if matter uses the space up: nothing is added to the body, and the halo is steady for good')
  say('  a. Einstein\'s equations, by algebra, for ds^2 = -dt^2 + (dr + u dt)^2 + r^2 (angles), u(t, r) the inward flow, '
      'with G = c = 1 and m = r u^2/2 (so that u is the escape speed from m). each of these is 0 if the statement holds:')
  t, r = sp.symbols('t r', positive=True)
  u = sp.Function('u', positive=True)(t, r)
  up, g, _, _ = einstein(-u)
  mixed = sp.simplify(up*g)                              #G^mu_nu
  m = r*u**2/2
  say('    the density of energy is that of the mass between the spheres, whatever the flow does in time: '
      'G^t_t + 2 m_r/r^2 = %s' % sp.simplify(mixed[0, 0] + 2*sp.diff(m, r)/r**2))
  say('    energy flows inward through a sphere at the rate the mass inside it grows: G^r_t - 2 m_t/r^2 = %s'
      % sp.simplify(mixed[1, 0] - 2*sp.diff(m, t)/r**2))
  drift = sp.Matrix([1, -u, 0, 0])                       #falling with the flow
  miss = mixed - 2*sp.diff(m, r)/r**2*drift*(g*drift).T  #against dust of the density above, falling with the flow
  grow = sp.solve(sp.Eq(sp.diff(m, t), u*sp.diff(m, r)), sp.diff(u, t))[0]      #du/dt when m_t = u m_r
  dusty = miss.subs(sp.diff(u, t, r), sp.diff(grow, r)).subs(sp.diff(u, t), grow)
  say('    with the mass inside every sphere growing by the inflow, m_t = u m_r, the source is dust falling with the '
      'flow and nothing else: the 16 components of G - 8 pi T are %s' % sorted(set(str(sp.simplify(x)) for x in dusty)))
  still = sp.Function('u', positive=True)(r)
  up, g, _, _ = einstein(-still)
  mixed = sp.simplify(up*g)
  m = r*still**2/2
  say('    with the flow steady, no energy flows through any sphere: G^r_t = %s, G^t_r = %s'
      % (sp.simplify(mixed[1, 0]), sp.simplify(mixed[0, 1])))
  say('    and the source has a pull along the radius (a pressure of -1 times its density): G^r_r - G^t_t = %s; its '
      'pressure sideways is -m_rr/(8 pi r): G^th_th + m_rr/r = %s'
      % (sp.simplify(mixed[1, 1] - mixed[0, 0]), sp.simplify(mixed[2, 2] + sp.diff(m, r, 2)/r)))
  say('    so a steady inflow that has weight is not dust in general relativity, at any distance. the equations hold '
      'for it only with a source that stays where it is and is stretched along the radius')
  say('  b. the pull on a body, -du/dt + u du/dr. growing: G M/r^2. steady: G (M - r dM/dr)/r^2, which for the halo is '
      'G M0/(r^2 (1 + x^1.5)^(1/3)), x = r/rt. the orbit speed, in units of the speed the body alone would give:')
  for x in (0.1, 1.0, 10.0, 100.0):
    lift = 1e-6
    slope = (haloMass(1.0, 1.0, x*(1 + lift)) - haloMass(1.0, 1.0, x*(1 - lift)))/(2*lift*x)
    say('    x = %-5g growing %.4f   steady %.4f (from the halo\'s formula and its slope: %.4f)   and in units of the '
        'flat speed: growing %.4f, steady %.4f'
        % (x, math.sqrt(haloMass(1.0, 1.0, x)), (1 + x**1.5)**(-1/6), math.sqrt(haloMass(1.0, 1.0, x) - x*slope),
           math.sqrt(haloMass(1.0, 1.0, x)/x), math.sqrt(1/(x*(1 + x**1.5)**(1/3)))))
  say('    far out the steady halo\'s orbit speed falls as the distance to the power -3/4, faster than Kepler\'s -1/2')
  say('  c. the engine\'s orbits in the steady halo\'s flow round the Milky Way\'s stars (rt = %.3f kpc), second-order '
      'steps of %g and %g of a radian:' % ((M_STARS*math.sqrt(2*G*M_STARS)/(math.sqrt(2)*V_MW**3/G))**(2/3)/KPC,
                                          orbitStep, orbitStep/2))
  calc = HaloFlow(M_STARS, math.sqrt(2)*V_MW**3/G)
  for x in (0.1, 1.0, 10.0):
    r = x*calc.rt
    steady = math.sqrt(G*M_STARS/(r*(1 + x**1.5)**(1/3)))
    for name, speed in (('the steady pull\'s speed', steady), ('the mass inside\'s speed', math.sqrt(G*haloMass(M_STARS, calc.rt, r)/r))):
      for step in (orbitStep, orbitStep/2):
        low, high, turned, n = circuit(calc, r, speed, step*r/steady)
        say('    x = %-4g %-24s %8.3f km/s, step %g: distance from %.6f to %.6f of the start, %s'
            % (x, name, speed/1e3, step, low, high, 'once round in %d steps' % n if turned >= 2*math.pi else
               'gone after %.2f of a turn' % (turned/(2*math.pi))))
  say('  d. another rule: the mass inside sets the flow\'s acceleration, u du/dr = -G M/r^2 (Newton\'s law for the '
      'flow), with dM/dr = F/u. units G = M0 = rt = 1; close in u^2 = 2/r + E. fourth-order Runge-Kutta, %d and %d steps to '
      'each factor of ten of distance' % (steps//2, steps))
  for energy in (0.0, 3.0, 10.0, 20.0, 30.0, 50.0):
    for per in (steps//2, steps):
      rows = otherRule(energy, per)
      line = '    E = %-3g %5d steps: ' % (energy, per)
      line += 'out to 10,000 and beyond;' if rows[-1, 0] >= 0.999e4 else 'the flow starts from rest at r = %.2f, mass inside %.2f;' % (rows[-1, 0], rows[-1, 1])
      for at in (10, 30, 100, 300, 1000, 3000):
        if at < rows[-1, 0]:
          k = int(np.searchsorted(rows[:, 0], at))
          v2, flow = rows[k, 1]/rows[k, 0], math.sqrt(rows[k, 2])
          line += ' r %g: orbit %.4f, flow %.3f, F/(v^2 u) %.3f |' % (at, math.sqrt(v2), flow, math.sqrt(2)/(v2*flow))
      say(line)
  say('    so under this rule a steady halo pulls, and its orbit speed is level where the halo outweighs the body, with '
      'v^2 = G F/u for a flow of speed u. the inflow and the flow\'s speed are both free')
  say('  the Milky Way\'s figures:')
  a = 10**np.mean([math.log10((g[1]*1e3)**4/(G*(10**g[3] + 10**g[5])*MS)) for g in GAS_RICH])
  rule = math.sqrt(2)*(G*MW_BARYONS*a)**0.75/G
  sun = RHO_SATURN*4*math.pi*R_SATURN**2*math.sqrt(2*GM/R_SATURN)      #the most the planets allow the Sun, kg/s
  for name, mass, flux in (('stars and gas, by the three-quarter rule', MW_BARYONS, rule),
                           ('stars, with 229 km/s at the Sun', M_STARS, math.sqrt(2)*V_MW**3/G)):
    say('    %s: %.0f solar masses a year into %.3g. the inflow equals the mass every %.1f million years, and the '
        'black hole\'s mass every %.0f years. as a share of the mass, %.2e a year, %.0f times what the planets allow '
        'the Sun (%.2e of its mass a year)' % (name, flux/MS*YEAR, mass/MS, mass/flux/YEAR/1e6, M_HOLE/flux/YEAR,
                                              flux/mass*YEAR, flux/mass/(sun/MS), sun/MS*YEAR))
  say()


class NewtonHalo(SpecialFlowCalculator):
  """the steady halo of otherRule, in metres: round a body m0, with rt the unit of distance, from the rows
  (r, M, u^2) that otherRule gives. the flow starts from rest at the edge and space is still beyond it. soften
  (a share of the edge) fades the flow out smoothly from there to the edge, for the engine's step"""

  def __init__(self, rows, m0, rt, soften=None):
    super().__init__([Body(m0)], order=2)
    self.radius, self.inside, self.square = rows[:, 0]*rt, rows[:, 1]*m0, rows[:, 2]*G*m0/rt
    self.edge = self.radius[-1] + self.square[-1]*self.radius[-1]**2/(2*G*self.inside[-1])   #where u^2 reaches 0
    self.total, self.logs, self.soften = self.inside[-1], np.log(self.radius), soften

  def mass(self, r):
    return self.total if r >= self.radius[-1] else float(np.interp(math.log(r), self.logs, self.inside))

  def flow2(self, r):
    """the square of the flow's speed at r"""
    if r >= self.edge:
      return 0.0
    if r >= self.radius[-1]:
      value = 2*G*self.total/self.radius[-1]**2*(self.edge - r)
    else:
      value = float(np.interp(math.log(r), self.logs, self.square))
    if self.soften and r > self.soften*self.edge:
      value *= (1 - ((r - self.soften*self.edge)/((1 - self.soften)*self.edge))**2)**4
    return value

  def flow(self, pos, region=None, t=0.0):
    r = math.hypot(pos[0], pos[1])
    return -math.sqrt(self.flow2(r))*np.asarray(pos, dtype=float)/r

  def clock(self, r):
    """-g_tt of the flow's own metric, 1 - u^2/c^2 (its g_rr is 1 over this)"""
    return 1 - self.flow2(r)/C**2

  def matter(self, r):
    """(-g_tt, g_rr) in general relativity for slow matter with this halo's masses, and so its orbit speeds: the
    potential is the same as the flow's inside the edge, and the body's and halo's together beyond it"""
    if r >= self.edge:
      return 1 - 2*G*self.total/(r*C**2), 1/(1 - 2*G*self.total/(r*C**2))
    return 1 - 2*G*self.total/(self.edge*C**2) - self.flow2(r)/C**2, 1/(1 - 2*G*self.mass(r)/(r*C**2))


def bend(metric, r0, breaks, n, out=None):
  """the angle light turns by in ds^2 = -A dT^2 + B dr^2 + r^2 (angles), metric(r) giving (A, B), with closest
  approach r0: 2 int_0^(pi/2) [sqrt(B) cos(psi)/sqrt((A0 - A)/A + cos^2 psi) - 1] d psi, where r = r0/sin(psi).
  Gauss-Legendre with n points on each stretch between the distances in breaks, where the metric has a corner.
  out: the part of that angle gathered within the distance out of the centre (the integral from asin(r0/out))"""
  a0 = metric(r0)[0]
  x, w = np.polynomial.legendre.leggauss(n)
  start = math.asin(r0/out) if out else 0.0
  cuts = sorted(set([start, math.pi/2] + [math.asin(r0/b) for b in breaks if b > r0 and (not out or b < out)]))
  total = 0.0
  for low, high in zip(cuts[:-1], cuts[1:]):
    for psi, weight in zip(low + (high - low)*(x + 1)/2, (high - low)*w/2):
      a, b = metric(r0/math.sin(psi))
      total += weight*(math.sqrt(b)*math.cos(psi)/math.sqrt((a0 - a)/a + math.cos(psi)**2) - 1)
  return 2*total


def lightTest(say, steps, lightStep):
  say('6. light through the halo of 5d, sized to the Milky Way: the body is its stars and gas, %.3g solar masses, and the '
      'orbit speed at 30 rt is %.1f km/s' % (MW_BARYONS/MS, MW_OUTER/1e3))
  say('  in the model\'s metric, -dt^2 + (dr + u dt)^2, the shape of space is that of a mass r u^2/(2G) inside r, and '
      'the pull on orbits is that of a mass -(r^2/2G) d(u^2)/dr. the second is the first less r times its slope, so '
      'in a steady flow the two agree only where u^2 goes as 1/r, round a body with no halo')
  halos = []
  for energy in (8.0, 9.0, 10.0):
    rows = otherRule(energy, steps)
    k = int(np.searchsorted(rows[:, 0], 30))
    rt = G*MW_BARYONS/(MW_OUTER**2/(rows[k, 1]/rows[k, 0]))
    halos.append((energy, rows, rt, NewtonHalo(rows, MW_BARYONS, rt)))
  say('  a. the mass the shape of space tells of, over the mass the orbits tell of, u^2/(2 v^2):')
  for energy, rows, rt, halo in halos:
    line = '    E = %g (rt %.2f kpc, the flow starts from rest at %.3f Mpc, with %.3g solar masses inside):' \
           % (energy, rt/KPC, halo.edge/KPC/1e3, halo.total/MS)
    for at in (2*KPC, 10*KPC, 30*KPC, 100*KPC, 0.3*halo.edge, 0.6*halo.edge):
      line += ' %.0f kpc: %.2f |' % (at/KPC, halo.flow2(at)/(2*G*halo.mass(at)/at))
    say(line)
  say('  b. the angle light turns by, in radians, from the exact integral with %d points on each stretch (and with %d): the '
      'flow\'s own metric, general relativity for ordinary matter with the same orbit speeds, and the first over the '
      'second. the last figure is the gamma an astronomer would deduce, twice that ratio less 1 (general relativity: 1)'
      % (400, 800))
  for energy, rows, rt, halo in halos:
    say('    E = %g, edge %.3f Mpc:' % (energy, halo.edge/KPC/1e3))
    flowMetric = lambda r: (halo.clock(r), 1/halo.clock(r))
    for at in (2*KPC, 10*KPC, 0.01*halo.edge, 0.03*halo.edge, 0.1*halo.edge, 0.3*halo.edge, 0.6*halo.edge):
      mine = [bend(flowMetric, at, (halo.edge,), n) for n in (400, 800)]
      theirs = [bend(halo.matter, at, (halo.edge,), n) for n in (400, 800)]
      say('      closest approach %7.1f kpc (%.3f of the edge): flow %.4e (%.4e), matter %.4e (%.4e), ratio %.3f, '
          'gamma %.2f; for scale 2 pi v^2/c^2 there is %.3e' % (at/KPC, at/halo.edge, mine[1], mine[0], theirs[1], theirs[0],
                                                               mine[1]/theirs[1], 2*mine[1]/theirs[1] - 1,
                                                               2*math.pi*G*halo.mass(at)/(at*C**2)))
    say('      beyond the edge the model\'s space is still, and light is not bent at all')
  energy, rows, rt, _ = halos[1]
  soft = NewtonHalo(rows, MW_BARYONS, rt, soften=0.5)
  softMetric = lambda r: (soft.clock(r), 1/soft.clock(r))
  say('  c. the engine\'s light through the E = %g halo, its flow faded out smoothly from half the edge to the edge; '
      'second-order steps of %g, %g and %g of the distance from the centre, from 1.2 edges out on one side to 1.2 on '
      'the other, against the integral for the same faded flow:' % (energy, lightStep, lightStep/2, lightStep/4))
  for share in (0.01, 0.03, 0.1, 0.3):
    aim = share*soft.edge
    r0 = aim
    for _ in range(60):
      r0 = aim*math.sqrt(soft.clock(r0))                 #the closest approach of light aimed to miss by aim
    exact = bend(softMetric, r0, (soft.edge, 0.5*soft.edge), 800)
    for step in (lightStep, lightStep/2, lightStep/4):
      p = Particle()
      p.pos = np.array([-1.2*soft.edge, aim])
      soft.initPW(p, np.array([C, 0.0]))
      count = 0
      while p.pos[0] < 1.2*soft.edge:
        soft.move(p, step*math.hypot(*p.pos)/C)
        count += 1
      turned = math.atan2(-p.v[1], p.v[0])
      say('    aimed to miss by %.2f of the edge, step %g: %.5e rad in %d steps; the integral %.5e; ratio - 1 = %.1e'
          % (share, step, turned, count, exact, turned/exact - 1))
  say('  measured, for galaxies that bend light: gamma = 0.97 +- 0.09 at 2 kpc in one galaxy (Collett et al. 2018), and '
      '1.01 +- 0.05 over 53 galaxies (Schwab, Bolton and Rappaport 2010)')
  say()


def main():
  parser = argparse.ArgumentParser(description='space that piles up: is the inflow tied to the mass?')
  parser.add_argument('--steps', type=int, default=4000, help='part 1: the number of steps the halo is stepped out in')
  parser.add_argument('--orbit-step', type=float, default=2e-3, help='part 5: the engine\'s step, in radians of the orbit')
  parser.add_argument('--light-step', type=float, default=4e-3,
                      help='part 6: the engine\'s step for light, as a share of the distance from the centre')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'haloInflow', 'haloInflow_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(text=''):
    lines.append(text)
    print(text)
  say('integrator: part 1 steps the halo outward by fourth-order Runge-Kutta, in %d steps of ln r and in %d; parts 2 to '
      '4 are arithmetic on the galaxies\' table; part 5 uses the engine\'s second-order step, %g and %g of a radian, and '
      'fourth-order Runge-Kutta; part 6 uses the engine\'s second-order step for light, %g, %g and %g of the distance '
      'from the centre, and Gauss-Legendre integrals with 400 and 800 points'
      % (args.steps, 2*args.steps, args.orbit_step, args.orbit_step/2, args.light_step, args.light_step/2, args.light_step/4))
  say()
  relations(say, args.steps)
  m, v, sv, sm = galaxies(say)
  a = rules(say, m, v, sv, sm)
  meaning(say, a)
  usedUp(say, args.steps, args.orbit_step)
  lightTest(say, args.steps, args.light_step)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
