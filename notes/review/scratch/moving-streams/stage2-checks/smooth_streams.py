"""stage 2: the smooth streams (streams_turning.py with STREAMS_FLOWS=bicubic). how well each keeps Bernoulli's
equation along the three rays, e = phi_T - U + |u0|^2/2 (0 for a true stream; it is what the flow model would take
wrongly for its time's rate), by distance from Jupiter; and a coarse ray (step 0.02) in each form with switches"""
import sys, math, time, os
os.environ.setdefault('STREAMS_FLOWS', 'bicubic')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import streams_turning as st
from engine.constants import AU, C
lr = st.lr
assert st.FLOWS == 'bicubic'
B = lr.bodies(st.GR_CASE)
S = st.spacetime('exact', "Jupiter's stream all the way", B)
bands = [(0.0, 0.05), (0.05, 0.1), (0.1, 0.2), (0.2, 0.3), (0.3, 0.4), (0.4, 0.5), (0.5, 0.65)]
for k in (0, 1):
  worst = {band: 0.0 for band in bands}
  for b in (1, 10, 100):
    start = lr.emitter(b*lr.RJ); end = lr.observer()
    for yv in np.linspace(-0.6*AU, 0.6*AU, 2401):
      x = start + (end - start)*(yv - start[1])/(end[1] - start[1])
      t = (yv + 0.6*AU)/C
      d = np.linalg.norm(x - st.jupiterAt(S, t))/AU
      try:
        u0, phiT = S.smoothFlow(x, t, k)
      except ValueError:
        continue
      U = S.pn.terms(x, t)[0]
      e = phiT - U + (u0 @ u0)/2
      for band in bands:
        if band[0] <= d < band[1]:
          worst[band] = max(worst[band], abs(e))
  print("the %s stream: |e|/c^2 at most, by distance from Jupiter (AU): %s" % (("Sun's", "Jupiter's")[k],
        ', '.join('%.2f-%.2f %.1e' % (band[0], band[1], worst[band]/C**2) for band in bands)), flush=True)
b = 10*lr.RJ
start = lr.emitter(b); d = lr.observer() - start; guess = math.atan2(-d[0], d[1])
for form, carrier in (('exact', "Jupiter's stream all the way"), ('exact', "the Sun's beyond 0.3 AU of Jupiter"),
                      ('flow', "Jupiter's stream all the way"), ('flow', "the Sun's beyond 0.3 AU of Jupiter")):
  T = st.spacetime(form, carrier, B)
  t0 = time.time()
  x, v, t, side, streams = st.trace(T, start, guess, 0.02)
  print('%-6s %-40s %.1f s: misses by %.1f m, ends at %.6f s in %s, streams %s' % (form, carrier, time.time() - t0, x[0] - lr.observer()[0], t, side, streams), flush=True)
