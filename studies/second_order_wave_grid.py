"""
step W6 of notes/second-order-waves.md: the waves' quadrupole at the second order from the model's own fields on a
grid, piece by piece, against step W4's split and the review's A2 and B1 (eq. 449)

steps W3 and W4 (studies/second_order_quadrupole_any.py, studies/second_order_quadrupole_model.py) built the
quadrupole from Theorem 7 of Blanchet's review with general relativity's closed forms: point bodies with Hadamard's
partie finie, and Fock's function for W's cross part. here the field terms are carried on rings about the centre of
mass with the model's own fields instead:

  the bodies          Gaussian-smeared, width w (the smeared bodies of engine/wave_field.py), and the result taken to
                      zero width through five widths
  W's cross part      solved by Poisson's equation mode by mode from the smeared bodies' cross stress, as
                      studies/second_order_field.py does: the carried field's near zone
  W's motion part     each smeared body's potential times (v v - delta v^2), a closed form
  W's self parts      each body's own second-order field in harmonic coordinates, m^2 (n n - delta)/4 rho^2, softened
                      within w of the body by 1 - exp(-rho^2/2w^2) (it only meets the other body's fields)
  the field terms     Sigma's c^-4 terms (projected on x<xx> - x<zz> for alpha and x<yy> - x<zz> for beta), Sigma_k's
                      c^-2 terms (x<xyk>), Sigma_ab's field stress (x<xxpq> - x<zzpq>) and V^2 (x<xx> - x<zz>), each
                      split as step W4 splits it: the bodies and the first-order field, the carried field's near zone,
                      the carried field's source, each body's own W at the other. each body alone is left out: the
                      model drops it (it moves rigidly with the body and radiates nothing), and W4 found it gives 0
  beyond R_n          the finite part at infinity of each term from step W3's far expansion
  the bodies' weights each body's density in the other's metric and Theorem 7's compact terms, exact, from W3. the
                      point terms of the second derivatives at the other body, (4/3) m_a W_kk and -(8/3) m_a V_b.v_a,
                      are not added: the smeared bodies' fields hold them

two pieces grow as 1/w, each a smeared body's self-energy met by the other's field, and their coefficients are exact:
  each body's own motion field met by its own potential (the near zone)   sum_a (16/3) m_a^2 v_a^2 y_a^2/(sqrt(pi) w)
  -(7/2pi) U_b |grad U_a|^2 (the first-order field)                       -14 sum_a m_a^2 m_b y_a^2/(sqrt(pi) w)
(both in alpha only: beta's projection vanishes at the bodies). Hadamard's partie finie drops them, so they are taken
away, and the rest of each term is fitted as c0 + c1 w + c2 w^2 through the widths and read at w = 0

the retardation. the terms that carry it (W3's r^2/14, r^4/504 and r^2/189 weights and the V^2 term's time
derivatives) are taken as Theorem 7 gives them in the sum. the part "retardation" shows that the grid's own wave
equation supplies them: the smeared bodies' density in (l, m) = (2, 2) and (3, 3) is carried by engine/wave_field.py's
harmonicField (the wave equation at one frequency, by fourth-order differences, with an outgoing edge) at six values
of k, the far field divided by the static moment is fitted as 1 - a k^2 + b k^4 - ..., and a and b are compared with
the expansion of j_l, M_(l+4)/(2(2l+3) M_(l+2)) and M_(l+6)/(8(2l+3)(2l+5) M_(l+2)) (M_n = int r^n sigma_lm dr). for a
point at y these are y^2/14 and y^4/504 (l = 2), y^2/18 (l = 3): Theorem 7's weights

expected: each part agrees with W4's fractions, and the whole with eq. 449, to about 1e-3 (the extrapolation's spread)

settings (environment):
  RATIOS   the mass ratios X1 = m1/m, default "0.5 0.7"
  WIDTHS   the smearing widths, default "0.1 0.075 0.05 0.0375 0.025"; each width w has L = 3.2/w, 2L x 4L rings and a
           radial step w/25 out to r = 1.5, growing beyond
  RN       the near-zone radius R_n, default 4 (separations)
  PARTS    which parts to run, default "retardation grid"
  CHECK    1 (the default) also reruns the middle width with the radial step divided and L multiplied by 1.5;
           2 also reruns every width at 2 R_n
run: python3 studies/second_order_wave_grid.py      (about 15 minutes a ratio, 25 with CHECK=2, and 5 GB of memory at the finest width)
writes logs/modelChecks/secondOrderWaveGrid_<datetime>/summary.log
"""
import importlib.util
import math
import os
import sys
import time
from datetime import datetime
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))   #the project folder, for engine/
import numpy as np
import sympy as sp
from engine.logger import LOG_DIR

_spec = importlib.util.spec_from_file_location('w4', os.path.join(HERE, 'second_order_quadrupole_model.py'))
w4 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(w4)
w3 = w4.w3

KEYS = [('S.Y', 0.0), ('S.Y', 1.0), ('S.V', 1.0), ('K.M', 1.0), ('AB.Y', 0.0), ('VV.Y', 0.0)]
GRPS = ['first', 'near', 'source', 'ownW']
NAMES = {'first': w4.GROUPS[0], 'near': w4.GROUPS[1], 'source': w4.GROUPS[2], 'ownW': w4.GROUPS[4]}


def normLegendre(L, x):
  """Y_lm(theta, 0) for 0 <= m <= l <= L at x = cos theta, fully normalized, Condon-Shortley phase"""
  s = np.sqrt(1 - x*x)
  P = np.zeros((L + 1, L + 1, len(x)))
  P[0, 0] = math.sqrt(1/(4*math.pi))
  for m in range(1, L + 1):
    P[m, m] = -math.sqrt((2*m + 1)/(2*m))*s*P[m - 1, m - 1]
  for m in range(0, L):
    P[m + 1, m] = math.sqrt(2*m + 3)*x*P[m, m]
  for m in range(0, L + 1):
    for l in range(m + 2, L + 1):
      a = math.sqrt((4*l*l - 1)/(l*l - m*m))
      b = math.sqrt(((l - 1)**2 - m*m)/(4*(l - 1)**2 - 1))
      P[l, m] = a*(x*P[l - 1, m] - b*P[l - 2, m])
  return P


class Sphere:
  def __init__(self, L, nth, nph):
    self.L, self.nth, self.nph = L, nth, nph
    ct, self.wt = np.polynomial.legendre.leggauss(nth)
    self.ct = ct
    self.phi = 2*math.pi*np.arange(nph)/nph
    st = np.sqrt(1 - ct*ct)
    C, F = np.meshgrid(ct, self.phi, indexing='ij')
    S = np.sqrt(1 - C*C)
    self.n = np.stack([S*np.cos(F), S*np.sin(F), C])          #(3, nth, nph)
    self.P = normLegendre(L, ct)
    self.W = self.wt[:, None]*np.full(nph, 2*math.pi/nph)[None, :]

  def modes(self, v):
    """v (..., nth, nph) real -> c (..., L+1, L+1) for m >= 0"""
    F = np.fft.rfft(v, axis=-1)[..., :self.L + 1]*(2*math.pi/self.nph)     #(..., nth, m)
    return np.einsum('...tm,t,lmt->...lm', F, self.wt, self.P)

  def values(self, c):
    """c (..., L+1, L+1) -> the real function on the rings (..., nth, nph)"""
    G = np.einsum('...lm,lmt->...tm', c, self.P)                            #(..., nth, m)
    X = np.zeros(G.shape[:-1] + (self.nph//2 + 1,), complex)
    X[..., :self.L + 1] = G
    return np.fft.irfft(X, n=self.nph, axis=-1)*self.nph


def cumInt(g, line):
  """cumulative integral of g dr from 0, fourth order in s (g sampled on the line), along the last axis"""
  h = g*line.dr
  n = h.shape[-1]
  seg = np.zeros(h.shape[:-1] + (n - 1,), h.dtype)
  seg[..., 1:-1] = (-h[..., :-3] + 13*h[..., 1:-2] + 13*h[..., 2:-1] - h[..., 3:])/24
  seg[..., 0] = (h[..., 0] + h[..., 1])/2
  seg[..., -1] = (h[..., -2] + h[..., -1])/2
  out = np.zeros_like(h)
  out[..., 1:] = np.cumsum(seg, axis=-1)
  return out


class Radii:
  """r(s) at s = 0, 1, 2, ...: steps of h out to r1, then growing by 1/tau a step out to rMax"""
  def __init__(self, h, r1, rMax, tau=60.0):
    s1 = round(r1/h)
    s = np.arange(0.0, s1 + tau*math.log(1 + (rMax - s1*h)/(h*tau)) + 2)
    self.r = np.where(s <= s1, h*s, s1*h + h*tau*(np.exp((s - s1)/tau) - 1))
    self.dr = np.where(s <= s1, h, h*np.exp((s - s1)/tau))

  def __len__(self):
    return len(self.r)


class Bodies:
  def __init__(self, X1, w):
    self.m = (X1, 1 - X1)
    self.y = (np.array([1 - X1, 0.0, 0.0]), np.array([-X1, 0.0, 0.0]))
    self.w = w

  def fields(self, P):
    """for each body: U, grad U (3, ...), Hessian (3, 3, ...) of the Gaussian-smeared potential at points P (3, ...)"""
    out = []
    w = self.w
    c = math.sqrt(2/math.pi)/w
    for m, y in zip(self.m, self.y):
      d = P - y.reshape((3,) + (1,)*(P.ndim - 1))
      rho = np.sqrt(np.sum(d*d, axis=0))
      small = rho < 1e-3*w
      r = np.where(small, 1.0, rho)
      q = r/(math.sqrt(2)*w)
      t = 1/(1 + 0.3275911*q)
      E = 1 - t*(0.254829592 + t*(-0.284496736 + t*(1.421413741 + t*(-1.453152027 + t*1.061405429))))*np.exp(-q*q)
      e = np.exp(-r*r/(2*w*w))
      E1 = c*e
      E2 = -c*e*r/(w*w)
      U = m*E/r
      U1 = m*(E1/r - E/r**2)
      U2 = m*(E2/r - 2*E1/r**2 + 2*E/r**3)
      #at the centre: U = m c, U' = 0, U'' = -m c/(3 w^2) (the series)
      U = np.where(small, m*c, U)
      n = d/r
      g = U1*n
      g = np.where(small, 0.0, g)
      I = np.eye(3).reshape((3, 3) + (1,)*(P.ndim - 1))
      H = U2*n[:, None]*n[None, :] + (U1/r)*(I - n[:, None]*n[None, :])
      H = np.where(small, -m*c/(3*w*w)*I, H)
      out.append((U, g, H))
    return out




def stf3(i, j, k, X, r2):
  d = lambda a, b: 1.0 if a == b else 0.0
  return X[i]*X[j]*X[k] - r2/5*(d(i, j)*X[k] + d(i, k)*X[j] + d(j, k)*X[i])


def stf4(i, j, p, q, X, r2):
  d = lambda a, b: 1.0 if a == b else 0.0
  idx = (i, j, p, q)
  pairs = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)), ((1, 2), (0, 3)), ((1, 3), (0, 2)), ((2, 3), (0, 1))]
  return (X[i]*X[j]*X[p]*X[q] - r2/7*sum(d(idx[P[0]], idx[P[1]])*X[idx[Q[0]]]*X[idx[Q[1]]] for P, Q in pairs)
          + r2**2/35*(d(i, j)*d(p, q) + d(i, p)*d(j, q) + d(i, q)*d(j, p)))


def wTerm(Wab, gWkk, H, g):
  """Sigma's W terms, -(1/pi)[W_ab d_a d_b V + grad V . grad W_kk]"""
  return -(np.einsum('ab...,ab...->...', Wab, H) + np.einsum('a...,a...->...', g, gWkk))/math.pi


def fieldTerms(fl, tags, vel):
  """Sigma's c^-4 terms without W, Sigma_k's c^-2 terms, at the ring points, from the bodies' fields with tags"""
  U = sum(t*f[0] for t, f in zip(tags, fl))
  g = sum(t*f[1] for t, f in zip(tags, fl))
  Vi = sum(t*v.reshape(3, 1, 1)*f[0] for t, v, f in zip(tags, vel, fl))
  dtV = -sum(t*np.einsum('a,a...->...', v, f[1]) for t, v, f in zip(tags, vel, fl))
  ddtV = -sum(t*np.einsum('ab...,b->a...', f[2], v) for t, v, f in zip(tags, vel, fl))
  dV = sum(t*f[1][:, None]*v.reshape(1, 3, 1, 1) for t, v, f in zip(tags, vel, fl))        #dV[a, b] = d_a V_b
  FS = (-3.5/math.pi*U*np.einsum('a...,a...->...', g, g)
        - 2/math.pi*np.einsum('a...,a...->...', Vi, ddtV)
        - dtV**2/(2*math.pi)
        + 2/math.pi*np.einsum('ab...,ba...->...', dV, dV))
  FK = 0.75/math.pi*dtV*g + np.einsum('q...,kq...->k...', g, dV - dV.transpose(1, 0, 2, 3))/math.pi
  return U, g, FS, FK


class Rings:
  """the projections on the rings of one sphere"""
  def __init__(self, P):
    X = P
    r2 = np.einsum('a...,a...->...', X, X)
    self.Y = X[0]**2 - X[2]**2
    self.V = X[1]**2 - X[2]**2
    self.M = np.array([stf3(0, 1, k, X, r2) for k in range(3)])
    self.T = np.array([[stf4(0, 0, p, q, X, r2) - stf4(2, 2, p, q, X, r2) for q in range(3)] for p in range(3)])


def selfW(m, y, w, P):
  """a body's own W in harmonic coordinates, m^2 (n n - delta)/4 rho^2, softened within w: W_ab and grad W_kk"""
  d = P - y.reshape((3,) + (1,)*(P.ndim - 1))
  rho = np.sqrt(np.sum(d*d, axis=0))
  rho = np.maximum(rho, 1e-12)
  n = d/rho
  e = np.exp(-rho*rho/(2*w*w))
  f = 1 - e
  fp = rho/(w*w)*e
  I = np.eye(3).reshape((3, 3) + (1,)*(P.ndim - 1))
  Wab = m*m/4*f/rho**2*(n[:, None]*n[None, :] - I)
  gWkk = -m*m/2*(fp/rho**2 - 2*f/rho**3)*n
  return Wab, gWkk


def run(X1, w, L, Rn, hIn, Rout=60.0):
  """every key's (KEYS) value in every group (GRPS) inside R_n, at one width"""
  nth, nph = 2*L, 4*L
  B = Bodies(X1, w)
  line = Radii(hIn, 1.5, Rout)
  sph = Sphere(L, nth, nph)
  nr = len(line)
  #sources on every ring: S_ab = dU1_a dU2_b + dU2_a dU1_b (6) and d_i S_kk (3)
  pairs = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]
  src = np.zeros((9, L + 1, L + 1, nr), complex)
  for i in range(1, nr):
    P = line.r[i]*sph.n
    (U1, g1, H1), (U2, g2, H2) = B.fields(P)
    S = [g1[a]*g2[b] + g2[a]*g1[b] for a, b in pairs]
    dS = [2*(np.einsum('a...,a...->...', H1[k], g2) + np.einsum('a...,a...->...', g1, H2[k])) for k in range(3)]
    src[:, :, :, i] = sph.modes(np.array(S + dS))
  #Poisson, W = (1/4 pi) int S/|x - x'|: f_lm(R) = (1/(2l+1)) [R^-(l+1) int_0^R s r^(l+2) dr + R^l int_R^inf s r^(1-l) dr]
  r = line.r
  nIn = int(np.searchsorted(r, Rn)) + 1
  fld = np.zeros((9, L + 1, L + 1, nIn), complex)
  rr = np.where(r > 0, r, 1.0)
  for l in range(L + 1):
    s = src[:, l, :, :]
    rmin = 0.3*1e-30**(1.0/max(l, 1)) if l > 0 else 0.0     #below it this mode's field and source are negligible
    keep = r > rmin
    rk = np.where(keep, r, 1.0)
    inner = cumInt(np.where(keep, s*rk**(l + 2), 0.0), line)
    h = np.where(keep, s*rk**(1.0 - l), 0.0)*line.dr
    seg = np.zeros(h.shape[:-1] + (h.shape[-1] - 1,), complex)
    seg[..., 1:-1] = (-h[..., :-3] + 13*h[..., 1:-2] + 13*h[..., 2:-1] - h[..., 3:])/24
    seg[..., 0] = (h[..., 0] + h[..., 1])/2
    seg[..., -1] = (h[..., -2] + h[..., -1])/2
    outer = np.zeros_like(h)
    outer[..., :-1] = np.cumsum(seg[..., ::-1], axis=-1)[..., ::-1]            #from the far end inwards
    f = np.where(keep, (rk**(-(l + 1.0))*inner + rk**float(l)*outer)/(2*l + 1), 0.0)
    fld[:, l, :, :] = f[..., :nIn]
  r = line.r
  #the rings inside R_n
  I3 = np.eye(3)
  out = {(k, v, gname): np.zeros(nIn) for k, v in KEYS for gname in GRPS}
  ownMotion = np.zeros(nIn)
  for i in range(1, nIn):
    P = r[i]*sph.n
    R = Rings(P)
    F = sph.values(fld[:, :, :, i])
    Wc = np.zeros((3, 3) + F.shape[1:])
    for k, (a, b) in enumerate(pairs):
      Wc[a, b] = F[k]; Wc[b, a] = F[k]
    gWc = F[6:9]
    fl = B.fields(P)
    Hall = fl[0][2] + fl[1][2]
    gall = fl[0][1] + fl[1][1]
    ws = sph.W*r[i]**2
    def add(key, v, gname, val):
      if (key, v, gname) in out:
        out[(key, v, gname)][i] = np.sum(ws*val)
    for v in (0.0, 1.0):
      vel = (np.array([0.0, (1 - X1)*v, 0.0]), np.array([0.0, -X1*v, 0.0]))
      #the bodies and the first-order field: both bodies' less each alone
      U, g, FS, FK = fieldTerms(fl, (1, 1), vel)
      parts = [fieldTerms(fl, t, vel) for t in ((1, 0), (0, 1))]
      FSx = FS - parts[0][2] - parts[1][2]
      FKx = FK - parts[0][3] - parts[1][3]
      UUx = U**2 - parts[0][0]**2 - parts[1][0]**2
      add('S.Y', v, 'first', R.Y*FSx); add('S.V', v, 'first', R.V*FSx)
      add('K.M', v, 'first', np.einsum('k...,k...->...', R.M, FKx))
      add('VV.Y', v, 'first', R.Y*UUx)
      #the carried field's source: Sigma_ab's cross stress
      add('AB.Y', v, 'source', np.einsum('pq...,p...,q...->...', R.T, fl[0][1], fl[1][1])*2/(4*math.pi))
      #the carried field's near zone: W's cross part (the grid) and motion part, with both bodies' fields
      WM = sum((np.outer(vv, vv) - I3*vv.dot(vv)).reshape(3, 3, 1, 1)*f[0] for vv, f in zip(vel, fl))
      gM = sum(-2*vv.dot(vv)*f[1] for vv, f in zip(vel, fl))
      t = wTerm(Wc + WM, gWc + gM, Hall, gall)
      add('S.Y', v, 'near', R.Y*t); add('S.V', v, 'near', R.V*t)
      if v == 1.0:
        to = sum(wTerm((np.outer(vv, vv) - I3*vv.dot(vv)).reshape(3, 3, 1, 1)*f[0], -2*vv.dot(vv)*f[1], f[2], f[1])
                 for vv, f in zip(vel, fl))
        ownMotion[i] = np.sum(ws*R.Y*to)
      #each body's own W at the other: its self part with the other body's fields
      t = 0.0
      for a in (0, 1):
        Wab, gWkk = selfW(B.m[a], B.y[a], w, P)
        t = t + wTerm(Wab, gWkk, fl[1 - a][2], fl[1 - a][1])
      add('S.Y', v, 'ownW', R.Y*t); add('S.V', v, 'ownW', R.V*t)
  dr = type('L', (), {'dr': line.dr[:nIn]})()
  res = {k: cumInt(val, dr)[-1] for k, val in out.items()}
  return res, r[nIn - 1], cumInt(ownMotion, dr)[-1]


_FAR = {}
def far(X1, R0):
  """the finite part beyond R0 of every key in every group, with general relativity's closed forms (W3's far
  expansion; beyond R_n the model's fields are those closed forms to the order needed)"""
  if X1 not in _FAR:
    ints, yp = w4.buildTagged(X1)
    fns = {}
    for key, e in ints.items():
      if key == 'AB.Y':
        F0 = e.subs({w4.s1: 1, w4.s2: 1})
        own = e.subs({w4.s1: 1, w4.s2: 0}) + e.subs({w4.s1: 0, w4.s2: 1})
        parts = {'source': F0 - own}
      else:
        parts = w4.split(e)
      for gname in GRPS:
        if gname in parts and sp.simplify(parts[gname]) != 0:
          fns[(key, gname)] = sp.lambdify((w4.x, w4.y, w4.z, w4.R1, w4.R2, w4.v), parts[gname], modules='numpy',
                                          cse=True)
    _FAR[X1] = (fns, yp)
  fns, yp = _FAR[X1]
  I = w3.Integrator(fns, yp, R0=R0)
  return {(k, v, gname): (I.far((k, gname), v)[0] if (k, gname) in fns else 0.0) for k, v in KEYS for gname in GRPS}


def poles(X1):
  """the 1/w coefficients: (key, v, group) -> c"""
  ms = ((X1, 1 - X1), (1 - X1, X1))
  own = sum(16/3*mb**2*ma**2*mb**2 for ma, mb in ms)/math.sqrt(math.pi)          #v_a = y_a = the other's mass
  first = -14*sum(ma**2*mb*mb**2 for ma, mb in ms)/math.sqrt(math.pi)
  return {('S.Y', 1.0, 'near'): own, ('S.Y', 0.0, 'first'): first, ('S.Y', 1.0, 'first'): first}


def widthValues(X1, w, Rn, fine=1.0):
  L = int(round(3.2/w*fine))
  hIn = w/25/fine
  res, Rl, ownM = run(X1, w, L, Rn, hIn)
  fr = far(X1, Rl)
  pl = poles(X1)
  vals = {k: res[k] + fr[k] - pl.get(k, 0.0)/w for k in res}
  return vals, L, hIn, Rl, ownM


def compactTotals(drop):
  """W3's compact terms as (alpha, beta, gamma) totals by the tag of W_kk at the bodies, leaving out each body's terms
  at the positions in drop (its third: the point terms of the second derivatives)"""
  tot = [0, 0, 0]
  for n_, (c, n, f) in enumerate(w4.compact):
    if n_ % 8 in drop:
      continue
    dc = w4.ddt(c, n)
    for i in range(3):
      tot[i] += sp.expand(f*dc[i])
  out = {}
  tS, tC, tM = w4.tS, w4.tC, w4.tM
  for name, sub in (('rest', {tS: 0, tC: 0, tM: 0}), ('S', {tS: 1, tC: 0, tM: 0}), ('C', {tS: 0, tC: 1, tM: 0}),
                    ('M', {tS: 0, tC: 0, tM: 1})):
    out[name] = [t.subs(sub) for t in tot]
  for name in ('S', 'C', 'M'):
    out[name] = [sp.expand(out[name][i] - out['rest'][i]) for i in range(3)]
  return out


def ledger(X1v, zero):
  """each part's A2 and B1, and the whole's, from the zero-width values, as step W4's ledger"""
  X1r = sp.nsimplify(X1v)
  nuv = X1r*(1 - X1r)
  ct = compactTotals({2})
  eps, ww = w4.eps, w4.w
  R = w4.R
  def groupTotal(gname):
    get = lambda k, v: sp.Float(zero[(k, v, gname)])
    parts = [((get('S.Y', 0.0) + ww**2*(get('S.Y', 1.0) - get('S.Y', 0.0)), get('S.V', 1.0), 0), 0, eps**2),
             ((0, 0, 2*get('K.M', 1.0)), 1, -R(20, 21)*eps**2),
             ((get('AB.Y', 0.0), 0, 0), 2, R(5, 54)*eps**2),
             ((get('VV.Y', 0.0), 0, 0), 2, -eps**2/(2*sp.pi))]
    tot = [0, 0, 0]
    for c, n, f in parts:
      dc = w4.ddt(tuple(sp.sympify(q) for q in c), n)
      for i in range(3):
        tot[i] += f*dc[i]
    return tot
  plus = lambda a_, b_: [a_[i] + b_[i] for i in range(3)]
  sub = lambda T: [sp.sympify(t).subs(w4.X1, X1r) for t in T]
  rows = {NAMES['first']: plus(sub(ct['rest']), groupTotal('first')),
          NAMES['near']: plus(plus(sub(ct['C']), sub(ct['M'])), groupTotal('near')),
          NAMES['source']: groupTotal('source'),
          NAMES['ownW']: plus(sub(ct['S']), groupTotal('ownW'))}
  out = {k: w4.AB(T, nuv) for k, T in rows.items() if k != NAMES['first']}
  whole = w4.AB([sum(T[i] for T in rows.values()) for i in range(3)], nuv)
  out[NAMES['first']] = (whole[0] - sum(out[k][0] for k in out), whole[1] - sum(out[k][1] for k in out if k != NAMES['first']))
  return float(nuv), out, whole


def retardation(X1, say, w=0.1):
  """the grid's wave equation against Theorem 7's retardation weights"""
  from engine.wave_field import Line, harmonicField, sphericalBessel, simpson
  L = 8
  sph = Sphere(L, 2*L + 8, 4*L + 8)
  B = Bodies(X1, w)
  say('RETARDATION FROM THE GRID\'S WAVE EQUATION (X1 = %g, Gaussian bodies of width %g): the far field\'s k^2 and k^4 '
      'coefficients against the expansion of j_l (Theorem 7\'s weights)' % (X1, w))
  for hIn in (0.01, 0.005):
    line = Line(hIn, hIn, 10, 2.5)
    sig = np.zeros((L + 1, L + 1, len(line)), complex)
    for i, r in enumerate(line.r):
      P = r*sph.n
      rho = sum(m*(2*math.pi*w*w)**-1.5*np.exp(-np.sum((P - y.reshape(3, 1, 1))**2, axis=0)/(2*w*w))
                for m, y in zip(B.m, B.y))
      sig[:, :, i] = sph.modes(rho[None])[0]
    for l in (2, 3):
      s = sig[l, l]
      M = lambda n: simpson(s*line.r**n, line, len(line))
      ks = np.array([0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
      R = []
      for k in ks:
        f = harmonicField(l, k, line, [s])[0]
        j, y = sphericalBessel(l, np.array([k*line.r[-1]]))
        I = f[-1]/(-4j*math.pi*k*(j[0] - 1j*y[0]))
        R.append((I*(15 if l == 2 else 105)/(k**l*M(l + 2))).real)
      c = np.polyfit(ks**2, R, 3)[::-1]
      a = (M(l + 4)/(2*(2*l + 3)*M(l + 2))).real
      b = (M(l + 6)/(8*(2*l + 3)*(2*l + 5)*M(l + 2))).real
      say('  radial step %.3f, l = %d: static %.9f; k^2 %.9f against %.9f (%.1e); k^4 %.9f against %.9f (%.1e)' % (
          hIn, l, c[0], -c[1], a, -c[1] - a, c[2], b, c[2] - b))
  say('')


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderWaveGrid_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  ratios = [float(q) for q in os.environ.get('RATIOS', '0.5 0.7').split()]
  widths = [float(q) for q in os.environ.get('WIDTHS', '0.1 0.075 0.05 0.0375 0.025').split()]
  Rn = float(os.environ.get('RN', 4))
  check = int(os.environ.get('CHECK', '1'))
  lines = ['THE SECOND-ORDER QUADRUPOLE FROM THE MODEL\'S OWN FIELDS ON A GRID (step W6 of notes/second-order-waves.md)',
           'method: Gaussian bodies of widths %s, each with L = 3.2/w (2L x 4L rings) and radial step w/25; W\'s '
           'cross part by Poisson\'s equation mode by mode (fourth-order radial sums); Sigma\'s field terms on rings '
           'inside R_n = %g (Gauss-Legendre in theta, even in phi, Simpson in r), the finite part beyond from step '
           'W3\'s far expansion; the two self-energy poles taken away exactly, the rest fitted as c0 + c1 w + c2 w^2 '
           'and read at w = 0; the bodies\' weights exact (W3), without the point terms the smeared fields hold'
           % (' '.join('%g' % q for q in widths), Rn), '']
  def say(t):
    lines.append(t)
    print(t, flush=True)
  parts = os.environ.get('PARTS', 'retardation grid').split()
  if 'retardation' in parts:
    retardation(ratios[0], say)
  def series(X1, R):
    t0 = time.time()
    rows = []
    for w in widths:
      vals, L, hIn, Rl, ownM = widthValues(X1, w, R)
      rows.append(vals)
      say('  width %.4f (L %d, step %.5f, R_n %.4f, %.0fs): ' % (w, L, hIn, Rl, time.time() - t0) +
          '  '.join('%s %s %g %.7f' % (g, k, v, vals[(k, v, g)]) for g in GRPS for k, v in KEYS
                    if abs(vals[(k, v, g)]) > 1e-12))
    W = np.array(widths)
    zero, spread = {}, {}
    for key in rows[0]:
      v = np.array([r[key] for r in rows])
      fits = [np.polyfit(W, v, 2)[-1]]
      if len(W) > 4:
        fits += [np.polyfit(W[1:], v[1:], 2)[-1], np.polyfit(W, v, 3)[-1]]
      zero[key], spread[key] = fits[0], max(abs(f - fits[0]) for f in fits)
    return rows, zero, spread
  for X1 in (ratios if 'grid' in parts else []):
    t0 = time.time()
    nu = X1*(1 - X1)
    say('X1 = %.3f, nu = %.4f' % (X1, nu))
    rows, zero, spread = series(X1, Rn)
    say('  at zero width (spread of the fits):')
    for g in GRPS:
      say('    %-8s ' % g + '  '.join('%s %g %.6f (%.0e)' % (k, v, zero[(k, v, g)], spread[(k, v, g)])
                                      for k, v in KEYS if abs(zero[(k, v, g)]) > 1e-12))
    nuv, out, whole = ledger(X1, zero)
    #the spread's effect on A2 and B1: each value's spread through the same ledger, added in size
    dA = dB = 0.0
    for key in zero:
      if spread[key] > 0:
        z2 = dict(zero); z2[key] = zero[key] + spread[key]
        o2 = ledger(X1, z2)[2]
        dA += abs(o2[0] - whole[0]); dB += abs(o2[1] - whole[1])
    nuq = sp.nsimplify(X1)*(1 - sp.nsimplify(X1))
    w4frac = {w4.GROUPS[1]: (sp.Rational(10, 3) - sp.Rational(94, 3)*nuq + 12*nuq**2, sp.Rational(4, 3) - sp.Rational(8, 3)*nuq),
              w4.GROUPS[2]: (sp.Rational(4, 63)*(2 - 7*nuq + nuq**2), -sp.Rational(4, 63)*(2 - 7*nuq + nuq**2)),
              w4.GROUPS[4]: (-sp.Rational(2, 3) + 5*nuq, 0)}
    A2t = -461/1512 - 18395*nu/1512 - 241*nu**2/1512
    B1t = 1607/378 - 1681*nu/378 + 229*nu**2/378
    w4frac[w4.GROUPS[0]] = (A2t - sum(float(q[0]) for q in w4frac.values()), B1t - sum(float(q[1]) for q in w4frac.values()))
    say('  %-40s %12s %12s %12s %12s' % ('part', 'A2, grid', 'A2, W4', 'B1, grid', 'B1, W4'))
    for k in (w4.GROUPS[0], w4.GROUPS[1], w4.GROUPS[2], w4.GROUPS[4]):
      say('  %-40s %12.5f %12.5f %12.5f %12.5f' % (k, out[k][0], float(w4frac[k][0]), out[k][1], float(w4frac[k][1])))
    say('  %-40s %12.5f %12.5f %12.5f %12.5f' % ('the whole (and the review, eq. 449)', whole[0], A2t, whole[1], B1t))
    say('  the whole less the review: A2 %.1e, B1 %.1e; the fits\' spread carried through: A2 %.1e, B1 %.1e' % (
        whole[0] - A2t, whole[1] - B1t, dA, dB))
    if check >= 1:
      wm = widths[len(widths)//2]
      base = rows[len(widths)//2]
      e2 = widthValues(X1, wm, Rn, fine=1.5)[0]
      big = max(e2, key=lambda k: abs(e2[k] - base[k]))
      say('  check at width %g: a finer grid (step / 1.5, L x 1.5) moves the values by at most %.1e (%s %s %g)' % (
          wm, abs(e2[big] - base[big]), big[2], big[0], big[1]))
    if check >= 2:
      z2 = series(X1, 2*Rn)[1]
      wh2 = ledger(X1, z2)[2]
      say('  check of R_n: at zero width, R_n = %g gives A2 %.5f and B1 %.5f, %.1e and %.1e from R_n = %g' % (
          2*Rn, wh2[0], wh2[1], wh2[0] - whole[0], wh2[1] - whole[1], Rn))
    say('  (%.0fs)' % (time.time() - t0))
    say('')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  with np.errstate(all='ignore'):
    main()
