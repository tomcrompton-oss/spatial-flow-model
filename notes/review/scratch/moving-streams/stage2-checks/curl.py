"""stage 2: the curl of each stream's flow along the three rays. the turning flow in the lab is a gradient, so its curl
is the table's error, and to first order it turns light by (1/c) times the curl's integral along the ray. so the
angle between a near ray and the reference ray is off by (1/c)(its integral along the near ray, less along the
reference ray). each stream's flow as ExactStreams has it (Jupiter's from LocalTurningFlow within 3e9 m of Jupiter),
the rays taken straight, in three parts: before 0.3 AU short of Jupiter, within 0.3 AU of it, after 0.3 AU past it.
the table's flows by default; STREAMS_FLOWS=bicubic for the smooth streams, whose flows are gradients, so that what
this finds for them is the check's own error (its differences 2e5 m across, its points 7.5e6 m apart)"""
import sys, math, os
os.environ.setdefault('STREAMS_FLOWS', 'table')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import streams_turning as st
from engine.constants import AU, C
lr = st.lr
print('the flows:', st.FLOWS)
B = lr.bodies(st.GR_CASE)
S = st.spacetime('exact', "Jupiter's stream all the way", B)
h = 2e5
def curl(x, t, k):
  ex, ey = np.array([h, 0.0]), np.array([0.0, h])
  return ((S.baseFlow(x + ex, t, k)[1] - S.baseFlow(x - ex, t, k)[1]) - (S.baseFlow(x + ey, t, k)[0] - S.baseFlow(x - ey, t, k)[0]))/(2*h)
parts = {}
for b in (1, 10, 100):
  start = lr.emitter(b*lr.RJ); end = lr.observer()
  n = 24001
  ys = np.linspace(start[1], end[1], n)
  for k in (0, 1):
    w = np.zeros(n)
    for i, y in enumerate(ys):
      x = start + (end - start)*(y - start[1])/(end[1] - start[1])
      t = (y - start[1])/C
      if k == 0 and np.linalg.norm(x - S.bodies[1].at(t)) < 0.05*AU:
        w[i] = np.nan                     #the Sun's stream is not used there
        continue
      w[i] = curl(x, t, k)
    dl = np.linalg.norm(end - start)/(n - 1)
    for name, sel in (('before', ys < -0.3*AU), ('within', abs(ys) <= 0.3*AU), ('after', ys > 0.3*AU)):
      v = w[sel]
      parts[(b, k, name)] = np.nansum(v)*dl/C*lr.UAS
    print('%3d R_J, %s stream: curl up to %.2e /s; (1/c) x its integral before 0.3 AU short %+.1f uas, within 0.3 AU %+.1f, after 0.3 AU past %+.1f'
          % (b, ("the Sun's", "Jupiter's")[k], np.nanmax(abs(w)), parts[(b, k, 'before')], parts[(b, k, 'within')], parts[(b, k, 'after')]), flush=True)
def carried(b, use):
  return sum(parts[(b, use[name], name)] for name in ('before', 'within', 'after'))
for label, use in (("Jupiter's all the way", {'before': 1, 'within': 1, 'after': 1}),
                   ("the Sun's beyond 0.3 AU", {'before': 0, 'within': 1, 'after': 0}),
                   ("the Sun's before 0.3 AU short", {'before': 0, 'within': 1, 'after': 1}),
                   ("the Sun's after 0.3 AU past", {'before': 1, 'within': 1, 'after': 0})):
  print('%-32s the angle off by about %+.1f uas at 1 R_J and %+.1f at 10 R_J' % (label, carried(1, use) - carried(100, use), carried(10, use) - carried(100, use)))
