"""
speculation, not a study: the inner horizon of a spinning black hole, in the river model (engine/kerr.py), spin 0.9

light of the outgoing principal family (impact parameter b = a) sent out from between the horizons and from inside
the inner one: in the hole's own time it gathers at r- = M - sqrt(M^2 - a^2) from both sides, as light sent in
gathers at a white hole's horizon (white_horizon.py). then the rate, ln|r - r-| against time while within 1e-4 to
1e-2 M of r-, against the inner horizon's surface gravity kappa- = (r+ - r-)/(2 (r-^2 + a^2)), at three steps. the
other sign (b far from a) runs into the ring singularity instead

run: python3 notes/speculation-white-holes/inner_horizon.py     (about two minutes)
"""
import sys, math
import os
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)
import numpy as np
from rotating_white import calculator, MASS, SPIN
from engine.flow import Particle
from engine.constants import C
from engine.exact import kerrImpactParameter
for sgn in (1, -1):
 for r0 in (1.3, 1.0, 0.7, 0.4):
  calc = calculator(False, 1.0, 1.0); M, a = calc.M, calc.a
  p = Particle(); R0 = math.sqrt((r0*M)**2 + a*a); p.pos = np.array([R0, 0.0])
  wt = sgn*a*C/R0; calc.initPW(p, np.array([math.sqrt(C*C - wt*wt), wt]))
  b = kerrImpactParameter(p.pos, p.w, p.u, a)/a
  out = []
  while p.t < 60*M/C:
    calc.move(p, calc.stepSize(p, 1e-3))
    if not np.all(np.isfinite(p.pos)): break
    R = np.linalg.norm(p.pos); out.append((p.t*C/M, math.sqrt(max(R*R-a*a, 0))/M))
  pick = lambda T: min(out, key=lambda q: abs(q[0]-T))[1]
  print('sgn %+d from %.1f M (b/a %.3f): r at 10, 30, 60 M/c: %.6f %.6f %.6f; final t %.1f' % (sgn, r0, b, pick(10), pick(30), pick(60), out[-1][0]))
print('r- =', 1 - math.sqrt(1 - SPIN**2))
rm_ = 1 - math.sqrt(1 - SPIN**2); rp = 1 + math.sqrt(1 - SPIN**2)
print('kappa- =', (rp - rm_)/(2*(rm_**2 + SPIN**2)), ' kappa+ =', (rp - rm_)/(2*(rp**2 + SPIN**2)))
for frac in (5e-4, 2.5e-4, 1.25e-4):
 for r0 in (1.0, 0.4):
  calc = calculator(False, 1.0, 1.0); M, a = calc.M, calc.a
  p = Particle(); R0 = math.sqrt((r0*M)**2 + a*a); p.pos = np.array([R0, 0.0])
  wt = a*C/R0; calc.initPW(p, np.array([math.sqrt(C*C - wt*wt), wt]))
  pts = []
  while p.t < 40*M/C:
    calc.move(p, calc.stepSize(p, frac))
    R = np.linalg.norm(p.pos); r = math.sqrt(R*R-a*a)/M
    if 1e-4 < abs(r - rm_) < 1e-2: pts.append((p.t*C/M, math.log(abs(r - rm_))))
  print('fraction %g from %.1f: ln|r - r-| slope %.5f c/M (%d points)' % (frac, r0, np.polyfit(*zip(*pts), 1)[0], len(pts)))
