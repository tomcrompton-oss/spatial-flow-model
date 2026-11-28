"""step convergence of studies/lapse_two_bodies.py's light-past-Jupiter cross term (both - Sun - Jupiter), 1 R_J"""
import sys, math
sys.path.insert(0, '/Users/tom/code'); sys.path.insert(0, '/Users/tom/code/studies')
import lapse_two_bodies as L
from engine.flow import Body
from engine.constants import MS
uas = 180/math.pi*3600e6
for model in ('GR (first post-Newtonian)', 'eikonal, N = 1, space from u'):
  for frac in (0.004, 0.002, 0.001):
    b = 1*L.RJ
    sun, jup = Body(MS, 0.0, 0.0), Body(L.MJ, L.DJ, 0.0)
    both, s, j = (L.bend(L.spacetime(model, bodies), b, fraction=frac) for bodies in ([sun, jup], [sun], [jup]))
    print('%-32s fraction %g: both-sun-jup %+.4f uas  (jupiter alone %.4f uas, sun alone %.4f)' % (model, frac, (both - s - j)*uas, j*uas, s*uas), flush=True)
