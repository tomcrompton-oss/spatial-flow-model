"""stage 4's Sun's stream alone on circles, with the boxes' cover reported, against stage 2's (StripAction) on a grid
along the light; the comparison as sun_vs_strip.py's"""
import math, os, sys, time
os.environ['STREAMS4_ORBIT'] = 'circle'
os.environ['STREAMS_FLOWS'] = 'strips'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
sys.path.insert(0, os.path.join(ROOT, 'studies'))
import numpy as np
import streams_eccentric as se
st = se.st
from engine.constants import AU
from engine.flow import turn
w0 = time.time()
log = lambda s: print('%s  (%.0f s)' % (s, time.time() - w0), flush=True)
B = se.bodies('circle'); M = se.Motion(B)
sun, checks = se.build(M, se.SUN, log=log)
for tn, n, dg, dS, hj in checks:
  log('node %.0f s, %d paths held out: flow off theirs by %.1e m/s, S by %.1e m^2/s, Hamilton-Jacobi by %.1e of c^2'
      % (tn, n, dg, dS, hj))
calc = st.turningCalc(B)
W = calc.omega
strip = st.StripAction.of(calc.rayField())
tn = se.lr.T0
zJ = M.state(se.JUPITER, np.array([tn]))[0][0]
rows = []
for X in np.linspace(-0.05, 0.05, 21):
  for Y in np.concatenate([-np.geomspace(0.6, 0.085, 30), np.geomspace(0.085, 0.6, 30)]):
    x = zJ + np.array([X, Y])*AU
    got = strip.at(turn(x, -W*tn))
    p = sun.point(x, tn)
    if got is None or p is None:
      continue
    rows.append((X, Y, np.linalg.norm(p[1] - turn(got[1], W*tn)), got[0] - p[0]))
rows = np.array(rows)
log('%d points; the gradients differ by (50th, 90th, 99th percentiles, most) %s m/s'
    % (len(rows), np.array2string(np.percentile(rows[:, 2], [50, 90, 99, 100]), precision=2)))
for X, Y, dg, dS in rows[np.argsort(-rows[:, 2])][:8]:
  log('  x %+.3f y %+.3f AU from Jupiter: %.2e m/s, S by %+.3e m^2/s' % (X, Y, dg, dS))
x = np.array([se.lr.observer()[0], se.lr.observer()[1]])
got = strip.at(turn(x, -W*600.0))
log('at the observer, 600 s: stage 4 %s, StripAction %s m/s' % (-sun.point(x, 600.0)[1], -turn(got[1], W*600.0)))
