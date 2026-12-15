"""stage 2: is the curl that curl.py finds near Jupiter real? the circulation of each stream's flow round squares
centred where the 1 and 10 R_J rays pass Jupiter, by the trapezium rule on 4,000 points a side, for the smooth
streams and for the table's flows. a flow with no curl has none. and the smooth S's own gradient against its values'
differences 100 m across"""
import sys
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import streams_turning as st
from engine.constants import AU, C
from engine.flow import turn
lr = st.lr
B = lr.bodies(st.GR_CASE)
made = {}
for flows in ('bicubic', 'table'):
  st.FLOWS = flows
  made[flows] = st.spacetime('exact', "Jupiter's stream all the way", B)
t = lr.T0
jup = made['bicubic'].bodies[1].at(t)
def circulation(S, k, centre, side, n=4000):
  corners = [centre + side/2*np.array(c) for c in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]
  total = 0.0
  for a, b in zip(corners[:-1], corners[1:]):
    s = np.linspace(0, 1, n + 1)
    pts = a + np.outer(s, b - a)
    u = np.array([S.baseFlow(p, t, k) for p in pts])
    f = u @ (b - a)
    total += (f[0]/2 + f[1:-1].sum() + f[-1]/2)/n
  return total
for b in (1, 10):
  centre = jup + np.array([b*lr.RJ, 0.0])
  for side in (2e6, 2e7):
    for flows in ('bicubic', 'table'):
      c = circulation(made[flows], 1, centre, side)
      print("%2d R_J from Jupiter, a square %.0e m a side, Jupiter's stream, the %s flows: circulation %+.3e m^2/s, "
            "%+.2e /s over its area" % (b, side, flows, c, c/side**2), flush=True)
S = made['bicubic']
worst = 0.0
for r in (1, 3, 10, 100, 1000):
  for a in np.linspace(0, 2*np.pi, 7)[:-1]:
    y = turn(jup, -S.omega*t) + r*lr.RJ*np.array([np.cos(a), np.sin(a)])
    for k in (0, 1):
      got = S.smooth[k].at(y)
      if got is None:
        continue
      h = 100.0
      fd = np.array([(S.smooth[k].at(y + h*e)[0] - S.smooth[k].at(y - h*e)[0])/(2*h) for e in np.eye(2)])
      worst = max(worst, np.linalg.norm(fd - got[1])/np.linalg.norm(got[1]))
print('the smooth S: its gradient against its differences 100 m across, within %.1e (relative)' % worst)
