import sys
import numpy as np
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5')
import streams_carrier as sc
d = '/private/tmp/claude-501/s/536642335003/scratchpad/stage1_diag/'
L = lambda n: np.load(d + n + '.npz')
g = L('GR4_0.025')['pts']
D = sc.D
names = ('right_alone', 'circle_left', 'circle_left_swapped', 'line_90', 'circle_right')
E = {}
for name in names:
  a = sc.across(L(name + '_0.05')['pts'], g)
  b = sc.across(L(name + '_0.025')['pts'][::2], g)
  n = min(len(a), len(b))
  E[name] = (4*b[:n] - a[:n])/3
print('the error across general relativity\'s path with the step\'s error taken out (m), and its rate (m/s)')
print('  time  place (D)          ' + ''.join('%-22s' % n for n in names))
pts = L('line_90_0.05')['pts']
for t in (10, 15, 20, 25, 30, 35, 40, 47, 55, 70, 90, 110, 150, 270):
  i = int(round(t/0.05))
  row = '  %4d  (%+.3f, %+.3f)  ' % (t, pts[i][0]/D, pts[i][1]/D)
  for name in names:
    e = E[name]
    row += '%+8.2f %+6.3f       ' % (e[i], (e[i + 10] - e[i - 10])/1.0)
  print(row)
