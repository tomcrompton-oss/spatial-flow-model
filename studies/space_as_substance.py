"""
space as a substance: what the flow would be if space were a real fluid of one of three kinds, round one body

the model's flow round one body falls in at the escape speed, u = sqrt(2GM/r), and it converges: every volume of space
followed down the flow shrinks (docs/rabbit-holes/space-conservation.md). a real fluid can answer that in three ways,
and each is worked out here

  A. incompressible: its volume is kept. then div u = 0 outside the body, u = Q/(4 pi r^2), and
       1. with the model's rule (things are carried by space, so they speed up as space does, a = -grad(u^2/2)) the
          pull is 2u^2/r = Q^2/(8 pi^2 r^5): an inverse fifth power. years go as r^3, no circular orbit is stable, and
          a flow set to give the Earth its year passes the speed of light outside the Sun's surface
       2. the Earth, started on its circle 0.1% slow or fast, is followed (fourth-order Runge-Kutta, the step a
          fraction of r/v, and again at half the step) until it reaches the Sun or 100 AU
       3. as a fluid with inertia, two sinks pull each other as the inverse square (each swallows fluid that the
          other has set moving): the force rho Q1 Q2/(4 pi d^2), checked by adding up the pressure and the momentum
          crossing a sphere round one sink. with Q = kappa M that is Newton's law with G = rho kappa^2/(4 pi), but a
          sink moving through the fluid is slowed at the rate rho kappa, and keeping the Earth's orbit for the age of
          the Solar System then needs a flow far faster than light
  B. compressible, its amount kept, so that it piles up as it falls in: rho u r^2 is the same at every r. if that
     density has weight, Einstein's constraint for a flow in flat space is (r u^2)' = 8 pi G rho r^2, so
     u^2 = 2GM(<r)/r with the space's own mass counted in M
       1. exact (sympy): for ds^2 = -dt^2 + (dr - v dt)^2 + r^2 dOmega^2 with v = -sqrt(2m(t,r)/r) and the mass carried
          with the flow (m_t + v m_r = 0), Einstein's tensor is 8 pi G rho n n with rho = m_r/(4 pi r^2): dust falling
          from rest far away, with no pressure, exactly
       2. the steady profile round a body M0: M(<r) = M0 (1 + (r/rt)^1.5)^(2/3), checked against the two equations
          integrated outward (fourth-order Runge-Kutta in ln r, and again at half the step). near the body the
          density goes as r^-1.5 and orbits are Kepler's. far out it goes as r^-2, the orbit speed is flat at
          v = sqrt(G M0/rt), the flow is sqrt(2) v, and the body gains sqrt(2) v^3/G of mass each second
       3. the Milky Way and the Sun: what that inflow, density and flow would be, against what is measured
  C. like dark energy: its density stays the same as its volume changes
       1. exact (sympy): u^2 = 2GM/r + H^2 r^2 in flat space solves Einstein's equations with Lambda = 3H^2/c^2
          (Schwarzschild-de Sitter in Painleve and Gullstrand's form), and so does the flow that is at rest at the
          zero-gravity radius, u^2 = 2GM/r + H^2 r^2 - 3(GMH)^(2/3), with the flow's clocks slowed and space
          stretched along the radius by one constant factor
       2. exact (sympy): a uniform dust, u = H(t) r, needs H' = -1.5 H^2 and H^2 = 8 pi G rho/3 (Friedmann's
          equation); a uniform dark energy has H constant, and the flow's own acceleration is then +H^2 r, outward
       3. the zero-gravity radius r0 = (GM/H^2)^(1/3), the slowest flow sqrt(3) (GMH)^(1/3) and the two horizons, for
          the Sun, the Milky Way and the Local Group

run: python3 studies/space_as_substance.py [--step 0.002]      (needs sympy: pip install sympy; under a minute. --step
     is the orbit's step in part A.2, as a fraction of r/v. prints, and writes
     logs/spaceAsSubstance/spaceAsSubstance_<datetime>/summary.log)

it should give: the Earth 0.1% slow reaches the Sun's surface after 0.71 years, and 0.1% fast passes 100 AU after
23.2 years; the force between two sinks to 9 digits; every sympy check 0; the Milky Way's inflow 4,038 solar masses a
year for 229 km/s; the Sun's zero-gravity radius 111 parsecs.
"""
import argparse
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
import sympy as sp
from engine.logger import LOG_DIR
from engine.constants import C, G, MS, GM, AU

YEAR = 365.25*86400
PARSEC = 3.0856776e16
RSUN = 6.957e8                     #the Sun's radius, m (engine.constants has a round 7e8)
GEV = 1.78266e-27*1e6              #1 GeV/c^2 in each cm^3, as kg/m^3
PLANETS = (('Mercury', 0.3871, 0.2408), ('Venus', 0.7233, 0.6152), ('Earth', 1.0, 1.0), ('Mars', 1.5237, 1.8809),
           ('Jupiter', 5.2029, 11.862), ('Neptune', 30.07, 164.79))   #distance (AU), year (years)
#measured figures the Milky Way and the Sun are compared with, and where each is from
V_MW = 229.0e3                     #circular speed at the Sun, m/s (Eilers et al. 2019, ApJ 871, 120)
R_MW = 8.122e3*PARSEC              #the Sun's distance from the centre that Eilers et al. use
RHO_DM = 0.30                      #local dark matter density, GeV/cm^3 (the same paper)
M_STARS = 5.43e10                  #the Milky Way's stars, solar masses (McMillan 2017, MNRAS 465, 76)
M_VIRIAL = 1.3e12                  #the Milky Way's whole mass, solar masses (the same paper)
M_SGR = 4.30e6                     #the black hole at the centre, solar masses (GRAVITY Collaboration 2022, A&A 657, L12)
AGE = 13.8e9                       #the age of the universe, years
RHO_SATURN = 1.1e-17               #the most dark matter allowed at Saturn's orbit, kg/m^3 (Pitjev and Pitjeva 2013)
R_SATURN = 9.5826*AU
H0 = 67.4e3/(1e6*PARSEC)           #Hubble's constant, 1/s (Planck 2018, 67.4 km/s for each megaparsec)
OMEGA_L = 0.685                    #dark energy's share of the critical density (Planck 2018)
AGE_SOLAR = 4.57e9                 #the age of the Solar System, years


def orbit(speed, step, power=5):
  """the Earth under a pull k/r^power that equals the Sun's at 1 AU, started on its circle at speed times the circle's
  speed; fourth-order Runge-Kutta, each step `step` of r/v. returns (years, where it ended: 'Sun' or '100 AU')"""
  k = GM*AU**(power - 2)

  def rate(s):
    r = math.hypot(s[0], s[1])
    a = -k/r**(power + 1)
    return np.array([s[2], s[3], a*s[0], a*s[1]])

  s = np.array([AU, 0.0, 0.0, speed*math.sqrt(GM/AU)])
  t = 0.0
  while True:
    r = math.hypot(s[0], s[1])
    if r <= RSUN:
      return t/YEAR, 'the Sun'
    if r >= 100*AU:
      return t/YEAR, '100 AU'
    #the last step is cut to land on the Sun's surface, by the speed towards it
    h = step*r/math.hypot(s[2], s[3])
    inward = -(s[0]*s[2] + s[1]*s[3])/r
    if inward > 0:
      h = min(h, max((r - RSUN)/inward, 1e-6))
    k1 = rate(s); k2 = rate(s + h/2*k1); k3 = rate(s + h/2*k2); k4 = rate(s + h*k3)
    s = s + h/6*(k1 + 2*k2 + 2*k3 + k4)
    t += h


def sinkForce(q1, q2, d, rho, radius, n):
  """the force on sink 1 (at the origin) from sink 2 (at d along x), in an incompressible fluid of density rho at rest
  far away: minus the pressure and the momentum crossing a sphere of `radius` round sink 1, added up with n
  Gauss-Legendre points in the polar angle (the flow is the same all round the x axis). Bernoulli: p = -rho u^2/2"""
  xs, ws = np.polynomial.legendre.leggauss(n)          #cos(angle from the x axis)
  total = 0.0
  for mu, w in zip(xs, ws):
    sin = math.sqrt(1 - mu*mu)
    p = np.array([radius*mu, radius*sin])              #a point on the sphere, in the x, y plane
    normal = p/radius
    u = np.zeros(2)
    for q, at in ((q1, np.zeros(2)), (q2, np.array([d, 0.0]))):
      rel = p - at
      u += -q*rel/(4*math.pi*np.linalg.norm(rel)**3)
    pressure = -rho*(u @ u)/2
    #force on what is inside = -(p n + rho u (u.n)) over the surface; only its x part survives
    total += w*2*math.pi*radius**2*(-(pressure*normal[0] + rho*u[0]*(u @ normal)))
  return total


def einstein(v, lapse=1, stretch=1):
  """Einstein's tensor G^mu^nu (upper), the metric and its inverse, for
  ds^2 = -lapse^2 dt^2 + stretch^2 (dr - v dt)^2 + r^2 (dtheta^2 + sin^2 dphi^2), c = 1"""
  t, r, th, ph = X = sp.symbols('t r theta phi', positive=True)
  g = sp.zeros(4)
  g[0, 0] = -lapse**2 + stretch**2*v**2
  g[0, 1] = g[1, 0] = -stretch**2*v
  g[1, 1] = stretch**2
  g[2, 2] = r**2
  g[3, 3] = r**2*sp.sin(th)**2
  gi = sp.simplify(g.inv())
  Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(4))/2
           for c in range(4)] for b in range(4)] for a in range(4)]
  R = sp.zeros(4)
  for b in range(4):
    for c in range(b, 4):
      R[b, c] = R[c, b] = sum(sp.diff(Gam[a][b][c], X[a]) - sp.diff(Gam[a][b][a], X[c])
                              + sum(Gam[a][a][d]*Gam[d][b][c] - Gam[a][c][d]*Gam[d][b][a] for d in range(4))
                              for a in range(4))
  scalar = sum(gi[b, c]*R[b, c] for b in range(4) for c in range(4))
  low = R - g*scalar/2
  return sp.simplify(gi*low*gi), g, gi, X


def haloMass(m0, rt, r):
  """the steady profile's mass inside r, round a body m0, with rt where the space's own mass starts to count"""
  return m0*(1 + (r/rt)**1.5)**(2/3)


def haloByStep(m0, flux, r0, r1, n):
  """M(<r1) from dM/dr = flux/u, u = sqrt(2GM/r), integrated from r0 in n steps of ln r (fourth-order Runge-Kutta)"""
  def rate(x, m):                                  #dM/d(ln r)
    r = math.exp(x)
    return r*flux/math.sqrt(2*G*m/r)
  x, m, h = math.log(r0), haloMass(m0, (m0*math.sqrt(2*G*m0)/flux)**(2/3), r0), math.log(r1/r0)/n
  for _ in range(n):
    k1 = rate(x, m); k2 = rate(x + h/2, m + h/2*k1); k3 = rate(x + h/2, m + h/2*k2); k4 = rate(x + h, m + h*k3)
    m += h/6*(k1 + 2*k2 + 2*k3 + k4)
    x += h
  return m


def main():
  parser = argparse.ArgumentParser(description='space as a substance: incompressible, piling up, or like dark energy')
  parser.add_argument('--step', type=float, default=0.002, help="the orbit's step in part A.2, as a fraction of r/v")
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'spaceAsSubstance', 'spaceAsSubstance_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(text=''):
    print(text)
    lines.append(text)

  # ------------------------------------------------------------------ A: incompressible
  say('A. incompressible space: div u = 0 outside the body, so u = Q/(4 pi r^2)')
  r, M, Q = sp.symbols('r M Q', positive=True)
  model = sp.sqrt(2*M/r)
  say('  the model\'s flow, sqrt(2GM/r): its spreading as a share of (u/r) = %s (it converges); its flux through a '
      'sphere goes as r^%s' % (sp.simplify(-sp.diff(r**2*model, r)/r**2/(model/r)), sp.simplify(sp.diff(sp.log(r**2*model), r)*r)))
  u = Q/(4*sp.pi*r**2)
  say('  u = Q/(4 pi r^2): its spreading = %s; the pull on what it carries, -d(u^2/2)/dr, as a share of (u^2/r) = %s, '
      'which is Q^2/(8 pi^2 r^5)' % (sp.simplify(sp.diff(r**2*u, r)/r**2), sp.simplify(-sp.diff(u**2/2, r)/(u**2/r))))
  q = 2*math.pi*math.sqrt(2*GM*AU**3)               #the Sun's Q that gives the Earth Newton's pull at 1 AU
  uEarth = q/(4*math.pi*AU**2)
  rLight = math.sqrt(q/(4*math.pi*C))
  say('  set to give the Earth its year: Q = %.3e m^3/s; the flow at the Earth is %.2f km/s (the model\'s is %.2f, the '
      'Earth\'s own speed %.2f)' % (q, uEarth/1e3, math.sqrt(2*GM/AU)/1e3, math.sqrt(GM/AU)/1e3))
  say('  the Sun must swallow Q, which is %.2f times its own volume, every second; the model\'s Sun swallows none'
      % (q/(4/3*math.pi*RSUN**3)))
  say('  a clock at rest at the Earth\'s distance runs slow by u^2/(2c^2) = %.3e (the model\'s: %.3e), and that falls '
      'as r^-4 (the model\'s as 1/r)' % (uEarth**2/(2*C*C), GM/AU/(C*C)))
  say('  the flow reaches the speed of light at %.3e m, %.2f of the Sun\'s radius; at the Sun\'s surface it is %.2f c'
      % (rLight, rLight/RSUN, q/(4*math.pi*RSUN**2)/C))
  say('  years go as r^3 (Newton\'s as r^1.5), and the pull as r^-5:')
  for name, a, year in PLANETS:
    say('    %-8s %6.3f AU: a year of %9.4f years (%8.1f days), against %8.4f; the pull is %.4g times Newton\'s'
        % (name, a, a**3, a**3*365.25, year, a**-3))
  say('  a circle under a pull k/r^n is stable only for n < 3: the effective potential L^2/(2r^2) - k/((n-1) r^(n-1)) '
      'has its second slope at the circle (3 - n) v^2/r^2, here %+d v^2/r^2' % (3 - 5))
  say('  A.2 the Earth started on its circle, a little slow or fast (fourth-order Runge-Kutta, each step %g and %g of r/v):'
      % (args.step, args.step/2))
  for speed in (0.999, 0.99, 1.001, 1.01):
    full, half = orbit(speed, args.step), orbit(speed, args.step/2)
    say('    at %.3f of the circle\'s speed it reaches %s after %.4f years (half the step: %.4f)'
        % (speed, full[1], full[0], half[0]))
  say('    under Newton\'s pull the same starts give closed ellipses, whose other end is at 2/(2 - s^2) - 1 of 1 AU '
      'for a start at s of the circle\'s speed: ' + ', '.join('%.4f' % (2/(2 - s*s) - 1) for s in (0.999, 0.99, 1.001, 1.01)))
  say('  A.3 two sinks in a fluid of density rho, at rest far away: force on one, from the pressure and momentum '
      'crossing a sphere round it')
  for q1, q2, d, radius in ((1.0, 1.0, 1.0, 0.3), (2.0, 5.0, 3.0, 0.5), (1.0, 4.0, 1.0, 0.05)):
    exact = 1.3*q1*q2/(4*math.pi*d*d)
    got = sinkForce(q1, q2, d, 1.3, radius, 60), sinkForce(q1, q2, d, 1.3, radius, 120)
    say('    Q1 %g, Q2 %g, apart %g, sphere %g: %.9f towards the other (120 points: %.9f); rho Q1 Q2/(4 pi d^2) = %.9f'
        % (q1, q2, d, radius, got[0], got[1], exact))
  say('    with Q = kappa M for every body, that is Newton\'s law with G = rho kappa^2/(4 pi), and Newton\'s g is rho kappa u')
  say('    a sink moving at v through fluid at rest swallows fluid with none of its motion: it is slowed at rho kappa v,')
  say('    and it gains mass at the same rate, rho kappa of itself each second')
  for lives in (1, 100):
    rate = 1/(lives*AGE_SOLAR*YEAR)                 #rho kappa
    kappa = 4*math.pi*G/rate
    say('    for the Earth to keep its orbit for %d times the Solar System\'s age: rho kappa < %.2e /s, so kappa > %.2e '
        'm^3/(kg s), rho < %.2e kg/m^3, and the Sun\'s flow at the Earth > %.2e m/s = %.2e c'
        % (lives, rate, kappa, rate/kappa, kappa*MS/(4*math.pi*AU**2), kappa*MS/(4*math.pi*AU**2)/C))

  # ------------------------------------------------------------------ B: space that piles up
  say()
  say('B. space whose amount is kept, so that it piles up: rho u r^2 the same at every r')
  say('  round a body, with u = sqrt(2GM/r): rho goes as r^-1.5. as a share of its value at 1 AU from the Sun:')
  say('    ' + ';  '.join('%s %.4g' % (name, (a if a else 1)**-1.5) for name, a in
                          (('the Sun\'s surface', RSUN/AU), ('Mercury', 0.3871), ('the Earth', 1.0), ('Jupiter', 5.2029),
                           ('Neptune', 30.07), ('1,000 AU', 1000.0))))
  t, r_, th, ph = sp.symbols('t r theta phi', positive=True)
  m = sp.Function('m')(t, r_)
  v = -sp.sqrt(2*m/r_)
  Gup, g, gi, X = einstein(v)
  rho = sp.diff(m, r_)/(4*sp.pi*r_**2)
  n = [1, v, 0, 0]                                   #the flow's own observers: n = d_t + v d_r
  carried = {sp.diff(m, t): -v*sp.diff(m, r_)}       #the mass moves with the flow: m_t + v m_r = 0
  carried[sp.diff(m, t, t)] = sp.diff(-v*sp.diff(m, r_), t).subs(carried)
  carried[sp.diff(m, t, r_)] = sp.diff(-v*sp.diff(m, r_), r_)
  worst = 0
  for a in range(4):
    for b in range(a, 4):
      left = sp.simplify((Gup[a, b] - 8*sp.pi*rho*n[a]*n[b]).subs({sp.diff(m, t, t): carried[sp.diff(m, t, t)]})
                         .subs({sp.diff(m, t, r_): carried[sp.diff(m, t, r_)]}).subs({sp.diff(m, t): carried[sp.diff(m, t)]}))
      worst = worst if left == 0 else 1
  say('  B.1 exact: v = -sqrt(2 m(t,r)/r), flat space, the mass carried with the flow. every part of '
      'G^mu^nu - 8 pi rho n^mu n^nu, with rho = m_r/(4 pi r^2): %s' % ('0' if worst == 0 else 'NOT 0'))
  free = sp.simplify(sum(sum(g[a, c]*n[c] for c in range(4))*sum(g[b, d]*n[d] for d in range(4))*Gup[a, b]
                         for a in range(4) for b in range(4)))
  say('      without that assumption, G_nn = %s: Einstein\'s constraint alone gives u^2 = 2 G M(<r)/r' % free)
  say('  B.2 the steady profile round a body M0: M(<r) = M0 (1 + (r/rt)^1.5)^(2/3), rt = (M0 sqrt(2 G M0)/flux)^(2/3)')
  m0, flux = 1.0e41, 3.0e26
  rt = (m0*math.sqrt(2*G*m0)/flux)**(2/3)
  for far in (0.1, 1.0, 10.0, 100.0):
    exact = haloMass(m0, rt, far*rt)
    got = haloByStep(m0, flux, 1e-3*rt, far*rt, 400), haloByStep(m0, flux, 1e-3*rt, far*rt, 800)
    vc2 = G*exact/(far*rt)
    say('    r = %5.1f rt: M = %.9f M0 (integrated: %.9f, half the step %.9f); orbit speed %.4f of the flat speed; '
        'density slope %.3f' % (far, exact/m0, got[0]/m0, got[1]/m0, math.sqrt(vc2/(G*m0/rt)),
                                -1.5 - 0.5*far**1.5/(1 + far**1.5)))
  say('    far out: M = M0 r/rt, the orbit speed v = sqrt(G M0/rt), the flow sqrt(2) v, the density v^2/(4 pi G r^2), '
      'and the inflow of mass sqrt(2) v^3/G')
  say('  B.3 the Milky Way, if its flat rotation curve (%.0f km/s) were made this way:' % (V_MW/1e3))
  inflow = math.sqrt(2)*V_MW**3/G
  perYear = inflow*YEAR/MS
  say('    inflow of mass %.3e kg/s = %.0f solar masses a year; in %.1f billion years, %.2e solar masses'
      % (inflow, perYear, AGE/1e9, perYear*AGE))
  say('    that is %.0f times the Milky Way\'s whole mass (%.1e) and %.1e times its central black hole (%.2e)'
      % (perYear*AGE/M_VIRIAL, M_VIRIAL, perYear*AGE/M_SGR, M_SGR))
  say('    the central black hole\'s mass is one %.0f years\' inflow' % (M_SGR/perYear))
  rtMW = G*M_STARS*MS/V_MW**2
  say('    rt for the stars\' mass (%.2e): %.2f kiloparsecs' % (M_STARS, rtMW/PARSEC/1e3))
  rhoSun = V_MW**2/(4*math.pi*G*R_MW**2)
  say('    density at the Sun (%.3f kpc out), v^2/(4 pi G r^2): %.3e kg/m^3 = %.2f GeV/cm^3 (measured dark matter: %.2f)'
      % (R_MW/PARSEC/1e3, rhoSun, rhoSun/GEV, RHO_DM))
  say('    and it would all be moving towards the centre at sqrt(2) v = %.0f km/s' % (math.sqrt(2)*V_MW/1e3))
  say('  the Sun: no more than %.1e kg/m^3 at Saturn\'s orbit (%.2f AU), where the flow is %.2f km/s'
      % (RHO_SATURN, R_SATURN/AU, math.sqrt(2*GM/R_SATURN)/1e3))
  fluxSun = 4*math.pi*R_SATURN**2*RHO_SATURN*math.sqrt(2*GM/R_SATURN)
  rtSun = (MS*math.sqrt(2*GM)/fluxSun)**(2/3)
  say('    so its inflow is under %.2e kg/s = %.1e solar masses a year, rt is over %.2e m = %.0f parsecs, and its flat '
      'speed under %.1f m/s' % (fluxSun, fluxSun*YEAR/MS, rtSun, rtSun/PARSEC, math.sqrt(GM/rtSun)))
  share = perYear/M_STARS
  say('    if the Sun drew in mass in the proportion the Milky Way would have to (%.2e of its stars\' mass a year), '
      'its inflow would be %.0f times that limit' % (share, share/(fluxSun*YEAR/MS)))
  say('    the space\'s mass inside Saturn\'s orbit is then under %.1e solar masses, and inside the Earth\'s under %.1e'
      % (2/3*fluxSun*R_SATURN/math.sqrt(2*GM/R_SATURN)/MS, 2/3*fluxSun*AU/math.sqrt(2*GM/AU)/MS))

  # ------------------------------------------------------------------ C: space like dark energy
  say()
  say('C. space whose density stays the same as its volume changes, as dark energy\'s does')
  Ms, H = sp.symbols('M H', positive=True)
  for sign, name in ((-1, 'inward'), (1, 'outward')):
    Gup, g, gi, X = einstein(sign*sp.sqrt(2*Ms/r_ + H**2*r_**2))
    say('  C.1 exact: u^2 = 2GM/r + H^2 r^2, %s, flat space: every part of G^mu^nu + 3H^2 g^mu^nu is %s'
        % (name, sp.simplify(Gup + 3*H**2*gi) == sp.zeros(4) and '0' or 'NOT 0'))
  Cc = 3*(Ms*H)**sp.Rational(2, 3)
  E = sp.sqrt(1 - Cc)
  r0 = (Ms/H**2)**sp.Rational(1, 3)
  w2 = 2*Ms/r_ + H**2*r_**2 - Cc                     #the square of the flow that is at rest at r0
  say('      the flow at rest at r0 = (GM/H^2)^(1/3): u^2 = 2GM/r + H^2 r^2 - 3(GMH)^(2/3) is %s at r0, and its slope there is %s'
      % (sp.simplify(w2.subs(r_, r0)), sp.simplify(sp.diff(w2, r_).subs(r_, r0))))
  #checked for GM = 1/50, H = 1/20 (c = 1), where C = 3/100 and r0 = 2. the flow is one smooth function, inward inside
  #r0 and outward outside it: u = H (r - r0) sqrt((r + 2 r0)/r), whose square is the expression above
  mv, hv, rz = sp.Rational(1, 50), sp.Rational(1, 20), 2
  Ev = sp.sqrt(1 - 3*(mv*hv)**sp.Rational(2, 3))
  flow = hv*(r_ - rz)*sp.sqrt(r_ + 2*rz)/sp.sqrt(r_)
  same = sp.simplify(flow**2 - w2.subs({Ms: mv, H: hv}))
  Gup, g, gi, X = einstein(Ev*flow, lapse=Ev, stretch=1/Ev)
  rest = Gup + 3*hv**2*gi
  points = [sp.Rational(a, b) for a, b in ((1, 10), (1, 2), (3, 2), (3, 1), (11, 2), (40, 1))]   #either side of r0
  exact = all(sp.simplify(e.subs({r_: at, X[2]: sp.Rational(7, 10)})) == 0 for e in rest for at in points)
  say('      as one smooth flow, u = H (r - r0) sqrt((r + 2 r0)/r), inward inside r0 and outward outside it (its square '
      'less the expression above: %s),' % same)
  say('      with clocks at sqrt(1 - C) of the far clocks\' rate and space stretched along the radius by 1/sqrt(1 - C), '
      'C = 3(GMH)^(2/3)/c^2:')
  say('      for GM = 1/50, H = 1/20 (C = 3/100, r0 = 2), every part of G^mu^nu + 3H^2 g^mu^nu, in exact arithmetic at '
      'six radii from r0/20 to 20 r0, is %s' % ('0' if exact else 'NOT 0'))
  Ht = sp.Function('H')(t)
  Gup, g, gi, X = einstein(Ht*r_)
  dust = {sp.diff(Ht, t): -sp.Rational(3, 2)*Ht**2}
  n = [1, Ht*r_, 0, 0]
  rhoU = 3*Ht**2/(8*sp.pi)
  left = sp.simplify((Gup - 8*sp.pi*rhoU*sp.Matrix(4, 4, lambda a, b: n[a]*n[b])).subs(dust))
  say('  C.2 exact: u = H(t) r. with H\' = -1.5 H^2 every part of G^mu^nu - 8 pi rho n^mu n^nu, rho = 3H^2/(8 pi G), is %s '
      '(a uniform dust: Friedmann\'s equation)' % ('0' if left == sp.zeros(4) else 'NOT 0'))
  Gup, g, gi, X = einstein(H*r_)
  say('      with H constant every part of G^mu^nu + 3H^2 g^mu^nu is %s (dark energy: de Sitter\'s space)'
      % ('0' if sp.simplify(Gup + 3*H**2*gi) == sp.zeros(4) else 'NOT 0'))
  say('      the acceleration of what the flow carries, u_t + u u_r: dust %s, dark energy %s'
      % (sp.simplify((sp.diff(Ht*r_, t) + Ht*r_*sp.diff(Ht*r_, r_)).subs(dust)), sp.simplify(H*r_*sp.diff(H*r_, r_))))
  hl = H0*math.sqrt(OMEGA_L)
  rhoL = 3*hl*hl/(8*math.pi*G)
  say('  C.3 H0 = %.3e /s (%.1f km/s for each megaparsec), dark energy\'s share %.3f: H = %.3e /s, density %.2e kg/m^3'
      % (H0, H0*1e6*PARSEC/1e3, OMEGA_L, hl, rhoL))
  say('    every volume grows by 3H = %.3e of itself each second, %.1f%% in a billion years; the flow reaches c at '
      'c/H = %.3e m = %.1f billion light years' % (3*hl, 300*hl*YEAR*1e9, C/hl, C/hl/(C*YEAR)/1e9))
  for name, mass in (('the Sun', 1.0), ('the Milky Way', M_VIRIAL), ('the Local Group (2e12)', 2e12), ('the Local Group (4e12)', 4e12)):
    gm = GM*mass
    zero = (gm/hl**2)**(1/3)
    slow = math.sqrt(3)*(gm*hl)**(1/3)
    say('    %-24s zero-gravity radius %.3e m = %.4g parsecs; slowest flow there %.4g m/s; C = %.2e, so a stretch '
        'of %.1e; Schwarzschild radius %.3e m'
        % (name + ':', zero, zero/PARSEC, slow, (slow/C)**2, math.expm1(-0.5*math.log1p(-(slow/C)**2)), 2*gm/C**2))
  for name, a in (('the Earth', 1.0), ('Neptune', 30.07), ('1,000 AU', 1000.0), ('Alpha Centauri (1.3 pc)', 1.3*PARSEC/AU)):
    say('    at %s the outward push H^2 r is %.2e of the Sun\'s pull' % (name, hl*hl*(a*AU)**3/GM))
  lost = 4*math.pi*math.sqrt(2*GM)*AU**1.5
  say('    inside the Earth\'s orbit the Sun\'s flow loses %.3e m^3 of space each second, and dark energy makes %.3e, '
      'one part in %.1e' % (lost, 4*math.pi*hl*AU**3, lost/(4*math.pi*hl*AU**3)))
  say('    dark energy inside the Earth\'s orbit weighs %.2e kg' % (rhoL*4/3*math.pi*AU**3))

  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
