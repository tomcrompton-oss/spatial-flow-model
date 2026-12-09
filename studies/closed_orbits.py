"""
two orbits round a black hole that both end where they started, at the same moment, for a player that repeats
endlessly without a jump (the landing page's)

close to a black hole an orbit's closest point swings on by an angle delta each time round, and the orbit closes on
itself after n times round if n (2 pi + delta) is a whole number of turns. orbit A swings on 120 degrees a time (it
closes after 3 times round, 4 turns in all: three petals) and orbit B 90 degrees (after 4 times round, 5 turns: four
petals). for both to be back at the start at the same moment, 3 T_A = 4 T_B, T the time from one farthest point to
the next. each orbit has two free numbers, its closest and farthest distances: A's farthest is set at 20 r_s, and the
rest are solved with general relativity's exact formulas for a Schwarzschild hole (bisection on the precession, and
on B's period), as below. each then runs in the flow model, starting at its farthest point with general
relativity's speed there, for 3 T_A, and should end where it started

exact GR (units G = c = M = 1, r_s = 2): at the turning points E^2 = (1 - 2/r)(1 + L^2/r^2), and over r from r_p to
r_a and back,
  T = 2 integral E / ((1 - 2/r) sqrt(E^2 - (1 - 2/r)(1 + L^2/r^2))) dr,  delta = 2 integral L/r^2 / sqrt(...) dr - 2 pi
taken by Gauss-Legendre with r = (r_a + r_p)/2 - (r_a - r_p)/2 cos chi, which takes away the square root's ends.
the flow model's time is the river's (Gullstrand-Painleve), which differs from Schwarzschild's by a function of r
alone, so over a whole number of radial periods the two times agree; at a turning point the velocity is tangential,
r dphi/dt = L (1 - 2/r) / (E r) (in c)

  python3 studies/closed_orbits.py [--fraction 2e-4]      (a minute or so: the run at the step fraction and at half
                                                           of it, for the convergence check)
writes logs/closedOrbits/closedOrbits_<datetime>/: orbitA.csv, orbitB.csv with logs, summary.log, and the viewer files
closed.full.json (with closed.backgrounds.json); publish with python3 scripts/publish_run.py <that folder> closedOrbits
"""
import argparse
import csv
import json
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.constants import G, C, MS
from engine.exact import schwarzschildRadius, grPrecessionExact
from engine.logger import LOG_DIR
from two_body_escapes import writeViewerFiles

GM = G*MS
LENGTH, TIME = GM/C**2, GM/C**3          #one M in metres and in seconds
RS = schwarzschildRadius(MS)
X, W = np.polynomial.legendre.leggauss(400)
VIEW = 1.075   #the picture's half size, as a share of the farthest point
ARROWS = {'infallArrows': {'colour': '--axis', 'density': 0.55, 'width': 1}}   #the background's look: grey, faint, sparse
BODY_LINES = 'bodies: 1\nbody 1: mass %.6e kg (1 MS)  x 0.000000e+00 m  y 0.000000e+00 m  black\n' % MS   #as engine/logger.py


def energyAndMomentum(rp, ra):
  """E and L of the bound orbit turning at rp and ra (in M)"""
  f = lambda r: 1 - 2/r
  L2 = (f(ra) - f(rp))/(f(rp)/rp**2 - f(ra)/ra**2)
  return math.sqrt(f(rp)*(1 + L2/rp**2)), math.sqrt(L2)


def radialPeriod(rp, ra):
  """(T, delta): the time from farthest point to farthest point (in M), and the swing on of the closest point (rad)"""
  E, L = energyAndMomentum(rp, ra)
  chi, w = (X + 1)*math.pi/2, W*math.pi/2
  r = (ra + rp)/2 - (ra - rp)/2*np.cos(chi)
  dr = (ra - rp)/2*np.sin(chi)
  root = np.sqrt(np.maximum(E**2 - (1 - 2/r)*(1 + L**2/r**2), 1e-300))
  return 2*np.sum(w*dr*E/((1 - 2/r)*root)), 2*np.sum(w*dr*L/r**2/root) - 2*math.pi


def bisect(f, lo, hi, n=100):
  """the root of an increasing or decreasing f between lo and hi"""
  flo = f(lo)
  for _ in range(n):
    mid = (lo + hi)/2
    if (f(mid) > 0) == (flo > 0):
      lo, flo = mid, f(mid)
    else:
      hi = mid
  return (lo + hi)/2


def periapsisFor(ra, delta):
  """the closest distance that, with ra, swings the orbit on by delta a time"""
  return bisect(lambda rp: radialPeriod(rp, ra)[1] - delta, 6.0001, ra*0.9999)


def solve():
  raA = 40.0                                           #20 r_s
  rpA = periapsisFor(raA, 2*math.pi/3)
  TA = radialPeriod(rpA, raA)[0]
  #B: a 90 degree swing, with 4 T_B = 3 T_A. no orbit swings on as little nearer than where a circular one swings on
  #90 degrees, 2 pi (1/sqrt(1 - 6/r) - 1) = pi/2 at r = 50/3; just outside it the period is long (the orbit is nearly
  #circular), falls to its least near r_a = 20, then grows again. the search is on that growing side, from 20 to A's
  raB = bisect(lambda ra: radialPeriod(periapsisFor(ra, math.pi/2), ra)[0] - 0.75*TA, 20.0, raA)
  rpB = periapsisFor(raB, math.pi/2)
  return (rpA, raA), (rpB, raB), TA


def run(rp, ra, angle, duration, fraction, every=40):
  """the flow model's orbit from its farthest point (at angle, in rad) with GR's speed there, for duration seconds:
  its rows, and where it ended against where it started"""
  E, L = energyAndMomentum(rp, ra)
  speed = L*(1 - 2/ra)/(E*ra)*C
  calc = SpecialFlowCalculator([Body(MS)])               #second order, the momentum step
  p = Particle()
  start = ra*LENGTH*np.array([math.cos(angle), math.sin(angle)])
  p.pos = start.copy()
  calc.initPV(p, speed*np.array([-math.sin(angle), math.cos(angle)]))
  rows, n = [(p.t, *p.pos, *p.v)], 0
  closest = float('inf')
  while p.t < duration:
    r = np.linalg.norm(p.pos)
    dt = min(fraction*r/max(np.linalg.norm(p.v), np.linalg.norm(p.u)), duration - p.t)
    calc.move(p, dt)
    closest = min(closest, np.linalg.norm(p.pos))
    n += 1
    if n % every == 0:
      rows.append((p.t, *p.pos, *p.v))
  rows.append((p.t, *p.pos, *p.v))
  return rows, float(np.linalg.norm(p.pos - start)), closest, n


def main():
  parser = argparse.ArgumentParser(description='two orbits that both end where they started')
  parser.add_argument('--fraction', type=float, default=2e-4, help='each step moves at most this fraction of the distance')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'closedOrbits', 'closedOrbits_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  say = lambda s='': (print(s, flush=True), lines.append(s))
  (rpA, raA), (rpB, raB), TA = solve()
  duration = 3*TA*TIME
  say('two closed orbits round one solar mass (r_s = %.1f m), from exact GR for a Schwarzschild hole' % RS)
  for name, (rp, ra), n, turns in (('A', (rpA, raA), 3, 4), ('B', (rpB, raB), 4, 5)):
    T, delta = radialPeriod(rp, ra)
    say('  orbit %s: closest %.6f r_s, farthest %.6f r_s; swings on %.6f deg a time (engine/exact.py: %.6f); period %.6f ms;'
        ' closes after %d times round (%d turns)' % (name, rp/2, ra/2, math.degrees(delta),
                                                     math.degrees(grPrecessionExact(rp*LENGTH, ra*LENGTH)), T*TIME*1e3, n, turns))
  say('  the run: 3 T_A = 4 T_B = %.6f ms' % (duration*1e3))
  say()
  say('the flow model (SpecialFlowCalculator, second order, momentum step), each step at most a fraction of the'
      ' distance to the hole; how far each ends from where it started:')
  results = {}
  for fraction in (args.fraction, args.fraction/2):
    for name, (rp, ra), angle in (('A', (rpA, raA), 0.0), ('B', (rpB, raB), math.pi)):
      rows, miss, closest, steps = run(rp, ra, angle, duration, fraction)
      results[(name, fraction)] = rows
      say('  fraction %.1e, orbit %s: %d steps; ends %.3f m (%.2e r_s) from its start; closest %.6f r_s (GR %.6f)'
          % (fraction, name, steps, miss, miss/RS, closest/RS, rp/2))
  say()
  say('written for the viewer at fraction %.1e (closed.full.json), starting in the endless replay' % args.fraction)
  made = []
  for name, colour in (('A', '#2a78d6'), ('B', '#eb6834')):
    path = os.path.join(folder, 'orbit%s.csv' % name)
    with open(path, 'w', newline='') as f:
      out = csv.writer(f)
      out.writerow(['t', 'pos_x', 'pos_y', 'v_x', 'v_y'])
      out.writerows([['%.10g' % v for v in row] for row in results[(name, args.fraction)]])
    rp, ra = (rpA, raA) if name == 'A' else (rpB, raB)
    with open(path[:-4] + '.log', 'w') as f:
      f.write(BODY_LINES)
      f.write('flow direction: straight in\n')
      f.write('orbit %s: from its farthest point, %.4f r_s, to its closest, %.4f r_s, and out again, %s; the flow model'
              ' (SpecialFlowCalculator, second order, momentum step, fraction %g)\n'
              % (name, ra/2, rp/2, 'three times round, three petals' if name == 'A' else 'four times round, four petals', args.fraction))
    made.append((path, colour))
  writeViewerFiles(folder, 'closed', made, frames=SpecialFlowCalculator([Body(MS)]),
                   background=('the flow', 'The flow of space round a black hole of one solar mass, straight in at the'
                               ' escape speed, drawn moving as arrows carried in by the flow, and its acceleration g. Two orbits run through it: one'
                               ' swings on 120 degrees a time and closes after three times round, the other 90 degrees'
                               ' a time, closing after four, and both are back where they started at the same moment.'),
                   preferences={'showFlow': False, 'showInfallArrows': True, 'showPathLegend': False, 'replayLoop': True,
                                'replayEndless': True})
  #framed on the hole, out to a little beyond the farthest point, rather than fitted to the paths, which would put the
  #hole off the middle (the orbits reach further on some sides than others)
  path = os.path.join(folder, 'closed.config.json')
  config = json.load(open(path))
  config['view'] = {'mode': 'xy', 'range': [-VIEW*raA*LENGTH, VIEW*raA*LENGTH, -VIEW*raA*LENGTH, VIEW*raA*LENGTH]}
  json.dump(config, open(path, 'w'), indent=2)
  #the falling-space arrows in grey, fainter and sparser than usual, behind the orbits
  path = os.path.join(folder, 'closed.prefs.json')
  prefs = json.load(open(path))
  prefs['layers'] = ARROWS
  json.dump(prefs, open(path, 'w'), indent=2)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
  main()
