"""
an example for the viewer's clock displays (docs/appendix-a/viewers/clocks.md): proper time against the far clock's,
round a black hole of a million solar masses, in Part 1's relativistic flow (model 1.2, exact Schwarzschild)

  orbits  three bodies going round the hole for one turn of the outer one:
            inner    a circle at 4 rs
            middle   an orbit between 5.5 rs and 16 rs, started at its far point
            outer    a circle at 20 rs
          each csv has t, the time of a clock at rest far away, and pt, the body's own time. what to expect: on a
          circle the body's clock runs at sqrt(1 - 3GM/(r c^2)) of the far clock's rate, 0.7906 at 4 rs and 0.9618
          at 20 rs. the middle orbit's clock runs slowest at its near point, and its near point should come out at
          5.5 rs. the run is made again with half the step, to show that the clock rates have settled
  held    three clocks held still at 1.25, 3 and 8 rs, for 400 s of the far clock's time. a held clock moves through
          the falling space at the flow's speed u, so its rate is sqrt(1 - u^2/c^2), with u from the engine's flow;
          nothing is stepped

settings: --step F    each step is F r / max(|v|, |u|) seconds (default 0.0005); the study also runs at F/2
          --rows N    a csv row every N steps (default 40)

writes logs/clocks/clocks_<datetime>/: summary.log (the step, the integrator and each clock's rate), the csvs, a
backgrounds file for each example and a viewer file for each display (orbits_faces, orbits_counter, orbits_bars,
orbits_marks, orbits_colour, orbits_all, held)

run: python3 studies/clock_orbits.py      (about a minute; then: python3 scripts/publish_run.py logs/clocks/clocks_<datetime>)
"""
import argparse
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body, SpecialFlowCalculator, Particle
from engine.exact import schwarzschildRadius
from engine.logger import LOG_DIR
from engine.constants import *
from part1_examples import write
from two_body_escapes import writeViewerFiles

MASS = 1e6*MS
RS = schwarzschildRadius(MASS)
GM = G*MASS
COLOURS = ['#2a78d6', '#8a5cd8', '#7a7a74']   #not red, yellow or green: the clock displays use those for the rates
BACKGROUND = ('the flow', 'Space falling straight in to a black hole of a million solar masses, at the escape speed '
                          'for each distance (model 1.2).')


def apoapsisSpeed(rp, ra):
  """the speed, seen from far away, at the far point of Schwarzschild's orbit between rp and ra"""
  m = GM/C**2
  e = (ra - rp)/(ra + rp)
  p = 2*rp*ra/(rp + ra)/m
  L = p*m/math.sqrt(p - 3 - e*e)                              #angular momentum for each unit of mass, over c
  E = math.sqrt(((p - 2)**2 - 4*e*e)/(p*(p - 3 - e*e)))       #energy for each unit of rest energy
  return C*L*(1 - 2*m/ra)/(E*ra)                              #r dphi/dt: the two times agree where r is not changing


def follow(calc, r, speed, duration, fraction, every):
  """a body started at (r, 0) moving at speed across the flow, for duration of the far clock's time: the rows
  (t, pt, x, y, vx, vy), every few steps and the last, and the least distance from the hole"""
  p = Particle()
  p.pos = np.array([r, 0.0])
  calc.initPV(p, np.array([0.0, speed]))
  rows = [(p.t, p.pt, *p.pos, *p.v)]
  nearest, n = r, 0
  while p.t < duration:
    dt = fraction*np.linalg.norm(p.pos)/max(np.linalg.norm(p.v), np.linalg.norm(p.u))
    calc.move(p, min(dt, duration - p.t))
    nearest = min(nearest, np.linalg.norm(p.pos))
    n += 1
    if n % every == 0 or p.t >= duration:
      rows.append((p.t, p.pt, *p.pos, *p.v))
  return rows, nearest


def orbits(folder, say, fraction, every):
  outer = 20*RS
  duration = 2*math.pi*math.sqrt(outer**3/GM)   #one turn of the outer circle
  cases = [('inner', 4*RS, math.sqrt(GM/(4*RS)), 'a circle at 4 rs', math.sqrt(1 - 1.5*RS/(4*RS))),
           ('middle', 16*RS, apoapsisSpeed(5.5*RS, 16*RS), 'an orbit between 5.5 rs and 16 rs', None),
           ('outer', outer, math.sqrt(GM/outer), 'a circle at 20 rs', math.sqrt(1 - 1.5*RS/outer))]
  say('three bodies round a black hole of %g solar masses (rs = %.6g m), for %.3f s of the far clock\'s time' % (MASS/MS, RS, duration))
  say('integrator: the relativistic flow\'s second-order step (SpecialFlowCalculator, order 2); each step %g r / max(|v|, |u|), and again at half that' % fraction)
  say('%-8s %14s %14s %12s %12s %12s %14s' % ('body', 'far clock (s)', 'own clock (s)', 'rate', 'half step', 'exact', 'nearest (rs)'))
  made = []
  for (name, r, speed, what, exact), colour in zip(cases, COLOURS):
    calc = SpecialFlowCalculator([Body(MASS)], 2)
    rows, nearest = follow(calc, r, speed, duration, fraction, every)
    half, _ = follow(SpecialFlowCalculator([Body(MASS)], 2), r, speed, duration, fraction/2, 2*every)
    rate, rateHalf = rows[-1][1]/rows[-1][0], half[-1][1]/half[-1][0]
    say('%-8s %14.4f %14.4f %12.6f %12.6f %12s %14.4f' % (name, rows[-1][0], rows[-1][1], rate, rateHalf,
                                                           '%.6f' % exact if exact else '', nearest/RS))
    made.append((write(folder, name, calc, rows, ['t', 'pt', 'pos_x', 'pos_y', 'v_x', 'v_y'],
                       ['%s round a black hole of a million solar masses, for one turn of the outer circle' % what,
                        'its own clock runs at %.4f of the far clock\'s rate over the run' % rate]), colour))
  views = {'orbits_faces': {'showClocks': True},
           'orbits_counter': {'showClockCounter': True},
           'orbits_bars': {'clockBars': 'proper'},
           'orbits_marks': {'clockBars': 'marks'},
           'orbits_colour': {'colourByClock': True},
           'orbits_all': {'showClocks': True, 'showClockCounter': True, 'clockBars': 'marks', 'colourByClock': True}}
  for k, (view, prefs) in enumerate(views.items()):
    writeViewerFiles(folder, view, made, preferences={'showFlow': False, 'unit': 3, 'replayLoop': True, **prefs},
                     frames=SpecialFlowCalculator([Body(MASS)], 2) if k == 0 else None, background=BACKGROUND)


def held(folder, say):
  calc = SpecialFlowCalculator([Body(MASS)], 2)
  duration = 400.0
  cases = [('low', 1.25, 210), ('middle', 3.0, 90), ('high', 8.0, -15)]
  say('')
  say('three clocks held still round the same hole, for %g s of the far clock\'s time: rate sqrt(1 - u^2/c^2), u the flow\'s speed' % duration)
  say('%-8s %10s %14s %14s %12s' % ('clock', 'r (rs)', 'u / c', 'own clock (s)', 'rate'))
  made = []
  for (name, r, angle), colour in zip(cases, COLOURS):
    pos = r*RS*np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle))])
    u = np.linalg.norm(calc.flow(pos, None, 0.0))
    rate = math.sqrt(1 - u*u/(C*C))
    rows = [(t, t*rate, *pos) for t in np.linspace(0.0, duration, 201)]
    say('%-8s %10.2f %14.6f %14.4f %12.6f' % (name, r, u/C, duration*rate, rate))
    made.append((write(folder, name + '_clock', calc, rows, ['t', 'pt', 'pos_x', 'pos_y'],
                       ['a clock held still at %g rs from a black hole of a million solar masses' % r,
                        'it moves up through the falling space at %.4f c, so it runs at %.4f of the far clock\'s rate' % (u/C, rate)]), colour))
  writeViewerFiles(folder, 'held', made, preferences={'showFlow': False, 'unit': 3, 'replayLoop': True, 'showClocks': True,
                                                      'showClockCounter': True, 'showInfallRings': True},
                   frames=calc, background=BACKGROUND)


def main():
  parser = argparse.ArgumentParser(description='the example run for the viewer\'s clock displays')
  parser.add_argument('--step', type=float, default=0.0005, help='each step is this times r / max(|v|, |u|)')
  parser.add_argument('--rows', type=int, default=40, help='a csv row every this many steps')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'clocks', 'clocks_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(s):
    lines.append(s)
    print(s, flush=True)
  orbits(folder, say, args.step, args.rows)
  held(folder, say)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  return folder


if __name__ == '__main__':
  main()
