"""stage 4 on the ellipse: the Sun's stream alone, built as studies/streams_eccentric.py now builds it (the larger
boxes, one survey for both), checked against paths it was not fitted to, at the three moments fitted and at two
moments between; streams_ellipse.py's check of the Sun's stream used the boxes before the change"""
import math, os, sys, time
os.environ['STREAMS4_ORBIT'] = 'ellipse'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
sys.path.insert(0, os.path.join(ROOT, 'studies'))
import numpy as np
import streams_eccentric as se
from engine.constants import AU, C

w0 = time.time()
log = lambda s: print('%s  (%.0f s)' % (s, time.time() - w0), flush=True)
M = se.Motion(se.bodies('ellipse'))
k = se.SUN
sun, checks = se.build(M, k, log=log)
for tn, n, dg, dS, hj in checks:
  log('node %.0f s, %d paths held out: flow off theirs by %.1e m/s, S by %.1e m^2/s, Hamilton-Jacobi by %.1e of c^2'
      % (tn, n, dg, dS, hj))
se.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sun_ellipse.npz'), {k: sun})
rng = np.random.default_rng(12)
cfg = se.SETTINGS[k]
for tc in (0.0, 0.25*se.CROSSING, 0.5*se.CROSSING, 0.75*se.CROSSING, se.CROSSING):
  zk, Vk, _ = (a[0] for a in M.state(k, np.array([tc])))
  zJ = M.state(se.JUPITER, np.array([tc]))[0][0] - zk
  toward = math.atan2(zJ[1], zJ[0])
  fall = (2/3)*np.linalg.norm(zJ)**1.5/math.sqrt(2*M.GM[k])
  thetas = toward + rng.uniform(-0.12, 0.12, 6000)
  taus = rng.uniform(0.88*fall, 1.12*fall, 6000)
  d0, w_, S0 = se.launch(M, k, tc + taus, thetas, cfg['r0'])
  mask, d, w, S, nearest = se.run(M, k, d0, w_, S0, tc + taus, [tc], h=cfg['h'], near=cfg['near'],
                                  hNear=cfg['hNear'])[tc]
  for x0, x1, y0, y1 in se.boxesFrom(M, k, cfg['boxes']):
    ok = (mask & (d[:, 0] >= x0) & (d[:, 0] <= x1) & (d[:, 1] >= y0) & (d[:, 1] <= y1) & (nearest >= se.CLOSEST))
    x = zk + d[ok]
    Sf, gf, rate = sun.at(x, tc)
    fin = np.isfinite(Sf)
    Phi = M.others(-1, x[fin], np.full(fin.sum(), tc))[0]
    dg = np.linalg.norm(-gf[fin] - (Vk + w[ok][fin]), axis=-1)
    log('at %.0f s, box y %.2f to %.2f AU (%d new paths): flow off theirs by %.1e m/s at most (99%% within %.1e,'
        ' median %.1e), S by %.1e m^2/s, Hamilton-Jacobi by %.1e of c^2'
        % (tc, (y0 - zJ[1])/AU, (y1 - zJ[1])/AU, fin.sum(), dg.max(), np.percentile(dg, 99), np.median(dg),
           np.abs(Sf[fin] - S[ok][fin]).max(), np.abs(rate[fin] - (np.sum(gf[fin]**2, -1)/2 - Phi)).max()/C**2))
