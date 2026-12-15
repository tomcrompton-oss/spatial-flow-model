"""stage 4's Jupiter's stream on circles, built as studies/streams_eccentric.py now builds it (one survey for both
boxes, widened, and each box's cover reported), checked against the paths held out; the build the full run will do"""
import os, sys, time
os.environ['STREAMS4_ORBIT'] = 'circle'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
sys.path.insert(0, os.path.join(ROOT, 'studies'))
import streams_eccentric as se
w0 = time.time()
log = lambda s: print('%s  (%.0f s)' % (s, time.time() - w0), flush=True)
M = se.Motion(se.bodies('circle'))
jupiter, checks = se.build(M, se.JUPITER, log=log)
for tn, n, dg, dS, hj in checks:
  log('node %.0f s, %d paths held out: flow off theirs by %.1e m/s, S by %.1e m^2/s, Hamilton-Jacobi by %.1e of c^2'
      % (tn, n, dg, dS, hj))
