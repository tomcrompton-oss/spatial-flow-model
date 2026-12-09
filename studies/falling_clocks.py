"""
falling, held and thrown: six clocks round a planet, for The Seven Dials (docs/part1/mechanics/four-clocks.md) and
the viewer's clock displays. each clock's own time (pt) is set against the global time (t), which is the time of a
clock at rest infinitely far away, and which the viewer shows as a seventh dial on the plot's top edge

the planet is a picture, not a real one: 1.4 solar masses with its surface 12 km from its centre (2.9 rs), as dense
as a neutron star, so that the clocks differ enough to see. outside it the flow is Part 1's relativistic flow (model
1.2, exact Schwarzschild). its event horizon would be 4.13 km from the centre, inside the planet, if all its mass
were inside that: a body with a surface has no horizon, and the horizon clock is drawn there, with the flow of a
black hole of the same mass, to show the limit. in the order of their rates:

  falling   falls with the space, from 12 rs (50 km) to the surface: it started at rest far away, so it does not
            move through its space at all, and its clock keeps the global time exactly (rate 1)
  dropped   let go from rest at about 28 km, so at first it is a held clock, moving up through the falling space,
            and it never quite catches the space up: about 0.96. it is let go from the height that brings it
            down to the surface as the run ends
  orbiting  on a circle half way up (7.45 rs), passing over the planet from left to right: rate
            sqrt(1 - 3 rs/(2r)) = 0.8937
  surface   held still on the surface: rate sqrt(1 - rs/r) = 0.8096
  rising    thrown up from the surface at the escape speed, against the falling space: about 0.71. it reaches
            about 41 km by the end of the run
  horizon   held still where the horizon would be, where space falls in at the speed of light: rate 0. no clock
            can be held at a horizon, since it would have to move up through its space at the speed of light. it is
            the limit of a clock held closer and closer to one

the run lasts as long as the fall to the surface, (2/3)(r1^1.5 - r0^1.5)/sqrt(2GM) = 0.337 ms, so the falling, dropped
and rising clocks and the orbiting clock's crossing all take the same time

the dropped clock's height and the rising clock's last height are found from Schwarzschild's integrals for the time
of a fall from rest and of a rise (a bisection each); the engine then steps them, and where each is and what its
clock reads at the end are compared with those integrals. the four moving clocks are stepped again with half the
step, to show that the rates have settled. the two held clocks are not stepped: a held clock moves up through the
falling space at the flow's speed u, so its rate is sqrt(1 - u^2/c^2), with u from the engine's flow

settings: --height N  where the falling clock starts, in rs (default 12)
          --step F    each step is F r / max(|v|, |u|) seconds (default 0.0005); the study also runs at F/2
          --rows N    a csv row every N steps (default 20)

writes logs/fallingClocks/fallingClocks_<datetime>/: summary.log (the step, the integrator and each clock's rate), a
csv and log for each clock, a backgrounds file (the flow, and the planet's surface as a line) and two viewer files:
clocks_bars (bars as long as each clock's own time) and clocks_marks (bars marked at equal steps of own time). both
have clock faces, the global time's clock, two arrows at each clock (v, its velocity, and w, its velocity through the
falling space), dashed paths and space falling in as rings that keep time with the replay. they play once, at twice
the usual speed. the key and the paths' legend are hidden: the bars name each clock

run: python3 studies/falling_clocks.py      (a few seconds; then: python3 scripts/publish_run.py logs/fallingClocks/fallingClocks_<datetime>)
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

MASS = 1.4*MS
RS = schwarzschildRadius(MASS)
GM = G*MASS
SURFACE = 12e3                 #the planet's surface, from its centre (m)
#how far clockwise of straight up each clock is, or for the orbiting clock the middle of its crossing
ANGLES = {'falling': -60, 'surface': -38, 'orbiting': 0, 'dropped': 28, 'rising': 52, 'horizon': 0}
PLANET = 'a planet of 1.4 solar masses, 12 km in radius'
COLOURS = {'falling': '#2a78d6', 'dropped': '#22a3c4', 'orbiting': '#8a5cd8', 'surface': '#8c6239', 'rising': '#c8509b',
           'horizon': '#5a5a55'}   #not red, yellow or green: the clock displays use those
BACKGROUND = ('the flow', 'Space falling straight in to a planet of 1.4 solar masses, at the escape speed for each '
                          'distance (model 1.2). The circle is the planet\'s surface, 12 km from its centre. The flow '
                          'shown inside the surface is a black hole\'s of the same mass, not the planet\'s own.')


def towards(name):
  """the unit vector from the planet's centre to a clock's place"""
  return up(math.radians(ANGLES[name]))


def up(angle):
  """the unit vector this far clockwise of straight up"""
  return np.array([math.sin(angle), math.cos(angle)])


def simpson(y, x):
  """Simpson's rule for y at evenly spaced x (an odd number of them)"""
  h = (x[-1] - x[0])/(len(x) - 1)
  return h/3*(y[0] + y[-1] + 4*y[1:-1:2].sum() + 2*y[2:-1:2].sum())


def rise(E, r0, r1, n=200001):
  """Schwarzschild's rise straight up from r0 to r1 with energy E (for each unit of rest energy): the global time
  it takes and the riser's own time. the global time is the falling space's (Painleve-Gullstrand's), which a clock
  falling from rest far away keeps"""
  r = np.linspace(r0, r1, n)
  x = RS/r
  k = np.sqrt(E*E - 1 + x)                                   #dr/d(own time), over c
  return simpson((E + np.sqrt(x)*k)/((1 - x)*k), r)/C, simpson(1/k, r)/C


def drop(r0, r1, n=20001):
  """Schwarzschild's fall straight down from rest at r0 to r1: the global time it takes and the faller's own time.
  its energy is sqrt(1 - rs/r0), and dr/d(own time) is nothing at r0, so the integrals are taken along s, with
  r = r0 - (r0 - r1) s^2, where they stay finite"""
  s = np.linspace(0.0, 1.0, n)
  r = r0 - (r0 - r1)*s*s
  x = RS/r
  E = math.sqrt(1 - RS/r0)
  g = np.sqrt(RS*(r0 - r1)/(r*r0))                           #dr/d(own time) over c is s g
  return simpson((E*E + x)/((E + np.sqrt(x)*s*g)*g)*2*(r0 - r1), s)/C, simpson(2*(r0 - r1)/g, s)/C


def reached(duration, r0):
  """how far a rise from r0 at the escape speed (energy 1) gets in duration of the global time (a bisection)"""
  lo, hi = r0*1.0001, 1000*r0
  for _ in range(200):
    r1 = (lo + hi)/2
    if rise(1.0, r0, r1)[0] < duration:
      lo = r1
    else:
      hi = r1
  return (lo + hi)/2


def heightFor(duration, r1, top):
  """the height below top from which a fall from rest to r1 takes duration of the global time (a bisection)"""
  lo, hi = r1*1.0001, top
  for _ in range(200):
    r0 = (lo + hi)/2
    if drop(r0, r1)[0] < duration:
      lo = r0
    else:
      hi = r0
  return (lo + hi)/2


def follow(calc, p, duration, fraction, every):
  """p moved for duration of the global time: the rows (t, pt, x, y, vx, vy), every few steps and the last"""
  rows = [(p.t, p.pt, *p.pos, *p.v)]
  n = 0
  while p.t < duration:
    dt = fraction*np.linalg.norm(p.pos)/max(np.linalg.norm(p.v), np.linalg.norm(p.u))
    calc.move(p, min(dt, duration - p.t))
    n += 1
    if n % every == 0 or p.t >= duration:
      rows.append((p.t, p.pt, *p.pos, *p.v))
  return rows


def falling(calc, top):
  p = Particle()
  p.pos = top*towards('falling')
  calc.initPFreefall(p)
  return p


def dropped(calc, r0):
  """let go from rest at r0"""
  p = Particle()
  p.pos = r0*towards('dropped')
  calc.initPV(p, np.zeros(2))
  return p


def rising(calc, E):
  """thrown straight up from the surface with energy E (1 at the escape speed): someone on the surface sees it leave
  at v, with E = sqrt(1 - rs/r) / sqrt(1 - v^2/c^2), and they move up through the falling space at the escape speed,
  so through the space it moves at the two speeds added relativistically"""
  x = RS/SURFACE
  v, escape = math.sqrt(1 - (1 - x)/(E*E)), math.sqrt(x)
  p = Particle()
  p.pos = SURFACE*towards('rising')
  calc.initPW(p, C*(v + escape)/(1 + v*escape)*towards('rising'))
  return p


def orbiting(calc, r, duration):
  """on a circle of radius r, started as far left of straight up as it will end right of it, going clockwise"""
  half = math.pi*duration/(2*math.pi*math.sqrt(r**3/GM))   #half the angle it turns through
  p = Particle()
  p.pos = r*up(-half)
  calc.initPV(p, math.sqrt(GM/r)*np.array([math.cos(half), math.sin(half)]))
  return p


def main():
  parser = argparse.ArgumentParser(description='falling, held and thrown: six clocks round a planet')
  parser.add_argument('--height', type=float, default=12.0, help='where the falling clock starts, in rs')
  parser.add_argument('--step', type=float, default=0.0005, help='each step is this times r / max(|v|, |u|)')
  parser.add_argument('--rows', type=int, default=20, help='a csv row every this many steps')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'fallingClocks', 'fallingClocks_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(s):
    lines.append(s)
    print(s, flush=True)

  new = lambda: SpecialFlowCalculator([Body(MASS)], 2)
  top = args.height*RS              #where the falling clock starts
  orbit = (top + SURFACE)/2         #the orbiting clock's circle, half way up
  duration = 2/3*(top**1.5 - SURFACE**1.5)/math.sqrt(2*GM)   #the fall from there to the surface, with the space
  risen = reached(duration, SURFACE)
  _, risingOwn = rise(1.0, SURFACE, risen)
  release = heightFor(duration, SURFACE, top)
  _, droppedOwn = drop(release, SURFACE)
  say('six clocks round %s (rs = %.6g m, the surface at %.4f rs), for %.6g s of the global time: the fall from %g rs to the surface'
      % (PLANET, RS, SURFACE/RS, duration, top/RS))
  say('a seventh clock is the global time itself, which the viewer draws: the time of a clock at rest infinitely far away')
  say('integrator: the relativistic flow\'s second-order step (SpecialFlowCalculator, order 2); each step %g r / max(|v|, |u|), and again at half that' % args.step)
  say('the rising clock: thrown up from the surface at the escape speed; Schwarzschild\'s rise gets to %.4f rs (%.2f km) in the run' % (risen/RS, risen/1e3))
  say('the dropped clock: let go at %.4f rs (%.2f km), so that Schwarzschild\'s fall from rest there to the surface takes the run' % (release/RS, release/1e3))
  say('%-9s %16s %16s %10s %10s %10s %10s %14s' % ('clock', 'global time (s)', 'own time (s)', 'rate', 'half step', 'exact', 'ends (rs)', 'should end (rs)'))

  def stepped(name, start, exact, end, what):
    calc = new()
    rows = follow(calc, start(calc), duration, args.step, args.rows)
    half = follow(new(), start(new()), duration, args.step/2, 2*args.rows)
    rate, rateHalf = rows[-1][1]/rows[-1][0], half[-1][1]/half[-1][0]
    line = '%-9s %16.6e %16.6e %10.6f %10.6f %10.6f %10.4f %14.4f' % (name, rows[-1][0], rows[-1][1], rate, rateHalf, exact,
                                                                      math.hypot(rows[-1][2], rows[-1][3])/RS, end/RS)
    return rate, line, (write(folder, name, calc, rows, ['t', 'pt', 'pos_x', 'pos_y', 'v_x', 'v_y'],
                              ['%s, near %s' % (what, PLANET), 'its own clock runs at %.4f of the global time\'s rate over the run' % rate]),
                        COLOURS[name], 'dashed')

  def held(name, r, what, note=None):
    calc = new()
    pos = r*towards(name)
    u = np.linalg.norm(calc.flow(pos, None, 0.0))
    rate = math.sqrt(max(0.0, 1 - u*u/(C*C)))
    rows = [(t, t*rate, *pos) for t in np.linspace(0.0, duration, 201)]
    line = '%-9s %16.6e %16.6e %10.6f %10s %10.6f %10.4f %14.4f' % (name, duration, duration*rate, rate, '', math.sqrt(max(0.0, 1 - RS/r)), r/RS, r/RS)
    notes = ['%s, near %s' % (what, PLANET),
             'it moves up through the falling space at %.4f c, so it runs at %.4f of the global time\'s rate' % (u/C, rate)]
    return rate, line, (write(folder, name, calc, rows, ['t', 'pt', 'pos_x', 'pos_y'], notes + ([note] if note else [])),
                        COLOURS[name], 'dashed')

  clocks = [stepped('falling', lambda calc: falling(calc, top), 1.0, SURFACE, 'a clock falling with the space from %g rs to the surface' % (top/RS)),
            stepped('dropped', lambda calc: dropped(calc, release), droppedOwn/duration, SURFACE,
                    'a clock let go from rest at %.2f km, which falls to the surface' % (release/1e3)),
            stepped('orbiting', lambda calc: orbiting(calc, orbit, duration), math.sqrt(1 - 1.5*RS/orbit), orbit,
                    'a clock on a circle at %.2f rs, passing over the planet' % (orbit/RS)),
            held('surface', SURFACE, 'a clock held still on the surface'),
            stepped('rising', lambda calc: rising(calc, 1.0), risingOwn/duration, risen,
                    'a clock thrown up from the surface at the escape speed, which reaches %.2f km' % (risen/1e3)),
            held('horizon', RS, 'a clock held still %.2f km from the centre, where the horizon would be if the planet\'s mass were all inside it' % (RS/1e3),
                 'no clock can be held at a horizon: this is the limit of a clock held closer and closer to one')]
  #from the least slowed to the most, so the bars come out as a staircase
  clocks.sort(key=lambda clock: -clock[0])
  for _, line, _ in clocks:
    say(line)
  made = [entry for _, _, entry in clocks]

  angles = np.linspace(0.0, 2*math.pi, 181)
  surface = [SURFACE*np.column_stack([np.cos(angles), np.sin(angles)])]
  views = {'clocks_bars': 'proper', 'clocks_marks': 'marks'}
  for k, (view, bars) in enumerate(views.items()):
    writeViewerFiles(folder, view, made, preferences={'showFlow': False, 'showFieldKey': False, 'showPathLegend': False, 'unit': 2, 'replayLoop': False, 'replaySpeed': '2',
                                                      'showClocks': True, 'showGlobalClock': True,
                                                      'showInfallRings': True, 'infallTimed': True, 'clockBars': bars},
                     frames=new() if k == 0 else None, background=BACKGROUND, lines=[('the planet\'s surface', surface)],
                     entry={'arrowV': True, 'arrowW': True})
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  return folder


if __name__ == '__main__':
  main()
