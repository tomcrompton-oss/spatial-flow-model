"""
A White Hole's Horizon (docs/rabbit-holes/white-horizon.md): light at a white hole's horizon, the mirror of
studies/horizon_peeling.py, then a spinning white hole and the inner horizon of a spinning black hole

space flows out of a white hole at u = c sqrt(rs/r). light sent in moves at u - c, which is zero at the horizon and,
close to it, -|du/dr| (r - rs): its distance from the horizon shrinks by e every 2 rs/c, the rate at which light peels
off a black hole's horizon. outside, light sent in creeps towards the horizon for ever; inside, where space flows out
faster than light, light sent in is carried out towards it in the same way. the four parts:

  light    light sent straight in, by the flow model (SpecialFlowCalculator, a white body, second order, momentum
           step), from 3, 2 and 1.5 rs outside and from 0.3, 0.6 and 0.9 rs inside, until it is 1e-9 rs from the
           horizon: the rate ln|r - rs| changes while within 1e-3 rs, against -c/(2 rs), at two steps; the outside
           rays' times against exact general relativity (the time reverse of a black hole's outgoing light,
           T = (2 rs/c)[F(s0) - F(s)], F = s^2/2 + s + ln|s - 1|, s = sqrt(r/rs)). a one-solar-mass hole; all of it
           scales with rs
  squeeze  two rays sent in from 3 rs, 0.01 rs/c apart: the gap between them in the flowing space - the wavelength
           measured by observers carried out with the space - against e^(-t c/(2 rs))
  spin     a spinning white hole (spin 0.9, 4e6 solar masses, the Rotating Black Holes page's hole) as Hamilton and
           Lisle's river (engine/kerr.py) run backwards: the river flows out, and alpha and the twist are each kept or
           reversed. light from 10^4 M past it at b0 = +-30 and +-12 M, its bend against exact Kerr's (the bend from
           infinity to infinity does not depend on the time coordinate, and the outside is Kerr's for either hole), by
           the river model's own velocity step (the only step that has a twist) at two step sizes; the same white
           river by the momentum step (the metric's own paths, which carry no twist); the time reverse alone (the
           river out, alpha reversed, the twist kept) against exact Kerr of the opposite spin; then light sent straight in
           towards the white hole from 6 M, which should hover at Kerr's outer horizon r+
  inner    inside the black hole of the same spin (the momentum step): light of the outgoing principal family
           (impact parameter b = a), sent out from 1.0 M (between the horizons) and from 0.4 M (inside the inner
           one). it gathers at the inner horizon r- = M - sqrt(M^2 - a^2) from both sides; the rate ln|r - r-|
           changes while it is within 1e-4 to 1e-2 M of it, against the inner horizon's surface gravity
           kappa- = (r+ - r-)/(2 (r-^2 + a^2)) c/M, at three steps. the fit's window reaches 1e-2 M, where the
           approach is not yet quite exponential, so the rate is good to about half a per cent

writes logs/whiteHorizon/whiteHorizon_<datetime>/: a csv and log per ray of the light part (t in rs/c, log10 of the
distance from the horizon in rs, exact GR's t), whiteHorizon.full.json (that distance against t, for the viewer; a
graph, with no flow drawn, so no backgrounds file) and summary.log

settings: WH_ONLY=light,squeeze,spin,inner (all by default) runs only those parts

run: python3 studies/white_horizon.py     (about 5 minutes, one process)
"""
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                     #studies/, for the helpers
import numpy as np
from engine.flow import Body, SpecialFlowCalculator, Particle, Config
from engine.kerr import KerrFlowCalculator
from engine.logger import LOG_DIR
from engine.constants import *
from engine.exact import schwarzschildRadius, kerrDeflectionExact, kerrImpactParameter, kerrHorizon
from two_body_escapes import writeViewerFiles

ONLY = [s for s in os.environ.get('WH_ONLY', 'light,squeeze,spin,inner').split(',') if s]

#light and squeeze
MASS = MS
RS = schwarzschildRadius(MASS)
STEP = 2e-4        #each step moves this fraction of the ray's distance from the horizon, and at most 2 STEP rs/c
NEAR = 1e-3        #the rate is fitted while the ray is within this many rs of the horizon
STOP = 1e-9        #each ray is followed until it is this close to the horizon (rs)
STARTS = (3.0, 2.0, 1.5, 0.9, 0.6, 0.3)
COLOURS = {3.0: '#b5d4f4', 2.0: '#5ea0e6', 1.5: '#185fa5', 0.9: '#f2b38a', 0.6: '#eb6834', 0.3: '#a8441b'}

#spin and inner
KERR_MASS = 4e6*MS
SPIN = 0.9
FAR = 1e4          #light past the spinning hole starts and ends this far out (M)
FRACTION = 3e-4    #the adaptive step's fraction, as studies/kerr_comparison.py


def F(r):
  s = math.sqrt(r/RS)
  return s*s/2 + s + math.log(abs(s - 1))

def exactTime(r0, r):
  """light sent in from r0, outside the horizon, reaches r after this long in the white hole's time (s)"""
  return 2*RS/C*(F(r0) - F(r))


# --- light and squeeze ---------------------------------------------------------------------------------------------

def ray(r0, step=STEP, delay=0.0):
  """light sent straight in from r0 at time delay: rows of (t in rs/c, r in rs)"""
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

def rate(rows, near=NEAR):
  pts = [(t, math.log(abs(r - 1))) for t, r in rows if abs(r - 1) < near]
  return float(np.polyfit([a for a, _ in pts], [b for _, b in pts], 1)[0])

def at(rows, T):
  return float(np.interp(T, [q[0] for q in rows], [q[1] for q in rows]))


def light(folder):
  lines = ['light: sent straight in towards a white hole of one solar mass (rs %.4g m, rs/c %.4g s); expected rate'
           ' -c/(2 rs) = -0.5 c/rs. the flow model, SpecialFlowCalculator (momentum step, second order), each step'
           ' %g of the distance to the horizon (at most %g rs/c), followed to %g rs from it' % (RS, RS/C, STEP, 2*STEP, STOP)]
  made = []
  for r0 in STARTS:
    rows = ray(r0*RS)
    half = rate(ray(r0*RS, STEP/2))
    line = '  from %.1f rs (%s): ln|r - rs| changes at %+.6f c/rs within %g rs of the horizon (at half the step %+.6f)' % (
      r0, 'outside' if r0 > 1 else 'inside', rate(rows), NEAR, half)
    if r0 > 1:
      kept = [(t, r) for t, r in rows[1:] if r - 1 > 1e-6]
      worst = max(abs(t - exactTime(r0*RS, r*RS)*C/RS) for t, r in kept)
      line += '; its time against exact GR at most %.1e rs/c, to 1e-6 rs out (%.1f rs/c)' % (worst, kept[-1][0])
    else:
      line += '; within %.0e rs of the horizon after %.2f rs/c' % (STOP, rows[-1][0])
    lines.append(line)
    path = os.path.join(folder, 'ray_from_%grs.csv' % r0)
    with open(path, 'w') as f:
      f.write('t (rs/c),log10 distance from the horizon (rs),exact GR t (rs/c)\n')
      for t, r in rows[::max(1, len(rows)//400)] + [rows[-1]]:
        exact = exactTime(r0*RS, r*RS)*C/RS if r0 > 1 else float('nan')
        f.write('%.8g,%.8g,%.8g\n' % (t, math.log10(abs(r - 1)), exact))
    with open(path[:-4] + '.log', 'w') as f:
      f.write('light sent straight in from %g rs towards a white hole of one solar mass (%s the horizon): t in rs/c,'
              ' log10 of the distance from the horizon in rs, and exact general relativity\'s t (outside only)\n%s\n'
              % (r0, 'outside' if r0 > 1 else 'inside', line.strip()))
    made.append((path, COLOURS[r0], 'solid'))
  X, Y = 't (rs/c)', 'log10 distance from the horizon (rs)'
  writeViewerFiles(folder, 'whiteHorizon', made, selection=((X, Y),),
                   styles=lambda colour, style='solid': {X + ' / ' + Y: [colour, style, colour]},
                   preferences={'equalAspect': False, 'showBodies': False, 'showSchwarzschild': False, 'showFlow': False,
                                'showPathLegend': False})
  return lines


def squeeze(folder):
  lines = ['squeeze: two rays sent straight in from 3 rs, 0.01 rs/c apart; the gap between them in the flowing space,'
           ' and how much shorter it is than at t = 1 rs/c, against e^(0.5 (t - 1))']
  first, second = ray(3*RS), ray(3*RS, delay=0.01*RS/C)
  g0 = None
  for T in (1, 5, 10, 15, 20, 25, 30):
    gap = at(second, T) - at(first, T)
    g0 = g0 or gap
    lines.append('  t = %4.0f rs/c: gap %.4e rs, %10.4g times shorter (e^(0.5 (t - 1)) = %.4g)' % (
      T, gap, g0/gap, math.exp(0.5*(T - 1))))
  return lines


# --- spin and inner ------------------------------------------------------------------------------------------------

class WhiteKerr(KerrFlowCalculator):
  """Hamilton and Lisle's river flowing out; alphaSign keeps (+1) or reverses (-1) alpha, twist the twist"""

  def __init__(self, bodies, twist=1.0, alphaSign=1.0, step='velocity'):
    super().__init__(bodies, 2, twist, step=step)
    self.alphaSign = alphaSign

  def flow(self, pos, region=None, t=0.0):
    return -super().flow(pos, region, t)

  def alpha(self, pos):
    return self.alphaSign*super().alpha(pos)

  def alphaForce(self, x, w):
    return self.alphaSign*super().alphaForce(x, w)


def config(fraction):
  c = Config()
  c.dt, c.stepFraction = 1e9, fraction
  return c

def bend(calc, b0, fraction=FRACTION):
  """light from (-FAR, b0) M along +x to x = +FAR M: its bend towards the hole, and its impact parameter"""
  p = Particle()
  p.pos = np.array([-FAR*calc.M, b0*calc.M])
  calc.initPW(p, np.array([C, 0.0]))
  b = kerrImpactParameter(p.pos, p.w, p.u, calc.a*getattr(calc, 'alphaSign', 1.0))
  for dt in calc.steps(p, config(fraction), 2*FAR*calc.M/C):
    calc.move(p, dt)
  angle = math.atan2(p.w[1], p.w[0])
  return (-angle if b0 > 0 else angle), b


def spin(folder):
  M = G*KERR_MASS/C**2
  lines = ['spin: a white hole of %g solar masses, spin %g (r+ = %.6f M; the equatorial ergosurface, where the river'
           ' reaches c, at 2 M). light from %g M past it, its bend against exact Kerr\'s - 1; positive b0 goes against'
           ' the spin. adaptive steps, fraction %g' % (KERR_MASS/MS, SPIN, kerrHorizon(KERR_MASS, SPIN)/M, FAR, FRACTION),
           '  %-46s %10s %10s %10s %10s' % ('the river', 'b0 = 30', '-30', '12', '-12')]
  hole = lambda: [Body(KERR_MASS, spin=SPIN)]
  cases = [('black, the velocity step (Rotating Black Holes)', lambda: KerrFlowCalculator(hole(), 2, 1.0, step='velocity')),
           ('white: alpha kept, twist reversed', lambda: WhiteKerr(hole(), -1.0, 1.0)),
           ('white: alpha kept, twist kept', lambda: WhiteKerr(hole(), 1.0, 1.0)),
           ('white: alpha reversed, twist kept', lambda: WhiteKerr(hole(), 1.0, -1.0)),
           ('white: alpha reversed, twist reversed', lambda: WhiteKerr(hole(), -1.0, -1.0)),
           ('white: alpha kept, no twist', lambda: WhiteKerr(hole(), 0.0, 1.0)),
           ('white: alpha kept, the momentum step', lambda: WhiteKerr(hole(), 1.0, 1.0, step='momentum'))]
  for name, make in cases:
    row = []
    for b0 in (30, -30, 12, -12):
      got, b = bend(make(), b0)
      row.append(got/kerrDeflectionExact(b, KERR_MASS, SPIN) - 1)
    lines.append('  %-46s %+10.2e %+10.2e %+10.2e %+10.2e' % (name, *row))
  for name, make in (cases[1], cases[6]):
    row = []
    for b0 in (30, -30, 12, -12):
      got, b = bend(make(), b0, FRACTION/2)
      row.append(got/kerrDeflectionExact(b, KERR_MASS, SPIN) - 1)
    lines.append('  %-46s %+10.2e %+10.2e %+10.2e %+10.2e' % (name + ', half the step', *row))
  row = []
  for b0 in (30, -30, 12, -12):
    got, b = bend(WhiteKerr(hole(), 1.0, -1.0), b0)
    row.append(got/kerrDeflectionExact(b, KERR_MASS, -SPIN) - 1)
  lines.append('  %-46s %+10.2e %+10.2e %+10.2e %+10.2e' % ('the time reverse alone (alpha reversed, twist kept)'
                                                         ' against exact Kerr of spin %g' % -SPIN, *row))
  calc = WhiteKerr(hole(), 1.0, 1.0, step='momentum')
  p = Particle()
  p.pos = np.array([math.sqrt((6*M)**2 + calc.a**2), 0.0])
  calc.initPW(p, np.array([-C, 0.0]))
  seen = []
  while p.t < 400*M/C:
    calc.move(p, calc.stepSize(p, 1e-3))
    R = np.linalg.norm(p.pos)
    seen.append((p.t*C/M, math.sqrt(R*R - calc.a**2)/M))
  pick = lambda T: min(seen, key=lambda q: abs(q[0] - T))[1]
  lines.append('  light sent straight in from 6 M (the momentum step): r after 100, 200 and 400 M/c: %.6f, %.6f, %.6f M'
               % (pick(100), pick(200), pick(400)))
  return lines


def inner(folder):
  hole = KerrFlowCalculator([Body(KERR_MASS, spin=SPIN)])
  M, a = hole.M, hole.a
  rp, rm = (M + math.sqrt(M*M - a*a))/M, (M - math.sqrt(M*M - a*a))/M
  kappa = (rp - rm)/(2*(rm*rm + SPIN*SPIN))
  lines = ['inner: inside a black hole of spin %g (the momentum step, adaptive): r+ = %.6f M, r- = %.6f M, kappa- ='
           ' %.6f c/M (kappa+ = %.6f). light with b = a sent out; ln|r - r-| fitted while 1e-4 to 1e-2 M from r-'
           % (SPIN, rp, rm, kappa, (rp - rm)/(2*(rp*rp + SPIN*SPIN)))]
  for fraction in (5e-4, 2.5e-4, 1.25e-4):
    for r0 in (1.0, 0.4):
      calc = KerrFlowCalculator([Body(KERR_MASS, spin=SPIN)])
      p = Particle()
      R0 = math.sqrt((r0*M)**2 + a*a)
      p.pos = np.array([R0, 0.0])
      wt = a*C/R0
      calc.initPW(p, np.array([math.sqrt(C*C - wt*wt), wt]))
      pts, r = [], r0
      while p.t < 40*M/C:
        calc.move(p, calc.stepSize(p, fraction))
        R = np.linalg.norm(p.pos)
        r = math.sqrt(R*R - a*a)/M
        if 1e-4 < abs(r - rm) < 1e-2:
          pts.append((p.t*C/M, math.log(abs(r - rm))))
      slope = float(np.polyfit(*zip(*pts), 1)[0])
      lines.append('  fraction %-8g from %.1f M (%s): r at 40 M/c %.6f M; ln|r - r-| changes at %+.5f c/M (/ -kappa- - 1:'
                   ' %+.1e)' % (fraction, r0, 'between the horizons' if r0 > rm else 'inside r-', r, slope,
                                -slope/kappa - 1))
  return lines


def main():
  folder = os.path.join(LOG_DIR, 'whiteHorizon', 'whiteHorizon_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  for name, part in (('light', light), ('squeeze', squeeze), ('spin', spin), ('inner', inner)):
    if name in ONLY:
      found = part(folder)
      lines += found + ['']
      print('\n'.join(found) + '\n', flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines))
  print('written to', folder)


if __name__ == '__main__':
  main()
