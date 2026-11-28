"""a replacement for Part 1's regions example with no swirl: space flowing back against the light ever faster,
u = (-k x, 0), light crossing at 45 degrees. the procedure (plain, relativistic) and the true geodesic"""
import sys, math
sys.path.insert(0, '/Users/tom/code'); sys.path.insert(0, '/Users/tom/code/studies')
import numpy as np
from engine.flow import Particle, SpecialFlowCalculator
from engine.constants import *
from part1_examples import follow
from grav_wave_across import Geodesic

class Head(SpecialFlowCalculator):
  WIDTH = 1e9
  def __init__(self, relativistic, top=0.8):
    super().__init__([], 1); self.relativistic = relativistic; self.K = top*C/self.WIDTH
  def flow(self, pos, region=None, t=0.0):
    return np.array([-self.K*min(max(pos[0], 0.0), self.WIDTH), 0.0])
  def addSI(self, u, v):
    return super().addSI(u, v) if self.relativistic else u + v

for top in (0.8, 0.6):
  for ang in (45.0, 60.0):
    w0 = C*np.array([math.cos(math.radians(ang)), math.sin(math.radians(ang))])
    for dt in (1e-3, 5e-4):
      out = []
      for name in ('plain', 'relativistic', 'geodesic'):
        if name == 'geodesic':
          h = Head(True, top); calc = Geodesic(type('F', (), {'flow': lambda self, pos, t: h.flow(pos)})())
        else:
          calc = Head(name == 'relativistic', top)
        p = Particle(); p.pos = np.array([0.0, 0.0]); calc.initPW(p, w0.copy())
        rows = follow(calc, p, lambda p: p.pos[0] >= Head.WIDTH or p.t > 60, lambda p: dt, every=20)
        t, x, y, vx, vy = rows[-1]
        out.append('%s: t %.3f end (%.4g, %.4g) w angle %.2f |w| %.4fc v (%.4f, %.4f)c' % (name, t, x, y, math.degrees(math.atan2(p.w[1], p.w[0])), np.linalg.norm(p.w)/C, vx/C, vy/C))
      print('top %.1fc, %g deg, dt %g\n   ' % (top, ang, dt) + '\n   '.join(out), flush=True)
