"""
the waves' next order, step 3 (notes/trace-free-field-design.md, "The waves' next order: a design"): the tail. on its
way out the wave crosses the binary's own field, and is scattered by it. GR's flux for a circle has, beyond the x term,

  4 pi x^(3/2)        (x = G M/c^2 a)

which is that scattering: at the first order in G M the outgoing wave is a Coulomb wave, whose far amplitude is larger
than the flat wave's by e^{pi eps/2} |Gamma(l + 1 - i eps)|/l!, eps = 2 G M omega/c^3, so the power by 1 + pi eps,
and at omega = 2 Omega pi eps = 4 pi x^(3/2). it is the first term in the flux that the near zone does not set

the wave's equation for each harmonic of each mode, u = r f, on four backgrounds (engine/wave_field.py harmonicFieldOn):
  flat        u'' - l (l + 1) u/r^2 + k^2 u = -4 pi r sigma                  (as every run so far)
  harmonic    k^2 (1 + 2 r_s/r) in place of k^2: GR's in harmonic form, -(1 + 4U/c^2) d_t^2/c^2 + laplacian, the
              reference
  the flow    the model's: flat space flowing in at w = sqrt(2 G M/r) (Painleve and Gullstrand's form: lapse 1, shift
              the flow), the scalar wave equation of that space,
                laplacian f - (1/c^2) [d_t^2 f + 2 u . grad d_t f + (div u) d_t f + div(u (u . grad f))] = -4 pi sigma
              with u = -w r_hat; in a harmonic e^{i omega t} and with beta = w/c,
                (1 - beta^2) u'' - (beta^2)' u' + [k^2 - l (l + 1)/r^2 + (beta^2)'/r] u
                  + 2 i k beta u' + i k beta' u = -4 pi r sigma
              the space is flat: every effect of the mass on the wave is the flow's
  the control the flow without the two terms in i k: the space's stretch by the flow, without the wave being carried
              along by it
r_s = 2 G M/c^2. the mass is spread as Plummer's sphere of radius a (U = G M/sqrt(r^2 + a^2), and the flow
w^2 = 2 G M r^2/(r^2 + a^2)^(3/2), so that the centre stays regular); outside a few a it is the point mass's

the near zone sets the rest. the flow's stretch changes how the source couples to the wave by r_s/a, of order x: the
first order beyond Newton, which belongs with the source (step 2), and depends on the coordinates. only the far
scattering gives x^(3/2). so the tail is read from the x dependence: (power on the background)/(flat power) - 1 =
c1 x + c_{3/2} x^{3/2} + c2 x^2 + ..., fitted over x from 0.004 to 0.00025, and c_{3/2} is the tail, against GR's 4 pi.
a toy (one l = 2 mode from a ring source, fitting in k at fixed r_s) gave the tail over GR's 0.9992 (harmonic),
0.9959 (the flow) and 0.499 (the control)

the source: wave_field_next.py's, two 1.4-solar-mass bodies on Newton's circle, carried to l = 4 (the n = 2 wave's
modes: H's m = 0, P's and Z's m = -2, and their n = -2 partners). the edge is EDGE wavelengths/2 pi out (k r = EDGE), where
each background's outgoing wave is r h_l(kr) times e^{-i k r_s ln r} (harmonic), e^{-i k r_s ln r - 2 i k sqrt(r_s r)}
(the flow: its time runs ahead of the static one by 2 sqrt(r_s r)/c) or e^{-i k (r_s/2) ln r} (the control). the
flow's sign is the one that leaves the result unchanged when the edge is moved

settings (environment): WAVE_XS (0.004,0.002,0.001,0.0005,0.00025), WAVE_SMEARINGS (0.1,0.05), WAVE_EDGE (k r at the
edge: 200), WAVE_STEP (0.004 a), WAVE_LMAX (4), WAVE_REACH (the source's reach: 30 a)

writes logs/modelChecks/waveFieldTail_<datetime>/summary.log and ratios.csv

expected: c_{3/2} 4 pi for the harmonic form and the flow, 2 pi for the control; c1 zero for the harmonic form

run: python3 studies/wave_field_tail.py      (about ten minutes on 9 cores)
"""
import csv
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
os.environ.setdefault('WAVE_LMAX', '4')
os.environ.setdefault('WAVE_REACH', '30')
os.environ.setdefault('WAVE_SMEARINGS', '0.1,0.05')
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.constants import C, G
from engine.logger import LOG_DIR
from engine.wave_field import Line, harmonicFieldOn, outgoing, amplitudeAtInfinity
import wave_field_next as wfn

XS = tuple(float(q) for q in os.environ.get('WAVE_XS', '0.004,0.002,0.001,0.0005,0.00025').split(','))
EDGE = float(os.environ.get('WAVE_EDGE', 200))
WORKERS = wfn.WORKERS
for _x in XS:
  wfn.CASES['tail %g' % _x] = dict(x=_x, m1=1.4, m2=1.4)
BACKGROUNDS = ('flat', 'harmonic', 'the flow', 'the control')
TWO = [i for i, nh in enumerate(wfn.HARM) if abs(nh) == 2]          #the n = 2 wave's modes


def lineFor(name):
  """wave_field_next's radius near the source, out to k r = EDGE for the n = 2 wave"""
  o = wfn.orbitOf(name)
  near = wfn.lineFor(name)
  return Line(near.hIn, near.hOut, near.nIn, EDGE*C/(2*o['Om']))


def background(kind, l, k, rs, core):
  """the coefficients (A, B, C) of the wave's equation for u, and its outgoing wave beyond the source"""
  L = l*(l + 1)

  def flat(r):
    return 1.0, 0.0, k*k - L/(r*r)

  def harmonic(r):
    return 1.0, 0.0, k*k*(1 + 2*rs/math.hypot(r, core)) - L/(r*r)

  def flow(r, carried=True):
    rho = math.hypot(r, core)
    b2 = rs*r*r/rho**3
    db2 = rs*(2*r/rho**3 - 3*r**3/rho**5)
    beta = math.sqrt(b2)*math.copysign(1.0, r)
    dbeta = math.sqrt(rs)*(rho**-1.5 - 1.5*r*r*rho**-3.5)
    if not carried:
      return 1 - b2, -db2, k*k - L/(r*r) + db2/r
    return 1 - b2, -db2 + 2j*k*beta, k*k - L/(r*r) + db2/r + 1j*k*dbeta

  base = lambda r: r*outgoing(l, k, r)
  return {'flat': (flat, base),
          'harmonic': (harmonic, lambda r: base(r)*np.exp(-1j*k*rs*np.log(r))),
          'the flow': (flow, lambda r: base(r)*np.exp(-1j*k*rs*np.log(r) - 2j*k*np.sqrt(rs*r))),
          'the control': (lambda r: flow(r, False), lambda r: base(r)*np.exp(-0.5j*k*rs*np.log(r)))}[kind]


def solve(job):
  """the n = 2 wave's modes at infinity on one background: (case, W, kind, amplitudes (modes,))"""
  name, W, kind, sig = job
  o = wfn.orbitOf(name)
  line = lineFor(name)
  rE = line.r[-1]
  rs = 2*G*o['M']/C**2
  far = np.zeros(len(wfn.MODES), dtype=complex)
  groups = {}
  for i in TWO:
    groups.setdefault((wfn.MODES[i][1], int(wfn.HARM[i])), []).append(i)
  for (l, nh), idx in groups.items():
    k = nh*o['Om']/C
    coefficients, out = background(kind, l, k, rs, o['a'])
    f = harmonicFieldOn(l, k, line, sig[idx], coefficients, out)[:, -1]
    for i, q in zip(idx, f):
      far[i] = amplitudeAtInfinity(l, k, rE, q) if k > 0 else np.conj(amplitudeAtInfinity(l, -k, rE, np.conj(q)))
  return name, W, kind, far


def coulomb(l, eps):
  """the Coulomb wave's power over the flat wave's, e^{pi eps} |Gamma(l + 1 - i eps)|^2/l!^2"""
  g = math.pi*eps/math.sinh(math.pi*eps)
  for j in range(1, l + 1):
    g *= (j*j + eps*eps)/(j*j)
  return math.exp(math.pi*eps)*g


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'waveFieldTail_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  names = ['tail %g' % x for x in XS]
  lines = ['the tail: a circular binary\'s n = 2 wave carried out across the binary\'s own field, on four backgrounds'
           ' (flat; GR\'s harmonic form; the model\'s flowing space; the flow without carrying the wave)',
           'integrators: each harmonic of the wave equation by differences of fourth order along a stretched radius,'
           ' solved as a banded system (engine/wave_field.py harmonicFieldOn), %.4g a near the centre, out to k r = %g'
           ' for the n = 2 wave, the outgoing wave on each background imposed at the edge; the source as'
           ' wave_field_next.py (modes to l = %d, reach %g a), point bodies by Richardson\'s rule in W^2 from W = %s;'
           ' the mass as Plummer\'s sphere of radius a' % (wfn.STEP, EDGE, wfn.LMAX, wfn.SOURCE_REACH,
                                                          ', '.join('%g' % w for w in wfn.SMEARINGS)), '']
  print('\n'.join(lines), flush=True)
  with Pool(WORKERS) as pool:
    sig = {}
    for name, (W, s) in zip([n for n in names for _ in wfn.SMEARINGS],
                            pool.map(wfn.source, [(n, W, lineFor(n)) for n in names for W in wfn.SMEARINGS])):
      sig[(name, W)] = s
    jobs = [(n, W, kind, sig[(n, W)]) for n in names for W in wfn.SMEARINGS for kind in BACKGROUNDS]
    far = {(n, W, kind): f for n, W, kind, f in pool.imap_unordered(solve, jobs)}
  rich = lambda f, g: (4*g - f)/3
  W0, W1 = wfn.SMEARINGS[-2], wfn.SMEARINGS[-1]
  ratios = {kind: [] for kind in BACKGROUNDS[1:]}
  rows = []
  for name, x in zip(names, XS):
    o = wfn.orbitOf(name)
    amp = {kind: rich(far[(name, W0, kind)], far[(name, W1, kind)]) for kind in BACKGROUNDS}
    p = {kind: wfn.powers(o, amp[kind])[2] for kind in BACKGROUNDS}
    eps = 2*G*o['M']*2*o['Om']/C**3
    line = '%s: x = %g, eps = 2 G M (2 Omega)/c^3 = %.4e, %d radial points; the n = 2 power over flat, less 1, over' \
           ' GR\'s tail 4 pi x^1.5 (= %.4e):' % (name, x, eps, len(lineFor(name)), 4*math.pi*x**1.5)
    for kind in BACKGROUNDS[1:]:
      d = p[kind]/p['flat'] - 1
      ratios[kind].append(d)
      line += ' %s %.5f;' % (kind, d/(4*math.pi*x**1.5))
      rows.append([name, x, kind, '%.12e' % d])
    line += ' the Coulomb wave\'s (l = 2) %.5f' % ((coulomb(2, eps) - 1)/(4*math.pi*x**1.5))
    lines.append(line)
    print(line, flush=True)
  xs = np.array(XS)
  lines += ['', 'the fit over x: (power over flat) - 1 = c1 x + c_{3/2} x^{3/2} + c2 x^2 (+ c_{5/2} x^{5/2}); the tail is'
            ' c_{3/2}, GR\'s 4 pi = %.5f' % (4*math.pi)]
  for kind in BACKGROUNDS[1:]:
    ys = np.array(ratios[kind])
    for powers in ((1, 1.5, 2), (1, 1.5, 2, 2.5), (1.5, 2), (1.5, 2, 2.5)):
      if len(xs) <= len(powers):
        continue
      A = np.vstack([xs**q for q in powers]).T
      c, *_ = np.linalg.lstsq(A, ys, rcond=None)
      got = dict(zip(powers, c))
      miss = np.abs(A @ c - ys).max()/np.abs(ys).max()
      lines.append('  %-12s terms %-18s c1 %s, c_{3/2} %+.4f = %.4f of 4 pi, c2 %+.3f (largest miss %.0e of the'
                   ' largest)' % (kind, ', '.join('%g' % q for q in powers),
                                  '%+.4f' % got[1] if 1 in got else '(none)', got[1.5], got[1.5]/(4*math.pi), got[2],
                                  miss))
  print('\n'.join(lines[-14:]), flush=True)
  with open(os.path.join(folder, 'ratios.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['case', 'x', 'background', 'n = 2 power over flat, less 1'])
    w.writerows(rows)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
