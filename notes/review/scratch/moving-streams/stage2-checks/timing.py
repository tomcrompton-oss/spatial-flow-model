"""stage 2: time one trace of each form, and check a crossing works (circle 0.3 AU)"""
import sys, time, math
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import streams_turning as st
import numpy as np
lr = st.lr
B = lr.bodies(st.GR_CASE)
t0 = time.time(); st.turningCalc(B); print('table %.1f s' % (time.time() - t0), flush=True)
b = 10*lr.RJ
start = lr.emitter(b); d = lr.observer() - start; guess = math.atan2(-d[0], d[1])
for form, carrier in (('GR', None), ('flow', "Jupiter's stream all the way"), ('exact', "Jupiter's stream all the way"),
                      ('exact', "the Sun's beyond 0.3 AU of Jupiter"), ('flow', "the Sun's beyond 0.3 AU of Jupiter")):
  S = st.spacetime(form, carrier, B)
  t0 = time.time()
  x, v, t, side, streams = st.trace(S, start, guess, 0.002)
  print('%-6s %-40s %.1f s: misses by %.1f m, ends at %.4f s in %s, streams %s' % (form, carrier, time.time() - t0, x[0] - lr.observer()[0], t, side, streams), flush=True)
