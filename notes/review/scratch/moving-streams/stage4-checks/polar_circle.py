"""stage 4's first check: Jupiter's stream round Jupiter on stage 2's circles, from its own paths, fitted (a Chebyshev
series in log distance of Fourier series in angle, at three moments), against the paths it was not fitted to and
against stage 2's flow there (the 6 AU turning table's, J = 0)"""
import math, os, sys, time
os.environ['STREAMS4_ORBIT'] = 'circle'
os.environ['STREAMS_FLOWS'] = 'table'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
sys.path.insert(0, os.path.join(ROOT, 'studies'))
import numpy as np
import streams_eccentric as se
st = se.st
from engine.constants import AU

ANGLES, TIMES = int(os.environ.get('ANGLES', '64')), int(os.environ.get('TIMES', '64'))
DEG, HARM = int(os.environ.get('DEG', '24')), int(os.environ.get('HARM', '12'))
B = se.bodies('circle')
M = se.Motion(B)
k = se.JUPITER
pf = se.PolarFit(3e7, 0.1*AU, DEG, HARM)
coefs, held = [], []
w0 = time.time()
for tn in se.NODES:
  th = 2*math.pi*(np.arange(ANGLES) + 0.5)/ANGLES
  taus = np.exp(np.linspace(math.log(60.0), math.log(1.2e6), TIMES))
  TA, TH = np.meshgrid(tn + taus, th, indexing='ij')
  TA, TH = TA.ravel(), TH.ravel() + 0.37*np.arange(TA.size) % 1*2*math.pi/ANGLES   #angles staggered by time
  d0, w0_, S0 = se.launch(M, k, TA, TH, 1e6)
  mask, d, w, S, _ = se.run(M, k, d0, w0_, S0, TA, [tn], h=1e-3, near=1e8, hNear=5e-4)[tn]
  E = M.energy(k, np.array([tn]))[0][0]
  z, V, _ = (a[0] for a in M.state(k, np.array([tn])))
  r = np.linalg.norm(d, axis=-1)
  ok = mask & pf.covers(d)
  R = S - (se.inflowAction(M.GM[k], E, r)[0] - d @ V)
  gR = -w - (np.sqrt(2*M.GM[k]/r + 2*E)/r)[:, None]*d
  rng = np.random.default_rng(1)
  hold = ok & (rng.random(len(ok)) < 0.15)
  use = ok & ~hold
  coefs.append(pf.fit(d[use], R[use], gR[use]))
  held.append((tn, z + d[hold], V + w[hold], S[hold]))
  print('node %.0f s: %d paths in reach, fitted to %d (%.0f s so far)' % (tn, ok.sum(), use.sum(), time.time() - w0))
stream = se.Stream(M, k, se.NODES, [(pf, np.array(coefs))])
calc = st.turningCalc(B)
from engine.carried import FreeFallTurning
F = FreeFallTurning(B)
for tn, x, v, S in held:
  Sf, gf, rate = stream.at(x, tn)
  dg = np.linalg.norm(-gf - v, axis=-1)
  dS = np.abs(Sf - S)
  Phi = M.others(-1, x, np.full(len(x), tn))[0]
  hj = np.abs(rate - (np.sum(gf*gf, -1)/2 - Phi))
  r = np.linalg.norm(x - M.state(k, np.array([tn]))[0][0], axis=-1)
  table = np.array([calc.turningFlow(xi, k, tn) for xi in x])
  dt = np.linalg.norm(-gf - table, axis=-1)
  local = np.array([F.baseFlow(xi, tn, k) for xi in x])
  dl = np.linalg.norm(-gf - local, axis=-1)
  print('node %.0f s, %d paths held out:' % (tn, len(x)))
  for lo, hi in ((3e7, 7e7), (7e7, 3e8), (3e8, 3e9), (3e9, 0.1*AU)):
    s = (r >= lo) & (r < hi)
    print('  r %.0e to %.0e m (%d): flow off its paths by %.1e m/s, S by %.1e m^2/s, Hamilton-Jacobi by %.1e of c^2;'
          ' off the table\'s flow by %.1e m/s (median %.1e), FreeFallTurning\'s by %.1e' % (lo, hi, s.sum(), dg[s].max(), dS[s].max(), hj[s].max()/se.C**2,
                                                  dt[s].max(), np.median(dt[s]), dl[s].max()))
