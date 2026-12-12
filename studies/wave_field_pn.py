"""
the waves' next order, step 2 (notes/trace-free-field-design.md, "The waves' next order: a design"): the n = 2 wave of a
circular binary to the first order beyond Newton, against GR's

  F_2/F_N = 1 + (-107/21 + 55 nu/21) x,      x = (G M Omega/c^3)^(2/3)

the route. at this order the mass quadrupole that radiates is Blanchet and Damour's

  I_ij = integral x^<ij> sigma + (1/14c^2) d^2/dt^2 integral r^2 x^<ij> sigma - (20/21c^2) d/dt integral x^<ijk> sigma_k

with sigma = (T^00 + T^ii)/c^2 and sigma_i = T^0i/c the bodies' (compact: the field's own energy and stress enter only
at the order after). for two bodies sigma is each body's mass times 1 + (3/2) v^2/c^2 - G m_other/(r c^2), and the
bodies are on EIH's circle, Omega^2 = (G M/r^3) [1 - (3 - nu) G M/c^2 r] in harmonic coordinates. GR's x term then
splits into four parts, each checked here on its own:

  the orbit        r for a given Omega (EIH's, not Newton's)                    -4 + 4 nu/3
  the energies     the bodies' kinetic and potential energy in sigma            1 - 5 nu
  the retardation  the first term: the source's size against the wavelength    -(4/7)(1 - 3 nu)
  the momentum     the last term                                                 -(32/21)(1 - 3 nu)
                                                                         sum    -107/21 + 55 nu/21

on the grid. sigma (the bodies smeared into Gaussians of width W a) is carried as a field, psi'' ... = -4 pi sigma, by
its wave equation, one harmonic at a time (engine/wave_field.py harmonicField), and its l = 2, n = 2 wave read far away.
the wave equation's own retardation, sigma's l = 2 part weighted by j_2(kr) = (kr)^2/15 [1 - (kr)^2/14 + ...], is the
first two terms of I_ij: the retardation term is the grid's, not put in. the momentum's term is taken from the bodies
directly (at this order it needs no retardation). point bodies by Richardson's rule in W^2

why this cannot part from GR: at this order the source needs only the near zone's metric to the first order beyond
Newton and EIH's motion, which the model has and which are GR's. what the model adds of its own is the far zone, the
tail (wave_field_tail.py). where its space differs from GR's, the trace-free part that is zero in the model's near
zone, is the order after this

cases: masses 1.4 + 1.4 (nu = 1/4), 1.4 + 0.35 (0.16), 1.4 + 0.14 (0.083), each at x = 0.004, 0.002, 0.001

settings (environment): WAVE_SMEARINGS (0.1,0.05), WAVE_STEP (0.004 a), WAVE_RINGS (128,256)

writes logs/modelChecks/waveFieldPN_<datetime>/summary.log

expected: each part's x term as above, and the sum GR's, to a few x (the order after), the gap halving with x

run: python3 studies/wave_field_pn.py      (about a minute)
"""
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
from engine.constants import C, G, MS
from engine.logger import LOG_DIR
from engine.wave_field import Line, harmonicField, exact, amplitudeAtInfinity, harmonic, simpson

SMEARINGS = tuple(float(w) for w in os.environ.get('WAVE_SMEARINGS', '0.1,0.05').split(','))
STEP = float(os.environ.get('WAVE_STEP', 0.004))
N_THETA, N_PHI = (int(q) for q in os.environ.get('WAVE_RINGS', '128,256').split(','))
MASSES = ((1.4, 1.4), (1.4, 0.35), (1.4, 0.14))
XS = (0.004, 0.002, 0.001)
M_MODE = -2                         #the scalar mode that goes as e^{2 i Omega t}: the n = 2 wave
C22 = 0.25*math.sqrt(15/(2*math.pi))
Q = C22*np.array([[1, 1j, 0], [1j, -1, 0], [0, 0, 0]])      #r^2 conj(Y_2,-2) = x . Q . x


def orbit(m1, m2, x, eih=True):
  """the circle at x: Omega from x, r from EIH's relation (or Newton's), the bodies' places and velocities about the
  centre of mass (on the x axis at t = 0, turning anticlockwise; at this order a circle's centre of mass is Newton's)"""
  M = m1 + m2
  nu = m1*m2/M**2
  Om = x**1.5*C**3/(G*M)
  gam = x
  for _ in range(50):
    gam = (G*M*Om/C**3)**(2/3)*(1 - (3 - nu)*gam)**(-1/3) if eih else x
  r = G*M/(C*C*gam)
  pos = np.array([[m2/M*r, 0, 0], [-m1/M*r, 0, 0]])
  vel = np.array([[0, m2/M*r*Om, 0], [0, -m1/M*r*Om, 0]])
  return dict(M=M, nu=nu, Om=Om, r=r, pos=pos, vel=vel, mu=m1*m2/M)


def weights(m1, m2, o, energies):
  """sigma's mass for each body: m (Newton) or m [1 + (3/2) v^2/c^2 - G m_other/(r c^2)]"""
  ms = np.array([m1, m2])
  if not energies:
    return ms
  v2 = np.sum(o['vel']**2, axis=1)
  return ms*(1 + 1.5*v2/C**2 - G*ms[::-1]/(o['r']*C**2))


def lineFor(o):
  a = o['r']
  lam = 2*math.pi*C/(2*o['Om'])
  hIn, hOut = STEP*a, min(0.25*a, lam/24)
  nIn = 200
  while True:
    line = Line(hIn, hOut, nIn, 4*a)
    if line.dr[int(np.searchsorted(line.r, a))] < 1.5*hIn:
      return line
    nIn = int(nIn*1.15)


def sigmaMode(o, mass, W, line):
  """sigma's (2, -2) mode on the line, the bodies smeared into Gaussians of width W r"""
  w = W*o['r']
  ct, wt = np.polynomial.legendre.leggauss(N_THETA)
  theta = np.arccos(ct)
  phi = 2*math.pi*np.arange(N_PHI)/N_PHI
  T, F = np.meshgrid(theta, phi, indexing='ij')
  n = np.stack([np.sin(T)*np.cos(F), np.sin(T)*np.sin(F), np.cos(T)], axis=-1)
  Y = np.conj(harmonic(2, M_MODE, theta, 0.0))*wt*2*math.pi/N_PHI
  out = np.zeros(len(line), dtype=complex)
  rows = np.nonzero((line.r > 0) & (line.r <= 3*o['r']))[0]
  norm = (2*math.pi*w*w)**-1.5
  for start in range(0, len(rows), 16):
    idx = rows[start:start + 16]
    X = line.r[idx][:, None, None, None]*n[None]
    s = sum(mass[b]*norm*np.exp(-np.sum((X - o['pos'][b])**2, axis=-1)/(2*w*w)) for b in range(2))
    out[idx] = np.fft.fft(s, axis=2)[:, :, M_MODE % N_PHI] @ Y
  return out


def moments(o, mass, line):
  """sigma's l = 2 moment, integral r^2 conj(Y_2,-2) sigma, read from the grid's far wave (with the wave equation's
  retardation) and by the exact outgoing solution's, and taken directly (instantaneous): for each smearing"""
  k = 2*o['Om']/C
  out = {}
  for W in SMEARINGS:
    sig = sigmaMode(o, mass, W, line)
    f = harmonicField(2, k, line, sig)[0, -1]
    fx = exact(2, k, line, sig, line.r[-1])
    ret = lambda q: amplitudeAtInfinity(2, k, line.r[-1], q)*15/(k*k*(-4*math.pi))    #A = -4 pi integral j_2 sigma r^2
    out[W] = (ret(f), ret(fx), simpson(sig*line.r**4, line, len(line)))
  rich = lambda a, b: (4*b - a)/3
  W0, W1 = SMEARINGS[-2], SMEARINGS[-1]
  return tuple(rich(out[W0][i], out[W1][i]) for i in range(3))


def momentum(o, m1, m2):
  """-(20/21c^2) d/dt of integral x^<ijk> sigma_k, its (2, -2) part, for point bodies: d/dt -> 2 i Omega (the mode goes as
  e^{2 i Omega t}), and x^<ijk> sigma_k's l = 2 part, x_k (x . Q . x) - (2/5) r^2 (Q x)_k"""
  tot = 0j
  for mass, x, v in zip((m1, m2), o['pos'], o['vel']):
    w = x*(x @ Q @ x) - 0.4*(x @ x)*(Q @ x)
    tot += mass*(w @ v)
  return -(20/(21*C*C))*(2j*o['Om'])*tot


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'waveFieldPN_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['the n = 2 wave of a circular binary to the first order beyond Newton, from the bodies\' sigma carried on the'
           ' grid (Blanchet and Damour\'s mass quadrupole), against GR\'s 1 + (-107/21 + 55 nu/21) x',
           'integrators: sigma\'s n = 2 harmonic by its wave equation, differences of fourth order along a stretched'
           ' radius (engine/wave_field.py harmonicField), %.4g a near the centre, the edge at 4 a with the outgoing'
           ' wave exact there; sigma\'s modes by quadrature on %d x %d rings; point bodies by Richardson\'s rule in'
           ' W^2 from W = %s; the momentum\'s term from the point bodies; EIH\'s circle in harmonic coordinates'
           % (STEP, N_THETA, N_PHI, ', '.join('%g' % w for w in SMEARINGS)), '']
  parts = [('the orbit', -4.0, lambda nu: -4 + 4*nu/3), ('the energies', None, lambda nu: 1 - 5*nu),
           ('the retardation', None, lambda nu: -4/7*(1 - 3*nu)), ('the momentum', None, lambda nu: -32/21*(1 - 3*nu))]
  for m1s, m2s in MASSES:
    m1, m2 = m1s*MS, m2s*MS
    nu = m1*m2/(m1 + m2)**2
    lines.append('%g + %g solar masses, nu = %.6f: each part\'s x term (F_2/F_N - 1 over x, step by step), and GR\'s'
                 % (m1s, m2s, nu))
    gaps = {name: [] for name, _, _ in parts}
    totals, grid_exact = [], []
    for x in XS:
      newton = orbit(m1, m2, x, eih=False)
      MN = newton['mu']*newton['r']**2*C22                 #Newton's point bodies, instantaneous
      o = orbit(m1, m2, x)
      line = lineFor(o)
      plain = moments(o, weights(m1, m2, o, False), line)
      full = moments(o, weights(m1, m2, o, True), line)
      mom = momentum(o, m1, m2)
      steps = [plain[2], full[2], full[0], full[0] + mom]       #orbit; + energies; + retardation (the grid's); + momentum
      ratio = [abs(s/MN)**2 for s in steps]
      prev = 1.0
      for (name, _, _), q in zip(parts, ratio):
        gaps[name].append((q - prev)/x)
        prev = q
      totals.append((ratio[-1] - 1)/x)
      grid_exact.append(abs(full[0]/full[1] - 1))
    for name, _, gr in parts:
      g = gaps[name]
      lines.append('  %-16s %s   extrapolated to x = 0: %+.5f, GR\'s %+.5f' % (
        name, '  '.join('x = %g: %+.5f' % (x, q) for x, q in zip(XS, g)), 2*g[-1] - g[-2], gr(nu)))
    gr = -107/21 + 55*nu/21
    lines.append('  %-16s %s   extrapolated to x = 0: %+.5f, GR\'s %+.5f (%.6f of it)' % (
      'the sum', '  '.join('x = %g: %+.5f' % (x, q) for x, q in zip(XS, totals)), 2*totals[-1] - totals[-2], gr,
      (2*totals[-1] - totals[-2])/gr))
    lines.append('  the grid against the exact outgoing solution for the same sigma: %.1e' % max(grid_exact))
    print('\n'.join(lines[-7:]), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
