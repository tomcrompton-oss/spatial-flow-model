"""where Jupiter's stream in its boxes misses new paths most, between the moments fitted, on the ellipse: the streams
in the file given (streams_ellipse.npz by default, built with the survey before it was widened), at a quarter of the
light's crossing, with the worst places listed, in AU from Jupiter then"""
import math, os, sys
os.environ['STREAMS4_ORBIT'] = 'ellipse'
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../..', 'studies'))
import numpy as np
import streams_eccentric as se
from engine.constants import AU
M = se.Motion(se.bodies('ellipse'))
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'streams_ellipse.npz')
J = se.load(path, M)[se.JUPITER]
print('the streams from', path)
rng = np.random.default_rng(21)
cfg = se.SETTINGS[se.JUPITER]
tc = 0.25*se.CROSSING
n = 12000
thetas = 2*math.pi*rng.random(n)
taus = np.exp(rng.uniform(math.log(5e4), math.log(1.5e7), n))
d0, w_, S0 = se.launch(M, se.JUPITER, tc + taus, thetas, cfg['r0'])
mask, d, w, S, _ = se.run(M, se.JUPITER, d0, w_, S0, tc + taus, [tc], h=cfg['h'], near=cfg['near'],
                          hNear=cfg['hNear'])[tc]
z, V, _ = (a[0] for a in M.state(se.JUPITER, np.array([tc])))
for x0, x1, y0, y1 in se.boxesFrom(M, se.JUPITER, cfg['boxes']):
  ok = (mask & (d[:, 0] >= x0) & (d[:, 0] <= x1) & (d[:, 1] >= y0) & (d[:, 1] <= y1)
        & (np.linalg.norm(d, axis=-1) > se.RSWITCH))
  Sf, gf, rate = J.at(z + d[ok], tc)
  dg = np.linalg.norm(-gf - (V + w[ok]), axis=-1)
  print('box y %.2f to %.2f AU, %d new paths: off by %.1e m/s at most, 99%% within %.1e, median %.1e'
        % (y0/AU, y1/AU, ok.sum(), dg.max(), np.percentile(dg, 99), np.median(dg)))
  #the same, keeping to where the light goes: within 0.05 AU of Jupiter across
  light = np.abs(d[ok][:, 0]) <= 0.05*AU
  if light.any():
    print('  where the light goes (|x| within 0.05 AU, %d paths): off by %.1e m/s at most, 99%% within %.1e'
          % (light.sum(), dg[light].max(), np.percentile(dg[light], 99)))
  for i in np.argsort(-dg)[:6]:
    j = np.flatnonzero(ok)[i]
    print('  x %+.4f y %+.4f AU: off by %.1e m/s; the box edges %.4f AU away at the nearest'
          % (d[j, 0]/AU, d[j, 1]/AU, dg[i], min(d[j, 0] - x0, x1 - d[j, 0], d[j, 1] - y0, y1 - d[j, 1])/AU))
