"""
slower checks of the results the pages quote (about a quarter of an hour; tests/test_regression.py is the quick tier):

  the short studies, rerun: each study's summary.log, written to a folder in tests/logs/, must be the published copy
  in docs/runs/<name>/ line for line (date-times apart). a difference means the engine or the study has changed since
  the run was published: publish it again (scripts/publish_run.py) and check the pages that quote it

  Part 4's circular binary, by computer algebra (studies/binary_regularized.py, about a minute; needs sympy), and
  What Comes From Outside's pair of bodies at general positions and velocities (studies/field_from_bodies.py's part D,
  about 20 seconds)

  two of Part 2's results, recomputed and held to the figures the pages quote: lunar ranging's Sun term for the
  potential flow, flat and with space curved, against general relativity's (studies/lapse_two_bodies.py), and light
  crossing the seam with the crossing rule and without it, against general relativity's path (studies/seam_crossing.py)

  one result each from Parts 3, 4 and 5, recomputed and held to the pages' figures: the Moon by lapse_moon.py's quick
  case (about 4 minutes, on 8 workers), an equal-mass binary in the others' flow turning 1.166 and 1.333 times too
  fast (carried_bodies.py, 2 minutes), the Hulse-Taylor pulsar's rate (binary_inspiral.py), a binary's wave from the
  wave equation (wave_source.py) and fast particles in a wave with space curved (grav_wave_curved.py)

run: python3 -m unittest tests.test_published        (or: ./run_regression.sh --published)
"""
import glob
import importlib
import math
import os
import re
import shutil
import sys
import tempfile
import unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)                                #the project folder, for engine/
sys.path.insert(0, os.path.join(ROOT, 'studies'))       #the studies import each other by name
from engine.logger import TEST_LOG_DIR
try:
  import sympy
except ImportError:
  sympy = None

STAMP = re.compile(r'_?\d{4}-\d\d-\d\d_\d\d-\d\d-\d\d')
SHORT = (('black_holes', 'blackHoles'), ('horizon_peeling', 'horizonPeeling'), ('redshift_pulses', 'redshift'),
         ('hollow_sphere', 'hollowSphere'), ('frame_dragging', 'frameDragging'))   #the study, its published run


def summary(path):
  with open(path) as f:
    return [STAMP.sub('', line.replace(ROOT, '')) for line in f.read().splitlines()]


class Published(unittest.TestCase):

  def rerun(self, study, name):
    module = importlib.import_module(study)
    os.makedirs(TEST_LOG_DIR, exist_ok=True)
    folder = tempfile.mkdtemp(prefix='published_', dir=TEST_LOG_DIR)
    if not os.environ.get('KEEP_TEST_LOGS'):
      self.addCleanup(shutil.rmtree, folder, True)
    kept, module.LOG_DIR = module.LOG_DIR, folder
    try:
      module.main()
    finally:
      module.LOG_DIR = kept
    fresh = glob.glob(os.path.join(folder, '*', '*', 'summary.log'))
    self.assertEqual(len(fresh), 1, 'the study should write one summary.log')
    self.assertEqual(summary(fresh[0]), summary(os.path.join(ROOT, 'docs', 'runs', name, 'summary.log')),
                     '%s no longer gives its published run, docs/runs/%s' % (study, name))


def shortStudy(study, name):
  return lambda self: self.rerun(study, name)

for study, name in SHORT:
  setattr(Published, 'test_' + study, shortStudy(study, name))


@unittest.skipUnless(sympy, 'needs sympy (pip install sympy)')
class Algebra(unittest.TestCase):

  def testCircularBinary(self):
    """Part 4's result: a circular binary's omega^2 = (GM/a^3)(1 + k GM/(a c^2)) has k = -3 + eta, general
    relativity's, with every rule, and -3 + 5 eta without the moving potentials"""
    import binary_regularized as b
    found, eta = b.regularized([], only=2)
    whole, less = (found[name] for name, *rest in b.METRICS[:2])
    self.assertEqual(sympy.simplify(whole - (-3 + eta)), 0)
    self.assertEqual(sympy.simplify(less - (-3 + 5*eta)), 0)

  def testPairOwnMotion(self):
    """What Comes From Outside's check D: a pair's own first post-Newtonian motion is the Einstein-Infeld-Hoffmann
    acceleration. of its 5 m1 m2/r^3 the binding gives 1 and the accelerations in 4 U_j's rate 4; the products of the
    potentials in -2U^2 and the accelerations in psi give nothing"""
    import field_from_bodies as f
    out = f.pairMotion(*f.PAIRS[0])
    for key, along in (('all', 0), ('c', 0), ('b', 1), ('s', 4), ('w', 0), ('none', -5)):
      self.assertEqual(sympy.simplify(out[key][0] - along), 0, key)
      self.assertEqual(out[key][1], 0, key)


class Part2(unittest.TestCase):

  def testLunarRangingSunTerm(self):
    """Curved Space's table: the term of the lunar range that follows the Moon's angle from the Sun is -0.1111 m in
    the potential flow with flat space, and general relativity's +0.0096 m with space stretched across the flow"""
    import lapse_two_bodies as study
    term = lambda model: study.lunar(model)[1]['cosD']
    flat, curved = term('eikonal, lambda 0'), term('eikonal, N = 1, space from u')
    gr = term('GR (first post-Newtonian)')
    self.assertAlmostEqual(flat, -0.1111, delta=2e-4)
    self.assertAlmostEqual(gr, 0.0096, delta=1e-4)
    self.assertAlmostEqual(curved, gr, delta=5e-5)

  def testSeamCrossingRule(self):
    """Seams: light crossing the seam between two Suns follows general relativity's path to tens of metres with the
    crossing rule, and leaves it by kilometres when its momentum is kept instead"""
    import seam_crossing as study
    label, start, direction, speed = study.PATHS[0]   #light across the middle, 30,000 km off the line
    path = lambda kind, rule: study.run((kind, rule, start, direction, speed))[1]
    gr, ruled, kept = path('GR', 'rule'), path('curved', 'rule'), path('curved', 'keep p')
    self.assertEqual(len(ruled[2]), 1, 'the path should cross the seam once')
    self.assertLess(study.compare(ruled, gr)[0], 100.0)
    self.assertGreater(study.compare(kept, gr)[0], 5000.0)


class Part4(unittest.TestCase):

  def testBinaryInTheOthersFlow(self):
    """Each Body in the Others' Flow: an equal-mass binary's orbit turns 1.166 times as fast as general relativity's
    with each body in the other's flow, and 1.333 times with space curved (to zero step, as the study takes it)"""
    import math
    import carried_bodies as study
    from engine.constants import G, C
    for space, quoted in (('flat', 1.166), ('curved', 1.333)):
      (k1, P1, _), (k2, P2, _) = (study.binaryRun((1.0, space, steps))[1] for steps in (study.STEPS, 2*study.STEPS))
      k, P = (4*k2 - k1)/3, (4*P2 - P1)/3
      gr = 3*(G*study.MTOTAL*2*math.pi/P)**(2/3)/(C*C*(1 - study.E**2))*2*math.pi
      self.assertAlmostEqual(k/gr, quoted, delta=5e-4, msg=space)


class Part3(unittest.TestCase):

  def testMoonQuick(self):
    """One Potential, by lapse_moon.py's quick case (10 days, about 4 minutes on 8 workers): fitted to general
    relativity's own track the method gives k = +0.0001, and one potential with its corrections k = -0.0426 with
    0.0011 m left. (the page's -0.009 is the 90-day run, about an hour, which no test repeats)"""
    import lapse_moon as study
    os.makedirs(TEST_LOG_DIR, exist_ok=True)
    folder = tempfile.mkdtemp(prefix='moon_', dir=TEST_LOG_DIR)
    if not os.environ.get('KEEP_TEST_LOGS'):
      self.addCleanup(shutil.rmtree, folder, True)
    keptDir, keptArgs = study.LOG_DIR, sys.argv[1:]
    study.LOG_DIR, sys.argv[1:] = folder, ['quick']
    try:
      study.main()
    finally:
      study.LOG_DIR, sys.argv[1:] = keptDir, keptArgs
    found = {}
    for line in summary(glob.glob(os.path.join(folder, '*', '*', 'summary.log'))[0]):
      m = re.match(r'  (.*?)\s+to zero step\s+k ([-+.\d]+).*rms ([.\d]+) m', line)
      if m:
        found[m.group(1)] = (float(m.group(2)), float(m.group(3)))
    self.assertAlmostEqual(found['GR'][0], 0.0001, delta=3e-4)
    k, rms = found['GR in the turning time, chi, no lapse']
    self.assertAlmostEqual(k, -0.0426, delta=5e-4)
    self.assertLess(rms, 0.002)


class Part5(unittest.TestCase):

  def testHulseTaylorRate(self):
    """Part 5: the Hulse-Taylor pulsar's period shortens at general relativity's rate (Peters and Mathews). the study
    takes 200,000 steps an orbit for 0.999993; 25,000 here (20 seconds) give 0.99996. (engine/radiation.py EIHBinary)"""
    import math
    import binary_inspiral as study
    from engine.radiation import EIHBinary
    from engine.constants import G, C, MS
    mp, mc, P, e = 1.438*MS, 1.390*MS, 27906.98, 0.6171340
    M = mp + mc
    b = EIHBinary(mp, mc, (G*M*(P/(2*math.pi))**2)**(1/3), e)
    dEdt, _, _, a, e, P = study.oneOrbit(b, P, 25000)
    rate = -1.5*P/(-G*mp*mc/(2*a))*dEdt
    f = (1 + 73/24*e*e + 37/96*e**4)/(1 - e*e)**3.5
    gr = -192*math.pi*G**(5/3)/(5*C**5)*(P/(2*math.pi))**(-5/3)*f*mp*mc/M**(1/3)
    self.assertAlmostEqual(rate/gr, 1.0, delta=1e-4)

  def testWaveFromItsEquation(self):
    """Part 5: the wave equation's retarded solution for a circular binary gives the quadrupole formula's wave on the
    axis, and half of it comes from the bodies' motion alone (engine/wave_source.py; the study's 1.7e-05 and 0.5000)"""
    import wave_source as study
    b = study.CircularBinary(study.M1, study.M1, study.separation(0.01, 1.0))
    lam = math.pi*study.C/b.omega
    worst, alone = study.compare(b, (0, 0, 1), 1000*lam, study.SpheroidalGrid(*study.GRIDS[-1]), parts=True)
    self.assertLess(worst, 3e-5)
    self.assertAlmostEqual(alone, 0.5, delta=1e-3)

  def testFastParticlesInAWave(self):
    """Part 5: particles moving along a gravitational wave at half the speed of light keep general relativity's
    place with space curved (engine/metric.py WaveSpacetime), and miss it by about three times the strain with the
    flat flow"""
    import grav_wave_curved as study
    wave = study.PlaneWave(plus=study.SMALL, frequency=study.FREQUENCY, phasePlus=0.4, start=-1.0, along=(1, 0))
    worst = study.fastChecks([], wave)
    self.assertLess(worst['flow + space'], 1e-5)
    self.assertGreater(worst['flat flow'], 1.0)


if __name__ == '__main__':
  unittest.main()
