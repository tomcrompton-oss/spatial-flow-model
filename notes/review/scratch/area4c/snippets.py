import sys, time, math
sys.path.insert(0, '/Users/tom/code')
import numpy as np
from engine.flow import Body, Particle, NewtonianCalculator, SpecialFlowCalculator
from engine.kerr import KerrFlowCalculator
from engine.metric import MetricCalculator, FlowSpacetime, PostNewtonian
from engine.constants import G, MS, ME, AU, C
t0=time.time()
calc = SpecialFlowCalculator([Body(MS)])
p = Particle()
p.pos = np.array([-10*AU, 7e8])
calc.initPW(p, np.array([C, 0.0]))
while p.pos[0] < 10*AU:
  calc.move(p, calc.stepSize(p, 0.01, 1000.0))
print('bend', np.degrees(np.arctan2(-p.w[1], p.w[0]))*3600, 'arcseconds', time.time()-t0)
print('4GM/c2b at 7e8', 4*G*MS/C**2/7e8*206264.806)
flow = SpecialFlowCalculator([Body(MS), Body(MS/1000, 5*AU)])
calc2 = MetricCalculator(FlowSpacetime(flow, transverse='flow'))
print('ok curved')
hole = KerrFlowCalculator([Body(10*MS, spin=0.9)])
sun_earth = [Body(MS, -AU, 0.0), Body(ME)]
flow = SpecialFlowCalculator(sun_earth, 2)
curved = MetricCalculator(FlowSpacetime(flow, transverse='flow'))
gr = MetricCalculator(PostNewtonian(sun_earth))
V = 29780.0
moving = SpecialFlowCalculator([Body(ME, velocity=(0.0, V))], 2, carried=True)
W = (G*(MS + ME)/AU**3)**0.5
mu = ME/(MS + ME)
pair = [Body(MS, -mu*AU, 0.0, circling=W), Body(ME, (1 - mu)*AU, 0.0, circling=W)]
turning = SpecialFlowCalculator(pair, 2, combine='turning')
one = SpecialFlowCalculator(pair, 2, combine='turning')
one.jacobi = 0.0
light = MetricCalculator(FlowSpacetime(one, transverse='constraint'))
from engine.carried import CarriedBodies, FreeFallTurning
ff = MetricCalculator(FreeFallTurning(pair, lapse=False, chi=1, jacobi=0.0))
a = 1e8
v = 0.5*math.sqrt(G*2*MS/a)
sim = CarriedBodies([MS, MS], [[a/2, 0.0], [-a/2, 0.0]], [[0.0, v], [0.0, -v]])
period = 2*math.pi*math.sqrt(a**3/(G*2*MS)); print('period', period)
for _ in range(4000):
  sim.step(period/4000)
print(sim.places())
from engine.waves import PlaneWave
calc = SpecialFlowCalculator([], 2, wave=PlaneWave(plus=1e-3, frequency=1.0))
from engine.metric import WaveSpacetime, IsotropicSchwarzschild
from engine.radiation import Binary, BinaryWave, OutgoingWave
import inspect
print(inspect.signature(PlaneWave.__init__)); print(inspect.signature(Body.__init__)); print(inspect.signature(FlowSpacetime.__init__)); print(inspect.signature(KerrFlowCalculator.__init__)); print(inspect.signature(SpecialFlowCalculator.__init__))
print(inspect.signature(CarriedBodies.__init__)); print(inspect.signature(WaveSpacetime.__init__))
import engine.exact as ex
print([n for n in ('grDeflectionExact','grPrecessionExact','grRayExact','shapiroDelay') if hasattr(ex,n)])
print('all snippets ok', time.time()-t0)
