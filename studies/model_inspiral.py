"""
a binary moving by the model's own rules, for the viewer (docs Part 5, Carrying the Waves): two 1.4 solar-mass neutron
stars moved by the model's two-body motion (EIH, Part 4's model 4.1) and drained of their energy at the flux the
carried wave field gives (model 5.2: the n = 2 wave's first-order term, the odd harmonics and the tail, as
studies/wave_field_chirp.py has them), beside the same binary moved by the model as it stood before the waves were
carried (model 5.1: EIH plus Burke and Thorne's reaction). both start on EIH's exact circle 100 km apart, in step, and
each is followed until its bodies are 40 km apart. 5.1's binary speeds up too fast (its rate is Peters' times
1 + 1.5x where general relativity's is 1 - 2.9x) and reaches 40 km first, ahead in its turning

the ring: 16 free particles in the 5.2 binary's waves, as binary_waves.py's ring - really far away along the binary's
axis, drawn beside it - with the strain from the quadrupole formula at the binary's own orbit (the carried field gives
that to its leading order), scaled so it reaches 0.3 at the end

checks (summary.log): each binary's time to 40 km and its orbits, and how the two differ; the same with the steps an
orbit halved (the binaries' and the ring's), so the numbers shown are converged; the integrator is the classic
fourth-order Runge-Kutta, at a fixed fraction of the orbit (engine/radiation.py Binary.run)

backgrounds (engine/backgrounds.py, modelInspiral.backgrounds.json, never added): the 5.2 stars' own flow at its true
scale, and the wave's flow about the ring, scaled up as its strain is

settings (environment): INSPIRAL_STEPS (the binaries' steps an orbit: 1000; half of it is run too, as the check)

writes logs/modelInspiral/modelInspiral_<datetime>/: summary.log; csvs of the four bodies' paths and the ring's
particles; modelInspiral.backgrounds.json; the viewer files (modelInspiral.full.json)

run: python3 studies/model_inspiral.py      (a few minutes)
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
from engine.radiation import BinaryWave, starFlow, starsFrame
from engine.constants import C, G, MS
from engine.logger import LOG_DIR
from engine.backgrounds import Backgrounds, polar, LOG_LINE
from grav_wave import strainMatrix
from two_body_escapes import writeViewerFiles
from wave_field_chirp import DrainedBinary, carried

M1 = M2 = 1.4*MS
START, END = 1.0e5, 4.0e4                  #the separations the binaries start and stop at (m)
STEPS = int(os.environ.get('INSPIRAL_STEPS', 1000))
DISTANCE = 3.0857e23                       #10 Mpc: only sets the true strain, which is scaled up to SHOWN
SHOWN = 0.3


def binary(kind, steps):
  """the binary moved by model 5.2 ('carried') or 5.1 ('5.1'), from EIH's circle at START until it is END apart"""
  b = DrainedBinary(M1, M2, START, carried(0.25) if kind == 'carried' else None)
  b.reaction = True                        #so Q''' is the true rate of Q'' with the drain in it (Binary.quadrupole)
  x0 = b.GM/(C*C*START)
  for _ in range(30):                      #EIH's exact circle at START: its x
    r, Om = b.circle(x0)
    x0 *= r/START
  r, Om = b.circle(x0)
  b.states[0] = np.array([r, 0.0, 0.0, Om*r])
  b.rMin = END
  b.run(10.0, steps)
  return b


def turns(b):
  """the orbit's angle at each kept state, unwound (radians)"""
  return np.unwrap([math.atan2(s[1], s[0]) for s in b.states])


def summary(steps):
  out = {}
  for kind in ('carried', '5.1'):
    b = binary(kind, steps)
    out[kind] = (b.merged, turns(b)[-1]/(2*math.pi), b)
  return out


def viewer(folder, bs):
  made = []
  tEnd = bs['carried'].merged
  for kind, colours, style in (('carried', ('#2a78d6', '#eb6834'), 'solid'), ('5.1', ('#8fb6e8', '#f2ac85'), 'dotted')):
    b = bs[kind]
    for n, (sign, mass) in enumerate(((1, M2), (-1, M1))):
      name = 'body%d_%s' % (n + 1, 'model' if kind == 'carried' else 'before')
      path = os.path.join(folder, name + '.csv')
      with open(path, 'w', newline='') as f:
        out = csv.writer(f)
        out.writerow(['t', 'pos_x', 'pos_y', 'v_x', 'v_y'])
        t = 0.0
        while t <= b.merged:
          s = b.state(t)
          k = sign*mass/b.M
          out.writerow([t, k*s[0], k*s[1], k*s[2], k*s[3]])
          t += 2*math.pi*math.hypot(*s[:2])/math.hypot(*s[2:])/48    #48 rows an orbit
      with open(path[:-4] + '.log', 'w') as f:
        f.write('%s\nbody %d: %.2f solar masses; %s\n'
                % (b.describe(), n + 1, mass/MS,
                   'model 5.2: EIH drained at the carried field\'s flux (F/F_N = 1 + %.5f x + %.5f x^1.5)'
                   % carried(0.25) if kind == 'carried' else "model 5.1: EIH plus Burke and Thorne's reaction"))
      made.append((path, colours[n], style))
  #the ring, in the 5.2 binary's waves
  b = bs['carried']
  centre, radius = np.array([3.0e5, 0.0]), 8.0e4
  peak = math.hypot(*BinaryWave(b, DISTANCE, delay=0.0).strain(tEnd))
  wave = BinaryWave(b, DISTANCE, centre=centre, delay=0.0, scale=SHOWN/peak)
  calc = SpecialFlowCalculator([], 2, wave=wave)
  ps = []
  for n in range(16):
    a = 2*math.pi*n/16
    p = Particle()
    round_ = radius*np.array([math.cos(a), math.sin(a)])
    p.pos = centre + round_ + strainMatrix(wave, 0.0) @ round_/2
    calc.initPW(p, np.array([0.0, 0.0]))
    ps.append(p)
  rows = [[] for _ in ps]
  t, step = 0.0, 0
  while t < tEnd:
    s = b.state(t)
    fgw = 2*math.sqrt(b.GM/b.semiMajorAxis(s)**3)/(2*math.pi)
    dt = min(1/fgw/200, tEnd - t)
    if step % 10 == 0:                     #20 rows a wave period
      for p, r in zip(ps, rows):
        r.append([p.t, p.pos[0], p.pos[1], p.v[0], p.v[1], p.u[0], p.u[1]])
    for p in ps:
      calc.move(p, dt)
    t = ps[0].t
    step += 1
  path = os.path.join(folder, 'ring.csv')
  with open(path, 'w', newline='') as f:
    out = csv.writer(f)
    out.writerow(['t', 'pos_x', 'pos_y', 'v_x', 'v_y', 'u_x', 'u_y'])
    for r in rows:
      out.writerows(r)
      out.writerow([''] * 7)
  with open(path[:-4] + '.log', 'w') as f:
    f.write("%s\n16 free particles on a ring of %g m round (%g, %g) m, in model 5.2's binary's waves; strain scaled to"
            " %g at the end\n" % (wave.describe(), radius, *centre, SHOWN))
  made.append((path, '#1baf7a', 'dotted'))
  #the backgrounds
  times = [r[0] for r in rows[0][::4]]
  bg = Backgrounds()
  bg.add("the stars' flow, true scale",
         "The stars' own flow of space at its true scale, for the binary moved by model 5.2: each star's inflow,"
         " sqrt(2GM/d), from where the star is at that moment, combined and pointing along g, the acceleration of"
         " space. It turns and shrinks with the stars as they spiral in."
         ).field("the stars' flow", starFlow(b), polar(0.02*START, 1000*START), [times[0]], starsFrame(b, times))
  bg.add('the wave about the ring, ×%.3g' % wave.scale,
         "The flow of space the ring moves in: the 5.2 binary's wave passing straight through the ring's plane - in"
         " truth far away along the binary's axis, drawn here beside it - a shear about the ring's centre, scaled up"
         " %.3g times as the strain is. Never added to the stars' flow, which is at its true scale." % wave.scale
         ).linear('the wave', calc, centre, 1.7*radius, [r[0] for r in rows[0][::2]])
  bg.write(os.path.join(folder, 'modelInspiral.backgrounds.json'))
  for path, *_ in made:
    with open(path[:-4] + '.log', 'a') as f:
      f.write('%s modelInspiral.backgrounds.json\n' % LOG_LINE)
  writeViewerFiles(folder, 'modelInspiral', made)
  return step


def main():
  folder = os.path.join(LOG_DIR, 'modelInspiral', 'modelInspiral_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = ["a binary moving by the model's own rules: two %.1f solar-mass bodies from %g km to %g km apart" %
           (M1/MS, START/1e3, END/1e3), 'model 5.2: EIH drained at the carried flux; model 5.1: EIH plus Burke and'
           " Thorne's reaction. integrator: classic fourth-order Runge-Kutta, a fixed fraction of the orbit a step", '']
  runs = {}
  for steps in (STEPS, STEPS//2):
    runs[steps] = summary(steps)
    lines.append('%d steps an orbit:' % steps)
    for kind, label in (('carried', 'model 5.2'), ('5.1', 'model 5.1')):
      t, n, _ = runs[steps][kind]
      lines.append('  %-10s reaches %g km at t = %.6f s, after %.4f orbits' % (label, END/1e3, t, n))
    lines.append('')
  (t2, n2, _), (t1, n1, _) = runs[STEPS]['carried'], runs[STEPS]['5.1']
  (u2, m2, _), (u1, m1, _) = runs[STEPS//2]['carried'], runs[STEPS//2]['5.1']
  lines.append('model 5.1 reaches %g km %.2f ms sooner and %.3f orbits fewer than model 5.2' % (END/1e3, 1e3*(t2 - t1),
               n2 - n1))
  lines.append('halving the steps changes the times by %.1e and %.1e s and the orbits by %.1e and %.1e'
               % (u2 - t2, u1 - t1, m2 - n2, m1 - n1))
  print('\n'.join(lines), flush=True)
  step = viewer(folder, {k: v[2] for k, v in runs[STEPS].items()})
  lines.append('viewer: the ring in %d steps (200 a wave period), to t = %.6f s' % (step, t2))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print(lines[-1])
  print('written to', folder)


if __name__ == '__main__':
  main()
