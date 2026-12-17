"""
the stretch of space that a seam needs (docs/seams/meaning.md, 'The stretch that a seam needs'). space set by the
flow where it is, by its speed and its direction, is to the first order beyond Newton

  gamma = delta + (a u^2 delta + (b - a) u u)/c^2

stretched across the flow by a u^2/c^2 and along it by b u^2/c^2, in the squares of lengths, with u the escape-speed
flow, u^2 = 2 Phi. two requirements fix a and b, checked exactly (sympy):

  Part 1    one body's space is flat. round one body the flow runs straight in, and gamma's Ricci tensor, to the first
            order in GM/c^2, is proportional to b. with b = 0 the distance measured by the circumference,
            R = r sqrt(1 + 2a GM/c^2 r), has dR/dr = 1 to that order, so any a only relabels the distance from the body
  the seam  rulers held still measure h_ij = g_ij - g_0i g_0j/g_00 of ds^2 = -c^2 dT^2 + gamma_ij (dx^i - u^i dT)
            (dx^j - u^j dT), the clocks moving with the flow slowed only by their speed. to the first order h is
            gamma + u u/c^2. at a seam only the flow's direction changes, and both sides describe the same rulers
            held still, so h must not depend on that direction: b - a + 1 = 0

together a = 1 and b = 0, model 2.2's space (docs/part2/curved-space.md), and then h = (1 + 2 Phi/c^2) delta, general
relativity's space round bodies at rest to the same order. also checked: with a = 1, Part 1's flow round one body (the
escape speed at R) is u^2 = 2 Phi (1 - Phi/c^2) to the next order, model 2.2's slowed flow; and flat space (a = b = 0,
model 2.1) meets Part 1 but not the seam

then the engine's own models (engine/metric.py FlowSpacetime), at places on the seam between two equal bodies at rest
(engine/two_centre.py's exact flow): h from each side's lapse, flow and space, and the most that a length measured by a
ruler held still differs between the two sides' descriptions. in flat space (model 2.1) it is (Phi/c^2) sin(angle
between the flows); with space stretched (model 2.2) it is of the next order. the same places with the masses a
quarter as large confirm the orders: model 2.1's difference falls by 4 and model 2.2's by 16. the largest of each
over the seam comes from a scan of 400 places, 0.01 to 4 D out. the flow is exact, so there is no step to halve

it draws nothing, so it writes no backgrounds

run: python3 studies/seam_stretch.py     (a few seconds; needs sympy; prints, and writes
     logs/modelChecks/seamStretch_<datetime>/summary.log)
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
from engine.constants import MS, G, C

ALONG = (0.25, 0.5, 1.0, 2.0, 4.0)   #places on the seam, out from the line through the bodies, in D
a, b = sp.symbols('a b', real=True)  #the stretch across the flow and along it, in units of u^2/c^2


def firstOrder(e, small):
  """e to the first order in small"""
  return sp.expand(sp.series(e, small, 0, 2).removeO())


def partOne():
  """one body: gamma's Ricci tensor to the first order in eps = GM/c^2 (r, theta, phi), and the slope of R"""
  r, th, ph, eps = sp.symbols('r theta phi epsilon', positive=True)
  x = (r, th, ph)
  g = sp.diag(1 + 2*b*eps/r, (1 + 2*a*eps/r)*r**2, (1 + 2*a*eps/r)*r**2*sp.sin(th)**2)   #u^2/c^2 = 2 eps/r, radial
  gi = g.inv()
  gam = [[[sum(gi[i, l]*(sp.diff(g[l, j], x[k]) + sp.diff(g[l, k], x[j]) - sp.diff(g[j, k], x[l])) for l in range(3))/2
           for k in range(3)] for j in range(3)] for i in range(3)]

  def ricci(j, k):
    e = sum(sp.diff(gam[i][j][k], x[i]) - sp.diff(gam[i][j][i], x[k]) for i in range(3))
    e += sum(gam[i][i][l]*gam[l][j][k] - gam[i][k][l]*gam[l][j][i] for i in range(3) for l in range(3))
    return sp.factor(firstOrder(sp.simplify(e), eps))

  R = sp.Matrix(3, 3, lambda j, k: ricci(j, k))
  slope = firstOrder(sp.diff(r*sp.sqrt(1 + 2*a*eps/r), r), eps)
  return R, slope


def heldStill(direction):
  """h for the flow in a direction (a 3-vector of symbols), exact with N = 1, then to the first order in s = 1/c^2;
  and gamma"""
  s, phi = sp.symbols('s Phi', positive=True)
  u = sp.sqrt(2*phi)*direction
  gamma = sp.eye(3) + s*(a*2*phi*sp.eye(3) + (b - a)*u*u.T)
  gu = gamma*u
  h = gamma + gu*gu.T/(1/s - (u.T*gamma*u)[0])   #g_00 = -(c^2 - u.gamma.u), g_0i = -(gamma u)_i
  return h.applyfunc(lambda e: sp.simplify(firstOrder(e, s))), gamma, u, s, phi


def held(st, x, side):
  """h - delta in the engine: the space that rulers held still measure, from one side's lapse, flow and space"""
  N = 1 + st.lapseOffset(x, 0.0)
  u = st.flow(x, 0.0, side)
  k = st.space(x, 0.0, side)
  k = np.zeros((2, 2)) if k is None else k
  gu = u + k @ u                                        #gamma u
  return k + np.outer(gu, gu)/(N*N*C*C - u @ gu)


def engine(scale, along=ALONG):
  """for two equal bodies of scale solar masses 2e8 m apart: at places on the seam, the angle between the flows,
  (Phi/c^2) sin(angle), and the most a length that a ruler held still measures differs between the two sides, flat
  (model 2.1) and stretched (model 2.2)"""
  D = 2e8
  calc = SpecialFlowCalculator([Body(scale*MS, -D/2, 0.0), Body(scale*MS, D/2, 0.0)], 2)
  flat, stretched = FlowSpacetime(calc), FlowSpacetime(calc, transverse='flow')
  rows = []
  for y in along:
    x = np.array([0.0, y*D])
    uL, uR = calc.flow(x, 0), calc.flow(x, 1)
    angle = math.acos(max(-1.0, min(1.0, uL @ uR/(np.linalg.norm(uL)*np.linalg.norm(uR)))))
    phi = sum(G*body.mass/np.linalg.norm(x - body.pos) for body in calc.bodies)
    most = [0.5*np.abs(np.linalg.eigvalsh(held(st, x, 1) - held(st, x, 0))).max() for st in (flat, stretched)]
    rows.append((y, math.degrees(angle), phi/C**2*math.sin(angle), most[0], most[1]))
  return rows


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'seamStretch_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['the stretch of space that a seam needs: space set by the flow, gamma = delta + (a u^2 delta + (b - a) u u)/c^2,'
           ' stretched across the flow by a u^2/c^2 and along it by b u^2/c^2; exact, with sympy']
  R, slope = partOne()
  off = all(R[j, k] == 0 for j in range(3) for k in range(3) if j != k)
  lines.append('Part 1, one body: gamma\'s Ricci tensor to the first order in GM/c^2: R_rr = %s, R_thth = %s,'
               ' R_phph = %s, the rest %s' % (R[0, 0], R[1, 1], R[2, 2], '0' if off else 'NOT 0'))
  lines.append('  flat when %s; with b = 0, R = r sqrt(1 + 2a GM/c^2 r) has dR/dr = %s to that order, so a only'
               ' relabels the distance' % (sp.solve([R[0, 0], R[1, 1], R[2, 2]], [a, b], dict=True), slope))
  print('\n'.join(lines), flush=True)
  th, ph = sp.symbols('theta phi', real=True)
  h, gamma, u, s, phi = heldStill(sp.Matrix([sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th)]))
  rest = (h - sp.eye(3) - s*a*2*phi*sp.eye(3) - s*(b - a + 1)*u*u.T).applyfunc(sp.simplify)
  hx = heldStill(sp.Matrix([1, 0, 0]))[0]
  hy = heldStill(sp.Matrix([0, 1, 0]))[0]
  d = sp.factor((hx - hy)[0, 0])
  lines.append('the seam: to the first order, h = delta + (a u^2 delta + (b - a + 1) u u)/c^2 for the flow in any'
               ' direction (the rest: %s); h with the flow along x less h with it along y, xx part: %s; the same for'
               ' every direction when %s' % ('0' if rest == sp.zeros(3, 3) else rest, d, sp.solve(d, b, dict=True)))
  both = sp.solve([R[0, 0], b - a + 1], [a, b], dict=True)
  one = both[0]
  model22 = (1 + s*2*phi)*sp.eye(3) - s*u*u.T          #docs/part2/deriving-curved-space.md, u^2 = 2 Phi
  same22 = (gamma.subs(one) - model22).applyfunc(sp.simplify) == sp.zeros(3, 3)
  sameGR = (h.subs(one) - (1 + 2*phi*s)*sp.eye(3)).applyfunc(sp.simplify) == sp.zeros(3, 3)
  lines.append('together: %s. gamma = (1 + u^2/c^2) delta - u u/c^2, model 2.2\'s space: %s. h = (1 + 2 Phi/c^2) delta,'
               ' general relativity\'s space round bodies at rest to the first order: %s' % (both, same22, sameGR))
  speed = firstOrder(2*phi/sp.sqrt(1 + 2*phi*s), s)    #2GM/R, R = r sqrt(1 + 2 Phi/c^2) with a = 1
  lines.append('Part 1\'s flow round one body, the escape speed at R, with a = 1: u^2 = %s to the next order;'
               ' model 2.2\'s slowed flow 2 Phi (1 - Phi/c^2): %s'
               % (speed, sp.expand(speed - 2*phi*(1 - phi*s)) == 0))
  flatH = (h.subs({a: 0, b: 0}) - sp.eye(3)).applyfunc(sp.simplify)
  lines.append('flat space, a = b = 0 (model 2.1): Ricci %s, so Part 1 is met; h - delta = u u/c^2: %s, which turns'
               ' with the flow, so the seam is not' % ('0' if R.subs({a: 0, b: 0}) == sp.zeros(3, 3) else 'NOT 0',
                                                       (flatH - s*u*u.T).applyfunc(sp.simplify) == sp.zeros(3, 3)))
  print('\n'.join(lines[-4:]), flush=True)
  lines.append('the engine\'s models (engine/metric.py FlowSpacetime) on the seam between two equal bodies at rest,'
               ' 200,000 km apart: the most that a length measured by a ruler held still differs between the two'
               ' sides\' descriptions, as a share of itself')
  rows = {scale: engine(scale) for scale in (1.0, 0.25)}
  for scale in (1.0, 0.25):
    lines.append('  %s:' % ('a solar mass each' if scale == 1.0 else 'a quarter of a solar mass each'))
    lines.append('    out from the line   angle between the flows   (Phi/c^2) sin(angle)   flat (2.1)    stretched (2.2)')
    for y, angle, first, flatMost, stretchedMost in rows[scale]:
      lines.append('    %6.2f D            %9.4f deg             %.4e             %.4e    %.4e'
                   % (y, angle, first, flatMost, stretchedMost))
  fall = [(full[3]/quarter[3], full[4]/quarter[4]) for full, quarter in zip(rows[1.0], rows[0.25])]
  lines.append('  with the masses a quarter as large, the flat model\'s difference falls by %.3f to %.3f (the first'
               ' order: 4), the stretched model\'s by %.2f to %.2f (the next order: 16)'
               % (min(f[0] for f in fall), max(f[0] for f in fall), min(f[1] for f in fall), max(f[1] for f in fall)))
  scan = engine(1.0, np.geomspace(0.01, 4.0, 400))
  for i, name in ((3, 'flat (2.1)'), (4, 'stretched (2.2)')):
    top = max(scan, key=lambda row: row[i])
    lines.append('  the largest over the seam, a solar mass each, %s: %.4e, %.3f D out, where the flows are %.2f deg'
                 ' apart' % (name, top[i], top[0], top[1]))
  print('\n'.join(lines[-16:]), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
