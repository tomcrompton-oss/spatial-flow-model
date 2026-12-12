"""
a binary's gravitational waves carried by their own wave equation on a grid (engine/wave_field.py): the first
experiment of notes/trace-free-field-design.md. until this the model put the far wave in by the quadrupole formula
(engine/radiation.py BinaryWave); here space's wave part is stepped forward in time from its source, and the formula
is what it is checked against

the field: GR's trace-reversed perturbation in harmonic form, each Cartesian component obeying
(1/c^2) h'' - laplacian h = (16 pi G/c^4) tau (engine/wave_source.py derives it in the model's slicing; the flow drops
out of its trace-free part). written as h = (4G/c^4) psi, psi = integral tau_ret/|x - x'|. tau is the bodies' momentum
flux, sum m v v, plus the field's stress (g1 g2 + g2 g1 - delta g1 . g2)/4 pi G - the cross term, half of a circular
binary's wave (wave_source.py). for a binary in the plane z = 0, three combinations are carried, each in the azimuthal
modes that radiate at twice the orbit's frequency:

  H = psi_xx - psi_yy + 2i psi_xy    m = 0 (a binary turning at Omega makes H(x, t) = e^{2i Omega t} H(turned x, 0),
                                     so its m-th part goes as e^{i(2 - m) Omega t}: m = 0 radiates at 2 Omega)
  P = psi_xx + psi_yy, Z = psi_zz    m = 2 (each goes as e^{-i m Omega t})

with l = 0, 2, 4 for H and l = 2, 4 for P and Z (l + m even: the binary is the same either side of its plane). at the
leading order H is the whole wave and goes out alike in every direction (h_ij = (2G/c^4 r) Q''_ij is the same for every
direction before the TT part is taken); P and Z's waves are of the next order (the source's size over the wavelength,
squared)

the bodies: two neutron stars (1.4 solar masses each) on Newton's circle at x = (G M Omega)^(2/3)/c^2, each smeared
into a Gaussian of width W a (a the separation) so that the source has no points; tau's modes are taken by quadrature on
rings at each radius of the grid (Gauss-Legendre in theta, even in phi) and then turned on smoothly over three wave
periods. the smeared bodies are held rigid with no stress of their own against the other's tide, so their source keeps
its conservation law only to order W^2: its integral is (1/2) Q'' times 1 - 3.1 W^2 (0.969 at W = 0.1). the point
bodies' wave is taken by Richardson's rule from W = 0.1 and 0.05 on the finer grid, A = (4 A(0.05) - A(0.1))/3

cases:
  smooth           step zero, the grid alone: a smooth source (a Gaussian of width a/2 times r^l, in l = 0 and 2) at
                   x = 0.01's frequency, against the exact outgoing solution
  binary           x = 0.01, W = 0.1, the grid's steps 0.025 a near the centre and 0.75 a far out (41 points a
                   wavelength), edge at 16 wavelengths (a sponge over the last 4), read at 4 wavelengths
  finer            the same with both steps halved (and the time step with them)
  narrower         the finer grid with W = 0.05
  edge out         the edge at 24 wavelengths
  no cross stress  the control: the bodies' momentum flux alone - the wave should be half
  x = 0.0025       a wider orbit: what is left against the quadrupole formula should be four times smaller

each is read after 44 wave periods (past every reflection of the start), averaged over the last period, and compared
with (a) the exact outgoing solution for the same source, mode by mode (the grid's error), and (b) the quadrupole
formula, for H's far amplitude (l = 0) and for the power, (32/5) G mu^2 a^4 Omega^6/c^5, from all the modes taken out to
infinity along their outgoing solutions and projected TT

writes logs/modelChecks/waveField_<datetime>/: summary.log, modes.csv (each case's far amplitudes) and, for the viewer,
the wave's strain in the orbital plane as waveField.backgrounds.json over the two bodies' paths

run: python3 studies/wave_field.py [cases separated by commas]     (all by default: about 20 minutes on 7 cores)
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
from engine.wave_field import Line, WaveField, exact, amplitudeAtInfinity, harmonic

M1 = M2 = 1.4*MS
H_MODES = [(0, 0), (2, 0), (4, 0)]
PZ_MODES = [(2, 2), (4, 2)]
RAMP, RUN, READ = 3, 44, 4          #wave periods: the source turned on; the run; the reading radius in wavelengths
N_THETA, N_PHI, SOURCE_REACH = 96, 192, 30.0     #the rings for tau's modes, out to SOURCE_REACH a

CASES = {
  'smooth': dict(x=0.01, smooth=True),
  'binary': dict(x=0.01),
  'finer': dict(x=0.01, fine=2),
  'narrower': dict(x=0.01, fine=2, W=0.05),
  'edge out': dict(x=0.01, edge=24),
  'no cross stress': dict(x=0.01, cross=False),
  'x = 0.0025': dict(x=0.0025),
}


def orbit(x, m1=M1, m2=M2):
  """a, Omega and mu for the circle at x"""
  M = m1 + m2
  a = G*M/(C*C*x)
  return a, math.sqrt(G*M/a**3), m1*m2/M


def erf(z):
  """Abramowitz and Stegun 7.1.26 (to 1.5e-7), for arrays z >= 0"""
  t = 1/(1 + 0.3275911*z)
  return 1 - t*(0.254829592 + t*(-0.284496736 + t*(1.421413741 + t*(-1.453152027 + t*1.061405429))))*np.exp(-z*z)


def stress(X, a, Omega, W, cross=True, m1=M1, m2=M2):
  """tau's H, P and Z at the points X (n, 3) at t = 0: the bodies on the x axis about their centre of mass, the first
  at +a m2/M, moving along +y, the second at -a m1/M"""
  w = W*a
  out = np.zeros((3, len(X)), dtype=complex)
  gs = []
  for m, share in ((m1, m2/(m1 + m2)), (m2, -m1/(m1 + m2))):
    z = np.array([share*a, 0.0, 0.0])
    v = np.array([0.0, share*Omega*a, 0.0])
    d = X - z
    r = np.sqrt(np.einsum('ij,ij->i', d, d))
    rho = m*(2*math.pi*w*w)**-1.5*np.exp(-r*r/(2*w*w))
    out[0] += rho*(v[0]**2 - v[1]**2 + 2j*v[0]*v[1])
    out[1] += rho*(v[0]**2 + v[1]**2)
    share = erf(r/(math.sqrt(2)*w)) - math.sqrt(2/math.pi)*(r/w)*np.exp(-r*r/(2*w*w))
    gs.append(-G*m*share[:, None]*d/np.maximum(r, 1e-300)[:, None]**3)
  if cross:
    g1, g2 = gs
    dot = np.einsum('ij,ij->i', g1, g2)
    t = lambda i, j: (g1[:, i]*g2[:, j] + g2[:, i]*g1[:, j] - (dot if i == j else 0.0))/(4*math.pi*G)
    out[0] += t(0, 0) - t(1, 1) + 2j*t(0, 1)
    out[1] += t(0, 0) + t(1, 1)
    out[2] += t(2, 2)
  return out


def sourceModes(line, a, Omega, W, cross, m1=M1, m2=M2):
  """tau's modes at each of the line's radii: (H's for H_MODES, P's and Z's for PZ_MODES), each (modes, points)"""
  ct, wt = np.polynomial.legendre.leggauss(N_THETA)
  theta = np.arccos(ct)
  phi = 2*math.pi*np.arange(N_PHI)/N_PHI
  T, F = np.meshgrid(theta, phi, indexing='ij')
  weight = (wt[:, None]*np.full(N_PHI, 2*math.pi/N_PHI)[None, :]).ravel()
  n = np.column_stack([(np.sin(T)*np.cos(F)).ravel(), (np.sin(T)*np.sin(F)).ravel(), np.cos(T).ravel()])
  Y = {(l, m): np.conj(harmonic(l, m, T, F)).ravel() for l, m in H_MODES + PZ_MODES}
  H = np.zeros((len(H_MODES), len(line)), dtype=complex)
  P = np.zeros((len(PZ_MODES), len(line)), dtype=complex)
  Z = np.zeros_like(P)
  for i, r in enumerate(line.r):
    if r == 0 or r > SOURCE_REACH*a:
      continue
    h, p, z = stress(r*n, a, Omega, W, cross, m1, m2)
    for k, mode in enumerate(H_MODES):
      H[k, i] = np.sum(weight*h*Y[mode])
    for k, mode in enumerate(PZ_MODES):
      P[k, i] = np.sum(weight*p*Y[mode])
      Z[k, i] = np.sum(weight*z*Y[mode])
  return H, P, Z


def run(name, opts=None):
  """one case: (name, its results); opts in place of CASES[name] for a case of another study's"""
  opts = CASES[name] if opts is None else opts
  x = opts['x']
  m1, m2 = opts.get('m1', M1), opts.get('m2', M2)
  a, Omega, mu = orbit(x, m1, m2)
  omega = 2*Omega
  k = omega/C
  lam = 2*math.pi/k
  fine = opts.get('fine', 1)
  line = Line(0.025*a/fine, 0.75*a/opts.get('fineFar', fine), opts.get('inner', 40*fine), opts.get('edge', 16)*lam)
  if opts.get('smooth'):
    modes = [(0, 0), (2, 0)]
    sources = np.array([np.exp(-line.r**2/(2*(a/2)**2))*(line.r/a)**l for l, _ in modes]).astype(complex)
    freq = np.full(len(modes), omega)
  else:
    H, P, Z = sourceModes(line, a, Omega, opts.get('W', 0.1), opts.get('cross', True), m1, m2)
    modes = H_MODES + PZ_MODES + PZ_MODES
    sources = np.concatenate([H, P, Z])
    freq = np.array([omega]*len(H_MODES) + [-omega]*(2*len(PZ_MODES)))
    if opts.get('extra'):
      more, extra, sign = opts['extra'](line, a, Omega, opts.get('W', 0.1), m1, m2)
      modes = modes + more
      sources = np.concatenate([sources, extra])
      freq = np.concatenate([freq, omega*np.asarray(sign, dtype=float)])
  ramp = lambda t: 1.0 if t > RAMP*lam/C else math.sin(math.pi*t*C/(2*RAMP*lam))**2
  field = WaveField(line, modes, lambda t: sources*np.exp(1j*freq*t)[:, None]*ramp(t), 4*lam)
  dt = 0.4*line.hIn/C
  end = opts.get('run', RUN)*lam/C
  r = READ*lam
  reads = []
  while field.t < end:
    field.step(dt)
    if field.t > end - lam/C:
      reads.append(field.read(r)*np.exp(-1j*freq*field.t))
  A = np.mean(reads, axis=0)
  rows = []
  for i, (l, m) in enumerate(modes):
    if freq[i] > 0:
      ex = exact(l, k, line, sources[i], r)
      far = amplitudeAtInfinity(l, k, r, A[i])
    else:
      ex = np.conj(exact(l, k, line, np.conj(sources[i]), r))
      far = np.conj(amplitudeAtInfinity(l, k, r, np.conj(A[i])))
    rows.append((l, m, A[i], ex, far))
  final = field.u.copy()
  return name, dict(x=x, a=a, Omega=Omega, mu=mu, rows=rows, points=len(line), dt=dt, line=line, final=final,
                    modes=modes, end=field.t)


def power(rows, Omega):
  """the waves' power from the far amplitudes of H, P and Z (G/(2 pi c^5) times the sphere's average of |r psi'^TT|^2,
  integrated over directions and a period)"""
  nH, nP = len(H_MODES), len(PZ_MODES)
  far = [row[4] for row in rows]
  ct, wt = np.polynomial.legendre.leggauss(24)
  theta = np.arccos(ct)
  phis = 2*math.pi*np.arange(48)/48
  total = 0.0
  for tau in 2*math.pi/(2*Omega)*np.arange(8)/8:
    for th, w in zip(theta, wt):
      for ph in phis:
        rH = sum(far[i]*harmonic(l, 0, th, 0.0)*2j*Omega*np.exp(2j*Omega*tau) for i, (l, _) in enumerate(H_MODES))
        rP = sum(2*np.real(far[nH + i]*harmonic(l, 2, th, ph)*(-2j*Omega)*np.exp(-2j*Omega*tau))
                 for i, (l, _) in enumerate(PZ_MODES))
        rZ = sum(2*np.real(far[nH + nP + i]*harmonic(l, 2, th, ph)*(-2j*Omega)*np.exp(-2j*Omega*tau))
                 for i, (l, _) in enumerate(PZ_MODES))
        A = np.array([[(rP + rH.real)/2, rH.imag/2, 0.0], [rH.imag/2, (rP - rH.real)/2, 0.0], [0.0, 0.0, rZ]])
        n = np.array([math.sin(th)*math.cos(ph), math.sin(th)*math.sin(ph), math.cos(th)])
        Pr = np.eye(3) - np.outer(n, n)
        tt = Pr @ A @ Pr - 0.5*Pr*np.trace(Pr @ A)
        total += w*(2*math.pi/48)*np.sum(tt*tt)/8
  return G/(2*math.pi*C**5)*total


def plane(res, X, Y):
  """h+ in the orbital plane at the end of the run, for a wave going straight out: (h_ee - h_zz)/2, e across the
  direction from the centre; h = 4G/c^4 psi"""
  field = WaveField.__new__(WaveField)
  field.line = res['line']
  rs = np.hypot(X, Y)
  phi = np.arctan2(Y, X)
  prof = field.profile(rs.ravel(), res['final'])
  nH, nP = len(H_MODES), len(PZ_MODES)
  ph = phi.ravel()
  Hv = sum(prof[i]*harmonic(l, 0, math.pi/2, 0.0) for i, (l, _) in enumerate(H_MODES))
  Pv = sum(2*np.real(prof[nH + i]*harmonic(l, 2, math.pi/2, ph)) for i, (l, _) in enumerate(PZ_MODES))
  Zv = sum(2*np.real(prof[nH + nP + i]*harmonic(l, 2, math.pi/2, ph)) for i, (l, _) in enumerate(PZ_MODES))
  ex, ey = -np.sin(ph), np.cos(ph)
  xx, yy, xy = (Pv + Hv.real)/2, (Pv - Hv.real)/2, Hv.imag/2
  hee = ex*ex*xx + 2*ex*ey*xy + ey*ey*yy
  return (4*G/C**4*(hee - Zv)/2).reshape(np.shape(X))


def viewer(folder, res):
  """the two bodies' paths over two orbits from the run's end, and the wave's strain in the plane round them (the
  pattern turns with the bodies)"""
  from two_body_escapes import writeViewerFiles
  from engine.backgrounds import Backgrounds, Frame, polar, LOG_LINE
  name = 'waveField'
  a, Omega, T0 = res['a'], res['Omega'], res['end']
  P = 2*math.pi/Omega
  ts = np.linspace(0, 2*P, 400)
  made = []
  for k, (sign, colour) in enumerate(((1.0, '#2a78d6'), (-1.0, '#eb6834'))):
    path = os.path.join(folder, 'body %d.csv' % (k + 1))
    with open(path, 'w') as f:
      f.write('t,pos_x,pos_y\n')
      for t in ts:
        ang = Omega*(T0 + t)
        f.write('%.9g,%.9g,%.9g\n' % (t, sign*a/2*math.cos(ang), sign*a/2*math.sin(ang)))
    with open(path[:-4] + '.log', 'w') as f:
      f.write('neutron star %d of two (1.4 solar masses each) on a circle at x = %g, a = %.4g km, after the wave has '
              'filled the grid\n%s %s.backgrounds.json\n' % (k + 1, res['x'], a/1e3, LOG_LINE, name))
    made.append((path, colour))
  bg = Backgrounds()
  b = bg.add("The wave's strain",
             'The strain h+ of the binary\'s gravitational waves in its own plane, carried by their wave equation on a '
             'grid from the bodies\' stress (studies/wave_field.py), at its true size. It is the stretching across the '
             'direction away from the binary, for a wave going straight out. Within about a wavelength of the bodies '
             'it is the field in the harmonic form of general relativity, not the model\'s space, which has no '
             'trace-free part at the first order beyond Newton. The pattern turns with the bodies.')
  lam = math.pi*C/Omega
  frame = Frame(np.linspace(0, 2*P, 129), angle=Omega*np.linspace(0, 2*P, 129))
  b.scalar('h+', lambda X, Y, t: plane(res, X, Y), polar(0.3*a, 3*lam, 160, 128), times=(0.0,), frame=frame)
  bg.write(os.path.join(folder, name + '.backgrounds.json'))
  writeViewerFiles(folder, name, made, preferences={'showFlow': True, 'showBodies': False})


def main():
  args = sys.argv[1:]
  names = [n.strip() for n in args[0].split(',')] if args else list(CASES)
  folder = os.path.join(LOG_DIR, 'modelChecks', 'waveField_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  with Pool(min(7, len(names))) as pool:
    results = dict(pool.map(run, names))
  lines = ['integrator: the method of lines, differences of fourth order along a stretched radius, Runge-Kutta\'s rule'
           ' in time at 0.4 of the smallest radial step over c; the source turned on over %d wave periods, run for %d,'
           ' read at %d wavelengths and averaged over the last period; Sommerfeld\'s condition at the edge behind a'
           ' sponge 4 wavelengths wide; tau\'s modes by quadrature on %d x %d rings out to %g a'
           % (RAMP, RUN, READ, N_THETA, N_PHI, SOURCE_REACH)]
  rowsOut = []
  for name in names:
    res = results[name]
    x, a, Omega, mu = res['x'], res['a'], res['Omega'], res['mu']
    lines.append('%s: x = %g, a = %.4g km, %d radial points, time step %.3g s' % (name, x, a/1e3, res['points'],
                                                                                 res['dt']))
    for i, (l, m, A, ex, far) in enumerate(res['rows']):
      which = 'H' if name == 'smooth' or i < len(H_MODES) else ('P' if i < len(H_MODES) + len(PZ_MODES) else 'Z')
      if ex == 0:
        lines.append('  %s, l %d m %d: no source' % (which, l, m))
      else:
        lines.append('  %s, l %d m %d: grid against the exact outgoing solution: amplitude %+.2e, phase %+.2e rad'
                     % (which, l, m, abs(A/ex) - 1, np.angle(A/ex)))
      rowsOut.append([name, l, m, '%.8e' % far.real, '%.8e' % far.imag])
    if name != 'smooth':
      want = -2*math.sqrt(4*math.pi)*Omega**2*mu*a*a        #r f_00 of H at infinity, by the quadrupole formula
      far0 = res['rows'][0][4]
      nH = len(H_MODES)
      lines.append('  H\'s far amplitude (l = 0) over the quadrupole formula\'s: %.6f, phase %+.2e rad; P\'s and Z\'s'
                   ' largest over it: %.1e, %.1e' % (abs(far0/want), np.angle(far0/want),
                                                    max(abs(row[4]) for row in res['rows'][nH:nH + 2])/abs(want),
                                                    max(abs(row[4]) for row in res['rows'][nH + 2:])/abs(want)))
      quad = 32/5*G*mu*mu*a**4*Omega**6/C**5
      lines.append('  power over the quadrupole formula\'s (%.4e W): %.6f' % (quad, power(res['rows'], Omega)/quad))
    print('\n'.join(lines[-len(res['rows']) - (1 if name == 'smooth' else 3):]), flush=True)
  if 'finer' in results and 'narrower' in results:
    lines.append('point bodies, by Richardson\'s rule in W^2 from finer (W = 0.1) and narrower (W = 0.05):')
    res = results['finer']
    want = -2*math.sqrt(4*math.pi)*res['Omega']**2*res['mu']*res['a']**2
    rows = [(l, m, A, ex, (4*far2 - far1)/3) for (l, m, A, ex, far1), (_, _, _, _, far2)
            in zip(results['finer']['rows'], results['narrower']['rows'])]
    quad = 32/5*G*res['mu']**2*res['a']**4*res['Omega']**6/C**5
    lines.append('  H\'s far amplitude over the quadrupole formula\'s: %.6f, phase %+.2e rad; power over the formula\'s:'
                 ' %.6f' % (abs(rows[0][4]/want), np.angle(rows[0][4]/want), power(rows, res['Omega'])/quad))
    print(lines[-2] + '\n' + lines[-1], flush=True)
  with open(os.path.join(folder, 'modes.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['case', 'l', 'm', 'r psi_lm at infinity, real (N)', 'imaginary'])
    w.writerows(rowsOut)
  if 'binary' in results:
    viewer(folder, results['binary'])
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
