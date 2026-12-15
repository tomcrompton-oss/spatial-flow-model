import sys
import numpy as np
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5')
import streams_carrier as sc
d = '/private/tmp/claude-501/s/536642335003/scratchpad/stage1_diag/'
L = lambda n: np.load(d + n + '.npz')
D = sc.D
g05, g025 = L('GR4_0.05')['pts'], L('GR4_0.025')['pts']
#the reference's own error: RK4 at 0.05 against RK4 at 0.025
a = sc.across(g05, g025)
print("general relativity by Runge and Kutta, 0.05 s against 0.025 s: furthest across %.3f m" % np.nanmax(abs(a)))
for name in ('circle_left', 'line_90'):
  c, f = L(name + '_0.05'), L(name + '_0.025')
  for ref, rname in ((g05, 'RK4 0.05'), (g025, 'RK4 0.025')):
    A = sc.across(c['pts'], ref)
    B = sc.across(f['pts'][::2], ref)
    n = min(len(A), len(B))
    e = (4*B[:n] - A[:n])/3
    print('%-12s against %s: extrapolated furthest %.1f m' % (name, rname, np.nanmax(abs(e))))
  #where along the path, every 10 s, and where the region changes
  pts = c['pts']
  regs = []
  calc = sc.calculator(1.0, name.replace('_', ' '), sc.ul.tables(1.0, '/Users/tom/code/notes/review/scratch/chi'))
  S = calc.spacetime
  prev = None
  for i in range(0, n):
    r = S.region(pts[i], 0.0)
    if r != prev:
      regs.append((i, r))
      prev = r
  print('   changes of region (time s, place D):', ', '.join('%.2f s (%.3f, %.3f) %s' % (i*0.05, pts[i][0]/D, pts[i][1]/D, sc.NAMES[r]) for i, r in regs))
  for i in list(range(0, n, 100)) + [n - 1]:
    print('   %6.1f s  at (%+.3f, %+.3f) D  across %+9.2f m' % (i*0.05, pts[i][0]/D, pts[i][1]/D, e[i]))
