"""
the rotating-hole river model's momentum step (engine/kerr.py KerrFlowCalculator, step='momentum', the default)
against its velocity step (step='velocity', order 2), on one orbit of a hole of 1 MS at fixed steps halving from
1000 to 16000 an orbit:

  the end point against an independent reference - fourth-order Runge-Kutta steps on the equatorial Doran metric's
  Hamiltonian, H = c sqrt(c^2 + |W|^2) + u.p, W = p + (p.u) alpha/c, written out here with its own fourth-order
  differences (not the engine's), at 8000 steps an orbit (checked against 4000), and how the error falls as the
  step halves: by 2 for a first-order step, by 4 for a second-order one; and the drift in E and L, which Kerr keeps

  orbits: spin 0.5 from 20 M across at 0.9 of the circular speed; spin 0.9 from 12 M at 0.95; spin -0.9 (round
  against the spin) from 20 M at 0.9

expected: the momentum step's error falls by about 4 a halving, the velocity step's by about 2

run: python3 studies/kerr_momentum_step.py      (about 2 minutes; prints, and writes
     logs/modelChecks/kerrMomentumStep_<datetime>/summary.log)
"""
import math
import os
import sys
import time
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
from engine.flow import Body, Particle
from engine.kerr import KerrFlowCalculator
from engine.logger import LOG_DIR
from engine.constants import *

M = G*MS/C**2
ORBITS = ((0.5, 20.0, 0.9), (0.9, 12.0, 0.95), (-0.9, 20.0, 0.9))   #spin, start (M), speed (of the circular speed)
STEPS = (1000, 2000, 4000, 8000, 16000)                              #steps an orbit
REFERENCE = 8000                                                     #the reference's steps an orbit


def hamiltonian(a):
  """the Doran metric's Hamiltonian in the equatorial plane, its rates, and the river (u, alpha) - all written here"""
  def river(x):
    R = math.hypot(*x)
    r = math.sqrt(R*R - a*a)
    return -C*math.sqrt(2*M/r)*x/R, np.array([a*x[1], -a*x[0]])/(R*R)

  def H(x, p):
    u, al = river(x)
    W = p + (p @ u)*al/C
    return C*math.sqrt(C*C + W @ W) + u @ p

  def rates(y):
    x, p = y[:2], y[2:]
    u, al = river(x)
    W = p + (p @ u)*al/C
    dHdp = C*(W + u*(W @ al)/C)/math.sqrt(C*C + W @ W) + u
    h = 1e-4*math.hypot(*x)
    dHdx = np.zeros(2)
    for i in range(2):
      e = np.zeros(2)
      e[i] = h
      dHdx[i] = (8*(H(x + e, p) - H(x - e, p)) - (H(x + 2*e, p) - H(x - 2*e, p)))/(12*h)
    return np.concatenate([dHdp, -dHdx])
  return river, rates


def reference(a, x0, w0, T, n):
  """the end point after T by n fourth-order Runge-Kutta steps, from x0 at w0 relative to the river"""
  river, rates = hamiltonian(a)
  u, al = river(x0)
  W = w0/math.sqrt(1 - w0 @ w0/C**2)
  y = np.concatenate([x0, W - (W @ u)*al/C])
  h = T/n
  for _ in range(n):
    k1 = rates(y)
    k2 = rates(y + h/2*k1)
    k3 = rates(y + h/2*k2)
    k4 = rates(y + h*k3)
    y = y + h/6*(k1 + 2*k2 + 2*k3 + k4)
  return y[:2]


def run(step, spin, x0, v0, T, n):
  """the engine's end point after T by n steps, and the change in E (of c^2) and L (of L)"""
  calc = KerrFlowCalculator([Body(MS, spin=spin)], step=step)
  p = Particle()
  p.pos = x0.copy()
  calc.initPV(p, v0.copy())
  c0 = calc.conserved(p)
  for _ in range(n):
    calc.move(p, T/n)
  c1 = calc.conserved(p)
  return p.pos, (c1['E'] - c0['E'])/C**2, (c1['L'] - c0['L'])/c0['L']


if __name__ == '__main__':
  folder = os.path.join(LOG_DIR, 'modelChecks', 'kerrMomentumStep_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(text=''):
    print(text, flush=True)
    lines.append(text)

  say('the rotating-hole river model: the momentum step against the velocity step (order 2), one orbit of a 1 MS hole')
  say('at fixed steps; the end point against fourth-order Runge-Kutta steps on the Doran metric\'s Hamiltonian')
  say('(%d steps an orbit), and the error\'s fall as the step halves (2: first order, 4: second order)' % REFERENCE)
  say()
  for spin, r0, speed in ORBITS:
    t0 = time.time()
    x0 = np.array([r0*M, 0.0])
    v0 = np.array([0.0, speed*C*math.sqrt(1/r0)])
    T = 2*math.pi*math.sqrt((r0*M)**3/(G*MS))
    start = Particle()
    start.pos = x0.copy()
    KerrFlowCalculator([Body(MS, spin=spin)]).initPV(start, v0.copy())   #w from v, as the runs start
    ref = reference(spin*M, x0, start.w, T, REFERENCE)
    check = np.linalg.norm(ref - reference(spin*M, x0, start.w, T, REFERENCE//2))
    say('spin %+.1f, from %g M at %.2f of the circular speed: the reference against itself at half the steps %.1e m'
        % (spin, r0, speed, check))
    say('  %-9s %7s %12s %7s %11s %11s' % ('step', 'n', 'error (m)', 'fall', 'dE/c^2', 'dL/L'))
    for step in ('momentum', 'velocity'):
      prev = None
      for n in STEPS:
        pos, dE, dL = run(step, spin, x0, v0, T, n)
        err = float(np.linalg.norm(pos - ref))
        say('  %-9s %7d %12.4e %7s %11.2e %11.2e' % (step, n, err, '%.2f' % (prev/err) if prev else '-', dE, dL))
        prev = err
    say('  (%.0f s)' % (time.time() - t0))
    say()
  with open(os.path.join(folder, 'summary.log'), 'w') as fh:
    fh.write('\n'.join(lines) + '\n')
  print('written', folder)
