"""stage 2: why the smooth streams' angles did not settle as the step was halved. along the 10 R_J ray (straight, in
the lab at t = T0), the rate at which the flow along the ray changes across it, J = d(u.n)/dx_perp, which turns the
light, sampled finely; its jumps from one sample to the next, beyond what a smooth J gives; and the noise they would
put in the angle at the step 0.002, if each jump is met at a random place within a step (the midpoint rule then errs
by up to half the jump times the step's time). for each stream's smooth fit and for the engine's table flow"""
import sys, math
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import streams_turning as st
from engine.constants import AU, C
lr = st.lr
B = lr.bodies(st.GR_CASE)
st.FLOWS = 'bicubic'
S = st.spacetime('flow', "Jupiter's stream all the way", B)
calc = st.turningCalc(B)                 #the engine's table flow
t = lr.T0
jup = S.bodies[1].at(t)
start = lr.emitter(10*lr.RJ); end = lr.observer()
n = (end - start)/np.linalg.norm(end - start)
perp = np.array([n[1], -n[0]])
def J(flow, x, d=20.0):
  return ((flow(x + d*perp) - flow(x - d*perp)) @ n)/(2*d)
kinds = {"the fit, Jupiter's": lambda x: S.smoothFlow(x, t, 1)[0], "the table, Jupiter's": lambda x: calc.turningFlow(x, 1, t),
         "the fit, the Sun's": lambda x: S.smoothFlow(x, t, 0)[0], "the table, the Sun's": lambda x: calc.turningFlow(x, 0, t)}
closest = (jup - start) @ n
for name, flow in kinds.items():
  for lo, hi, ds in ((-3e9, 3e9, 2e4), (0.1*AU, 0.6*AU, 1e6), (-0.6*AU, -0.1*AU, 1e6)):
    s = closest + np.arange(lo, hi, ds)
    try:
      v = np.array([J(flow, start + si*n) for si in s])
    except (ValueError, TypeError):
      print('%-22s %+.1e to %+.1e m from Jupiter: not covered' % (name, lo, hi)); continue
    smooth = (v[2:] + v[:-2])/2           #a smooth J changes by its second difference only
    kink = np.abs(v[1:-1] - smooth)
    big = kink > 20*np.median(kink) + 1e-30
    dist = np.abs(s[1:-1] - closest)
    step = 0.002*np.maximum(dist, 10*lr.RJ)/C          #the step's time there (the nearest body is Jupiter)
    noise = math.sqrt(np.sum((2*kink[big]*step[big])**2)/12)
    print('%-22s %+.1e to %+.1e m from Jupiter: J up to %.1e /s; %d jumps, up to %.1e /s; noise at the step 0.002 '
          'about %.2f uas' % (name, lo, hi, np.max(np.abs(v)), big.sum(), 2*kink.max(), noise*lr.UAS), flush=True)
