"""
how much the same mismatch moves light_two_rays.py's and eccentric_light.py's angles (light_two_rays.py measured, as
observer_check.py): the model measures each ray with the flow at the observer when that ray arrives, and GR with the
flow when the reference ray arrives. the difference is the change in the flow between the two arrivals, across the
ray, over c. the arrival times are the straight lines' (each ray leaves its emitter at t = 0); the model's own clocks
may read a little differently, but only the gap between the arrivals matters, and that is the same

python3 notes/review/scratch/moving-streams/stage2-checks/observer_others.py
"""
import math, sys
sys.path.insert(0, 'studies'); sys.path.insert(0, '.')
import numpy as np
from engine.constants import C


def report(L, cases, label):
  x = L.observer()
  times = {b: np.linalg.norm(x - L.emitter(b*L.RJ))/C for b in L.NEAR + (L.REFERENCE,)}
  print('%s (H = %.1f AU; the rays arrive %s s after the reference):' % (label, L.H/L.AU, ', '.join(
    '%d R_J %.3f' % (b, times[b] - times[L.REFERENCE]) for b in L.NEAR)))
  for case in cases:
    S = L.spacetime(case)
    uRef = S.flow(x, times[L.REFERENCE])
    out = []
    for b in L.NEAR:
      n = x - L.emitter(b*L.RJ)
      n = n/np.linalg.norm(n)
      d = S.flow(x, times[b]) - uRef
      out.append('%d R_J %+.3f uas' % (b, (d[0]*n[1] - d[1]*n[0])/C*L.UAS))
    print('  %-48s %s' % (case, ', '.join(out)))


sys.argv = [sys.argv[0]]
import light_two_rays as L2
report(L2, [c for c in L2.CASES if 'orbit' in c], 'light_two_rays.py')
for h in ('0.3', '0.6'):
  sys.argv = [sys.argv[0], h]
  for m in [k for k in sys.modules if k in ('eccentric_light', 'light_two_rays')]:
    del sys.modules[m]
  import eccentric_light as E
  report(E.L, list(E.L.CASES), 'eccentric_light.py')
