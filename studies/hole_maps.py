"""
maps of falling space near a black hole and near a white hole, for the Black Holes and White Holes pages
(docs/part1/black-holes.md, docs/part1/white-holes.md): the same fall drawn as distance against time, over the hole's
lines of flowing space and its light cones, which the viewer draws from each run's backgrounds file. the White Holes
page sets the black hole's time beside the white hole's; the Black Holes page sets Schwarzschild's time beside the
flow's

the hole is the Black Holes page's: 4.30 million solar masses (Sagittarius A*) (rs = 1.270e10 m, rs/c = 42.36 s). each faller comes in from
rest far away and is picked up at FROM = 2.5 rs at t = 0, and each run lasts SPAN = 6 rs/c (254 s)

  black    the faller moves with the space (w = 0), so its clock keeps the hole's time. it crosses the horizon after
           1.97 rs/c and reaches the centre (stopped at 0.05 rs) after 2.63 rs/c. its csv also has Schwarzschild's
           time, ts = t - f(r), with f the Gullstrand-Painleve less Schwarzschild time and ts = 0 at t = 0, for the
           viewer's time axis. it grows without end as the faller nears the horizon, and is empty (nan) from the
           horizon in, where there is no such time
  white    the faller moves in against the outflow (w = -2u/(1 + u^2/c^2)). its own clock reads what the black hole's
           faller's does at each distance, but in the white hole's time it only creeps towards the horizon: after
           6 rs/c it has reached 1.29 rs

each is compared with exact general relativity: the black hole's fall takes (2/3)(r0^1.5 - r^1.5)/sqrt(2GM) of the
flow's time and of its own; the white hole's fall takes the same on its own clock, and in the white hole's time
T = tau - 2 (f(r) - f(r0)), with f the black hole's Gullstrand-Painleve less Schwarzschild time. each is stepped
again with half the step, to show that the result has settled

settings: --step F   each step is F r / c seconds (default 0.001); the study also runs at F/2
          --rows N   a csv row every N steps (default 5)

writes logs/holeMaps/holeMaps_<datetime>/: summary.log (the step, the integrator and the comparisons), a csv and log
for each faller, and for each hole a backgrounds file (its flow) and a viewer file, holeMaps_black.full.json and
holeMaps_white.full.json. the viewer files open as distance against time, in Schwarzschild radii with time as ct,
over flow lines and light cones, with a thick line for the faller, no values on the time axis, and a replay at five
times the usual speed. distance runs right to left, the viewer's usual way for these plots, so the faller goes from
left to right

run: python3 studies/hole_maps.py      (a few seconds; then: python3 scripts/publish_run.py logs/holeMaps/holeMaps_<datetime>)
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
from engine.exact import schwarzschildRadius, fallTime
from part1_examples import write
from two_body_escapes import writeViewerFiles

MASS = 4.30e6*MS         #Sagittarius A*: GRAVITY Collaboration, A&A 657, L12 (2022)
RS = schwarzschildRadius(MASS)
GM = G*MASS
FROM = 2.5*RS            #where each faller is at t = 0
SPAN = 6*RS/C            #how long each run lasts (s)
CENTRE = 0.05*RS         #where the fall into the black hole is stopped
COLOUR = '#2a78d6'
COLUMNS = ['t', 'pt', 'pos_x', 'pos_y', 'v_x', 'v_y']   #the black hole's faller has ts as well, after pt
HOLES = {'black': ('the flow into the hole',
                   'Space falling into a black hole of 4.30 million solar masses at the escape speed, u = sqrt(2GM/r): at '
                   'the speed of light at the Schwarzschild radius (1.270e10 m, 42.4 light-seconds), slower further out.'),
         'white': ('the flow out of the hole',
                   'Space flowing out of a white hole of 4.30 million solar masses at the escape speed, u = sqrt(2GM/r): '
                   'at the speed of light at the Schwarzschild radius (1.270e10 m, 42.4 light-seconds), slower further '
                   'out.')}
PREFERENCES = {'mode': 'time', 'ctTime': True, 'unit': 5, 'showYValues': False, 'showFlowLines': True, 'showCones': True,
               'showFlow': False, 'showBodies': True, 'showSchwarzschild': True, 'showPathLegend': True, 'legendBox': 'closed', 'groupLegend': True,
               'showFieldKey': False, 'replaySpeed': '5'}


def gpLessSchwarzschild(r):
  """the black hole's Gullstrand-Painleve less Schwarzschild time at r (outside the horizon); the white hole's is minus it"""
  s = math.sqrt(r/RS)
  return RS/C*(2*s + math.log((s - 1)/(s + 1)))


def row(p, black):
  """a csv row. the black hole's faller has Schwarzschild's time too (0 at t = 0; nan from the horizon in)"""
  if not black:
    return (p.t, p.pt, *p.pos, *p.v)
  r = np.linalg.norm(p.pos)
  ts = p.t - (gpLessSchwarzschild(r) - gpLessSchwarzschild(FROM)) if r > RS else math.nan
  return (p.t, p.pt, ts, *p.pos, *p.v)


def fall(hole, step, every):
  """the faller from FROM at t = 0 for SPAN, or to CENTRE: (calculator, csv rows, the particle at the end)"""
  calc = SpecialFlowCalculator([Body(MASS, black=hole == 'black')], 2)
  p = Particle()
  p.pos = np.array([FROM, 0.0])
  if hole == 'black':
    calc.initPFreefall(p)
  else:
    calc.initPAgainstFlow(p)
  black = hole == 'black'
  rows, steps = [row(p, black)], 0
  while p.t < SPAN - 1e-9 and np.linalg.norm(p.pos) > CENTRE:
    calc.move(p, min(step*np.linalg.norm(p.pos)/C, SPAN - p.t))
    steps += 1
    if steps % every == 0:
      rows.append(row(p, black))
  if rows[-1][0] != p.t:
    rows.append(row(p, black))
  return calc, rows, p


def main():
  parser = argparse.ArgumentParser(description='maps of falling space near a black hole and near a white hole')
  parser.add_argument('--step', type=float, default=1e-3, help='each step is this fraction of r/c')
  parser.add_argument('--rows', type=int, default=5, help='steps between csv rows')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'holeMaps', 'holeMaps_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = ['a %g solar mass hole: rs %.6e m, rs/c %.4f s. each faller comes in from rest far away, is at %.2f rs at t = 0,'
           ' and is followed for %.2f rs/c (%.2f s)' % (MASS/MS, RS, RS/C, FROM/RS, SPAN*C/RS, SPAN),
           'integrator: the relativistic flow\'s second-order step (SpecialFlowCalculator, order 2); each step %g r/c,'
           ' and again at half that' % args.step, '']
  for hole in ('black', 'white'):
    calc, rows, p = fall(hole, args.step, args.rows)
    _, _, half = fall(hole, args.step/2, 2*args.rows)
    r, rHalf = np.linalg.norm(p.pos), np.linalg.norm(half.pos)
    own = fallTime(GM, FROM, r)       #a fall from rest far away takes this long on its own clock, into either hole
    if hole == 'black':
      note = ('black: the faller moves with the space. it ends at %.5f rs at t %.4f s (exact %.4f s), its clock at %.4f s'
              ' (exact %.4f s); at half the step it ends at %.5f rs at t %.4f s (exact %.4f s). it crosses the horizon'
              ' at %.4f s, exactly' % (r/RS, p.t, own, p.pt, own, rHalf/RS, half.t, fallTime(GM, FROM, rHalf),
                                       fallTime(GM, FROM, RS)))
    else:
      exact = own - 2*(gpLessSchwarzschild(r) - gpLessSchwarzschild(FROM))
      note = ('white: the faller moves in against the outflow. at t %.4f s it is at %.6f rs (half step %.6f rs); exact'
              ' general relativity has it there at t %.4f s. its clock reads %.4f s (exact %.4f s), running at %.4f of'
              ' the white hole\'s time' % (p.t, r/RS, rHalf/RS, exact, p.pt, own, math.sqrt(1 - (p.w @ p.w)/C**2)))
    lines.append(note)
    columns = COLUMNS[:2] + ['ts'] + COLUMNS[2:] if hole == 'black' else COLUMNS
    made = [(write(folder, hole + 'fall', calc, rows, columns,
                   ['falling from rest far away into a %s hole, from %.2f rs at t = 0' % (hole, FROM/RS), note]), COLOUR, 'solid')]
    writeViewerFiles(folder, 'holeMaps_' + hole, made, preferences=PREFERENCES, frames=calc, background=HOLES[hole],
                     entry={'width': 4})
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('\n'.join(lines))


if __name__ == '__main__':
  main()
