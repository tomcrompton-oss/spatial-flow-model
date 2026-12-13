"""
the waves' next order, step 1 (notes/trace-free-field-design.md, "The waves' next order: a design"): a circular binary
of unequal masses, its field carried on the grid in every mode up to l = LMAX, and the waves it sends out at the orbit's
frequency and three times it

  GR's flux for a circle, to the first order beyond Newton, harmonic by harmonic (x = G M/c^2 a, nu = mu/M):
    n = 1   the current quadrupole and the mass octupole's m = 1      (1 - 4 nu) x (1/36 + 1/8064) = (1 - 4 nu) x 25/896
    n = 3   the mass octupole's m = 3                                 (1 - 4 nu) x 1215/896
    n = 2   the mass quadrupole beyond Newton                         1 + (-107/21 + 55 nu/21) x
  each over F_N = (32/5) G mu^2 a^4 Omega^6/c^5. the n = 1 and n = 3 waves need only Newton's source and orbit, retarded
  across the orbit, so the field as it is should carry them exactly; they vanish for equal masses, which is why no run
  so far has seen them. the n = 2 wave's x term needs the source beyond Newton (step 2), so here it is only reported:
  what the Newtonian source gives on its own

the grid: the fourth experiment's (wave_field_eccentric.py), one harmonic at a time (engine/wave_field.py
harmonicField), with the outgoing wave exact at the edge. on a circle the source turns rigidly, so one moment gives
every harmonic: a scalar's mode m goes as e^{-i m Omega t} (harmonic n = -m), H's as e^{i (2 - m) Omega t}
(n = 2 - m), since H = psi^xx - psi^yy + 2i psi^xy turns with twice the angle, and Q's as e^{i (1 - m) Omega t}, since
Q = psi^xz + i psi^yz turns with the angle once. carried: H, Q, P = psi^xx + psi^yy and Z = psi^zz, in every (l, m)
with l <= LMAX. Q comes only from the cross stress off the orbit's plane (the bodies' momentum flux has none), and an
earlier version left it out: the n = 1 wave then had a gap of 0.11 sqrt(x) of its share, wrongly put down to the
source's reach, and the octupole's and hexadecapole's m = 2 parts were wrong (notes/second-order-waves.md, step W7). the source as before: the bodies' momentum flux, smeared into Gaussians of
width W a, and the field's cross stress (g1 g2 + g2 g1 - delta g1 . g2)/4 pi G; point bodies by Richardson's rule in
W^2, applied to the field at the edge (it is linear in the source), before any power is formed

the reading: each harmonic's TT part on a far sphere and the power it carries, against GR's share above, and against
the exact outgoing solution for the same source

cases: two 1.4-solar-mass bodies (the control: nothing at n = 1 or 3), 1.4 and 0.35 (q = 1/4, 1 - 4 nu = 0.36) at
x = 0.004, 0.002 and 0.001, and 1.4 and 0.14 (q = 1/10, 1 - 4 nu = 0.669) at x = 0.002

the source's reach. the cross stress's n = 1 part falls off only as r^-5, so its moment converges only as 1/R: it has
to reach past a wavelength (199 a at x = 0.001), where the retardation's oscillation ends it. reaches of 120 a and
480 a, in place of 240 a, change nothing at the digits shown

settings (environment): WAVE_SMEARINGS (W, default 0.1,0.05,0.025), WAVE_LMAX (5), WAVE_STEP (the radial step near the
centre, in a: 0.004), WAVE_RINGS (the rings' theta and phi points: 128,256), WAVE_REACH (the source's reach, in a: 240)

writes logs/modelChecks/waveFieldNext_<datetime>/summary.log and harmonics.csv

expected: the n = 3 power over GR's share 1 - 1.48 x; the n = 1 power 1 - 0.14 x; both 1 as x -> 0. the equal masses'
n = 1 and n = 3 zero to rounding

run: python3 studies/wave_field_next.py [cases, comma separated]      (a few minutes on 9 cores)
"""
import csv
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from engine.constants import C, G, MS
from engine.logger import LOG_DIR
from engine.wave_field import Line, harmonicField, exact, amplitudeAtInfinity, harmonic
from wave_field import erf

SMEARINGS = tuple(float(w) for w in os.environ.get('WAVE_SMEARINGS', '0.1,0.05,0.025').split(','))
LMAX = int(os.environ.get('WAVE_LMAX', 5))
STEP = float(os.environ.get('WAVE_STEP', 0.004))
N_THETA, N_PHI = (int(q) for q in os.environ.get('WAVE_RINGS', '128,256').split(','))
SOURCE_REACH = float(os.environ.get('WAVE_REACH', 240))     #the source's reach, in a
WORKERS = min(9, max(1, (os.cpu_count() or 2) - 1))

CASES = {
  'equal 0.002': dict(x=0.002, m1=1.4, m2=1.4),
  'quarter 0.004': dict(x=0.004, m1=1.4, m2=0.35),
  'quarter 0.002': dict(x=0.002, m1=1.4, m2=0.35),
  'quarter 0.001': dict(x=0.001, m1=1.4, m2=0.35),
  'tenth 0.002': dict(x=0.002, m1=1.4, m2=0.14),
}
GR = {1: 25/896, 3: 1215/896}                     #each over (1 - 4 nu) x F_N
GR2 = lambda nu: -107/21 + 55*nu/21                #n = 2's x term, over F_N

#every mode carried, with its harmonic; the still ones (n = 0) radiate nothing and are left out
TURNS = {'H': 2, 'Q': 1, 'P': 0, 'Z': 0}         #how many times each component turns with the angle
MODES = [(c, l, m) for c in 'HQPZ' for l in range(LMAX + 1) for m in range(-l, l + 1) if TURNS[c] - m != 0]
HARM = np.array([TURNS[c] - m for c, l, m in MODES])


def orbitOf(name):
  c = CASES[name]
  m1, m2 = c['m1']*MS, c['m2']*MS
  M = m1 + m2
  a = G*M/(C*C*c['x'])
  Om = math.sqrt(G*M/a**3)
  mu = m1*m2/M
  return dict(m1=m1, m2=m2, M=M, mu=mu, nu=mu/M, a=a, x=c['x'], Om=Om,
              FN=32/5*G*mu*mu*a**4*Om**6/C**5)


def lineFor(name):
  """the radius: STEP a near the centre and under 1.5 STEP a out to a (both bodies are inside a), a 24th of the
  shortest wavelength (at most a/4) far out; the edge 2 a past the source"""
  o = orbitOf(name)
  a = o['a']
  lam = 2*math.pi*C/(np.abs(HARM).max()*o['Om'])
  hIn, hOut = STEP*a, min(0.25*a, lam/24)
  nIn = 200
  while True:
    line = Line(hIn, hOut, nIn, (SOURCE_REACH + 2)*a)
    if line.dr[int(np.searchsorted(line.r, a))] < 1.5*hIn:
      return line
    nIn = int(nIn*1.15)


def source(job):
  """tau's modes on the line at t = 0 (the bodies on the x axis, turning anticlockwise), for smearing W: (W, (modes,
  points)). job: (case, W), or (case, W, line) for a line other than lineFor's"""
  name, W, *given = job
  o = orbitOf(name)
  line = given[0] if given else lineFor(name)
  a, w = o['a'], W*o['a']
  v = o['Om']*a
  pos = np.array([[o['m2']/o['M']*a, 0.0, 0.0], [-o['m1']/o['M']*a, 0.0, 0.0]])
  vel = np.array([[0.0, o['m2']/o['M']*v], [0.0, -o['m1']/o['M']*v]])
  masses = (o['m1'], o['m2'])
  ct, wt = np.polynomial.legendre.leggauss(N_THETA)
  theta = np.arccos(ct)
  phi = 2*math.pi*np.arange(N_PHI)/N_PHI
  T, F = np.meshgrid(theta, phi, indexing='ij')
  n = np.stack([np.sin(T)*np.cos(F), np.sin(T)*np.sin(F), np.cos(T)], axis=-1)
  Y = [np.conj(harmonic(l, m, theta, 0.0))*wt*2*math.pi/N_PHI for _, l, m in MODES]
  out = np.zeros((len(MODES), len(line)), dtype=complex)
  rows = np.nonzero((line.r > 0) & (line.r <= SOURCE_REACH*a))[0]
  norm = (2*math.pi*w*w)**-1.5
  for start in range(0, len(rows), 8):
    idx = rows[start:start + 8]
    X = line.r[idx][:, None, None, None]*n[None]
    comp = {c: np.zeros(X.shape[:3], dtype=complex) for c in 'HQPZ'}
    gs = []
    for b in range(2):
      d = X - pos[b]
      dd = np.einsum('...i,...i->...', d, d)
      vx, vy = vel[b]
      g = np.exp(-dd/(2*w*w))
      rho = masses[b]*norm*g
      comp['H'] += rho*(vx*vx - vy*vy + 2j*vx*vy)
      comp['P'] += rho*(vx*vx + vy*vy)
      dist = np.sqrt(dd)
      share = erf(dist/(math.sqrt(2)*w)) - math.sqrt(2/math.pi)*(dist/w)*g
      gs.append(-G*masses[b]*(share/np.maximum(dist, 1e-300)**3)[..., None]*d)
    g1, g2 = gs
    dot = np.einsum('...i,...i->...', g1, g2)
    t = lambda i, j: (g1[..., i]*g2[..., j] + g2[..., i]*g1[..., j] - (dot if i == j else 0.0))/(4*math.pi*G)
    comp['H'] += t(0, 0) - t(1, 1) + 2j*t(0, 1)
    comp['Q'] += t(0, 2) + 1j*t(1, 2)
    comp['P'] += t(0, 0) + t(1, 1)
    comp['Z'] += t(2, 2)
    spectra = {c: np.fft.fft(f, axis=2) for c, f in comp.items()}
    for i, (c, l, m) in enumerate(MODES):
      out[i, idx] = spectra[c][:, :, m % N_PHI] @ Y[i]
  return W, out


def solve(job):
  """each mode's field at the edge, by the grid and by the exact outgoing solution, and its amplitude at infinity:
  (W, edge grid, edge exact, far grid, far exact), each (modes,)"""
  name, W, sig = job
  o = orbitOf(name)
  line = lineFor(name)
  rE = line.r[-1]
  grid, ex = np.zeros(len(MODES), dtype=complex), np.zeros(len(MODES), dtype=complex)
  for l in range(LMAX + 1):
    for nh in sorted(set(HARM)):
      idx = [i for i, (_, ll, _) in enumerate(MODES) if ll == l and HARM[i] == nh]
      if not idx:
        continue
      k = nh*o['Om']/C
      grid[idx] = harmonicField(l, k, line, sig[idx])[:, -1]
      for i in idx:
        ex[i] = exact(l, k, line, sig[i], rE) if k > 0 else np.conj(exact(l, -k, line, np.conj(sig[i]), rE))
  far = lambda f: np.array([amplitudeAtInfinity(l, HARM[i]*o['Om']/C, rE, f[i]) if HARM[i] > 0 else
                            np.conj(amplitudeAtInfinity(l, -HARM[i]*o['Om']/C, rE, np.conj(f[i])))
                            for i, (_, l, _) in enumerate(MODES)])
  return W, grid, ex, far(grid), far(ex)


def powers(o, far, ls=None):
  """the power each harmonic n > 0 carries (n and -n together), from the modes' amplitudes at infinity (those with
  l in ls): the TT part of r psi on a sphere, G/(2 pi c^5) times the sphere's integral of |d/dt (r psi^TT)|^2"""
  ls = range(LMAX + 1) if ls is None else ls
  nq = 2*LMAX + 6
  ct, wt = np.polynomial.legendre.leggauss(nq)
  th = np.arccos(ct)
  nph = 4*LMAX + 12
  ph = 2*math.pi*np.arange(nph)/nph
  TH, PH = np.meshgrid(th, ph, indexing='ij')
  nv = np.stack([np.sin(TH)*np.cos(PH), np.sin(TH)*np.sin(PH), np.cos(TH)], axis=-1)
  Pr = np.eye(3) - nv[..., :, None]*nv[..., None, :]
  Y = {(l, m): harmonic(l, m, TH, PH) for l in range(LMAX + 1) for m in range(-l, l + 1)}

  def field(c, nh):
    return sum((far[i]*Y[(l, m)] for i, (cc, l, m) in enumerate(MODES) if cc == c and HARM[i] == nh and l in ls),
               np.zeros(TH.shape, dtype=complex))

  out = {}
  for nh in sorted(set(np.abs(HARM))):
    total = 0.0
    for s in (nh, -nh):
      Hf, Hc, Pf, Zf = field('H', s), np.conj(field('H', -s)), field('P', s), field('Z', s)
      Qf, Qc = field('Q', s), np.conj(field('Q', -s))
      psi = np.zeros(TH.shape + (3, 3), dtype=complex)
      psi[..., 0, 0] = (Pf + (Hf + Hc)/2)/2
      psi[..., 1, 1] = (Pf - (Hf + Hc)/2)/2
      psi[..., 0, 1] = psi[..., 1, 0] = (Hf - Hc)/(4j)
      psi[..., 2, 2] = Zf
      psi[..., 0, 2] = psi[..., 2, 0] = (Qf + Qc)/2
      psi[..., 1, 2] = psi[..., 2, 1] = (Qf - Qc)/(2j)
      tt = Pr @ psi @ Pr - 0.5*Pr*np.trace(Pr @ psi, axis1=-2, axis2=-1)[..., None, None]
      dt = 1j*s*o['Om']*tt
      e = G/(2*math.pi*C**5)*np.sum(np.abs(dt)**2, axis=(-2, -1))
      total += float(np.sum(wt[:, None]*(2*math.pi/nph)*e))
    out[nh] = total
  return out


def main():
  names = [n.strip() for n in sys.argv[1].split(',')] if len(sys.argv) > 1 else list(CASES)
  folder = os.path.join(LOG_DIR, 'modelChecks', 'waveFieldNext_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['the waves\' next order, step 1: a circular binary of unequal masses, its field carried in every mode to'
           ' l = %d, and the waves at once, twice and three times the orbit\'s frequency' % LMAX,
           'integrators: each harmonic of the wave equation by differences of fourth order along a stretched radius'
           ' (engine/wave_field.py harmonicField), %.4g a near the centre, under 1.5 times that out to a, a 24th of the'
           ' shortest wavelength (at most a/4) far out, the edge at %g a with the outgoing wave exact there; the'
           ' source on Newton\'s circle at one moment (it turns rigidly), its modes by quadrature on %d x %d rings;'
           ' point bodies by Richardson\'s rule in W^2 from W = %s, on the field at the edge'
           % (STEP, SOURCE_REACH + 2, N_THETA, N_PHI, ', '.join('%g' % w for w in SMEARINGS)),
           'GR\'s shares: n = 1 (1 - 4 nu) x 25/896, n = 3 (1 - 4 nu) x 1215/896, n = 2 1 + (-107/21 + 55 nu/21) x, each'
           ' over F_N = (32/5) G mu^2 a^4 Omega^6/c^5', '']
  print('\n'.join(lines), flush=True)
  rich = lambda f, g: (4*g - f)/3
  pairs = list(zip(SMEARINGS[:-1], SMEARINGS[1:]))
  table = []
  gaps = {}
  with Pool(min(WORKERS, len(SMEARINGS))) as pool:
    for name in names:
      o = orbitOf(name)
      line = lineFor(name)
      sig = dict(pool.map(source, [(name, W) for W in SMEARINGS]))
      got = {r[0]: r[1:] for r in pool.map(solve, [(name, W, sig[W]) for W in SMEARINGS])}
      worst = max(np.max(np.abs(got[W][0] - got[W][1]))/np.max(np.abs(got[W][1])) for W in SMEARINGS)
      k = (1 - 4*o['nu'])*o['x']*o['FN']
      lines.append('%s: %g + %g solar masses, x = G M/c^2 a = %g, nu = %.6f, 1 - 4 nu = %.6f, a = %.6g km, %d radial'
                   ' points' % (name.upper(), o['m1']/MS, o['m2']/MS, o['x'], o['nu'], 1 - 4*o['nu'], o['a']/1e3,
                                len(line)))
      lines.append('  the grid against the exact outgoing solution at the edge, every mode: %.1e of the largest' % worst)
      for W0, W1 in pairs:
        p = powers(o, rich(got[W0][2], got[W1][2]))
        px = powers(o, rich(got[W0][3], got[W1][3]))
        p3 = powers(o, rich(got[W0][2], got[W1][2]), ls=range(4))
        row = '  W = %g and %g: n = 2 over F_N %.7f, its x term %+.4f (GR, with the source beyond Newton: %+.4f);' % (
          W0, W1, p[2]/o['FN'], (p[2]/o['FN'] - 1)/o['x'], GR2(o['nu']))
        if 1 - 4*o['nu'] > 1e-9:
          row += ' n = 1 over GR\'s share %.6f, n = 3 %.6f (exact solution: %.6f, %.6f; from l <= 3 only: %.6f, %.6f)' \
                 % (p[1]/(k*GR[1]), p[3]/(k*GR[3]), px[1]/(k*GR[1]), px[3]/(k*GR[3]), p3[1]/(k*GR[1]),
                    p3[3]/(k*GR[3]))
        else:
          row += ' n = 1 and 3 over the n = 2 power: %.1e, %.1e (none expected)' % (p[1]/p[2], p[3]/p[2])
        lines.append(row)
        if 1 - 4*o['nu'] > 1e-9 and (W0, W1) == pairs[-1] and name.startswith('quarter'):
          gaps[o['x']] = (p[1]/(k*GR[1]) - 1, p[3]/(k*GR[3]) - 1)
        for nh, q in sorted(p.items()):
          table.append([name, '%g' % W0, '%g' % W1, nh, '%.9e' % q, '%.9e' % px[nh], '%.9e' % (q/o['FN'])])
      print('\n'.join(lines[-2 - len(pairs):]), flush=True)
  if len(gaps) >= 3:
    xs = np.array(sorted(gaps))
    g1, g3 = np.array([gaps[x][0] for x in xs]), np.array([gaps[x][1] for x in xs])
    fit = lambda cols, g: np.linalg.lstsq(np.vstack(cols).T, g, rcond=None)
    (A, B), *_ = fit([np.sqrt(xs), xs], g1)
    (c0, c1), *_ = fit([np.ones_like(xs), xs], g1)
    (d0, d1), *_ = fit([np.ones_like(xs), xs], g3)
    lines += ['', 'the quarter-mass cases, over GR\'s share less 1, against x (the finest smearing pair):',
              '  n = 3: %+.3e %+.4f x (largest miss %.0e): GR\'s share as x -> 0' %
              (d0, d1, np.abs(d0 + d1*xs - g3).max()),
              '  n = 1: %+.3e %+.4f x (largest miss %.0e): GR\'s share as x -> 0; as %+.4f sqrt(x) %+.4f x instead'
              ' (largest miss %.0e) the sqrt(x) term is nil' %
              (c0, c1, np.abs(c0 + c1*xs - g1).max(), A, B, np.abs(A*np.sqrt(xs) + B*xs - g1).max())]
    print('\n'.join(lines[-3:]), flush=True)
  with open(os.path.join(folder, 'harmonics.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['case', 'W0', 'W1', 'n', 'the grid\'s power (W)', 'the exact solution\'s (W)', 'the grid\'s over F_N'])
    w.writerows(table)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
