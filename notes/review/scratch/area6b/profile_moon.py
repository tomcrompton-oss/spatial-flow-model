"""cProfile of studies/lapse_moon.py's inner loop for one model, a bounded number of steps (nothing written to logs/)"""
import sys, os, time, cProfile, pstats, io
sys.dont_write_bytecode = True
sys.path.insert(0, '/Users/tom/code'); sys.path.insert(0, '/Users/tom/code/studies')
os.environ['LAPSE_MOON_ORDER'] = sys.argv[3] if len(sys.argv) > 3 else '4'
import lapse_moon as lm
from engine.metric import MetricCalculator, bodyVelocityAt
from engine.flow import Particle
model, steps = sys.argv[1], int(sys.argv[2])
t0 = time.time()
calc = MetricCalculator(lm.spacetime(model), order=lm.ORDER)
B = calc.spacetime.bodies
p = Particle(); p.pos = B[1].at(0.0) + lm.START[0]
calc.initPV(p, bodyVelocityAt(B[1], 0.0) + lm.START[1])
calc.move(p, 120.0)
print('setup + first step %.1f s' % (time.time() - t0))
pr = cProfile.Profile(); t0 = time.time(); pr.enable()
for _ in range(steps): calc.move(p, 120.0)
pr.disable(); wall = time.time() - t0
print('%s: %d steps of 120 s, order %d: %.2f s wall, %.2f ms a step; a 90-day run at 120 s = %d steps = %.0f s' % (model, steps, lm.ORDER, wall, 1e3*wall/steps, 90*86400/120, 90*86400/120*wall/steps))
for key in ('tottime', 'cumulative'):
  s = io.StringIO(); pstats.Stats(pr, stream=s).strip_dirs().sort_stats(key).print_stats(16); print(s.getvalue()[:3800])
