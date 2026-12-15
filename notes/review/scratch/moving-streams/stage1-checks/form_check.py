import sys
from multiprocessing import Pool
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import streams_carrier as sc
cache = '/Users/tom/code/notes/review/scratch/chi'
jobs = [(10.0, 'GR4', 'light', 0, 5e-4, cache), (10.0, 'right alone', 'light', 0, 2e-3, cache), (10.0, 'right alone', 'light', 0, 1e-3, cache)]
if __name__ == '__main__':
  with Pool(3) as pool:
    out = dict(pool.map(sc.run, jobs, chunksize=1))
  a, b, ref = out[jobs[1][:5]], out[jobs[2][:5]], out[jobs[0][:5]]
  print('form %s: ten to one, path 0, right alone: %.3f m with the step\'s error taken out' % (sc.FORM, sc.extrapolated(a[0], b[0], ref[0])))
