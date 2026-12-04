"""
two flows at once: the flow of space round two bodies as a superposition of each body's own flow, in the way waves
superpose (docs/appendix-b/superposition.md). a first look, in flat space, with the bodies at rest

each body's flow is u_i = -grad S_i with |grad S_i|^2 = 2U (U = sum GM/r), the Hamilton-Jacobi equation of a thing
falling from rest far away. that equation is the short-wave limit of a wave equation that is linear,

    -(kappa^2/2) lap psi - U psi = 0        (kappa: a constant with S's units, m^2/s; hbar/m for a particle)

whose waves psi_i = sqrt(rho_i) exp(-i S_i/kappa) can be added. rho_i is the density that keeps the amount of space in
body i's flow, div(rho_i u_i) = 0 (studies/space_conservation.py's 'density space would need'), here with each body's
flow carried over the whole of space, past the seam

parts:
  one      one body, where the wave is known exactly: psi = H2_1(z)/sqrt(r), z = S/kappa = 2 sqrt(2GMr)/kappa. its
           density against r^-3/2 and its flow (kappa Im(psi* grad psi)/|psi|^2) against the escape speed, as z falls
  streams  two equal bodies: each body's stream, with its density, through a box across the seam - what goes in and
           what comes out of each stream, against the single flow's space made at the seam
  mean     the two streams at places on the seam and off it: their densities, the mean flow
           (rho_0 u_0 + rho_1 u_1)/(rho_0 + rho_1) against the escape speed, how deep the fringes are
           (2 sqrt(rho_0 rho_1)/(rho_0 + rho_1)), and the difference of the two flows, which sets the fringes' spacing
           2 pi kappa/|u_0 - u_1|
  residual how far each stream's wave is from solving the wave equation. putting psi = sqrt(rho) exp(-i S/kappa) in
           leaves -(kappa^2/2) lap(sqrt(rho)) exp(-i S/kappa), so as a share of the term U psi the wave is out by
           q/k^2, with q = lap(sqrt(rho))/sqrt(rho) and k = |u|/kappa the wave's number of radians a metre. q is
           measured for each stream, by fourth-order differences of sqrt(rho) in the plane and round the line; one
           body, where q = -3/(16 r^2), is the check
  tail     behind the left body the right body's stream has two sheets at each place: one whose paths have already
           crossed the line through the bodies and are leaving it, and one whose paths are still coming in to cross it
           (engine/two_centre.py Source.solve, over). each sheet's wave is sqrt(rho) exp(-i S/kappa); on the line both
           densities go as 1/distance. two waves are tried against the wave equation there, by fourth-order differences
           in three dimensions with 24 points to a wavelength: the two sheets' waves simply added (a quarter turn of
           phase apart, as at any focus on a line), and the standard wave that stays finite on the line,
               sqrt(pi t/2) [(A_a + A_b) J0(t) - i (A_b - A_a) J1(t)] exp(-i (S_a + S_b)/2 kappa),  t = (S_b - S_a)/2 kappa
           which turns into the first away from the line. also the brightness across the tail (tail.json)
  grid     S_0, S_1, rho_0 and rho_1 on a grid over the upper half plane, for the diagram (grid.json)

the densities come from a volume followed down each flow to near its body (space_conservation.follow: fourth-order
Runge-Kutta, each step a share of (distance to the nearer body)/(the flow's speed)), set so that each body takes
space in evenly from all round and, for unequal bodies, in proportion to the square root of its mass. the shares and
the stopping distance are in the summary

settings (environment variables, or KEY=value arguments):
  SUPER_ONLY     comma-separated parts to run (all)
  SUPER_WORKERS  processes for the grid (6)
  SUPER_FOLDER   where the logs go (logs/flowSuperposition/flowSuperposition_<datetime>)
run: python3 studies/flow_superposition.py     (about ten minutes; writes summary.log and grid.json)
"""
import json
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.logger import LOG_DIR
from engine.constants import MS, G
import space_conservation as sc

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
ONLY = [s for s in os.environ.get('SUPER_ONLY', 'one,streams,mean,residual,tail,grid').split(',') if s]
WORKERS = int(os.environ.get('SUPER_WORKERS', '6'))

D = sc.D
FINE = (0.01, 0.005, 4e-3)      #the followed volume's step shares (coarser, finer), and where it stops, in D
COARSE = (0.03, 1e-2)           #for the grid: one share, and where it stops
GRID = (1.2, 0.9, 49, 24)       #the grid: half its width and its height in D, points across and up
MASSES = (1.0, 1.0)             #the two bodies, in solar masses, at -D/2 and +D/2


def pair(masses=MASSES):
  return sc.Flow([(masses[0], -D/2), (masses[1], D/2)])


def density(flow, x, s, region, share, stop):
  """the density space needs at (x, s) in body region's flow, carried over all space: 1 = a solar mass alone at D"""
  end = sc.follow(flow, x, s, share, stop*D, region)[-1]
  m, bx = flow.bodies[region]
  return math.sqrt(2*G*m/D)*D**2/(end[3]*math.hypot(end[1] - bx, end[2])**2)*end[6]*math.sqrt(m/MS)


def streams(flow, x, s, share=FINE[1], stop=FINE[2]):
  """both streams at (x, s): [(flow in the plane, density, S)] for body 0's and body 1's"""
  field = flow.calc.rayField()
  return [(flow.plane(x, s, i), density(flow, x, s, i, share, stop), field.action(np.array([x, s]), i)) for i in (0, 1)]


def gridPoint(job):
  """one point of the grid, for a worker: everything it needs is in job (masses, x, s, share, stop)"""
  masses, x, s, share, stop = job
  flow = pair(masses)
  if min(flow.distances(x, s)) < 2.5*stop*D:
    return None
  out = streams(flow, x, s, share, stop)
  return [x, s] + [float(v) for u, rho, S in out for v in (u[0], u[1], rho, S)]


def grid(masses=MASSES, workers=WORKERS):
  w, h, nx, ny = GRID
  xs, ss = np.linspace(-w*D, w*D, nx), np.linspace(0.02*D, h*D, ny)
  jobs = [(masses, float(x), float(s), COARSE[0], COARSE[1]) for s in ss for x in xs]
  with Pool(workers) as pool:
    rows = pool.map(gridPoint, jobs, chunksize=8)
  return {'masses': list(masses), 'D': D, 'nx': nx, 'ny': ny, 'x': [float(x) for x in xs], 's': [float(s) for s in ss],
          'columns': ['x', 's', 'u0x', 'u0s', 'rho0', 'S0', 'u1x', 'u1s', 'rho1', 'S1'], 'rows': rows}


def rootDensity(job):
  """sqrt(rho) at one point, for a worker: job is (bodies as (solar masses, x), x, s, region, share, stop)"""
  bodies, x, s, region, share, stop = job
  return math.sqrt(density(sc.Flow(list(bodies)), x, s, region, share, stop))


def curl2(values, e, s):
  """lap A / A at a point from A there and at x -+ e, -+ 2e and s -+ e, -+ 2e (fourth order; the flow is the same
  all round the line through the bodies): values = [A, A(x-2e), A(x-e), A(x+e), A(x+2e), A(s-2e), A(s-e), A(s+e), A(s+2e)]"""
  A, xa, xb, xc, xd, sa, sb, sc_, sd = values
  second = lambda a, b, c, d: (-a + 16*b - 30*A + 16*c - d)/(12*e*e)
  first = (8*(sc_ - sb) - (sd - sa))/(12*e)
  return (second(xa, xb, xc, xd) + second(sa, sb, sc_, sd) + first/s)/A


def residual(lines):
  one = ((1.0, 0.0),)
  two = ((MASSES[0], -D/2), (MASSES[1], D/2))
  places = [('one body, 0.5 D from it', one, 0.3, 0.4, (0,)),
            ('on the seam, 0.05 D from the line', two, 0.0, 0.05, (0, 1)), ('on the seam, 0.3 D from the line', two, 0.0, 0.3, (0, 1)),
            ('on the seam, 1 D from the line', two, 0.0, 1.0, (0, 1)), ('on the seam, 2 D from the line', two, 0.0, 2.0, (0, 1)),
            ('0.25 D left of the middle, 0.3 D from the line', two, -0.25, 0.3, (0, 1)),
            ('0.14 D from the left body', two, -0.4, 0.1, (0, 1)), ('0.05 D from the left body', two, -0.465, 0.035, (0, 1)),
            ('behind the left body, 0.3 D from the line', two, -0.8, 0.3, (0, 1)), ('behind the left body, 0.1 D from the line', two, -0.8, 0.1, (0, 1)),
            ('behind the left body, 0.03 D from the line', two, -0.8, 0.03, (0, 1)), ('behind the left body, 0.01 D from the line', two, -0.8, 0.01, (0, 1)),
            ('far out, 2 D left and 0.5 D up', two, -2.0, 0.5, (0, 1))]
  jobs, index = [], []
  for label, bodies, px, ps, regions in places:
    x, s = px*D, ps*D
    near = min(math.hypot(x - bx, s) for _, bx in bodies)
    for region in regions:
      for share, spread in ((FINE[1], 0.03), (FINE[0], 0.03), (FINE[1], 0.02)):     #the figure; a coarser step; a finer spacing
        e = min(spread*near, 0.2*s*spread/0.03)
        pts = [(x, s)] + [(x + k*e, s) for k in (-2, -1, 1, 2)] + [(x, s + k*e) for k in (-2, -1, 1, 2)]
        index.append((label, region, len(jobs), e, near, s, x, bodies))
        jobs += [(bodies, qx, qs, region, share, FINE[2]) for qx, qs in pts]
  with Pool(WORKERS) as pool:
    roots = pool.map(rootDensity, jobs, chunksize=3)
  lines += ['HOW FAR EACH STREAM\'S WAVE IS FROM SOLVING THE WAVE EQUATION: q = lap(sqrt(rho))/sqrt(rho)',
            '    place; stream; q x (distance to the nearer body)^2 (at a coarser step; at a finer spacing); q x (distance'
            ' from the line)^2; the longest wavelength for which the wave is within 1%, 0.2 pi/sqrt|q| (km); for the'
            ' diagram\'s kappa: the wavelength there (km) and the wave\'s error q/k^2']
  import seam_smallest as ss
  L = ss.bodyValue(ss.bare(1.0), 1.0)
  kappa = 2*L/13/(2*math.pi)
  for k in range(0, len(index), 3):
    label, region, at, e, near, s, x, bodies = index[k]
    q = [curl2(roots[index[k + j][2]:index[k + j][2] + 9], index[k + j][3], s) for j in range(3)]
    speed = math.sqrt(2*sum(G*MS*m/math.hypot(x - bx, s) for m, bx in bodies))
    wavelength = 2*math.pi*kappa/speed
    lines.append('    %-46s %-5s  %+.5f  (%+.5f; %+.5f)  %+.5f  %10.1f   %10.1f  %+.3e'
                 % (label, 'left' if region == 0 else 'right', q[0]*near**2, q[1]*near**2, q[2]*near**2, q[0]*s*s,
                    0.2*math.pi/math.sqrt(abs(q[0]))/1e3, wavelength/1e3, q[0]*(wavelength/(2*math.pi))**2))
  lines.append('    (one body: q r^2 should be -3/16 = -0.18750. the diagram\'s kappa: %.4e m^2/s)' % kappa)


def sheetFlow(flow, region):
  """body region's stream behind the other body, in the plane with y signed: above the line (y > 0) the sheet still
  coming in to cross it, and below, the same paths after crossing, which are the usual flow there mirrored"""
  source = flow.calc.rayField().sources[region]

  def w(x, y):
    pos = np.array([x, abs(y)])
    speed = math.sqrt(2*flow.potential(x, abs(y)))
    if y > 0:
      d = source.solve(pos, over=True)[0]
      return speed*np.array([d[0], d[1]])
    d = source.solve(pos)[0]
    return speed*np.array([d[0], -d[1]])
  return source, w


def incomingDensity(flow, x, s, region, share, stop):
  """the density of the sheet coming in to the line at (x, s), from a volume followed down it across the line and on
  to body region: its shape in the plane by fourth-order Runge-Kutta, and its width round the line, which goes as its
  distance from the line"""
  _, w = sheetFlow(flow, region)
  m, bx = flow.bodies[region]
  pos, F = np.array([x, s], dtype=float), np.eye(2)

  def rate(pos, F):
    h = 1e-4*min(flow.distances(pos[0], abs(pos[1])))
    A = np.zeros((2, 2))
    A[:, 0] = (w(pos[0] + h, pos[1]) - w(pos[0] - h, pos[1]))/(2*h)
    A[:, 1] = (w(pos[0], pos[1] + h) - w(pos[0], pos[1] - h))/(2*h)
    return w(pos[0], pos[1]), A @ F

  def step(pos, F, dt):
    k1, l1 = rate(pos, F)
    k2, l2 = rate(pos + dt/2*k1, F + dt/2*l1)
    k3, l3 = rate(pos + dt/2*k2, F + dt/2*l2)
    k4, l4 = rate(pos + dt*k3, F + dt*l3)
    return pos + dt/6*(k1 + 2*k2 + 2*k3 + k4), F + dt/6*(l1 + 2*l2 + 2*l3 + l4)

  away = lambda q: math.hypot(q[0] - bx, q[1])
  for _ in range(200000):
    if away(pos) <= stop*D*(1 + 1e-12):
      break
    dt = share*min(flow.distances(pos[0], abs(pos[1])))/np.linalg.norm(w(pos[0], pos[1]))
    after = step(pos, F, dt)
    if away(after[0]) < stop*D:
      lo, hi = 0.0, dt
      for _ in range(60):
        dt = (lo + hi)/2
        after = step(pos, F, dt)
        if away(after[0]) < stop*D:
          hi = dt
        else:
          lo = dt
    pos, F = after
  speed = np.linalg.norm(w(pos[0], pos[1]))
  volume = abs(np.linalg.det(F))*abs(pos[1])/s
  return math.sqrt(2*G*m/D)*D**2/(speed*away(pos)**2)*volume*math.sqrt(m/MS)


def twoSheets(job):
  """for a worker: at (x, s) behind the left body, the right body's two sheets - (A leaving, A coming in, S leaving,
  S coming in). job is (masses, x, s, share, stop)"""
  masses, x, s, share, stop = job
  flow = pair(masses)
  source = flow.calc.rayField().sources[1]
  pos = np.array([x, s])
  return (math.sqrt(density(flow, x, s, 1, share, stop)), math.sqrt(incomingDensity(flow, x, s, 1, share, stop)),
          source.solve(pos)[1], source.solve(pos, over=True)[1])


def tailWaves(sheets, kappa):
  """the two waves at a point from its two sheets: (the sheets' waves added, the wave that stays finite on the line,
  and each one's size - what to measure its error against)"""
  import cmath
  import mpmath
  Aa, Ab, Sa, Sb = sheets
  t = (Sb - Sa)/(2*kappa)
  rays = Ab*cmath.exp(-1j*Sb/kappa + 1j*math.pi/4) + Aa*cmath.exp(-1j*Sa/kappa - 1j*math.pi/4)
  J0, J1 = float(mpmath.besselj(0, t)), float(mpmath.besselj(1, t))
  root = math.sqrt(math.pi*t/2)
  finite = root*((Aa + Ab)*J0 - 1j*(Ab - Aa)*J1)*cmath.exp(-1j*(Sa + Sb)/(2*kappa))
  return rays, finite, Aa + Ab, root*(Aa + Ab)*math.hypot(J0, J1)


def tail(lines, folder):
  import seam_smallest as ss
  flow = pair()
  x = -0.8*D
  kappa0 = 2*ss.bodyValue(ss.bare(1.0), 1.0)/13/(2*math.pi)       #the fringe diagram's
  floor = 1e-4*D
  heights = (0.0, 0.01, 0.03, 0.1, 0.3)
  jobs, index = [], []
  for kappa in (kappa0, kappa0/10):
    for h in heights:
      s = max(h*D, floor)
      e = 2*math.pi*kappa/math.sqrt(2*flow.potential(x, s))/24
      pts = [(x, s)]
      for k in (-2, -1, 1, 2):
        pts += [(x + k*e, s), (x, max(abs(s + k*e), floor)), (x, math.hypot(s, k*e))]
      index.append((kappa, h, s, e, len(jobs)))
      jobs += [(MASSES, qx, qs, FINE[0], FINE[2]) for qx, qs in pts]
  profile = [max(v, 2.5e-4)*D for v in np.linspace(0.0, 0.25, 51)]
  start = len(jobs)
  jobs += [(MASSES, x, s, FINE[0], FINE[2]) for s in profile]
  check = len(jobs)
  jobs += [(MASSES, x, h*D, FINE[1], FINE[2]) for h in (0.01, 0.1)]      #the finer step, for the densities
  with Pool(WORKERS) as pool:
    out = pool.map(twoSheets, jobs, chunksize=2)
  lines += ['THE TAIL: the right body\'s stream behind the left body, at x = %.2f D, two equal bodies' % (x/D),
            '    the two sheets: distance from the line (D); density of the sheet leaving and of the one coming in, each'
            ' times that distance (D); half the difference of their S over the distance (km/s); at the finer step']
  for k, h in ((start + 2, None), (start + 6, None), (check, 0.01), (start + 20, None), (check + 1, 0.1)):
    Aa, Ab, Sa, Sb = out[k]
    s = jobs[k][2]
    lines.append('    %.5f  %.6e  %.6e  %10.3f%s' % (s/D, Aa*Aa*s/D, Ab*Ab*s/D, (Sb - Sa)/(2*s)/1e3, '   (finer step)' if h else ''))
  lines.append('    how far each wave is from solving the wave equation: kappa (m^2/s), the wavelength there (km), distance from'
               ' the line (D and wavelengths); the error of the two sheets added, and of the wave that stays finite')
  for kappa, h, s, e, at in index:
    U = flow.potential(x, s)
    values = [tailWaves(out[at + j], kappa) for j in range(13)]
    errors = []
    for which in (0, 1):
      f = [v[which] for v in values]
      lap = 0.0
      for axis in range(3):
        a, b, c, d = (f[1 + 3*j + axis] for j in range(4))            #at -2e, -e, +e, +2e along this axis
        lap += (-a + 16*b - 30*f[0] + 16*c - d)/(12*e*e)
      errors.append(abs(-(kappa**2/2)*lap - U*f[0])/(U*values[0][2 + which]))
    wavelength = 2*math.pi*kappa/math.sqrt(2*U)
    lines.append('    %.4e  %9.1f  %.4f  %7.3f   %.3e  %.3e' % (kappa, wavelength/1e3, s/D, s/wavelength, errors[0], errors[1]))
  rho0 = density(flow, x, floor, 0, FINE[0], FINE[2])
  curve = {'x': x, 'D': D, 'kappa': kappa0, 's': profile, 'sheets': [list(o) for o in out[start:check]], 'near': rho0}
  for kappa in (kappa0, kappa0/10):
    finite = abs(tailWaves(out[start], kappa)[1])**2
    Aa, Ab, Sa, Sb = out[start]
    lines.append('    on the line itself, kappa %.4e: the finite wave\'s density %.5e; the formula 2 pi (speed across) x'
                 ' (density x distance)/kappa gives %.5e; the left body\'s own stream there has density %.5e'
                 % (kappa, finite, 2*math.pi*((Sb - Sa)/(2*profile[0]))*(0.5*(Aa*Aa + Ab*Ab)*profile[0])/kappa, rho0))
  with open(os.path.join(folder, 'tail.json'), 'w') as f:
    json.dump(curve, f)


def oneBody(lines):
  import mpmath
  GM = G*MS
  S = lambda r: 2*math.sqrt(2*GM*r)
  lines += ['ONE BODY: the exact wave falling in from rest far away, psi = H2_1(z)/sqrt(r), z = S/kappa = 2 sqrt(2GMr)/kappa',
            '    z, |psi|^2 r^(3/2) as a share of its value far out, less 1; the wave\'s flow over the escape speed, less 1;'
            ' 3/(8 z^2); r^2 x the current, as a share of its value at the first z, less 1']
  first = None
  for z in (1000.0, 300.0, 100.0, 30.0, 10.0, 3.0, 1.0):
    kappa = 1.0
    r = (z*kappa)**2/(8*GM)
    H1, H0 = complex(mpmath.hankel2(1, z)), complex(mpmath.hankel2(0, z))
    psi = H1/math.sqrt(r)
    dH = H0 - H1/z
    dpsi = dH*(z/(2*r))/math.sqrt(r) - H1/(2*r**1.5)
    rho = abs(psi)**2
    current = kappa*(psi.conjugate()*dpsi).imag
    #far out |H1|^2 -> 2/(pi z), so |psi|^2 r^(3/2) -> (2/pi) kappa/(2 sqrt(2GM))
    far = (2/math.pi)*kappa/(2*math.sqrt(2*GM))
    flux = r*r*current
    first = flux if first is None else first
    lines.append('    %7.1f  %+.6e  %+.6e  %.6e  %+.2e' % (z, rho*r**1.5/far - 1, (current/rho)/(-math.sqrt(2*GM/r)) - 1,
                                                         3/(8*z*z), flux/first - 1))


def streamBox(lines):
  flow = pair()
  centre, side = np.array([0.0, 0.3*D, 0.0]), sc.SIDE
  lo, hi = centre - side/2, centre + side/2
  lines += ['EACH STREAM THROUGH A BOX ACROSS THE SEAM: two equal bodies, a cube of side %.0f km centred at (%.4g, %.4g, 0) km'
            % (side/1e3, centre[0]/1e3, centre[1]/1e3)]
  for n, share in ((3, FINE[0]), (4, FINE[1])):
    xs, ws = sc.gauss(n)
    totals = [[0.0, 0.0], [0.0, 0.0]]            #for each stream: in, out
    for axis in range(3):
      a, b = [k for k in range(3) if k != axis]
      area = (hi[a] - lo[a])*(hi[b] - lo[b])
      for sideAt, sign in ((lo[axis], -1.0), (hi[axis], 1.0)):
        for i, wi in zip(xs, ws):
          for j, wj in zip(xs, ws):
            p = np.zeros(3)
            p[axis], p[a], p[b] = sideAt, lo[a] + i*(hi[a] - lo[a]), lo[b] + j*(hi[b] - lo[b])
            s = math.hypot(p[1], p[2])
            for region in (0, 1):
              u = flow.space(p, region)
              through = wi*wj*area*density(flow, p[0], s, region, share, FINE[2])*sign*u[axis]
              totals[region][0 if through < 0 else 1] += through
    for region in (0, 1):
      into, out = -totals[region][0], totals[region][1]
      lines.append('    %d points a side, step share %.3g: the %s body\'s stream: in %.8e, out %.8e (units of space per s),'
                   ' out less in as a share of in %+.2e' % (n, share, 'left' if region == 0 else 'right', into, out, (out - into)/into))
  lines.append('    (the single flow, with its seam, makes 3.793 box-fulls of space a second in this box:'
               ' studies/space_conservation.py)')


def meanFlow(lines):
  flow = pair()
  places = [(0.0, s) for s in (0.02, 0.1, 0.3, 0.6, 1.0, 2.0)] + [(-0.25, 0.3), (-0.4, 0.1), (-0.8, 0.3), (-2.0, 0.5)]
  lines += ['THE TWO STREAMS TOGETHER, two equal bodies',
            '    place (D), escape speed (km/s), density of the left body\'s stream and the right\'s, the mean flow\'s speed'
            ' over the escape speed, its direction (degrees from x), the fringes\' depth, |u_0 - u_1| (km/s), (S_0 - S_1)/c^2'
            ' (ms); the densities at the coarser step']
  for px, ps in places:
    x, s = px*D, ps*D
    fine = streams(flow, x, s)
    coarse = [density(flow, x, s, i, FINE[0], FINE[2]) for i in (0, 1)]
    (u0, r0, S0), (u1, r1, S1) = fine
    mean = (r0*u0 + r1*u1)/(r0 + r1)
    escape = math.sqrt(2*flow.potential(x, s))
    lines.append('    (%+.2f, %.2f)  %9.2f  %.5e  %.5e  %.5f  %+8.2f  %.5f  %9.2f  %+.4f   %.5e  %.5e'
                 % (px, ps, escape/1e3, r0, r1, np.linalg.norm(mean)/escape, math.degrees(math.atan2(mean[1], mean[0])),
                    2*math.sqrt(r0*r1)/(r0 + r1), np.linalg.norm(u0 - u1)/1e3, (S0 - S1)/sc.C**2*1e3, coarse[0], coarse[1]))


def main():
  folder = os.environ.get('SUPER_FOLDER') or os.path.join(LOG_DIR, 'flowSuperposition',
                                                          'flowSuperposition_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['Two flows at once: flat space, bodies at rest, D = %.0f km. Densities from a volume followed by fourth-order'
           ' Runge-Kutta, each step %.3g (coarser) or %.3g of (distance to the nearer body)/(flow\'s speed), to %.3g D from'
           ' its body; figures are at the finer step. The grid: one share, %.3g, to %.3g D.'
           % (D/1e3, FINE[0], FINE[1], FINE[2], COARSE[0], COARSE[1]), '']
  for name, part in (('one', oneBody), ('streams', streamBox), ('mean', meanFlow), ('residual', residual)):
    if name in ONLY:
      start = len(lines)
      part(lines)
      lines.append('')
      print('\n'.join(lines[start:]), flush=True)
  if 'tail' in ONLY:
    start = len(lines)
    tail(lines, folder)
    lines.append('')
    print('\n'.join(lines[start:]), flush=True)
  if 'grid' in ONLY:
    data = grid()
    with open(os.path.join(folder, 'grid.json'), 'w') as f:
      json.dump(data, f)
    lines.append('the grid: %d by %d points, %d of them with values, written to grid.json'
                 % (data['nx'], data['ny'], sum(r is not None for r in data['rows'])))
    print(lines[-1], flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
