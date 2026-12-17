"""
the seam swept from one body to the other, as a player: the flow round two bodies at rest, and its seam, for every
value of the constant between the two bodies' S. the seam pages now move the seam with web/seams.html, which gives
this study's table (below); the players are still published, in docs/runs/seamSweep. the seam is the curve where
S_0 - S_1 = a.
a runs from -L_0 (L_0: body 1's S at body 0) to +L_1 (body 0's S at body 1), and the player's clock is the constant
as a percentage of that range:

    0     no region for body 0: a tail alone, the half-line behind body 0
          a closed seam round body 0, with its tail
          an open seam between the bodies (the simulation's is the one through the point where g = 0)
          a closed seam round body 1, with its tail
  100     a tail alone, behind body 1

nothing moves: the bodies are at rest and each frame is a different, equally good, flow for the same two bodies. the
player's one path is the point where the seam crosses the line between the bodies

the flow is engine/two_centre.py's (exact for two bodies), in flat space: its direction from the body whose region the
point is in, and its speed the escape speed sqrt(2GM_0/r_0 + 2GM_1/r_1). the seam is found by bisection along rays out
of the body it is nearer to (studies/seam_smallest.py seamRadius), so nothing here depends on a step

the table (SWEEP_TABLE=1, in place of the players): for web/seams.html, the page whose sliders move the seam and
change the right body's mass. for each mass its slider can take, from 0.1 to 1 of the left body's in steps of 0.05,
the constant below which the seam is closed round the left body, the simulation's seam, and the constant above which
it is closed round the right body, each as a percentage of the constant's range. a seam is closed round a body while
the constant is below S_near - S_far far behind that body, found at 100 D and 1,000 D and the rest taken to go as
1/sqrt(distance), as studies/seam_smallest.py does. the exact flow, so no step

settings (environment variables, or KEY=value arguments):
  SWEEP_FRAMES   how many values of the constant (101)
  SWEEP_FOLDER   where the logs go (logs/seamSweep/seamSweep_<datetime>, or seamTable_<datetime> for the table)
  SWEEP_TABLE    1 for the table instead of the players (0)
run: python3 studies/seam_sweep.py     (a minute or two; then python3 scripts/publish_run.py logs/seamSweep/<run> seamSweep)
     python3 studies/seam_sweep.py SWEEP_TABLE=1     (a second or two)
"""
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.flow import Body
from engine.two_centre import TwoCentreField
from engine.backgrounds import Backgrounds, box, points, encode, percentile
from engine.logger import LOG_DIR
from engine.constants import MS, G
import seam_smallest as ss
from seam_players import writeCsv

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
FRAMES = int(os.environ.get('SWEEP_FRAMES', '101'))
D = ss.D
REACH = 8.0                   #the seam and its tail are drawn out to this many D
GRID = (1.7, 1.25, 41, 31)    #the flow's grid: half its width and height in D, and its points across and up
EVERY = 2                     #the flow is kept at every EVERY-th value of the constant (the viewer fills in between)
CLEAR = 0.045                 #no arrows closer to a body than this many D
PAIRS = {'equal': (1.0, 1.0, 'two equal bodies'),
         'tenToOne': (10.0, 1.0, 'a body of ten solar masses (left) and one of one solar mass (right)')}
SHARES = [round(0.1 + 0.05*k, 2) for k in range(19)]   #the table: the right body's mass over the left's, as web/seams.html's slider


class Side:
  """the two bodies seen from one of them: 'near' at x = -D/2 and the other at +D/2 (mirror: the picture turned round,
  so that the right body is the near one), with no constant on either S"""

  def __init__(self, near, far, mirror):
    self.near, self.far, self.mirror = near, far, mirror
    self.field = TwoCentreField([Body(MS*near, -D/2, 0.0), Body(MS*far, D/2, 0.0)])
    self.field.offsets = [0.0, 0.0]
    r = 1e-7*D
    #the far body's S at the near body, and the near body's S at the far one
    self.Lnear = self.field.action(np.array([-D/2, r]), 1) + 2*math.sqrt(G*MS*near*r)
    self.Lfar = self.field.action(np.array([D/2, r]), 0) + 2*math.sqrt(G*MS*far*r)
    #the point between the bodies where g = 0, and S_0 - S_1 there: the simulation's seam
    self.saddle = -D/2 + D/(1 + math.sqrt(far/near))
    self.engine = ss.difference(self.field, (self.saddle, 1e-9*D))

  def world(self, pts):
    pts = np.asarray(pts, dtype=float)
    return pts*np.array([-1.0, 1.0]) if self.mirror else pts

  def seam(self, a):
    """the seam S_near - S_far = a: its lines (the curve, and the tail of a closed one), and where it crosses the line
    between the bodies"""
    lines = []
    if a <= -self.Lnear*(1 - 1e-12):
      back, front = 0.0, 0.0                                      #no region at all: the tail runs from the body
    else:
      thetas = np.concatenate([np.linspace(1e-6, 0.9*math.pi, 73), math.pi - 0.1*math.pi*np.logspace(0, -4, 24)])
      rs = [ss.seamRadius(self.field, a, t) for t in thetas]
      upper = [(-D/2 + r*math.cos(t), r*math.sin(t)) for r, t in zip(rs, thetas) if r < REACH*D]
      if len(upper) > 1:
        lines.append(np.array([(x, -y) for x, y in upper[::-1]] + upper))
      back, front = rs[-1], rs[0]
    if back < REACH*D:
      lines.append(np.array([(-D/2 - back, 0.0), (-REACH*D, 0.0)]))  #the tail, behind the near body
    return [self.world(l) for l in lines], self.world([(-D/2 + front, 0.0)])[0], back

  def flow(self, a, pts):
    """the flow at pts (in this side's own picture): the near body's inside its region, the far body's outside"""
    out = np.full((len(pts), 2), np.nan)
    for k, pos in enumerate(pts):
      r0, r1 = math.hypot(pos[0] + D/2, pos[1]), math.hypot(pos[0] - D/2, pos[1])
      if min(r0, r1) < CLEAR*D:
        continue
      region = 0 if ss.difference(self.field, pos) < a else 1
      out[k] = math.sqrt(2*G*MS*(self.near/r0 + self.far/r1))*self.field.direction(pos, region)
    return out


def sweep(folder, name, left, right, words):
  direct, turned = Side(left, right, False), Side(right, left, True)
  lo, hi = -direct.Lnear, direct.Lfar                 #the constant's whole range, as S_left - S_right
  fEngine = (direct.engine - lo)/(hi - lo)
  grid = box(-GRID[0]*D, GRID[0]*D, -GRID[1]*D, GRID[1]*D, GRID[2], GRID[3])
  pts = points(grid)
  bodies = [(MS*left, -D/2), (MS*right, D/2)]
  g = np.zeros_like(pts)
  for m, x in bodies:
    d = pts - np.array([x, 0.0])
    r = np.hypot(d[:, 0], d[:, 1])
    g -= G*m*d/r[:, None]**3
  times, flowTimes, us, lines, marker, stages = [], [], [], [], [], []
  for k in range(FRAMES):
    f = k/(FRAMES - 1)
    a = lo + f*(hi - lo)
    if a <= direct.engine:                             #the seam is nearer the left body
      side, own = direct, a
    else:                                              #nearer the right: the same picture turned round
      side, own = turned, -a
    seam, cross, back = side.seam(own)
    times.append(100*f)
    if k % EVERY == 0 or k == FRAMES - 1:
      u = side.flow(own, side.world(pts))
      us.append(u*np.array([-1.0, 1.0]) if side.mirror else u)
      flowTimes.append(100*f)
    lines.append(seam)
    marker.append((100*f, cross[0], cross[1]))
    stages.append((f, 'left' if side is direct else 'right', back))
    print('%s %5.1f%%  %s' % (name, 100*f, 'closed, %.3g D behind' % (back/D) if back < math.inf else 'open'), flush=True)
  u = np.array(us)
  a_ = np.broadcast_to(g, u.shape)
  speeds = np.hypot(u[..., 0], u[..., 1])
  scale = {'u': percentile(speeds.ravel(), 90), 'a': percentile(np.hypot(g[:, 0], g[:, 1]), 90)}
  closes = [f for f, where, back in stages if back < math.inf]
  leftCloses = max([f for f, where, back in stages if where == 'left' and back < math.inf], default=0.0)
  rightCloses = min([f for f, where, back in stages if where == 'right' and back < math.inf], default=1.0)
  description = ('The potential flow round %s, %.0f km apart and at rest, for every position of the seam. The seam is'
                 ' where the two bodies\' S differ by a constant, and the clock is that constant as a percentage of its'
                 ' whole range. At 0 the left body has no region and the seam is a single line behind it. Up to about'
                 ' %.0f the seam is a closed curve round the left body, with a tail behind it. From there to about %.0f'
                 ' it is an open curve between the bodies; the simulation\'s own seam is at %.0f. Above that it is a'
                 ' closed curve round the right body, and at 100 a single line behind the right body. Nothing moves:'
                 ' each moment is a different flow for the same two bodies. Arrows show the flow u.'
                 % (words, D/1e3, 100*leftCloses, 100*rightCloses, 100*fEngine))
  bg = Backgrounds()
  b = bg.add('the seam swept from one body to the other', description)
  b.sizes['u'].append(speeds[np.isfinite(speeds)].ravel())
  b.sizes['a'].append(np.hypot(g[:, 0], g[:, 1]))
  b.layers.append({'type': 'field', 'label': 'the flow', 'grid': grid, 'components': ['u_x', 'u_y', 'a_x', 'a_y'],
                   'scale': scale, 'times': flowTimes, 'frame': None,
                   'data': encode(np.concatenate([u/scale['u'], a_/scale['a']], axis=-1), 1.0)})
  at = lambda t: lines[min(range(len(times)), key=lambda k: abs(times[k] - t))]
  b.lines('the seam, and the tail of a closed one', at, times)
  bg.write(os.path.join(folder, name + '.backgrounds.json'))
  made = [(writeCsv(folder, name + ', where the seam crosses the line between the bodies', ['t', 'pos_x', 'pos_y'], marker,
                    'the seam swept from one body to the other (%s): the point where the seam crosses the line between'
                    ' the bodies, against the constant between the two bodies\' S as a percentage of its range (in the'
                    ' time column)\nbackgrounds: %s.backgrounds.json' % (words, name),
                    bodies=lambda: [Body(m, x, 0.0) for m, x in bodies]), '#d64c7a', 'solid')]
  #the edge of the flow's grid, as a faint outline: the player fits its view to its paths
  w, h = GRID[0]*D, GRID[1]*D
  made.append((writeCsv(folder, name + ', the edge of the picture', ['pos_x', 'pos_y'],
                        [(-w, -h), (w, -h), (w, h), (-w, h), (-w, -h)], 'the edge of the grid the flow is drawn on',
                        bodies=lambda: [Body(m, x, 0.0) for m, x in bodies]), '#c8c8c2', 'dotted'))
  with open(made[-1][0][:-4] + '.log', 'a') as f:
    f.write('backgrounds: %s.backgrounds.json\n' % name)
  from two_body_escapes import writeViewerFiles
  writeViewerFiles(folder, name, made, preferences={'showFlow': True, 'showGravity': False, 'showSeam': True, 'unit': 4,
                                                    'replaySpeed': '0.5', 'replayLoop': True, 'showMarkers': True,
                                                    'showPathLegend': False})
  return ('%s: the constant runs from %.6e to %.6e m^2/s (S_left - S_right); the simulation\'s seam is at %.1f%% of the'
          ' range; the seam is closed round the left body up to %.0f%% and round the right body from %.0f%% (to the'
          ' nearest frame of %d)' % (words, lo, hi, 100*fEngine, 100*leftCloses, 100*rightCloses, FRAMES))


def closing(side):
  """S_near - S_far far behind the near body: the seam is a closed curve round the near body for any constant below it.
  from 100 D and 1,000 D, the rest going as 1/sqrt(distance), as studies/seam_smallest.py limits"""
  far = [ss.difference(side.field, (-R*D, 1e-6*R*D)) for R in (100.0, 1000.0)]
  return far[1] + (far[1] - far[0])/(math.sqrt(10) - 1)


def table(folder):
  """the table web/seams.html uses: for each mass of the right body, where the seam closes round each body and where
  the simulation's seam is, as percentages of the constant's range"""
  lines = ['Where the seam closes, for web/seams.html: the left body has mass 1 and the right body the share of it given.'
           ' The constant is S_left - S_right, as a percentage of its range from -L (no region for the left body) to +L'
           ' (none for the right), with L the integral of the escape speed along the line between the bodies. Below'
           ' the first column the seam is a closed curve round the left body, and above the last it is one round the'
           ' right body. The middle column is the simulation\'s seam, through the point where the two pulls cancel. The'
           ' exact flow (engine/two_centre.py); the limits far behind each body from 100 D and 1,000 D, the rest going'
           ' as 1/sqrt(distance).', '',
           '  right body\'s mass   left closes below   the simulation\'s seam   right closes above      L (m^2/s)']
  for share in SHARES:
    direct, turned = Side(1.0, share, False), Side(share, 1.0, True)
    lo, hi = -direct.Lnear, direct.Lfar
    pct = lambda a: 100*(a - lo)/(hi - lo)
    lines.append('  %17.2f   %17.4f   %21.4f   %18.4f   %.6e' % (share, pct(closing(direct)), pct(direct.engine),
                                                               pct(-closing(turned)), direct.Lnear))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('\n'.join(lines))
  print('written to', folder)


def main():
  if os.environ.get('SWEEP_TABLE', '0') == '1':
    folder = os.environ.get('SWEEP_FOLDER') or os.path.join(LOG_DIR, 'seamSweep', 'seamTable_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
    os.makedirs(folder, exist_ok=True)
    table(folder)
    return
  folder = os.environ.get('SWEEP_FOLDER') or os.path.join(LOG_DIR, 'seamSweep', 'seamSweep_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  summary = ['The seam swept from one body to the other: %d values of the constant, the flow at every %d-th of them on a grid of %d by %d points'
             ' %.1f by %.1f D. The seam is found by bisection on the exact flow (engine/two_centre.py); there is no step'
             ' and no integrator.' % (FRAMES, EVERY, GRID[2], GRID[3], 2*GRID[0], 2*GRID[1])]
  for name, (left, right, words) in PAIRS.items():
    summary.append(sweep(folder, name, left, right, words))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(summary) + '\n')
  print('\n'.join(summary))
  print('written to', folder)


if __name__ == '__main__':
  main()
