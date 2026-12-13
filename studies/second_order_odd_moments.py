"""
step W7 of notes/second-order-waves.md: the two pieces of the second-order flux that step W5 still took from general
relativity, made the model's own

  the octupole and current quadrupole at the first order   (1 - 4 nu)(8152 nu - 7799)/3024 of f2
  the hexadecapole and current octupole, Newtonian         (9280/3969)(1 - 3 nu)^2 of f2

(step W1's split, studies/second_order_flux.py; Blanchet's review, arXiv:1310.1528 v6, eqs. 448-457 and 483.)

part "odd": the first-order odd moments. on a circle of separation r the review's moments are
  I_ijk = -mu Delta (D x<ijk> + F r^2/c^2 v<ij x k>),  D = 1 - nu g,  F = 1 - 2 nu
  J_ij  = -mu Delta H L<i x j>,  H = 1 + (67/28 - 2 nu/7) g,      g = G m/(r c^2), L = x cross v
and the flux piece is (1 - 4 nu)(8202 d - 8201 F + 168 h)/3024, where d and h are D's and H's g coefficients. here d,
F and h are built from Theorem 7 (eqs. 135) at the first order with the model's parts:
  the bodies' densities   sigma = m (1 + 3v^2/2 - U) and Sigma_i's compact part m v (1 + v^2/2 + 3U): the bodies in the
                          model's metric to the first order, which is general relativity's (step W2's Sigma_i, with
                          sigma_i (1 + 4V))
  Sigma_i's field terms   (3/4 pi G) d_t V d_i V + (1/pi G) d_k V (d_i V_k - d_k V_i) (step W2), from the model's own
                          V and V_i of Gaussian-smeared bodies on rings about the centre of mass, each body alone left
                          out (it moves rigidly with the body and radiates nothing), taken to zero width through five
                          widths. the mass moments need no field terms at this order (step W2's check)
  the retardation         the grid's own wave equation: the smeared bodies' sigma in (l, m) = (3, 3) and (3, 1), and
                          the curl of their Sigma_i, x . curl Sigma (the source of the current moments), in (2, 1),
                          carried by engine/wave_field.py's harmonicField at six values of k; the far field over the
                          static moment fitted as 1 - a k^2 + ..., and the moment's retardation taken as -a k^2 times
                          it, at the mode's own k (m Omega/c), with a taken to zero width
  the momentum terms      -(28/36 c^2) d/dt int x<ijka> sigma_a and -(5/28 c^2) d/dt int eps_ab<i x_j>ac sigma_bc,
                          from the bodies (compact at this order)
on Newton's circle: at this order a circle's centre of mass is Newton's (v^2 - G m/r vanishes on it), and D, F and H
are at a given r, so the orbit's own first order is not in them (it is W1's orbit pieces)

part "high": the Newtonian hexadecapole and current octupole from the model's own wave. the carried field of
studies/wave_field_next.py (the fifth experiment): the bodies' momentum flux and the field's cross stress, smeared,
carried in every mode up to l = WAVE_LMAX by the wave equation with its own retardation, read far away. that study
carries psi^xx - psi^yy + 2i psi^xy, psi^xx + psi^yy and psi^zz only; here psi^xz + i psi^yz is carried as well, from
the cross stress off the orbit's plane (the hexadecapole's m = 2 part needs it: without it that part comes out wrong,
and the output shows by how much). the TT wave at each harmonic is split by l on spin-weighted harmonics: at n = 4
the l = 4 part is the hexadecapole's m = 4, at n = 2 the l = 4 part its m = 2 and the l = 3 part the current
octupole's m = 2 (on a plane orbit mass moments have l + m even, current ones l + m odd). each power over
(1 - 3 nu)^2 x^2 F_N against general relativity's share:
  the hexadecapole at n = 4   8960/3969      at n = 2   5/3969      the current octupole at n = 2   5/63
(sum 9280/3969), fitted as c0 + c1 x + c2 x^2 through four x and read at x = 0. the odd harmonics are read too, with
psi^xz and psi^yz and without them: without them the n = 1 wave has a gap going as sqrt(x), which the fifth experiment
put down to the source's reach; with them the gap goes as x

expected: d, F and h to about 1e-4 of general relativity's, and the high moments' shares to about 1e-3

settings (environment):
  RATIOS       part "odd"'s mass ratios X1 = m1/m, default "0.7 0.9" (at 0.5 the odd moments vanish)
  WIDTHS       part "odd"'s smearing widths, default "0.1 0.075 0.05 0.0375 0.025"; L = 3.2/w, 2L x 4L rings, a
               radial step w/20 out to r = 1.5 (in separations), growing beyond to 10^5
  HIGH_CASES   part "high"'s masses, default "1.4,1.4 1.4,0.35" (solar masses)
  HIGH_XS      part "high"'s x, default "0.004 0.002 0.001 0.0005"
  WAVE_LMAX, WAVE_SMEARINGS, WAVE_STEP, WAVE_RINGS, WAVE_REACH   part "high"'s grid, as studies/wave_field_next.py
               (here WAVE_LMAX defaults to 6)
  PARTS        default "odd high"
run: python3 studies/second_order_odd_moments.py      (part "odd" about 6 minutes, part "high" about 15 on 3 cores)
writes logs/modelChecks/secondOrderOddMoments_<datetime>/summary.log
"""
import importlib.util
import itertools
import math
import os
import sys
import time
from datetime import datetime
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))   #the project folder, for engine/
sys.path.insert(0, HERE)
os.environ.setdefault('WAVE_LMAX', '6')
import numpy as np
from engine.constants import MS
from engine.logger import LOG_DIR
from engine.wave_field import Line, harmonicField, sphericalBessel, simpson


def _load(name, file):
  spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file))
  mod = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(mod)
  return mod


grid = _load('w6grid', 'second_order_wave_grid.py')
import wave_field_next as wfn

EPS = np.zeros((3, 3, 3))
for _p in itertools.permutations(range(3)):
  EPS[_p] = np.linalg.det(np.eye(3)[list(_p)])


def stf(T):
  """the symmetric trace-free part of a rank-2, 3 or 4 array"""
  n = T.ndim
  S = sum(np.transpose(T, p) for p in itertools.permutations(range(n)))/math.factorial(n)
  d = np.eye(3)
  if n == 2:
    return S - d*np.trace(S)/3
  if n == 3:
    tr = np.einsum('kki->i', S)
    return S - (np.einsum('ij,k->ijk', d, tr) + np.einsum('ik,j->ijk', d, tr) + np.einsum('jk,i->ijk', d, tr))/5
  tr = np.einsum('kkij->ij', S)
  A = sum(np.einsum(s, d, tr) for s in ('ij,kl->ijkl', 'ik,jl->ijkl', 'il,jk->ijkl', 'jk,il->ijkl', 'jl,ik->ijkl',
                                        'kl,ij->ijkl'))
  B = np.einsum('ij,kl->ijkl', d, d) + np.einsum('ik,jl->ijkl', d, d) + np.einsum('il,jk->ijkl', d, d)
  return S - A/7 + np.trace(tr)*B/35


def harmonicTensor(l, m):
  """the STF tensor Y^lm_L with r^l Y_lm(n) = Y^lm_L x^L, by fitting on points (l = 2 or 3)"""
  from engine.wave_field import harmonic
  rng = np.random.default_rng(1)
  idx = list(itertools.product(range(3), repeat=l))
  pts = rng.normal(size=(60, 3))
  rows = np.array([[np.prod([p[i] for i in I]) for I in idx] for p in pts])
  th = np.arccos(pts[:, 2]/np.linalg.norm(pts, axis=1))
  ph = np.arctan2(pts[:, 1], pts[:, 0])
  rhs = np.linalg.norm(pts, axis=1)**l*harmonic(l, m, th, ph)
  c = np.linalg.lstsq(rows.astype(complex), rhs, rcond=None)[0]
  T = np.zeros((3,)*l, complex)
  for I, v in zip(idx, c):
    T[I] = v
  return stf(T.real) + 1j*stf(T.imag)


def mode(T, Y):
  """the (l, m) part of an STF tensor: conj(Y^lm_L) T_L"""
  return np.sum(np.conj(Y)*T)


#part "odd"


def circle(X1):
  """G = m = r = 1, Omega = 1: the bodies at t = 0 on the x axis, turning anticlockwise"""
  m = (X1, 1 - X1)
  y = (np.array([1 - X1, 0.0, 0.0]), np.array([-X1, 0.0, 0.0]))
  v = (np.array([0.0, 1 - X1, 0.0]), np.array([0.0, -X1, 0.0]))
  return m, y, v


def rotated(vec, t):
  c, s = math.cos(t), math.sin(t)
  return np.array([c*vec[0] - s*vec[1], s*vec[0] + c*vec[1], vec[2]])


def ddt(f, h=1e-4):
  """d/dt at t = 0 of f(t), a tensor, by the fourth-order central difference"""
  return (-f(2*h) + 8*f(h) - 8*f(-h) + f(-2*h))/(12*h)


def compactOdd(X1):
  """the compact first-order parts at t = 0: I_ijk's energies (tensor) and momentum term (tensor); J_ij's density
  terms and stress term (tensors), each the coefficient of 1/c^2; and the Newtonian I_ijk, J_ij"""
  m, y, v = circle(X1)
  U = (m[1], m[0])                                     #the other body's potential at each, G m_b/r
  outer3 = lambda a, b, c: np.einsum('i,j,k->ijk', a, b, c)
  IN = sum(m[a]*stf(outer3(y[a], y[a], y[a])) for a in (0, 1))
  IE = sum(m[a]*(1.5*v[a] @ v[a] - U[a])*stf(outer3(y[a], y[a], y[a])) for a in (0, 1))
  def mom(t):
    out = 0
    for a in (0, 1):
      ya, va = rotated(y[a], t), rotated(v[a], t)
      X4 = stf(np.einsum('i,j,k,l->ijkl', ya, ya, ya, ya))
      out = out + m[a]*np.einsum('ijkl,l->ijk', X4, va)
    return out
  IP = -(28/36)*ddt(mom)
  Lv = lambda a: np.cross(y[a], v[a])
  JN = sum(m[a]*stf(np.einsum('i,j->ij', Lv(a), y[a])) for a in (0, 1))
  JE = sum(m[a]*(0.5*v[a] @ v[a] + 3*U[a])*stf(np.einsum('i,j->ij', Lv(a), y[a])) for a in (0, 1))
  def stress(t):
    out = 0
    for a in (0, 1):
      ya, va = rotated(y[a], t), rotated(v[a], t)
      X3 = stf(outer3(ya, ya, ya))
      out = out + m[a]*stf(np.einsum('abi,jac,b,c->ij', EPS, X3, va, va))
    return out
  JS = -(5/28)*ddt(stress)
  return IN, IE, IP, JN, JE, JS


def fieldJ(X1, w, L, h, Rout=1e5):
  """J_ij's field part, int eps_ab<i x_j> x_a F_b with F Sigma_i's c^-2 field terms, from the smeared bodies' V and
  V_i, both bodies' less each alone: its zx component"""
  m, y, v = circle(X1)
  B = grid.Bodies(X1, w)
  line = grid.Radii(h, 1.5, Rout)
  sph = grid.Sphere(L, 2*L, 4*L)
  vals = np.zeros(len(line))
  for i in range(1, len(line)):
    P = line.r[i]*sph.n
    fl = B.fields(P)
    FK = grid.fieldTerms(fl, (1, 1), v)[3] - grid.fieldTerms(fl, (1, 0), v)[3] - grid.fieldTerms(fl, (0, 1), v)[3]
    xF = np.cross(P, FK, axis=0)
    vals[i] = np.sum(sph.W*0.5*(xF[2]*P[0] + xF[0]*P[2]))*line.r[i]**2
  return grid.cumInt(vals, line)[-1]


def retardationWeights(X1, w, h=0.005):
  """the grid's k^2 coefficient a for sigma's (3, 3) and (3, 1) modes and x . curl Sigma's (2, 1) mode (smeared
  bodies of width w, their modes on 2L + 8 x 4L + 8 rings, L = 4/w), and the same from the moments of each mode, M_(l+4)/(2(2l+3) M_(l+2))"""
  m, y, v = circle(X1)
  L = max(8, int(round(4/w)))
  sph = grid.Sphere(L, 2*L + 8, 4*L + 8)
  line = Line(h, h, 10, 1.0 + 8*w)
  sig = np.zeros((L + 1, L + 1, len(line)), complex)
  cur = np.zeros((L + 1, L + 1, len(line)), complex)
  norm = (2*math.pi*w*w)**-1.5
  for i, r in enumerate(line.r):
    P = r*sph.n
    rho = [m[a]*norm*np.exp(-np.sum((P - y[a].reshape(3, 1, 1))**2, axis=0)/(2*w*w)) for a in (0, 1)]
    #x . curl(m v G) = m G x . (y cross v)/w^2: the curl of a smeared body's current
    c = sum(rho[a]*np.einsum('a...,a->...', P, np.cross(y[a], v[a]))/(w*w) for a in (0, 1))
    sig[:, :, i] = sph.modes(sum(rho)[None])[0]
    cur[:, :, i] = sph.modes(c[None])[0]
  out = {}
  for name, l, mm, src in (('I m=3', 3, 3, sig), ('I m=1', 3, 1, sig), ('J m=1', 2, 1, cur)):
    s = src[l, mm]
    M = lambda n: simpson(s*line.r**n, line, len(line))
    ks = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
    R = []
    for k in ks:
      f = harmonicField(l, k, line, [s])[0]
      j, yb = sphericalBessel(l, np.array([k*line.r[-1]]))
      I = f[-1]/(-4j*math.pi*k*(j[0] - 1j*yb[0]))
      R.append((I*(15 if l == 2 else 105)/(k**l*M(l + 2))).real)
    c = np.polyfit(ks**2, R, 3)[::-1]
    out[name] = (-c[1], (M(l + 4)/(2*(2*l + 3)*M(l + 2))).real, M(l + 2), c[0])
  return out


def zeroWidth(W, v):
  """c0 of c0 + c2 w^2 + c4 w^4 through the widths (a symmetric smeared body changes these integrals by even powers
  of its width only), and the spread of three fits: without the widest width, and with c6 w^6"""
  W2, v = np.array(W)**2, np.array(v)
  fits = [np.polyfit(W2, v, 2)[-1]]
  if len(W2) > 4:
    fits += [np.polyfit(W2[1:], v[1:], 2)[-1], np.polyfit(W2, v, 3)[-1]]
  return fits[0], max(abs(f - fits[0]) for f in fits)


def partOdd(X1, widths, say):
  t0 = time.time()
  nu = X1*(1 - X1)
  Delta = 2*X1 - 1
  mu = nu
  m, y, v = circle(X1)
  IN, IE, IP, JN, JE, JS = compactOdd(X1)
  say('X1 = %.3f, nu = %.4f, Delta = %.4f' % (X1, nu, Delta))
  fJ, ret = [], []
  for w in widths:
    L = int(round(3.2/w))
    fJ.append(fieldJ(X1, w, L, w/20))
    ret.append(retardationWeights(X1, w))
    say('  width %.4f: J_zx\'s field part %.8f; the grid\'s k^2 weights %s (%.0fs)' % (
        w, fJ[-1], '  '.join('%s %.8f (moments %.8f)' % (k, q[0], q[1]) for k, q in ret[-1].items()),
        time.time() - t0))
  F0, Fs = zeroWidth(widths, fJ)
  #the retardation's moment, a M_(l+2), and the static moment M_(l+2) are each even polynomials in w: both are taken
  #to zero width, and a there is their ratio
  aw = {}
  for k in ret[0]:
    R0, Rs = zeroWidth(widths, [r[k][0]*r[k][2].real for r in ret])
    M0, Ms = zeroWidth(widths, [r[k][2].real for r in ret])
    aw[k] = (R0/M0, abs(R0/M0)*(Rs/abs(R0) + Ms/abs(M0)))
  static = max(abs(r[k][3] - 1) for r in ret for k in r)
  pt = {'I m=3': None, 'I m=1': None, 'J m=1': None}
  #the point bodies' weights, for comparison: sum m y^(l+4) Y* / (2(2l+3) sum m y^(l+2) Y*), on the x axis
  Y3 = {mm: harmonicTensor(3, mm) for mm in (3, 1)}
  Y2 = harmonicTensor(2, 1)
  for mm in (3, 1):
    num = sum(m[a]*(y[a] @ y[a])*mode(stf(np.einsum('i,j,k->ijk', y[a], y[a], y[a])), Y3[mm]) for a in (0, 1))
    pt['I m=%d' % mm] = (num/(18*mode(IN, Y3[mm]))).real
  num = sum(m[a]*(y[a] @ y[a])*mode(stf(np.einsum('i,j->ij', np.cross(y[a], v[a]), y[a])), Y2) for a in (0, 1))
  pt['J m=1'] = (num/(14*mode(JN, Y2))).real
  say('  at zero width: J_zx\'s field part %.7f (spread %.0e); the k^2 weights %s; the grid\'s static moments '
      'against the direct ones %.0e' % (F0, Fs, '  '.join('%s %.8f (spread %.0e; point bodies %.8f)' % (
        k, a, s, pt[k]) for k, (a, s) in aw.items()), static))
  #I_ijk: in its (3, 3) and (3, 1) parts. the retardation of a mode at k = m Omega: -a m^2 times its Newtonian part
  rows, rhs = [], []
  X = np.array([1.0, 0, 0]); V = np.array([0, 1.0, 0])
  b1 = stf(np.einsum('i,j,k->ijk', X, X, X))
  b2 = stf(np.einsum('i,j,k->ijk', V, V, X))
  for mm in (3, 1):
    Y = Y3[mm]
    dI = mode(IE, Y) + mode(IP, Y) - aw['I m=%d' % mm][0]*mm*mm*mode(IN, Y)
    for part in (np.real, np.imag):
      rows.append([part(-mu*Delta*mode(b1, Y)), part(-mu*Delta*mode(b2, Y))])
      rhs.append(part(dI))
  (d, F), res, *_ = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)
  miss = np.abs(np.array(rows) @ np.array([d, F]) - np.array(rhs)).max()
  #J_ij: its zx component; L x for the relative orbit is (0, 0, 1) x (1, 0, 0)
  Jb = stf(np.einsum('i,j->ij', np.array([0, 0, 1.0]), X))
  dJ = JE[2, 0] + JS[2, 0] + F0 - aw['J m=1'][0]*JN[2, 0]
  h = dJ/(-mu*Delta*Jb[2, 0])
  dt, Ft, ht = -nu, 1 - 2*nu, 67/28 - 2*nu/7
  say('  D\'s g coefficient %.6f (general relativity %.6f, %.1e); F %.6f (%.6f, %.1e); H\'s g coefficient %.6f '
      '(%.6f, %.1e); the four equations for d and F met to %.0e' % (d, dt, d - dt, F, Ft, F - Ft, h, ht, h - ht, miss))
  hp = (JE[2, 0] + JS[2, 0] - aw['J m=1'][0]*JN[2, 0])/(-mu*Delta*Jb[2, 0])
  say('  H\'s g coefficient by part: the bodies\' densities, the stress term and the retardation %.6f, Sigma_i\'s field '
      'terms %.6f' % (hp, h - hp))
  piece = (1 - 4*nu)*(8202*d - 8201*F + 168*h)/3024
  pt_ = (1 - 4*nu)*(8152*nu - 7799)/3024
  #the spread carried through: d and F through the retardation weights, h through the field part and its weight
  say('  the flux piece (1 - 4 nu)(8202 d - 8201 F + 168 h)/3024: %.6f, general relativity\'s (1 - 4 nu)(8152 nu - '
      '7799)/3024 %.6f (%.1e)' % (piece, pt_, piece - pt_))
  say('  (%.0fs)' % (time.time() - t0))
  say('')
  return d, F, h


#part "high"

GR_HIGH = {(4, 4): 8960/3969, (4, 2): 5/3969, (3, 2): 5/63}


def wignerd(l, m, mp, th):
  c, s = np.cos(th/2), np.sin(th/2)
  pre = math.sqrt(math.factorial(l + m)*math.factorial(l - m)*math.factorial(l + mp)*math.factorial(l - mp))
  out = np.zeros_like(th)
  for k in range(max(0, m - mp), min(l + m, l - mp) + 1):
    den = math.factorial(l + m - k)*math.factorial(k)*math.factorial(mp - m + k)*math.factorial(l - mp - k)
    out = out + (-1)**(mp - m + k)*c**(2*l + m - mp - 2*k)*s**(mp - m + 2*k)/den
  return pre*out


def spinHarmonic(s, l, m, th, ph):
  return (-1)**s*math.sqrt((2*l + 1)/(4*math.pi))*wignerd(l, m, -s, th)*np.exp(1j*m*ph)


#the components the fifth experiment's grid leaves out: Q = psi^xz + i psi^yz, sourced by the field's cross stress off
#the orbit's plane (the bodies' momentum flux has none). Q turns with the angle once, so its mode m goes as
#e^{i (1 - m) Omega t}: harmonic 1 - m. the harmonics read here are 1 to 4, so Q's modes are m = -3 to 5
QMODES = [(l, m) for l in range(wfn.LMAX + 1) for m in range(-3, 6) if abs(m) <= l and m != 1]
QHARM = np.array([1 - m for _, m in QMODES])


def _sourceQ(job):
  """Q's modes on the line at t = 0, for smearing W (as wave_field_next.source)"""
  name, case, W = job
  wfn.CASES[name] = case
  o = wfn.orbitOf(name)
  line = wfn.lineFor(name)
  a, w = o['a'], W*o['a']
  pos = np.array([[o['m2']/o['M']*a, 0.0, 0.0], [-o['m1']/o['M']*a, 0.0, 0.0]])
  masses = (o['m1'], o['m2'])
  ct, wt = np.polynomial.legendre.leggauss(wfn.N_THETA)
  theta = np.arccos(ct)
  phi = 2*math.pi*np.arange(wfn.N_PHI)/wfn.N_PHI
  T, F = np.meshgrid(theta, phi, indexing='ij')
  n = np.stack([np.sin(T)*np.cos(F), np.sin(T)*np.sin(F), np.cos(T)], axis=-1)
  Y = [np.conj(wfn.harmonic(l, m, theta, 0.0))*wt*2*math.pi/wfn.N_PHI for l, m in QMODES]
  out = np.zeros((len(QMODES), len(line)), dtype=complex)
  rows = np.nonzero((line.r > 0) & (line.r <= wfn.SOURCE_REACH*a))[0]
  for start in range(0, len(rows), 8):
    idx = rows[start:start + 8]
    X = line.r[idx][:, None, None, None]*n[None]
    gs = []
    for b in range(2):
      d = X - pos[b]
      dd = np.einsum('...i,...i->...', d, d)
      dist = np.sqrt(dd)
      g = np.exp(-dd/(2*w*w))
      share = wfn.erf(dist/(math.sqrt(2)*w)) - math.sqrt(2/math.pi)*(dist/w)*g
      gs.append(-wfn.G*masses[b]*(share/np.maximum(dist, 1e-300)**3)[..., None]*d)
    g1, g2 = gs
    t = lambda i, j: (g1[..., i]*g2[..., j] + g2[..., i]*g1[..., j])/(4*math.pi*wfn.G)
    spec = np.fft.fft(t(0, 2) + 1j*t(1, 2), axis=2)
    for i, (l, m) in enumerate(QMODES):
      out[i, idx] = spec[:, :, m % wfn.N_PHI] @ Y[i]
  return W, out


def _solveQ(job):
  """Q's modes far away, by the grid and by the exact outgoing solution (as wave_field_next.solve)"""
  name, case, W, sig = job
  wfn.CASES[name] = case
  o = wfn.orbitOf(name)
  line = wfn.lineFor(name)
  rE = line.r[-1]
  out = {}
  for which in ('grid', 'exact'):
    far = np.zeros(len(QMODES), complex)
    for i, (l, m) in enumerate(QMODES):
      nh = QHARM[i]
      k = abs(nh)*o['Om']/wfn.C
      s = sig[i] if nh > 0 else np.conj(sig[i])
      f = harmonicField(l, k, line, s)[0, -1] if which == 'grid' else wfn.exact(l, k, line, s, rE)
      A = wfn.amplitudeAtInfinity(l, k, rE, f)
      far[i] = A if nh > 0 else np.conj(A)
    out[which] = far
  return W, out['grid'], out['exact']


def byL(o, far, farQ, lmax):
  """the power at harmonics n = 2 and 4, split by l: the TT wave on a sphere, its power as
  wave_field_next.powers (G/(2 pi c^5) times the sphere's integral of |d/dt (r psi^TT)|^2), with psi^xz and psi^yz
  from Q, and each l's share from the projection of m-bar m-bar psi on the spin -2 harmonics"""
  nq = 2*lmax + 12
  ct, wt = np.polynomial.legendre.leggauss(nq)
  th = np.arccos(ct)
  nph = 4*lmax + 16
  ph = 2*math.pi*np.arange(nph)/nph
  TH, PH = np.meshgrid(th, ph, indexing='ij')
  Wq = wt[:, None]*(2*math.pi/nph)
  nv = np.stack([np.sin(TH)*np.cos(PH), np.sin(TH)*np.sin(PH), np.cos(TH)], axis=-1)
  Pr = np.eye(3) - nv[..., :, None]*nv[..., None, :]
  eth = np.stack([np.cos(TH)*np.cos(PH), np.cos(TH)*np.sin(PH), -np.sin(TH)], axis=-1)
  eph = np.stack([-np.sin(PH), np.cos(PH), np.zeros_like(PH)], axis=-1)
  mbar = (eth - 1j*eph)/math.sqrt(2)
  Y = {(l, m): wfn.harmonic(l, m, TH, PH) for l in range(wfn.LMAX + 1) for m in range(-l, l + 1)}
  sY = {(l, m): spinHarmonic(-2, l, m, TH, PH) for l in range(2, lmax + 1) for m in range(-l, l + 1)}
  def field(c, nh):
    return sum((far[i]*Y[(l, m)] for i, (cc, l, m) in enumerate(wfn.MODES) if cc == c and wfn.HARM[i] == nh),
               np.zeros(TH.shape, dtype=complex))
  def fieldQ(nh):
    return sum((farQ[i]*Y[(l, m)] for i, (l, m) in enumerate(QMODES) if QHARM[i] == nh),
               np.zeros(TH.shape, dtype=complex))
  out = {}
  for nh in (1, 2, 3, 4):
    share = np.zeros(lmax + 1)
    power = 0.0
    for s in (nh, -nh):
      Hf, Hc, Pf, Zf = field('H', s), np.conj(field('H', -s)), field('P', s), field('Z', s)
      Qf, Qc = fieldQ(s), np.conj(fieldQ(-s))
      psi = np.zeros(TH.shape + (3, 3), dtype=complex)
      psi[..., 0, 0] = (Pf + (Hf + Hc)/2)/2
      psi[..., 1, 1] = (Pf - (Hf + Hc)/2)/2
      psi[..., 0, 1] = psi[..., 1, 0] = (Hf - Hc)/(4j)
      psi[..., 2, 2] = Zf
      psi[..., 0, 2] = psi[..., 2, 0] = (Qf + Qc)/2
      psi[..., 1, 2] = psi[..., 2, 1] = (Qf - Qc)/(2j)
      tt = Pr @ psi @ Pr - 0.5*Pr*np.trace(Pr @ psi, axis1=-2, axis2=-1)[..., None, None]
      e = wfn.G/(2*math.pi*wfn.C**5)*np.sum(np.abs(1j*s*o['Om']*tt)**2, axis=(-2, -1))
      power += float(np.sum(Wq*e))
      hh = np.einsum('...i,...ij,...j->...', mbar, psi, mbar)
      for (l, m), q in sY.items():
        share[l] += abs(np.sum(Wq*hh*np.conj(q)))**2
    out[nh] = power*share/share.sum()
  return out


def _source(job):
  name, case, W = job
  wfn.CASES[name] = case
  return wfn.source((name, W))


def _solve(job):
  name, case, W, sig = job
  wfn.CASES[name] = case
  return wfn.solve((name, W, sig))


def partHigh(cases, say):
  xs = tuple(float(q) for q in os.environ.get('HIGH_XS', '0.004 0.002 0.001 0.0005').split())
  rich = lambda f, g: (4*g - f)/3
  W0, W1 = wfn.SMEARINGS[-2], wfn.SMEARINGS[-1]
  say('PART HIGH: the Newtonian hexadecapole and current octupole in the carried field\'s own wave (the fifth '
      'experiment\'s grid, studies/wave_field_next.py, modes to l = %d, point bodies by Richardson\'s rule from W = %g '
      'and %g), each power over (1 - 3 nu)^2 x^2 F_N' % (wfn.LMAX, W0, W1))
  with Pool(min(wfn.WORKERS, len(wfn.SMEARINGS))) as pool:
    for m1s, m2s in cases:
      got = {}
      nu = m1s*m2s/(m1s + m2s)**2
      for x in xs:
        t0 = time.time()
        name = 'high %g,%g %g' % (m1s, m2s, x)
        case = dict(x=x, m1=m1s, m2=m2s)
        wfn.CASES[name] = case
        o = wfn.orbitOf(name)
        sig = dict(pool.map(_source, [(name, case, W) for W in wfn.SMEARINGS]))
        res = {r[0]: r[1:] for r in pool.map(_solve, [(name, case, W, sig[W]) for W in wfn.SMEARINGS])}
        sigQ = dict(pool.map(_sourceQ, [(name, case, W) for W in wfn.SMEARINGS]))
        resQ = {r[0]: r[1:] for r in pool.map(_solveQ, [(name, case, W, sigQ[W]) for W in wfn.SMEARINGS])}
        p = byL(o, rich(res[W0][2], res[W1][2]), rich(resQ[W0][0], resQ[W1][0]), wfn.LMAX + 2)
        px = byL(o, rich(res[W0][3], res[W1][3]), rich(resQ[W0][1], resQ[W1][1]), wfn.LMAX + 2)
        p0 = byL(o, rich(res[W0][2], res[W1][2]), 0*resQ[W0][0], wfn.LMAX + 2)
        k = (1 - 3*nu)**2*x*x*o['FN']
        if 1 - 4*nu > 1e-9:
          q = (1 - 4*nu)*x*o['FN']
          say('    the odd harmonics over general relativity\'s shares, (1 - 4 nu) x 25/896 and 1215/896 of F_N: n = 1 %.6f, '
              'n = 3 %.6f; without psi^xz and psi^yz, as the fifth experiment reads them, %.6f and %.6f' % (
                p[1].sum()/(q*25/896), p[3].sum()/(q*1215/896), p0[1].sum()/(q*25/896), p0[3].sum()/(q*1215/896)))
        say('    the exact outgoing solution for the same source: hexadecapole n = 4 %.6f, n = 2 %.7f; current octupole '
            'n = 2 %.6f; without psi^xz and psi^yz (the fifth experiment\'s components only), hexadecapole n = 4 %.6f, '
            'n = 2 %.7f, current octupole n = 2 %.6f' % (px[4][4]/k, px[2][4]/k, px[2][3]/k, p0[4][4]/k, p0[2][4]/k,
                                                       p0[2][3]/k))
        got[x] = {(4, 4): p[4][4]/k, (4, 2): p[2][4]/k, (3, 2): p[2][3]/k}
        say('  %g + %g solar masses, nu = %.4f, x = %g: hexadecapole n = 4 %.6f, n = 2 %.7f; current octupole n = 2 '
            '%.6f; the quadrupole\'s n = 2 over F_N %.6f; the rest of n = 2 and 4 (l = 5 and up) %.1e (%.0fs)' % (
              m1s, m2s, nu, x, got[x][(4, 4)], got[x][(4, 2)], got[x][(3, 2)], p[2][2]/o['FN'],
              (p[2][5:].sum() + p[4][5:].sum())/k, time.time() - t0))
      if len(xs) < 3:
        continue
      X = np.array(xs)
      #the gaps go as x (the retardation across the orbit): c0 + c1 x + c2 x^2 by least squares, and against it a line
      #through the two smallest x
      A = np.vstack([np.ones_like(X), X, X*X]).T
      zero = {}
      for key, gr in GR_HIGH.items():
        vals = np.array([got[x][key] for x in xs])
        c = np.linalg.lstsq(A, vals, rcond=None)[0]
        par = np.polyfit(X[-2:], vals[-2:], 1)[-1]
        zero[key] = c[0]
        say('    %s at x = 0: %.7f (c0 + c1 x + c2 x^2 through %d x; a line through the two smallest '
            '%.7f); general relativity %.7f (%.1e)' % ({(4, 4): 'hexadecapole n = 4', (4, 2): 'hexadecapole n = 2',
                                                        (3, 2): 'current octupole n = 2'}[key], c[0], len(xs), par,
                                                       gr, c[0]/gr - 1))
      tot = sum(zero.values())
      say('    the three together at x = 0: %.6f, general relativity\'s 9280/3969 = %.6f (%.1e); as f2\'s piece, times '
          '(1 - 3 nu)^2: %.6f, general relativity\'s %.6f' % (tot, 9280/3969, tot/(9280/3969) - 1, tot*(1 - 3*nu)**2,
                                                              9280/3969*(1 - 3*nu)**2))
  say('')


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderOddMoments_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  ratios = [float(q) for q in os.environ.get('RATIOS', '0.7 0.9').split()]
  widths = [float(q) for q in os.environ.get('WIDTHS', '0.1 0.075 0.05 0.0375 0.025').split()]
  cases = [tuple(float(q) for q in c.split(',')) for c in os.environ.get('HIGH_CASES', '1.4,1.4 1.4,0.35').split()]
  parts = os.environ.get('PARTS', 'odd high').split()
  lines = ['THE TWO PIECES OF THE SECOND-ORDER FLUX STEP W5 TOOK FROM GENERAL RELATIVITY (step W7 of '
           'notes/second-order-waves.md)',
           'part odd: Theorem 7 at the first order with the model\'s densities; Sigma_i\'s field terms from Gaussian '
           'bodies of widths %s (L = 3.2/w, 2L x 4L rings, radial step w/20 to r = 1.5, growing to 1e5; fourth-order '
           'radial sums), fitted as c0 + c1 w + c2 w^2 and read at w = 0; the retardation by engine/wave_field.py\'s '
           'harmonicField (fourth-order differences, radial step 0.005, outgoing edge) at k = 0.1 to 0.6, its k^2 '
           'coefficient taken to zero width the same way' % ' '.join('%g' % w for w in widths),
           'part high: studies/wave_field_next.py\'s grid and integrators (see its notes), modes to l = %d, radial '
           'step %g a near the centre, source reach %g a, rings %d x %d' % (wfn.LMAX, wfn.STEP, wfn.SOURCE_REACH,
                                                                            wfn.N_THETA, wfn.N_PHI), '']
  def say(t):
    lines.append(t)
    print(t, flush=True)
  if 'odd' in parts:
    say('PART ODD: the octupole and current quadrupole at the first order, d (D = 1 + d g), F and h (H = 1 + h g)')
    for X1 in ratios:
      partOdd(X1, widths, say)
  if 'high' in parts:
    partHigh(cases, say)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  with np.errstate(all='ignore'):
    main()
