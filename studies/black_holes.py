"""
the Black Holes page (docs/part1/black-holes.md): an observer falling into a black hole, and a probe that goes close
to one and comes back, each sending light back out to an observer who stays put, checked against exact general
relativity

the hole is 4.30 million solar masses, Sagittarius A* at the centre of our galaxy as the GRAVITY collaboration
measured it (2022; Schwarzschild radius rs = 1.270e10 m, rs/c = 42.36 s). the observer who stays put holds still
against the flow at START = 17 rs (their clock runs at sqrt(1 - rs/r) = 0.970 of the flow's time; one further out sees
the same gaps between arrivals, since the flow is steady, a constant time later)

  fall     falling from rest at infinity (moving with the flow, w = 0), passing the observer at t = 0 and falling
           through the horizon to the centre (stopped at 0.05 rs), sending light straight out at a steady rate by its
           own clock, every SIGNAL_EVERY = 75 s: 26 signals, the last 1.1 s before it crosses the horizon
           (the mass, START and the interval chosen together for that). x against t: a spacetime diagram, with the
           hole and its horizon drawn by the viewer as lines
  flashes  the same fall in space (x, y): at 3, 1.5, 1 and 0.6 rs it sends light out in 12 directions, followed for
           0.4 rs/c, over the flow - the light's circle is carried in with the space, and from the horizon in all of it
           goes inward
  probe    the astronaut of the write-up's Part 2: falls the same way from START to 1.041 rs (where space flows in at
           U_HOVER = 0.98c), holds still there against the flow (w = 0.98c outward, clock at 0.199), then climbs back
           out ballistically at the escape speed (0.98c added relativistically to the 0.98c of the flow: w = 0.9998c),
           which by its clock takes as long as the fall. the stay is HOLD_SIGNALS of the PROBE_SIGNALS intervals the
           fall takes by its clock, so that it lasts about as long in the flow's time as the fall (the climb takes
           longer in the flow's time, and nothing can change that: it is set by where the probe holds still). a light
           signal straight out at each interval of its own clock, so that one is sent as it arrives at 1.041 rs and one
           as it launches; its player shows its clock, and its path coloured by its clock's rate

each emission is compared with exact general relativity (in Gullstrand-Painleve time, the flow's time): where and
when it was sent, and when it reaches START

writes logs/blackHoles/blackHoles_<datetime>/: a csv and log for each path, a viewer file per example
(blackHoles_<example>.full.json), and summary.log; each has the steady flow as its backgrounds file. the fall also
writes the observer's path (held at START, and drawn as keeping the flow's time, though its clock really runs at
0.970 of it), and its player shows the traveller's and the observer's clocks, in rs, with its legend and key closed; the
light's csvs have no pt column, since light keeps no time, so it has no clocks

settings: SIGNAL_EVERY=<seconds> sets the falling traveller's signal interval (75 by default; the White Holes study
uses the same, so that the two falls' signals match)

run: python3 studies/black_holes.py      (then: python3 scripts/publish_run.py logs/blackHoles/blackHoles_<datetime>)
"""
import json
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
from engine.flow import Body, SpecialFlowCalculator, Particle
from engine.logger import LOG_DIR
from engine.constants import *
from engine.exact import schwarzschildRadius, fallTime
from part1_examples import write
from two_body_escapes import writeViewerFiles

MASS = 4.30e6*MS         #Sagittarius A*: GRAVITY Collaboration, A&A 657, L12 (2022)
RS = schwarzschildRadius(MASS)
GM = G*MASS
START = 17*RS
CENTRE = 0.05*RS         #where a path into the hole is stopped
STEP = 1e-3              #each step moves about this fraction of the distance to the hole
EVERY = 20               #steps between csv rows
U_HOVER = 0.98           #how fast space flows in where the probe holds still, in c
HOVER = RS/U_HOVER**2    #where it does: 1.041 rs
PROBE_SIGNALS = 10       #the probe's signals on the way down, and again on the way up, by its own clock: the last of the
                         #descent as it arrives
HOLD_SIGNALS = 2         #its stay, in those intervals of its own clock: 2 of 10 make the stay last about as long in the
                         #flow's time as the descent (its clock runs at 0.199 there), and the last is sent as it launches
COLOURS = {'object': '#2a78d6', 'ray': '#eb6834', 'inside': '#8a5cd8', 'observer': '#52514e',
           'probeRay': '#8c8b85'}   #the probe's signals in grey, apart from its path's clock colours (red through yellow to green)
CALC = SpecialFlowCalculator([Body(MASS)], 2)
X_T = lambda colour, style='solid': {'pos_x / t': [colour, style, colour]}
COLUMNS = ['t', 'pt', 'pos_x', 'pos_y', 'v_x', 'v_y']
RAY_COLUMNS = ['t', 'pos_x', 'pos_y', 'v_x', 'v_y']   #light keeps no time of its own, so its csvs have no pt: no clock
BACKGROUND = ('the flow into the hole', 'Space flowing in towards a black hole of 4.30 million solar masses at the'
              ' escape speed, u = sqrt(2GM/r), reaching the speed of light at the Schwarzschild radius (1.270e10 m)'
              ' and faster inside it; g is the acceleration of space falling with it, GM/r^2, inward.')
SIGNAL_EVERY = float(os.environ.get('SIGNAL_EVERY', 75))   #the falling traveller's signals, by its own clock (s)


# --- exact general relativity, in Gullstrand-Painleve time (the flow's) ------------------------------------------

def fallR(tau, r0=START):
  """where a fall from rest at infinity, at r0 at time 0, is after proper time tau"""
  return (r0**1.5 - 1.5*math.sqrt(2*GM)*tau)**(2/3)

def climbR(tau, r0=HOVER):
  """where the ballistic climb at the escape speed from r0 is after proper time tau (the fall reversed)"""
  return (r0**1.5 + 1.5*math.sqrt(2*GM)*tau)**(2/3)

def gpLessSchwarzschild(r):
  """Gullstrand-Painleve less Schwarzschild time at r (outside the horizon)"""
  s = math.sqrt(r/RS)
  return RS/C*(2*s + math.log((s - 1)/(s + 1)))

def lightTime(r0, r1):
  """light straight out from r0 to r1, dr/dt = c(1 - sqrt(rs/r)): (2 rs/c)[s^2/2 + s + ln|s - 1|], s = sqrt(r/rs).
  inside the horizon it goes inward, so r1 < r0 there"""
  F = lambda r: (lambda s: s*s/2 + s + math.log(abs(s - 1)))(math.sqrt(r/RS))
  return 2*RS/C*(F(r1) - F(r0))


# --- the simulation ------------------------------------------------------------------------------------------------

def row(p):
  return (p.t, p.pt, *p.pos, *p.v)

def rayRow(p):
  return (p.t, *p.pos, *p.v)

def dtAt(p):
  return STEP*np.linalg.norm(p.pos)/C

def ray(folder, n, t, pos, w, duration=None):
  """light from pos at time t moving at w relative to space: straight out until START (or the centre), or for
  duration; returns (csv path, time it ends, r it ends at)"""
  p = Particle()
  p.pos, p.t = pos.copy(), t
  CALC.initPW(p, w)
  rows, steps, end = [rayRow(p)], 0, None if duration is None else t + duration
  while True:
    r = np.linalg.norm(p.pos)
    if (end is None and r >= START) or r < CENTRE or (end is not None and p.t >= end - 1e-9):
      break
    dt = dtAt(p) if end is None else min(dtAt(p), end - p.t)
    if end is None and r < START and np.linalg.norm(p.pos + p.v*dt) > START:   #land on START
      dt = (START - r)/max(np.dot(p.v, p.pos)/r, 1e-30)
    CALC.move(p, dt)
    steps += 1
    if steps % EVERY == 0:
      rows.append(rayRow(p))
  if rows[-1][0] != p.t:
    rows.append(rayRow(p))
  r = np.linalg.norm(p.pos)
  return rows, p.t, r


def falling(p, until, emitAt, onEmit, rows):
  """move p (falling or climbing) until until(p), landing exactly on each proper time in emitAt for onEmit(p)"""
  pending = sorted(emitAt)
  steps = 0
  while not until(p):
    dt = dtAt(p)
    if pending:
      rate = math.sqrt(max(1 - (p.w @ p.w)/C**2, 1e-30))
      dt = min(dt, (pending[0] - p.pt)/rate)
    if dt > 0:
      CALC.move(p, dt)
      steps += 1
      if steps % EVERY == 0:
        rows.append(row(p))
    while pending and p.pt >= pending[0] - 1e-6:
      rows.append(row(p))
      onEmit(p)
      pending.pop(0)
  rows.append(row(p))


def fall(folder):
  lines = []
  made = []
  T = fallTime(GM, START, 0.0)
  #a signal every SIGNAL_EVERY of its own time, all the way down to where it is stopped
  emitAt = [SIGNAL_EVERY*k for k in range(1, int(fallTime(GM, START, CENTRE)/SIGNAL_EVERY) + 1)]
  emissions = []
  p = Particle()
  p.pos = np.array([START, 0.0])
  CALC.initPFreefall(p)
  rows = [row(p)]
  falling(p, lambda p: np.linalg.norm(p.pos) < CENTRE, emitAt, lambda p: emissions.append((p.t, p.pt, p.pos.copy())), rows)
  lines.append('fall: from rest at infinity, passing START = 17 rs at t = 0; the horizon at proper time %.2f s (exact),'
               ' %.2f s more to the centre; reached %.3f rs at t %.3f s, proper time %.3f s (exact to there %.3f s)'
               % (fallTime(GM, START, RS), fallTime(GM, RS, 0), np.linalg.norm(p.pos)/RS, p.t, p.pt,
                  fallTime(GM, START, np.linalg.norm(p.pos))))
  made.append((write(folder, 'fall', CALC, rows, COLUMNS, ['falling from rest at infinity, from 17 rs (t = 0) into the'
                     ' hole, moving with the flow (w = 0)', lines[-1]]), COLOURS['object'], 'solid'))
  lines.append('  %-3s %10s %10s %10s %12s %12s %12s %12s' % ('ray', 'sent pt', 'r (rs)', 'exact r', 'back at t',
               'exact', 'gap', 'ratio - 1'))
  last = None
  for n, (t, pt, pos) in enumerate(emissions, 1):
    r = np.linalg.norm(pos)
    rays, end, rEnd = ray(folder, n, t, pos, C*pos/r)
    exactR = fallR(pt)
    inside = r < RS
    if inside:
      exact = t + lightTime(r, rEnd)
      note = 'reaches %.3f rs at t %.3f s (exact %.3f s): it never comes out' % (rEnd/RS, end, exact)
      lines.append('  %-3d %10.3f %10.5f %10.5f   inside: %s' % (n, pt, r/RS, exactR/RS, note))
    else:
      exact = t + lightTime(r, START)
      gap = '' if last is None else '%.3f' % (end - last)
      lines.append('  %-3d %10.3f %10.5f %10.5f %12.3f %12.3f %12s %12.2e' % (n, pt, r/RS, exactR/RS, end, exact, gap,
                   (end - t)/(exact - t) - 1))
      last = end
    made.append((write(folder, 'fallray%d' % n, CALC, rays, RAY_COLUMNS,
                       ['light sent straight out at t %g s from %.4f rs by the falling observer' % (t, r/RS), lines[-1]]),
                 COLOURS['inside' if inside else 'ray'], 'solid'))
  #the observer who stays put at START, from when the traveller passes (t = 0) to the last signal's arrival. held still
  #against the flow, its clock really runs at sqrt(1 - rs/r) of the flow's time (0.970); the page treats it as keeping
  #the flow's time for the picture, so its csv's pt is the flow's time and its clock face is green, like the traveller's
  rate = math.sqrt(1 - RS/START)
  held = [(t, t, START, 0.0, 0.0, 0.0) for t in np.linspace(0, last, 401)]
  lines.append('observer: held at 17 rs from t = 0 to the last arrival, %.3f s; its clock really at %.5f, reading %.3f s'
               ' there (%.1f s behind the flow\'s time), but drawn as keeping the flow\'s time' % (last, rate, rate*last, (1 - rate)*last))
  made.insert(1, (write(folder, 'observer', CALC, held, COLUMNS, ['the observer who stays put at 17 rs, held still'
                        ' against the flow', lines[-1]]), COLOURS['observer'], 'solid'))
  #the traveller and the observer as clocks (the light keeps no time, so has none); distances in rs; the legend and key start closed
  writeViewerFiles(folder, 'blackHoles_fall', made, selection=(('pos_x', 't'),), styles=X_T, frames=CALC, background=BACKGROUND,
                   preferences={'equalAspect': False, 'reverseX': True, 'showBodies': True, 'showSchwarzschild': True, 'showFlow': False,
                                'showPathLegend': True, 'legendBox': 'closed', 'keyBox': 'closed', 'groupLegend': True, 'unit': 5,   #a prefs file's units count from 1: 5 is rs
                                'showClocks': True})
  return lines


def flashes(folder):
  lines = []
  made = []
  p = Particle()
  p.pos = np.array([4*RS, 0.0])
  p.t = p.pt = fallTime(GM, START, 4*RS)
  CALC.initPFreefall(p)
  rows = [row(p)]
  at = [3, 1.5, 1.0, 0.6]
  emissions = []
  falling(p, lambda p: np.linalg.norm(p.pos) < CENTRE, [fallTime(GM, START, r*RS) for r in at],
          lambda p: emissions.append((p.t, p.pos.copy())), rows)
  made.append((write(folder, 'flashfall', CALC, rows, COLUMNS, ['falling from rest at infinity, from 4 rs in']),
               COLOURS['object'], 'solid'))
  span = 0.4*RS/C
  for n, (t, pos) in enumerate(emissions):
    r = np.linalg.norm(pos)
    outward = 0
    for k in range(12):
      a = 2*math.pi*k/12
      rays, end, rEnd = ray(folder, k, t, pos, C*np.array([math.cos(a), math.sin(a)]), duration=span)
      outward += rEnd > r
      made.append((write(folder, 'flash%d_%02d' % (n, k), CALC, rays, RAY_COLUMNS,
                         ['light from %.2f rs at t %g s, at %d degrees' % (r/RS, t, 30*k)]),
                   COLOURS['inside' if r <= RS else 'ray'], 'solid'))
    lines.append('flash at %.2f rs (space flowing in at %.3fc): %d of 12 rays further out after %.2f s' %
                 (r/RS, math.sqrt(RS/r), outward, span))
  writeViewerFiles(folder, 'blackHoles_flashes', made, preferences={'showFlow': True, 'showPathLegend': True, 'legendBox': 'closed', 'groupLegend': True,
                   'showSchwarzschild': True}, frames=CALC,
                   background=BACKGROUND)
  return lines


def probe(folder):
  lines, made = [], []
  Td = fallTime(GM, START, HOVER)
  interval = Td/PROBE_SIGNALS   #so that signals are sent as it arrives (Td) and as it launches (L)
  L = Td + HOLD_SIGNALS*interval   #its clock at the launch
  emissions = []
  emit = lambda leg: (lambda p: emissions.append((leg, p.t, p.pt, p.pos.copy())))
  p = Particle()
  p.pos = np.array([START, 0.0])
  CALC.initPFreefall(p)
  rows = [row(p)]
  grid = [interval*k for k in range(1, 2*PROBE_SIGNALS + HOLD_SIGNALS + 1)]
  falling(p, lambda p: p.pt >= Td - 1e-6, [g for g in grid if g <= Td + 1e-6], emit('down'), rows)
  landed, rLand = p.t, np.linalg.norm(p.pos)
  #holding still against the flow: v = 0, w = -u, its clock at sqrt(1 - u^2/c^2)
  p.pos = p.pos*HOVER/np.linalg.norm(p.pos)
  CALC.initPV(p, np.zeros(2))
  rate = math.sqrt(1 - (p.u @ p.u)/C**2)
  hold = [g for g in grid if Td + 1e-6 < g <= L + 1e-6]   #the last as it launches
  dt, steps = 20.0, 0
  while p.pt < L - 1e-9:
    step = min(dt, (L - p.pt)/rate, ((hold[0] - p.pt)/rate) if hold else dt)
    p.t += step
    p.pt += step*rate
    steps += 1
    if hold and p.pt >= hold[0] - 1e-6:
      rows.append(row(p))
      emit('held')(p)
      hold.pop(0)
    elif steps % 5 == 0:
      rows.append(row(p))
  rows.append(row(p))
  launched = p.t
  u = CALC.flow(p.pos)
  CALC.initPW(p, CALC.addSI(-u, -u))
  lines.append('probe: fell from 17 rs to %.4f rs (exact %.4f) in %.3f s (exact %.3f s) by its clock and the flow\'s;'
               ' held at %.4f rs for %.3f s of its clock (%.3f s of the flow\'s: its clock at %.4f); launched at w = %.5fc'
               ' outward (v = %.5fc)' % (rLand/RS, HOVER/RS, landed, Td, HOVER/RS, L - Td, launched - landed, rate,
                                         np.linalg.norm(p.w)/C, np.dot(p.v, p.pos)/np.linalg.norm(p.pos)/C))
  falling(p, lambda p: np.linalg.norm(p.pos) >= START, [g for g in grid if g > L + 1e-6], emit('up'), rows)
  rTop = np.linalg.norm(p.pos)
  climbExact = fallTime(GM, rTop, HOVER) + 2*(gpLessSchwarzschild(rTop) - gpLessSchwarzschild(HOVER))
  lines.append('  climbed back to %.4f rs: %.3f s by its clock (exact %.3f s; the fall took %.3f s), %.3f s of the'
               ' flow\'s time (exact %.3f s); back at t %.3f s, its clock %.3f s'
               % (rTop/RS, p.pt - L, fallTime(GM, rTop, HOVER), Td, p.t - launched, climbExact, p.t, p.pt))
  made.append((write(folder, 'probe', CALC, rows, COLUMNS, ['the probe: down from 17 rs to %.4f rs, held there, and' % (HOVER/RS) +
                     ' back out', lines[0], lines[1]]), COLOURS['object'], 'solid'))
  lines.append('  %-3s %-5s %9s %9s %9s %10s %10s %11s %11s %9s %10s' % ('ray', 'leg', 'sent pt', 'sent t', 'exact t', 'r (rs)',
               'exact r', 'back at t', 'exact', 'gap', 'ratio - 1'))
  last, arrivals = None, {}
  for n, (leg, t, pt, pos) in enumerate(emissions, 1):
    r = np.linalg.norm(pos)
    if leg == 'down':
      et, er = pt, fallR(pt)
    elif leg == 'held':
      et, er = Td + (pt - Td)/rate, HOVER
    else:
      er = climbR(pt - L)
      et = Td + (L - Td)/rate + (pt - L) + 2*(gpLessSchwarzschild(er) - gpLessSchwarzschild(HOVER))
    rays, end, _ = ray(folder, n, t, pos, C*pos/r)
    exact = et + lightTime(er, START)
    lines.append('  %-3d %-5s %9.1f %9.2f %9.2f %10.5f %10.5f %11.2f %11.2f %9s %10.2e' % (n, leg, pt, t, et, r/RS, er/RS,
                 end, exact, '' if last is None else '%.2f' % (end - last), (end - exact)/exact))
    last = end
    arrivals[leg] = end   #the last of each leg: as it arrives at HOVER (down), as it launches (held), as it is back (up)
    made.append((write(folder, 'proberay%d' % n, CALC, rays, RAY_COLUMNS, ['light sent straight out at t %g s from %.4f rs'
                       ' by the probe (%s)' % (t, r/RS, leg), lines[-1]]), COLOURS['probeRay'], 'solid'))
  lines.append('  the observer at 17 rs sees the descent take %.2f s, the stay %.2f s and the climb %.2f s (the light from the'
               ' arrival, from the launch, and the probe back)' % (arrivals['down'], arrivals['held'] - arrivals['down'],
                                                                   arrivals['up'] - arrivals['held']))
  shift = gpLessSchwarzschild(HOVER) - gpLessSchwarzschild(START)   #Schwarzschild's time less the flow's, gained going in
  lines.append('  in Schwarzschild\'s time: the fall %.3f s and the climb %.3f s' % (landed - shift, p.t - launched + shift))
  writeViewerFiles(folder, 'blackHoles_probe', made, selection=(('pos_x', 't'),), styles=X_T, frames=CALC, background=BACKGROUND,
                   preferences={'equalAspect': False, 'reverseX': True, 'showBodies': True, 'showSchwarzschild': True, 'showFlow': False,
                                'showPathLegend': True, 'legendBox': 'closed', 'keyBox': 'closed', 'groupLegend': True, 'unit': 5,
                                'showClocks': True, 'colourByClock': True, 'clockTurn': '%.9g' % (L + Td)})
  #its clock, and its path coloured by its clock's rate; one turn of its clock face is the whole trip by its clock.
  #its path is drawn thicker than its signals, so that its colours show
  path = os.path.join(folder, 'blackHoles_probe.config.json')
  with open(path) as f:
    config = json.load(f)
  config['results'][0]['width'] = 4
  with open(path, 'w') as f:
    json.dump(config, f, indent=2)
  return lines


def main():
  folder = os.path.join(LOG_DIR, 'blackHoles', 'blackHoles_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder)
  lines = ['a %g solar mass hole: rs %.6e m, rs/c %.4f s; the observer who stays put at 17 rs, clock at %.5f'
           % (MASS/MS, RS, RS/C, math.sqrt(1 - RS/START)), '']
  for example in (fall, flashes, probe):
    found = example(folder)
    lines += found + ['']
    print('\n'.join(found), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines))
  print('written to', folder)
  return folder


if __name__ == '__main__':
  main()
