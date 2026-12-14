"""
speculation, not a study: light at a white hole's horizon, the mirror of studies/horizon_peeling.py

space flows out at u = c sqrt(rs/r). light sent in moves at u - c, which is zero at the horizon and, close to it,
-|du/dr| (r - rs): the light's distance from the horizon shrinks exponentially, at the same rate c/(2 rs) with which
light peels off a black hole's horizon. outside, light sent in creeps towards the horizon for ever; inside, where
space flows out faster than light, light sent in is carried out towards the horizon in the same way. so the white
hole's horizon gathers light from both sides and squeezes it, where the black hole's spreads light out from it

checked here, by the engine's flow model (SpecialFlowCalculator, a white body, second order):
  1. light sent in from 3 rs (outside) and from rs (1 - 0.5) (inside): ln|r - rs| against the white hole's own time
     while within 1e-3 rs of the horizon, against -c/(2 rs); the outside rays' times against exact general
     relativity (the time reverse of a black hole's outgoing light: T = (2 rs/c)[F(s0) - F(s)], F = s^2/2 + s +
     ln|s - 1|, s = sqrt(r/rs))
  2. two rays sent in 0.01 rs/c apart: the gap between them in the flowing space, which is the wavelength measured by
     observers carried out with the space, shrinks by e every 2 rs/c - a blueshift without limit, the mirror of the
     black hole's redshift

run: python3 notes/speculation-white-holes/white_horizon.py     (seconds)
"""
import math
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import numpy as np
from engine.flow import Body, SpecialFlowCalculator, Particle
from engine.constants import *
from engine.exact import schwarzschildRadius

MASS = MS
RS = schwarzschildRadius(MASS)
STEP = 2e-4      #each step moves this fraction of the ray's distance from the horizon
NEAR = 1e-3
STOP = 1e-9      #follow each ray until it is this close (rs)


def F(r):
  s = math.sqrt(r/RS)
  return s*s/2 + s + math.log(abs(s - 1))


def exactTime(r0, r):
  return 2*RS/C*(F(r0) - F(r))


def ray(r0, step=STEP, delay=0.0):
  """light sent straight in from r0, delay after t = 0; rows of (t in rs/c, r in rs)"""
  calc = SpecialFlowCalculator([Body(MASS, black=False)], 2)
  p = Particle()
  p.pos = np.array([r0, 0.0])
  calc.initPW(p, np.array([-C, 0.0]))
  p.t = delay
  rows = [(p.t*C/RS, p.pos[0]/RS)]
  while abs(p.pos[0] - RS) > STOP*RS:
    gap = abs(p.pos[0] - RS)
    calc.move(p, min(step*gap/max(abs(p.v[0]), 1e-30), 2*step*RS/C))
    rows.append((p.t*C/RS, p.pos[0]/RS))
  return rows


def rate(rows):
  near = [(t, math.log(abs(r - 1))) for t, r in rows if abs(r - 1) < NEAR]
  return np.polyfit([a for a, _ in near], [b for _, b in near], 1)[0]


def at(rows, T):
  """r (rs) at time T (rs/c), interpolated"""
  ts = [q[0] for q in rows]
  return float(np.interp(T, ts, [q[1] for q in rows]))


if __name__ == '__main__':
  print('a white hole of one solar mass (rs %.4g m, rs/c %.4g s); expected rate -c/(2 rs) = -0.5 c/rs' % (RS, RS/C))
  print()
  print('1. light sent straight in')
  for r0 in (3*RS, 1.5*RS, 0.5*RS):
    rows = ray(r0)
    line = '  from %.2f rs: ln|r - rs| changes at %+.6f c/rs within %g rs of the horizon' % (r0/RS, rate(rows), NEAR)
    if r0 > RS:
      worst = max(abs(t - exactTime(r0, r*RS)*C/RS) for t, r in rows[1:] if r - 1 > 1e-6)
      line += '; its time against exact GR, worst %.1e rs/c (to 1e-6 rs out, at %.1f rs/c)' % (
        worst, [t for t, r in rows if r - 1 > 1e-6][-1])
    else:
      line += '; it reaches %.2g rs of the horizon after %.2f rs/c (from inside, carried out)' % (abs(rows[-1][1] - 1), rows[-1][0])
    print(line)
  for step in (STEP, STEP/2):
    print('  step %g of the distance: rate from 3 rs %+.8f' % (step, rate(ray(3*RS, step))))
  print()
  print('2. two rays sent in from 3 rs, 0.01 rs/c apart: the gap between them in the flowing space')
  first, second = ray(3*RS), ray(3*RS, delay=0.01*RS/C)
  g0 = None
  for T in (1, 5, 10, 15, 20, 25, 30):
    gap = at(second, T) - at(first, T)
    g0 = g0 or gap
    print('  t = %4.0f rs/c: gap %.4e rs, shortened %10.4g times since t = 1 (e^(0.5 (t - 1)) = %.4g)' % (
      T, gap, g0/gap, math.exp(0.5*(T - 1))))
