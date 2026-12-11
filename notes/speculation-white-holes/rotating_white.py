"""
speculation, not a study: a rotating white hole, as Hamilton and Lisle's river (engine/kerr.py) run backwards

run backwards (t -> -t) the river metric ds^2 = -c^2 dt^2 + |dx - u (dt + alpha.dx/c)|^2 becomes the same form with
u -> -u and alpha -> -alpha, which is a white hole spinning the other way (Kerr is unchanged by t, phi -> -t, -phi).
mirroring phi as well gives a white hole of the same spin: the river flows out, alpha is unchanged. a rotation matrix
is unchanged by t -> -t and reversed by the mirror, so the twist should turn the other way: mu -> -mu

this checks that by brute force: light past a white river with the flow reversed, and each sign of alpha and twist,
against exact Kerr's bend for the same spin (the bend, from infinity to infinity, does not depend on the time
coordinate, and the exterior is Kerr's for both holes); then light sent in towards the white hole, which should hover
at r+ (the past horizon), not at the equatorial ergosurface r = 2M where the river reaches c

then 3: inside a black hole, light sent out from between the horizons, which should be carried in to the inner
horizon r- = M - sqrt(M^2 - a^2) and pile up there: where the river slows back below c it gathers light, as a white
hole's horizon does. and 4: the white river's bend again at half the step, to see that its small error is the step's

run: python3 notes/speculation-white-holes/rotating_white.py [3|4]     (about a minute for all; 3 or 4 alone)
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from engine.flow import Body, Particle, Config
from engine.kerr import KerrFlowCalculator
from engine.constants import *
from engine.exact import kerrDeflectionExact, kerrImpactParameter, kerrHorizon

MASS = 4e6*MS
SPIN = 0.9
START = 1e4


class WhiteKerr(KerrFlowCalculator):
  """the river flowing out; alphaSign and the twist argument set how alpha and the twist are run backwards"""

  def __init__(self, bodies, order=2, twist=1.0, alphaSign=1.0):
    super().__init__(bodies, order, twist)
    self.alphaSign = alphaSign

  def flow(self, pos, region=None, t=0.0):
    return -super().flow(pos, region, t)

  def gravity(self, pos):
    return super().gravity(pos)   #u du/dR: the same for either direction

  def alpha(self, pos):
    return self.alphaSign*super().alpha(pos)


def calculator(white, twist, alphaSign):
  if white:
    return WhiteKerr([Body(MASS, spin=SPIN)], 2, twist, alphaSign)
  return KerrFlowCalculator([Body(MASS, spin=SPIN)], 2, twist)


def bend(calc, b0, fraction=3e-4):
  p = Particle()
  p.pos = np.array([-START*calc.M, b0*calc.M])
  calc.initPW(p, np.array([C, 0.0]))
  aEff = calc.a*getattr(calc, 'alphaSign', 1.0)
  b = kerrImpactParameter(p.pos, p.w, p.u, aEff)
  config = Config()
  config.dt, config.stepFraction = 1e9, fraction
  for dt in calc.steps(p, config, 2*START*calc.M/C):
    calc.move(p, dt)
  angle = math.atan2(p.w[1], p.w[0])
  return (-angle if b0 > 0 else angle), b


def ingoing(calc, r0=6.0, tEnd=400.0, out=False):
  """light sent straight in (or out) from r0 M; its r (M) after tEnd M/c, in the hole's own time"""
  M = calc.M
  p = Particle()
  R0 = math.sqrt((r0*M)**2 + calc.a**2)
  p.pos = np.array([R0, 0.0])
  calc.initPW(p, np.array([C if out else -C, 0.0]))
  out = []
  while p.t < tEnd*M/C:
    calc.move(p, calc.stepSize(p, 1e-3))
    if not np.all(np.isfinite(p.pos)):
      return out, None
    R = np.linalg.norm(p.pos)
    out.append((p.t*C/M, math.sqrt(max(R*R - calc.a**2, 0))/M))
  return out, out[-1][1]


def inner():
  calc = calculator(False, 1.0, 1.0)
  M, a = calc.M, calc.a
  print('3. inside the black hole (spin %g): r+ = %.6f M, r- = %.6f M; light sent straight out from r, its r after 20, 50, 100 M/c'
        % (SPIN, (M + math.sqrt(M*M - a*a))/M, (M - math.sqrt(M*M - a*a))/M))
  for r0 in (1.3, 1.0, 0.7):
    path, last = ingoing(calc, r0, 100.0, out=True)
    pick = lambda T: min(path, key=lambda q: abs(q[0] - T))[1]
    print('  from %.1f M: %.6f %.6f %.6f' % (r0, pick(20), pick(50), pick(100)) if last else '  from %.1f M: ends at the ring' % r0)


def halved():
  print('4. the white river (alpha kept, twist reversed): bend vs exact - 1 at step fraction 3e-4 and 1.5e-4')
  for b0 in (12, -12):
    row = []
    for f in (3e-4, 1.5e-4):
      got, b = bend(calculator(True, -1.0, 1.0), b0, f)
      row.append(got/kerrDeflectionExact(b, MASS, SPIN) - 1)
    print('  b0 %4g: %+.3e  %+.3e' % (b0, row[0], row[1]))


if __name__ == '__main__' and len(sys.argv) > 1:
  {'3': inner, '4': halved}[sys.argv[1]]()
elif __name__ == '__main__':
  print('spin %g: exact Kerr r+ = %.4f M, equatorial ergosurface 2 M' % (SPIN, kerrHorizon(MASS, SPIN)/(G*MASS/C**2)))
  print()
  print('1. light from %g M to %g M: bend against exact Kerr (spin %g); positive b0 goes against the spin' % (START, START, SPIN))
  print('  %-38s %6s %12s %12s' % ('river', 'b0 (M)', 'exact (rad)', 'vs exact - 1'))
  cases = [('black (the engine)', False, 1.0, 1.0),
           ('white: alpha kept, twist reversed', True, -1.0, 1.0),
           ('white: alpha kept, twist kept', True, 1.0, 1.0),
           ('white: alpha reversed, twist kept', True, 1.0, -1.0),
           ('white: alpha reversed, twist reversed', True, -1.0, -1.0),
           ('white: alpha kept, no twist', True, 0.0, 1.0)]
  for name, white, twist, alphaSign in cases:
    for b0 in (30, -30, 12, -12):
      calc = calculator(white, twist, alphaSign)
      got, b = bend(calc, b0)
      exact = kerrDeflectionExact(b, MASS, SPIN)
      print('  %-38s %6g %12.6f %12.3e' % (name, b0, exact, got/exact - 1))
  print()
  print('2. light sent straight in from 6 M, its r after 100, 200, 400 M/c (each hole\'s own time)')
  for name, white, twist, alphaSign in cases[:2]:
    calc = calculator(white, twist, alphaSign)
    path, last = ingoing(calc)
    pick = lambda T: min(path, key=lambda q: abs(q[0] - T))[1] if path else float('nan')
    if last is None:
      print('  %-38s reaches the ring singularity at t = %.1f M/c' % (name, path[-1][0]))
    else:
      print('  %-38s %.6f %.6f %.6f' % (name, pick(100), pick(200), pick(400)))
  print()
  inner()
  print()
  halved()
