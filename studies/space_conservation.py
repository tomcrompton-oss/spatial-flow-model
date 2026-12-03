"""
what is kept and what is not for the space of the flow model: the flow treated as a fluid, in flat space, with the
bodies at rest (Part 1's one body, which is exact, and Part 2's potential flow, model 2.1, for two)

two ways of looking, each for one body, for two equal bodies, and for a body ten times the other:

  a box fixed in place   space flows in and out of a cube that stays where it is. measured: the volume in and out
                         each second and what is left over; the same for the space's momentum and energy of motion,
                         taking each cubic metre of space as one unit of space; the pull on the space inside. for the
                         two equal bodies a box across the seam is done as two halves, each with its own body's flow
  a volume followed      a small volume of space is followed as it flows in: where it is, its size, its shape (its
                         stretch along and across the flow), and the density it would need for space to be kept

the flow u is engine/two_centre.py's exact flow (engine/flow.py SpecialFlowCalculator), which lies in a plane through
both bodies; it is turned about the line through the bodies into three dimensions. its slopes A_ij = d u_i / d x_j
are taken by centred differences. from them:

  theta = tr A                 the rate space spreads (negative: it converges); a followed volume has dV/dt = V theta
  2 I_2 = (tr A)^2 - tr(A^2)   a followed volume has d^2V/dt^2 = 2 I_2 V in empty space (Raychaudhuri's equation with
                               no swirl; I_2 is the second invariant of the slopes). with flat space, Einstein's
                               Hamiltonian constraint is 2 I_2 = 0 (studies/constraints.py)
  (u . grad) u                 how fast a piece of the flow gains velocity: checked against Newton's g

the box: Gauss-Legendre points, n by n on each face and n cubed inside, at two n. the volume followed: fourth-order
Runge-Kutta on its place and on the 3 by 3 matrix F that carries a small cube to its shape now (dF/dt = A F; its
volume is det F), each step a fixed share of (distance to the nearer body)/(the flow's speed), at two shares

curved space (model 2.2, engine/metric.py FlowSpacetime with transverse 'flow'): space is gamma = delta +
(|u|^2 delta - u u)/c^2 and the flow is slowed by sqrt(1 - |u|^2/2c^2). a followed volume is then measured with
space's own rulers, the volume in the coordinates times sqrt(det gamma) = 1 + |u|^2/c^2. along its path, compared:
  the share of its volume it gains each second squared, a = (d^2V/dt^2)/V = u . grad(theta) + theta^2, with theta the
  spreading in curved space, (1/sqrt(gamma)) div(sqrt(gamma) u)
  c^2 times the curvature of space, R~ = d_i d_j h_ij - lap h_kk for h = |u|^2 delta - u u (to the first order in h,
  as studies/constraints.py), by fourth-order differences in three dimensions
Einstein's Hamiltonian constraint in empty space is a + R~ = 0 to this order (with R_nn = 0)

one place, in either body's flow (the part 'switch'): the seam can be put on either side of any place between the
bodies (studies/seam_smallest.py), so the space at a fixed place can be taken to belong to either body's flow.
measured there for each: the flow, how fast it speeds up, its slopes - the spreading, the three rates of stretch and
the axis of the largest - the quickening and the curvature model 2.2's space would have, the density space would need,
and what becomes of a volume followed from there. also the two bodies' S there, whose difference over c^2 is how far
apart the two flows' clocks are

a volume followed in either body's flow (the part 'handover'): from one place between two equal bodies, a volume
is followed in the left body's flow and another in the right body's, and set side by side at the same times and at
the same speeds. then one volume is followed in the left body's flow for a while and handed to the right body's flow
where it is, as if the seam had been moved past it: its place and its shape carry on, and its velocity becomes the
other flow's

settings (environment variables, or KEY=value arguments):
  SPACE_FOLDER   where the logs go (logs/spaceConservation/spaceConservation_<datetime>)
  SPACE_ONLY     comma-separated parts to run: boxes, parcels, curved, switch, handover (all)
run: python3 studies/space_conservation.py     (a few minutes; writes summary.log, and a csv for each volume followed)
"""
import csv
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
from engine.flow import Body, SpecialFlowCalculator
from engine.logger import LOG_DIR
from engine.constants import MS, G, C

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]
ONLY = [s for s in os.environ.get('SPACE_ONLY', 'boxes,parcels,curved,switch,handover').split(',') if s]

D = 2e8                   #m between two bodies, as the seam studies
SIDE = 1e6                #m, the side of the box fixed in place: 1,000 km
POINTS = (6, 10)          #Gauss points along each side of the box, at the coarser and the finer size
SHARE = (0.01, 0.005)     #the followed volume's step, as a share of (distance to the nearer body)/(flow's speed)
NEAR = 2e-3               #a followed volume is stopped this many D from a body (two bodies)


class Flow:
  """the flow of space round bodies on the x axis, in three dimensions: masses (in solar masses) and their x"""

  def __init__(self, bodies):
    self.bodies = [(m*MS, x) for m, x in bodies]
    self.calc = SpecialFlowCalculator([Body(m, x, 0.0) for m, x in self.bodies], 2) if len(bodies) > 1 else None

  def distances(self, x, s):
    return [math.hypot(x - bx, s) for _, bx in self.bodies]

  def potential(self, x, s):
    """U = sum GM/r, positive: Newton's potential is -U, and the flow's speed is sqrt(2U)"""
    return sum(G*m/r for (m, _), r in zip(self.bodies, self.distances(x, s)))

  def pull(self, x, s):
    """Newton's g, in the plane (x, s)"""
    g = np.zeros(2)
    for (m, bx), r in zip(self.bodies, self.distances(x, s)):
      g -= G*m*np.array([x - bx, s])/r**3
    return g

  def region(self, x, s):
    return self.calc.region(np.array([x, s])) if self.calc else 0

  def plane(self, x, s, region=None):
    """the flow at (x, s), s the distance from the line through the bodies: (u_x, u_s)"""
    if self.calc is None:
      (m, bx), r = self.bodies[0], self.distances(x, s)[0]
      return -math.sqrt(2*G*m/r)*np.array([x - bx, s])/r
    return self.calc.flow(np.array([x, max(s, 0.0)]), region)

  def slopes(self, x, s, region=None):
    """A_ij = d u_i / d x_j at (x, s) in the frame (along x, away from the line, round the line): centred differences
    10^-4 of the distance to the nearer body, all from one side of any seam"""
    region = self.region(x, s) if region is None else region
    h = 1e-4*min(self.distances(x, s))
    A = np.zeros((3, 3))
    A[:2, 0] = (self.plane(x + h, s, region) - self.plane(x - h, s, region))/(2*h)
    A[:2, 1] = (self.plane(x, s + h, region) - self.plane(x, s - h, region))/(2*h)
    A[2, 2] = self.plane(x, s, region)[1]/s if s > 0 else A[1, 1]
    return A

  def space(self, p, region=None):
    """the flow at a point (x, y, z), as a 3-vector"""
    s = math.hypot(p[1], p[2])
    u = self.plane(p[0], s, region)
    return np.array([u[0], u[1]*p[1]/s, u[1]*p[2]/s]) if s > 0 else np.array([u[0], 0.0, 0.0])

  def pull3(self, p):
    s = math.hypot(p[1], p[2])
    g = self.pull(p[0], s)
    return np.array([g[0], g[1]*p[1]/s, g[1]*p[2]/s]) if s > 0 else np.array([g[0], 0.0, 0.0])


class Curved(Flow):
  """model 2.2's flow for the same bodies: the flow slowed by sqrt(1 - |u|^2/2c^2), and space's own measure of a
  volume, sqrt(det gamma) = 1 + |u|^2/c^2 with the flow as it was before slowing"""

  def plane(self, x, s, region=None):
    u = Flow.plane(self, x, s, region)
    return u*math.sqrt(1 - (u @ u)/(2*C*C))

  def measure(self, x, s, region=None):
    u = Flow.plane(self, x, s, region)
    return 1 + (u @ u)/(C*C)


def fourth(f, x, s, e):
  """(d f/dx, d f/ds) at (x, s), fourth order"""
  return np.array([(8*(f(x + e, s) - f(x - e, s)) - (f(x + 2*e, s) - f(x - 2*e, s)))/(12*e),
                   (8*(f(x, s + e) - f(x, s - e)) - (f(x, s + 2*e) - f(x, s - 2*e)))/(12*e)])


def spreading(flow, x, s, region):
  """theta at (x, s): the share of a followed volume gained each second, measured with the flow's own measure of
  volume if it has one (Curved); fourth-order differences 10^-3 of the distance to the nearer body"""
  e = 1e-3*min(flow.distances(x, s))
  ux = lambda a, b: flow.plane(a, b, region)[0]
  us = lambda a, b: flow.plane(a, b, region)[1]
  u = flow.plane(x, s, region)
  theta = fourth(ux, x, s, e)[0] + fourth(us, x, s, e)[1] + u[1]/s
  if hasattr(flow, 'measure'):
    theta += u @ fourth(lambda a, b: math.log(flow.measure(a, b, region)), x, s, e)
  return theta


def quickening(flow, x, s, region):
  """(d^2V/dt^2)/V for a volume followed through (x, s): u . grad(theta) + theta^2"""
  e = 2e-3*min(flow.distances(x, s))
  theta = spreading(flow, x, s, region)
  return flow.plane(x, s, region) @ fourth(lambda a, b: spreading(flow, a, b, region), x, s, e) + theta**2


def curvature(flow, x, s, region):
  """c^2 times the curvature of model 2.2's space at (x, s, 0), to the first order: R~ = d_i d_j h_ij - lap h_kk
  with h = |u|^2 delta - u u, the flat flow's u; fourth-order differences in three dimensions"""
  y = np.array([x, s, 0.0])
  e = 2e-3*min(flow.distances(x, s))

  def h(q):
    u = flow.space(q, region)
    return (u @ u)*np.eye(3) - np.outer(u, u)

  def d(f, q, i):
    step = np.zeros(3)
    step[i] = e
    return (8*(f(q + step) - f(q - step)) - (f(q + 2*step) - f(q - 2*step)))/(12*e)

  R = 0.0
  for i in range(3):
    for j in range(3):
      R += d(lambda q, j=j: d(h, q, j)[i, j], y, i)
    R -= d(lambda q: d(lambda r: np.trace(h(r)), q, i), y, i)
  return R


def invariants(A):
  theta = np.trace(A)
  return theta, theta**2 - np.trace(A @ A)


def gauss(n):
  x, w = np.polynomial.legendre.leggauss(n)
  return (x + 1)/2, w/2


def box(flow, lo, hi, n, region=None, density=None):
  """
  space through a box fixed in place, lo to hi (3-vectors), each cubic metre of space counted as density(p) units of
  space (1 if None). returns, per second: the volume in and out through each pair of faces and in all; the momentum
  and the energy of motion carried out less in; and, added up over the inside, the rate space spreads, the pull, and
  what each balance says should be left over
  """
  lo, hi = np.asarray(lo, dtype=float), np.asarray(hi, dtype=float)
  xs, ws = gauss(n)
  rho = density or (lambda p: 1.0)
  out = {'in': 0.0, 'out': 0.0, 'momentum': np.zeros(3), 'energy': 0.0, 'faces': {}}
  for axis in range(3):
    a, b = [k for k in range(3) if k != axis]
    area = (hi[a] - lo[a])*(hi[b] - lo[b])
    for side, sign in ((lo[axis], -1.0), (hi[axis], 1.0)):
      through, mom, energy = 0.0, np.zeros(3), 0.0
      for i, wi in zip(xs, ws):
        for j, wj in zip(xs, ws):
          p = np.zeros(3)
          p[axis], p[a], p[b] = side, lo[a] + i*(hi[a] - lo[a]), lo[b] + j*(hi[b] - lo[b])
          u, w = flow.space(p, region), wi*wj*area
          un = sign*u[axis]
          d = rho(p)
          through += w*un
          out['in' if un < 0 else 'out'] += w*d*un
          mom += w*d*u*un
          energy += w*d*0.5*(u @ u)*un
      out['faces'][(axis, sign)] = (through, mom, energy)
      out['momentum'] += mom
      out['energy'] += energy
  volume = float(np.prod(hi - lo))
  out.update(volume=volume, spreading=0.0, pull=np.zeros(3), momentumDue=np.zeros(3), energyDue=0.0, units=0.0,
             constraint=0.0, fall=np.zeros(3))
  for i, wi in zip(xs, ws):
    for j, wj in zip(xs, ws):
      for k, wk in zip(xs, ws):
        p = lo + np.array([i, j, k])*(hi - lo)
        s = math.hypot(p[1], p[2])
        A = flow.slopes(p[0], s, region)
        theta, twoI2 = invariants(A)
        u, g, w, d = flow.space(p, region), flow.pull3(p), wi*wj*wk*volume, rho(p)
        gain = A[:2, :2] @ flow.plane(p[0], s, region)          #(u . grad) u in the plane: how fast the flow speeds up
        out['fall'] += w*np.array([gain[0], gain[1]*p[1]/s, gain[1]*p[2]/s])
        out['spreading'] += w*theta
        out['constraint'] += w*twoI2
        out['pull'] += w*d*g
        out['units'] += w*d
        if density is None:                                     #space counted by volume: what is lost takes its share
          out['momentumDue'] += w*(g + u*theta)
          out['energyDue'] += w*(u @ g + 0.5*(u @ u)*theta)
        else:                                                   #space counted so that it is kept: gravity alone
          out['momentumDue'] += w*d*g
          out['energyDue'] += w*d*(u @ g)
  return out


def follow(flow, x, s, share, stop, region=None, limit=200000, F0=None, t0=0.0, until=None, full=False):
  """a small volume of space followed down the flow from (x, s) until it is stop (m) from a body, or until the time
  until: rows of (t, x, s, speed, theta, 2 I_2, volume, its three stretches: along the flow, across it in the plane,
  round the line; then its largest, middle and smallest stretch in any direction, and the angle of the largest from
  the flow). F0 and t0: the shape and time it starts with, to carry a volume on from another flow. full: also
  where it ends and its shape there"""
  region = flow.region(x, s) if region is None else region
  pos, F, t, rows = np.array([x, s], dtype=float), (np.eye(3) if F0 is None else np.array(F0, dtype=float)), t0, []
  measure = (lambda q: flow.measure(q[0], q[1], region)/flow.measure(x, s, region)) if hasattr(flow, 'measure') else (lambda q: 1.0)

  def rate(pos, F):
    u = flow.plane(pos[0], pos[1], region)
    return u, flow.slopes(pos[0], pos[1], region) @ F

  def record():
    u = flow.plane(pos[0], pos[1], region)
    A = flow.slopes(pos[0], pos[1], region)
    theta, twoI2 = invariants(A)
    speed = np.linalg.norm(u)
    along = np.array([u[0], u[1], 0.0])/speed
    across = np.array([-u[1], u[0], 0.0])/speed
    #how long a line that now lies along the flow (or across it) has become: 1/|F^-1 e| for a unit e
    inverse = np.linalg.inv(F)
    axes, sizes, _ = np.linalg.svd(F)
    big = axes[:, 0]
    angle = math.degrees(math.atan2(along[0]*big[1] - along[1]*big[0], along[0]*big[0] + along[1]*big[1]))
    rows.append((t, pos[0], pos[1], speed, theta, twoI2, np.linalg.det(F)*measure(pos), 1/np.linalg.norm(inverse @ along),
                 1/np.linalg.norm(inverse @ across), F[2, 2], sizes[0], sizes[1], sizes[2], (angle + 90) % 180 - 90))

  def step(pos, F, dt):
    k1, l1 = rate(pos, F)
    k2, l2 = rate(pos + dt/2*k1, F + dt/2*l1)
    k3, l3 = rate(pos + dt/2*k2, F + dt/2*l2)
    k4, l4 = rate(pos + dt*k3, F + dt*l3)
    return pos + dt/6*(k1 + 2*k2 + 2*k3 + k4), F + dt/6*(l1 + 2*l2 + 2*l3 + l4)

  for _ in range(limit):
    record()
    near = min(flow.distances(pos[0], pos[1]))
    if near <= stop*(1 + 1e-12) or (until is not None and t >= until*(1 - 1e-14)):
      break
    dt = share*near/rows[-1][3]
    if until is not None and t + dt > until:
      dt = until - t
    after = step(pos, F, dt)
    if min(flow.distances(after[0][0], after[0][1])) < stop:      #the last step: shortened to end at stop exactly
      lo, hi = 0.0, dt
      for _ in range(60):
        dt = (lo + hi)/2
        after = step(pos, F, dt)
        if min(flow.distances(after[0][0], after[0][1])) < stop:
          hi = dt
        else:
          lo = dt
    pos, F = after
    t += dt
  return (rows, pos, F) if full else rows


def seamAt(flow, s, lo, hi):
  """where the seam crosses the line at distance s from the axis, between x = lo and hi: by halving"""
  a = flow.region(lo, s)
  for _ in range(60):
    mid = (lo + hi)/2
    if flow.region(mid, s) == a:
      lo = mid
    else:
      hi = mid
  return (lo + hi)/2


def vec(v):
  return '(%+.4e, %+.4e, %+.4e)' % tuple(v)


def boxLines(label, flow, centre, region=None, density=None, densityWords=''):
  """one box, at both numbers of points: its lines for the summary"""
  lo, hi = np.array(centre) - SIDE/2, np.array(centre) + SIDE/2
  results = [box(flow, lo, hi, n, region, density) for n in POINTS]
  b, c = results[1], results[0]
  lines = ['%s: a cube of side %.0f km centred at (%.4g, %.4g, %.4g) km%s' % (label, SIDE/1e3, centre[0]/1e3,
           centre[1]/1e3, centre[2]/1e3, densityWords)]
  u, s = flow.space(np.array(centre), region), math.hypot(centre[1], centre[2])
  A = flow.slopes(centre[0], s, region)
  theta, twoI2 = invariants(A)
  lines += ['    at its centre: the flow %s m/s, speed %.6e m/s; the pull g %s m/s^2; U = %.6e J/kg; u^2/2 - U = %.3e'
            % (vec(u), np.linalg.norm(u), vec(flow.pull3(np.array(centre))), flow.potential(centre[0], s),
               0.5*(u @ u) - flow.potential(centre[0], s)),
            '    at its centre: the spreading theta %.6e /s; 2 I_2 %.4e /s^2 (%.2e of theta^2)'
            % (theta, twoI2, twoI2/theta**2)]
  net = b['in'] + b['out']
  what = 'units of space' if density else 'm^3'
  lines += ['    in %.8e %s/s, out %.8e, left over (out less in) %.6e (at %d points: %.6e); the spreading added up'
            ' inside %.6e m^3/s; left over as a share of the box each second %.6e'
            % (-b['in'], what, b['out'], net, POINTS[0], c['in'] + c['out'], b['spreading'], net/b['volume']),
            '    momentum carried out less in %s per s (at %d points: %s)' % (vec(b['momentum']), POINTS[0], vec(c['momentum'])),
            '    the balance says %s: the pull on the space inside %s%s'
            % (vec(b['momentumDue']), vec(b['pull']),
               '' if density else ', and the momentum of the space lost %s' % vec(b['momentumDue'] - b['pull'])),
            '    how fast the flow speeds up, added up inside: %s; the pull: %s' % (vec(b['fall']), vec(b['pull'])),
            '    energy of motion carried out less in %.6e per s (at %d points: %.6e); the balance says %.6e'
            % (b['energy'], POINTS[0], c['energy'], b['energyDue'])]
  return lines, b


def parcelLines(label, flow, x, s, stop, region=None, folder=None, name=None):
  """one volume followed, at both steps: its lines for the summary, and its rows at the finer step"""
  fine = follow(flow, x, s, SHARE[1], stop, region)
  coarse = follow(flow, x, s, SHARE[0], stop, region)
  end, endC = fine[-1], coarse[-1]
  which = flow.region(x, s) if region is None else region
  m, bx = flow.bodies[which]
  r = lambda row: math.hypot(row[1] - bx, row[2])
  #the density space would need to be kept, set so that close to the body it is (r/D)^-3/2 times the body's share
  #sqrt(2GM/D)/speed: there the body takes space in evenly from all round
  density = lambda row: math.sqrt(2*G*m/D)*D**2/(end[3]*r(end)**2)*end[6]/row[6]
  lines = ['%s: followed from (%.5g, %.5g) km, %.4g km from the body it falls to, down to %.4g km from it'
           % (label, x/1e3, s/1e3, r(fine[0])/1e3, r(end)/1e3),
           '    took %.6f s (at the coarser step %.6f); %d steps and %d' % (end[0], endC[0], len(fine) - 1, len(coarse) - 1),
           '    volume at the end %.6e of the start (coarser: %.6e); stretch along the flow %.5f, across it %.5e, round'
           ' the line %.5e' % (end[6], endC[6], end[7], end[8], end[9]),
           '    the density space would need: %.5e at the start, %.5e at the end (1 = this body alone at D); the'
           ' start in units of a solar mass alone at D: %.5e' % (density(fine[0]), density(end), density(fine[0])*math.sqrt(m/MS))]
  marks = [fine[int(k*(len(fine) - 1)/8)] for k in range(9)]
  lines.append('    t (s), distance (km), speed (km/s), volume, dV/dt (/s, of the start), 2 I_2 / theta^2, stretch along,'
               ' across, round, density')
  for row in marks:
    lines.append('    %10.4f  %12.2f  %10.3f  %.6e  %+.6e  %+.3e  %9.5f  %.5e  %.5e  %.5e'
                 % (row[0], r(row)/1e3, row[3]/1e3, row[6], row[6]*row[4], row[5]/row[4]**2, row[7], row[8], row[9],
                    density(row)))
  if folder:
    with open(os.path.join(folder, name + '.csv'), 'w', newline='') as f:
      out = csv.writer(f)
      out.writerow(['t', 'pos_x', 'pos_y', 'speed', 'theta', 'twoI2', 'volume', 'along', 'across', 'round', 'largest',
                    'middle', 'smallest', 'angle', 'density'])
      out.writerows([list(row) + [density(row)] for row in fine])
  return lines, fine


def main():
  folder = os.environ.get('SPACE_FOLDER') or os.path.join(LOG_DIR, 'spaceConservation',
                                                          'spaceConservation_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  one = Flow([(1.0, 0.0)])
  equal = Flow([(1.0, -D/2), (1.0, D/2)])
  ten = Flow([(10.0, -D/2), (1.0, D/2)])
  lines = ['What is kept for space in the flow model: flat space, bodies at rest. D = %.0f km.' % (D/1e3),
           'The box: Gauss-Legendre, %d and %d points along each side; figures are at %d. The volume followed:'
           ' fourth-order Runge-Kutta, each step %.3g and %.3g of (distance to the nearer body)/(flow\'s speed);'
           ' figures are at the finer.' % (POINTS[0], POINTS[1], POINTS[1], SHARE[0], SHARE[1]), '']
  say = lambda new: (lines.extend(new), print('\n'.join(new), flush=True))

  if 'boxes' in ONLY:
    say(['A BOX FIXED IN PLACE, space counted by volume (each cubic metre one unit)', ''])
    say(boxLines('one body', one, (0.5*D, 0.3*D, 0.0))[0])
    r0 = math.hypot(0.5*D, 0.3*D)
    kept = lambda p: (np.linalg.norm(p)/r0)**-1.5
    say(boxLines('one body', one, (0.5*D, 0.3*D, 0.0), density=kept,
                 densityWords=', space counted with the density (r/r0)^-3/2, 1 at the box\'s centre')[0])
    say(boxLines('two equal bodies, in the left body\'s region', equal, (-0.25*D, 0.3*D, 0.0))[0])
    say(boxLines('two equal bodies, in the right body\'s region', equal, (0.25*D, 0.3*D, 0.0))[0])
    say(boxLines('two equal bodies, in the left body\'s region, beside the seam', equal, (-0.01*D, 0.3*D, 0.0))[0])
    #across the seam: two halves, each with its own body's flow right up to the seam (the plane x = 0)
    for label, centre in (('across the seam, 0.3 D from the line', (0.0, 0.3*D, 0.0)),
                          ('across the seam, on the line between the bodies', (0.0, 0.0, 0.0))):
      halves = []
      for region, sign in ((0, -1), (1, 1)):
        lo = np.array(centre) - SIDE/2
        hi = np.array(centre) + SIDE/2
        if sign < 0:
          hi[0] = 0.0
        else:
          lo[0] = 0.0
        halves.append([box(equal, lo, hi, n, region) for n in POINTS])
      total = lambda key, k=1: sum(h[k][key] for h in halves)
      #the faces on the seam: the left half's at +x, the right half's at -x
      seamFaces = [halves[0][k]['faces'][(0, 1.0)] for k in (0, 1)], [halves[1][k]['faces'][(0, -1.0)] for k in (0, 1)]
      made = [-(seamFaces[0][k][0] + seamFaces[1][k][0]) for k in (0, 1)]
      madeMomentum = -(seamFaces[0][1][1] + seamFaces[1][1][1])
      madeEnergy = -(seamFaces[0][1][2] + seamFaces[1][1][2])
      outer = total('in') + total('out') + made[1]
      outerMomentum = total('momentum') + madeMomentum
      say(['two equal bodies, %s: a cube of side %.0f km centred at (%.4g, %.4g, %.4g) km, as two halves'
           % (label, SIDE/1e3, centre[0]/1e3, centre[1]/1e3, centre[2]/1e3),
           '    made at the seam inside the cube %.8e m^3/s (at %d points: %.8e): %.6e m^3/s for each m^2 of seam'
           % (made[1], POINTS[0], made[0], made[1]/SIDE**2),
           '    through the cube\'s own faces, out less in: %.8e m^3/s; the spreading added up inside %.6e;'
           ' made less lost %.8e' % (outer, total('spreading'), made[1] + total('spreading')),
           '    momentum made at the seam %s per s; carried out of the cube\'s own faces less in %s;'
           ' the pull and the space lost, inside: %s' % (vec(madeMomentum), vec(outerMomentum), vec(total('momentumDue'))),
           '    energy of motion made at the seam %.6e per s; carried out of the cube\'s own faces less in %.6e; the'
           ' balance inside says %.6e' % (madeEnergy, total('energy') + madeEnergy, total('energyDue')),
           '    the space made has speed %.6e m/s, and u^2/2 - U = %.3e J/kg there'
           % (np.linalg.norm(equal.plane(0.0, math.hypot(centre[1], centre[2]), 0)),
              0.5*np.linalg.norm(equal.plane(0.0, math.hypot(centre[1], centre[2]), 0))**2
              - equal.potential(0.0, math.hypot(centre[1], centre[2])))])
    for label, centre in (('in the heavy body\'s region', (-0.25*D, 0.3*D, 0.0)), ('in the light body\'s region', (0.45*D, 0.05*D, 0.0))):
      corners = {ten.region(centre[0] + a*SIDE/2, math.hypot(centre[1] + b*SIDE/2, SIDE/2)) for a in (-1, 1) for b in (-1, 1)}
      say(boxLines('a body ten times the other, %s (region %s)' % (label, sorted(corners)), ten, centre)[0])
    say([''])

  if 'parcels' in ONLY:
    say(['A VOLUME OF SPACE FOLLOWED', ''])
    k = math.sqrt(2*G*MS)
    r0, r1 = 1e9, 1e7
    new, rows = parcelLines('one body', one, r0*0.8, r0*0.6, r1, folder=folder, name='one body')
    tc = (2/3)*r0**1.5/k
    worst = max(abs(row[6] - (1 - row[0]/tc)) for row in rows)
    new += ['    by the formulas: it reaches the centre %.6f s after the start, and its volume is 1 - t/that;'
            ' the largest difference from the run %.2e. at the end the formulas give volume %.6e, stretch along %.5f,'
            ' across %.5e' % (tc, worst, (r1/r0)**1.5, (r0/r1)**0.5, r1/r0)]
    say(new)
    for flow, name, far in ((equal, 'two equal bodies', (-3.0*D, 4.0*D)), (ten, 'a body ten times the other', (2.5*D, 4.0*D))):
      say(parcelLines('%s, from far away' % name, flow, far[0], far[1], NEAR*D, folder=folder, name=name + ', from far away')[0])
      for height in (0.3, 0.05):
        seam = seamAt(flow, height*D, -0.45*D, 0.45*D)
        for region, sign in ((0, -1), (1, 1)):
          start = seam + sign*1e-4*D
          label = '%s, from the seam %.2f D off the line, on the %s body\'s side' % (name, height, 'left' if region == 0 else 'right')
          new, rows = parcelLines(label, flow, start, height*D, NEAR*D, region, folder, label)
          u = flow.plane(start, height*D, region)
          h = 1e-3*D                                 #the seam's direction, from where it is a little higher and lower
          tangent = np.array([seamAt(flow, height*D + h, -0.45*D, 0.45*D) - seamAt(flow, height*D - h, -0.45*D, 0.45*D), 2*h])
          tangent /= np.linalg.norm(tangent)
          normal = np.array([tangent[1], -tangent[0]])*(1 if sign > 0 else -1)*(1 if tangent[1] > 0 else -1)
          new.insert(1, '    the seam is at x = %.6g km there; the flow leaves it at %.6e m/s straight out, with %.6e m/s'
                        ' along it' % (seam/1e3, u @ normal, u @ tangent))
          say(new)
    say([''])

  if 'curved' in ONLY:
    say(['A VOLUME FOLLOWED IN CURVED SPACE (model 2.2), measured with space\'s own rulers', ''])
    cases = [('one body', one, 0.8e9, 0.6e9, 1e7, None),
             ('two equal bodies, from far away', equal, -3.0*D, 4.0*D, NEAR*D, None),
             ('two equal bodies, from the seam 0.30 D off the line', equal, -1e-4*D, 0.3*D, NEAR*D, 0)]
    seam = seamAt(ten, 0.3*D, -0.45*D, 0.45*D)
    cases += [('a body ten times the other, from the seam 0.30 D off the line, heavy side', ten, seam - 1e-4*D, 0.3*D, NEAR*D, 0),
              ('a body ten times the other, from the seam 0.30 D off the line, light side', ten, seam + 1e-4*D, 0.3*D, NEAR*D, 1)]
    for label, flat, x, s, stop, region in cases:
      curved = Curved([(m/MS, bx) for m, bx in flat.bodies])
      region = flat.region(x, s) if region is None else region
      a = follow(flat, x, s, SHARE[1], stop, region)
      b, c = follow(curved, x, s, SHARE[1], stop, region), follow(curved, x, s, SHARE[0], stop, region)
      new = ['%s: from (%.5g, %.5g) km' % (label, x/1e3, s/1e3),
             '    flat space: took %.6f s, volume at the end %.6e. curved space: took %.6f s (coarser step %.6f), volume'
             ' at the end %.6e (coarser %.6e), %.4e of the flat one' % (a[-1][0], a[-1][6], b[-1][0], c[-1][0], b[-1][6],
                                                                       c[-1][6], b[-1][6]/a[-1][6]),
             '    distance from its body (km), u^2/c^2, (d2V/dt2)/V in flat space (/s^2), in curved space, their ratio'
             ' less 1; -c^2 x the curvature of space, its ratio to the curved one less 1; (a + R~)/(K:K)']
      bx = flat.bodies[region][1]
      for k in range(8):
        row = b[int(k*(len(b) - 1)/8)]
        px, ps = row[1], row[2]
        u = flat.plane(px, ps, region)
        A = flat.slopes(px, ps, region)
        qFlat, qCurved, R = quickening(flat, px, ps, region), quickening(curved, px, ps, region), curvature(flat, px, ps, region)
        scale = np.sum(A*A)
        new.append('    %12.2f  %.3e  %+.6e  %+.6e  %+.3e  %+.6e  %+.3e  %+.3e'
                   % (math.hypot(px - bx, ps)/1e3, (u @ u)/C**2, qFlat, qCurved, (qCurved/qFlat - 1) if abs(qFlat) > 1e-9*scale else float('nan'),
                      -R, (-R/qCurved - 1) if abs(qCurved) > 1e-9*scale else float('nan'), (qCurved + R)/scale))
      say(new)
    say([''])

  if 'switch' in ONLY:
    say(['ONE PLACE, IN EITHER BODY\'S FLOW', ''])
    for name, flow, places in (('two equal bodies', equal, ((-0.25, 0.3), (-0.05, 0.3), (-0.4, 0.1))),
                               ('a body ten times the other', ten, ((0.1, 0.3), (0.2, 0.05)))):
      field = flow.calc.rayField()
      for px, ps in places:
        x, sdist = px*D, ps*D
        g = flow.pull(x, sdist)
        S = [field.action(np.array([x, sdist]), i) for i in (0, 1)]
        new = ['%s, at (%.4g, %.4g) km, which the simulation\'s seam puts in the %s body\'s region: U = %.6e J/kg, the pull'
               ' g (%+.6e, %+.6e) m/s^2; the two bodies\' S there %.8e and %.8e m^2/s, their difference over c^2 %.6f s'
               % (name, x/1e3, sdist/1e3, 'left' if flow.region(x, sdist) == 0 else 'right', flow.potential(x, sdist),
                  g[0], g[1], S[0], S[1], (S[0] - S[1])/C**2)]
        flows = []
        for region in (0, 1):
          u = flow.plane(x, sdist, region)
          A = flow.slopes(x, sdist, region)
          theta, twoI2 = invariants(A)
          gain = A[:2, :2] @ u
          rates, axes = np.linalg.eigh((A + A.T)/2)
          #the in-plane axis of the largest stretch, as an angle from the flow's direction
          big = axes[:, int(np.argmax(rates))]
          angle = math.degrees(math.atan2(u[0]*big[1] - u[1]*big[0], u[0]*big[0] + u[1]*big[1]))
          angle = (angle + 90) % 180 - 90
          rows = follow(flow, x, sdist, SHARE[1], NEAR*D, region)
          end = rows[-1]
          m, bx = flow.bodies[region]
          density = math.sqrt(2*G*m/D)*D**2/(end[3]*math.hypot(end[1] - bx, end[2])**2)*end[6]*math.sqrt(m/MS)
          flows.append(u)
          new += ['    in the %s body\'s flow: the flow (%+.6e, %+.6e) m/s, speed %.8e, pointing %.3f degrees from the x'
                  ' axis; u^2/2 - U %.2e; it speeds up at (%+.6e, %+.6e) m/s^2'
                  % ('left' if region == 0 else 'right', u[0], u[1], np.linalg.norm(u), math.degrees(math.atan2(u[1], u[0])),
                     0.5*(u @ u) - flow.potential(x, sdist), gain[0], gain[1]),
                  '        the spreading %.6e /s; the rates of stretch %s /s, the largest %.2f degrees from the flow; swirl'
                  ' %.1e /s' % (theta, ', '.join('%+.6e' % r for r in sorted(rates, reverse=True)), angle, A[1, 0] - A[0, 1]),
                  '        the quickening 2 I_2 %.6e /s^2 (%.4f of the spreading squared); -c^2 x the curvature of model'
                  ' 2.2\'s space %.6e' % (twoI2, twoI2/theta**2, -curvature(flow, x, sdist, region)),
                  '        the density space would need %.5e (1 = a solar mass alone at D); a volume followed from here'
                  ' reaches %.0f km from the %s body in %.4f s, by then %.4e of its volume, stretched %.3f along the flow'
                  % (density, NEAR*D/1e3, 'left' if region == 0 else 'right', end[0], end[6], end[7])]
        cos = (flows[0] @ flows[1])/(np.linalg.norm(flows[0])*np.linalg.norm(flows[1]))
        new.append('    the two flows are %.3f degrees apart; the flow\'s jump from one to the other %.6e m/s'
                   % (math.degrees(math.acos(max(-1.0, min(1.0, cos)))), np.linalg.norm(flows[0] - flows[1])))
        say(new)
    say([''])

  if 'handover' in ONLY:
    say(['A VOLUME FOLLOWED IN EITHER BODY\'S FLOW, two equal bodies', ''])
    x, sdist, switchAt = -0.25*D, 0.3*D, 10.0
    names = ('left', 'right')
    runs = [follow(equal, x, sdist, SHARE[1], NEAR*D, region) for region in (0, 1)]
    coarse = [follow(equal, x, sdist, SHARE[0], NEAR*D, region) for region in (0, 1)]

    def densityOf(rows, region):
      end = rows[-1]
      m, bx = equal.bodies[region]
      norm = math.sqrt(2*G*m/D)*D**2/(end[3]*math.hypot(end[1] - bx, end[2])**2)*end[6]
      return lambda row: norm/row[6]

    heading = ('    t (s), place (km), from its body (km), speed (km/s), |g| (m/s^2), u^2/2 - U, volume, length along the'
               ' flow, speed over the starting speed, largest stretch, its angle from the flow, smallest stretch, density,'
               ' spreading (/s), 2 I_2/theta^2')

    def line(row, region, density):
      bx = equal.bodies[region][1]
      g = equal.pull(row[1], row[2])
      return ('    %8.4f  (%9.1f, %8.1f)  %9.1f  %9.2f  %.4e  %+.1e  %.5e  %8.4f  %8.4f  %8.4f  %+6.2f  %.4e  %.4e  %+.4e  %+.4f'
              % (row[0], row[1]/1e3, row[2]/1e3, math.hypot(row[1] - bx, row[2])/1e3, row[3]/1e3, np.linalg.norm(g),
                 0.5*row[3]**2 - equal.potential(row[1], row[2]), row[6], row[7], row[3]/start, row[10], row[13], row[12],
                 density(row), row[4], row[5]/row[4]**2))

    start = runs[0][0][3]
    for region in (0, 1):
      rows, density = runs[region], densityOf(runs[region], region)
      new = ['from (%.5g, %.5g) km in the %s body\'s flow: reaches %.0f km from it in %.6f s (coarser step %.6f), volume'
             ' then %.6e (coarser %.6e)' % (x/1e3, sdist/1e3, names[region], NEAR*D/1e3, rows[-1][0], coarse[region][-1][0],
                                            rows[-1][6], coarse[region][-1][6]), heading]
      for when in (0, 5, 10, 15, 20, 25, 40, 60):
        if when <= rows[-1][0]:
          new.append(line(min(rows, key=lambda r: abs(r[0] - when)), region, density))
      new.append(line(rows[-1], region, density))
      say(new)
    new = ['the two set side by side at the same speed: speed (km/s); then for the left body\'s flow and the right\'s: t (s),'
           ' volume, length along the flow, width across it in the plane, width round the line, density']
    for speed in (2500e3, 3000e3, 5000e3, 10000e3, 20000e3):
      parts = []
      for region in (0, 1):
        rows, density = runs[region], densityOf(runs[region], region)
        row = min(rows, key=lambda r: abs(r[3] - speed))
        parts.append('%8.4f  %.5e  %8.4f  %.5e  %.5e  %.4e' % (row[0], row[6], row[7], row[8], row[9], density(row)))
      new.append('    %7.0f   |  %s  |  %s' % (speed/1e3, parts[0], parts[1]))
    say(new)

    #handed over: the left body's flow until switchAt, then the right body's from where it is, with the shape it has
    def handed(share):
      first, pos, F = follow(equal, x, sdist, share, NEAR*D, 0, until=switchAt, full=True)
      second = follow(equal, pos[0], pos[1], share, NEAR*D, 1, F0=F, t0=first[-1][0])
      return first, second, pos
    first, second, pos = handed(SHARE[1])
    firstC, secondC, _ = handed(SHARE[0])
    u0, u1 = equal.plane(pos[0], pos[1], 0), equal.plane(pos[0], pos[1], 1)
    before, after = densityOf(runs[0], 0), densityOf(second, 1)
    cos = (u0 @ u1)/(np.linalg.norm(u0)*np.linalg.norm(u1))
    new = ['handed over: in the left body\'s flow for %.4f s, to (%.1f, %.1f) km, then in the right body\'s flow'
           % (first[-1][0], pos[0]/1e3, pos[1]/1e3),
           '    at the hand-over: speed %.6e m/s before and %.6e after; the flow turns through %.3f degrees, a change of'
           ' velocity of %.6e m/s; volume %.6e before and %.6e after; the spreading %.5e /s before and %.5e after;'
           ' the density space would need %.5e before and %.5e after, so the amount (volume x density) %.5e before and'
           ' %.5e after' % (np.linalg.norm(u0), np.linalg.norm(u1), math.degrees(math.acos(cos)), np.linalg.norm(u1 - u0),
                            first[-1][6], second[0][6], first[-1][4], second[0][4], before(first[-1]), after(second[0]),
                            before(first[-1])*first[-1][6], after(second[0])*second[0][6]),
           '    it reaches %.0f km from the right body %.6f s after the start (coarser step %.6f), volume then %.6e'
           ' (coarser %.6e)' % (NEAR*D/1e3, second[-1][0], secondC[-1][0], second[-1][6], secondC[-1][6]), heading]
    new.append(line(first[0], 0, before))
    new.append(line(first[len(first)//2], 0, before))
    new.append(line(first[-1], 0, before))
    for k in range(9):
      new.append(line(second[int(k*(len(second) - 1)/8)], 1, after))
    say(new)
    say([''])

  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
