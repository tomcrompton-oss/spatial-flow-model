"""
slower checks of the results the pages quote (a few minutes; tests/test_regression.py is the quick tier):

  the short studies, rerun: each study's summary.log, written to a folder in tests/logs/, must be the published copy
  in docs/runs/<name>/ line for line (date-times apart). a difference means the engine or the study has changed since
  the run was published: publish it again (scripts/publish_run.py) and check the pages that quote it

  Part 4's circular binary, by computer algebra (studies/binary_regularized.py, about a minute; needs sympy)

run: python3 -m unittest tests.test_published        (or: ./run_regression.sh --published)
"""
import glob
import importlib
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


if __name__ == '__main__':
  unittest.main()
