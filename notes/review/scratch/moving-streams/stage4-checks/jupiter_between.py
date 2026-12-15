"""where Jupiter's stream on the ellipse (streams_ellipse.npz) misses new paths round Jupiter most, between the moments
fitted: streams_ellipse.py's first check, the same paths (the same seed), with the worst of them listed"""
import math, os, sys
os.environ['STREAMS4_ORBIT'] = 'ellipse'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../..', 'studies'))
import numpy as np
import streams_eccentric as se
from engine.constants import AU
M = se.Motion(se.bodies('ellipse'))
fits = se.load(os.path.join(HERE, 'streams_ellipse.npz'), M)
J = fits[se.JUPITER]
rng = np.random.default_rng(11)
cfg = se.SETTINGS[se.JUPITER]
for tc in (0.25*se.CROSSING,):
  n = 1500
  tau = np.exp(rng.uniform(math.log(cfg['tauLo']), math.log(cfg['tauHi']), n))
  th = rng.uniform(0, 2*math.pi, n)
  d0, w_, S0 = se.launch(M, se.JUPITER, tc + tau, th, cfg['r0'])
  mask, d, w, S, _ = se.run(M, se.JUPITER, d0, w_, S0, tc + tau, [tc], h=cfg['h'], near=cfg['near'],
                            hNear=cfg['hNear'])[tc]
  z, V, _ = (a[0] for a in M.state(se.JUPITER, np.array([tc])))
  r = np.linalg.norm(d, axis=-1)
  ok = mask & (r > 3e7) & (r < se.RSWITCH)
  Sf, gf, rate = J.at(z + d[ok], tc)
  dg = np.linalg.norm(-gf - (V + w[ok]), axis=-1)
  print('%d paths: flow off theirs by %.1e m/s at most, median %.1e; 99%% within %.1e' % (ok.sum(), dg.max(),
        np.median(dg), np.percentile(dg, 99)))
  for i in np.argsort(-dg)[:10]:
    j = np.flatnonzero(ok)[i]
    print('  r %.3e m (%.4f AU), at %+4.0f deg, arriving %.3e s later: off by %.1e m/s, |w| %.0f m/s'
          % (r[j], r[j]/AU, math.degrees(math.atan2(d[j, 1], d[j, 0])), tau[j], dg[i], np.linalg.norm(w[j])))
  #the same at the moments fitted: the fit at the middle moment against paths run to it
  tn = se.NODES[1]
  d0, w_, S0 = se.launch(M, se.JUPITER, tn + tau, th, cfg['r0'])
  mask, d, w, S, _ = se.run(M, se.JUPITER, d0, w_, S0, tn + tau, [tn], h=cfg['h'], near=cfg['near'],
                            hNear=cfg['hNear'])[tn]
  z, V, _ = (a[0] for a in M.state(se.JUPITER, np.array([tn])))
  r = np.linalg.norm(d, axis=-1)
  ok = mask & (r > 3e7) & (r < se.RSWITCH)
  Sf, gf, rate = J.at(z + d[ok], tn)
  dg = np.linalg.norm(-gf - (V + w[ok]), axis=-1)
  print('the same paths run to the middle moment, %.0f s (%d of them): off by %.1e m/s at most, median %.1e'
        % (tn, ok.sum(), dg.max(), np.median(dg)))
  for i in np.argsort(-dg)[:5]:
    j = np.flatnonzero(ok)[i]
    print('  r %.3e m, at %+4.0f deg, arriving %.3e s later: off by %.1e m/s'
          % (r[j], math.degrees(math.atan2(d[j, 1], d[j, 0])), tau[j], dg[i]))
