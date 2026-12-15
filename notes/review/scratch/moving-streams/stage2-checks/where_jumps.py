import sys, math
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import streams_turning as st
from engine.constants import AU, C
from engine.flow import turn
lr = st.lr
B = lr.bodies(st.GR_CASE)
st.FLOWS = 'bicubic'
S = st.spacetime('flow', "Jupiter's stream all the way", B)
f = S.field
t = lr.T0
jup = S.bodies[1].at(t)
start = lr.emitter(10*lr.RJ); end = lr.observer()
n = (end - start)/np.linalg.norm(end - start)
perp = np.array([n[1], -n[0]])
closest = (jup - start) @ n
def J(x, k, d=20.0):
  return ((S.smoothFlow(x + d*perp, t, k)[0] - S.smoothFlow(x - d*perp, t, k)[0]) @ n)/(2*d)
for k, (lo, hi, ds) in ((1, (-3e9, 3e9, 2e4)), (0, (0.1*AU, 0.6*AU, 1e6))):
  s = closest + np.arange(lo, hi, ds)
  xs = [start + si*n for si in s]
  v = np.array([J(x, k) for x in xs])
  kink = np.abs(v[1:-1] - (v[2:] + v[:-2])/2)
  big = np.flatnonzero(kink > 20*np.median(kink))
  rowb = colb = 0
  sizes = {'row': [], 'column': []}
  for i in big:
    a, b = xs[i], xs[i + 2]
    def cellOf(x):
      y = turn(x, -S.omega*t) - f.pos[k]
      return math.log(math.hypot(*y)/f.minR)/f.du, (math.atan2(y[1], y[0]) % (2*math.pi))/f.dphi
    (ka, ma), (kb, mb) = cellOf(a), cellOf(b)
    kind = 'row' if int(ka) != int(kb) else ('column' if int(ma) != int(mb) else '?')
    if kind in sizes:
      sizes[kind].append(2*kink[i])
  print('stream %d: %d jumps; at rows %d (up to %.1e /s, median %.1e), at columns %d (up to %.1e, median %.1e)' % (k, len(big),
        len(sizes['row']), max(sizes['row'] or [0]), np.median(sizes['row'] or [0]), len(sizes['column']),
        max(sizes['column'] or [0]), np.median(sizes['column'] or [0])), flush=True)
