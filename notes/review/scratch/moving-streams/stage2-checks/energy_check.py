"""stage 2, a check at a switch (as stage 3's at its seams): light changed from Jupiter's stream to the Sun's by the
rule carries, in the Sun's stream, the energy the rule predicts, H (1 + d(phi_Sun - phi_Jupiter)/dt / c^2)? and how
far the table's grad S is from each stream's flow there. GR written in each stream's time (ExactStreams)"""
import sys, math
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import streams_turning as st
from engine.constants import AU, C
lr = st.lr
B = lr.bodies(st.GR_CASE)
S = st.spacetime('exact', "the Sun's beyond 0.3 AU of Jupiter", B)
def phi(x, t, k):
  return S.clock(x, t, k)[0]
for where, (dx, dy) in (('0.3 AU before Jupiter, 10 R_J across', (10*lr.RJ, -0.3*AU)),
                        ('0.5 AU before Jupiter, 100 R_J across', (100*lr.RJ, -0.5*AU)),
                        ('0.3 AU past Jupiter, 1 R_J across', (lr.RJ, 0.3*AU)),
                        ('0.1 AU before Jupiter, 10 R_J across', (10*lr.RJ, -0.1*AU))):
  th = lr.T0 + dy/C                        #harmonic time there, the light passing Jupiter at T0
  x = st.jupiterAt(S, th) + np.array([dx, dy])
  T1 = th - phi(x, th, 1)/C**2           #Jupiter's stream's own time
  n = np.array([0.0, 1.0])
  q1, _ = S.lightMomentum(x, n, T1, 1)
  H1 = S.energy(x, q1, T1, True, 1)
  phiB, gradB = S.clock(x, T1, 1)
  Ta = T1 + (phiB - phi(x, T1, 0))/C**2
  phiA, gradA = S.clock(x, Ta, 0)
  q0 = q1 - H1*(gradA - gradB)/C**2
  T0 = T1 + (phiB - phiA)/C**2
  H0 = S.energy(x, q0, T0, True, 0)
  dt = 1.0                                #the jump's rate at a fixed place, in harmonic time
  rate = ((phi(x, th + dt, 0) - phi(x, th + dt, 1)) - (phi(x, th - dt, 0) - phi(x, th - dt, 1)))/(2*dt)
  predicted = H1*(1 + rate/C**2)
  turned = math.atan2(q0[0]*q1[1] - q0[1]*q1[0], q0 @ q1)
  #the table's grad S against each stream's flow
  h = 1e4
  off = []
  for k in (0, 1):
    g = np.array([(phi(x + h*e, T1, k) - phi(x - h*e, T1, k))/(2*h) for e in np.eye(2)])
    off.append(np.linalg.norm(g - S.clock(x, T1, k)[1]))
  print('%s: jump in time %.4f s, the momentum turned by %.2e rad, the energy off the rule\'s by %.1e; grad phi off the flow by %.2f m/s (Sun\'s) and %.2f m/s (Jupiter\'s)'
        % (where, (phiB - phiA)/C**2, turned, H0/predicted - 1, off[0], off[1]))
