"""
how the flow changes at a seam (docs/seams/meaning.md, 'The flow at a seam'). each side of a seam keeps the time
T = t + S/c^2 of the clocks falling with its own flow, t being the static time, and its flow is u = -grad S. so
u = -c^2 grad(T - t): the flow is read from how the falling clocks are set. going from one side's description to the
other's keeps every position (both use the same rulers held still) and re-sets the clocks, T_R = T_L + f(x) with
f = (S_R - S_L)/c^2. checked exactly (sympy), in ds^2 = -c^2 dT^2 + gamma_ij (dx^i - u^i dT)(dx^j - u^j dT), the
falling clocks keeping their own time (lapse 1):

  the rate     re-setting the clocks, T -> T + f(x), leaves g_00 alone, so a clock held still keeps its rate
  the flow     it takes gamma u to gamma u - (c^2 - gamma(u, u)) grad f, for any space and any flow
  the space    for gamma = (c^2 delta - u u)/(c^2 - u^2), which is model 2.2's space to the first order and has
               gamma u = u, two flows of the same speed: the left side re-set by grad f = (u_L - u_R)/(c^2 - u^2) is
               the right side, exactly. so u_R = u_L - c^2 grad f to the first order
  the speed    re-set by the same rule to a flow of another speed, the re-set clocks do not keep their own time
  the mirror   two flows of the same speed whose difference is along n are reflections of each other in the plane
               at right angles to n. on a seam S_L = S_R, so grad(S_R - S_L) is across it, and that plane is the seam
  the crosser  the left side's falling clocks, timed by the right side's clocks, keep their direction, and their
               speed in that time is (c^2 - u^2)/(c^2 - u^2 cos theta) of u, theta the angle between the flows

then the engine's exact two-body flow (engine/two_centre.py), for black bodies at rest of 4 and of 10 solar masses
beside one of one solar mass, 2e8 m apart, with the simulation's seam, and with the seam moved by adding to the light
body's constant 5% of its own S one D from it. at places on the seam, found by halving S_0 - S_1 along lines across
it: each side's flow against minus the slope of its own S, and the right side's flow against the left side's
reflected in the seam, the seam's direction across being that of grad(S_0 - S_1). the flow's speed is the escape
speed on both sides by construction, so it is not a check; also given, the rate of a clock held still from each
side's lapse, flow and space in model 2.2 (engine/metric.py FlowSpacetime). the slopes are central differences, at
two spacings, 10 km and 1 km either side, to show what is left is theirs; the flow is exact, so there is no step to
halve

it draws nothing, so it writes no backgrounds

run: python3 studies/seam_flow.py     (about ten seconds; needs sympy; prints, and writes
     logs/modelChecks/seamFlow_<datetime>/summary.log)
"""
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
import sympy as sp
from engine.flow import Body, SpecialFlowCalculator
from engine.metric import FlowSpacetime
from engine.logger import LOG_DIR
from engine.constants import MS, C

D = 2e8                                  #the distance between the bodies, m
ALONG = (0.1, 0.3, 0.6, 1.0, 2.0, 4.0)   #lines across the seam, out from the line through the bodies, in D
SPACINGS = (1e4, 1e3)                    #the central differences' spacing for the slopes of S, m
PAIRS = ((4.0, 0.0), (4.0, 0.05), (10.0, 0.0), (10.0, 0.05))   #(the heavy body in solar masses, the seam's move)


def metric(gamma, u, c):
  """ds^2 = -c^2 dT^2 + gamma (dx - u dT)^2 as a 4 x 4 matrix in (T, x, y, z), the lapse 1"""
  gu = gamma*u
  g = sp.zeros(4, 4)
  g[0, 0] = -(c**2 - (u.T*gamma*u)[0])
  for i in range(3):
    g[0, i + 1] = g[i + 1, 0] = -gu[i]
    for j in range(3):
      g[i + 1, j + 1] = gamma[i, j]
  return g


def reset(g, k):
  """the metric after the clocks are re-set, T' = T + f(x), where grad f = k at this place"""
  J = sp.eye(4)
  for i in range(3):
    J[0, i + 1] = -k[i]
  return (J.T*g*J).applyfunc(sp.simplify)


def zero(m):
  return m.applyfunc(sp.simplify) == sp.zeros(*m.shape)


def exact():
  """the sympy checks in the notes at the top: the lines for the summary"""
  c, v, vR = sp.symbols('c v v_R', positive=True)
  al, th, ph = sp.symbols('alpha theta phi', real=True)
  s = sp.Symbol('s', positive=True)                       #1/c^2
  lines = []
  gamma = sp.Matrix(3, 3, lambda i, j: sp.Symbol('gamma_%d%d' % (min(i, j) + 1, max(i, j) + 1)))
  u, k = sp.Matrix(sp.symbols('u_1:4')), sp.Matrix(sp.symbols('k_1:4'))
  g = metric(gamma, u, c)
  gp = reset(g, k)
  flow = sp.Matrix([-gp[0, i + 1] for i in range(3)]) - (gamma*u - (c**2 - (u.T*gamma*u)[0])*k)
  lines.append('re-setting the clocks, T -> T + f(x) with grad f = k, any space and flow: g_00 changes by %s, so a'
               ' clock held still keeps its rate; gamma u becomes gamma u - (c^2 - gamma(u, u)) k: %s'
               % (sp.simplify(gp[0, 0] - g[0, 0]), zero(flow)))

  def space(w):
    return (c**2*sp.eye(3) - w*w.T)/(c**2 - v**2)
  uL = v*sp.Matrix([sp.cos(al), sp.sin(al), 0])
  uR = v*sp.Matrix([sp.cos(al - th), sp.sin(al - th), 0])          #turned through theta
  first = space(uL).subs(c, 1/sp.sqrt(s)).applyfunc(lambda e: sp.series(e, s, 0, 2).removeO())
  lines.append('the space gamma = (c^2 delta - u u)/(c^2 - u^2): gamma u = u: %s; rulers held still measure'
               ' gamma + u u/(c^2 - u^2) = c^2 delta/(c^2 - u^2), the same in every direction: %s; to the first order'
               ' it is model 2.2\'s, (1 + u^2/c^2) delta - u u/c^2: %s'
               % (zero(space(uL)*uL - uL), zero(space(uL) + uL*uL.T/(c**2 - v**2) - c**2*sp.eye(3)/(c**2 - v**2)),
                  zero(first - ((1 + v**2*s)*sp.eye(3) - uL*uL.T*s))))
  kLR = (uL - uR)/(c**2 - v**2)
  lines.append('two flows of the same speed, u_L and u_R = u_L turned through theta: the left side re-set by'
               ' grad f = (u_L - u_R)/(c^2 - u^2) is the right side, exactly: %s. so u_R = u_L - (c^2 - u^2) grad f,'
               ' which is u_L - c^2 grad f to the first order'
               % zero(reset(metric(space(uL), uL, c), kLR) - metric(space(uR), uR, c)))
  print('\n'.join(lines), flush=True)
  be = sp.Symbol('beta', real=True)
  uRv = vR*sp.Matrix([sp.cos(be), sp.sin(be), 0])                   #any direction, any speed
  inv = reset(metric(space(uL), uL, c), (uL - uRv)/(c**2 - v**2)).inv()
  lapse2 = sp.factor(sp.simplify(-1/(c**2*inv[0, 0])))
  lines.append('re-set by the same rule to a flow of another speed v_R: the re-set clocks\' lapse squared is %s, 1'
               ' only when v_R = v (%s): the falling clocks keep their own time only if the speed is unchanged'
               % (lapse2, sp.simplify(lapse2.subs(vR, v)) == 1))
  p = sp.Matrix(sp.symbols('p_1:4', real=True))
  n = sp.Matrix([sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th)])   #any direction
  lam = sp.Symbol('lambda', real=True)
  roots = sp.solve(sp.simplify(((p - lam*n).T*(p - lam*n))[0] - (p.T*p)[0]), lam)
  lines.append('a flow p, and another of the same speed, p - lambda n, n a unit vector: lambda = %s, so the other is'
               ' p - 2 (p.n) n, p reflected in the plane at right angles to n'
               % ' or '.join(str(sp.factor(r)) for r in roots))
  ratio = sp.simplify(1/(1 + (kLR.T*uL)[0]))       #dx/dT_R = u_L/(1 + grad f . u_L), as a share of u_L
  lines.append('the left side\'s falling clocks timed by the right side\'s clocks: they keep their direction, and'
               ' their speed in that time is %s of u, %s to the first order'
               % (sp.factor(ratio), sp.expand(sp.series(ratio.subs(c, 1/sp.sqrt(s)), s, 0, 2).removeO())))
  print('\n'.join(lines[-3:]), flush=True)
  return lines


def slope(fn, x, h):
  """the slope of fn at x, by central differences h either side"""
  e = np.eye(2)
  return np.array([(fn(x + h*e[j]) - fn(x - h*e[j]))/(2*h) for j in range(2)])


def heldRate(st, x, side):
  """the rate of a clock held still at x, against the time of the side's falling clocks: sqrt(-g_00)/c"""
  N = 1 + st.lapseOffset(x, 0.0)
  u = st.flow(x, 0.0, side)
  k = st.space(x, 0.0, side)
  gu = u if k is None else u + k @ u
  return math.sqrt(N*N - (u @ gu)/(C*C))


def engine(heavy, move):
  """places on the seam between heavy and one solar mass, the seam moved by move: the rows, and the largest
  departures, as shares of the flow's speed, at each spacing"""
  calc = SpecialFlowCalculator([Body(heavy*MS, -D/2, 0.0), Body(MS, D/2, 0.0)], 2)
  calc.flow(np.array([0.0, D]), 0)                                 #builds the exact flow
  field = calc.rayField()
  far = np.array([1.5*D, 0.0])                                     #one D beyond the light body
  field.offsets[1] += move*(field.action(far, 1) - field.offsets[1])
  st = FlowSpacetime(calc, transverse='flow')
  S = field.action
  gap = lambda x: S(x, 0) - S(x, 1)
  rows, worst = [], {h: [0.0, 0.0] for h in SPACINGS}
  rate = 0.0
  for y in ALONG:
    xs = np.linspace(-0.48*D, 4.0*D, 600)
    gaps = [gap(np.array([x, y*D])) for x in xs]
    for j in range(len(xs) - 1):
      if gaps[j]*gaps[j + 1] > 0:
        continue
      a, b = xs[j], xs[j + 1]
      for _ in range(60):
        m = (a + b)/2
        if gap(np.array([a, y*D]))*gap(np.array([m, y*D])) <= 0:
          b = m
        else:
          a = m
      x = np.array([(a + b)/2, y*D])
      if abs(gap(x)) > 1e-6*S(x, 0):                              #a jump between branches, not the seam
        continue
      u0, u1 = calc.flow(x, 0), calc.flow(x, 1)
      speed = np.linalg.norm(u0)
      for h in SPACINGS:
        g0, g1 = slope(lambda q: S(q, 0), x, h), slope(lambda q: S(q, 1), x, h)
        n = (g0 - g1)/np.linalg.norm(g0 - g1)                      #across the seam, into body 1's side
        worst[h][0] = max(worst[h][0], np.linalg.norm(u0 + g0)/speed, np.linalg.norm(u1 + g1)/speed)
        worst[h][1] = max(worst[h][1], np.linalg.norm(u1 - (u0 - 2*(u0 @ n)*n))/speed)
        if h == SPACINGS[0]:
          along = np.array([-n[1], n[0]])                          #along the seam
          parts = (u0 @ along, u1 @ along, u0 @ n, u1 @ n)
      angle = math.degrees(math.acos(np.clip(u0 @ u1/(speed*np.linalg.norm(u1)), -1.0, 1.0)))
      rate = max(rate, abs(heldRate(st, x, 0) - heldRate(st, x, 1)))
      rows.append((x[0]/D, y, speed, angle) + parts + (np.linalg.norm(u1 - u0),))
  return rows, worst, rate


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'seamFlow_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['how the flow changes at a seam: a change of the falling clocks, T_R = T_L + f(x), in'
           ' ds^2 = -c^2 dT^2 + gamma (dx - u dT)^2 with lapse 1; exact, with sympy']
  lines += exact()
  lines.append('the engine\'s exact flow (engine/two_centre.py) round black bodies at rest, the heavy one at -D/2,'
               ' one solar mass at +D/2, D = 200,000 km; at places on the seam, the flow on each side (km/s), along'
               ' the seam (positive away from the line through the bodies) and across it (positive into the light'
               ' body\'s side)')
  for heavy, move in PAIRS:
    rows, worst, rate = engine(heavy, move)
    lines.append('  %g solar masses beside 1, %s:' % (heavy, 'the simulation\'s seam' if move == 0 else
                 'the seam moved, %g of the light body\'s S one D from it added to its constant' % move))
    lines.append('    place on the seam (D)   speed (km/s)   angle between   along: heavy side, light side'
                 '   across: heavy side, light side   jump (km/s)')
    for x, y, speed, angle, a0, a1, n0, n1, jump in rows:
      lines.append('    (%6.3f, %4.1f)          %8.2f       %7.2f deg     %9.2f %9.2f            %9.2f %9.2f'
                   '            %8.2f' % (x, y, speed/1e3, angle, a0/1e3, a1/1e3, n0/1e3, n1/1e3, jump/1e3))
    for h in SPACINGS:
      lines.append('    slopes %g km either side: the most that a flow differs from minus the slope of its S, %.1e of'
                   ' the speed; the most that the light side\'s flow differs from the heavy side\'s reflected in the'
                   ' seam, %.1e' % (h/1e3, worst[h][0], worst[h][1]))
    lines.append('    a clock held still, model 2.2: its rate differs between the two sides\' descriptions by at most'
                 ' %.1e' % rate)
    print('\n'.join(lines[-(len(rows) + 5):]), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
