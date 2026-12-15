"""the carrier test with no chi grid: each stream is general relativity's first post-Newtonian metric written exactly
in its own flow's time T_k = t + S_k/c^2 (seam_unit_lapse.py's ExactTime, its lapse not 1), the streams sharing one
clock, so that crossClock changes stream. mass path 1 past two equal bodies"""
import sys, os
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5')
import streams_carrier as sc
import seam_unit_lapse as ul
from engine.flow import SpecialFlowCalculator
from engine.metric import MetricCalculator


class StreamsExact(ul.ExactTime):
  commonClock = True

  def __init__(self, calc, choose):
    super().__init__(calc, transverse='flow')
    self.choose = choose
    self.field = calc.rayField()

  region = sc.Streams.region
  side = sc.Streams.side
  branch = sc.Streams.branch

  def W(self, x, region):
    return self.branch(x, region)

  def gradW(self, x, t, region):
    region = self.region(x, t) if region is None else region
    return -self.calc.flow(x, region, t)

  def clock(self, x, t, region):
    return -self.W(x, region), -self.gradW(x, t, region)


_plain = sc.calculator
def calculator(q, carrier, table):
  if carrier.startswith('exact '):
    pair = ul.bodies(q)
    flow = SpecialFlowCalculator(pair, 2)
    return MetricCalculator(StreamsExact(flow, sc.carriers(pair)[carrier[6:]][1]))
  return _plain(q, carrier, table)
sc.calculator = calculator

cache = '/Users/tom/code/notes/review/scratch/chi'
out = os.path.dirname(os.path.abspath(__file__))
jobs = [(1.0, 'exact ' + c, 'mass', 1, dt, cache) for c in ('circle left', 'circle left swapped', 'line 90', 'right alone', 'left alone') for dt in (0.05, 0.025)]
if __name__ == '__main__':
  with Pool(8) as pool:
    for key, (pts, times, regions, out_) in pool.imap_unordered(sc.run, jobs):
      name = '%s_%g' % (key[1].replace(' ', '_'), key[4])
      np.savez(os.path.join(out, name + '.npz'), pts=pts, times=times, regions=np.array(regions))
      print(name, len(pts), regions, flush=True)
  g = np.load(os.path.join(out, 'GR4_0.025.npz'))['pts']
  for c in ('circle left', 'circle left swapped', 'line 90', 'right alone', 'left alone'):
    name = 'exact_' + c.replace(' ', '_')
    a = sc.across(np.load(os.path.join(out, name + '_0.05.npz'))['pts'], g)
    b = sc.across(np.load(os.path.join(out, name + '_0.025.npz'))['pts'][::2], g)
    n = min(len(a), len(b))
    e = (4*b[:n] - a[:n])/3
    print('%-34s furthest with the step\'s error taken out %8.2f m   (raw at 0.05 %8.1f, at 0.025 %8.1f)'
          % ('exact time, ' + c, np.nanmax(abs(e)), np.nanmax(abs(a)), np.nanmax(abs(b))))
