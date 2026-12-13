"""
step W6 of notes/second-order-waves.md, its first part: the carried field's near zone in the waves' source, from the
model's own field on a grid

step W4 (studies/second_order_quadrupole_model.py) found the near zone of the field the model carries, W's cross part
(Fock's) and its motion part, sum m v v/r, worth A2 = 10/3 - 94 nu/3 + 12 nu^2 and B1 = 4/3 - 8 nu/3 of the review's
eq. 449, with W taken from Fock's closed form. here W's cross part is instead the model's own: the field solved by
Poisson's equation, mode by mode on spheres about the centre of mass, from the cross stress of two Gaussian-smeared
bodies, as engine/wave_field.py and studies/second_order_field.py carry it. its motion part is each smeared body's
potential times (v v - delta v^2), a closed form

that field goes into the c^-4 terms of Sigma (Blanchet's review, eq. 135a) where W appears,
-(1/pi)[W_ab d_a d_b V + grad V . grad W_kk], with V the smeared bodies' potential, and the term is integrated on
rings against the quadrupole's x<xx> - x<zz> (alpha, which gives A2) and x<yy> - x<zz> (beta, which gives B1):

  inside R_n     the grid: Gauss-Legendre in theta, even in phi, Simpson's rule in r
  beyond R_n     the finite part at infinity of the same term with Fock's W, from step W3's far expansion
                 (studies/second_order_quadrupole_any.py): carrying the near-zone field out to the wave zone would add
                 a spurious term (the design's question 1)
  the bodies     smeared, width w; the bodies' own terms of W3 (W_kk at each body in sigma) are not added: with smeared
                 bodies the field's integral holds them (the point terms of d_a d_b V at each body)

each body's own motion field met by its own potential grows as 1/w, by exactly
sum_a (16/3) m_a^2 v_a^2 y_a^2/(sqrt(pi) w) (a smeared body's self-energy; Hadamard's partie finie, which step W3 uses,
drops it). that is taken away, and the rest is fitted as c0 + c1 w + c2 w^2 through five widths, read at w = 0

  A2's share = (alpha_cross + alpha_motion)/nu     B1's share = beta_motion/nu     (the cross part gives no beta)

expected: the shares agree with W4's fractions to about 1e-3 (the extrapolation's spread); the answer does not
depend on R_n; the grid's W agrees with Fock's far from the bodies to O(w^2)

settings (environment):
  RATIOS   the mass ratios X1 = m1/m, default "0.5 0.7"
  WIDTHS   the smearing widths, default "0.1 0.075 0.05 0.0375 0.025"; each width w has L = 3.2/w, 2L x 4L rings and a
           radial step w/25 out to r = 1.5, growing beyond
  RN       the near-zone radius R_n, default 4 (separations); CHECK=1 (the default) also reruns the middle width with
           the radial step divided and L multiplied by 1.5, and every width at 2 R_n
run: python3 studies/second_order_wave_grid.py      (about 25 minutes a ratio, and 5 GB of memory at the finest width)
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
from engine.logger import LOG_DIR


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


def run(X1, w, L, nth, nph, Rn, hIn=0.004, Rout=60.0, verbose=False):
  t0 = time.time()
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
  if verbose: print('  sources %.0fs, %d radii' % (time.time() - t0, nr), flush=True)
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
  if verbose: print('  Poisson %.0fs' % (time.time() - t0), flush=True)
  #the integrand on the rings inside R_n: W's cross part from the grid, its motion part sum m (v v - delta v^2) U_a/m_a
  vel = (np.array([0.0, 1 - X1, 0.0]), np.array([0.0, -X1, 0.0]))
  I3 = np.eye(3)
  names = ['C.Y', 'C.V', 'Mx.Y', 'Mx.V', 'Mo.Y', 'Mo.V']
  vals = np.zeros((6, nIn))
  for i in range(1, nIn):
    P = r[i]*sph.n
    F = sph.values(fld[:, :, :, i])                    #(9, nth, nph)
    Wt = np.zeros((3, 3) + F.shape[1:])
    for k, (a, b) in enumerate(pairs):
      Wt[a, b] = F[k]; Wt[b, a] = F[k]
    gW = F[6:9]
    fl = B.fields(P)
    H = fl[0][2] + fl[1][2]; g = fl[0][1] + fl[1][1]
    py = r[i]**2*(sph.n[0]**2 - sph.n[2]**2); pv = r[i]**2*(sph.n[1]**2 - sph.n[2]**2)
    term = lambda Wab, gWkk, Hb, gb: -(np.einsum('ab...,ab...->...', Wab, Hb) + np.einsum('a...,a...->...', gb, gWkk))/math.pi
    tc = term(Wt, gW, H, g)
    tx = 0.0; to = 0.0
    for A in (0, 1):
      T = np.outer(vel[A], vel[A]) - I3*vel[A].dot(vel[A])
      Ua, gUa = fl[A][0]/B.m[A], fl[A][1]/B.m[A]
      WM = B.m[A]*T.reshape(3, 3, 1, 1)*Ua
      gM = B.m[A]*np.trace(T)*gUa
      for Bb in (0, 1):
        t = term(WM, gM, fl[Bb][2], fl[Bb][1])
        if A == Bb: to = to + t
        else: tx = tx + t
    for k, (tt, pp) in enumerate(((tc, py), (tc, pv), (tx, py), (tx, pv), (to, py), (to, pv))):
      vals[k, i] = np.sum(sph.W*pp*tt)*r[i]**2
  inner = dict(zip(names, cumInt(vals, type('L', (), {'dr': line.dr[:nIn]})())[:, -1]))
  if verbose: print('  rings %.0fs' % (time.time() - t0), flush=True)
  return inner, line, fld, sph, B, r[nIn - 1]


_FAR = {}
def far(X1, R0):
  """the finite part beyond R0 of each entry with Fock's W (step W3's far expansion): C.Y, C.V, M.Y, M.V"""
  import sympy as sp
  H = HERE
  if 'w4' not in _FAR:
    spec = importlib.util.spec_from_file_location('w4', os.path.join(H, 'second_order_quadrupole_model.py'))
    w4 = importlib.util.module_from_spec(spec); spec.loader.exec_module(w4)
    _FAR['w4'] = w4
  w4 = _FAR['w4']
  if X1 not in _FAR:
    ints, yp = w4.buildTagged(X1)
    on = {w4.wS1: 0, w4.wS2: 0, w4.s1: 1, w4.s2: 1}
    fns = {}
    for key in ('S.Y', 'S.V'):
      e = ints[key].subs(on)
      for t, sub in (('C', {w4.wC: 1, w4.wM: 0}), ('M', {w4.wC: 0, w4.wM: 1})):
        ex = e.subs(sub) - e.subs({w4.wC: 0, w4.wM: 0})
        fns[t + '.' + key[-1]] = sp.lambdify((w4.x, w4.y, w4.z, w4.R1, w4.R2, w4.v), ex, modules='numpy', cse=True)
    _FAR[X1] = (fns, yp)
  fns, yp = _FAR[X1]
  with np.errstate(all='ignore'):
    I = w4.w3.Integrator(fns, yp, R0=R0)
    return {k: I.far(k, 1.0)[0] for k in fns}



def entries(X1, w, Rn, fine=1.0):
  """alpha and beta of W's cross and motion parts at one width (the grid inside R_n, the finite part beyond)"""
  L = int(round(3.2/w*fine))
  hIn = w/25/fine
  inner, line, fld, sph, B, Rl = run(X1, w, L, 2*L, 4*L, Rn, hIn=hIn)
  fr = far(X1, Rl)
  return {'C.Y': inner['C.Y'] + fr['C.Y'], 'C.V': inner['C.V'] + fr['C.V'],
          'M.Y': inner['Mx.Y'] + inner['Mo.Y'] + fr['M.Y'], 'M.V': inner['Mx.V'] + inner['Mo.V'] + fr['M.V']}, L, hIn, Rl


def selfEnergy(X1):
  """the own motion pair's 1/w coefficient: body a has v_a = y_a = the other's mass"""
  return sum(16/3*mb**2*ma**2*mb**2/math.sqrt(math.pi) for ma, mb in ((X1, 1 - X1), (1 - X1, X1)))


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderWaveGrid_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  ratios = [float(q) for q in os.environ.get('RATIOS', '0.5 0.7').split()]
  widths = [float(q) for q in os.environ.get('WIDTHS', '0.1 0.075 0.05 0.0375 0.025').split()]
  Rn = float(os.environ.get('RN', 4))
  check = os.environ.get('CHECK', '1') == '1'
  lines = ['THE CARRIED FIELD\'S NEAR ZONE IN THE WAVES\' SOURCE, FROM THE MODEL\'S OWN FIELD ON A GRID '
           '(step W6 of notes/second-order-waves.md, first part)',
           'method: W\'s cross part by Poisson\'s equation mode by mode (spheres about the centre of mass, fourth-order '
           'radial sums) from the smeared bodies\' cross stress; its motion part in closed form; Sigma\'s W terms on '
           'rings inside R_n = %g (Gauss-Legendre in theta, even in phi, Simpson in r), the finite part beyond from step '
           'W3\'s far expansion; widths %s, each with L = 3.2/w and radial step w/25; the own motion pair\'s 1/w taken '
           'away exactly, the rest fitted as c0 + c1 w + c2 w^2 and read at w = 0' % (Rn, ' '.join('%g' % q for q in widths)), '']
  def say(t):
    lines.append(t)
    print(t, flush=True)
  def series(X1, R):
    """each width's entries at near-zone radius R, the own motion pair's 1/w taken away, and their zero-width fits"""
    t0 = time.time()
    say('  near-zone radius %g' % R)
    say('  %8s %5s %8s %9s %13s %13s %13s %13s' % ('width', 'L', 'step', 'R_n', 'alpha cross', 'beta cross',
                                                    'alpha motion', 'beta motion'))
    rows = []
    for w in widths:
      e, L, hIn, Rl = entries(X1, w, R)
      e['M.Y'] -= selfEnergy(X1)/w
      rows.append(e)
      say('  %8.4f %5d %8.5f %9.4f %13.8f %13.8f %13.8f %13.8f   (%.0fs)' % (w, L, hIn, Rl, e['C.Y'], e['C.V'],
                                                                         e['M.Y'], e['M.V'], time.time() - t0))
    W = np.array(widths)
    zero, spread = {}, {}
    for k in ('C.Y', 'C.V', 'M.Y', 'M.V'):
      v = np.array([r[k] for r in rows])
      fits = [np.polyfit(W, v, 2)[-1]]
      if len(W) > 4:
        fits += [np.polyfit(W[1:], v[1:], 2)[-1], np.polyfit(W, v, 3)[-1]]
      zero[k], spread[k] = fits[0], max(abs(f - fits[0]) for f in fits)
    say('  at zero width (spread of the fits): alpha cross %.5f (%.0e), alpha motion %.5f (%.0e), beta motion %.5f '
        '(%.0e), beta cross %.5f' % (zero['C.Y'], spread['C.Y'], zero['M.Y'], spread['M.Y'], zero['M.V'],
                                     spread['M.V'], zero['C.V']))
    return rows, zero
  for X1 in ratios:
    nu = X1*(1 - X1)
    t0 = time.time()
    say('X1 = %.3f, nu = %.4f' % (X1, nu))
    rows, zero = series(X1, Rn)
    A2 = (zero['C.Y'] + zero['M.Y'])/nu
    B1 = (zero['M.V'] + zero['C.V'])/nu
    A2w = 10/3 - 94*nu/3 + 12*nu**2
    B1w = 4/3 - 8*nu/3
    say('  the near zone\'s share: A2 %.5f (step W4, from Fock\'s W: %.5f; difference %.1e), B1 %.5f (W4: %.5f; '
        'difference %.1e)' % (A2, A2w, A2 - A2w, B1, B1w, B1 - B1w))
    if check:
      wm = widths[len(widths)//2]
      base = rows[len(widths)//2]
      e2 = entries(X1, wm, Rn, fine=1.5)[0]; e2['M.Y'] -= selfEnergy(X1)/wm
      say('  check at width %g: a finer grid (step / 1.5, L x 1.5) moves alpha cross by %.1e, alpha motion by %.1e, '
          'beta motion by %.1e' % (wm, e2['C.Y'] - base['C.Y'], e2['M.Y'] - base['M.Y'], e2['M.V'] - base['M.V']))
      z2 = series(X1, 2*Rn)[1]
      A2b = (z2['C.Y'] + z2['M.Y'])/nu
      B1b = (z2['M.V'] + z2['C.V'])/nu
      say('  check of R_n: at zero width, R_n = %g gives A2 %.5f and B1 %.5f, %.1e and %.1e from R_n = %g (at one '
          'width the two differ by order w^2, the smeared bodies\' change to the far field)' % (
            2*Rn, A2b, B1b, A2b - A2, B1b - B1, Rn))
    say('  (%.0fs)' % (time.time() - t0))
    say('')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  with np.errstate(all='ignore'):
    main()
