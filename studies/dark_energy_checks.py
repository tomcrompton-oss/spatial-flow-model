"""
space that behaves like dark energy, taken further: the checks and sums behind the rabbit hole pages If Space Were
Dark Energy and Dark Energy Round a Galaxy. it follows studies/space_as_substance.py part C, which found the flow
round a body in dark energy, u^2 = 2GM/r + H^2 r^2, slowest at the zero-gravity radius r0 = (GM/H^2)^(1/3).

  1. the seam. inward flow inside r0 and outward flow outside it, with the same speed either side.
       a. exact (sympy): the sphere r = a, seen from the inward flow's side and from the outward flow's, has the same
          geometry and the same bending in spacetime (its extrinsic curvature). by Israel's junction conditions there
          is then no shell of matter on it: the seamed flow is the same empty spacetime, with the flow's time folded
          at the seam
       b. the flow model's seam crossing (engine/flow.py crossSeam) against that: a body thrown out through the seam
          with a set energy, by the seamed flow, the inward flow and the outward flow. its own clock from 2 rs to
          8 rs is set against the exact integral of dr/sqrt(E^2 - 1 + u^2/c^2), which is the same for all three
       c. the jump at the seam and the space made there, for the Sun and the Milky Way
  2. matter and dark energy together.
       a. exact (sympy): u^2 = 2G m(t,r)/r + H^2 r^2, flowing outward in flat space, with the mass m carried by the
          flow, solves Einstein's equations with dark energy and that matter
       b. a star in a universe of both, all of it starting together: the star sits in an empty hole whose edge moves
          out with the universe (Einstein and Straus's model). when the universe changes from slowing to speeding
          up, and where the hole's edge and the zero-gravity radius are then and now
  3. feeding a halo from the seam. if the space made at the seam had dark energy's density and then piled up as it
     fell in (If Space Piled Up's rule), the halo it would make: the inflow, the mass inside the zero-gravity radius
     and the orbit speeds, against the Milky Way's
  4. the Local Group. the speeds and distances of 30 nearby galaxies (Karachentsev and others 2009, table 1) against
     the flow from rest, the one-way outward flow, a plain Hubble's law, and shells of matter thrown out at the Big
     Bang and slowed by the Group's pull ever since
  5. two bodies. the Milky Way and Andromeda at rest where they are today, with dark energy: the surface where a body
     at rest feels no pull towards or away from their centre of mass; the paths of the flow (first arrivals of
     |grad S| = u, u^2 = 2GM1/d1 + 2GM2/d2 + H^2 r^2, by the fast marching method on a grid); how far that surface is
     from being a surface of equal S, which a seam must be; and where the seam between the two galaxies meets it
  6. the far horizon's glow. light sent inward from just inside the universe's horizon, and outward from just
     outside the hole's, followed by the flow model: how fast its distance from the horizon grows, against the
     flow's slope there, and the temperature that gives (Part 6's method, studies/horizon_peeling.py)

run: python3 studies/dark_energy_checks.py [--step 0.001] [--grid 10]      (needs sympy: pip install sympy; about three
     minutes. --step is part 1's step as a fraction of r/c, and --grid is part 5's grid spacing in kiloparsecs;
     --parts 135 runs only those parts.
     prints, and writes logs/darkEnergyChecks/darkEnergyChecks_<datetime>/summary.log)

it should give: every sympy check 0; the thrown body's clock the same by all three flows, to a part in ten million;
the universe changing from slowing to speeding up at 7.70 billion years; the seam's inflow 2.6 M H, 1/21 of what the
Milky Way's halo needs, and no steady halo; the flow from rest missing the Local Group's galaxies by 72 km/s where
shells thrown out at the Big Bang miss by 31; the seam between the Milky Way and Andromeda meeting the surface of no
pull about 93 degrees round from Andromeda (the marching reads a degree low); the universe's horizon peeling light
away at the rate H.
"""
import argparse
import heapq
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                     #studies/, for the helpers
import numpy as np
import sympy as sp
from engine.flow import Body, Calculator, Particle
from engine.logger import LOG_DIR
from engine.constants import *
from engine.exact import schwarzschildRadius
from space_as_substance import einstein
from dark_energy_runs import DarkEnergyFlow, integral, YEAR, PARSEC, MPC, H0, OMEGA_L, H_REAL, M_GALAXY

HBAR = 1.054571817e-34
KB = 1.380649e-23
KPC = 1e3*PARSEC
AGE = 13.8e9*YEAR                  #the age of the universe
M_STARS = 5.43e10*MS               #the Milky Way's stars (McMillan 2017, MNRAS 465, 76)
RHO_SATURN = 1.1e-17               #the most dark matter allowed at Saturn's orbit, kg/m^3 (Pitjev and Pitjeva 2013)
R_SATURN = 9.5826*AU
V_MW = 229.0e3                     #circular speed at the Sun, m/s (Eilers et al. 2019, ApJ 871, 120)
R_MW = 8.122*KPC                   #the Sun's distance from the centre that Eilers et al. use
M_GROUP = 1.9e12*MS                #the Local Group's mass from its zero-velocity surface (Karachentsev et al. 2009)
M_GROUP_HIGH = 3.17e12*MS          #and from the two galaxies' motion and satellites (van der Marel et al. 2012)
R_ZERO = 0.96*MPC                  #the zero-velocity surface's radius (Karachentsev et al. 2009)
D_M31 = 0.78*MPC                   #Andromeda's distance, as Karachentsev et al. take it (McConnachie 2012: 783 +- 25 kpc)
SHARE_M31 = 0.55                   #Andromeda's share of the Group's mass: the centre of mass is 0.55 of the way to it

MASS = 4e6*MS                      #the strong case's hole, as in studies/dark_energy_runs.py
RS = schwarzschildRadius(MASS)
HUBBLE = C/(10*RS)

#Karachentsev, Kashibadze, Makarov and Tully 2009, MNRAS 393, 1265, table 1: distance from the Local Group's centre
#(Mpc) and speed away from it (km/s). And XVIII, with no measured speed, is left out
GALAXIES = (('WLM', 0.82, -16), ('NGC 55', 2.14, 111), ('ESO 410-005', 1.86, 55), ('ESO 294-010', 1.95, 71),
            ('NGC 300', 2.11, 114), ('NGC 404', 2.82, 195), ('HIZSS 003', 1.79, 101), ('UGC 4879', 1.08, 38),
            ('Leo A', 0.96, -40), ('Sextans B', 1.70, 111), ('NGC 3109', 1.70, 110), ('Antlia', 1.61, 66),
            ('Sextans A', 1.63, 94), ('DDO 99', 2.74, 248), ('IC 3104', 2.61, 171), ('DDO 125', 2.81, 240),
            ('GR 8', 2.39, 136), ('UGC 8508', 2.67, 186), ('KKH 86', 2.90, 209), ('KK 230', 2.26, 126),
            ('DDO 187', 2.43, 172), ('DDO 190', 2.84, 263), ('KKR 25', 1.79, 68), ('IC 4662', 2.74, 145),
            ('Sagittarius DIG', 1.14, 21), ('DDO 210', 0.93, 9), ('IC 5152', 2.08, 75), ('Tucana', 1.09, 11),
            ('UGCA 438', 2.15, 99), ('KKH 98', 2.04, 151))


def christoffel(g, X):
  """the metric's connection, Gamma[a][b][c]"""
  gi = sp.simplify(g.inv())
  return [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                            for d in range(4))/2) for c in range(4)] for b in range(4)] for a in range(4)], gi


# ---------------------------------------------------------------- 1. the seam

def thrown(way, energy, start, end, step):
  """a body thrown outward along a radius with energy E (times m c^2) from start to end, by the flow model in the
  flow way: (its own time, the energy it ends with, whether it crossed a seam)"""
  calc = DarkEnergyFlow(MASS, HUBBLE, way)
  p = Particle()
  p.pos = np.array([start, 0.0])
  b = calc.along(start, calc.region(p.pos))/C
  out = math.sqrt(energy**2 - 1 + b*b)                 #dr/dtau over c
  calc.initPW(p, np.array([C*(out - b*energy)/(energy - b*out), 0.0]))
  first = calc.region(p.pos)
  while p.pos[0] < end*(1 - 1e-13):
    dt = step*p.pos[0]/C
    if p.pos[0] + p.v[0]*dt > end:
      dt = (end - p.pos[0])/p.v[0]
    calc.move(p, dt)
  w, u = p.w[0]/C, p.u[0]/C
  return p.pt, (1 + u*w)/math.sqrt(1 - w*w), calc.region(p.pos) != first


def seam(say, step):
  say('1. the seam: the flow inward inside the zero-gravity radius and outward outside it')
  t, r, th, ph = X = sp.symbols('t r theta phi', positive=True)
  Ms, H = sp.symbols('M H', positive=True)
  sides = []
  for sign in (-1, 1):
    v = sign*sp.sqrt(2*Ms/r + H**2*r**2)
    g = sp.Matrix([[-1 + v**2, -v, 0, 0], [-v, 1, 0, 0], [0, 0, r**2, 0], [0, 0, 0, r**2*sp.sin(th)**2]])
    Gam, gi = christoffel(g, X)
    keep = (0, 2, 3)                                   #the sphere r = a through time: its own coordinates t, theta, phi
    inner = sp.Matrix(3, 3, lambda i, j: g[keep[i], keep[j]])
    bend = sp.Matrix(3, 3, lambda i, j: sp.simplify(-Gam[1][keep[i]][keep[j]]/sp.sqrt(gi[1, 1])))
    sides.append((inner, bend))
  same = sp.simplify(sides[0][0] - sides[1][0]) == sp.zeros(3) and sp.simplify(sides[0][1] - sides[1][1]) == sp.zeros(3)
  say('  1a exact: the sphere r = a from the inward flow\'s side and from the outward flow\'s: the difference of its '
      'geometry, and of its bending in spacetime (K_ab = -Gamma^r_ab/sqrt(g^rr)), is %s at every a' % ('0' if same else 'NOT 0'))
  say('     so no shell of matter is needed there (Israel\'s conditions), wherever the seam is put. the bending: K_tt = %s, '
      'K_theta theta = %s' % (sp.simplify(sides[0][1][0, 0]), sp.simplify(sides[0][1][1, 1])))
  calc = DarkEnergyFlow(MASS, HUBBLE, 'seam')
  energy, start, end = 0.95, 2*RS, 8*RS
  exact = integral(lambda x: 1/math.sqrt(energy**2 - 1 + (calc.speed(x)/C)**2), start, end)/C
  say('  1b a hole of %g solar masses with H = c/(10 rs): the seam is at %.4f rs, where the flow is %.4f c each way, so '
      'the two sides part at %.4f c' % (MASS/MS, calc.r0/RS, calc.speed(calc.r0)/C,
                                        2*calc.speed(calc.r0)/C/(1 + (calc.speed(calc.r0)/C)**2)))
  say('     a body thrown outward with energy %.2f m c^2, from %.0f rs to %.0f rs. its own clock, exactly: %.6f rs/c'
      % (energy, start/RS, end/RS, exact*C/RS))
  for way, name in (('seam', 'the seamed flow'), ('in', 'the inward flow'), ('out', 'the outward flow')):
    own, e, crossed = thrown(way, energy, start, end, step)
    half, eh, _ = thrown(way, energy, start, end, step/2)
    say('     %s: %.6f rs/c (- 1 %.1e; half the step %.1e); its energy at the end %.8f%s'
        % (name, own*C/RS, own/exact - 1, half/exact - 1, e, ', having crossed the seam' if crossed else ''))
  say('  1c the seam for real bodies, with H = %.4e /s:' % H_REAL)
  for name, mass in (('the Sun', MS), ('the Milky Way (1.3e12 solar masses)', M_GALAXY)):
    c = DarkEnergyFlow(mass, H_REAL, 'seam')
    jump = 2*c.speed(c.r0)
    say('     %s: at %.4g pc the flow is %.4g m/s each way, a jump of %.4g m/s; the space made there, 4 pi r0^2 times '
        'the jump, %.3g m^3/s (2 sqrt(3) = %.3f times what dark energy makes in the whole ball inside, 3H times its volume)'
        % (name, c.r0/PARSEC, c.speed(c.r0), jump, 4*math.pi*c.r0**2*jump, jump/(H_REAL*c.r0)))
  say()


# ---------------------------------------------------------------- 2. matter and dark energy together

def together(say):
  say('2. matter and dark energy together')
  t, r, th, ph = sp.symbols('t r theta phi', positive=True)
  H = sp.symbols('H', positive=True)
  #the flow itself is the unknown, v(t, r), and the mass inside r is what Einstein's constraint makes it,
  #m = r (v^2 - H^2 r^2)/2 (G = 1). the mass moving with the flow, m_t + v m_r = 0, is then a rule for v_t
  v = sp.Function('v')(t, r)
  m = r*(v**2 - H**2*r**2)/2
  Gup, g, gi, X = einstein(v)
  rho = sp.diff(m, r)/(4*sp.pi*r**2)
  n = [1, v, 0, 0]                                     #the flow's own observers: n = d_t + v d_r
  vt = sp.solve(sp.diff(m, t) + v*sp.diff(m, r), sp.diff(v, t))[0]
  carried = [(sp.diff(v, t, t), sp.diff(vt, t)), (sp.diff(v, t, r), sp.diff(vt, r)), (sp.diff(v, t), vt)]
  worst = 0
  for a in range(4):
    for b in range(a, 4):
      left = Gup[a, b] + 3*H**2*gi[a, b] - 8*sp.pi*rho*n[a]*n[b]
      for old, new in carried + carried[1:]:
        left = left.subs(old, new)
      worst = worst if sp.simplify(left) == 0 else 1
  say('  2a exact: a flow v(t,r) in flat space, with m = r (v^2 - H^2 r^2)/(2G) the mass inside r, so that v^2 = 2Gm/r + '
      'H^2 r^2, and that mass carried with the flow (v_t = %s). every part of G^mu^nu + 3H^2 g^mu^nu - 8 pi rho n^mu n^nu, '
      'with rho = m_r/(4 pi r^2): %s' % (sp.simplify(vt), '0' if worst == 0 else 'NOT 0'))
  h = H_REAL
  age = 2/(3*h)*math.atanh(math.sqrt(OMEGA_L))
  change = 2/(3*h)*math.asinh(math.sqrt(0.5))
  say('  2b every shell of matter that started at the Big Bang with just the escape speed has r^3 = (2Gm/H^2) sinh^2(3Ht/2), '
      'm the mass inside it. matter spread evenly then has density 3H^2/(8 pi G sinh^2), the same everywhere, and')
  say('     Hubble\'s constant is H coth(3Ht/2). with H = %.4e /s (1/H = %.2f billion years) it is H0 = %.1f km/s/Mpc at '
      't = %.2f billion years: today' % (h, 1/h/YEAR/1e9, H0*MPC/1e3, age/YEAR/1e9))
  say('     each shell\'s acceleration, -Gm/r^2 + H^2 r, is H^2 r (1 - 1/(2 sinh^2)): inward until sinh^2(3Ht/2) = 1/2, '
      't = %.3f billion years, and outward ever after. it changes for every shell at that one moment' % (change/YEAR/1e9))
  say('     a star of mass M in that universe sits in an empty hole it was gathered from, out to the shell with m = M: '
      'the hole\'s edge is at 2^(1/3) r0 sinh^(2/3)(3Ht/2), r0 = (GM/H^2)^(1/3).')
  say('     inside the hole the flow is steady, u^2 = 2GM/r + H^2 r^2, outward; outside it is u = H coth(3Ht/2) r. the '
      'hole\'s edge, in r0:')
  edge = lambda time: 2**(1/3)*math.sinh(1.5*h*time)**(2/3)
  say('       ' + ';  '.join('%s billion years %.3f' % (('%.2f' % (x/YEAR/1e9)).rstrip('0').rstrip('.'), edge(x))
                             for x in (1e9*YEAR, 3e9*YEAR, change, 10e9*YEAR, age, 30e9*YEAR, 60e9*YEAR)))
  for name, mass in (('the Sun', MS), ('the Milky Way (1.3e12 solar masses)', M_GALAXY)):
    r0 = (G*mass/h**2)**(1/3)
    say('     %s: r0 = %.4g pc; the hole\'s edge today %.4g pc, moving out at %.4g km/s'
        % (name, r0/PARSEC, edge(age)*r0/PARSEC, H0*edge(age)*r0/1e3))
  say('     before %.2f billion years the hole\'s edge is inside r0 and there is no zero-gravity radius anywhere; it '
      'appears as the edge crosses r0, and stays at r0 from then on' % (change/YEAR/1e9))
  say()


# ---------------------------------------------------------------- 3. feeding a halo from the seam

def halo(m0, flux, h, n=6000):
  """dM/dr = flux/u, u^2 = 2GM/r + H^2 r^2, from the body out (fourth-order Runge-Kutta in ln r): the radius where
  GM = H^2 r^3 (the zero-gravity radius with the halo counted), the mass inside it, and the density there; and M(r)"""
  r0 = (G*m0/h**2)**(1/3)
  rate = lambda x, mass: flux*math.exp(x)/math.sqrt(2*G*mass/math.exp(x) + (h*math.exp(x))**2)
  x, mass, dx = math.log(1e-6*r0), m0, math.log(1e7)/n
  table = [(math.exp(x), mass)]
  for _ in range(n):
    a = rate(x, mass); b = rate(x + dx/2, mass + a*dx/2); c = rate(x + dx/2, mass + b*dx/2); d = rate(x + dx, mass + c*dx)
    x, mass = x + dx, mass + (a + 2*b + 2*c + d)*dx/6
    table.append((math.exp(x), mass))
  miss = lambda r, mass: G*mass - h*h*r**3
  for (ra, ma), (rb, mb) in zip(table, table[1:]):
    if miss(ra, ma) > 0 >= miss(rb, mb):
      f = miss(ra, ma)/(miss(ra, ma) - miss(rb, mb))
      rz, mz = ra*(rb/ra)**f, ma + f*(mb - ma)
      return rz, mz, flux/(4*math.pi*rz*rz*math.sqrt(2*G*mz/rz + (h*rz)**2)), table
  raise ValueError('no zero-gravity radius found')


def fed(say):
  say('3. a halo fed from the seam: space made at the seam with dark energy\'s density, piling up as it falls in')
  h = H_REAL
  k = 1.5*math.sqrt(3)
  say('  the inflow is dark energy\'s density, 3H^2/(8 pi G), times 4 pi r0^2 times the flow there, sqrt(3) H r0: '
      '(3 sqrt(3)/2) M H = %.4f M H, M being all the mass inside the seam' % k)
  needed = math.sqrt(2)*V_MW**3/G
  say('  the Milky Way\'s flat orbit speed of %.0f km/s needs an inflow of %.0f solar masses a year (If Space Piled Up)'
      % (V_MW/1e3, needed/MS*YEAR))
  for name, mass in (('its whole mass, 1.3e12 solar masses', M_GALAXY), ('its stars alone, 5.43e10 solar masses', M_STARS)):
    flux = k*mass*h
    say('    with %s inside the seam: %.4g solar masses a year, 1/%.0f of that; it would hold a flat speed of '
        '(G flux/sqrt(2))^(1/3) = %.1f km/s' % (name, flux/MS*YEAR, needed/flux, (G*flux/math.sqrt(2))**(1/3)/1e3))
  flux = k*M_STARS*h
  rz, mz, rho, table = halo(M_STARS, flux, h)
  say('  the halo that the stars\' inflow, %.4g solar masses a year, would make, in a steady state (dM/dr = flux/u, '
      'u^2 = 2GM/r + H^2 r^2):' % (flux/MS*YEAR))
  for at in (R_MW, 50*KPC, 200*KPC):
    mass = np.interp(math.log(at), [math.log(r) for r, _ in table], [mm for _, mm in table])
    say('    at %.4g kpc it has added %.3g of the stars\' mass: the orbit speed is %.2f km/s, %.2f more than with the '
        'stars alone' % (at/KPC, mass/M_STARS - 1, math.sqrt(G*mass/at)/1e3,
                         (math.sqrt(G*mass/at) - math.sqrt(G*M_STARS/at))/1e3))
  say('    the zero-gravity radius with the halo counted is at %.1f kpc, %.4f of the stars\' own, and the mass inside it '
      'is %.4f of the stars\'' % (rz/KPC, rz/(G*M_STARS/h**2)**(1/3), mz/M_STARS))
  say('  but the halo adds to the mass inside the seam, and so to the inflow. for a steady inflow of F, the mass inside '
      'the seam M, and the inflow that mass would bring, against F:')
  for f in (k, 5.0, 10.0, 30.0, 100.0, 1000.0):
    rz, mz, _, _ = halo(M_STARS, f*M_STARS*h, h)
    _, mzHalf, _, _ = halo(M_STARS, f*M_STARS*h, h, 12000)
    say('    F = %.4g M0 H: M = %.4f M0 (at twice the steps %.4f); %.4f M H is %.3f F' % (f, mz/M_STARS, mzHalf/M_STARS, k, k*mz/M_STARS/f))
  say('    the inflow the seam brings is always more than the inflow the halo was made by: there is no steady halo')
  say('  and what falls in adds to the body. if it stays, a body\'s mass grows by at least %.4f H = %.3e of itself a year, '
      'doubling every %.2f billion years: %.1f times over in the universe\'s age'
      % (k, k*h*YEAR, math.log(2)/(k*h)/YEAR/1e9, math.exp(k*h*AGE)))
  limit = 4*math.pi*R_SATURN**2*RHO_SATURN*math.sqrt(2*GM/R_SATURN)
  say('    the Sun would take in %.3e solar masses a year. the most that the planets\' orbits allow (the density at '
      'Saturn\'s orbit under %.1e kg/m^3, Pitjev and Pitjeva 2013: If Space Piled Up) is %.2e: this is %.1f times that'
      % (k*h*YEAR, RHO_SATURN, limit/MS*YEAR, k*MS*h/limit))
  say()


# ---------------------------------------------------------------- 4. the Local Group

def shellsToday(gm, h, age):
  """shells thrown out from a point mass at the Big Bang, each with its own energy, in gravity with the push H^2 r:
  where each is after age and how fast it is moving out, [(r, v)] in order of r (fourth-order Runge-Kutta)"""
  def today(energy):
    r = first = 1e-4*(gm*age*age)**(1/3)
    v = math.sqrt(2*gm/r + 2*energy)
    t = (2/3)*r**1.5/math.sqrt(2*gm)                  #the energy does not matter this far in
    rate = lambda r, v: (v, -gm/r**2 + h*h*r)
    while t < age:
      dt = min(2e-3*math.sqrt(r**3/gm), age - t)
      a = rate(r, v); b = rate(r + a[0]*dt/2, v + a[1]*dt/2); c = rate(r + b[0]*dt/2, v + b[1]*dt/2)
      d = rate(r + c[0]*dt, v + c[1]*dt)
      r, v, t = r + (a[0] + 2*b[0] + 2*c[0] + d[0])*dt/6, v + (a[1] + 2*b[1] + 2*c[1] + d[1])*dt/6, t + dt
      if v < 0 and r < first:                           #it has fallen back to the middle already
        return None
    return r, v
  scale = (gm/age)**(2/3)                              #the size of a shell's energy if it is turning round about now
  found = [today(k*scale) for k in np.concatenate([-np.geomspace(2.2, 0.01, 60), np.geomspace(0.01, 30, 60)])]
  return sorted(f for f in found if f)


def localGroup(say):
  say('4. the Local Group: %d galaxies from 0.82 to 2.90 Mpc from its centre (Karachentsev and others 2009, table 1)'
      % len(GALAXIES))
  h = H_REAL
  D = np.array([d for _, d, _ in GALAXIES])*MPC
  V = np.array([v for _, _, v in GALAXIES])*1e3
  rms = lambda model: math.sqrt(float(np.mean((V - model)**2)))/1e3
  def rest(mass):
    r0 = (G*mass/h**2)**(1/3)
    return h*(D - r0)*np.sqrt((D + 2*r0)/D)
  outward = lambda mass: np.sqrt(2*G*mass/D + (h*D)**2)
  base = shellsToday(G*M_GROUP, h, AGE)
  def shells(mass):
    #the same shells for another mass: with H and the age the same, distances and speeds both go as its cube root
    k = (mass/M_GROUP)**(1/3)
    table = [(k*r, k*v) for r, v in base]
    return np.interp(D, [r for r, _ in table], [v for _, v in table]), table
  def best(model):
    masses = np.geomspace(1e10, 2e13, 400)*MS
    scores = [rms(model(mass)) for mass in masses]
    k = int(np.argmin(scores))
    return masses[k], scores[k]
  say('  the measured speeds less each account\'s, root mean square (the galaxies\' own scatter is about 25 km/s):')
  say('    Hubble\'s law, %.1f km/s for each megaparsec: %.1f km/s' % (H0*MPC/1e3, rms(H0*D)))
  for name, mass in (('1.9e12 solar masses', M_GROUP), ('3.17e12 solar masses', M_GROUP_HIGH)):
    r0 = (G*mass/h**2)**(1/3)
    model, table = shells(mass)
    turn = np.interp(0.0, [v for _, v in table], [r for r, _ in table])
    say('    the Group as %s (r0 = %.3f Mpc): the flow from rest %.1f km/s; the outward flow %.1f km/s; shells thrown out '
        'at the Big Bang %.1f km/s, at rest today at %.3f Mpc' % (name, r0/MPC, rms(rest(mass)), rms(outward(mass)),
                                                                  rms(model), turn/MPC))
  mass, score = best(rest)
  say('    the flow from rest at its best: %.3g solar masses (r0 = %.3f Mpc), %.1f km/s' % (mass/MS, (G*mass/h**2)**(1/3)/MPC, score))
  mass, score = best(lambda mm: shells(mm)[0])
  model, table = shells(mass)
  say('    shells thrown out at the Big Bang at their best: %.3g solar masses, %.1f km/s, at rest today at %.3f Mpc '
      '(measured: %.2f Mpc)' % (mass/MS, score, np.interp(0.0, [v for _, v in table], [r for r, _ in table])/MPC, R_ZERO/MPC))
  say('  at set distances, km/s: measured (the mean of the galaxies within 0.25 Mpc), the flow from rest and the shells, '
      'both for 1.9e12 solar masses:')
  r0 = (G*M_GROUP/h**2)**(1/3)
  _, table = shells(M_GROUP)
  for at in (1.0, 1.5, 2.0, 2.5, 2.8):
    near = [v for _, d, v in GALAXIES if abs(d - at) <= 0.25]
    x = at*MPC
    say('    %.1f Mpc: measured %.0f (%d galaxies); from rest %.0f; shells %.0f; Hubble\'s law %.0f'
        % (at, sum(near)/len(near), len(near), h*(x - r0)*math.sqrt((x + 2*r0)/x)/1e3,
           np.interp(x, [r for r, _ in table], [v for _, v in table])/1e3, H0*x/1e3))
  say()


# ---------------------------------------------------------------- 5. two bodies

def march(speed, nz, nr, h, sources):
  """the fast marching method: the first arrival S, |grad S| = speed, on a grid of nz by nr points h apart, from
  sources [(i, j, S)] given their values; first-order upwind differences"""
  S = [[math.inf]*nr for _ in range(nz)]
  known = [[False]*nr for _ in range(nz)]
  heap = []
  for i, j, value in sources:
    S[i][j] = value
    heapq.heappush(heap, (value, i, j))
  while heap:
    value, i, j = heapq.heappop(heap)
    if known[i][j] or value > S[i][j]:
      continue
    known[i][j] = True
    for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
      if not (0 <= a < nz and 0 <= b < nr) or known[a][b]:
        continue
      p = min(S[a - 1][b] if a > 0 and known[a - 1][b] else math.inf, S[a + 1][b] if a < nz - 1 and known[a + 1][b] else math.inf)
      q = min(S[a][b - 1] if b > 0 and known[a][b - 1] else math.inf, S[a][b + 1] if b < nr - 1 and known[a][b + 1] else math.inf)
      f = h*speed[a][b]
      new = min(p, q) + f if abs(p - q) >= f else (p + q + math.sqrt(2*f*f - (p - q)**2))/2
      if new < S[a][b]:
        S[a][b] = new
        heapq.heappush(heap, (new, a, b))
  return np.array(S)


class Pair:
  """two bodies at rest on the z axis, their centre of mass at the origin, with dark energy h; lengths in kpc, speeds
  in km/s"""

  def __init__(self, m1, m2, apart, h, grid, reach):
    self.gm = (G*m1/KPC/1e6, G*m2/KPC/1e6)              #(km/s)^2 kpc
    self.z = (-apart*m2/(m1 + m2)/KPC, apart*m1/(m1 + m2)/KPC)
    self.h = h*KPC/1e3                                  #km/s for each kpc
    self.grid, self.reach = grid, reach
    self.nz, self.nr = int(round(2*reach/grid)) + 1, int(round(reach/grid)) + 1
    self.S = None

  def speed2(self, z, rho):
    return sum(2*gm/np.hypot(z - zb, rho) for gm, zb in zip(self.gm, self.z)) + self.h**2*(z*z + rho*rho)

  def radialPull(self, r, theta):
    """the pull towards the centre of mass at distance r, angle theta from the axis towards body 2, less the push"""
    z, rho = r*math.cos(theta), r*math.sin(theta)
    return sum(gm*((z - zb)*z + rho*rho)/math.hypot(z - zb, rho)**3 for gm, zb in zip(self.gm, self.z))/r - self.h**2*r

  def sidePull(self, r, theta):
    """the pull along the direction of growing theta there"""
    z, rho = r*math.cos(theta), r*math.sin(theta)
    return -sum(gm*((z - zb)*(-math.sin(theta)) + rho*math.cos(theta))/math.hypot(z - zb, rho)**3
                for gm, zb in zip(self.gm, self.z))

  def zeroGravity(self, theta):
    """the distance at which radialPull is 0 along theta, past both bodies"""
    lo, hi = 1.02*max(abs(z) for z in self.z), 20*self.reach
    for _ in range(100):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if self.radialPull(mid, theta) > 0 else (lo, mid)
    return (lo + hi)/2

  def solve(self):
    """S from each body alone, through the whole flow's speed"""
    zs = -self.reach + self.grid*np.arange(self.nz)
    rs = self.grid*np.arange(self.nr)
    Z, R = np.meshgrid(zs, rs, indexing='ij')
    with np.errstate(divide='ignore'):
      speed = np.sqrt(self.speed2(Z, R))
    self.S = []
    for k in (0, 1):
      other = self.gm[1 - k]/abs(self.z[1] - self.z[0])
      steady = 2*other + (self.h*self.z[k])**2            #the rest of u^2 near this body
      near = lambda d: integral(lambda q: 2*math.sqrt(2*self.gm[k] + steady*q*q), 0.0, math.sqrt(d), 40) if d > 0 else 0.0
      sources = [(i, j, near(math.hypot(zs[i] - self.z[k], rs[j]))) for i in range(self.nz) for j in range(self.nr)
                 if math.hypot(zs[i] - self.z[k], rs[j]) <= 4.5*self.grid]
      self.S.append(march(speed.tolist(), self.nz, self.nr, self.grid, sources))
    #the seam is where the two S are equal, each with its own constant, and the constants are set so that it passes
    #through the point between the bodies where their pulls and the push balance (as engine/two_centre.py's does)
    lo, hi = self.z[0] + 1e-6, self.z[1] - 1e-6
    pull = lambda z: -self.gm[0]/(z - self.z[0])**2 + self.gm[1]/(self.z[1] - z)**2 + self.h**2*z
    for _ in range(100):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if pull(mid) < 0 else (lo, mid)
    self.balance = (lo + hi)/2
    self.S[1] = self.S[1] + (self.at(self.S[0], self.balance, 0.0) - self.at(self.S[1], self.balance, 0.0))
    return self

  def at(self, field, z, rho):
    """field on the grid at (z, rho), between the points"""
    x, y = (z + self.reach)/self.grid, rho/self.grid
    i, j = min(int(x), self.nz - 2), min(int(y), self.nr - 2)
    fx, fy = x - i, y - j
    return ((1 - fx)*(1 - fy)*field[i, j] + fx*(1 - fy)*field[i + 1, j] + (1 - fx)*fy*field[i, j + 1]
            + fx*fy*field[i + 1, j + 1])

  def first(self, z, rho):
    return min(self.at(self.S[0], z, rho), self.at(self.S[1], z, rho))

  def seamAngle(self, radius):
    """the angle from the axis (towards body 2) at which the two bodies' S are equal, at radius(theta)"""
    miss = lambda th: (lambda r: self.at(self.S[0], r*math.cos(th), r*math.sin(th))
                       - self.at(self.S[1], r*math.cos(th), r*math.sin(th)))(radius(th))
    lo, hi = 0.02, math.pi - 0.02
    if miss(lo)*miss(hi) > 0:
      return None
    for _ in range(50):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if miss(lo)*miss(mid) > 0 else (lo, mid)
    return (lo + hi)/2


def twoBodies(say, grid):
  m1, m2 = (1 - SHARE_M31)*M_GROUP, SHARE_M31*M_GROUP
  say('5. two bodies: the Milky Way (%.3g solar masses) and Andromeda (%.3g), %.2f Mpc apart, held at rest, with H = %.4e /s'
      % (m1/MS, m2/MS, D_M31/MPC, H_REAL))
  reach = 3200.0
  pair = Pair(m1, m2, D_M31, H_REAL, grid, reach)
  r0 = (G*(m1 + m2)/H_REAL**2)**(1/3)/KPC
  say('  the Milky Way is at %.1f kpc and Andromeda at %+.1f kpc from their centre of mass. one body of their whole mass '
      'would have r0 = %.1f kpc' % (pair.z[0], pair.z[1], r0))
  thetas = [math.radians(a) for a in (0, 30, 60, 90, 120, 150, 180)]
  say('  the surface of no pull towards or away from the centre of mass (where the flow, u^2 = 2GM1/d1 + 2GM2/d2 + H^2 r^2, '
      'is slowest along each line out from the centre), by the angle from Andromeda\'s direction:')
  say('    ' + ';  '.join('%d deg %.1f kpc' % (round(math.degrees(th)), pair.zeroGravity(th)) for th in thetas))
  fine = [math.pi*k/720 for k in range(721)]
  radii = [pair.zeroGravity(th) for th in fine]
  side = max(abs(pair.sidePull(r, th))/(pair.h**2*r) for r, th in zip(radii, fine))
  say('    it is %.1f%% longer along the line through the two than across it. on it a body at rest still feels a pull '
      'sideways, round towards the nearer galaxy, of up to %.3f of dark energy\'s push there' % (100*(max(radii)/min(radii) - 1), side))
  pair.solve()
  values = [pair.first(r*math.cos(th), r*math.sin(th)) for r, th in zip(radii, fine)]
  say('  the flow\'s paths (fast marching on a grid of %g kpc): S, whose slope is the flow, over that surface runs from '
      '%.5g to %.5g kpc km/s, a spread of %.2f%%' % (grid, min(values), max(values), 100*(max(values)/min(values) - 1)))
  #the surface of equal S through the zero-gravity surface's point beyond Andromeda, and how far it is from that surface
  level = values[0]
  def equal(th):
    lo, hi = 0.5*radii[0], min(1.9*radii[0], 0.99*reach)
    for _ in range(60):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if pair.first(mid*math.cos(th), mid*math.sin(th)) < level else (lo, mid)
    return (lo + hi)/2
  gaps = [equal(th)/r - 1 for r, th in zip(radii, fine)]
  say('    the surface of equal S through its point beyond Andromeda is at %.1f kpc across the line and %.1f kpc beyond '
      'the Milky Way, where the surface of no pull is at %.1f and %.1f: they part by up to %.2f%% of the distance'
      % (equal(math.pi/2), equal(math.pi), radii[360], radii[720], 100*max(abs(x) for x in gaps)))
  #the angle between the flow and the surface's own normal
  worst = 0.0
  for k in range(4, 717):
    r, th = radii[k], fine[k]
    z, rho, d = r*math.cos(th), r*math.sin(th), 2*grid
    gz = (pair.first(z + d, rho) - pair.first(z - d, rho))/(2*d)
    gr = (pair.first(z, rho + d) - pair.first(z, max(rho - d, 0.0)))/(d + min(d, rho))
    dr = (radii[k + 4] - radii[k - 4])/(fine[k + 4] - fine[k - 4])
    nz_, nr_ = r*math.cos(th) + dr*math.sin(th), r*math.sin(th) - dr*math.cos(th)     #the surface's normal
    cos = (gz*nz_ + gr*nr_)/(math.hypot(gz, gr)*math.hypot(nz_, nr_))
    worst = max(worst, math.degrees(math.acos(max(-1.0, min(1.0, cos)))))
  say('    the flow crosses the surface of no pull within %.1f degrees of square on' % worst)
  angle = pair.seamAngle(lambda th: pair.zeroGravity(th))
  say('  the seam between the two galaxies, where their S are equal (each with its own constant, set so that the seam '
      'passes through the point of balance between them, %.1f kpc from the Milky Way, %.3f of the way to Andromeda):'
      % (pair.balance - pair.z[0], (pair.balance - pair.z[0])/(pair.z[1] - pair.z[0])))
  if angle is None:
    say('    it does not reach the surface of no pull')
  else:
    r = pair.zeroGravity(angle)
    say('    it meets the surface of no pull on a ring %.1f degrees round from Andromeda\'s direction, %.0f kpc from the '
        'centre of mass: Andromeda\'s side is %.3f of the surface\'s whole angle and the Milky Way\'s %.3f'
        % (math.degrees(angle), r, (1 - math.cos(angle))/2, (1 + math.cos(angle))/2))
  #the same with no dark energy, against the model's exact two-body flow
  bare = Pair(m1, m2, D_M31, 0.0, grid, reach).solve()
  calc = Calculator([Body(m1, x=pair.z[0]*KPC), Body(m2, x=pair.z[1]*KPC)])
  def engineAngle(r):
    lo, hi = 0.02, math.pi - 0.02
    side = lambda th: calc.region(np.array([r*math.cos(th), r*math.sin(th)])*KPC)
    if side(lo) == side(hi):
      return None
    for _ in range(40):
      mid = (lo + hi)/2
      lo, hi = (mid, hi) if side(mid) == side(lo) else (lo, mid)
    return (lo + hi)/2
  say('  a check of the marching, with no dark energy, against the flow model\'s exact two-body flow (engine/two_centre.py): '
      'the angle at which the seam crosses a circle round the centre of mass')
  for r in (600.0, 1000.0, 1500.0, 2500.0):
    a, b = bare.seamAngle(lambda th: r), engineAngle(r)
    say('    %.0f kpc: marching %s, exact %s; with dark energy %s' % (r, *('%.2f deg' % math.degrees(x) if x is not None
        else 'none' for x in (a, b, pair.seamAngle(lambda th: r)))))
  say()


# ---------------------------------------------------------------- 6. the far horizon's glow

def peel(calc, horizon, outward, step=5e-4, eps=1e-6, near=1e-3):
  """light from horizon (1 + eps) outward, or horizon (1 - eps) inward, followed until it is near*horizon from the
  horizon: the rate at which the log of its distance from the horizon grows (a straight-line fit), per second"""
  way = 1 if outward else -1
  p = Particle()
  p.pos = np.array([horizon*(1 + way*eps), 0.0])
  calc.initPW(p, np.array([way*C, 0.0]))
  times, logs = [], []
  while True:
    gap = way*(p.pos[0] - horizon)
    if gap >= near*horizon:
      break
    times.append(p.t)
    logs.append(math.log(gap/horizon))
    calc.move(p, step*gap/abs(p.v[0]))
  return float(np.polyfit(times, logs, 1)[0])


def glow(say):
  say('6. the far horizon\'s glow: how fast light peels away from each horizon (light started a millionth of the '
      'horizon\'s radius from it, followed by the flow model\'s momentum step until a thousandth away, each step moving '
      'it 1/2,000 of its distance from the horizon)')
  h = H_REAL
  alone = DarkEnergyFlow(0.0, h, 'out')
  rate = peel(alone, C/h, False)
  half = peel(alone, C/h, False, step=2.5e-4)
  T = lambda k: HBAR*k/(2*math.pi*KB)
  say('  dark energy alone, u = H r, H = %.4e /s: the horizon is at c/H = %.4e m (%.2f billion light years). light sent '
      'inward from just inside it falls back from it at the rate %.6e /s (- H: %.1e; half the step %.1e)'
      % (h, C/h, C/h/(C*YEAR)/1e9, rate, rate/h - 1, half/h - 1))
  say('    the temperature that rate gives, k T = hbar (rate)/(2 pi): %.4e K; Gibbons and Hawking\'s, hbar H/(2 pi k): %.4e K'
      % (T(rate), T(h)))
  say('  a hole of %g solar masses with H = c/(10 rs), rates in c/rs:' % (MASS/MS))
  for way, name in (('seam', 'the seamed flow'), ('rest', 'the flow from rest')):
    calc = DarkEnergyFlow(MASS, HUBBLE, way)
    for horizon, outward, which in zip(calc.horizons(), (True, False), ('the hole\'s horizon', 'the universe\'s horizon')):
      d = 1e-6*horizon
      slope = abs(calc.along(horizon + d, 0 if outward else 1) - calc.along(horizon - d, 0 if outward else 1))/(2*d)
      x = horizon*(calc.rate if way == 'rest' else 1.0)                        #the circle's radius there
      gravity = abs(calc.hubble**2*x - calc.gm/x**2)/C                         #the surface gravity over c, far clocks' time
      rate = peel(calc, horizon, outward)
      say('    %s, %s (%.4f rs): light peels away at %.6f (the flow\'s slope there %.6f, - 1 %.1e). |H^2 r - GM/r^2|/c '
          'is %.6f, and over sqrt(1 - C) %.6f' % (name, which, horizon/RS, rate*RS/C, slope*RS/C, rate/slope - 1,
                                                 gravity*RS/C, gravity/calc.rate*RS/C))
  say('    so the seamed flow gives each horizon the temperature of the plain surface gravity, and the flow from rest '
      'gives Bousso and Hawking\'s (1996), which is 1/sqrt(1 - C) = %.4f times higher' % (1/DarkEnergyFlow(MASS, HUBBLE).rate))
  for name, mass in (('the Sun', MS), ('the Milky Way (1.3e12 solar masses)', M_GALAXY)):
    say('    for %s the two differ by C/2 = %.2e' % (name, DarkEnergyFlow(mass, h).dip/2))
  say()


def main():
  parser = argparse.ArgumentParser(description='space that behaves like dark energy, taken further')
  parser.add_argument('--step', type=float, default=1e-3, help='part 1: each step is this fraction of r/c')
  parser.add_argument('--grid', type=float, default=10.0, help='part 5: the grid\'s spacing, kpc')
  parser.add_argument('--parts', default='123456', help='which parts to run')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'darkEnergyChecks', 'darkEnergyChecks_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(text=''):
    lines.append(text)
    print(text, flush=True)
  say('integrators: parts 1 and 6, the flow model\'s momentum step (SpecialFlowCalculator, second order), part 1 at %g r/c a '
      'step and at half that; parts 3 and 4, fourth-order Runge-Kutta; part 5, first-order fast marching on a %g kpc grid'
      % (args.step, args.grid))
  say()
  for part, run in (('1', lambda: seam(say, args.step)), ('2', lambda: together(say)), ('3', lambda: fed(say)),
                    ('4', lambda: localGroup(say)), ('5', lambda: twoBodies(say, args.grid)), ('6', lambda: glow(say))):
    if part in args.parts:
      run()
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
