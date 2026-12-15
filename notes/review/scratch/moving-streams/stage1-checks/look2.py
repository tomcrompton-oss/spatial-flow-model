import sys
import numpy as np
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5')
import streams_carrier as sc
d = '/private/tmp/claude-501/s/536642335003/scratchpad/stage1_diag/'
L = lambda n: np.load(d + n + '.npz')
D = sc.D
g = L('GR4_0.025')['pts']
for name in ('circle_left', 'line_90'):
  A = sc.across(L(name + '_0.05')['pts'], g)
  Bf = sc.across(L(name + '_0.025')['pts'], g)
  B = Bf[::2]
  n = min(len(A), len(B))
  e = (4*B[:n] - A[:n])/3
  print(name)
  for t in list(np.arange(18.0, 23.01, 0.5)) + list(np.arange(45.0, 50.01, 0.5)):
    i = int(round(t/0.05))
    print('  %5.2f s  0.05: %+9.3f  0.025: %+9.3f  extrapolated %+9.3f   (fine run at half steps: %+9.3f)' % (t, A[i], B[i], e[i], Bf[2*i + 1]))
