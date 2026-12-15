"""the check with no grid: a third, shorter step for the three largest figures left after extrapolating, to see
whether they are the step's next order. also general relativity's light path by Runge and Kutta at half its step"""
import os, sys
os.environ['STREAMS_FORM'] = 'exact'
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import streams_carrier as sc
cache = '/Users/tom/code/notes/review/scratch/chi'
out = os.path.dirname(os.path.abspath(__file__))
jobs = [(10.0, 'GR4', 'light', 0, 5e-4, cache), (10.0, 'GR4', 'light', 0, 2.5e-4, cache),
        (1.0, 'GR4', 'light', 0, 5e-4, cache)]
jobs += [(10.0, 'line 20', 'light', 0, dt, cache) for dt in (2e-3, 1e-3, 5e-4)]
jobs += [(1.0, 'circle right swapped', 'light', 0, dt, cache) for dt in (2e-3, 1e-3, 5e-4)]
jobs += [(1.0, 'circle left', 'mass', 1, dt, cache) for dt in (0.05, 0.025, 0.0125)]
if __name__ == '__main__':
  assert sc.FORM == 'exact'
  with Pool(6) as pool:
    for key, (pts, times, regions, got) in pool.imap_unordered(sc.run, sorted(jobs, key=lambda j: j[4]), chunksize=1):
      name = 'third_q%g_%s_%s%d_%g' % (key[0], key[1].replace(' ', '_'), key[2], key[3], key[4])
      np.savez(os.path.join(out, name + '.npz'), pts=pts, times=times)
      print(name, len(pts), flush=True)
