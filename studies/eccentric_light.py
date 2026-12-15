"""
light past a body on an eccentric orbit, through the flow with its first post-Newtonian corrections: studies/
light_two_rays.py's test (the angle at one observer between a ray passing Jupiter at b and one at 100 R_J, which is the
same in any slicing of time) with Jupiter on an ellipse round the Sun, passing its periastron, 5.2 AU from the Sun, as
the light goes by. until this, the corrected flows had only been run with the bodies on circles

the flow off circles: engine/carried.py's carried flow, each body's river carried at its velocity with the other's tide
in it, worked for bodies moving any way. it keeps Bernoulli's equation less a number that changes only with time (the
other bodies' potential at the body, and V^2/2, studies/binary_through_flow.py), so the potential of each body's region
with that number's integral added keeps it with J = 0: on each side of the seam it is a J = 0 flow, the flow
studies/eccentric_flow.py builds by its paths, near the bodies, which is where the light passes. (the two differ at the
seam: eccentric_flow.py's is one potential across it, the carried flow's regions each have their own constant.) its
corrections are those of steps 3.2 to 4.2 (engine/carried.py FreeFallPN): space from Einstein's constraint, the flow
scaled by (phi_T - 2U)/c^2, each body's potential carried at its velocity (4 U_j/c^2), and GR's psi, the lapse kept

cases (each against GR's metric with the same bodies, engine/metric.py PostNewtonian):
  corrected, e = 0      the check: Jupiter on a circle (light_two_rays.py's carried setup), the corrected flow
  corrected, e = 0.5    Jupiter at periastron of an ellipse with e = 0.5 (moving 1.22 times as fast)
  carried, e = 0.5      the carried flow uncorrected, its space from u relative to its body (light_two_rays.py's
                        'carried, space from u'): the control, which does not have GR's light
  ..., one clock, ...   each of these with the seam crossed by one clock: the regions share harmonic time, each
                        region's own time being it less phi/c^2, and the event and the momentum p_mu are kept across
                        the seam (engine/metric.py crossClock; notes/moving-streams-design.md, stage 3). the others
                        keep each region's own time across it, which turns the light (see L.H below)

the angles are measured by light_two_rays.py's measured, which since 15 December 2026 has one observer measure both
rays, moving with the flow when the reference ray arrives. before that it measured the model's near ray with the flow
when that ray arrived. at 0.3 AU, where the observer is in Jupiter's region, that read 0.77 to 0.82 uas too low at
1 R_J and 0.65 to 0.70 uas too low at 10 R_J (notes/stage1-unrun-cases.md). at 0.6 AU, in the Sun's region, it read
0.02 uas too low (logs/modelChecks/eccentricLight_2026-12-15_16-15-59 against _2026-12-14_17-02-34)

run: python3 studies/eccentric_light.py [H in AU] [step]     (H and step as light_two_rays.py: default 0.3 AU (see
     L.H below: at 0.6 AU the rays cross the carried flow's seam) and 0.002 of the distance to the nearest body; the
     study runs the step given and half of it, to show the answer has converged. about 40 minutes on 8 cores: at 0.6
     AU, all six cases took 37, sharing the cores with another study. prints, and writes logs/modelChecks/
     eccentricLight_<datetime>/summary.log)
settings (environment variable):
  EL_CASES  run only the cases whose names contain this text, with their GR references (all the cases). for example,
            EL_CASES='corrected, one clock' python3 studies/eccentric_light.py 0.6 0.001 runs the two corrected cases
            crossed by one clock, at the steps 0.001 and 0.0005 (45 to 71 minutes on 8 cores, sharing them with
            other studies)
"""
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body
from engine.logger import LOG_DIR
from engine.constants import G, MS
import light_two_rays as L

ECC = 0.5


class Kepler(Body):
  """a body on an ellipse round a fixed one of mass central at the origin, passing periastron (r_p along +x) at t0"""

  def __init__(self, mass, central, rp, e, t0):
    super().__init__(mass, rp, 0.0)
    self.GMc = G*(central + mass)
    self.e, self.t0 = e, t0
    self.a = rp/(1 - e)
    self.n = math.sqrt(self.GMc/self.a**3)

  def anomaly(self, t):
    m = self.n*(t - self.t0)
    E = m + self.e*math.sin(m)
    for _ in range(30):
      E -= (E - self.e*math.sin(E) - m)/(1 - self.e*math.cos(E))
    return E

  def at(self, t):
    E = self.anomaly(t)
    return np.array([self.a*(math.cos(E) - self.e), self.a*math.sqrt(1 - self.e**2)*math.sin(E)])

  def velocityAt(self, t):
    E = self.anomaly(t)
    dE = self.n/(1 - self.e*math.cos(E))
    return np.array([-self.a*math.sin(E)*dE, self.a*math.sqrt(1 - self.e**2)*math.cos(E)*dE])

  pathVelocityAt = velocityAt

  def accelerationAt(self, t):
    x = self.at(t)
    return -self.GMc*x/(x @ x)**1.5

  pathAccelerationAt = accelerationAt

  @property
  def moving(self):
    return True


def ellipse(e):
  """the Sun held at the origin (as light_two_rays.py's carried setup) and Jupiter at periastron XJ when the light
  passes, at T0"""
  return [Body(MS), Kepler(L.MJ, MS, L.XJ, e, L.T0)]


def spacetime(case):
  e = 0.0 if 'e = 0 ' in case + ' ' else ECC
  B = ellipse(e)
  clock = 'one clock' in case
  if case.startswith('GR'):
    from engine.metric import PostNewtonian
    return PostNewtonian(B)
  if case.startswith('corrected'):
    from engine.carried import FreeFallPN
    return FreeFallPN(B, lapse=True, commonClock=clock)
  from engine.carried import CarriedSpacetime
  return CarriedSpacetime(B, transverse='source', commonClock=clock)


#light_two_rays.py's measurement, with these cases (set here, at import, so that the pool's workers have them too)
L.CASES = {'corrected, e = 0': 'GR, e = 0', 'corrected, e = 0.5': 'GR, e = 0.5', 'carried, e = 0.5': 'GR, e = 0.5',
           'corrected, one clock, e = 0': 'GR, e = 0', 'corrected, one clock, e = 0.5': 'GR, e = 0.5',
           'carried, one clock, e = 0.5': 'GR, e = 0.5'}
L.spacetime = spacetime
STEP = L.FRACTION                   #from the command line, as light_two_rays.py reads it


#the rays' ends, H either side of Jupiter: 0.3 AU by default, not light_two_rays.py's 0.6, so that every ray stays in
#Jupiter's region. the carried flow's regions each keep their own time (the body pulling hardest by its tide,
#GM/r^3: the seam is 0.5 AU from Jupiter), and a ray crossing the seam is turned by the jump in time there - the
#carried flow's fault (docs/rabbit-holes/one-time-or-many.md: 200,000 uas at 0.6 AU, which this study gives too).
#the one-clock cases carry harmonic time across the seam instead, and at 0.6 AU the corrected ones are under 1 uas
#off GR (logs/modelChecks/eccentricLight_2026-12-14_14-17-46; notes/moving-streams-design.md, stage 3). a ray that
#stays in Jupiter's region crosses no seam, so there the two kinds of case are stepped alike
L.H = (float(sys.argv[1]) if len(sys.argv) > 1 else 0.3)*L.AU
L.T0 = L.H/L.C


def ray(job):
  case, b, fraction = job
  L.trace.__defaults__ = (fraction,)    #trace's step is a default, bound when light_two_rays.py was imported
  return job, L.shoot(spacetime(case), b*L.RJ)


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'eccentricLight_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  only = os.environ.get('EL_CASES', '')
  chosen = [c for c in L.CASES if only in c]
  cases = chosen + sorted(set(L.CASES[c] for c in chosen))
  steps = (STEP, STEP/2)
  jobs = [(c, b, f) for f in steps for c in cases for b in L.NEAR + (L.REFERENCE,)]
  with Pool(8) as pool:
    got = dict(pool.map(ray, jobs))
  lines = ['light past Jupiter at periastron of an ellipse (e = %.1f, periastron %.2f AU from the Sun, held still), and'
           ' on a circle: the angle at one observer between a ray passing Jupiter at b and one at %d R_J, the emitters'
           ' and the observer %.1f AU either side; against GR\'s for the same observer (moving with the flow there);'
           ' rays stepped by the midpoint rule, each step %.4g and %.4g of the distance to the nearest body; "one clock":'
           ' the seam crossed keeping the event and the momentum p_mu, the regions sharing one clock (engine/metric.py'
           ' crossClock), the others keeping each region\'s own time across it'
           % (ECC, L.XJ/L.AU, L.REFERENCE, L.H/L.AU, *steps)]
  for f in steps:
    rays = {(c, b): v for (c, b, ff), v in got.items() if ff == f}
    lines.append('  step %.4g: the rays reach the observer to %.2f m' % (f, max(abs(r[3]) for r in rays.values())))
    for case in chosen:
      m = L.measured(case, rays)
      lines.append('    %-22s %s' % (case, '   '.join('%d R_J: %+.3f uas off GR (GR %.2f)' % (b, m[b][0] - m[b][1], m[b][1])
                                                  for b in L.NEAR)))
  print('\n'.join(lines), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
