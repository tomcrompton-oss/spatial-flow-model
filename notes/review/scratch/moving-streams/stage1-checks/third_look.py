"""the check with no grid at three steps: is what is left after extrapolating the step's next order?"""
import os, sys
import numpy as np
os.environ['STREAMS_FORM'] = 'exact'
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import streams_carrier as sc
here = os.path.dirname(os.path.abspath(__file__))

def load(name):
  z = np.load(os.path.join(here, name + '.npz'))
  return z['pts'], z['times']

def look(title, runs, refs):
  print(title)
  for rname, ref in refs:
    a, b, c = [sc.across(r[0][::k], ref[0]) for r, k in zip(runs, (1, 2, 4))]
    n = min(len(a), len(b), len(c))
    a, b, c = a[:n], b[:n], c[:n]
    r1, r1h = (4*b - a)/3, (4*c - b)/3
    big = lambda v: float(np.nanmax(abs(v)))
    print('  ref %-10s furthest across  %8.3f %8.3f %8.3f   extrapolated (h, h/2) %7.3f   (h/2, h/4) %7.3f   ratio %5.2f'
          '   twice extrapolated: as h^3 %7.3f, as h^4 %7.3f'
          % (rname, big(a), big(b), big(c), big(r1), big(r1h), big(r1)/big(r1h), big((8*r1h - r1)/7), big((16*r1h - r1)/15)))
    late = [sc.later(r, ref)*1e9 for r in runs]
    print('                later (ns) %+9.3f %+9.3f %+9.3f   extrapolated (h, h/2) %+8.3f   (h/2, h/4) %+8.3f'
          % (late[0], late[1], late[2], (4*late[1] - late[0])/3, (4*late[2] - late[1])/3))

look('ten to one, line 20, light path 0 (steps 2, 1, 0.5 ms)',
     [load('third_q10_line_20_light0_%g' % dt) for dt in (0.002, 0.001, 0.0005)],
     [('RK4 0.5 ms', load('third_q10_GR4_light0_0.0005')), ('RK4 0.25 ms', load('third_q10_GR4_light0_0.00025'))])
look('two equal bodies, circle right swapped, light path 0 (steps 2, 1, 0.5 ms)',
     [load('third_q1_circle_right_swapped_light0_%g' % dt) for dt in (0.002, 0.001, 0.0005)],
     [('RK4 0.5 ms', load('third_q1_GR4_light0_0.0005'))])
look('two equal bodies, circle left, mass path 1 (steps 0.05, 0.025, 0.0125 s)',
     [load('third_q1_circle_left_mass1_%g' % dt) for dt in (0.05, 0.025, 0.0125)],
     [('RK4 0.05 s', load('GR4_0.05')), ('RK4 0.025 s', load('GR4_0.025'))])
