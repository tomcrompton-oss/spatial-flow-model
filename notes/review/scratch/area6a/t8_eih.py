"""PostNewtonian through MetricCalculator: the test particle's coordinate acceleration against the EIH formula written
independently here; the residual should be of 2PN size ((v/c)^4 g), not 1PN ((v/c)^2 g)"""
import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.flow import Body, Particle
from engine.metric import MetricCalculator, PostNewtonian, bodyVelocityAt, bodyAcceleration
from engine.constants import *

def eih(x, v, bodies, t):
  a = np.zeros(2); newton = np.zeros(2)
  for A in bodies:
    xA, vA, aA = A.at(t), bodyVelocityAt(A, t), bodyAcceleration(A, t)
    d = x - xA; r = np.linalg.norm(d); n = d/r
    newton += -A.GM*n/r**2
    sumB = sum(B.GM/np.linalg.norm(x - B.at(t)) for B in bodies)
    sumC = sum(B.GM/np.linalg.norm(xA - B.at(t)) for B in bodies if B is not A)
    br = (v@v + 2*vA@vA - 4*v@vA - 1.5*(n@vA)**2 - 4*sumB - sumC + 0.5*((xA - x)@aA))
    a += -A.GM*n/r**2*br/C**2
    a += A.GM/r**2*(n@(4*v - 3*vA))*(v - vA)/C**2
    a += 3.5*A.GM*aA/r/C**2
  return newton, a

def metric_acc(bodies, x, v, t0=0.0, dt=0.05):
  vs = {}
  for k in (-2, -1, 1, 2):
    calc = MetricCalculator(PostNewtonian(bodies), order=4)
    p = Particle(); p.pos = x.copy(); p.t = t0
    calc.initPV(p, v.copy())
    n = 20
    for _ in range(n): calc.move(p, k*dt/n)
    vs[k] = p.v.copy()
  return (8*(vs[1] - vs[-1]) - (vs[2] - vs[-2]))/(12*dt)

m1, m2, D = MS, 0.3*MS, 1e9
W = math.sqrt(G*(m1+m2)/D**3)
mu = m2/(m1+m2)
cases = {
 'two circling bodies': [Body(m1, -mu*D, 0.0, circling=W), Body(m2, (1-mu)*D, 0.0, circling=W)],
 'two bodies moving straight': [Body(m1, -mu*D, 0.0, velocity=(2e4, -1e5)), Body(m2, (1-mu)*D, 0.0, velocity=(-5e4, 2e5))],
 'two bodies at rest': [Body(m1, -mu*D, 0.0), Body(m2, (1-mu)*D, 0.0)],
 'one body at rest': [Body(m1, 0.0, 0.0)],
}
for name, bodies in cases.items():
  for x, v in ((np.array([4e8, 7e8]), np.array([-2.5e5, 1.2e5])), (np.array([1.2e9, -3e8]), np.array([1e5, 3e5]))):
    newton, pn = eih(x, v, bodies, 0.0)
    am = metric_acc(bodies, x, v)
    res = am - newton - pn
    print('%-28s |g| %.3e  |1PN| %.3e  |metric - Newton - EIH| %.3e  = %.2e of the 1PN part  ((v/c)^2 ~ %.1e)' % (
      name, np.linalg.norm(newton), np.linalg.norm(pn), np.linalg.norm(res), np.linalg.norm(res)/np.linalg.norm(pn), (v@v)/C**2))
