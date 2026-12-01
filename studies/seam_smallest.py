"""
how small a region a seam can put round a body

the potential flow's seam between two bodies at rest is a curve where the bodies' S differ by a constant,
S_0 = S_1 + a (engine/two_centre.py; studies/seam_rules.py moves it a little). here a is taken over its whole range,
for the seam drawn round body 0 (at x = -D/2; body 1 at +D/2), with body 0 as heavy as body 1, 10 times as heavy, and
a tenth as heavy

  range     S_0 - S_1 is least at body 0, where it is -L (L = S_1 at body 0), and greatest at body 1. on the axis
            behind body 0 it rises from -L to a limit far away, found here at 100 D and 1,000 D and extrapolated in
            1/sqrt(distance). below that limit the seam is a closed curve round body 0; above it, the seam runs off
            to infinity and body 0's region is unbounded
  shape     the closed seam for a = -L + e L, by bisection along 181 rays out of body 0: where it crosses the axis
            in front (towards body 1) and behind, its width, and the area inside. close to body 0, S_0 is
            2 sqrt(2 G M_0 r) and S_1 is L - 2 sqrt(G M_0 (r + x)) (the paths out of body 1 pass body 0 on
            parabolas), so the seam is r = (e L)^2 / (4 G M_0 (sqrt 2 + sqrt(1 + cos theta))^2): four times as far
            behind as in front, and its area goes as e^4. the area found is set against that
  tail      outside a closed seam the flow is body 1's everywhere, and body 1's paths pass body 0 on both sides and
            meet on the axis behind it: the flow's part across the axis changes sign there. that is a second seam,
            a half-line from the back of the closed seam to infinity (engine/two_centre.py: the tail). its jump is
            printed. paths are sent across it, 1.5 D from the middle, against general relativity from the same start
            (as studies/seam_crossing.py: space curved, light and a particle at 3,000 km/s): with the crossing rule,
            with the momentum simply kept across the tail, and the same path with the engine's own seam, where
            there is no tail. midpoint rule, 2 ms a step for light (600 km), and at half that. the last four
            paths cross no seam with a jump: they pass body 0 while it sits in body 1's flow, to see what that
            alone does (the 10 degree path stops 0.5 D past the tail, before it reaches body 0)
  light     light sent across the closed seam, in front of body 0 and at right angles to the axis (so it never
            crosses the tail), with space curved, against general relativity's first post-Newtonian metric from the
            same start (as studies/seam_crossing.py). the same ray is run with the engine's own seam, which it does
            not cross, to tell the seam's effect from that of passing close to the body. each is run at the step
            and at half the step

  why       why the last of those paths do worse with a closed seam. general relativity's first post-Newtonian metric
            for bodies at rest, written exactly in the flow's time T = t + S/c^2 (engine/carried.py FreeFallPN's
            form), has the flow (1 - 2U) u, the lapse 1 - 3 U^2 and the space (1 + 2U) delta - (1 - 2U) u u / c^2,
            with u the eikonal flow and U = Phi/c^2. the model of Part 2 has the lapse 1 and the flow
            sqrt(1 - U) u instead. the two differ by 3/2 U u in the flow, which is a change of the time's zero
            from place to place only if it has no curl - only where the flow runs along the pull, grad U. the
            paths along the axis's direction are run in both, for both seams, and with the masses a quarter as
            large (the flow half as fast): the exact form should match GR with either seam, and the model's
            difference should fall by 8

settings (environment): SEAM_RATIOS, body 0's mass over body 1's, comma separated (default 1,10,0.1); SEAM_SIZES, the
front crossings tried for light, in units of D (default 0.1,0.03,0.01,0.003,0.001); SEAM_WORKERS (default 6); SEAM_LIGHT=0 leaves the light runs out

run: python3 studies/seam_smallest.py     (a few minutes; prints, and writes
     logs/modelChecks/seamSmallest_<datetime>/summary.log)
"""
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
from engine.flow import Body, Particle, SpecialFlowCalculator
from engine.metric import MetricCalculator, FlowSpacetime, PostNewtonian, potential
from engine.two_centre import TwoCentreField
from engine.logger import LOG_DIR
from engine.constants import MS, C, G

D = 2e8                    #m between the bodies, as studies/seam_crossing.py
RATIOS = [float(s) for s in os.environ.get('SEAM_RATIOS', '1,10,0.1').split(',')]
SIZES = [float(s) for s in os.environ.get('SEAM_SIZES', '0.1,0.03,0.01,0.003,0.001').split(',')]
WORKERS = int(os.environ.get('SEAM_WORKERS', '6'))
LIGHT = os.environ.get('SEAM_LIGHT', '1') != '0'
FRACTIONS = (0.4, 0.3, 0.2, 0.1, 0.05, 0.02, 0.01)     #e: the constant is -L + e L


def bodies(q):
  return [Body(MS*q, -D/2, 0.0), Body(MS, D/2, 0.0)]


def bare(q):
  """the two bodies' S with no constant on either"""
  field = TwoCentreField(bodies(q))
  field.offsets = [0.0, 0.0]
  return field


def bodyValue(field, q):
  """L, body 1's S at body 0: from a point a little way off to the side, where S_1 = L - 2 sqrt(G M_0 r)"""
  r = 1e-7*D
  return field.action(np.array([-D/2, r]), 1) + 2*math.sqrt(G*MS*q*r)


def difference(field, pos):
  pos = np.array(pos, dtype=float)
  return field.action(pos, 0) - field.action(pos, 1)


def seamRadius(field, a, theta):
  """how far from body 0 the seam S_0 - S_1 = a is, along the ray at theta from the direction of body 1"""
  at = lambda r: (-D/2 + r*math.cos(theta), max(r*math.sin(theta), 1e-9*r))
  lo, hi = 1e-7*D, 2e-7*D
  while difference(field, at(hi)) < a:
    lo, hi = hi, hi*2
    if hi > 1e4*D:
      return math.inf
  for _ in range(50):
    mid = math.sqrt(lo*hi)
    if difference(field, at(mid)) < a:
      lo = mid
    else:
      hi = mid
  return math.sqrt(lo*hi)


def geometry(job):
  q, e = job
  field = bare(q)
  L = bodyValue(field, q)
  a = -L + e*L
  thetas = np.linspace(0.0, math.pi, 181)
  r = np.array([seamRadius(field, a, min(max(t, 1e-6), math.pi - 1e-6)) for t in thetas])
  area = 2*np.trapz(r*r/2, thetas)
  GM0 = G*MS*q
  nearR = (e*L)**2/(4*GM0*(math.sqrt(2) + np.sqrt(1 + np.cos(thetas)))**2)
  nearArea = 2*np.trapz(nearR*nearR/2, thetas)
  width = 2*float(np.max(r*np.sin(thetas)))
  return job, (r[0], r[-1], width, area, nearArea)


def limits(q):
  """L, S_0 - S_1 at body 1, and its limit far behind body 0 (from 100 D and 1,000 D, the rest going as 1/sqrt R)"""
  field = bare(q)
  L = bodyValue(field, q)
  top = field.action(np.array([D/2, 1e-7*D]), 0)
  far = [difference(field, (-R*D, 1e-6*R*D)) for R in (100.0, 1000.0)]
  limit = far[1] + (far[1] - far[0])/(math.sqrt(10) - 1)
  engine = TwoCentreField(bodies(q)).offsets[1]
  jumps = []
  for x in (-0.6, -1.0, -5.0):
    up = field.direction(np.array([x*D, 1e-6*D]), 1)
    down = field.direction(np.array([x*D, -1e-6*D]), 1)
    jumps.append((x, up[1] - down[1]))
  return q, (L, top, far, limit, engine, jumps)


def light(job):
  """light across the axis in front of body 0, at half the seam's front distance from it, from below to above"""
  q, front, seam, halve = job
  field = bare(q)
  if seam == 'GR':
    calc = MetricCalculator(PostNewtonian(bodies(q)))
  else:
    flow = SpecialFlowCalculator(bodies(q), 2)
    f = flow.rayField()
    if seam == 'closed':
      f.offsets = [0.0, difference(field, (-D/2 + front*D, 1e-9*D))]
    calc = MetricCalculator(FlowSpacetime(flow, transverse='flow'))
  reach = 60*front*D
  dt = front*D/(40*C)/halve
  p = Particle()
  p.pos = np.array([-D/2 + front*D/2, -reach])
  calc.initLight(p, np.array([0.0, 1.0]))
  pts, crossings = [p.pos.copy()], 0
  before = calc.sideOf(p)
  while p.pos[1] < reach and len(pts) < 400000:
    calc.move(p, dt)
    pts.append(p.pos.copy())
    if getattr(p, 'region', None) is not None and p.region != before:
      crossings += 1
      before = p.region
  return job, (np.array(pts), crossings)


TAIL = {1.0: 0.3, 10.0: 0.4, 0.1: 0.05}     #e of the closed seam the tail is tried with, by body 0's mass
TAIL_PATHS = [   #(label, start in D, direction, speed or None for light)
  ('light straight across the tail', (-1.5, -2.5), (0, 1), None),
  ('light at 45 degrees across it', (-3.0, -1.5), (1, 1), None),
  ('light at 10 degrees across it', (-3.5, -0.3527), (0.9848, 0.1736), None),
  ('a particle at 3,000 km/s straight across', (-1.5, -2.5), (0, 1), 3e6),
  #past body 0 while it is in body 1's flow, crossing no seam with a jump:
  ('light along the axis\'s direction, 0.2 D above it', (-3.0, 0.2), (1, 0), None),
  ('light along it, 0.5 D above', (-3.0, 0.5), (1, 0), None),
  ('light along it, 1 D above', (-3.0, 1.0), (1, 0), None),
  ('light across the axis, 0.2 D in front of body 0', (-0.3, -2.5), (0, 1), None),
]


class KeepMomentum(MetricCalculator):
  """no rule at a seam: the momentum is kept as it is, and only the flow changes"""

  def crossSeam(self, p, before):
    after = self.region(p.pos, p.t)
    if after != before:
      p.region = after
      self.keep(p)


def tailRun(job):
  q, which, k, halve = job
  _, start, direction, speed = TAIL_PATHS[k]
  if which == 'GR':
    S = PostNewtonian(bodies(q))
    calc = MetricCalculator(S)
  else:
    flow = SpecialFlowCalculator(bodies(q), 2)
    f = flow.rayField()
    if which != 'engine':
      field = bare(q)
      f.offsets = [0.0, -(1 - TAIL[q])*bodyValue(field, q)]
    S = FlowSpacetime(flow, transverse='flow')
    calc = (KeepMomentum if which == 'kept' else MetricCalculator)(S)
  p = Particle()
  p.pos = np.array(start, dtype=float)*D
  n = np.array(direction, dtype=float)/np.linalg.norm(direction)
  if speed is None:
    calc.initLight(p, n)
    dt = 2e-3/halve
  else:
    v = speed*n
    if which != 'GR':
      u = S.flow(p.pos, 0.0, S.region(p.pos, 0.0))
      v = v/(1 - (u @ v)/C**2)
    calc.initPV(p, v)
    dt = 2e-3*C/speed/halve
  pts, turns = [p.pos.copy()], []
  before = calc.sideOf(p)
  while np.linalg.norm(p.pos) < 4.0*D and len(pts) < 400000 and not (k == 2 and p.pos[0] > -1.0*D):
    old = p.v/np.linalg.norm(p.v)
    calc.move(p, dt)
    pts.append(p.pos.copy())
    if getattr(p, 'region', None) is not None and p.region != before:
      new = p.v/np.linalg.norm(p.v)
      turns.append(math.acos(max(-1.0, min(1.0, old @ new))))
      before = p.region
  return job, (np.array(pts), turns)


class Resliced(FlowSpacetime):
  """general relativity's first post-Newtonian metric for bodies at rest, written exactly in the flow's time"""

  def lapseOffset(self, x, t):
    U = potential(self.bodies, x, t)/C**2
    return math.sqrt(1 - 6*U*U) - 1

  def flow(self, x, t, region=None):
    U = potential(self.bodies, x, t)/C**2
    return self.calc.flow(x, region, t)*(1 - 2*U)/(1 + 4*U*U)

  def space(self, x, t, region=None):
    U = potential(self.bodies, x, t)/C**2
    u = self.calc.flow(x, self.calc.region(x, t) if region is None else region, t)
    return 2*U*np.eye(2) - (1 - 2*U)*np.outer(u, u)/C**2


WHY = [(1.0, 1.0, 0.2), (1.0, 1.0, 0.5), (1.0, 0.25, 0.2), (10.0, 1.0, 0.2)]   #(body 0's mass ratio, masses' scale, y / D)


def whyRun(job):
  q, scale, y, seam, form, halve = job
  pair = [Body(MS*q*scale, -D/2, 0.0), Body(MS*scale, D/2, 0.0)]
  if form == 'GR':
    calc = MetricCalculator(PostNewtonian(pair))
  else:
    flow = SpecialFlowCalculator(pair, 2)
    f = flow.rayField()
    if seam == 'closed':
      r = 1e-7*D
      L = f.sources[1].solve(np.array([-D/2, r]))[1] + 2*math.sqrt(f.GM[0]*r)
      f.offsets = [0.0, -(1 - TAIL[q])*L]
    calc = MetricCalculator((Resliced if form == 'exact' else FlowSpacetime)(flow, transverse='flow'))
  p = Particle()
  p.pos = np.array([-3.0, y])*D
  calc.initLight(p, np.array([1.0, 0.0]))
  pts = [p.pos.copy()]
  while np.linalg.norm(p.pos) < 4.0*D:
    calc.move(p, 2e-3/halve)
    pts.append(p.pos.copy())
  return job, np.array(pts)


def furthest(model, gr):
  """the largest distance from the model's points to general relativity's path"""
  worst = 0.0
  for x in model[::3]:
    k = int(np.argmin(np.sum((gr - x)**2, axis=1)))
    if k == 0 or k == len(gr) - 1:
      continue
    seg = gr[k + 1] - gr[k - 1]
    t = np.clip((x - gr[k - 1]) @ seg/(seg @ seg), 0, 1)
    worst = max(worst, float(np.linalg.norm(x - (gr[k - 1] + t*seg))))
  return worst


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'seamSmallest_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['the seam round body 0 (at -D/2; body 1 at +D/2, D = %g m), S_0 = S_1 + a, over the whole range of a' % D,
           'lengths in units of D, areas in D^2; L is S_1 at body 0']
  with Pool(WORKERS) as pool:
    found = dict(pool.map(limits, RATIOS))
    shapes = dict(pool.map(geometry, [(q, e) for q in RATIOS for e in FRACTIONS]))
    for q in RATIOS:
      L, top, far, limit, engine, jumps = found[q]
      lines += ['', 'body 0 is %g times body 1' % q,
                '  S_0 - S_1 runs from -L at body 0 to %+.4f L at body 1; the engine\'s seam is at %+.4f L' % (top/L, engine/L),
                '  far behind body 0 it is %+.4f L at 100 D and %+.4f L at 1,000 D: limit %+.4f L' % (far[0]/L, far[1]/L, limit/L),
                '  so the seam is a closed curve round body 0 for a between -L and %+.3f L, that is e from 0 to %.3f' % (limit/L, 1 + limit/L),
                '  the tail: body 1\'s flow across the axis behind body 0, above less below (as a unit direction): '
                + ', '.join('%.3f at %g D' % (j, x) for x, j in jumps),
                '  %8s %12s %12s %12s %14s %16s' % ('e', 'in front', 'behind', 'width', 'area', 'area / e^4 law')]
      for e in FRACTIONS:
        front, back, width, area, near = shapes[(q, e)]
        lines.append('  %8.3f %12.3e %12.3e %12.3e %14.4e %16.3f' % (e, front/D, back/D, width/D, area/D**2, area/near))
    print('\n'.join(lines), flush=True)
    lines += ['', 'light across a closed seam, passing body 0 at half the seam\'s front distance, against GR\'s path:',
              'the furthest it gets from GR over 60 front distances either side; midpoint rule, step = front/(40 c),',
              'and at half that step; the same ray with the engine\'s seam (which it does not cross) beside it']
    tails = dict(pool.map(tailRun, [(q, which, k, h) for q in RATIOS for which in ('GR', 'rule', 'kept', 'engine')
                                    for k in range(len(TAIL_PATHS)) for h in (1, 2)], chunksize=1))
    lines += ['', 'paths across the tail of a closed seam, against GR: the furthest from GR\'s path in m (and at half the',
              'step), and the largest turn at a crossing, in rad']
    for q in RATIOS:
      lines += ['', 'body 0 is %g times body 1, the closed seam at e = %g' % (q, TAIL[q])]
      for k, (label, _, _, _) in enumerate(TAIL_PATHS):
        lines.append('  ' + label)
        for which, name in (('rule', 'with the rule'), ('kept', 'momentum kept'), ('engine', 'engine\'s seam')):
          d1 = furthest(tails[(q, which, k, 1)][0], tails[(q, 'GR', k, 1)][0])
          d2 = furthest(tails[(q, which, k, 2)][0], tails[(q, 'GR', k, 2)][0])
          turns = tails[(q, which, k, 1)][1]
          lines.append('    %-15s %10.3e (%10.3e)   crossings %d, largest turn %.1e' % (name, d1, d2, len(turns), max(turns) if turns else 0.0))
    print('\n'.join(lines[lines.index('paths across the tail of a closed seam, against GR: the furthest from GR\'s path in m (and at half the') - 1:]), flush=True)
    forms = [('closed', 'model'), ('closed', 'exact'), ('engine', 'model'), ('engine', 'exact')]
    why = dict(pool.map(whyRun, [(q, sc, y, seam, form, h) for q, sc, y in WHY
                                 for seam, form in [('-', 'GR')] + forms for h in (1, 2)], chunksize=1))
    lines += ['', 'why: light along the axis\'s direction, the model and GR written exactly in the flow\'s time, against GR:',
              'the furthest from GR\'s path in m (and at half the step)']
    for q, sc, y in WHY:
      lines.append('  body 0 is %g times body 1, the masses times %g, the path %.1f D from the axis' % (q, sc, y))
      for seam, form in forms:
        d = [furthest(why[(q, sc, y, seam, form, h)], why[(q, sc, y, '-', 'GR', h)]) for h in (1, 2)]
        lines.append('    %-14s %-6s %10.3e (%10.3e)' % ('closed seam' if seam == 'closed' else 'engine\'s seam', form, d[0], d[1]))
    print('\n'.join(lines[lines.index('why: light along the axis\'s direction, the model and GR written exactly in the flow\'s time, against GR:') - 1:]), flush=True)
    jobs = [(q, s, seam, h) for q in RATIOS for s in (SIZES if LIGHT else []) for seam in ('GR', 'closed', 'engine') for h in (1, 2)]
    out = dict(pool.map(light, jobs, chunksize=1))
  for q in RATIOS:
    lines += ['', 'body 0 is %g times body 1' % q,
              '  %9s %10s %9s | %22s | %22s' % ('front / D', 'front, km', 'u/c there', 'closed seam: m (half step)', 'engine\'s seam: m (half step)')]
    for s in (SIZES if LIGHT else []):
      row = []
      for seam in ('closed', 'engine'):
        d1 = furthest(out[(q, s, seam, 1)][0], out[(q, s, 'GR', 1)][0])
        d2 = furthest(out[(q, s, seam, 2)][0], out[(q, s, 'GR', 2)][0])
        row.append('%10.3e (%10.3e) x%d' % (d1, d2, out[(q, s, seam, 1)][1]))
      speed = math.sqrt(2*G*MS*q/(s*D/2) + 2*G*MS/D)/C
      lines.append('  %9g %10.0f %9.4f | %s | %s' % (s, s*D/1e3, speed, row[0], row[1]))
  lines.append('(x2, x0: how many times the ray crossed a seam)')
  print('\n'.join(lines[lines.index('light across a closed seam, passing body 0 at half the seam\'s front distance, against GR\'s path:') - 1:]), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
