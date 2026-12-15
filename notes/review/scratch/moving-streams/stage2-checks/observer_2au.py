"""
observer_others.py's estimate for light_two_rays.py at other ray lengths: how much measuring both rays with one
observer moves the angles (the change in the flow at the observer between the two arrivals, across the ray, over c,
from the straight lines' arrival times), for the cases the pages quote and for general relativity in one potential's
time (engine/carried.py FreeFallTurning, jacobi = 0), whose 12.6 uas at 2 AU light_two_rays.py's notes give

python3 notes/review/scratch/moving-streams/stage2-checks/observer_2au.py [H in AU ...]
"""
import sys
sys.path.insert(0, 'studies'); sys.path.insert(0, '.')
import numpy as np
from engine.constants import C

GRT = 'GR in the turning time, on its orbit'
for h in (sys.argv[1:] or ['0.6', '2.0']):
  sys.argv = [sys.argv[0], h]
  sys.modules.pop('light_two_rays', None)
  import light_two_rays as L
  from engine.carried import FreeFallTurning
  x = L.observer()
  times = {b: np.linalg.norm(x - L.emitter(b*L.RJ))/C for b in L.NEAR + (L.REFERENCE,)}
  print('H = %.1f AU; the rays arrive %s s after the reference' % (L.H/L.AU, ', '.join(
    '%d R_J %.3f' % (b, times[b] - times[L.REFERENCE]) for b in L.NEAR)))
  for case in [c for c in L.CASES if 'orbit' in c] + [GRT]:
    S = FreeFallTurning(L.bodies(case), jacobi=0.0) if case == GRT else L.spacetime(case)
    uRef = S.flow(x, times[L.REFERENCE])
    out = []
    for b in L.NEAR:
      n = x - L.emitter(b*L.RJ)
      n = n/np.linalg.norm(n)
      d = S.flow(x, times[b]) - uRef
      out.append('%d R_J %+.3f uas' % (b, (d[0]*n[1] - d[1]*n[0])/C*L.UAS))
    print('  %-48s %s' % (case, ', '.join(out)), flush=True)
