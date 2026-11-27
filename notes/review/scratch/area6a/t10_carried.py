"""CarriedBodies: measured order of convergence (differences between successive halvings), Newtonian limit,
centre of mass and total momentum, for the docs' example binary and an unequal one"""
import sys, math, time, numpy as np
sys.path.insert(0, '.')
from engine.carried import CarriedBodies
from engine.constants import *
def run(masses, a, n, frac=0.25, transverse=False):
  M = sum(masses)
  v = math.sqrt(G*M/a)
  x1, x2 = a*masses[1]/M, -a*masses[0]/M
  sim = CarriedBodies(masses, [[x1, 0.0], [x2, 0.0]], [[0.0, v*masses[1]/M], [0.0, -v*masses[0]/M]], transverse=transverse)
  T = 2*math.pi*math.sqrt(a**3/(G*M))*frac
  for _ in range(n): sim.step(T/n)
  return np.array(sim.places()), np.array(sim.velocities()), T
for masses, a in (([MS, MS], 1e8), ([MS, 0.01*MS], 1e8)):
  out = {}
  t = time.time()
  for n in (125, 250, 500, 1000):
    out[n] = run(masses, a, n)
  d = [np.linalg.norm(out[n][0] - out[2*n][0]) for n in (125, 250, 500)]
  print('masses', [m/MS for m in masses], 'differences of places between halvings: %.3e %.3e %.3e -> orders %.2f %.2f   (%.0f s)' % (d[0], d[1], d[2], math.log2(d[0]/d[1]), math.log2(d[1]/d[2]), time.time()-t))
  P, V, T = out[1000]
  M = sum(masses)
  com = (masses[0]*P[0] + masses[1]*P[1])/M
  mom = (masses[0]*V[0] + masses[1]*V[1])/M
  ang = math.atan2(P[0][1], P[0][0])
  print('   quarter orbit: centre of mass moved %s m (a = %g), momentum/M %s m/s; angle turned %.9f rad vs pi/2 %.9f (GM/ac^2 = %.1e)' % (com, a, mom, ang, math.pi/2, G*M/a/C**2))
