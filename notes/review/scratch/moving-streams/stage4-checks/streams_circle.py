"""stage 4 on stage 2's circles: both streams built from their own paths and fitted (studies/streams_eccentric.py),
against the paths they were not fitted to, against each other where Jupiter's polar fit and its boxes overlap, and
against stage 2's: Jupiter's the 6 AU turning table's flow (J = 0), the Sun's StripAction's fit"""
import math, os, sys, time
os.environ['STREAMS4_ORBIT'] = 'circle'
os.environ['STREAMS_FLOWS'] = 'strips'
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
sys.path.insert(0, os.path.join(ROOT, 'studies'))
import numpy as np
import streams_eccentric as se
lr = se.lr
st = se.st
from engine.constants import AU, C
from engine.flow import turn

w0 = time.time()
log = lambda s: print('%s  (%.0f s)' % (s, time.time() - w0), flush=True)
B = se.bodies('circle')
M = se.Motion(B)
streams = {}
for k in (se.JUPITER, se.SUN):
  streams[k], checks = se.build(M, k, log=log)
  for tn, n, dg, dS, hj in checks:
    log('body %d, node %.0f s, %d paths held out: flow off theirs by %.1e m/s, S by %.1e m^2/s, Hamilton-Jacobi by'
        ' %.1e of c^2' % (k, tn, n, dg, dS, hj))
np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'streams_circle.npz'),
         **{'%d_%s' % (k, key): v for k in streams for key, v in streams[k].save().items()})

calc = st.turningCalc(B)
W = calc.omega
strip = st.StripAction.of(calc.rayField())
rng = np.random.default_rng(5)
zJ = M.state(se.JUPITER, np.array([lr_t := se.lr.T0]))[0][0]
for tn in (se.NODES[0], 0.0, lr_t, se.NODES[-1]):
  zJ = M.state(se.JUPITER, np.array([tn]))[0][0]
  #Jupiter's stream: points round Jupiter, and along the light
  r = np.exp(rng.uniform(math.log(5e7), math.log(0.1*AU), 400))
  a = rng.uniform(0, 2*math.pi, 400)
  pts = zJ + np.stack([r*np.cos(a), r*np.sin(a)], -1)
  light = zJ + np.stack([rng.uniform(-0.05, 0.05, 600)*AU, rng.uniform(-0.62, 0.62, 600)*AU], -1)
  for name, x in (('round Jupiter', pts), ('along the light', light)):
    S, g, rate = streams[se.JUPITER].at(x, tn)
    ok = np.isfinite(S)
    table = np.array([calc.turningFlow(xi, se.JUPITER, tn) for xi in x[ok]])
    dist = np.linalg.norm(x[ok] - zJ, axis=-1)
    off = np.linalg.norm(-g[ok] - table, axis=-1)
    log("Jupiter's stream at %.0f s, %s (%d points, %.2g to %.2g AU): off the table's flow by %.1e m/s at most, median"
        ' %.1e' % (tn, name, ok.sum(), dist.min()/AU, dist.max()/AU, off.max(), np.median(off)))
  #where Jupiter's polar fit and its boxes overlap: each alone
  pf, pc = streams[se.JUPITER].parts[0]
  x = zJ + np.stack([rng.uniform(-0.05, 0.05, 2000)*AU, rng.uniform(0.06, 0.1, 2000)*AU*np.sign(rng.uniform(-1, 1, 2000))], -1)
  d = x - zJ
  keep = pf.covers(d)
  wts = se.lagrange(se.NODES, tn)[0]
  Rp, gp = pf.values(pc, d[keep])
  diffs = []
  for fit, coefs in streams[se.JUPITER].parts[1:]:
    inb = fit.covers(d[keep])
    if inb.any():
      Rb, gb = fit.values(coefs, d[keep][inb])
      diffs.append(np.linalg.norm(np.einsum('m,mnj->nj', wts, gp[:, inb] - gb), axis=-1).max())
  log("Jupiter's polar fit and its boxes where both reach, at %.0f s: their gradients differ by %.1e m/s at most"
      % (tn, max(diffs)))
  #the Sun's stream along the light, beyond 0.08 AU of Jupiter: against stage 2's fit
  x = light[np.abs(light[:, 1] - zJ[1]) > 0.085*AU]
  S, g, rate = streams[se.SUN].at(x, tn)
  ok = np.isfinite(S)
  got = [strip.at(turn(xi, -W*tn)) for xi in x[ok]]
  inStrip = np.array([v is not None for v in got])
  G = np.array([turn(v[1], W*tn) for v in got if v is not None])
  off = np.linalg.norm(g[ok][inStrip] - G, axis=-1)
  dS = np.array([v[0] for v in got if v is not None]) - S[ok][inStrip]
  log("the Sun's stream at %.0f s along the light (%d points): off StripAction's gradient by %.1e m/s at most, median"
      ' %.1e; S less StripAction\'s from %.3g to %.3g m^2/s' % (tn, inStrip.sum(), off.max(), np.median(off),
                                                              dS.min(), dS.max()))
