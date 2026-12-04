"""
model 2.3, the potential flow corrected so that clocks moving with space keep the time (engine/corrected.py,
docs/part2/corrected-flow.md), on three of Part 2's tests, beside model 2.2 (the potential flow with space curved,
its flow only slowed) and general relativity's first post-Newtonian metric for the same bodies at rest:

  masses   a mass at 3,000 km/s past two bodies of the Sun's mass 200,000 km apart, staying on one side of the seam
           and crossing it (as studies/seam_crossing.py): the furthest it gets from general relativity's path, at
           steps of 0.2, 0.1 and 0.05 s by the midpoint rule. also general relativity written exactly in the flow's
           time, whose clocks are not slowed only by their speed (studies/seam_unit_lapse.py ExactTime): the same
           metric as general relativity's, so what it is out by is the step's error
  lunar    lunar laser ranging's term that follows the Moon's angle from the Sun (studies/lapse_two_bodies.py lunar),
           with the line to the Moon cut into 400 pieces and into 800
  jupiter  light past Jupiter, the Sun 5.2 AU away: the bending with both less each alone, at 1, 10 and 100 Jupiter
           radii (studies/lapse_two_bodies.py jupiter), at its step and at half of it

the correction is kept on grids even in ln r and in angle round each body. every figure for model 2.3 is worked out
twice, with the grids at CORRECTED_PERFOLD points for each factor of e in distance and CORRECTED_ANGLES round the
half circle, and with both halved

settings (environment variables, or KEY=value arguments):
  CORRECTED_WORKERS  processes (6)
  CORRECTED_FOLDER   where the logs go (logs/correctedFlow/correctedFlow_<datetime>)
  CORRECTED_CACHE    a folder to keep the correction's grids in between runs (the logs' folder)
  CORRECTED_PERFOLD  the finer grid's points for each factor of e in distance (16)
  CORRECTED_ANGLES   and round the half circle (48)
  CORRECTED_PARTS    which parts to run (masses,lunar,jupiter)
run: python3 studies/corrected_flow.py     (about an hour and a half with four workers, most of it the grids; writes summary.log)
"""
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.metric import MetricCalculator, FlowSpacetime, PostNewtonian
from engine.corrected import CorrectedFlow, correction
from engine.logger import LOG_DIR
from engine.constants import MS, ME, AU, REARTH, C
import lapse_two_bodies as two
from multi_body_pn import DMOON, MJ, RJ, DJ
from seam_smallest import furthest
from seam_unit_lapse import ExactTime

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
WORKERS = int(os.environ.get('CORRECTED_WORKERS', '6'))
FINE = (int(os.environ.get('CORRECTED_PERFOLD', '16')), int(os.environ.get('CORRECTED_ANGLES', '48')))
COARSE = (FINE[0]//2, FINE[1]//2)
PARTS = os.environ.get('CORRECTED_PARTS', 'masses,lunar,jupiter').split(',')

D = 2e8      #m between the two Suns of the mass test, as studies/seam_crossing.py
SETUPS = {   #the bodies of each test, and the reach of the correction's grids: nearest to each body, and furthest
  'masses': (lambda: [Body(MS, -D/2, 0.0), Body(MS, D/2, 0.0)], (1e-3*D, 1e-3*D), 5*D),
  'lunar': (lambda: [Body(MS, -AU, 0.0), Body(ME)], (0.01*AU, 0.5*REARTH), 2*AU),
  'jupiter': (lambda: [Body(MS, 0.0, 0.0), Body(MJ, DJ, 0.0)], (0.05*DJ, 0.5*RJ), 12*AU),
}
MODELS = (('2.2', 'model 2.2, the flow slowed'), ('2.3', 'model 2.3, the flow corrected'), ('GR', 'general relativity'))
MASSES = [('a mass at 3,000 km/s that stays on one side of the seam', (-0.25, -1.5), (0.0, 1.0), 3e6),
          ('a mass at 3,000 km/s across the middle', (-1.0, 0.25), (1.0, 0.0), 3e6)]


def spacetime(test, model, grid, cache, bodies=None):
  """the spacetime of a test's bodies in a model ('2.2', '2.3', 'exact', 'GR'). bodies: one of them alone"""
  make, inner, outer = SETUPS[test]
  alone = bodies is not None
  bodies = bodies if alone else make()
  if model == 'GR':
    return PostNewtonian(bodies)
  flow = SpecialFlowCalculator(bodies, 2)
  if model == '2.3':
    chis = correction(bodies) if alone else correction(bodies, inner, outer, perfold=grid[0], angles=grid[1],
                                                         workers=1, cache=cache)
    return CorrectedFlow(flow, chis)
  return (ExactTime if model == 'exact' else FlowSpacetime)(flow, transverse='flow')


def massJob(job):
  """one mass past the two Suns. job is (which mass, the model, how much the step is cut, the grid, the cache). it
  starts with the same velocity in general relativity's own time in every model"""
  which, model, halve, grid, cache = job
  S = spacetime('masses', model, grid, cache)
  calc = MetricCalculator(S)
  _, start, direction, speed = MASSES[which]
  p = Particle()
  p.pos = np.array(start)*D
  v = speed*np.array(direction)
  if model != 'GR':
    region = S.region(p.pos, 0.0)
    slope = S.gradW(p.pos, 0.0, region) if model == '2.3' else -S.calc.flow(p.pos, region, 0.0)
    v = v/(1 + (slope @ v)/C**2)
  calc.initPV(p, v)
  pts = [p.pos.copy()]
  while np.linalg.norm(p.pos) < 3.0*D and len(pts) < 400000:
    calc.move(p, 0.2/halve)
    pts.append(p.pos.copy())
  return job[:4], np.array(pts)


def lunarJob(job):
  """lunar ranging's cos D term (m). job is (the model, the pieces the line is cut into, the grid, the cache)"""
  model, pieces, grid, cache = job
  both = spacetime('lunar', model, grid, cache)
  alone = spacetime('lunar', model, grid, cache, [Body(ME)])
  rows = []
  for angle in range(0, 360, 10):
    out = np.array([-math.cos(math.radians(angle)), math.sin(math.radians(angle))])
    a, b = REARTH*out, DMOON*out
    extra = C*(two.roundTrip(both, a, b, pieces)*two.clockRate(both, a) - two.roundTrip(alone, a, b, pieces)*two.clockRate(alone, a))/2
    rows.append((math.radians(angle), extra))
  angles, ms = np.array([r[0] for r in rows]), np.array([r[1] for r in rows])
  return job[:3], (2*np.mean(ms*np.cos(angles)), ms.mean())


def jupiterJob(job):
  """light past Jupiter: the bending with both bodies less each alone (radians). job is (the model, Jupiter radii
  out, how much the step is cut, the grid, the cache)"""
  model, radii, halve, grid, cache = job
  sun, jup = SETUPS['jupiter'][0]()
  bends = [two.bend(spacetime('jupiter', model, grid, cache, bodies), radii*RJ, fraction=0.0005/halve)
           for bodies in (None, [sun], [jup])]
  return job[:4], (bends[0] - bends[1] - bends[2], bends[2])


def main():
  folder = os.environ.get('CORRECTED_FOLDER') or os.path.join(LOG_DIR, 'correctedFlow', 'correctedFlow_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  cache = os.environ.get('CORRECTED_CACHE') or folder
  grids = (FINE, COARSE)
  lines = ['Model 2.3, the flow corrected, beside model 2.2 and general relativity. The correction is on grids of %d points'
           ' for each factor of e in distance and %d round the half circle, and of %d and %d; flow lines by the midpoint rule,'
           ' each step 0.02 of the distance to the nearer body.' % (FINE + COARSE), '']
  for test in PARTS:
    make, inner, outer = SETUPS[test]
    for grid in grids:       #the grids, worked out here so that the workers only read them
      correction(make(), inner, outer, perfold=grid[0], angles=grid[1], workers=WORKERS, cache=cache)
  with Pool(WORKERS) as pool:
    if 'masses' in PARTS:
      start = len(lines)
      forms = [('2.2', None), ('exact', None), ('2.3', COARSE), ('2.3', FINE)]
      jobs = [(w, m, h, g, cache) for w in range(len(MASSES)) for m, g in forms + [('GR', None)] for h in (1, 2, 4)]
      out = dict(pool.map(massJob, jobs, chunksize=1))
      lines.append('masses past two Suns %.0f km apart: furthest from general relativity\'s path (m), at steps of 0.2, 0.1'
                   ' and 0.05 s by the midpoint rule' % (D/1e3))
      names = {'2.2': 'model 2.2', 'exact': "general relativity in the flow's time, lapse not 1"}
      for w, (label, _, _, _) in enumerate(MASSES):
        lines.append('  %s' % label)
        for m, g in forms:
          name = names.get(m) or 'model 2.3, the %s grid' % ('finer' if g == FINE else 'coarser')
          lines.append('    %-52s %s' % (name, ',  '.join('%10.2f' % furthest(out[(w, m, h, g)], out[(w, 'GR', h, None)]) for h in (1, 2, 4))))
      lines.append('')
      print('\n'.join(lines[start:]), flush=True)
    if 'lunar' in PARTS:
      start = len(lines)
      forms = [('2.2', None), ('2.3', COARSE), ('2.3', FINE), ('GR', None)]
      out = dict(pool.map(lunarJob, [(m, n, g, cache) for m, g in forms for n in (400, 800)], chunksize=1))
      lines.append('lunar laser ranging: the term that follows the Moon\'s angle from the Sun, and the mean extra range (m),'
                   ' the line to the Moon in 400 pieces and in 800 (measured: the term less general relativity\'s is (2.8 +- 4.1) mm)')
      for m, g in forms:
        name = dict(MODELS)[m] + ('' if g is None else ', the %s grid' % ('finer' if g == FINE else 'coarser'))
        lines.append('    %-46s %s' % (name, ';  '.join('cos D %+.5f, mean %+.5f' % out[(m, n, g)] for n in (400, 800))))
      lines.append('')
      print('\n'.join(lines[start:]), flush=True)
    if 'jupiter' in PARTS:
      start = len(lines)
      uas = 180/math.pi*3600e6
      forms = [('2.2', None), ('2.3', COARSE), ('2.3', FINE), ('GR', None)]
      out = dict(pool.map(jupiterJob, [(m, r, h, g, cache) for m, g in forms for r in (1, 10, 100) for h in (1, 2)], chunksize=1))
      lines.append('light past Jupiter, the Sun 5.2 AU away: the bending with both less each alone (microarcseconds), at the'
                   ' step of studies/lapse_two_bodies.py and at half of it in brackets (measured to under 10)')
      for m, g in forms:
        name = dict(MODELS)[m] + ('' if g is None else ', the %s grid' % ('finer' if g == FINE else 'coarser'))
        lines.append('    %-46s %s' % (name, ';  '.join('%g R_J: %+.3f (%+.3f)' % (r, out[(m, r, 1, g)][0]*uas, out[(m, r, 2, g)][0]*uas)
                                                           for r in (1, 10, 100))))
      lines.append('')
      print('\n'.join(lines[start:]), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
