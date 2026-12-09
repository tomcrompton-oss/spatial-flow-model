"""
one body in dark energy, in the flow model: runs to watch, for the rabbit hole pages If Space Were Dark Energy and
Dark Energy Round a Galaxy.

round a body of mass M in dark energy that makes space grow at the rate H, the flow of space has
u^2 = 2GM/r + H^2 r^2 (Schwarzschild-de Sitter's spacetime in Painleve and Gullstrand's form, exact: see
studies/space_as_substance.py part C). it is slowest at the zero-gravity radius r0 = (GM/H^2)^(1/3), and it reaches c
twice: at the black hole's horizon and at the universe's. DarkEnergyFlow is that flow, four ways:
  'in'    inward everywhere
  'out'   outward everywhere
  'seam'  inward inside r0 and outward outside it, the two meeting at a seam at r0 (the same spacetime again: see
          studies/dark_energy_checks.py part 1)
  'rest'  the flow that starts from rest at r0, u = H (r - r0) sqrt((r + 2 r0)/r), inward inside and outward outside
          with no seam. its space is stretched along the radius by 1/sqrt(1 - C), C = 3(GMH)^(2/3)/c^2, so here
          distance is measured along the radius with a ruler, rho = r/sqrt(1 - C), and the flow in that distance is
          u/sqrt(1 - C). along a radius that is exactly the flow model again (flat, with time the flow's own); off the
          radius it is not, since a circle of ruler radius rho is only 2 pi rho sqrt(1 - C) round. so 'rest' is for
          motion straight in and out only

1. two horizons at once. a hole of 4 million solar masses, with dark energy made strong enough to put the universe's
   horizon ten Schwarzschild radii away (H = c/(10 rs)): then r0 = 3.68 rs, the hole's horizon is at 1.0103 rs and
   the universe's at 9.4565 rs. for the 'seam' flow and for the 'rest' flow: two fallers moving with the space from
   just inside and just outside r0, light sent outward from near the hole and light sent inward from far out. each is
   followed by the flow model (SpecialFlowCalculator, the momentum step) and its time to where it ends is set against
   the exact integral of dr/(u + w)
2. orbits round a galaxy. the Milky Way as one point of 1.3e12 solar masses (McMillan 2017) in the real dark energy
   (H = H0 sqrt(0.685), H0 = 67.4 km/s/Mpc, Planck 2018), the 'in' flow: r0 = 1.216 Mpc. a circle at 0.5 r0; a circle
   at 0.8 r0 started 1% fast and 1% slow (no circle further out than 0.63 r0 is steady); and bodies let go at rest at
   0.97 r0 and 1.03 r0. each is set against Newton's gravity with the push H^2 r added, stepped directly. and an oval
   orbit of half-width 0.2 r0, whose turning (precession) is set against Kerr, Hauck and Mashhoon's formula (2003),
   3 pi (a/r0)^3 sqrt(1 - e^2) each orbit

writes logs/darkEnergyRuns/darkEnergyRuns_<datetime>/: a csv and log for each path, three sets of viewer files
(darkEnergyRuns_seam, darkEnergyRuns_rest, darkEnergyRuns_orbits .full.json, each with its backgrounds file) and
summary.log

run: python3 studies/dark_energy_runs.py [--step 0.001] [--orbit-step 0.001]     (about a minute; then
     python3 scripts/publish_run.py logs/darkEnergyRuns/darkEnergyRuns_<datetime>)
--step is each step of part 1 as a fraction of r/c, --orbit-step each step of part 2 as a fraction of an orbit's
radian. every path is run again at half its step.

it should give: the horizons at 1.0103 and 9.4565 rs; every path's time in part 1 within a part in a million of the
exact one; a circle at 0.5 r0 taking 41.6 billion years; the oval orbit of half-width 0.2 r0 turning by 4.4 degrees
an orbit, 7% more than the formula's 4.1.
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
from engine.constants import *
from engine.exact import schwarzschildRadius
from engine.backgrounds import Backgrounds, Frame, polar, LOG_LINE as BACKGROUNDS_LINE
from part1_examples import write
from two_body_escapes import writeViewerFiles

YEAR = 365.25*86400
PARSEC = 3.0856776e16
MPC = 1e6*PARSEC
H0 = 67.4e3/MPC                    #Hubble's constant today, /s (Planck Collaboration 2018)
OMEGA_L = 0.685                    #dark energy's share of the critical density (the same paper)
H_REAL = H0*math.sqrt(OMEGA_L)     #the rate dark energy alone makes space grow at, /s
M_GALAXY = 1.3e12*MS               #the Milky Way's whole mass (McMillan 2017, MNRAS 465, 76)

MASS = 4e6*MS                      #part 1's hole
RS = schwarzschildRadius(MASS)
HUBBLE = C/(10*RS)                 #part 1's dark energy: the flow of space alone would reach c at 10 rs
COLUMNS = ['t', 'pt', 'pos_x', 'pos_y', 'v_x', 'v_y']
BLUE, ORANGE, GREEN, PURPLE, GOLD = '#2a78d6', '#eb6834', '#1baf7a', '#8a5cd8', '#d6a21e'
CONE_PREFS = {'mode': 'time', 'ctTime': True, 'unit': 5, 'showYValues': False, 'showFlowLines': True, 'showCones': True,
              'showFlow': False, 'showBodies': True, 'showSchwarzschild': False, 'showPathLegend': True,
              'showFieldKey': False, 'replaySpeed': '5'}
ORBIT_PREFS = {'unit': 7, 'showFlow': True, 'showBodies': True, 'showSchwarzschild': False, 'showPathLegend': True,
               'showFieldKey': False, 'replaySpeed': '2'}


class DarkEnergyFlow(SpecialFlowCalculator):
  """the flow of space round one body in dark energy (see the module notes): way 'in', 'out', 'seam' or 'rest'"""

  def __init__(self, mass, hubble, way='in'):
    super().__init__([Body(mass)], order=2)
    if way not in ('in', 'out', 'seam', 'rest'):
      raise ValueError("way is 'in', 'out', 'seam' or 'rest', not %r" % (way,))
    self.gm, self.hubble, self.way = G*mass, hubble, way
    self.r0 = (self.gm/hubble**2)**(1/3) if mass else 0.0      #the zero-gravity radius
    self.dip = 3*(self.gm*hubble)**(2/3)/C**2                    #C: the slowest flow's square, over c^2
    self.rate = math.sqrt(1 - self.dip)                          #sqrt(1 - C)
    self.turn = self.r0/self.rate if way == 'rest' else self.r0  #where the flow turns round, in this flow's distance

  def speed(self, r):
    """the size of the 'in', 'out' and 'seam' flows at r"""
    return math.sqrt(2*self.gm/r + (self.hubble*r)**2)

  def region(self, pos, t=0.0):
    """the side of the seam pos is on (0 inside r0, 1 outside), or None for a flow with no seam"""
    if self.way != 'seam':
      return None
    return 0 if math.hypot(pos[0], pos[1]) < self.r0 else 1

  def along(self, r, region=None):
    """the flow along the radius at distance r, outward positive; region: the side of the seam to take it from"""
    if self.way == 'rest':
      x = self.rate*r                                            #r is the ruler's distance: x is the circle's radius
      return self.hubble*(x - self.r0)*math.sqrt((x + 2*self.r0)/x)/self.rate
    if self.way == 'seam':
      inward = region == 0 if region is not None else r < self.r0
    else:
      inward = self.way == 'in'
    return -self.speed(r) if inward else self.speed(r)

  def flow(self, pos, region=None, t=0.0):
    r = math.hypot(pos[0], pos[1])
    return self.along(r, region)*np.asarray(pos, dtype=float)/r

  def horizons(self):
    """where the flow reaches c: (the hole's horizon, the universe's), in this flow's distance"""
    miss = lambda r: 2*self.gm/r + (self.hubble*r)**2 - C*C
    def root(lo, hi):
      for _ in range(200):
        mid = (lo + hi)/2
        lo, hi = (mid, hi) if (miss(lo) > 0) == (miss(mid) > 0) else (lo, mid)
      return (lo + hi)/2
    scale = self.rate if self.way == 'rest' else 1.0
    return root(1e-3*self.r0, self.r0)/scale, root(self.r0, 2*C/self.hubble)/scale


def integral(f, a, b, n=400):
  """the integral of f from a to b by Gauss and Legendre's rule"""
  x, w = np.polynomial.legendre.leggauss(n)
  return (b - a)/2*sum(wi*f((a + b)/2 + (b - a)/2*xi) for xi, wi in zip(x, w))


def exactTime(calc, a, b, w):
  """the time from a to b along a radius for something moving at w through the space (0, or +-c for light): the
  integral of dr/(u + w), in two parts where the way crosses a seam"""
  parts = [(a, b, None)]
  if calc.way == 'seam' and (a - calc.r0)*(b - calc.r0) < 0:
    parts = [(a, calc.r0, 0 if a < calc.r0 else 1), (calc.r0, b, 0 if b < calc.r0 else 1)]
  return sum(integral(lambda r: 1/(calc.along(r, side) + w), lo, hi) for lo, hi, side in parts)


def follow(calc, start, w, span, step, every, centre, edge):
  """a path along the x axis from start, moving at w through the space, for span or to centre or edge:
  (rows, the particle)"""
  p = Particle()
  p.pos = np.array([start, 0.0])
  calc.initPW(p, np.array([w, 0.0]))
  rows, steps = [(p.t, p.pt, *p.pos, *p.v)], 0
  while p.t < span*(1 - 1e-12) and centre < p.pos[0] < edge:
    calc.move(p, min(step*p.pos[0]/C, span - p.t))
    steps += 1
    if steps % every == 0:
      rows.append((p.t, p.pt, *p.pos, *p.v))
  if rows[-1][0] != p.t:
    rows.append((p.t, p.pt, *p.pos, *p.v))
  return rows, p


def writeBackground(folder, name, calc, made, title, description, inner, outer, rings, lines=()):
  """the run's backgrounds file (engine/backgrounds.py): the flow on a polar grid of rings from inner to outer, close
  enough together to show a seam's jump, and any lines; named in each csv's log"""
  bg = Backgrounds()
  b = bg.add(title, description)
  b.field('the flow', calc, polar(inner, outer, rings, 96), [0.0], Frame([0.0]), steady=True)
  for label, drawn in lines:
    b.lines(label, lambda t, drawn=drawn: drawn)
  bg.write(os.path.join(folder, name + '.backgrounds.json'))
  for path, *_ in made:
    with open(path[:-4] + '.log', 'a') as log:
      log.write('%s %s.backgrounds.json\n' % (BACKGROUNDS_LINE, name))


def circle(radius, n=240):
  a = 2*math.pi*np.arange(n + 1)/n
  return radius*np.column_stack([np.cos(a), np.sin(a)])


def conePlayer(folder, way, step, every, say):
  """part 1 for one flow: the four paths, their checks, and the viewer files"""
  calc = DarkEnergyFlow(MASS, HUBBLE, way)
  hole, far = calc.horizons()
  turn = calc.turn
  if way == 'seam':
    span, off, lightOut, lightIn, edge = 12*RS/C, 0.01, 1.5*RS, 6.0*RS, 11.5*RS
    title = 'a hole in dark energy: the flow with a seam'
    description = ('Space round a hole of 4 million solar masses in dark energy strong enough to put the universe\'s '
                   'horizon ten Schwarzschild radii away. The flow has u^2 = 2GM/r + H^2 r^2. Inside the zero-gravity '
                   'radius, %.3f rs, it runs inward, and outside it runs outward, so there is a seam at that radius '
                   'where the flow jumps from %.3f c inward to %.3f c outward. The flow reaches c inward at the '
                   'hole\'s horizon, %.4f rs, and c outward at the universe\'s horizon, %.4f rs.'
                   % (turn/RS, calc.speed(turn)/C, calc.speed(turn)/C, hole/RS, far/RS))
  else:
    span, off, lightOut, lightIn, edge = 20*RS/C, 0.1, 1.9*RS, 8.0*RS, 13.5*RS
    title = 'a hole in dark energy: the flow from rest'
    description = ('Space round a hole of 4 million solar masses in dark energy strong enough to put the universe\'s '
                   'horizon ten Schwarzschild radii away, as the flow that starts from rest at the zero-gravity '
                   'radius: u = H (r - r0) sqrt((r + 2 r0)/r), inward inside it and outward outside it, with no seam. '
                   'Space is stretched along the radius by %.4f, so distance here is measured along the radius with a '
                   'ruler, and the flow is given in that distance. It is at rest at %.3f rs, reaches c inward at the '
                   'hole\'s horizon, %.4f rs, and c outward at the universe\'s horizon, %.4f rs.'
                   % (1/calc.rate, turn/RS, hole/RS, far/RS))
  say('  the %s flow: the flow turns round at %.4f rs, the hole\'s horizon is at %.4f rs and the universe\'s at %.4f rs%s'
      % (way, turn/RS, hole/RS, far/RS,
         '; the flow at the seam is %.4f c each way' % (calc.speed(turn)/C) if way == 'seam' else
         ' (ruler distance along the radius, %.4f of the circle\'s radius)' % (1/calc.rate)))
  paths = (('faller_inside', 'a faller moving with the space, from just inside where the flow turns', turn*(1 - off), 0.0, BLUE),
           ('faller_outside', 'a faller moving with the space, from just outside where the flow turns', turn*(1 + off), 0.0, GREEN),
           ('light_outward', 'light sent outward from near the hole', lightOut, C, ORANGE),
           ('light_inward', 'light sent inward from far out', lightIn, -C, PURPLE))
  made = []
  for name, label, start, w, colour in paths:
    rows, p = follow(calc, start, w, span, step, every, 0.05*RS, edge)
    _, half = follow(calc, start, w, span, step/2, 2*every, 0.05*RS, edge)
    exact = exactTime(calc, start, p.pos[0], w)
    exactHalf = exactTime(calc, start, half.pos[0], w)
    note = ('%s, from %.4f rs: it ends at %.5f rs at t %.5f rs/c (the exact integral of dr/(u + w): %.5f, - 1 %.1e); '
            'at half the step it ends at %.5f rs at t %.5f (exact %.5f, - 1 %.1e)'
            % (label, start/RS, p.pos[0]/RS, p.t*C/RS, exact*C/RS, p.t/exact - 1, half.pos[0]/RS, half.t*C/RS,
               exactHalf*C/RS, half.t/exactHalf - 1))
    say('    ' + note)
    made.append((write(folder, name + '_' + way, calc, rows, COLUMNS, [note]), colour, 'solid'))
  name = 'darkEnergyRuns_' + way
  writeViewerFiles(folder, name, made, preferences=CONE_PREFS, entry={'width': 3})
  writeBackground(folder, name, calc, made, title, description, 0.03*RS, 40*RS, 480,
                  [('the seam, where the inward and the outward flow meet', [circle(turn)])] if way == 'seam' else [])
  return calc


def newton(gm, hubble, pos, v, dt, steps):
  """Newton's gravity with the push H^2 r added, by fourth-order Runge-Kutta steps: the position and velocity after steps"""
  def rate(s):
    x, y, vx, vy = s
    k = -gm/math.hypot(x, y)**3 + hubble**2
    return np.array([vx, vy, k*x, k*y])
  s = np.array([pos[0], pos[1], v[0], v[1]], dtype=float)
  for _ in range(steps):
    a = rate(s); b = rate(s + a*dt/2); c = rate(s + b*dt/2); d = rate(s + c*dt)
    s = s + (a + 2*b + 2*c + d)*dt/6
  return s[:2], s[2:]


def orbit(calc, start, speed, span, step, every, r0):
  """a path from (start, 0) moving at speed along y, for span or until it is within 0.02 r0 or beyond 3 r0, each step
  step of a radian of the motion: (rows, the particle, the time step and number of steps if they were all the same)"""
  p = Particle()
  p.pos = np.array([start, 0.0])
  calc.initPV(p, np.array([0.0, speed]))
  pace = max(speed/start, calc.hubble)                 #radians a second, at the start
  dt = step/pace
  rows, steps = [(p.t, p.pt, *p.pos, *p.v)], 0
  while p.t < span*(1 - 1e-12) and 0.02*r0 < math.hypot(*p.pos) < 3*r0:
    r = math.hypot(*p.pos)
    calc.move(p, min(dt, step*r/max(math.hypot(*p.v), calc.hubble*r), span - p.t))
    steps += 1
    if steps % every == 0:
      rows.append((p.t, p.pt, *p.pos, *p.v))
  if rows[-1][0] != p.t:
    rows.append((p.t, p.pt, *p.pos, *p.v))
  return rows, p


def turning(gm, hubble, a, e, orbits, dt):
  """the angle an oval orbit turns by between one closest approach and the next, in Newton's gravity with the push
  H^2 r: started at its closest, a (1 - e), at the speed that would give half-width a and ovalness e with no push;
  the mean over orbits, from the angle at each closest approach (a parabola through the three nearest steps)"""
  def rate(s):
    x, y, vx, vy = s
    k = -gm/math.hypot(x, y)**3 + hubble**2
    return np.array([vx, vy, k*x, k*y])
  s = np.array([a*(1 - e), 0.0, 0.0, math.sqrt(gm*(1 + e)/(a*(1 - e)))])
  radii, angles, found, turned = [a*(1 - e)], [0.0], [], 0.0
  while len(found) < orbits:
    k1 = rate(s); k2 = rate(s + k1*dt/2); k3 = rate(s + k2*dt/2); k4 = rate(s + k3*dt)
    new = s + (k1 + 2*k2 + 2*k3 + k4)*dt/6
    turned += math.atan2(s[0]*new[1] - s[1]*new[0], s[0]*new[0] + s[1]*new[1])
    s = new
    radii.append(math.hypot(s[0], s[1])); angles.append(turned)
    if len(radii) >= 3 and radii[-2] < radii[-3] and radii[-2] <= radii[-1]:
      r1, r2, r3 = radii[-3:]
      shift = (r1 - r3)/(2*(r1 - 2*r2 + r3))             #the parabola's lowest point, in steps from the middle one
      found.append(angles[-2] + shift*(angles[-1] - angles[-3])/2)
  return (found[-1] - found[0])/(len(found) - 1) - 2*math.pi if len(found) > 1 else found[0] - 2*math.pi


def orbitPlayer(folder, step, every, say):
  """part 2: the orbits, their checks, and the viewer files"""
  calc = DarkEnergyFlow(M_GALAXY, H_REAL, 'in')
  gm, h, r0 = calc.gm, calc.hubble, calc.r0
  span = 150e9*YEAR
  circular = lambda r: math.sqrt(gm/r - (h*r)**2)
  period = lambda r: 2*math.pi*r/circular(r)
  last = r0/4**(1/3)
  say('  the Milky Way as one point of %.3g solar masses, H %.4e /s (%.2f km/s for each megaparsec): r0 = %.4f Mpc'
      % (M_GALAXY/MS, h, h*MPC/1e3, r0/MPC))
  say('  the speed of a circular orbit is sqrt(GM/r - H^2 r^2): none past r0. the furthest steady one is at r0/4^(1/3) = '
      '%.4f r0 = %.4f Mpc, at %.2f km/s, taking %.1f billion years, %.2f ages of the universe (13.8 billion years)'
      % (last/r0, last/MPC, circular(last)/1e3, period(last)/YEAR/1e9, period(last)/YEAR/13.8e9))
  for at in (0.1, 0.25, 0.5):
    say('    at %.2f r0 = %.0f kpc: %.2f km/s (%.2f with no dark energy), one orbit %.2f billion years'
        % (at, at*r0/MPC*1e3, circular(at*r0)/1e3, math.sqrt(gm/(at*r0))/1e3, period(at*r0)/YEAR/1e9))
  paths = (('steady_circle', 'a circle at 0.5 r0', 0.5, 1.0, BLUE),
           ('started_fast', 'a circle at 0.8 r0, started 1% fast', 0.8, 1.01, ORANGE),
           ('started_slow', 'a circle at 0.8 r0, started 1% slow', 0.8, 0.99, GOLD),
           ('let_go_inside', 'let go at rest at 0.97 r0', 0.97, 0.0, GREEN),
           ('let_go_outside', 'let go at rest at 1.03 r0', 1.03, 0.0, PURPLE))
  made = []
  for name, label, at, factor, colour in paths:
    speed = factor*circular(at*r0) if factor else 0.0
    rows, p = orbit(calc, at*r0, speed, span, step, every, r0)
    _, half = orbit(calc, at*r0, speed, span, step/2, 2*every, r0)
    #Newton's gravity with the push, to the same time, in steps of about the same size
    n = max(1, int(round(p.t/(step/max(speed/(at*r0), h)/4))))
    pos, _ = newton(gm, h, (at*r0, 0.0), (0.0, speed), p.t/n, n)
    r, rn, rh = math.hypot(*p.pos), math.hypot(*pos), math.hypot(*half.pos)
    ended = ('it is still going at %.1f billion years, at %.5f r0' % (p.t/YEAR/1e9, r/r0) if p.t >= span*(1 - 1e-9) else
             'it %s after %.3f billion years (half the step: %.3f)'
             % ('reaches the centre' if r < r0 else 'passes 3 r0', p.t/YEAR/1e9, half.t/YEAR/1e9))
    radii = [math.hypot(row[2], row[3])/r0 for row in rows]
    note = ('%s: %s, having been between %.4f and %.4f r0. Newton\'s gravity with the push H^2 r has it %.2e r0 from '
            'there at that time (its distance %.5f r0); at half the step the flow model ends at %.5f r0'
            % (label, ended, min(radii), max(radii), math.hypot(*(p.pos - pos))/r0, rn/r0, rh/r0))
    say('    ' + note)
    made.append((write(folder, name, calc, rows, COLUMNS, [note]), colour, 'solid'))
  name = 'darkEnergyRuns_orbits'
  writeViewerFiles(folder, name, made, preferences=ORBIT_PREFS, entry={'width': 2})
  writeBackground(folder, name, calc, made, 'the flow into a galaxy in dark energy',
                  'Space falling into the Milky Way, taken as one point of 1.3e12 solar masses, in dark energy that makes '
                  'space grow by H = %.3e of itself each second: u^2 = 2GM/r + H^2 r^2, inward. The flow is slowest, '
                  '%.1f km/s, at the zero-gravity radius, %.3f Mpc, where the galaxy\'s pull and dark energy\'s push are '
                  'equal. No circular orbit is steady beyond %.3f Mpc.' % (h, calc.speed(r0)/1e3, r0/MPC, last/MPC),
                  0.005*r0, 60*r0, 200,
                  [('the zero-gravity radius', [circle(r0)]), ('the furthest steady circular orbit', [circle(last)])])
  #the oval orbits' turning
  say('  oval orbits of ovalness 0.3 (as they would be with no dark energy), in Newton\'s gravity with the push, by '
      'fourth-order Runge-Kutta steps of 1/20,000 of an orbit. Kerr, Hauck and Mashhoon\'s formula is 3 pi (a/r0)^3 '
      'sqrt(1 - e^2) an orbit:')
  e = 0.3
  for width in (0.05, 0.1, 0.2):
    a = width*r0
    formula = 3*math.pi*width**3*math.sqrt(1 - e*e)
    dt = 2*math.pi*math.sqrt(a**3/gm)/20000
    measured, halved = turning(gm, h, a, e, 5, dt), turning(gm, h, a, e, 5, dt/2)
    say('    half-width %.2f r0: it turns forward by %.6f radians (%.3f degrees) an orbit (half the step: %.6f); the '
        'formula gives %.6f (%.3f degrees): the measured is %.1f%% more'
        % (width, measured, math.degrees(measured), halved, formula, math.degrees(formula), 100*(measured/formula - 1)))
  for body, mass, au in (('the Earth round the Sun', MS, 1.0), ('Neptune round the Sun', MS, 30.07)):
    r0s = (G*mass/H_REAL**2)**(1/3)
    say('    %s: 3 pi (a/r0)^3 = %.2e radians an orbit' % (body, 3*math.pi*(au*AU/r0s)**3))
  return calc


def main():
  parser = argparse.ArgumentParser(description='one body in dark energy: two horizons at once, and orbits round a galaxy')
  parser.add_argument('--step', type=float, default=1e-3, help='part 1: each step is this fraction of r/c')
  parser.add_argument('--orbit-step', type=float, default=1e-3, help='part 2: each step is this fraction of a radian')
  parser.add_argument('--rows', type=int, default=10, help='steps between csv rows')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'darkEnergyRuns', 'darkEnergyRuns_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(text=''):
    lines.append(text)
    print(text)
  say('integrator: the flow model\'s momentum step (SpecialFlowCalculator, second order). part 1: each step %g r/c; '
      'part 2: each step %g of a radian; and each again at half that' % (args.step, args.orbit_step))
  say()
  say('1. two horizons at once: a hole of %g solar masses (rs %.4e m), with H = c/(10 rs) = %.4e /s. C = 3(GMH)^(2/3)/c^2 '
      '= %.5f' % (MASS/MS, RS, HUBBLE, 3*(G*MASS*HUBBLE)**(2/3)/C**2))
  for way in ('seam', 'rest'):
    conePlayer(folder, way, args.step, args.rows, say)
  say()
  say('2. orbits round a galaxy in dark energy')
  orbitPlayer(folder, args.orbit_step, args.rows, say)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)
  return folder


if __name__ == '__main__':
  main()
