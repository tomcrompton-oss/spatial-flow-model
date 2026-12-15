"""where stage 4's Sun's stream and stage 2's (StripAction) differ, on circles: the streams in
streams_circle.npz, or in the file given (a full run's streams.npz)"""
import math, os, sys
os.environ['STREAMS4_ORBIT'] = 'circle'
os.environ['STREAMS_FLOWS'] = 'strips'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
sys.path.insert(0, os.path.join(ROOT, 'studies'))
import numpy as np
import streams_eccentric as se
st = se.st
from engine.constants import AU
from engine.flow import turn
B = se.bodies('circle'); M = se.Motion(B)
#the streams file: streams_circle.npz, or the one given
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'streams_circle.npz')
print('the streams from', path)
fits = se.load(path, M)
calc = st.turningCalc(B)
W = calc.omega
strip = st.StripAction.of(calc.rayField())
tn = se.lr.T0
zJ = M.state(se.JUPITER, np.array([tn]))[0][0]
xs, ys = np.linspace(-0.05, 0.05, 21), np.concatenate([-np.geomspace(0.6, 0.085, 30), np.geomspace(0.085, 0.6, 30)])
rows = []
for X in xs:
  for Y in ys:
    x = zJ + np.array([X, Y])*AU
    got = strip.at(turn(x, -W*tn))
    p = fits[se.SUN].point(x, tn)
    if got is None or p is None:
      continue
    G = turn(got[1], W*tn)
    rows.append((X, Y, np.linalg.norm(p[1] - G), got[0] - p[0]))
rows = np.array(rows)
print('%d points; gradient differences: %s' % (len(rows), np.percentile(rows[:, 2], [50, 90, 99, 100])))
for X, Y, dg, dS in rows[np.argsort(-rows[:, 2])][:12]:
  print('  x %+.3f y %+.3f AU from Jupiter: gradients differ by %.2e m/s, S by %+.3e' % (X, Y, dg, dS))
print('S offset (StripAction less stage 4) where the gradients agree to 1e-5:',
      np.percentile(rows[rows[:, 2] < 1e-5, 3], [0, 50, 100]))
