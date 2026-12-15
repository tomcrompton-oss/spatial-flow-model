"""light with exact-time streams (no chi grid): two equal bodies, path 0; ten to one, path 0 and path 4 (down the
right body's stream's tail)"""
import sys, os
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import exact      #StreamsExact, and streams_carrier's calculator taught the 'exact ' carriers
sc = exact.sc
cache = exact.cache
CARRIERS = ('left alone', 'right alone', 'line 90', 'line 90 swapped', 'circle left', 'circle left swapped')
CASES = [(1.0, 0), (10.0, 0), (10.0, 4)]
jobs = []
for q, which in CASES:
  jobs.append((q, 'GR4', 'light', which, 5e-4, cache))
  jobs += [(q, 'exact ' + c, 'light', which, dt, cache) for c in CARRIERS for dt in (2e-3, 1e-3)]
if __name__ == '__main__':
  with Pool(8) as pool:
    out = dict(pool.map(sc.run, jobs, chunksize=1))
  for q, which in CASES:
    print('%s, %s' % ('two equal bodies' if q == 1 else 'ten to one', sc.LIGHT[which][0]))
    ref = out[(q, 'GR4', 'light', which, 5e-4)]
    for c in CARRIERS:
      a, b = out[(q, 'exact ' + c, 'light', which, 2e-3)], out[(q, 'exact ' + c, 'light', which, 1e-3)]
      late = [sc.later(r[:2], ref[:2])*1e9 for r in (a, b)]
      print('   exact time, %-20s %8.3f m   later %+7.3f ns   regions: %s'
            % (c, sc.extrapolated(a[0], b[0], ref[0]), (4*late[1] - late[0])/3, ' > '.join(sc.NAMES[r] for r in b[2])))
