"""stage 2: the smooth action (streams_turning.py SmoothAction) against the ray table. its value against the table's
S at the table's nodes and between them; its gradient against the table's flow (the paths' directions) along the
three rays, for each branch; and its flow's curl there, by central differences, which should be only their rounding"""
import sys, math
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import streams_turning as st
from engine.flow import turn
from engine.constants import AU, C
lr = st.lr
B = lr.bodies(st.GR_CASE)
calc = st.turningCalc(B)
field = calc.rayField()
sm = [st.SmoothAction(field, k) for k in (0, 1)]
for k in (0, 1):
  worst = 0.0
  for row in (300, 500, 640):
    for col in (5, 700, 1500):
      r = field.minR*math.exp(row*field.du); a = col*field.dphi
      y = field.pos[k] + r*np.array([math.cos(a), math.sin(a)])
      got = sm[k].at(y)
      if got is not None and field.covered[k][row, col]:
        worst = max(worst, abs(got[0] - field.actions[k][row, col])/abs(field.actions[k][row, col]))
  print('branch %d: at the nodes, the smooth S is within %.1e of the table\'s (relative)' % (k, worst))
h = 2e5
for b in (1, 10, 100):
  start = lr.emitter(b*lr.RJ); end = lr.observer()
  for k in (0, 1):
    diff, curl, value = [], [], []
    for yv in np.linspace(-0.6*AU, 0.6*AU, 1201):
      x = start + (end - start)*(yv - start[1])/(end[1] - start[1])
      y = turn(x, -calc.omega*lr.T0)
      if k == 0 and np.linalg.norm(y - field.pos[1]) < 0.05*AU:
        continue
      got = sm[k].at(y)
      if got is None:
        continue
      flowTable = turn(calc.turningFlow(turn(y, calc.omega*lr.T0), k, lr.T0), -calc.omega*lr.T0)
      diff.append((abs(yv)/AU, np.linalg.norm(-got[1] - flowTable)))
      g = lambda e: -sm[k].at(y + e)[1]
      ex, ey = np.array([h, 0.0]), np.array([0.0, h])
      curl.append(abs(((g(ex)[1] - g(-ex)[1]) - (g(ey)[0] - g(-ey)[0]))/(2*h)))
      value.append(abs(got[0] - (field.action(y, k) - field.offsets[k])))
    diff = np.array(diff)
    far = diff[diff[:, 0] > 0.3]
    print('%3d R_J, branch %d: its gradient from the table\'s flow by %.2f m/s at most (%.2f beyond 0.3 AU of Jupiter); curl up to %.1e /s; S from the table\'s by %.1e m^2/s^2 at most'
          % (b, k, diff[:, 1].max(), far[:, 1].max(), max(curl), max(value)), flush=True)
