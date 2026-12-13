"""
step B of notes/second-order-design.md: is the near zone of the field the model carries (engine/wave_field.py) the
part of general relativity's second-order space that the model's flow lacks?

general relativity's space at c^-4 gains 4 W_ij (step A, studies/second_order_space.py), and for bodies at rest

  lap W_ij = -4 pi G (sigma_ij - delta_ij sigma_kk) - d_i U d_j U

the field the model carries, psi_ij (h_ij = (4G/c^4) psi_ij, studies/wave_field.py), obeys a wave equation whose near
zone is Poisson's, with the bodies' momentum flux sum m v v and the field's cross stress (Landau and Lifshitz's form,
engine/wave_source.py):

  lap psi_ij = -4 pi sum m v_i v_j delta - (d_i U1 d_j U2 + d_i U2 d_j U1 - delta_ij grad U1 . grad U2)/G

lap (W_ij - (1/2) delta_ij W_kk) = -4 pi G sigma_ij - (d_i U d_j U - (1/2) delta_ij |grad U|^2), whose matter part is
sum m v v and whose field part's cross term is G psi's: so G psi = W - (1/2) delta W exactly, at this order. a term
f delta_ij is a rescaling and leaves the Cotton-York tensor unchanged, so 4 G psi and 4 W have the same one. the bodies' own terms (U1 with U1) are each body's alone: each moves with its body, and in the model's
slicing one body's space is flat. this study checks the cross term

GR's cross term in closed form (Fock's function): lap_x ln(r1 + r2 + r12) = 1/(r1 r2), so

  W_cross_ij = -G^2 m1 m2 (d/dy1_i d/dy2_j + d/dy1_j d/dy2_i) ln(r1 + r2 + r12)     (y1, y2 the bodies)

which falls off at large r, as the Poisson solution does, so the two are the same function if the sources are

cases:
  identity   sympy: the closed form's laplacian against its source, at points (0 to rounding)
  field      psi_cross by Poisson's equation, mode by mode (Y_lm up to L), from wave_field.py's smeared bodies (Gaussians
             of width W a) and its cross stress, against the closed form at points away from the bodies: for W = 0.1,
             0.05 and 0.025, so that the smearing's part (W^2) shows; point bodies by Richardson's rule in W^2; and
             with L and the radial step changed, to show the rest has converged
  geometry   the closed form's Cotton-York tensor at the same points, across the binary and not only in a tide (step
             A's setting): it goes as m1 m2, so it is 0 if either mass is

units G = a = 1 (a the separation), m1 = 1, m2 = 1/2 (unequal, so that no symmetry hides an error), the bodies at rest on
the x axis about their centre of mass

run: python3 studies/second_order_field.py     (about two minutes; needs sympy)
writes logs/modelChecks/secondOrderField_<datetime>/summary.log
"""
import math
import os
import sys
from datetime import datetime
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import sympy as sp
from engine.logger import LOG_DIR
from engine.wave_field import Line, harmonic, simpson, _Tail
from second_order_space import cotton

M1, M2 = 1.0, 0.5
Y1 = np.array([M2/(M1 + M2), 0.0, 0.0])
Y2 = np.array([-M1/(M1 + M2), 0.0, 0.0])
REACH = 80.0                          #the source is taken out to here (it falls off as r^-4)
N_THETA, N_PHI = 160, 320
POINTS = [(0.12, 0.05, 0.03), (0.1, 0.9, 0.4), (-1.3, 0.6, -0.5), (2.2, -1.4, 0.9), (0.4, 0.2, 1.6)]
PAIRS = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)]

x, y, z = X = sp.symbols('x y z', real=True)


def closedForm():
  """GR's W_cross_ij - (1/2) delta_ij W_cross_kk, as sympy expressions in x, y, z (G = 1)"""
  a = sp.symbols('a0:3', real=True)
  b = sp.symbols('b0:3', real=True)
  r1 = sp.sqrt(sum((X[i] - a[i])**2 for i in range(3)))
  r2 = sp.sqrt(sum((X[i] - b[i])**2 for i in range(3)))
  r12 = sp.sqrt(sum((a[i] - b[i])**2 for i in range(3)))
  g = sp.log(r1 + r2 + r12)
  at = dict(zip(a + b, [sp.nsimplify(v) for v in list(Y1) + list(Y2)]))
  W = [[(-M1*M2*(sp.diff(g, a[i], b[j]) + sp.diff(g, a[j], b[i]))).subs(at) for j in range(3)] for i in range(3)]
  tr = sum(W[i][i] for i in range(3))
  return W, [[W[i][j] - (tr/2 if i == j else 0) for j in range(3)] for i in range(3)]


def potential(m, y0):
  return m/sp.sqrt(sum((X[i] - y0[i])**2 for i in range(3)))


def identity(W):
  """the largest |lap W_ij + (d_i U1 d_j U2 + d_j U1 d_i U2)| at the points, against the source's size there"""
  U1, U2 = potential(M1, [sp.nsimplify(v) for v in Y1]), potential(M2, [sp.nsimplify(v) for v in Y2])
  worst, size = 0.0, 0.0
  for i, j in PAIRS:
    src = sp.diff(U1, X[i])*sp.diff(U2, X[j]) + sp.diff(U1, X[j])*sp.diff(U2, X[i])
    lap = sum(sp.diff(W[i][j], v, 2) for v in X)
    f = sp.lambdify(X, lap + src, 'math')
    s = sp.lambdify(X, src, 'math')
    for p in POINTS:
      worst, size = max(worst, abs(f(*p))), max(size, abs(s(*p)))
  return worst, size


def erf(q):
  """Abramowitz and Stegun 7.1.26, as wave_field.py's"""
  t = 1/(1 + 0.3275911*q)
  return 1 - t*(0.254829592 + t*(-0.284496736 + t*(1.421413741 + t*(-1.453152027 + t*1.061405429))))*np.exp(-q*q)


def crossStress(P, W):
  """4 pi tau_cross_ij at the points P (n, 3), for wave_field.py's Gaussian bodies of width W (G = 1): the six
  components in PAIRS' order. as wave_field.py's stress(), with the bodies at rest"""
  gs = []
  for m, y0 in ((M1, Y1), (M2, Y2)):
    d = P - y0
    r = np.sqrt(np.einsum('ij,ij->i', d, d))
    share = erf(r/(math.sqrt(2)*W)) - math.sqrt(2/math.pi)*(r/W)*np.exp(-r*r/(2*W*W))
    gs.append(-m*share[:, None]*d/np.maximum(r, 1e-300)[:, None]**3)
  g1, g2 = gs
  dot = np.einsum('ij,ij->i', g1, g2)
  return np.array([g1[:, i]*g2[:, j] + g2[:, i]*g1[:, j] - (dot if i == j else 0.0) for i, j in PAIRS])


class Sphere:
  """the rings at each radius: Gauss-Legendre in theta, even in phi; Y_lm's projections by a Fourier transform in phi
  and Legendre's functions in theta"""

  def __init__(self, L):
    self.L = L
    ct, wt = np.polynomial.legendre.leggauss(N_THETA)
    self.theta = np.arccos(ct)
    self.wt = wt
    self.phi = 2*math.pi*np.arange(N_PHI)/N_PHI
    T, F = np.meshgrid(self.theta, self.phi, indexing='ij')
    self.n = np.column_stack([(np.sin(T)*np.cos(F)).ravel(), (np.sin(T)*np.sin(F)).ravel(), np.cos(T).ravel()])
    #Y_lm(theta, 0) for m >= 0: Y_lm = P[l, m](theta) e^{i m phi}
    self.P = np.zeros((L + 1, L + 1, N_THETA))
    for l in range(L + 1):
      for m in range(l + 1):
        self.P[l, m] = harmonic(l, m, self.theta, 0.0).real

  def modes(self, values):
    """values (k, N_THETA*N_PHI) real -> c[k, l, m] for m >= 0, the coefficients of Y_lm (those of m < 0 follow, the
    function being real)"""
    v = values.reshape(len(values), N_THETA, N_PHI)
    F = np.fft.fft(v, axis=2)[:, :, :self.L + 1]*(2*math.pi/N_PHI)          #integral of v e^{-i m phi} d phi
    return np.einsum('kmt,t,lmt->klm', F.transpose(0, 2, 1), self.wt, self.P)

  def value(self, c, theta, phi):
    """the real function sum c_lm Y_lm at one direction, from the m >= 0 coefficients"""
    total = np.zeros(c.shape[0])
    for l in range(self.L + 1):
      for m in range(l + 1):
        term = c[:, l, m]*harmonic(l, m, theta, phi)
        total += term.real if m == 0 else 2*term.real
    return total


def poisson(W, L, line, targets):
  """psi_cross at the points targets (each a radius on the line): its modes, f_lm(R) = (4 pi/(2l + 1))
  [R^-(l+1) integral_0^R sigma r^(l+2) dr + R^l integral_R^inf sigma r^(1-l) dr] with sigma = tau_cross's mode, summed
  over Y_lm. returns (points, 6)"""
  sphere = Sphere(L)
  n = int(np.searchsorted(line.r, REACH))
  sig = np.zeros((6, L + 1, L + 1, len(line)), dtype=complex)
  for i in range(1, n):
    sig[:, :, :, i] = sphere.modes(crossStress(line.r[i]*sphere.n, W)/(4*math.pi))
  out = []
  for p in targets:
    R = math.sqrt(sum(q*q for q in p))
    k = int(np.argmin(np.abs(line.r - R)))
    theta, phi = math.acos(p[2]/R), math.atan2(p[1], p[0])
    c = np.zeros((6, L + 1, L + 1), dtype=complex)
    r = line.r
    for l in range(L + 1):
      with np.errstate(over='ignore'):      #at r = 0, where the value is not used
        inner = np.where(r > 0, (r/R)**l, 0.0)*r*r/R
        outer = np.where(r > 0, (R/np.maximum(r, 1e-300))**l, 0.0)*r
      for m in range(l + 1):
        s = sig[:, l, m, :]
        c[:, l, m] = 4*math.pi/(2*l + 1)*np.array([simpson(q*inner, line, k + 1)
                                                    + simpson((q*outer)[k:], _Tail(line, k), len(line) - k)
                                                    for q in s])
    out.append(sphere.value(c, theta, phi))
  return np.array(out)


def snapped(line, p):
  """p moved along its ray to the nearest radius on the line"""
  R = math.sqrt(sum(q*q for q in p))
  Rs = line.r[int(np.argmin(np.abs(line.r - R)))]
  return tuple(q*Rs/R for q in p)


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderField_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['SECOND-ORDER FIELD (step B of notes/second-order-design.md): the carried field\'s near zone against GR\'s '
           'W_ij, two bodies at rest', 'units G = a = 1, m1 = %g at x = %.4f, m2 = %g at x = %.4f' % (M1, Y1[0], M2, Y2[0]),
           'method: Poisson\'s equation mode by mode (Y_lm to L; rings of %d x %d; Simpson in r on wave_field.py\'s '
           'line, steps h_in to h_out; source to r = %g); no time step or integrator' % (N_THETA, N_PHI, REACH), '']
  def say(s):
    lines.append(s)
    print(s, flush=True)
  W, F = closedForm()
  worst, size = identity(W)
  say('IDENTITY: GR\'s closed form, lap W_cross + (dU1 dU2 + dU2 dU1)   largest %.2g (the source up to %.3g)'
      % (worst, size))
  Ff = [sp.lambdify(X, F[i][j], 'math') for i, j in PAIRS]
  say('')
  say('FIELD: G psi_cross against W_cross - delta W_cross/2, the largest difference over the six components, '
      'over the largest component')
  say('  %-32s %s' % ('grid', '   '.join('point %d' % (k + 1) for k in range(len(POINTS)))))
  lines_ = {h: Line(h, 0.25, int(0.5/h**1.5), REACH + 5) for h in (0.004, 0.002)}   #steps under 2 h out past the bodies
  targets = {h: [snapped(line, p) for p in POINTS] for h, line in lines_.items()}
  exact = {h: np.array([[f(*p) for f in Ff] for p in targets[h]]) for h in lines_}
  psi = {}
  for Wd, L, h in ((0.1, 24, 0.004), (0.05, 24, 0.004), (0.025, 24, 0.004), (0.025, 36, 0.004), (0.025, 24, 0.002)):
    psi[Wd, L, h] = poisson(Wd, L, lines_[h], targets[h])
    rel = np.abs(psi[Wd, L, h] - exact[h]).max(axis=1)/np.abs(exact[h]).max(axis=1)
    say('  %-32s %s' % ('W = %g, L = %d, h_in = %g' % (Wd, L, h), '   '.join('%7.1e' % v for v in rel)))
  point = (4*psi[0.025, 24, 0.004] - psi[0.05, 24, 0.004])/3
  rel = np.abs(point - exact[0.004]).max(axis=1)/np.abs(exact[0.004]).max(axis=1)
  say('  %-32s %s' % ('point bodies (Richardson)', '   '.join('%7.1e' % v for v in rel)))
  say('  the smearing\'s part goes as W^2 (a quarter each time W halves): point bodies by Richardson\'s rule in W^2,')
  say('  (4 psi(0.025) - psi(0.05))/3. the closed form\'s largest component at each point: %s'
      % '  '.join('%.4g' % v for v in np.abs(exact[0.004]).max(axis=1)))
  say('')
  say('GEOMETRY: the largest |C_ij| of 4 (W_cross - delta W_cross/2), the closed form, at each point')
  C = cotton([[4*F[i][j] for j in range(3)] for i in range(3)])
  Cf = [sp.lambdify(X, C[i][j], 'math') for i in range(3) for j in range(3)]
  say('  ' + '   '.join('%.3g' % max(abs(f(*p)) for f in Cf) for p in POINTS))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
