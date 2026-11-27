"""the lapse the chi table leaves, round the Moon's orbit: its size and the acceleration it stands for (c^2 grad s/2),
against the lapse before chi"""
import sys, math, time
sys.path.insert(0, '/Users/tom/code/studies'); sys.path.insert(0, '/Users/tom/code')
import numpy as np
import lapse_moon as L
L.setC(1.0)
t0 = time.time()
with_chi = L.spacetime('GR in the turning time, chi')
before = L.spacetime('GR in the turning time')
E = with_chi.bodies[1].at(0.0)
h = 2e4
def s(S, x): return S.parts3(x, 0.0, S.region(x, 0.0))[2]
def grad(S, x): return np.array([(s(S, x + h*e) - s(S, x - h*e))/(2*h) for e in np.eye(2)])
print('angle  s before chi   s left     accel before (m/s^2)        accel left (m/s^2)        left/before')
tot = []
for a in np.arange(0, 360, 30):
    n = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))])
    x = E + L.DMOON*n
    g0, g1 = L.C**2*grad(before, x)/2, L.C**2*grad(with_chi, x)/2
    tot.append((g0, g1))
    print('%4d  %+.3e  %+.3e   (%+.2e, %+.2e)   (%+.2e, %+.2e)   %.4f' % (a, s(before, x), s(with_chi, x), g0[0], g0[1], g1[0], g1[1], np.linalg.norm(g1)/np.linalg.norm(g0)))
g1 = np.array([t[1] for t in tot])
print('mean accel left (m/s^2):', g1.mean(0), ' rms', math.sqrt((g1**2).sum(1).mean()), ' built in %.0f s' % (time.time() - t0))
