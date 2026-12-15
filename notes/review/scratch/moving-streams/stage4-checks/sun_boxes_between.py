"""where the Sun's stream misses new paths most, at a quarter of the light's crossing, with the worst places listed,
in AU from Jupiter then, and how near Jupiter each of those paths passes on its way to the Sun: on the ellipse, the
stream in sun_ellipse.npz (the boxes as the study now builds them); or the orbit and streams file given, as in
  python3 sun_boxes_between.py circle logs/streamsEccentric/<run>/streams.npz"""
import math, os, sys
ORBIT = sys.argv[1] if len(sys.argv) > 1 else 'ellipse'
os.environ['STREAMS4_ORBIT'] = ORBIT
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '../../../../..', 'studies'))
import numpy as np
import streams_eccentric as se
from engine.constants import AU
M = se.Motion(se.bodies(ORBIT))
path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'sun_ellipse.npz')
print('the Sun\'s stream on the %s, from %s' % (ORBIT, path))
sun = se.load(path, M)[se.SUN]
rng = np.random.default_rng(31)
k, cfg = se.SUN, se.SETTINGS[se.SUN]
tc = 0.25*se.CROSSING
zk, Vk, _ = (a[0] for a in M.state(k, np.array([tc])))
zJ = M.state(se.JUPITER, np.array([tc]))[0][0]
toward = math.atan2(*(zJ - zk)[::-1])
fall = (2/3)*np.linalg.norm(zJ - zk)**1.5/math.sqrt(2*M.GM[k])
n = 16000
thetas = toward + rng.uniform(-0.12, 0.12, n)
taus = rng.uniform(0.88*fall, 1.12*fall, n)
d0, w_, S0 = se.launch(M, k, tc + taus, thetas, cfg['r0'])
mask, d, w, S, nearest = se.run(M, k, d0, w_, S0, tc + taus, [tc], h=cfg['h'], near=cfg['near'],
                                hNear=cfg['hNear'])[tc]
rel = (zk + d) - zJ
for x0, x1, y0, y1 in se.boxesFrom(M, k, cfg['boxes']):
  ok = mask & (d[:, 0] >= x0) & (d[:, 0] <= x1) & (d[:, 1] >= y0) & (d[:, 1] <= y1) & (nearest >= se.CLOSEST)
  Sf, gf, rate = sun.at(zk + d[ok], tc)
  dg = np.linalg.norm(-gf - (Vk + w[ok]), axis=-1)
  yr = rel[ok][:, 1]
  print('box y %.2f to %.2f AU, %d new paths: off by %.1e m/s at most, 99%% within %.1e, median %.1e'
        % (np.min(yr)/AU, np.max(yr)/AU, ok.sum(), dg.max(), np.percentile(dg, 99), np.median(dg)))
  far = np.linalg.norm(rel[ok], axis=-1) > 0.1*AU
  print('  beyond 0.1 AU of Jupiter (%d paths): off by %.1e m/s at most, 99%% within %.1e'
        % (far.sum(), dg[far].max(), np.percentile(dg[far], 99)))
  for i in np.argsort(-dg)[:8]:
    j = np.flatnonzero(ok)[i]
    print('  x %+.4f y %+.4f AU from Jupiter: off by %.1e m/s; the path passes %.3f AU from Jupiter'
          % (rel[j, 0]/AU, rel[j, 1]/AU, dg[i], nearest[j]/AU))
