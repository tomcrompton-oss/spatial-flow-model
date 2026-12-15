"""stage 2, a first look: along light_two_rays.py's three rays (1, 10 and 100 R_J), which branch of the turning flow
with J = 0 is the region (one potential's seam), and where each branch's paths reach (action not None); and whether
each branch's flow is the gradient of -(S - its offset), which the crossing by one clock needs"""
import math, sys, time
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import light_two_rays as lr
from engine.flow import SpecialFlowCalculator, turn
from engine.constants import AU, C

t0 = time.time()
B = lr.bodies('turning J = 0, flat, on its orbit')
flow = SpecialFlowCalculator(B, 2, combine='turning')
flow.jacobi = 0.0
field = flow.rayField()
print('field built in %.1f s; offsets %s; omega %.3e; R_J %.3e m; H %.3f AU' % (time.time() - t0, field.offsets, flow.omega, lr.RJ, lr.H/AU))
for k in (0, 1):
  print('  branch %d: crossings in rows %s' % (k, field.crossings[k][:10]))
obs = lr.observer()
for b in lr.NEAR + (lr.REFERENCE,):
  start = lr.emitter(b*lr.RJ)
  print('ray at %d R_J: emitter %s AU, observer %s AU' % (b, np.round(start/AU, 4), np.round(obs/AU, 4)))
  n = 2001
  pts = [start + (obs - start)*s for s in np.linspace(0, 1, n)]
  rows = []
  for p in pts:
    t = np.linalg.norm(p - start)/C
    y = turn(p, -flow.omega*t)
    a0, a1 = field.action(y, 0), field.action(y, 1)
    rows.append((p, field.region(y), a0 is not None, a1 is not None))
  reg = [r[1] for r in rows]
  changes = [i for i in range(1, n) if reg[i] != reg[i - 1]]
  dj = lambda p: math.hypot(p[0] - lr.XJ, p[1])
  print('  one potential\'s region along it: starts %d; changes at %s' % (reg[0], ['%d at %.4f AU from Jupiter' % (reg[i], dj(rows[i][0])/AU) for i in changes]))
  for k in (0, 1):
    cov = [r[2 + k] for r in rows]
    gaps = [i for i in range(n) if not cov[i]]
    if gaps:
      print('  branch %d does not reach %d of %d points, from %.4f to %.4f AU from Jupiter (closest %.1f R_J)' % (k, len(gaps), n, min(dj(rows[i][0]) for i in gaps)/AU, max(dj(rows[i][0]) for i in gaps)/AU, min(dj(rows[i][0]) for i in gaps)/lr.RJ))
    else:
      print('  branch %d reaches the whole ray' % k)
#the flow against grad -(S - offset), at a few points where each branch reaches
print('the flow against the gradient of -(S - offset), each branch (m/s):')
for k in (0, 1):
  for dist in (0.01, 0.05, 0.2, 0.5):
    for ang in (0.3, 1.9, 3.5):
      y = np.array([lr.XJ, 0.0]) + dist*AU*np.array([math.cos(ang), math.sin(ang)])
      y = turn(y, -flow.omega*lr.T0)
      h = 1e4
      vals = [field.action(y + e, k) for e in (np.array([h, 0]), np.array([-h, 0]), np.array([0, h]), np.array([0, -h]))]
      if any(v is None for v in vals):
        continue
      g = -np.array([vals[0] - vals[1], vals[2] - vals[3]])/(2*h)
      u = turn(flow.turningFlow(turn(y, flow.omega*lr.T0), k, lr.T0), -flow.omega*lr.T0)
      print('  branch %d, %.2f AU from Jupiter at %.1f rad: |u| %.1f, |grad - u| %.4f' % (k, dist, ang, np.linalg.norm(u), np.linalg.norm(g - u)))
