"""
a player for Part 5's The Second Order: two equal bodies on an eccentric orbit, deep in their field, moved at the
second order beyond Newton three ways from the same start (engine/second_order.py TwoBodies, Hamilton's equations):

  5.B   space built from the flow alone ('flow': Wilson and Mathews' Hamiltonian, which the two-body solve confirms)
  5.3   the flow with the carried field's near zone fed back ('flow+field', the field's pull found by quadrature)
  GR    general relativity's own (ADM's Hamiltonian), to compare with

5.3's orbit is general relativity's, so its path lies on general relativity's; 5.B's turns more slowly at this order,
and its orbit drifts behind. no radiation reaction: the orbit keeps its shape, so only the turning shows

the case: two bodies of 10 solar masses each, started at periastron with the velocity that gives general relativity's orbit apastron and periastron in the ratio
(1 + e)/(1 - e) (each model's momentum found to give that velocity) for semi-latus rectum
P = PLAYER_SEMILATUS GM/c^2 (20, about 590 km) and eccentricity 0.3, followed for TURNS radial periods. the orbits are drawn in the
centre of mass, in metres, with each earlier orbit fainter

checks (summary.log): each model's turning per radial period and its total, and 5.3 and 5.B against GR; the same
with the steps halved. the integrator is classic fourth-order Runge-Kutta at a fixed step, STEPS a Newtonian period

settings (environment): PLAYER_STEPS (steps a Newtonian radial period: 4000), PLAYER_TURNS (radial periods: 20), PLAYER_SEMILATUS (P over GM/c^2: 20)

writes logs/secondOrderPlayer/secondOrderPlayer_<datetime>/: summary.log; a csv of each body's path for each model;
the viewer files (secondOrderPlayer.full.json). there is no background: the bodies' flow at the second order is not
drawn

run: python3 studies/second_order_player.py      (a few minutes, most of it the field's quadrature for 5.3)
"""
import csv
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.constants import C, G, MS
from engine.logger import LOG_DIR
from engine.second_order import TwoBodies
from two_body_escapes import writeViewerFiles

MASS = 10*MS                                      #each body
NU = 0.25
SEMILATUS = float(os.environ.get('PLAYER_SEMILATUS', 20.0))
ECC = 0.3
STEPS = int(os.environ.get('PLAYER_STEPS', 4000))
TURNS = int(os.environ.get('PLAYER_TURNS', 20))
LENGTH = G*2*MASS/C**2                            #GM/c^2, the unit of length (m)
TIME = LENGTH/C                                   #GM/c^3, the unit of time (s)
MODELS = (('GR', 'general relativity'), ('flow', '5.B the flow alone'), ('flow+field', '5.3 the near zone fed back'))


_SPEED = []


def startSpeed():
  """the speed at periastron, rp = P/(1 + e), that gives general relativity's orbit apastron rp (1 + e)/(1 - e), so the
  orbit really has eccentricity e in that sense (Newton's speed there gives one far more eccentric at this depth)"""
  if _SPEED:
    return _SPEED[0]
  b = TwoBodies(NU, 'GR')
  rp = SEMILATUS/(1 + ECC)
  want = rp*(1 + ECC)/(1 - ECC)
  def apastron(v):
    s = np.array([rp, 0.0, 0.0, v])
    for _ in range(50):
      s[3] *= v/b.derivative(s)[1]
    h, r, top = 2*math.pi*(want**1.5)/4000, rp, rp
    for _ in range(20000):
      s = b.step(s, h)
      r = math.hypot(*s[:2])
      top = max(top, r)
      if r < top*(1 - 1e-9) and top > 1.01*rp:
        break
    return top
  lo, hi = 0.5*math.sqrt(1/rp), 1.0*math.sqrt(2/rp)
  for _ in range(50):
    mid = 0.5*(lo + hi)
    lo, hi = (mid, hi) if apastron(mid) < want else (lo, mid)
  _SPEED.append(0.5*(lo + hi))
  return _SPEED[0]


def follow(model, steps, b=None):
  """the orbit from periastron for TURNS Newtonian radial periods: times, states, and the periastra's angles"""
  b = b or TwoBodies(NU, model)
  j = math.sqrt(SEMILATUS)
  rp = SEMILATUS/(1 + ECC)
  s = np.array([rp, 0.0, 0.0, j/rp])
  speed = startSpeed()
  for _ in range(50):                             #the momentum that gives that velocity in this model
    s[3] *= speed/b.derivative(s)[1]
  T = 2*math.pi*(SEMILATUS/(1 - ECC*ECC))**1.5
  h = T/steps
  ts, ss, peri = [0.0], [s], [0.0]
  angle, prevAngle, rdotPrev = 0.0, 0.0, 0.0
  for k in range(int(TURNS*steps*5)):
    s = b.step(s, h)
    a = math.atan2(s[1], s[0])
    lastAngle = angle
    angle += (a - prevAngle + math.pi) % (2*math.pi) - math.pi
    prevAngle = a
    rdot = s[:2] @ b.derivative(s)[:2]
    if rdotPrev < 0 <= rdot:                      #periastron passed: its angle, interpolated within the step
      peri.append(lastAngle + (angle - lastAngle)*(-rdotPrev)/(rdot - rdotPrev))
    rdotPrev = rdot
    ts.append((k + 1)*h)
    ss.append(s)
    if len(peri) > TURNS:
      break
  return b, np.array(ts), np.array(ss), np.array(peri)


def main():
  folder = os.path.join(LOG_DIR, 'secondOrderPlayer', 'secondOrderPlayer_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = ['two bodies of %g solar masses each at the second order beyond Newton, from periastron with the same velocity'
           ' for P = %g GM/c^2 and e = %g, %d radial periods; no radiation reaction' % (MASS/MS, SEMILATUS, ECC, TURNS),
           'integrator: classic fourth-order Runge-Kutta, fixed step; GM/c^2 = %.1f km, GM/c^3 = %.4g s' %
           (LENGTH/1e3, TIME), '']
  runs, bodies = {}, {}
  for steps in (STEPS, STEPS//2):
    lines.append('%d steps a Newtonian radial period:' % steps)
    for model, label in MODELS:
      b, ts, ss, peri = follow(model, steps, bodies.get(model))
      bodies[model] = b
      runs[steps, model] = (ts, ss, peri)
      advance = np.diff(peri) - 2*math.pi
      lines.append('  %-28s turning beyond a full turn, per radial period: %.8f rad; over %d periods: %.6f rad'
                   % (label, advance.mean(), len(advance), advance.sum()))
    lines.append('')
  for steps in (STEPS, STEPS//2):
    gr = runs[steps, 'GR'][2]
    for model, label in MODELS[1:]:
      p = runs[steps, model][2]
      n = min(len(p), len(gr))
      lines.append('%d steps: %s against general relativity after %d radial periods: %+.6f rad'
                   % (steps, label, n - 1, p[n - 1] - gr[n - 1]))
  print('\n'.join(lines), flush=True)
  made = []
  colours = {'GR': ('#555555', '#555555'), 'flow': ('#c43b3b', '#e58a8a'), 'flow+field': ('#2a78d6', '#eb6834')}
  styles = {'GR': 'dotted', 'flow': 'solid', 'flow+field': 'solid'}
  for model, label in MODELS:
    ts, ss, _ = runs[STEPS, model]
    for n, sign in enumerate((1, -1)):
      name = 'body%d_%s' % (n + 1, {'GR': 'gr', 'flow': 'flowAlone', 'flow+field': 'fedBack'}[model])
      path = os.path.join(folder, name + '.csv')
      with open(path, 'w', newline='') as f:
        out = csv.writer(f)
        out.writerow(['t', 'pos_x', 'pos_y'])
        for t, s in list(zip(ts, ss))[::max(1, STEPS//200)]:
          out.writerow([t*TIME, sign*0.5*s[0]*LENGTH, sign*0.5*s[1]*LENGTH])
      with open(path[:-4] + '.log', 'w') as f:
        f.write('%s, body %d of two of %g solar masses at the second order beyond Newton (engine/second_order.py'
                ' TwoBodies, model %r); from periastron with the same velocity for P = %g GM/c^2, e = %g; %d steps a'
                ' radial period, classic fourth-order Runge-Kutta\n' % (label, n + 1, MASS/MS, model, SEMILATUS, ECC,
                                                                        STEPS))
      made.append((path, colours[model][n], styles[model]))
  writeViewerFiles(folder, 'secondOrderPlayer', made, preferences={'graduateOrbits': True})
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
