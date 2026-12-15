"""LocalTurningFlow's Jacobi constant against the distance its paths start from (r0)"""
import math, os, sys, time
os.environ['STREAMS_FLOWS'] = 'table'
import numpy as np
sys.argv = sys.argv[:1]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../..', 'studies'))
import light_two_rays as lr
import streams_turning as st
from engine.carried import FreeFallTurning
from engine.turning import LocalTurningFlow
B = lr.bodies("turning J = 0, Einstein's space, on its orbit")
st.turningCalc(B)
F = FreeFallTurning(B)
L0 = F.local
W = F.omega
for r0, step in ((1e3, 5e-4), (1e3, 2.5e-4), (1e5, 5e-4), (1e6, 5e-4)):
  w0 = time.time()
  L = LocalTurningFlow(L0.bodies, W, F.field.J, r0=r0, step=step)
  Js = []
  for r in (1e7, 1e8, 1e9, 2.9e9):
    for ang in (0, 120, 240):
      d = r*np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
      w = L.wRel(d)
      y = L.z + d
      U = L.bodies[L.k].GM/r + sum(b.GM/np.linalg.norm(y - np.array(b.pos[:2], float))
                                   for i, b in enumerate(L.bodies) if i != L.k)
      Js.append(0.5*(w @ w) - U - 0.5*W*W*(y @ y) - F.field.J)
  print('r0 %.0e m, step %g: Jacobi constant off by %+.3f to %+.3f m^2/s^2; worst %.1e  (%.0f s)'
        % (r0, step, min(Js), max(Js), L.worst, time.time() - w0), flush=True)
