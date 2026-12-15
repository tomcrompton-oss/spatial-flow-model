"""
a player for Part 5's A Wave Is a Flow of Space: why a wave travelling across the plane needs curved space. a 100 Hz
plus wave travels along x, in the plane, at a strain of h = SHOWN (large, so it shows). rows of free particles move
along the wave at SPEED of light's speed, at heights y0 = 0.1, 0.2 and 0.3 wavelengths above and below its line,
started the same way by two movers:

  5.A           the wave as a flow of flat space (SpecialFlowCalculator with engine/waves.py PlaneWave)
  curved space  the same flow with space curved by how the flow varies along the wave, as the model now holds it
                (engine/metric.py WaveSpacetime 'flow', MetricCalculator)

general relativity keeps each particle at its transverse-traceless height, so in these coordinates, which measure real
distances, y = y0 (1 + h/2) at the wave's phase where the particle is. with curved space the particles stay there; in
flat space they wander off it

checks (summary.log): each particle's largest departure from general relativity's height, as a fraction of y0, for
both movers; the same with the step halved. at this large strain the departures also hold terms in h^2, which general
relativity's height to first order in h leaves out: the real test is studies/grav_wave_curved.py, at h = 1e-6

backgrounds (engine/backgrounds.py, waveAcrossPlayer.backgrounds.json): the wave's flow, u = (1/2) h'(t - x/c) y along
y, sweeping across, which both movers share; it is drawn at the wave's true strain for this run

settings (environment): ACROSS_STRAIN (h: 0.1), ACROSS_SPEED (v/c: 0.5), ACROSS_STEPS (steps a wave period: 1000)

writes logs/waveAcrossPlayer/waveAcrossPlayer_<datetime>/: summary.log; a csv of each mover's particles;
waveAcrossPlayer.backgrounds.json; the viewer files (waveAcrossPlayer.full.json)

run: python3 studies/wave_across_player.py      (under a minute)
"""
import csv
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import SpecialFlowCalculator, Particle
from engine.metric import MetricCalculator, WaveSpacetime
from engine.waves import PlaneWave
from engine.constants import C
from engine.logger import LOG_DIR
from engine.backgrounds import Backgrounds, box, LOG_LINE
from two_body_escapes import writeViewerFiles

FREQUENCY = 100.0
WAVELENGTH = C/FREQUENCY
SHOWN = float(os.environ.get('ACROSS_STRAIN', 0.1))
SPEED = float(os.environ.get('ACROSS_SPEED', 0.5))
STEPS = int(os.environ.get('ACROSS_STEPS', 1000))
PERIODS = 2
HEIGHTS = (0.1, 0.2, 0.3, -0.1, -0.2, -0.3)


def wave():
  return PlaneWave(plus=SHOWN, frequency=FREQUENCY, phasePlus=0.4, start=-1.0, along=(1, 0))


def movers(w):
  return (('5.A', 'flat flow', SpecialFlowCalculator([], 2, wave=w)),
          ('curved', 'curved space', MetricCalculator(WaveSpacetime(w, 'flow'))))


def run(steps):
  """each mover's particles: rows (t, x, y) every steps/50 steps, and each one's largest departure from GR's height"""
  w = wave()
  out = {}
  for key, label, mover in movers(w):
    paths, worst = [], []
    for k in HEIGHTS:
      y0 = k*WAVELENGTH
      p = Particle()
      tau = w.when(np.array([0.0, y0]) + w.centre, 0.0)
      p.pos = w.centre + np.array([0.0, y0*(1 + w.strain(tau)[0]/2)])
      mover.initPV(p, np.array([SPEED*C, y0*w.rate(tau)[0]*(1 - SPEED)/2]))
      rows, off = [(p.t, p.pos[0], p.pos[1])], 0.0
      for n in range(PERIODS*steps):
        mover.move(p, 1/FREQUENCY/steps)
        tau = w.when(np.array([p.pos[0], 0.0]) + w.centre, p.t)
        off = max(off, abs(p.pos[1] - y0*(1 + w.strain(tau)[0]/2))/abs(y0))
        if (n + 1) % max(1, steps//50) == 0:
          rows.append((p.t, p.pos[0], p.pos[1]))
      paths.append(rows)
      worst.append(off)
    out[key] = (label, paths, worst)
  return out


def main():
  folder = os.path.join(LOG_DIR, 'waveAcrossPlayer', 'waveAcrossPlayer_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = ['a %g Hz plus wave along x at h = %g; free particles moving along it at %g c, at heights %s wavelengths, for'
           ' %d periods' % (FREQUENCY, SHOWN, SPEED, ', '.join('%g' % k for k in HEIGHTS), PERIODS),
           "integrators: SpecialFlowCalculator's step (5.A) and MetricCalculator's (curved space), fixed steps", '']
  runs = {steps: run(steps) for steps in (STEPS, STEPS//2)}
  for steps, out in runs.items():
    lines.append('%d steps a wave period: the largest departure from general relativity\'s height, over y0' % steps)
    for key, (label, _, worst) in out.items():
      lines.append('  %-14s %s' % (label, '  '.join('%.4f' % v for v in worst)))
    lines.append('')
  print('\n'.join(lines), flush=True)
  made = []
  colours = {'5.A': '#c43b3b', 'curved': '#2a78d6'}
  for key, (label, paths, _) in runs[STEPS].items():
    path = os.path.join(folder, 'particles_%s.csv' % ('flat' if key == '5.A' else 'curved'))
    with open(path, 'w', newline='') as f:
      out = csv.writer(f)
      out.writerow(['t', 'pos_x', 'pos_y'])
      for rows in paths:
        out.writerows(rows)
        out.writerow([''] * 3)
    with open(path[:-4] + '.log', 'w') as f:
      f.write('%s: %d free particles moving along a %g Hz plus wave (h = %g, travelling along x) at %g c, at heights'
              ' %s wavelengths; %d steps a wave period\n%s waveAcrossPlayer.backgrounds.json\n'
              % (label, len(HEIGHTS), FREQUENCY, SHOWN, SPEED, ', '.join('%g' % k for k in HEIGHTS), STEPS, LOG_LINE))
    made.append((path, colours[key], 'solid' if key == 'curved' else 'dotted'))
  w = wave()
  bg = Backgrounds()
  times = np.linspace(0.0, PERIODS/FREQUENCY, 41)
  bg.add("the wave's flow, h = %g" % SHOWN,
         "The flow of space in the wave, at the strain this run uses: u = (1/2) h'(t - x/c) y, along y only, sweeping"
         " across from left to right at the speed of light. Both movers share this flow; with curved space, space is"
         " also curved by how the flow varies along the wave, which the arrows do not show."
         ).field("the wave's flow", SpecialFlowCalculator([], 2, wave=w),
                 box(-0.1*WAVELENGTH, 1.2*WAVELENGTH, -0.4*WAVELENGTH, 0.4*WAVELENGTH, 40, 24), times)
  bg.write(os.path.join(folder, 'waveAcrossPlayer.backgrounds.json'))
  writeViewerFiles(folder, 'waveAcrossPlayer', made)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
