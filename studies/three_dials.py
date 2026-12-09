"""
three clocks round a black hole, made to repeat without a jump: a simpler Seven Dials (docs/part1/mechanics/
four-clocks.md) for the landing page's endless player

  held      held still 1.5 r_s above the hole: it moves up through the falling space at the flow's speed u, so its
            clock runs at sqrt(1 - u^2/c^2) = sqrt(1 - r_s/r) = sqrt(1/3)
  orbiting  on a circle at 6 r_s: sqrt(1 - 3 r_s/(2 r)) = sqrt(3/4)
  falling   falls in from rest far away (energy 1), with enough angular momentum to swing once round the hole and go
            back out: it starts and ends off the picture

the two rates are in the ratio 2 : 3, so over one orbit, with the clock faces turning once every third of the
orbiting clock's own time over it, the orbiting clock goes round 3 "hours" and the held clock 2: both hands, and the
orbiting clock itself, are back where they started, and the replay repeats without a jump. the falling clock starts
and ends at the same distance, far enough out to be off the picture, so its jump is not seen either. each clock face's
colour is a trail fading behind its hand over one turn, the same at every turn, so the faces do not jump either

the falling clock: E = 1 and L = 4.2 G M / c (in units G = c = M = 1: periapsis (L^2 + sqrt(L^4 - 16 L^2))/4 = 5.75 M,
2.88 r_s). it starts with general relativity's velocity in the river's (Gullstrand-Painleve) coordinates:
dr/dtau = -sqrt(E^2 - (1 - 2/r)(1 + L^2/r^2)), dphi/dtau = L/r^2, dT/dtau = (E + sqrt(2/r) dr/dtau)/(1 - 2/r), so
v = (dr/dT, r dphi/dT); its starting distance is found by bisection, so that the flow model brings it back out to the
same distance at the end of the orbit. the picture is turned so that it passes closest below the hole, away from the
held clock

  python3 studies/three_dials.py [--fraction 2e-4]      (under a minute: the run at the step fraction and at half)
writes logs/threeDials/threeDials_<datetime>/: a csv and log for each clock, summary.log (the step, the integrator,
each clock's rate and turns, and the closure), and the viewer files threeDials.full.json (with
threeDials.backgrounds.json), framed on the hole, with dashed paths, clock faces with fading trails and space falling
in as grey rings, playing endlessly;
publish with python3 scripts/publish_run.py <that folder> threeDials
"""
import argparse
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
from engine.exact import schwarzschildRadius
from engine.logger import LOG_DIR
from part1_examples import write
from two_body_escapes import writeViewerFiles

GM = G*MS
RS = schwarzschildRadius(MS)
M = GM/C**2                                  #one M in metres
HELD, ORBIT, L = 1.5*RS, 6*RS, 4.2           #the held clock's distance, the orbit's radius, the falling clock's L (in M)
DURATION = 2*math.pi*math.sqrt(ORBIT**3/GM)  #one orbit
TURN = DURATION*math.sqrt(1 - 1.5*RS/ORBIT)/3   #a clock face's turn: a third of the orbiting clock's own time
VIEW = 8.5*RS                                #the picture's half size
COLOURS = {'held': '#8c6239', 'orbiting': '#8a5cd8', 'falling': '#2a78d6'}
BACKGROUND = ('the flow', 'Space falling straight in to a black hole of one solar mass, at the escape speed for each'
                          ' distance (model 1.2). Three clocks: one held still just above the hole, one on a circle, and one that'
                          ' falls in from far away, swings once round the hole and goes back out.')


def calculator():
  return SpecialFlowCalculator([Body(MS)])   #second order, the momentum step


def turn(v, angle):
  c, s = math.cos(angle), math.sin(angle)
  return np.array([c*v[0] - s*v[1], s*v[0] + c*v[1]])


def follow(calc, p, fraction, every=20):
  """p moved for the run: rows (t, pt, x, y, vx, vy) every few steps and the last"""
  rows, n = [(p.t, p.pt, *p.pos, *p.v)], 0
  while p.t < DURATION:
    dt = fraction*np.linalg.norm(p.pos)/max(np.linalg.norm(p.v), np.linalg.norm(p.u))
    calc.move(p, min(dt, DURATION - p.t))
    n += 1
    if n % every == 0 or p.t >= DURATION:
      rows.append((p.t, p.pt, *p.pos, *p.v))
  return rows


def orbiting(fraction):
  calc = calculator()
  p = Particle()
  p.pos = np.array([ORBIT, 0.0])
  calc.initPV(p, np.array([0.0, math.sqrt(GM/ORBIT)]))   #a circle, anticlockwise: r dphi/dT = sqrt(GM/r)
  return calc, follow(calc, p, fraction)


def fallingFrom(R, fraction):
  """the falling clock from R (m) with GR's velocity there, inward, on the hole's +x side"""
  r = R/M
  drdtau = -math.sqrt(max(0.0, 1 - (1 - 2/r)*(1 + L*L/r/r)))
  dTdtau = (1 + math.sqrt(2/r)*drdtau)/(1 - 2/r)
  calc = calculator()
  p = Particle()
  p.pos = np.array([R, 0.0])
  calc.initPV(p, C*np.array([drdtau/dTdtau, (L/r)/dTdtau]))
  return calc, follow(calc, p, fraction, every=10)


def fallingStart(fraction):
  """the starting distance that brings the falling clock back out to it at the end of the run (bisection: from
  further out it arrives later, and is nearer at the end)"""
  lo, hi = 10*RS, 25*RS
  for _ in range(40):
    R = (lo + hi)/2
    rows = fallingFrom(R, fraction)[1]
    if math.hypot(rows[-1][2], rows[-1][3]) > R:
      lo = R
    else:
      hi = R
  return (lo + hi)/2


def main():
  parser = argparse.ArgumentParser(description='three clocks round a black hole, repeating without a jump')
  parser.add_argument('--fraction', type=float, default=2e-4, help='each step moves at most this fraction of the distance')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'threeDials', 'threeDials_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  say = lambda s='': (print(s, flush=True), lines.append(s))
  say('three clocks round a black hole of one solar mass (r_s = %.1f m), for one orbit at 6 r_s: %.6g s of the global time'
      % (RS, DURATION))
  say('integrator: the flow model\'s second-order momentum step (SpecialFlowCalculator); each step at most a fraction'
      ' of the distance to the hole, %g and again at half that' % args.fraction)
  say('a clock face turns once every %.6g s of its own time (a third of the orbiting clock\'s own time over the run)' % TURN)
  say()
  results = {}
  for fraction in (args.fraction, args.fraction/2):
    calc, orbit = orbiting(fraction)
    start = fallingStart(fraction)
    _, fall = fallingFrom(start, fraction)
    results[fraction] = (calc, orbit, start, fall)
    gap = math.hypot(orbit[-1][2] - orbit[0][2], orbit[-1][3] - orbit[0][3])
    rate = orbit[-1][1]/orbit[-1][0]
    closest = min(math.hypot(row[2], row[3]) for row in fall)
    swing = sum((math.atan2(b[3], b[2]) - math.atan2(a[3], a[2]) + math.pi) % (2*math.pi) - math.pi for a, b in zip(fall, fall[1:]))
    say('fraction %.1e: orbiting clock ends %.4f m from its start, its rate %.8f (exact %.8f), %.6f turns (exact 3);'
        % (fraction, gap, rate, math.sqrt(0.75), orbit[-1][1]/TURN))
    say('  falling clock starts and ends %.4f r_s out (ends %.4f r_s), closest %.4f r_s (GR %.4f), swings %.1f deg round the hole'
        % (start/RS, math.hypot(fall[-1][2], fall[-1][3])/RS, closest/RS, (L*L + math.sqrt(L**4 - 16*L*L))/4*M/RS, math.degrees(swing)))
  heldRate = math.sqrt(1 - RS/HELD)
  say('held clock at %.2f r_s: rate sqrt(1 - r_s/r) = %.8f, %.6f turns over the run (exact 2)' % (HELD/RS, heldRate, DURATION*heldRate/TURN))
  say()
  calc, orbit, start, fall = results[args.fraction]
  #turn the falling clock's path so that it passes closest below the hole, away from the held clock above it
  k = min(range(len(fall)), key=lambda i: math.hypot(fall[i][2], fall[i][3]))
  angle = -math.pi/2 - math.atan2(fall[k][3], fall[k][2])
  fall = [(t, pt, *turn((x, y), angle), *turn((vx, vy), angle)) for t, pt, x, y, vx, vy in fall]
  held = [(t, t*heldRate, 0.0, HELD) for t in np.linspace(0.0, DURATION, 201)]
  columns = ['t', 'pt', 'pos_x', 'pos_y', 'v_x', 'v_y']
  made = [(write(folder, 'held', calc, held, columns[:4], ['a clock held still %.2f r_s above a black hole of one solar mass' % (HELD/RS),
                                                            'it moves up through the falling space at the flow\'s speed, so it runs at %.6f of the global time\'s rate' % heldRate]),
           COLOURS['held'], 'dashed'),
          (write(folder, 'orbiting', calc, orbit, columns, ['a clock on a circle at %.1f r_s round a black hole of one solar mass, once round' % (ORBIT/RS)]),
           COLOURS['orbiting'], 'dashed'),
          (write(folder, 'falling', calc, fall, columns, ['a clock falling in from rest far away, with angular momentum %.2f G M / c, swinging once round the hole and out' % L]),
           COLOURS['falling'], 'dashed')]
  writeViewerFiles(folder, 'threeDials', made, frames=calculator(), background=BACKGROUND,
                   preferences={'showFlow': False, 'showFieldKey': False, 'showPathLegend': False, 'unit': 2,
                                'showClocks': True, 'showGlobalClock': False, 'clockTurn': '%.9g' % TURN, 'clockTrail': True,
                                'showInfallRings': True, 'replayLoop': True, 'replayEndless': True})
  #framed on the hole, not fitted to the paths: the falling clock starts and ends off the picture
  path = os.path.join(folder, 'threeDials.config.json')
  config = json.load(open(path))
  config['view'] = {'mode': 'xy', 'range': [-VIEW, VIEW, -VIEW, VIEW]}
  json.dump(config, open(path, 'w'), indent=2)
  #the rings of falling space in grey, behind the clocks
  path = os.path.join(folder, 'threeDials.prefs.json')
  prefs = json.load(open(path))
  prefs['layers'] = {'infallRings': {'colour': '--muted'}}
  json.dump(prefs, open(path, 'w'), indent=2)
  say('written for the viewer at fraction %.1e (threeDials.full.json): framed %.1f r_s either side of the hole, playing endlessly' % (args.fraction, VIEW/RS))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
  main()
