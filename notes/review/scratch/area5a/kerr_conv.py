import sys
sys.path.insert(0, '/Users/tom/code')
from studies.kerr_comparison import lightBend, MASS
from engine.exact import kerrDeflectionExact
for spin, b0 in ((0.9, 12), (0.9, -12), (0.0, 12)):
  for frac in (3e-4, 1e-4):
    bend, b = lightBend(spin, b0, fraction=frac)
    print('spin %g b0 %g fraction %g: bend/exact - 1 = %.3e' % (spin, b0, frac, bend/kerrDeflectionExact(b, MASS, spin) - 1), flush=True)
  bend, b = lightBend(spin, b0, fraction=3e-4, start=3e4)
  print('spin %g b0 %g fraction 3e-4, start 3e4 M: %.3e' % (spin, b0, bend/kerrDeflectionExact(b, MASS, spin) - 1), flush=True)
