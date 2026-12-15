"""the same mass path, circle left and line 90 at 0.0125 s, and circle right and right alone at 0.05 and 0.025 s"""
import sys, os
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5')
import streams_carrier as sc
cache = '/Users/tom/code/notes/review/scratch/chi'
out = os.path.dirname(os.path.abspath(__file__))
jobs = [(1.0, c, 'mass', 1, 0.0125, cache) for c in ('circle left', 'line 90')]
jobs += [(1.0, c, 'mass', 1, dt, cache) for c in ('circle right', 'right alone', 'circle left swapped') for dt in (0.05, 0.025)]
if __name__ == '__main__':
  with Pool(8) as pool:
    for key, (pts, times, regions, out_) in pool.imap_unordered(sc.run, jobs):
      name = '%s_%g' % (key[1].replace(' ', '_'), key[4])
      np.savez(os.path.join(out, name + '.npz'), pts=pts, times=times, regions=np.array(regions))
      print(name, len(pts), regions, flush=True)
