"""
an eccentric binary's waves carried on the grid, the pull they put on the bodies read from the field where the bodies
are, and Hulse and Taylor's pulsar: the fourth step of notes/trace-free-field-design.md. wave_field_reaction.py did
this for a circular orbit; an eccentric one has the two things a circle lacks, and the pulsar needs both

  every harmonic   a circle's field turns rigidly at twice the orbit's frequency; an eccentric orbit's repeats each
                   orbit but changes shape on the way round, so its field has every multiple n Omega of the orbit's
                   frequency (Omega = 2 pi/P). each harmonic is a wave of its own: the field is their sum
  the trace        a circle's bodies keep their distance; an eccentric pair's swing in and out, so the trace of their
                   second moment, I_xx + I_yy = mu r^2, changes too, and the field has parts (m = 0 in the modes,
                   P's and Z's monopole) that a circle leaves still

the grid, one harmonic at a time. the source repeats every orbit, so it is a sum over n of a source times
e^{i n Omega t}, and each harmonic of the field obeys the wave equation at its own frequency (engine/wave_field.py
harmonicField): the same equation the stepped grid carries, on the same stretched radius and with the same differences,
solved for each frequency at once instead of stepped forward in time. stepping cannot reach the pulsar: its orbit is
a thousand times smaller than its wavelength, so a step small enough for the bodies is a millionth of a wave period.
at the edge each harmonic is the outgoing wave exactly, so nothing comes back and the edge sits just past the source.
each harmonic is checked against the exact outgoing solution for the same source, as the stepped grid was

the source. GR's harmonic-form source as wave_field.py builds it (the bodies' mass, momentum and momentum flux, smeared
into Gaussians of width W a, and the field's cross stress (g1 g2 + g2 g1 - delta g1 . g2)/4 pi G), with the bodies on
Newton's ellipse, sampled at SAMPLES times round the orbit and taken apart into harmonics -HARMONICS..HARMONICS. at each
time the modes are taken by quadrature on rings, as wave_field.py does. point bodies by Richardson's rule in W^2

which modes:
  S = psi^00          (2, 0), (2, +-2)       A = h^00 at the bodies, l = 2: the reaction's first part
  V = psi^0x + i psi^0y  (1, +-1)            B = h^0i, l = 1 (+1 holds its trace, -1 the rest)
  H = psi^xx - psi^yy + 2i psi^xy, P = psi^xx + psi^yy, Z = psi^zz
                      (0, 0), (2, 0), (2, +-2)   D = h^ij at the bodies (l = 0), and the waves far away (l = 0 and 2)

the reaction at the bodies (wave_field_reaction.py's notes): each harmonic's standing part, (retarded - advanced)/2,
is C j_l(|k| r), C fixed by the outgoing amplitude; its first term in kr gives three matrices, A = x . a . x,
B = b . x, D = d (uniform), and a change of the time and space coordinates takes them into one potential,

  Phi = x . Phi(t) . x,    Phi(t) = -(c^2/2) [a/2 + b'/c + d''/(2 c^2)]       (each taken trace-free)

for point bodies on Newton's ellipse, a = -(2G/15c^7) I^(5), b = (2G/3c^6) I^(4), d = -(2G/c^5) I''' and Phi(t) is
Burke and Thorne's (G/5c^5) Q^(5), whose work over an orbit is the quadrupole formula's power. why trace-free: the
trace of I enters a, b and d too (with an eccentric orbit's changing distance), but at this order GR also has the
products of those trace parts with Newton's potential, which a linear field does not hold. without those products the
trace parts would do work over an orbit that GR's binary does not lose (by hand, from the retarded field's expansion,
-(G/6c^5) <(I_xx + I_yy)'''^2>; not computed here). with the products they are a uniform stretch of space and a shift
of time, which the coordinates take away. the trace-free parts carry the
waves (only they reach far away) and are what is read here

checks, for each orbit:
  the waves far away   the energy and angular momentum the grid's waves carry (the TT part of H, P and Z through a far
                       sphere, l = 0 and 2), against Peters and Mathews' formulas for the ellipse (the quadrupole
                       formula's: l = 0 alone gives it; l = 2 and the source's size over the wavelength add the next
                       order, a few GM/c^2 a, not GR's next order, which needs the source beyond Newton)
  the field at bodies  each part, a, b, d and the potential, over its formula through the orbit (the root mean square
                       difference, and the best single multiple of the formula)
  the balance          the work and torque the field's potential does on the two bodies over an orbit of the ellipse,
                       against the energy and angular momentum the grid's waves carry off: different parts of the field
                       (the standing part near the bodies, the outgoing part far away), equal only because the field
                       keeps its source's conservation law
  the orbit            the two bodies moved by the model's motion, EIH (each body with the regular part of its own
                       space: studies/binary_through_flow.py stepped a binary through the flow and found EIH), and each
                       pulled by the field's potential at itself (studies/binary_inspiral.py: Bernoulli's equation
                       holds for the J = 0 flow, so a body moving with its space feels -grad Phi there, whatever the
                       masses). one orbit from periastron, the field's time counted from it, against the same orbit
                       pulled by Burke and Thorne's potential from its own state (binary_inspiral.py's reaction). for
                       the pulsar, the period's rate dP/dt = -(3/2) (P/E) dE/dt

the orbits: two neutron stars of 1.4 solar masses on a circle (the check that the harmonics reproduce the circle) and
at e = 0.6, each at G M/c^2 a = 0.002 and 0.001; and PSR B1913+16 (1.438 and 1.390 solar masses, P = 27906.98 s,
e = 0.6171340, Weisberg and Huang 2016), where GM/c^2 a = 2e-6

settings (environment): WAVE_SMEARINGS (W, comma separated, default 0.1,0.05,0.025: two Richardson pairs, to see the
smearing converge), WAVE_SAMPLES (times round the orbit, 128), WAVE_HARMONICS (40), WAVE_STEP (the grid's step near the
centre, in a: 0.004), WAVE_PER_ORBIT (the orbit's steps, as binary_inspiral.py's: 40000, the pulsar's 200000; halved too)

writes logs/modelChecks/waveFieldEccentric_<datetime>/summary.log, harmonics.csv (each harmonic's power and work) and
edge_<case>.npz (each smearing's field at the edge, grid and exact: WAVE_EDGES=<that folder> analyses them again
without solving)

expected (notes/trace-free-field-design.md): the pulsar's waves and the field's work within a few 1e-6 of
Peters-Mathews and of each other, and dP/dt 1.00002 of GR's; at e = 0.6 the gaps a few 1e-3, halving with GM/c^2 a

run: python3 studies/wave_field_eccentric.py [cases, comma separated: circle, eccentric 0.002, eccentric 0.001,
     pulsar]     (about 45 minutes on 9 cores)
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
from engine.wave_field import Line, harmonicField, exact, standing, amplitudeAtInfinity, harmonic
from engine.radiation import EIHBinary, Binary
from wave_field import erf

SMEARINGS = tuple(float(w) for w in os.environ.get('WAVE_SMEARINGS', '0.1,0.05,0.025').split(','))
SAMPLES = int(os.environ.get('WAVE_SAMPLES', 128))
HARMONICS = int(os.environ.get('WAVE_HARMONICS', 40))
STEP = float(os.environ.get('WAVE_STEP', 0.004))
PER_ORBIT = int(os.environ.get('WAVE_PER_ORBIT', 40000))
N_THETA, N_PHI, SOURCE_REACH = 96, 192, 30.0     #the rings, and the source's reach in a (as wave_field.py)
WORKERS = min(9, max(1, (os.cpu_count() or 2) - 1))

CASES = {
  'circle': dict(e=0.0, x=0.002, m1=1.4, m2=1.4),
  'eccentric 0.002': dict(e=0.6, x=0.002, m1=1.4, m2=1.4),
  'eccentric 0.001': dict(e=0.6, x=0.001, m1=1.4, m2=1.4),
  'pulsar': dict(e=0.6171340, P=27906.98, m1=1.438, m2=1.390, steps=200000),
}
MODES = [('S', 2, -2), ('S', 2, 0), ('S', 2, 2), ('V', 1, -1), ('V', 1, 1)] + \
        [(c, l, m) for c in 'HPZ' for l, m in ((0, 0), (2, -2), (2, 0), (2, 2))]
NS = np.array([n for n in range(-HARMONICS, HARMONICS + 1) if n != 0])


def orbitOf(name):
  c = CASES[name]
  m1, m2 = c['m1']*MS, c['m2']*MS
  M = m1 + m2
  GM = G*M
  a = (GM*(c['P']/(2*math.pi))**2)**(1/3) if 'P' in c else GM/(C*C*c['x'])
  Om = math.sqrt(GM/a**3)
  return dict(m1=m1, m2=m2, M=M, mu=m1*m2/M, GM=GM, a=a, e=c['e'], Om=Om, P=2*math.pi/Om)


def kepler(o, t):
  """Newton's ellipse from periastron (on +x at t = 0, turning anticlockwise): the relative x and v at the times t"""
  t = np.atleast_1d(np.asarray(t, dtype=float))
  a, e, Om = o['a'], o['e'], o['Om']
  Ma = Om*t
  E = Ma + e*np.sin(Ma)
  for _ in range(60):
    E = E - (E - e*np.sin(E) - Ma)/(1 - e*np.cos(E))
  b = math.sqrt(1 - e*e)
  Ed = Om/(1 - e*np.cos(E))
  x = np.stack([a*(np.cos(E) - e), a*b*np.sin(E)], axis=-1)
  v = np.stack([-a*np.sin(E)*Ed, a*b*np.cos(E)*Ed], axis=-1)
  return x, v


def bodies(o, x, v):
  """the two bodies' places and velocities about the centre of mass, (body, time, 2)"""
  f1, f2 = o['m2']/o['M'], -o['m1']/o['M']
  return np.array([f1*x, f2*x]), np.array([f1*v, f2*v])


def lineFor(name):
  """the radius: STEP a near the centre, under 1.5 STEP a out to a (the bodies reach 0.8 a), and far out a 24th of the
  shortest wavelength carried (at most a/4); the edge 2 a past the source"""
  o = orbitOf(name)
  a = o['a']
  lam = 2*math.pi*C/(HARMONICS*o['Om'])
  hIn, hOut = STEP*a, min(0.25*a, lam/24)
  nIn = 200
  while True:
    line = Line(hIn, hOut, nIn, (SOURCE_REACH + 2)*a)
    i = int(np.searchsorted(line.r, a))
    if line.dr[i] < 1.5*hIn:
      return line
    nIn = int(nIn*1.15)


_RINGS = None

def rings():
  global _RINGS
  if _RINGS is None:
    ct, wt = np.polynomial.legendre.leggauss(N_THETA)
    theta = np.arccos(ct)
    phi = 2*math.pi*np.arange(N_PHI)/N_PHI
    T, F = np.meshgrid(theta, phi, indexing='ij')
    n = np.stack([np.sin(T)*np.cos(F), np.sin(T)*np.sin(F), np.cos(T)], axis=-1)
    Y = [np.conj(harmonic(l, m, theta, 0.0))*wt*2*math.pi/N_PHI for _, l, m in MODES]
    _RINGS = n, Y
  return _RINGS


def source(job):
  """tau's modes on the line at the k-th time round the orbit, for smearing W: (W, k, (modes, points))"""
  name, W, k = job
  o = orbitOf(name)
  line = lineFor(name)
  a, w = o['a'], W*o['a']
  x, v = kepler(o, k*o['P']/SAMPLES)
  pos, vel = bodies(o, x, v)
  masses = (o['m1'], o['m2'])
  n, Y = rings()
  out = np.zeros((len(MODES), len(line)), dtype=complex)
  rows = np.nonzero((line.r > 0) & (line.r <= SOURCE_REACH*a))[0]
  norm = (2*math.pi*w*w)**-1.5
  for start in range(0, len(rows), 16):
    idx = rows[start:start + 16]
    X = line.r[idx][:, None, None, None]*n[None]
    comp = {c: np.zeros(X.shape[:3], dtype=complex) for c in 'SVHPZ'}
    gs = []
    for b in range(2):
      d = X - np.array([pos[b, 0, 0], pos[b, 0, 1], 0.0])
      dd = np.einsum('...i,...i->...', d, d)
      vx, vy = vel[b, 0]
      g = np.exp(-dd/(2*w*w))
      rho = masses[b]*norm*g
      comp['S'] += rho*C*C
      comp['V'] += rho*C*(vx + 1j*vy)
      comp['H'] += rho*(vx*vx - vy*vy + 2j*vx*vy)
      comp['P'] += rho*(vx*vx + vy*vy)
      dist = np.sqrt(dd)
      share = erf(dist/(math.sqrt(2)*w)) - math.sqrt(2/math.pi)*(dist/w)*g
      gs.append(-G*masses[b]*(share/np.maximum(dist, 1e-300)**3)[..., None]*d)
    g1, g2 = gs
    dot = np.einsum('...i,...i->...', g1, g2)
    t = lambda i, j: (g1[..., i]*g2[..., j] + g2[..., i]*g1[..., j] - (dot if i == j else 0.0))/(4*math.pi*G)
    comp['H'] += t(0, 0) - t(1, 1) + 2j*t(0, 1)
    comp['P'] += t(0, 0) + t(1, 1)
    comp['Z'] += t(2, 2)
    spectra = {c: np.fft.fft(f, axis=2) for c, f in comp.items()}
    for i, (c, l, m) in enumerate(MODES):
      out[i, idx] = spectra[c][:, :, m % N_PHI] @ Y[i]
  return W, k, out


def solve(job):
  """each harmonic's field on the grid and by the exact outgoing solution, at the edge: (W, grid, exact), each
  (modes, harmonics)"""
  name, W, sig = job
  o = orbitOf(name)
  line = lineFor(name)
  rE = line.r[-1]
  grid = np.zeros((len(MODES), len(NS)), dtype=complex)
  ex = np.zeros_like(grid)
  for l in (0, 1, 2):
    idx = [i for i, (_, ll, _) in enumerate(MODES) if ll == l]
    for j, n in enumerate(NS):
      k = n*o['Om']/C
      grid[idx, j] = harmonicField(l, k, line, sig[j, idx])[:, -1]
      for i in idx:
        ex[i, j] = exact(l, k, line, sig[j, i], rE) if k > 0 else np.conj(exact(l, -k, line, np.conj(sig[j, i]), rE))
  return W, grid, ex


def stf(m):
  s = (m + np.swapaxes(m, -1, -2))/2
  return s - np.eye(3)*np.trace(s, axis1=-2, axis2=-1)[..., None, None]/3


def analyse(name, edge):
  """from the field of each harmonic at the edge (modes, harmonics): the reaction's parts and potential at the bodies
  (each (harmonics, 3, 3)), the waves' energy and angular momentum far away, and the work and torque the potential does
  over the ellipse; with the formulas'"""
  o = orbitOf(name)
  line = lineFor(name)
  rE = line.r[-1]
  Om, mu = o['Om'], o['mu']
  g = 4*G/C**4
  ks = NS*Om/C
  K = np.abs(ks)
  Cs = np.array([[standing(l, k, rE, edge[i, j]) for j, k in enumerate(ks)] for i, (_, l, _) in enumerate(MODES)])
  far = np.array([[amplitudeAtInfinity(l, k, rE, edge[i, j]) if k > 0 else
                   np.conj(amplitudeAtInfinity(l, -k, rE, np.conj(edge[i, j]))) for j, k in enumerate(ks)]
                  for i, (_, l, _) in enumerate(MODES)])
  at = {key: i for i, key in enumerate(MODES)}
  neg = {n: j for j, n in enumerate(NS)}
  minus = np.array([neg[-n] for n in NS])
  #a: S's l = 2, r^2 Y_2m = x . Y_m . x
  c22 = 0.25*math.sqrt(15/(2*math.pi))
  Ym = {2: c22*np.array([[1, 1j, 0], [1j, -1, 0], [0, 0, 0]]), -2: c22*np.array([[1, -1j, 0], [-1j, -1, 0], [0, 0, 0]]),
        0: 0.25*math.sqrt(5/math.pi)*np.diag([-1.0, -1.0, 2.0])}
  aM = sum(g*(Cs[at[('S', 2, m)]]*K*K/15)[:, None, None]*Ym[m] for m in (-2, 0, 2))
  #b: V's l = 1: B_x + i B_y = alpha (x + iy) + beta (x - iy)
  q = g*math.sqrt(3/(8*math.pi))
  al = -q*Cs[at[('V', 1, 1)]]*K/3
  be = q*Cs[at[('V', 1, -1)]]*K/3
  a1, b1 = al + np.conj(be[minus]), be + np.conj(al[minus])
  a2, b2 = al - np.conj(be[minus]), be - np.conj(al[minus])
  bM = np.zeros((len(NS), 3, 3), dtype=complex)
  bM[:, 0, 0], bM[:, 0, 1] = (a1 + b1)/2, 1j*(a1 - b1)/2
  bM[:, 1, 0], bM[:, 1, 1] = (a2 + b2)/(2j), (a2 - b2)/2
  twist = np.abs(bM[:, 0, 1] - bM[:, 1, 0]).max()/max(np.abs(bM).max(), 1e-300)
  #d: the monopoles of H, P and Z (j_0(0) = 1, Y_00 = 1/sqrt(4 pi))
  q0 = g/math.sqrt(4*math.pi)
  h, hc = Cs[at[('H', 0, 0)]], np.conj(Cs[at[('H', 0, 0)]][minus])
  dM = np.zeros((len(NS), 3, 3), dtype=complex)
  p = Cs[at[('P', 0, 0)]]
  dM[:, 0, 0] = q0*(p + (h + hc)/2)/2
  dM[:, 1, 1] = q0*(p - (h + hc)/2)/2
  dM[:, 0, 1] = dM[:, 1, 0] = q0*(h - hc)/(4j)
  dM[:, 2, 2] = q0*Cs[at[('Z', 0, 0)]]
  iw = (1j*NS*Om)[:, None, None]
  parts = dict(a=stf(aM), b=stf(bM), d=stf(dM))
  pot = lambda A, B, D: -(C*C/2)*(A/2 + iw*B/C + iw**2*D/(2*C*C))
  parts['Phi'] = pot(parts['a'], parts['b'], parts['d'])
  #the formulas, from the ellipse's I sampled round the orbit
  tt = np.arange(SAMPLES)*o['P']/SAMPLES
  x, v = kepler(o, tt)
  pos, vel = bodies(o, x, v)
  I = np.zeros((SAMPLES, 3, 3))
  for b, mass in enumerate((o['m1'], o['m2'])):
    I[:, :2, :2] += mass*np.einsum('ti,tj->tij', pos[b], pos[b])
  In = np.fft.fft(I, axis=0)/SAMPLES
  Qn = stf(np.array([In[n % SAMPLES] for n in NS]))
  formula = dict(a=-2*G/(15*C**7)*iw**5*Qn, b=2*G/(3*C**6)*iw**4*Qn, d=-2*G/C**5*iw**3*Qn)
  formula['Phi'] = pot(formula['a'], formula['b'], formula['d'])
  formula['BT'] = G/(5*C**5)*iw**5*Qn
  #the waves far away: r psi_ab for each harmonic on a sphere, its TT part
  ct, wt = np.polynomial.legendre.leggauss(24)
  th = np.arccos(ct)
  nph = 48
  ph = 2*math.pi*np.arange(nph)/nph
  TH, PH = np.meshgrid(th, ph, indexing='ij')
  nv = np.stack([np.sin(TH)*np.cos(PH), np.sin(TH)*np.sin(PH), np.cos(TH)], axis=-1)
  Pr = np.eye(3) - nv[..., :, None]*nv[..., None, :]
  wn = (NS*Om)[:, None, None]
  sphere = lambda f: float(np.sum(wt[:, None]*(2*math.pi/nph)*np.real(f)))

  def waves(ls):
    """the TT part of r psi on the sphere from the modes with l in ls, (harmonics, theta, phi, 3, 3); and the energy
    and angular momentum it carries, harmonic by harmonic"""
    Y = {(l, m): harmonic(l, m, TH, PH) for l, m in ((0, 0), (2, -2), (2, 0), (2, 2)) if l in ls}
    field = lambda c: sum(far[at[(c, l, m)]][:, None, None]*Y[(l, m)][None] for l, m in Y)
    Hf, Pf, Zf = field('H'), field('P'), field('Z')
    Hc = np.conj(Hf[minus])
    psi = np.zeros((len(NS), 24, nph, 3, 3), dtype=complex)
    psi[..., 0, 0] = (Pf + (Hf + Hc)/2)/2
    psi[..., 1, 1] = (Pf - (Hf + Hc)/2)/2
    psi[..., 0, 1] = psi[..., 1, 0] = (Hf - Hc)/(4j)
    psi[..., 2, 2] = Zf
    tt = Pr[None] @ psi @ Pr[None] - 0.5*Pr[None]*np.trace(Pr[None] @ psi, axis1=-2, axis2=-1)[..., None, None]
    dphi = np.fft.ifft(np.fft.fft(tt, axis=2)*(1j*np.fft.fftfreq(nph, 1/nph))[None, None, :, None, None], axis=2)
    dt = 1j*wn[..., None, None]*tt
    #Maggiore's (1.166): dJ_z/dt = (c^3/32 pi G) r^2 <-h'_ab d_phi h_ab + 2 (h_ax h'_ay - h_ay h'_ax)>
    spin = -np.sum(dt*np.conj(dphi), axis=(-2, -1)) + \
        2*np.sum(tt[..., :, 0]*np.conj(dt[..., :, 1]) - tt[..., :, 1]*np.conj(dt[..., :, 0]), axis=-1)
    k = G/(2*math.pi*C**5)
    return k*np.sum(np.abs(dt)**2, axis=(-2, -1)), k*spin

  e2, s2 = waves((0, 2))
  e0, _ = waves((0,))
  energy, angular, energy0 = sphere(e2.sum(axis=0)), sphere(s2.sum(axis=0)), sphere(e0.sum(axis=0))
  #the potential's work and torque round the ellipse
  def balance(Phin):
    td = np.arange(4*SAMPLES)*o['P']/(4*SAMPLES)
    xs, vs = kepler(o, td)
    P_, V_ = bodies(o, xs, vs)
    Phit = np.real(np.einsum('tn,nij->tij', np.exp(1j*Om*np.outer(td, NS)), Phin))[:, :2, :2]
    work, torque = 0.0, 0.0
    for b, mass in enumerate((o['m1'], o['m2'])):
      F = -2*mass*np.einsum('tij,tj->ti', Phit, P_[b])
      work += np.mean(np.einsum('ti,ti->t', F, V_[b]))
      torque += np.mean(P_[b][:, 0]*F[:, 1] - P_[b][:, 1]*F[:, 0])
    return work, torque
  #each harmonic's share (n and -n together) of the grid's power, and of the potential's work
  Y2 = -2*mu*np.einsum('ti,tj->tij', x, v)                #the work is <Phi : (-2 mu x v)> for the relative orbit
  Yn = np.array([np.fft.fft(Y2, axis=0)[nn % SAMPLES]/SAMPLES for nn in NS])
  per = []
  for nn in range(1, HARMONICS + 1):
    js = [neg[nn], neg[-nn]]
    pw = sphere(e2[js].sum(axis=0))
    wk = float(np.real(sum(np.sum(parts['Phi'][j][:2, :2]*np.conj(Yn[j][:2, :2])) for j in js)))
    bt = float(np.real(sum(np.sum(formula['BT'][j][:2, :2]*np.conj(Yn[j][:2, :2])) for j in js)))
    quad = G/(5*C**5)*(nn*Om)**6*sum(np.sum(np.abs(Qn[j])**2) for j in js)
    per.append((nn, pw, quad, wk, bt))
  return dict(parts=parts, formula=formula, energy=energy, angular=angular, balance=balance(parts['Phi']),
              btBalance=balance(formula['BT']), twist=twist, per=per,
              quad=G/(5*C**5)*sum(np.sum(np.abs((iw**3*Qn)[j])**2) for j in range(len(NS))),
              energy0=energy0)


def peters(o, a=None, e=None):
  """Peters and Mathews: the energy and angular momentum the waves carry (W, N m), for the ellipse a, e"""
  a = o['a'] if a is None else a
  e = o['e'] if e is None else e
  mu, M = o['mu'], o['M']
  dE = 32/5*G**4*mu**2*M**3/(C**5*a**5)*(1 + 73/24*e*e + 37/96*e**4)/(1 - e*e)**3.5
  dL = 32/5*G**3.5*mu**2*M**2.5/(C**5*a**3.5)*(1 + 7/8*e*e)/(1 - e*e)**2
  return dE, dL


class FieldBinary(EIHBinary):
  """
  EIH with the reaction either the field's potential, x . Phi(t) . x (field = (Omega, the harmonics' n, Phi_n, the
  ellipse's period over the orbit's, the orbit's periastron turn per second)), or (field None) Burke and Thorne's from
  the orbit's own state, as binary_inspiral.py. the field follows the orbit: its time is counted from periastron and
  stretched to the orbit's own period, and it turns with the orbit's periastron (EIH's orbit runs a little longer than
  Newton's and its periastron advances, by GM/c^2 a)
  """

  def __init__(self, m1, m2, a, e, field):
    super().__init__(m1, m2, a, e, reaction=field is None)
    self.field = field

  def reactionAt(self, s, t):
    if self.field is None:
      return Binary.acceleration(self, s) - self.conservative(s) if self.reaction else np.zeros(2)
    Om, ns, Phin, stretch, turn = self.field
    Phi = np.real(np.tensordot(np.exp(1j*ns*Om*t*stretch), Phin, 1))[:2, :2]
    c, d = math.cos(turn*t), math.sin(turn*t)
    R = np.array([[c, -d], [d, c]])
    return -2*(R @ Phi @ R.T) @ s[:2]

  def rates(self, s, t):
    return np.concatenate([s[2:], self.conservative(s) + self.reactionAt(s, t)])

  def trace(self, s, until, steps, stop=None):
    """RK4 from s at t = 0 to until (or until stop(states) is true): the times and states"""
    t, ts, ss = 0.0, [0.0], [s]
    while t < until*(1 - 1e-15) and not (stop and stop(ss)):
      h = min(self.stepFor(s, steps), until - t)
      k1 = self.rates(s, t)
      k2 = self.rates(s + h/2*k1, t + h/2)
      k3 = self.rates(s + h/2*k2, t + h/2)
      k4 = self.rates(s + h*k3, t + h)
      s = s + h/6*(k1 + 2*k2 + 2*k3 + k4)
      t += h
      ts.append(t)
      ss.append(s)
    return np.array(ts), np.array(ss)


def turning(ts, ss, i):
  """the time, distance and direction of the turning point of r at step i (a parabola through i - 1, i, i + 1)"""
  r = np.hypot(ss[i - 1:i + 2, 0], ss[i - 1:i + 2, 1])
  t = ts[i - 1:i + 2]
  A = np.vstack([t*t, t, np.ones(3)]).T
  p = np.linalg.solve(A, r)
  tp = -p[1]/(2*p[0])
  ang = np.unwrap(np.arctan2(ss[i - 1:i + 2, 1], ss[i - 1:i + 2, 0]))
  q = np.linalg.solve(A, ang)
  return tp, p[0]*tp*tp + p[1]*tp + p[2], q[0]*tp*tp + q[1]*tp + q[2]


def calibrate(job):
  """the EIH orbit without the reaction that turns at the ellipse's periastron and apastron: its starting speed at
  periastron (found by the secant rule), its period (periastron to periastron) and its periastron's turn per orbit"""
  name, steps = job
  o = orbitOf(name)
  b = FieldBinary(o['m1'], o['m2'], o['a'], o['e'], None)
  b.reaction = False
  rp, ra = o['a']*(1 - o['e']), o['a']*(1 + o['e'])
  if o['e'] == 0:                    #the circle: EIH's circular speed (binary_inspiral.py), and the field turns with it
    eta = o['mu']/o['M']
    Om = math.sqrt(o['GM']/rp**3*(1 - (3 - eta)*o['GM']/(C*C*rp)))
    return name, steps, (Om*rp, 2*math.pi/Om, 0.0, 0.0)
  past = lambda ss: len(ss) > 2 and ss[-1][0]*ss[-1][2] + ss[-1][1]*ss[-1][3] < 0      #r has started to fall

  def apastron(vp):
    ts, ss = b.trace(np.array([rp, 0.0, 0.0, vp]), 2*o['P'], steps, past)
    return turning(ts, ss, len(ss) - 2)[1]

  v0 = b.states[0][3]
  v1 = v0*(1 - 1e-3)
  f0, f1 = apastron(v0) - ra, apastron(v1) - ra
  for _ in range(20):
    v0, v1, f0 = v1, v1 - f1*(v1 - v0)/(f1 - f0), f1
    f1 = apastron(v1) - ra
    if abs(f1) < 1e-12*ra:
      break
  ts, ss = b.trace(np.array([rp, 0.0, 0.0, v1]), 1.3*o['P'], steps)
  r = np.hypot(ss[:, 0], ss[:, 1])
  i = next(i for i in range(int(np.searchsorted(ts, o['P']/2)), len(r) - 1) if r[i] < r[i - 1] and r[i] <= r[i + 1])
  tp, _, angle = turning(ts, ss, i)
  return name, steps, (v1, tp, angle, abs(f1)/ra)


def orbitRun(job):
  """one orbit of EIH from periastron to periastron (the calibrated period), pulled by the field (or Burke and
  Thorne): the averages over it of the reaction's work and torque (W, N m)"""
  name, Phin, steps, (vp, period, angle, _) = job
  o = orbitOf(name)
  field = None if Phin is None else (o['Om'], NS, Phin, o['P']/period, angle/period)
  b = FieldBinary(o['m1'], o['m2'], o['a'], o['e'], field)
  ts, ss = b.trace(np.array([o['a']*(1 - o['e']), 0.0, 0.0, vp]), period, steps)
  work, torque = [], []
  for q, tq in zip(ss, ts):
    aR = b.reactionAt(q, tq)
    work.append(b.mu*aR @ q[2:])
    torque.append(b.mu*(q[0]*aR[1] - q[1]*aR[0]))
  avg = lambda f: float(np.sum((np.array(f[1:]) + np.array(f[:-1]))/2*np.diff(ts))/(ts[-1] - ts[0]))
  return name, Phin is None, steps, (avg(work), avg(torque))


def rms(grid, formula):
  """the root mean square of grid - formula over the orbit (Parseval: over the harmonics), over the formula's; and the
  best single complex multiple of the formula"""
  d = np.sum(np.abs(grid - formula)**2)
  f = np.sum(np.abs(formula)**2)
  return math.sqrt(d/f), np.sum(grid*np.conj(formula))/f


def main():
  names = [n.strip() for n in sys.argv[1].split(',')] if len(sys.argv) > 1 else list(CASES)
  folder = os.path.join(LOG_DIR, 'modelChecks', 'waveFieldEccentric_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['an eccentric binary\'s waves carried on the grid one harmonic at a time, the reaction read from the field at'
           ' the bodies, and the orbit it drives',
           'integrators: each harmonic of the wave equation by differences of fourth order along a stretched radius'
           ' (engine/wave_field.py harmonicField), %.4g a near the centre, under 1.5 times that out to a, and a 24th of'
           ' the shortest wavelength (at most a/4) far out, the edge at %g a with the outgoing wave exact there;'
           ' the source on Newton\'s ellipse at %d times round the orbit, harmonics to %d, its modes by quadrature on'
           ' %d x %d rings; point bodies by Richardson\'s rule in W^2 from W = %s; the orbit by EIH and RK4, %d steps an'
           ' orbit (the pulsar 200000) and half that' % (STEP, SOURCE_REACH + 2, SAMPLES, HARMONICS, N_THETA, N_PHI,
                                                        ', '.join('%g' % w for w in SMEARINGS), PER_ORBIT), '']
  print('\n'.join(lines), flush=True)
  results = {}
  saved = os.environ.get('WAVE_EDGES')           #a folder of an earlier run: its fields at the edge, not solved again
  with Pool(WORKERS) as pool:
    for name in names:
      o = orbitOf(name)
      line = lineFor(name)
      store = os.path.join(saved or folder, 'edge_%s.npz' % name.replace(' ', '_'))
      if saved:
        got = np.load(store)
        edge = {W: (got['grid'][i], got['exact'][i]) for i, W in enumerate(got['smearings'])}
      else:
        tk = np.arange(SAMPLES)*o['P']/SAMPLES
        phase = np.exp(-1j*o['Om']*np.outer(NS, tk))/SAMPLES        #(harmonics, times)
        sig = {W: np.zeros((len(NS), len(MODES), len(line)), dtype=complex) for W in SMEARINGS}
        for W, k, out in pool.imap_unordered(source, [(name, W, k) for W in SMEARINGS for k in range(SAMPLES)], 2):
          sig[W] += phase[:, k][:, None, None]*out[None]
        edge = dict((W, (gr, ex)) for W, gr, ex in pool.map(solve, [(name, W, sig[W]) for W in SMEARINGS]))
        np.savez(store, smearings=np.array(SMEARINGS), grid=np.array([edge[W][0] for W in SMEARINGS]),
                 exact=np.array([edge[W][1] for W in SMEARINGS]))
      results[name] = dict(o=o, line=line, edge=edge)
      print('  %s: the field solved (%d radial points)' % (name, len(line)), flush=True)
  #Richardson's rule on the field itself (linear in the source), before anything quadratic is formed from it
  rich = lambda f, g: (4*g - f)/3
  pairs = list(zip(SMEARINGS[:-1], SMEARINGS[1:]))
  fine = pairs[-1]
  table = []
  fields = {}
  for name in names:
    R = results[name]
    o = R['o']
    pE, pL = peters(o)
    lines += ['', '%s: %g + %g solar masses, a = %.6g km, e = %g, G M/c^2 a = %.3g, P = %.6g s, %d radial points'
              % (name.upper(), o['m1']/MS, o['m2']/MS, o['a']/1e3, o['e'], o['GM']/(C*C*o['a']), o['P'],
                 len(R['line']))]
    start = len(lines) - 1
    worst = max(np.max(np.abs(R['edge'][W][0] - R['edge'][W][1]))/np.max(np.abs(R['edge'][W][1])) for W in SMEARINGS)
    lines.append('  the grid against the exact outgoing solution at the edge, every mode and harmonic: %.1e of the'
                 ' largest' % worst)
    for W0, W1 in pairs:
      gr = analyse(name, rich(R['edge'][W0][0], R['edge'][W1][0]))
      ex = analyse(name, rich(R['edge'][W0][1], R['edge'][W1][1]))
      E, L, E0 = gr['energy'], gr['angular'], gr['energy0']
      work, torque = gr['balance']
      lines.append('  point bodies from W = %g and %g:' % (W0, W1))
      lines.append('    the waves far away over Peters-Mathews: energy %.6f, angular momentum %.6f; the energy from l = 0'
                   ' alone %.6f (the exact outgoing solution\'s energy: %.6f)' % (E/pE, L/pL, E0/pE, ex['energy']/pE))
      lines.append('    the potential\'s work and torque over the ellipse, over what the waves carry: %.6f, %.6f; over'
                   ' Peters-Mathews: %.6f, %.6f (exact: work %.6f)' % (-work/E, -torque/L, -work/pE, -torque/pL,
                                                                    -ex['balance'][0]/pE))
    W0, W1 = fine
    lines.append('  each part at the bodies over its formula (W = %g and %g): the root mean square difference through'
                 ' the orbit, and the best single multiple of the formula' % (W0, W1))
    parts = gr['parts']
    form = gr['formula']
    for p, label in (('a', 'a (A = h^00, l = 2)'), ('b', 'b (B = h^0i, l = 1)'), ('d', 'd (D = h^ij, l = 0)'),
                     ('Phi', 'the potential')):
      d, z = rms(parts[p], form[p])
      lines.append('    %-22s %.2e, multiple %.6f, phase %+.1e rad' % (label, d, abs(z), np.angle(z)))
    d, z = rms(form['Phi'], form['BT'])
    lines.append('    (the formulas\' potential against Burke and Thorne\'s: %.1e; b\'s antisymmetric part: %.1e of b)'
                 % (d, gr['twist']))
    lines.append('  Burke and Thorne\'s work over the ellipse over Peters-Mathews: %.9f; the quadrupole formula\'s power'
                 ' from the sampled orbit over it: %.9f' % (-gr['btBalance'][0]/pE, gr['quad']/pE))
    fields[name] = (o['Om'], NS, parts['Phi'])
    for row in gr['per']:
      table.append([name, row[0]] + ['%.9e' % q for q in row[1:]])
    print('\n'.join(lines[start:]), flush=True)
  with open(os.path.join(folder, 'harmonics.csv'), 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['case', 'n', 'the waves\' power (W)', 'the quadrupole formula\'s (W)', 'the field\'s work (W)',
                'Burke and Thorne\'s work (W)'])
    w.writerows(table)
  #the orbits
  cal = [(name, s) for name in names for s in (CASES[name].get('steps', PER_ORBIT),
                                               CASES[name].get('steps', PER_ORBIT)//2)]
  with Pool(min(WORKERS, len(cal))) as pool:
    calib = {(n, s): q for n, s, q in pool.map(calibrate, cal)}
  jobs = [(n, P, s, calib[(n, s)]) for n, s in cal for P in (fields[n][2], None)]
  with Pool(min(WORKERS, len(jobs))) as pool:
    runs = {(n, bt, s): q for n, bt, s, q in pool.map(orbitRun, jobs)}
  lines += ['', 'THE ORBIT: EIH from periastron for one orbit, pulled by the field\'s potential (point bodies from W = %g'
            ' and %g) and by Burke and Thorne\'s from its own state; work and torque over the orbit, over Peters-'
            'Mathews for the ellipse. the orbit is started at the ellipse\'s periastron with the speed'
            ' that brings it to the ellipse\'s apastron; the field follows it, stretched to its period and turned with'
            ' its periastron' % fine]
  for name in names:
    for s in (CASES[name].get('steps', PER_ORBIT), CASES[name].get('steps', PER_ORBIT)//2):
      vp, period, angle, miss = calib[(name, s)]
      lines.append('  %-16s %6d steps: the speed at periastron %.9f of Newton\'s, the period %.9f of the ellipse\'s,'
                   ' the periastron\'s turn %.4e rad an orbit (apastron missed by %.0e)' %
                   (name, s, vp/FieldBinary(*(orbitOf(name)[k] for k in ('m1', 'm2', 'a', 'e')), None).states[0][3],
                    period/orbitOf(name)['P'], angle, miss))
  for name in names:
    o = orbitOf(name)
    steps = CASES[name].get('steps', PER_ORBIT)
    for s in (steps, steps//2):
      gW, gT = runs[(name, False, s)]
      bW, bT = runs[(name, True, s)]
      a, e, P = o['a'], o['e'], calib[(name, s)][1]
      pE, pL = peters(o)
      lines.append('  %-20s %6d steps: field %.6f, %.6f; Burke and Thorne %.6f, %.6f; field over Burke and Thorne'
                   ' %.7f, %.7f' % (name, s, -gW/pE, -gT/pL, -bW/pE, -bT/pL, gW/bW, gT/bT))
      if name == 'pulsar':
        E = -G*o['m1']*o['m2']/(2*a)
        f = (1 + 73/24*e*e + 37/96*e**4)/(1 - e*e)**3.5
        gr_ = -192*math.pi*G**(5/3)/(5*C**5)*(P/(2*math.pi))**(-5/3)*f*o['m1']*o['m2']/o['M']**(1/3)
        lines.append('    the pulsar: the orbit\'s own P = %.3f s, e = %.7f; dP/dt from the field %.5e, from Burke and'
                     ' Thorne %.5e, GR\'s (Peters-Mathews) %.5e: the field\'s over GR\'s %.6f' %
                     (P, e, -1.5*P/E*gW, -1.5*P/E*bW, gr_, (-1.5*P/E*gW)/gr_))
      print('\n'.join(lines[-2 if name == 'pulsar' else -1:]), flush=True)
  lines.append('  observed, less the Galaxy\'s part: 0.9983 +- 0.0016 of GR\'s (Weisberg and Huang 2016)')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
