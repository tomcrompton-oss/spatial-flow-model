"""a mass changing stream by crossClock, checked on the spot: its velocity in harmonic time, and its energy, before
and after, at places on the circle round each body and on the lines"""
import sys, math
import numpy as np
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5')
import streams_carrier as sc
import seam_unit_lapse as ul
from engine.flow import Particle
from engine.constants import C
D = sc.D
q = 1.0
cache = '/Users/tom/code/notes/review/scratch/chi'
table = ul.tables(q, cache)
pair = ul.bodies(q)

def check(carrier, x, vh, before, after):
  calc = sc.calculator(q, carrier, table)
  S = calc.spacetime
  p = Particle()
  p.pos = np.array(x, dtype=float)
  p.t = 0.0
  p.region = before
  gb = S.gradW(p.pos, 0.0, before)
  vb = vh/(1 + gb @ vh/C**2)                       #the velocity in the before region's time
  p.light = False
  p.q = S.momentum(p.pos, vb, 0.0, before)
  Hb = S.energy(p.pos, p.q, 0.0, False, before)
  calc.keep(p)
  calc.crossClock(p, before, after)
  Ha = S.energy(p.pos, p.q, p.t, False, after)
  va = S.velocity(p.pos, p.q, p.t, False, after)
  ga = S.gradW(p.pos, p.t, after)
  vh2 = va/(1 - ga @ va/C**2)                      #back to harmonic time
  return vh2 - vh, Ha - Hb, np.linalg.norm(ga - gb)

vh = np.array([3e6, 0.0])
print('mass at 3,000 km/s along +x; after - before: harmonic velocity (m/s), energy H (J/kg), and |grad W jump| (m/s)')
for carrier, centre, regions in (('circle left', pair[0].pos, None), ('circle right', pair[1].pos, None)):
  for deg in (170, 150, 130, 110, 90, 70, 50, 30, 10):
    a = math.radians(deg)
    x = centre + 0.3*D*np.array([math.cos(a), math.sin(a)])
    calc = sc.calculator(q, carrier, table)
    S = calc.spacetime
    inside = S.region(centre + 0.299*D*np.array([math.cos(a), math.sin(a)]), 0.0)
    outside = S.region(centre + 0.301*D*np.array([math.cos(a), math.sin(a)]), 0.0)
    dv, dH, jump = check(carrier, x, vh, outside, inside)
    print('  %-13s %3d deg  %-20s -> %-20s  dv (%+9.4f, %+9.4f)  dH %+11.2f  jump %10.0f'
          % (carrier, deg, sc.NAMES[outside], sc.NAMES[inside], dv[0], dv[1], dH, jump))
for carrier in ('line 45', 'line 20'):
  a = math.radians(int(carrier.split()[1]))
  for s in (-0.3, 0.1, 0.25, 0.4, 0.6):
    x = s*D*np.array([math.cos(a), math.sin(a)])
    calc = sc.calculator(q, carrier, table)
    S = calc.spacetime
    n = np.array([-math.sin(a), math.cos(a)])
    left, right = S.region(x + 1e-3*D*n, 0.0), S.region(x - 1e-3*D*n, 0.0)
    dv, dH, jump = check(carrier, x, vh, left, right)
    print('  %-13s at %+.2f D  %-20s -> %-20s  dv (%+9.4f, %+9.4f)  dH %+11.2f  jump %10.0f'
          % (carrier, s, sc.NAMES[left], sc.NAMES[right], dv[0], dv[1], dH, jump))
