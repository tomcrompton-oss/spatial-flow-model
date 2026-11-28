"""two_centre.py: is u = -grad S, |grad S|^2 = sum 2GM/d, curl u = 0, (u.grad)u = g ?  finite differences of action"""
import sys, math, numpy as np
sys.path.insert(0, '.')
from engine.flow import Body, SpecialFlowCalculator
from engine.constants import *
rng = np.random.default_rng(1)
for name, bodies, scale in (('Sun-Earth', [Body(MS, -AU, 0.0), Body(ME, 0.0, 0.0)], 1e9),
                            ('equal', [Body(MS, -1e8, 0.0), Body(MS, 1e8, 0.0)], 3e8),
                            ('Sun-Jupiter-ish 1000:1 tilted', [Body(MS, 1e11, 2e11), Body(MS/1000, 1e11+5*AU*0.6, 2e11+5*AU*0.8)], 2e11)):
  calc = SpecialFlowCalculator(bodies)
  f = calc.rayField()
  worst = dict(grad=0, mag=0, curl=0, g=0)
  n = 0
  for _ in range(300):
    x = bodies[1].pos + scale*(rng.random(2)*2 - 1)
    reg = calc.region(x)
    h = 1e-4*calc.nearest(x)
    S = lambda y: f.action(y, reg)
    U = lambda y: calc.flow(y, reg)
    gradS = np.array([(8*(S(x+e)-S(x-e)) - (S(x+2*e)-S(x-2*e)))/(12*h) for e in (np.array([h,0.0]), np.array([0.0,h]))])
    u = U(x)
    U2 = sum(2*b.GM/np.linalg.norm(x-b.pos) for b in bodies)
    J = np.array([(8*(U(x+e)-U(x-e)) - (U(x+2*e)-U(x-2*e)))/(12*h) for e in (np.array([h,0.0]), np.array([0.0,h]))])  # J[i][j] = d_i u_j
    curl = J[0][1] - J[1][0]
    acc = u @ J
    g = calc.gravity(x)
    worst['grad'] = max(worst['grad'], np.linalg.norm(gradS + u)/np.linalg.norm(u))
    worst['mag'] = max(worst['mag'], abs(u@u - U2)/U2)
    worst['curl'] = max(worst['curl'], abs(curl)/np.abs(J).max())
    worst['g'] = max(worst['g'], np.linalg.norm(acc - g)/np.linalg.norm(g))
    n += 1
  # seam: S equal on both sides at a seam point; find one by bisection along the line between the bodies offset
  print(name, n, 'points: worst |gradS+u|/|u| %.2e, | |u|^2-2Phi |/2Phi %.2e, curl/|grad u| %.2e, |(u.grad)u - g|/g %.2e' % (worst['grad'], worst['mag'], worst['curl'], worst['g']))
  # seam continuity of S and saddle
  s = f.saddle(0, 1)
  print('   saddle', s, 'g there', calc.gravity(s), 'S0-S1 at saddle', f.action(s, 0) - f.action(s, 1))
  # walk across seam off-axis
  a, b = bodies[0].pos + np.array([0.0, 0.3*scale]), bodies[1].pos + np.array([0.0, 0.3*scale])
  if calc.region(a) != calc.region(b):
    for _ in range(60):
      m = (a+b)/2
      if calc.region(m) == calc.region(a): a = m
      else: b = m
    u0, u1 = calc.flow(a, 0), calc.flow(a, 1)
    jump = u0 - u1
    # tangent of the seam by a second point
    print('   seam point', a, '|u0|-|u1| %.2e, jump %s, S0-S1 %.3e (S~%.3e)' % (np.linalg.norm(u0)-np.linalg.norm(u1), jump, f.action(a,0)-f.action(a,1), f.action(a,0)))
    # seam tangent t: gradient of (S0-S1) is along -(u0-u1): check numerically
    h = 1e-5*calc.nearest(a)
    D = lambda y: f.action(y, 0) - f.action(y, 1)
    gD = np.array([(D(a+e)-D(a-e))/(2*h) for e in (np.array([h,0.0]), np.array([0.0,h]))])
    print('   grad(S0-S1) %s vs -(u0-u1) %s' % (gD, -jump))
