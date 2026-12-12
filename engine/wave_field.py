"""
a field carried by its wave equation on a grid: the first step to carrying space's trace-free part (notes/
trace-free-field-design.md). it solves

  (1/c^2) d^2 psi/dt^2 - laplacian psi = 4 pi sigma          (its retarded solution: psi = integral sigma_ret/|x - x'|)

in three dimensions, for each of a few modes psi = sum f_lm(r, t) Y_lm(theta, phi), Y_lm the orthonormal spherical
harmonics. in flat space the modes do not mix, so each is a wave on a line: with u = r f,

  (1/c^2) d^2 u/dt^2 = d^2 u/dr^2 - l (l + 1) u/r^2 + 4 pi r sigma_lm

(a grid in the orbital plane alone would carry line sources: a wave falling off as r^-1/2, with tails. this is the
three-dimensional field, shown in the plane afterwards.) the angle is held by the modes - one (l, m) per row - rather
than by points in theta: in flat space that is exact and the axis needs no care; a background that mixes the modes
would need the points

the line: r(s) = h_out s - (h_out - h_in) n_in tanh(s/n_in) for s = 0, 1, 2, ...: steps of h_in near the centre (out
to about h_in n_in), growing to h_out far out. at r = 0, u = 0 and u is odd in r (u ~ r^(l+1), l + 1 odd for the
modes used here, or with the even ones taken as odd: f ~ r^l is regular either way to the order of the differences).
differences of fourth order in s, Runge-Kutta's rule in time (the method of lines)

letting waves leave: Sommerfeld's condition at the edge, du/dt = -c du/dr (exact for a wave going straight out,
l = 0; it reflects some of a wave with l > 0), behind a sponge - the last stretch of the line, where du/dt is damped
at a rate rising smoothly from 0 to SPONGE c/width. the reflection is measured, not assumed: a study moves the edge
out and compares

reading: f_lm at a radius (a cubic through the four nearest points). exact: the outgoing solution for a source
sigma_lm(r) e^{i omega t} (omega > 0),

  f_lm(r) = -4 pi i k [h_l(kr) integral_0^r j_l(kr') sigma r'^2 dr' + j_l(kr) integral_r^inf h_l(kr') sigma r'^2 dr']

(k = omega/c; j_l, y_l the spherical Bessel functions, h_l = j_l - i y_l, which goes out as e^{-ikr}); and
amplitudeAtInfinity takes a reading out to r -> infinity along h_l, for the waves' far amplitude and flux
"""
import math
import numpy as np
from engine.constants import C

SPONGE = 10.0     #the sponge's strongest damping, in c/width (studies/wave_field.py: 4 wavelengths wide at 10 reflect
                  #2e-4 of an l = 2 wave; 2 wide at 3, 3e-3)


def sphericalBessel(l, z):
  """j_l(z) and y_l(z) for arrays z > 0: y by upward recurrence (stable); j by its series where z < l + 8, upward
  beyond (stable there)"""
  z = np.asarray(z, dtype=float)
  y0, y1 = -np.cos(z)/z, -np.cos(z)/z**2 - np.sin(z)/z
  j0, j1 = np.sin(z)/z, np.sin(z)/z**2 - np.cos(z)/z
  ys, js = [y0, y1], [j0, j1]
  for n in range(1, l):
    ys.append((2*n + 1)/z*ys[n] - ys[n - 1])
    js.append((2*n + 1)/z*js[n] - js[n - 1])
  y, j = ys[l], js[l]
  small = z < l + 8
  if np.any(small):
    zs = z[small]
    term = zs**l/np.prod(np.arange(1, 2*l + 2, 2, dtype=float))
    total = term.copy()
    for k in range(1, 60):
      term = term*(-zs*zs/2)/(k*(2*l + 2*k + 1))
      total += term
    j = np.where(small, 0.0, j)
    j[small] = total
  return j, y


def legendre(l, m, x):
  """P_l^m(x), m >= 0 (with Condon and Shortley's sign)"""
  x = np.asarray(x, dtype=float)
  p = (-1)**m*np.prod(np.arange(1, 2*m, 2, dtype=float))*(1 - x*x)**(m/2)
  if l == m:
    return p
  q = x*(2*m + 1)*p
  for n in range(m + 2, l + 1):
    p, q = q, ((2*n - 1)*x*q - (n + m - 1)*p)/(n - m)
  return q


def harmonic(l, m, theta, phi):
  """the orthonormal Y_lm (Y_l,-m = (-1)^m conj Y_lm)"""
  if m < 0:
    return (-1)**m*np.conj(harmonic(l, -m, theta, phi))
  norm = math.sqrt((2*l + 1)/(4*math.pi)*math.factorial(l - m)/math.factorial(l + m))
  return norm*legendre(l, m, np.cos(theta))*np.exp(1j*m*np.asarray(phi))


class Line:
  """the radial grid: r(s) at s = 0 .. n - 1, with r' and r''"""

  def __init__(self, hIn, hOut, nIn, rMax):
    self.hIn, self.hOut, self.nIn = hIn, hOut, nIn
    s = np.arange(0.0, 10*nIn + rMax/hOut + 10)
    r = hOut*s - (hOut - hIn)*nIn*np.tanh(s/nIn)
    n = int(np.searchsorted(r, rMax)) + 1
    self.s = s[:n]
    self.r = r[:n]
    th = np.tanh(self.s/nIn)
    self.dr = hOut - (hOut - hIn)*(1 - th*th)
    self.d2r = 2*(hOut - hIn)/nIn*th*(1 - th*th)

  def __len__(self):
    return len(self.r)


class WaveField:
  """
  modes [(l, m)], each carried as u = r f on the line, with its source sigma(t) -> (modes, points) complex. step(dt)
  moves it on; read(r) gives f_lm there
  """

  def __init__(self, line, modes, source, spongeWidth, c=C):
    self.line, self.modes, self.source, self.c = line, list(modes), source, c
    n = len(line)
    self.u = np.zeros((len(self.modes), n), dtype=complex)
    self.v = np.zeros_like(self.u)
    self.t = 0.0
    r = line.r
    self.ll = np.array([l*(l + 1) for l, _ in self.modes], dtype=float)[:, None]
    with np.errstate(divide='ignore'):
      self.inv2 = np.where(r > 0, 1/np.maximum(r, 1e-300)**2, 0.0)
    edge = r[-1]
    q = np.clip((r - (edge - spongeWidth))/spongeWidth, 0, 1)
    self.damp = SPONGE*c/spongeWidth*q*q*(3 - 2*q)

  def derivatives(self, u):
    """du/dr and d^2u/dr^2 (fourth order in s; u odd at r = 0; one-sided at the edge)"""
    n = u.shape[1]
    ext = np.concatenate([-u[:, 2:0:-1], u, np.zeros((u.shape[0], 2), dtype=u.dtype)], axis=1)
    #beyond the edge: extrapolated with a quartic through the last five points
    ext[:, n + 2] = 5*u[:, -1] - 10*u[:, -2] + 10*u[:, -3] - 5*u[:, -4] + u[:, -5]
    ext[:, n + 3] = 15*u[:, -1] - 40*u[:, -2] + 45*u[:, -3] - 24*u[:, -4] + 5*u[:, -5]
    a, b, c, d, e = ext[:, :-4], ext[:, 1:-3], ext[:, 2:-2], ext[:, 3:-1], ext[:, 4:]
    us = (a - 8*b + 8*d - e)/12
    uss = (-a + 16*b - 30*c + 16*d - e)/12
    dr, d2r = self.line.dr, self.line.d2r
    return us/dr, (uss - d2r*us/dr)/(dr*dr)

  def rates(self, t, u, v):
    ur, urr = self.derivatives(u)
    sigma = self.source(t)
    a = self.c**2*(urr - self.ll*u*self.inv2 + 4*math.pi*self.line.r*sigma) - self.damp*v
    du = v.copy()
    du[:, -1] = -self.c*ur[:, -1]     #Sommerfeld's condition at the edge: u_t = -c u_r
    a[:, -1] = 0.0
    a[:, 0] = 0.0
    return du, a

  def step(self, dt):
    t, u, v = self.t, self.u, self.v
    k1u, k1v = self.rates(t, u, v)
    k2u, k2v = self.rates(t + dt/2, u + dt/2*k1u, v + dt/2*k1v)
    k3u, k3v = self.rates(t + dt/2, u + dt/2*k2u, v + dt/2*k2v)
    k4u, k4v = self.rates(t + dt, u + dt*k3u, v + dt*k3v)
    self.u = u + dt/6*(k1u + 2*k2u + 2*k3u + k4u)
    self.v = v + dt/6*(k1v + 2*k2v + 2*k3v + k4v)
    self.u[:, 0] = 0.0
    self.v[:, 0] = 0.0
    self.t = t + dt

  def read(self, r, u=None):
    """f_lm at r (each mode), by a cubic in s through the four nearest points"""
    u = self.u if u is None else u
    line = self.line
    i = int(np.searchsorted(line.r, r)) - 1
    i = min(max(i, 1), len(line) - 3)
    s = np.interp(r, line.r[i - 1:i + 3], line.s[i - 1:i + 3])
    xs = line.s[i - 1:i + 3]
    w = np.array([np.prod([(s - xs[k])/(xs[j] - xs[k]) for k in range(4) if k != j]) for j in range(4)])
    return (u[:, i - 1:i + 3] @ w)/r

  def profile(self, rs, u=None):
    """f_lm at each of rs: (modes, len(rs))"""
    return np.array([self.read(r, u) for r in rs]).T


def simpson(values, line, n):
  """the integral of values over the line's first n points, dr = r'(s) ds, by Simpson's rule in s (its last interval
  by the trapezium rule when n - 1 is odd: the sources here are negligible there)"""
  g = values[:n]*line.dr[:n]
  if n < 2:
    return 0.0
  m = n if n % 2 == 1 else n - 1
  total = (g[0] + g[m - 1] + 4*g[1:m - 1:2].sum() + 2*g[2:m - 1:2].sum())/3 if m >= 3 else 0.0
  if m < n:
    total += (g[m - 1] + g[m])/2
  return total


def exact(l, k, line, sigma, r):
  """the outgoing solution's f_lm at r, for the source sigma (sampled on the line) times e^{i omega t} (k = omega/c >
  0): the module notes' formula, by Simpson's rule in s, split at the grid point nearest r"""
  z = k*np.maximum(line.r, 1e-30)
  jr, yr = sphericalBessel(l, z)
  hr = jr - 1j*yr
  w = sigma*line.r*line.r
  n = int(np.argmin(np.abs(line.r - r))) + 1
  inner = simpson(jr*w, line, n)
  outer = simpson((hr*w)[n - 1:], _Tail(line, n - 1), len(line) - n + 1)
  j, y = sphericalBessel(l, np.array([k*r]))
  return -4j*math.pi*k*((j[0] - 1j*y[0])*inner + j[0]*outer)


class _Tail:
  def __init__(self, line, i):
    self.dr = line.dr[i:]


def harmonicField(l, k, line, sigmas):
  """
  the field of one harmonic of a repeating source: each sigma (sampled on the line) times e^{i omega t}, omega = k c
  of either sign, and u = r f the solution of the wave equation at that frequency,

    u'' - l (l + 1) u/r^2 + k^2 u = -4 pi r sigma,

  by the same differences of fourth order in s as WaveField, solved at once (no stepping in time). at the centre u is
  odd in r for l even and even for l odd (u ~ r^(l+1)); at the edge, where the source has ended, u is the outgoing
  wave r h_l(kr) times a constant, exactly (outgoing), so nothing is reflected and the edge can be just beyond the
  source. returns f_lm at each point of the line, (len(sigmas), points)
  """
  sigmas = np.atleast_2d(np.asarray(sigmas, dtype=complex))
  n = len(line) - 1                        #unknowns u_1 .. u_n; u_0 = 0
  r, dr, d2r = line.r, line.dr, line.d2r
  rs = lambda s: line.hOut*s - (line.hOut - line.hIn)*line.nIn*math.tanh(s/line.nIn)
  g = lambda rr: rr*outgoing(l, k, rr)
  ghost = [g(rs(line.s[-1] + q))/g(r[-1]) for q in (1, 2)]
  parity = (-1)**(l + 1)
  d2 = np.array([-1, 16, -30, 16, -1])/12
  d1 = np.array([1, -8, 0, 8, -1])/12
  A = np.zeros((n, n), dtype=complex)
  for i in range(1, n + 1):
    row = d2/dr[i]**2 - d2r[i]/dr[i]**3*d1
    row[2] += k*k - l*(l + 1)/r[i]**2
    for j, c in zip(range(i - 2, i + 3), row):
      if j == 0:
        continue
      if j < 0:
        A[i - 1, -j - 1] += parity*c
      elif j > n:
        A[i - 1, n - 1] += ghost[j - n - 1]*c
      else:
        A[i - 1, j - 1] += c
  b = (-4*math.pi*r[1:]*sigmas[:, 1:]).T
  u = np.linalg.solve(A, b).T
  f = np.zeros((len(sigmas), n + 1), dtype=complex)
  f[:, 1:] = u/r[1:]
  return f


def harmonicFieldOn(l, k, line, sigmas, coefficients, out):
  """
  harmonicField on a background: one harmonic of the field, u = r f, where the wave's equation has the general radial
  form

    A u'' + B u' + C u = -4 pi r sigma,      (A, B, C) = coefficients(r), C including -l (l + 1)/r^2

  (flat space is A = 1, B = 0, C = k^2 - l (l + 1)/r^2). A and C must be even in r and B odd, so that u keeps its
  parity at the centre, (-1)^(l+1). out(r) is the outgoing wave on the background beyond the source, whose ratio
  between the last points fills the ghost points, as outgoing's r h_l(kr) does for flat space. the equations are
  banded (five points), and solved as such, so the edge can be hundreds of wavelengths out. returns f_lm at each point
  of the line, (len(sigmas), points)
  """
  sigmas = np.atleast_2d(np.asarray(sigmas, dtype=complex))
  n = len(line) - 1
  r, dr, d2r = line.r, line.dr, line.d2r
  rs = lambda s: line.hOut*s - (line.hOut - line.hIn)*line.nIn*math.tanh(s/line.nIn)
  ghost = [out(rs(line.s[-1] + q))/out(r[-1]) for q in (1, 2)]
  parity = (-1)**(l + 1)
  d2 = np.array([-1, 16, -30, 16, -1])/12
  d1 = np.array([1, -8, 0, 8, -1])/12
  band = np.zeros((n, 7), dtype=complex)         #row i, column j at band[i, j - i + 2]: j - i from -2 to 4
  for i in range(1, n + 1):
    a2, b1, c0 = coefficients(r[i])
    row = (a2*(d2/dr[i]**2 - d2r[i]/dr[i]**3*d1) + b1*d1/dr[i]).astype(complex)
    row[2] += c0
    for j, c in zip(range(i - 2, i + 3), row):
      if j == 0:
        continue
      col = -j if j < 0 else (n if j > n else j)
      band[i - 1, col - i + 2] += parity*c if j < 0 else (ghost[j - n - 1]*c if j > n else c)
  u = _bandedSolve(band, (-4*math.pi*r[1:]*sigmas[:, 1:]).T).T
  f = np.zeros((len(sigmas), n + 1), dtype=complex)
  f[:, 1:] = u/r[1:]
  return f


def _bandedSolve(band, b):
  """A x = b for A with two diagonals below the main one and two above, stored as harmonicFieldOn's band (room left
  for the fill-in that row swaps bring, two more above): Gaussian elimination with partial pivoting"""
  band, b = band.copy(), b.astype(complex)
  n = len(band)
  for k in range(n):
    rows = range(k, min(k + 3, n))
    p = max(rows, key=lambda i: abs(band[i, k - i + 2]))
    hi = min(k + 5, n)
    if p != k:
      rk = band[k, k - k + 2:hi - k + 2].copy()
      band[k, 2:hi - k + 2] = band[p, k - p + 2:hi - p + 2]
      band[p, k - p + 2:hi - p + 2] = rk
      b[[k, p]] = b[[p, k]]
    piv = band[k, 2]
    for i in range(k + 1, min(k + 3, n)):
      fac = band[i, k - i + 2]/piv
      if fac != 0:
        band[i, k - i + 2:hi - i + 2] -= fac*band[k, 2:hi - k + 2]
        b[i] -= fac*b[k]
  x = np.zeros_like(b)
  for k in range(n - 1, -1, -1):
    hi = min(k + 5, n)
    x[k] = (b[k] - band[k, 3:hi - k + 2] @ x[k + 1:hi])/band[k, 2]
  return x


def outgoing(l, k, r):
  """the outgoing h_l at kr for a mode going as e^{i omega t}, k = omega/c of either sign: h_l = j_l - i y_l for
  omega > 0, its conjugate for omega < 0"""
  j, y = sphericalBessel(l, np.array([abs(k)*r]))
  return j[0] - 1j*np.sign(k)*y[0]


def standing(l, k, r, f):
  """
  the part of the field that does work on its source: half the retarded field less the advanced. outside the source
  the retarded mode is C h_l(kr) and, for the same source, (retarded - advanced)/2 = C j_l(kr) everywhere - a
  standing wave, regular at the centre, fixed by the outgoing amplitude alone. f: the mode read at r, outside the
  source; returns C, so that the standing part at any r' is C j_l(|k| r')
  """
  return f/outgoing(l, k, r)


def amplitudeAtInfinity(l, k, r, f):
  """r f taken out to infinity along the outgoing h_l (k > 0): the coefficient A of e^{-ikr} in r f -> A e^{-ikr}"""
  j, y = sphericalBessel(l, np.array([k*r]))
  h = j[0] - 1j*y[0]
  return f/(h*k)*(1j)**(l + 1)     #f = C h_l(kr) outside the source, and r h_l(kr) -> i^(l+1) e^{-ikr}/k
