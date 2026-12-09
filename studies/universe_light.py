"""
light across the expanding universe, in the flow model: its reddening, how bright a far source looks, and the
supernovae from which dark energy was found (the rabbit hole page Light Across the Universe; it follows If Space
Were Dark Energy, which found the flow and did not send light through it)

the flow of a universe of evenly spread matter and dark energy, in flat space with the flow's own clocks keeping the
time, is u = H(t) x outward from any point (studies/dark_energy_checks.py part 2: exact). with dark energy's rate
HL = H0 sqrt(its share), H(t) = HL coth(3 HL t/2), and the universe's size goes as sinh^(2/3)(3 HL t/2). with matter
alone H(t) = 2/(3 t) and the size goes as t^(2/3). Universe is that flow as an engine spacetime (engine/metric.py),
and it changes with time, which no flow in the earlier dark energy studies did

  1. light sent from one place at one time and followed by the engine until today. the engine's reddening (how far
     the light's momentum has fallen, as the observers moving with the flow measure it) against the growth of the
     universe's size since it was sent, and the distance it has reached against the exact integral
  2. how bright a far source looks: its light is spread over a sphere of the distance it has reached, and is dimmed
     twice more by the reddening. against the 40 binned supernovae of the Pantheon sample (Scolnic and others 2018),
     for matter and dark energy in Planck's shares, for matter alone, and for the share of dark energy that fits best
  3. light from where space flows away faster than light. light sent towards us from such a place is carried away
     at first and arrives all the same, because the flow there slows. the engine's paths, which start at the
     distance the exact integral gives and should end on us today
  4. the horizons: how far light has come since the Big Bang, and the furthest place from which light sent today
     will ever reach us
  5. a run to watch: light arriving today from four sources, the sources themselves moving with space, and light
     sent towards us today from each side of the furthest place that can still reach us

writes logs/universeLight/universeLight_<datetime>/: a csv and log for each path of part 5, the viewer files
(universeLight.full.json, with its backgrounds file) and summary.log

run: python3 studies/universe_light.py [--step 0.002]      (about a minute; then
     python3 scripts/publish_run.py logs/universeLight/universeLight_<datetime>)
--step is each step of the engine as a share of the time since the Big Bang; every path is run again at half of it.

it should give: the engine's reddening within a part in a million of the growth in size, and its distances within a
part in a million of the integral; the supernovae fitted by matter and dark energy to about their own errors, and
missed by matter alone by several times as much; the flow at the source faster than light for everything redder
than 1.6; light having come 46 billion light years since the Big Bang, and light sent today arriving only from
within 17 billion.
"""
import argparse
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))                     #studies/, for the helpers
import numpy as np
from engine.flow import Particle
from engine.metric import MetricCalculator, Spacetime
from engine.logger import LOG_DIR
from engine.constants import C
from engine.backgrounds import Backgrounds, LOG_LINE as BACKGROUNDS_LINE
from part1_examples import write
from two_body_escapes import writeViewerFiles
from dark_energy_runs import YEAR, MPC, H0, OMEGA_L

GLY = 1e9*C*YEAR                   #a billion light years, m
GYR = 1e9*YEAR
COLUMNS = ['t', 'pt', 'pos_x', 'pos_y', 'v_x', 'v_y']
SERIES = ['#2a78d6', '#eb6834', '#1baf7a', '#8a5cd8']
GREY, GOLD, PINK = '#7a7a74', '#d6a21e', '#d64c7a'
#the viewer's settings: distance across, in megaparsecs (a prefs file counts the viewer's units from 1, so 7), growing
#to the right, and time upward with no values (the player's clock gives it in years); the legend starts closed, with paths of one style on one line
PREFS = {'mode': 'time', 'ctTime': False, 'unit': 7, 'reverseX': False, 'showYValues': False, 'showFlowLines': False,
         'showCones': False, 'showFlow': False, 'showBodies': False, 'showSchwarzschild': False, 'showPathLegend': True,
         'legendBox': 'closed', 'groupLegend': True, 'showFieldKey': False, 'replaySpeed': '1'}
X_T = lambda colour, style='solid': {'pos_x / t': [colour, style, colour]}

#Scolnic and others 2018 (ApJ 859, 101), the Pantheon sample in 40 bins (lcparam_DS17f.txt): the reddening z, the
#brightness at its peak as a magnitude, and that magnitude's error. the errors are the statistical ones alone
SUPERNOVAE = ((0.014, 14.57001926, 0.0311), (0.0194, 15.2279603507, 0.02645), (0.0264, 15.934102317, 0.0231),
              (0.0329, 16.4217829558, 0.0235), (0.0396, 16.836418956, 0.02845), (0.0475, 17.2346439906, 0.0334),
              (0.056, 17.5758459622, 0.03215), (0.064, 17.9104543501, 0.0439), (0.0721, 18.1780074589, 0.03865),
              (0.0811, 18.5543855764, 0.04225), (0.0889, 18.7006554037, 0.03635), (0.1001, 19.0388242428, 0.03515),
              (0.1071, 19.1720185353, 0.03355), (0.1195, 19.3711295152, 0.026), (0.1278, 19.5555026238, 0.02635),
              (0.1396, 19.8185930766, 0.02335), (0.1519, 19.9445025196, 0.0237), (0.1635, 20.0642537602, 0.02585),
              (0.1778, 20.3389008923, 0.01965), (0.1906, 20.5047456137, 0.02205), (0.2067, 20.6854007995, 0.0214),
              (0.2216, 20.8610322507, 0.0233), (0.2405, 21.0518440051, 0.0222), (0.2558, 21.2037930719, 0.02025),
              (0.2762, 21.3636137766, 0.0221), (0.2972, 21.5790014334, 0.0216), (0.3215, 21.813277279, 0.0214),
              (0.3453, 21.9665751024, 0.0234), (0.3708, 22.1428940056, 0.02145), (0.4049, 22.3799192408, 0.03225),
              (0.4355, 22.5579272526, 0.0254), (0.4738, 22.797376642, 0.02935), (0.5174, 23.0011594448, 0.02685),
              (0.5742, 23.3004345026, 0.0245), (0.6299, 23.5036280324, 0.031), (0.724, 23.8666293039, 0.027),
              (0.821, 24.2445519795, 0.0248), (0.9511, 24.6411323707, 0.0276), (1.2336, 25.3039940191, 0.05635),
              (1.6123, 25.9259729107, 0.0735))


class Universe(Spacetime):
  """evenly spread matter and dark energy, as the flow u = H(t) x in flat space with the flow's own time: h0 the
  rate of expansion today, share dark energy's share of the density today (0: matter alone)"""
  static = False

  def __init__(self, h0, share):
    self.h0, self.share = h0, share
    self.hl = h0*math.sqrt(share)
    self.age = 2/(3*h0) if share == 0 else 2/(3*self.hl)*math.atanh(math.sqrt(share))

  def describe(self):
    return 'a universe of matter and dark energy (%.3f of the density today), u = H(t) x' % self.share

  def hubble(self, t):
    """H(t)"""
    return 2/(3*t) if self.share == 0 else self.hl/math.tanh(1.5*self.hl*t)

  def size(self, t):
    """the universe's size at t, over its size today"""
    if self.share == 0:
      return (t/self.age)**(2/3)
    return (math.sinh(1.5*self.hl*t)/math.sinh(1.5*self.hl*self.age))**(2/3)

  def when(self, z):
    """the time at which the universe was 1/(1 + z) of its size today"""
    if self.share == 0:
      return self.age*(1 + z)**-1.5
    return math.asinh(math.sinh(1.5*self.hl*self.age)*(1 + z)**-1.5)/(1.5*self.hl)

  def flow(self, x, t, region=None):
    return self.hubble(t)*np.asarray(x, dtype=float)

  def reach(self, t1, t2, n=200):
    """how far apart today are two places that light crosses between t1 and t2: the integral of c dt/size, taken
    in the cube root of the time, in which it is smooth down to the Big Bang"""
    x, w = np.polynomial.legendre.leggauss(n)
    a, b = t1**(1/3), t2**(1/3)
    s = (a + b)/2 + (b - a)/2*x
    return (b - a)/2*float(np.sum(w*3*s*s*C/np.array([self.size(v**3) for v in s])))

  def bright(self, z):
    """the distance that gives a source's brightness, for light reddened by z: (1 + z) times how far the light has
    reached"""
    return (1 + z)*self.reach(self.when(z), self.age)


def follow(calc, start, t0, way, span, step, every=None, stop=None):
  """light (way +1 outward, -1 inward) or a thing moving with space (way 0) from x = start at t0 until span, each step
  step of the time since the Big Bang: (the particle, the size of its momentum at the start, rows if every,
  its furthest distance and when)"""
  p = Particle()
  p.pos = np.array([start, 0.0])
  p.t = t0
  if way:
    calc.initLight(p, np.array([float(way), 0.0]))
  else:
    calc.initPFreefall(p)
  first = math.hypot(*p.q)
  rows, steps, far = [(p.t, p.pt, *p.pos, *p.v)], 0, (p.pos[0], p.t)
  while p.t < span*(1 - 1e-13) and (stop is None or not stop(p)):
    calc.move(p, min(step*p.t, span - p.t))
    steps += 1
    if p.pos[0] > far[0]:
      far = (p.pos[0], p.t)
    if every and steps % every == 0:
      rows.append((p.t, p.pt, *p.pos, *p.v))
  if every and rows[-1][0] != p.t:
    rows.append((p.t, p.pt, *p.pos, *p.v))
  return p, first, rows, far


def reddening(say, real, step):
  calc = MetricCalculator(real)
  say('1. light sent outward from one place and followed by the engine until today, %.3f billion years. the reddening '
      'is how far its momentum has fallen, less 1; the distance is how far from where it started it is today'
      % (real.age/GYR))
  for z in (0.1, 0.5, 1.0, 2.0, 5.0, 10.0):
    sent = real.when(z)
    out = []
    for size in (step, step/2):
      p, first, _, _ = follow(calc, 0.0, sent, 1, real.age, size)
      out.append((first/math.hypot(*p.q) - 1, p.pos[0]))
    exact = real.reach(sent, real.age)
    say('    sent at %7.4f billion years, when the universe was 1/%g of its size: the engine\'s reddening %.7f (half '
        'the step: %.7f), which is %.1e from %g; it has reached %.4f billion light years (%.4f), the integral '
        '%.4f, ratio - 1 = %.1e (%.1e)'
        % (sent/GYR, 1 + z, out[0][0], out[1][0], out[1][0]/z - 1, z, out[0][1]/GLY, out[1][1]/GLY, exact/GLY,
           out[0][1]/exact - 1, out[1][1]/exact - 1))
  say('  the reddening is the growth of the universe since the light was sent, as the standard account has it. in the '
      'flow it is the light\'s momentum p falling at dp/dt = -H p: the space the light crosses is spreading, and each '
      'part of the way takes a share H dt off it')
  say()


def fit(model):
  """a model's distances against the supernovae, with the supernovae's own brightness left free: (the sum of the
  squares of the misses over the errors, the typical miss in magnitudes, the misses)"""
  z, m, e = (np.array(col) for col in zip(*SUPERNOVAE))
  mu = np.array([5*math.log10(model.bright(v)*model.h0/C) for v in z])
  offset = float(np.sum((m - mu)/e**2)/np.sum(1/e**2))
  miss = m - mu - offset
  return float(np.sum((miss/e)**2)), float(np.sqrt(np.mean(miss**2))), miss


def supernovae(say, real, matter):
  say('2. how bright a far source looks. its light is spread over a sphere whose radius is the distance the light has '
      'reached, and it is dimmed by (1 + z) twice more: each piece of light carries less, and the pieces arrive less '
      'often. so it looks as if it were at (1 + z) times that distance')
  say('  for the same rate of expansion today, %.1f km/s for each megaparsec, with dark energy %.3f of the density and '
      'with matter alone:' % (real.h0*MPC/1e3, real.share))
  for z in (0.1, 0.5, 1.0, 1.5):
    a, b = real.bright(z), matter.bright(z)
    say('    reddened by %.1f: it looks %.3f billion light years away with dark energy and %.3f with matter alone. with '
        'dark energy it is %.1f%% fainter, %.3f magnitudes' % (z, a/GLY, b/GLY, 100*(1 - (b/a)**2), 5*math.log10(a/b)))
  say('  the ages: %.2f billion years with dark energy, %.2f with matter alone (the oldest stars are about 13)'
      % (real.age/GYR, matter.age/GYR))
  say('  against the %d binned supernovae of the Pantheon sample (Scolnic and others 2018), from z = %.3f to %.2f. the '
      'supernovae\'s own brightness is not known apart from the rate of expansion, so one number is fitted for each '
      'account; the errors are the statistical ones alone. the sum of the squares of the misses over the errors '
      'would be about %d for an account that fits:' % (len(SUPERNOVAE), SUPERNOVAE[0][0], SUPERNOVAE[-1][0],
                                                      len(SUPERNOVAE) - 1))
  for name, model in (('matter and dark energy in Planck\'s shares', real), ('matter alone', matter)):
    chi, typical, miss = fit(model)
    say('    %s: %.1f, typical miss %.3f magnitudes; the misses at z = 0.014, 0.10, 0.52 and 0.95: %+.3f, %+.3f, '
        '%+.3f, %+.3f' % (name, chi, typical, miss[0], miss[11], miss[32], miss[37]))
  shares = [k/200 for k in range(0, 191)]
  chis = [fit(Universe(real.h0, s))[0] for s in shares]
  k = int(np.argmin(chis))
  within = [s for s, c in zip(shares, chis) if c <= chis[k] + 1]
  say('  the share of dark energy that fits best, in steps of 0.005: %.3f (%.3f to %.3f for a sum 1 more than the '
      'least, %.1f). Planck\'s, from the sky\'s oldest light, is %.3f' % (shares[k], within[0], within[-1], chis[k],
                                                                         real.share))
  say('  set to agree at the nearest bin, the furthest, z = %.2f, is %.2f magnitudes fainter than matter alone would '
      'have it and %+.2f from matter and dark energy, with an error of %.2f'
      % (SUPERNOVAE[-1][0], fit(matter)[2][-1] - fit(matter)[2][0], fit(real)[2][-1] - fit(real)[2][0],
         SUPERNOVAE[-1][2]))
  say()


def carried(say, real, step):
  calc = MetricCalculator(real)
  say('3. light from where space flows away faster than light. a source whose light reaches us today reddened by z '
      'was, when it sent the light, at 1/(1 + z) of the distance the light has since crossed, and space there was '
      'flowing away from us at H times that distance')
  lo, hi = 0.1, 10.0
  speed = lambda z: real.hubble(real.when(z))*real.reach(real.when(z), real.age)/(1 + z)
  for _ in range(60):
    mid = (lo + hi)/2
    lo, hi = (mid, hi) if speed(mid) < C else (lo, mid)
  say('  the flow at the source was faster than light for every source redder than z = %.3f' % lo)
  say('  light sent towards us from each, followed by the engine from the distance the integral gives (step %g of the '
      'time since the Big Bang, and half that). it should end on us today:' % step)
  for z in (0.5, 1.0, 2.0, 5.0, 10.0):
    sent = real.when(z)
    start = real.reach(sent, real.age)/(1 + z)
    ends = []
    for size in (step, step/2):
      p, first, _, far = follow(calc, start, sent, -1, real.age, size)
      ends.append((p.pos[0], first/math.hypot(*p.q) - 1, far))
    far = ends[1][2]
    say('    z = %4.1f: sent at %6.3f billion years from %.3f billion light years, where space flowed away at %.3f c. '
        'its furthest from us: %.3f billion light years at %.3f billion years, where the flow is %.4f c. it ends '
        '%.1e of its starting distance from us (half the step: %.1e), reddened by %.6f'
        % (z, sent/GYR, start/GLY, real.hubble(sent)*start/C, far[0]/GLY, far[1]/GYR, real.hubble(far[1])*far[0]/C,
           ends[0][0]/start, ends[1][0]/start, ends[1][1]))
  say('  light sent towards us moves at u - c: outward while the flow is faster than light. the flow at any one '
      'distance slows as the universe ages, and space carries the light out more slowly than the place where the '
      'flow is c moves out, so that place overtakes the light and the light turns towards us')
  say()


def horizons(say, real, matter):
  say('4. the horizons, as distances today')
  for name, model in (('with dark energy', real), ('with matter alone', matter)):
    seen = model.reach(1e-9*model.age, model.age)
    say('  %s: light has come %.2f billion light years since the Big Bang; the flow today is c at %.2f billion light '
        'years' % (name, seen/GLY, C/model.hubble(model.age)/GLY))
  later = real.age*np.exp(np.linspace(0, math.log(400), 20001))
  rates = np.array([C/real.size(t) for t in later])
  ahead = float(np.sum((rates[1:] + rates[:-1])/2*np.diff(later)))
  say('  with dark energy, light sent today will reach us only from within %.2f billion light years (the integral '
      'taken to 400 times the age). sources further than that are already out of reach; we see them as they were. '
      'with matter alone there is no such limit' % (ahead/GLY))
  say('  in the far future the flow is steady, u = HL x, and that limit is where it is c: %.2f billion light years'
      % (C/real.hl/GLY))
  say()
  return ahead


def player(folder, say, real, step, every, ahead):
  calc = MetricCalculator(real)
  end = 2*real.age
  say('5. the run to watch: distance from us across, time upward, to %.1f billion years' % (end/GYR))
  made = []
  for k, z in enumerate((0.5, 1.0, 2.0, 5.0)):
    sent = real.when(z)
    start = real.reach(sent, real.age)/(1 + z)
    p, _, rows, far = follow(calc, start, sent, -1, real.age, step, every)
    note = ('light that reaches us today reddened by %g: sent at %.3f billion years from %.3f billion light years; '
            'furthest %.3f billion light years; it ends %.1e of its starting distance from us'
            % (z, sent/GYR, start/GLY, far[0]/GLY, p.pos[0]/start))
    say('    ' + note)
    made.append((write(folder, 'light_reddened_%g' % z, calc, rows, COLUMNS, [note]), SERIES[k], 'solid'))
    p, _, rows, _ = follow(calc, start, sent, 0, end, step, every)
    exact = start*real.size(end)/real.size(sent)
    note = ('the source of that light, moving with space: it is %.3f billion light years away today and %.3f at the '
            'end (the growth in the universe\'s size gives %.3f, ratio - 1 = %.1e)'
            % (start*(1 + z)/GLY, p.pos[0]/GLY, exact/GLY, p.pos[0]/exact - 1))
    say('    ' + note)
    made.append((write(folder, 'source_reddened_%g' % z, calc, rows, COLUMNS, [note]), SERIES[k], 'dashed'))
  for name, at, colour in (('light_sent_today_near', 0.5, GOLD), ('light_sent_today_far', 1.1, PINK)):
    p, _, rows, _ = follow(calc, at*ahead, real.age, -1, end, step, every, stop=lambda p: p.pos[0] <= 0)
    note = ('light sent towards us today from %.2f billion light years, %.1f of the furthest that can reach us: at '
            '%.1f billion years it is %.2f billion light years away' % (at*ahead/GLY, at, p.t/GYR, p.pos[0]/GLY))
    say('    ' + note)
    made.append((write(folder, name, calc, rows, COLUMNS, [note]), colour, 'solid'))
  name = 'universeLight'
  writeViewerFiles(folder, name, made, selection=(('pos_x', 't'),), styles=X_T, preferences=PREFS, entry={'width': 2})
  bg = Backgrounds()
  b = bg.add('the flow of an expanding universe',
             'Space in a universe of evenly spread matter and dark energy, seen from one place. It flows away from '
             'that place at u = H(t) x, the same in every direction, in flat space. H is large at first and settles '
             'to %.3e each second, dark energy\'s own rate. Today, %.2f billion years after the Big Bang, it is %.1f '
             'km/s for each megaparsec, and the flow is as fast as light %.1f billion light years away.'
             % (real.hl, real.age/GYR, real.h0*MPC/1e3, C/real.h0/GLY))
  times = [real.age*f for f in (0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0)]
  b.linear('the flow', calc, (0.0, 0.0), None, times)
  b.lines('where the flow is as fast as light', lambda t: [circle(C/real.hubble(t))], times)
  bg.write(os.path.join(folder, name + '.backgrounds.json'))
  for path, *_ in made:
    with open(path[:-4] + '.log', 'a') as log:
      log.write('%s %s.backgrounds.json\n' % (BACKGROUNDS_LINE, name))
  say()


def circle(radius, n=180):
  a = 2*math.pi*np.arange(n + 1)/n
  return radius*np.column_stack([np.cos(a), np.sin(a)])


def main():
  parser = argparse.ArgumentParser(description='light across the expanding universe')
  parser.add_argument('--step', type=float, default=2e-3, help='each step, as a share of the time since the Big Bang')
  parser.add_argument('--rows', type=int, default=10, help='steps between csv rows')
  args = parser.parse_args()
  folder = os.path.join(LOG_DIR, 'universeLight', 'universeLight_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = []
  def say(text=''):
    lines.append(text)
    print(text)
  real, matter = Universe(H0, OMEGA_L), Universe(H0, 0.0)
  say('integrator: the engine\'s midpoint rule on a flow with flat space and the flow\'s own time (engine/metric.py), '
      'each step %g of the time since the Big Bang, and each path again at half that; integrals by Gauss and '
      'Legendre\'s rule with 200 points' % args.step)
  say('the universe: H0 = %.1f km/s for each megaparsec, dark energy %.3f of the density today (Planck Collaboration '
      '2018), the rest matter, space flat. u = H(t) x, H(t) = HL coth(3 HL t/2), HL = %.4e /s'
      % (H0*MPC/1e3, OMEGA_L, real.hl))
  say()
  reddening(say, real, args.step)
  supernovae(say, real, matter)
  carried(say, real, args.step)
  ahead = horizons(say, real, matter)
  player(folder, say, real, args.step, args.rows, ahead)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)
  return folder


if __name__ == '__main__':
  main()
