"""stage 2: the turning flow's table taken out to 6 AU, so that the Sun's branch reaches Jupiter: where each branch
reaches along the three rays, one potential's region with it, and the Sun's branch's flow against grad -(S - offset)"""
import math, sys, time
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import light_two_rays as lr
import engine.flow as ef
from engine.flow import SpecialFlowCalculator, turn
from engine.turning import TurningRayField
from engine.constants import AU, C

B = lr.bodies('turning J = 0, flat, on its orbit')
flow = SpecialFlowCalculator(B, 2, combine='turning')
flow.jacobi = 0.0
t0 = time.time()
key = [(b.mass, b.x, b.y, b.black) for b in flow.bodies] + [flow.direction] + ['turning', flow.omega, flow.jacobi]
field = TurningRayField(flow.bodies, flow.omega, 0.0, maxR=6*AU)
ef.RAY_TABLES[str(key)] = field
assert flow.rayField() is field
print('6 AU field built in %.1f s; offsets %s' % (time.time() - t0, field.offsets))
for k in (0, 1):
  print('  branch %d: crossings in rows %s; rows %d' % (k, field.crossings[k][:10], field.rows))
obs = lr.observer()
dj = lambda p: math.hypot(p[0] - lr.XJ, p[1])
for b in lr.NEAR + (lr.REFERENCE,):
  start = lr.emitter(b*lr.RJ)
  n = 4001
  rows = []
  for s in np.linspace(0, 1, n):
    p = start + (obs - start)*s
    t = np.linalg.norm(p - start)/C
    y = turn(p, -flow.omega*t)
    a0, a1 = field.action(y, 0), field.action(y, 1)
    rows.append((p, field.region(y), a0 is not None, a1 is not None, a0, a1))
  reg = [r[1] for r in rows]
  changes = [i for i in range(1, n) if reg[i] != reg[i - 1]]
  print('ray at %d R_J: one potential\'s region starts %d; changes %s' % (b, reg[0], ['to %d at %.4f AU from Jupiter (y %.4f AU)' % (reg[i], dj(rows[i][0])/AU, rows[i][0][1]/AU) for i in changes]))
  for k in (0, 1):
    gaps = [i for i in range(n) if not rows[i][2 + k]]
    if gaps:
      print('  branch %d misses %d of %d points: y from %.4f to %.4f AU, %.4f to %.4f AU from Jupiter' % (k, len(gaps), n, min(rows[i][0][1] for i in gaps)/AU, max(rows[i][0][1] for i in gaps)/AU, min(dj(rows[i][0]) for i in gaps)/AU, max(dj(rows[i][0]) for i in gaps)/AU))
    else:
      print('  branch %d reaches the whole ray' % k)
print('the Sun\'s branch: its flow against grad -(S - offset), and its angle from Jupiter\'s branch\'s flow:')
for dist in (0.05, 0.1, 0.2, 0.4, 0.6):
  for ang in (0.0, 1.57, 3.14, 4.71):
    y = np.array([lr.XJ, 0.0]) + dist*AU*np.array([math.cos(ang), math.sin(ang)])
    y = turn(y, -flow.omega*lr.T0)
    h = 1e4
    vals = [field.action(y + e, 0) for e in (np.array([h, 0]), np.array([-h, 0]), np.array([0, h]), np.array([0, -h]))]
    if any(v is None for v in vals):
      print('  %.2f AU from Jupiter at %.2f rad: the Sun\'s branch does not reach' % (dist, ang))
      continue
    g = -np.array([vals[0] - vals[1], vals[2] - vals[3]])/(2*h)
    x = turn(y, flow.omega*lr.T0)
    u0 = turn(flow.turningFlow(x, 0, lr.T0), -flow.omega*lr.T0)
    u1 = turn(flow.turningFlow(x, 1, lr.T0), -flow.omega*lr.T0)
    print('  %.2f AU from Jupiter at %.2f rad: |u| %.1f, |grad - u| %.3f; |u_Sun - u_Jupiter| %.1f m/s; S_Sun - S_Jupiter %.4g' % (dist, ang, np.linalg.norm(u0), np.linalg.norm(g - u0), np.linalg.norm(u0 - u1), field.action(y, 0) - field.action(y, 1)))
