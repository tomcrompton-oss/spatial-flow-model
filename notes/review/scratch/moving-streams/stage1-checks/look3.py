import sys
import numpy as np
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5')
import streams_carrier as sc
d = '/private/tmp/claude-501/s/536642335003/scratchpad/stage1_diag/'
L = lambda n: np.load(d + n + '.npz')['pts']
g = L('GR4_0.025')
for name in ('circle_left', 'line_90'):
  a = sc.across(L(name + '_0.05'), g)
  b = sc.across(L(name + '_0.025')[::2], g)
  c = sc.across(L(name + '_0.0125')[::4], g)
  n = min(len(a), len(b), len(c))
  a, b, c = a[:n], b[:n], c[:n]
  e1 = (4*b - a)/3           #from 0.05 and 0.025
  e2 = (4*c - b)/3           #from 0.025 and 0.0125
  print(name, ': extrapolated furthest from 0.05 and 0.025: %.1f m; from 0.025 and 0.0125: %.1f m' % (np.nanmax(abs(e1)), np.nanmax(abs(e2))))
  for t in (20, 30, 47, 60, 100, 150, 200, 270):
    i = int(round(t/0.05))
    print('   %4d s   raw 0.05 %+9.2f  0.025 %+9.2f  0.0125 %+9.2f   ratios %5.2f %5.2f   extrapolated %+8.2f  %+8.2f'
          % (t, a[i], b[i], c[i], (a[i]-b[i])/(b[i]-c[i]) if b[i] != c[i] else np.nan, 0, e1[i], e2[i]))
for name in ('circle_right', 'right_alone', 'circle_left_swapped'):
  a = sc.across(L(name + '_0.05'), g)
  b = sc.across(L(name + '_0.025')[::2], g)
  n = min(len(a), len(b))
  print(name, ': extrapolated furthest from 0.05 and 0.025: %.1f m' % np.nanmax(abs((4*b[:n] - a[:n])/3)))
