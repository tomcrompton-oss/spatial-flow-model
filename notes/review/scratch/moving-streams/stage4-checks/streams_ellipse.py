"""stage 4 on the ellipse: both streams built from their own paths and fitted (studies/streams_eccentric.py), checked
against paths they were not fitted to, at the three moments they were fitted at and at two moments between, where the
fit is the quadratic through the three; and Jupiter's polar fit against its boxes where both reach"""
import math, os, sys, time
os.environ['STREAMS4_ORBIT'] = 'ellipse'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
sys.path.insert(0, os.path.join(ROOT, 'studies'))
import numpy as np
import streams_eccentric as se
from engine.constants import AU, C

w0 = time.time()
log = lambda s: print('%s  (%.0f s)' % (s, time.time() - w0), flush=True)
B = se.bodies('ellipse')
M = se.Motion(B)
streams = {}
for k in (se.JUPITER, se.SUN):
  streams[k], checks = se.build(M, k, log=log)
  for tn, n, dg, dS, hj in checks:
    log('body %d, node %.0f s, %d paths held out: flow off theirs by %.1e m/s, S by %.1e m^2/s, Hamilton-Jacobi by'
        ' %.1e of c^2' % (k, tn, n, dg, dS, hj))
se.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'streams_ellipse.npz'), streams)


def compare(k, x, v, S, t, what):
  Sf, gf, rate = streams[k].at(x, t)
  ok = np.isfinite(Sf)
  Phi = M.others(-1, x[ok], np.full(ok.sum(), t))[0]
  dg = np.linalg.norm(-gf[ok] - v[ok], axis=-1)
  log('body %d at %.0f s, %s (%d paths): flow off theirs by %.1e m/s (median %.1e), S by %.1e m^2/s, Hamilton-Jacobi'
      ' by %.1e of c^2' % (k, t, what, ok.sum(), dg.max(), np.median(dg), np.abs(Sf[ok] - S[ok]).max(),
                           np.abs(rate[ok] - (np.sum(gf[ok]**2, -1)/2 - Phi)).max()/C**2))


#between the moments fitted: new paths
rng = np.random.default_rng(11)
for tc in (0.25*se.CROSSING, 0.75*se.CROSSING):
  cfg = se.SETTINGS[se.JUPITER]
  n = 1500
  tau = np.exp(rng.uniform(math.log(cfg['tauLo']), math.log(cfg['tauHi']), n))
  th = rng.uniform(0, 2*math.pi, n)
  d0, w_, S0 = se.launch(M, se.JUPITER, tc + tau, th, cfg['r0'])
  mask, d, w, S, _ = se.run(M, se.JUPITER, d0, w_, S0, tc + tau, [tc], h=cfg['h'], near=cfg['near'],
                            hNear=cfg['hNear'])[tc]
  z, V, _ = (a[0] for a in M.state(se.JUPITER, np.array([tc])))
  r = np.linalg.norm(d, axis=-1)
  ok = mask & (r > 3e7) & (r < se.RSWITCH)
  compare(se.JUPITER, z + d[ok], V + w[ok], S[ok], tc, 'round Jupiter')
  #along the light: paths aimed by the survey of each box (the same directions and times as the fitted families,
  #shifted half a step)
  for k in (se.JUPITER, se.SUN):
    cfg = se.SETTINGS[k]
    for box in se.boxesFrom(M, k, cfg['boxes']):
      zk = M.state(k, np.array([tc]))[0][0]
      Vk = M.state(k, np.array([tc]))[1][0]
      #a coarse grid of directions and times, kept where they land in the box
      if k == se.JUPITER:
        thetas = 2*math.pi*rng.random(4000)
        taus = np.exp(rng.uniform(math.log(5e4), math.log(1.5e7), 4000))
      else:
        zJ = M.state(se.JUPITER, np.array([tc]))[0][0] - zk
        toward = math.atan2(zJ[1], zJ[0])
        fall = (2/3)*np.linalg.norm(zJ)**1.5/math.sqrt(2*M.GM[k])
        thetas = toward + rng.uniform(-0.15, 0.15, 4000)
        taus = rng.uniform(0.85*fall, 1.15*fall, 4000)
      d0, w_, S0 = se.launch(M, k, tc + taus, thetas, cfg['r0'])
      mask, d, w, S, nearest = se.run(M, k, d0, w_, S0, tc + taus, [tc], h=cfg['h'], near=cfg['near'],
                                      hNear=cfg['hNear'])[tc]
      x0, x1, y0, y1 = box
      ok = (mask & (d[:, 0] >= x0) & (d[:, 0] <= x1) & (d[:, 1] >= y0) & (d[:, 1] <= y1)
            & (nearest >= (se.CLOSEST if k == se.SUN else 0.0)))
      if k == se.JUPITER:
        ok &= np.linalg.norm(d, axis=-1) > se.RSWITCH
      compare(k, zk + d[ok], Vk + w[ok], S[ok], tc, 'box y %.2f to %.2f AU' % (y0/AU, y1/AU))

#Jupiter's polar fit and its boxes where both reach
for tn in (0.0, 0.5*se.CROSSING, se.CROSSING):
  zJ = M.state(se.JUPITER, np.array([tn]))[0][0]
  pf, pc = streams[se.JUPITER].parts[0]
  d = np.stack([rng.uniform(-0.05, 0.05, 3000)*AU, rng.uniform(0.06, 0.1, 3000)*AU*np.sign(rng.uniform(-1, 1, 3000))], -1)
  d = d[pf.covers(d)]
  wts = se.lagrange(se.NODES, tn)[0]
  Rp, gp = pf.values(pc, d)
  worst = 0.0
  for fit, coefs in streams[se.JUPITER].parts[1:]:
    inb = fit.covers(d)
    if inb.any():
      Rb, gb = fit.values(coefs, d[inb])
      worst = max(worst, np.linalg.norm(np.einsum('m,mnj->nj', wts, gp[:, inb] - gb), axis=-1).max())
  log("Jupiter's polar fit and its boxes where both reach, at %.0f s: their flows differ by %.1e m/s at most"
      % (tn, worst))
