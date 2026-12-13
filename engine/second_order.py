"""
two bodies at the second order beyond Newton, with the carried field's near zone fed back into the space they move in
(notes/second-order-design.md, steps C and the feedback)

THE FIELD'S PART. at c^-4, general relativity's space near the bodies has a transverse-traceless (TT) part,
h_TT = 4 W^TT/c^4, made by the bodies' momentum flux and the field's own stress, S = sum m v v delta + dU dU/(4 pi G).
the field the model carries (engine/wave_field.py) has this source, and its near zone, the instantaneous solution of
its wave equation, is that part (studies/second_order_field.py). the space built from the flow alone lacks it. fed
back, the bodies feel the TT field's energy, its field equation solved and put back (ADM's Routhian):

  H_TT = -(4 pi G/c^4) Q(S, S),   Q(X, Y) = integral d^3k/(2 pi)^3 X* Pi Y/k^2      (Pi the TT projector)

each body's own stress drops out (Pi removes anything made of delta_ij and k_i k_j) and each body alone is part of its
mass, so (with A_a = m_a v_a v_a delta_a and Cx = (dU1 dU2 + dU2 dU1)/(4 pi G), the cross stress)

  Q = 2 Q(A1, A2) + 2 Q(A1, Cx) + 2 Q(A2, Cx) + Q(Cx, Cx)

  Q(A1, A2)  = m1 m2 v1 v1 : K(r) : v2 v2, K the TT kernel in space (ttKernel)
  Q(A_a, Cx) = m_a v_a . T . v_a, T_ij = integral K_ijkl(y_a - x) Cx_kl(x) d^3x = (G m1 m2/r^2)(alpha delta + beta n n)
  Q(Cx, Cx)  = c0 G^2 m1^2 m2^2/r^3

T has that form by symmetry about the line of the bodies, and alpha, beta and c0 are pure numbers (the same for every
mass ratio and both bodies), found here by quadrature from the cross stress (fieldConstants). Q(Cx, Cx) is reduced to
integrals of closed forms with the cross stress's divergence, d_j Cx_ij = d_i D - sum m_a a_a delta_a (D =
grad U1 . grad U2/(4 pi G)), and the closed form of W's cross term (Fock's function ln(r1 + r2 + r12)); see
studies/second_order_energy.py, whose parts these are.

THE TWO BODIES. in the centre of mass, with G = M = c = 1, r the separation over GM, p the first body's momentum over mu
and H = (energy - M c^2)/mu (ADM's coordinates and reduced variables), the Hamiltonian is a sum of terms
coefficient p^(2a) (n.p)^b / r^c. Newton's and the first order beyond are general relativity's (the model's, Parts 2 to
4). at the second order the flow alone gives Wilson and Mathews' Hamiltonian (Damour, Jaranowski and Schafer 2000, eq
57: ADM's with h^TT = 0), which step C found is what space without the field's part gives; the feedback adds H_TT.
general relativity's own (ADM's, Schafer and Jaranowski's review, eq 6.9) is here to compare with. the motion is
Hamilton's equations, by Runge-Kutta's rule of fourth order
"""
import math
import numpy as np

#each Hamiltonian: terms (coefficient as a function of nu, a, b, c): coefficient p^(2a) (n.p)^b / r^c
NEWTON = [(lambda nu: 0.5, 1, 0, 0), (lambda nu: -1.0, 0, 0, 1)]
FIRST = [(lambda nu: (3*nu - 1)/8, 2, 0, 0), (lambda nu: -(3 + nu)/2, 1, 0, 1), (lambda nu: -nu/2, 0, 2, 1),
         (lambda nu: 0.5, 0, 0, 2)]
SECOND_GR = [(lambda nu: (1 - 5*nu + 5*nu*nu)/16, 3, 0, 0), (lambda nu: (5 - 20*nu - 3*nu*nu)/8, 2, 0, 1),
             (lambda nu: -nu*nu/4, 1, 2, 1), (lambda nu: -3*nu*nu/8, 0, 4, 1), (lambda nu: (5 + 8*nu)/2, 1, 0, 2),
             (lambda nu: 3*nu/2, 0, 2, 2), (lambda nu: -(1 + 3*nu)/4, 0, 0, 3)]
SECOND_FLOW = [(lambda nu: (1 - 5*nu + 5*nu*nu)/16, 3, 0, 0), (lambda nu: 5*(1 - 4*nu)/8, 2, 0, 1),
               (lambda nu: (10 + 19*nu)/4, 1, 0, 2), (lambda nu: -3*nu/4, 0, 2, 2), (lambda nu: -(1 + nu)/4, 0, 0, 3)]


def ttKernel(d):
  """the TT kernel K_ijkl(d) = Pi/k^2 in space, for separations d (n, 3): (n, 3, 3, 3, 3). from 1/k^2 -> 1/(4 pi r),
  k k/k^4 -> (delta - n n)/(8 pi r) and k k k k/k^6 -> d^4 (r^3)/(96 pi), with
  d_i d_j d_k d_l r^3 = (3/r)[delta delta (three) - delta n n (six) + 3 n n n n]"""
  d = np.atleast_2d(d)
  r = np.linalg.norm(d, axis=1)
  n = d/r[:, None]
  I = np.eye(3)
  dd = lambda a, b: np.einsum('ab,cd->abcd', a, b)
  nn = np.einsum('xa,xb->xab', n, n)
  M = (I[None] - nn)/(8*math.pi*r[:, None, None])              #k_a k_b/k^4
  one = 0.5*(np.einsum('ik,jl->ijkl', I, I) + np.einsum('il,jk->ijkl', I, I) - np.einsum('ij,kl->ijkl', I, I))
  K = one[None]/(4*math.pi*r[:, None, None, None, None])
  K = K - 0.5*(np.einsum('ik,xjl->xijkl', I, M) + np.einsum('jl,xik->xijkl', I, M) + np.einsum('il,xjk->xijkl', I, M)
               + np.einsum('jk,xil->xijkl', I, M))
  K = K + 0.5*(np.einsum('ij,xkl->xijkl', I, M) + np.einsum('kl,xij->xijkl', I, M))
  three = (np.einsum('ij,kl->ijkl', I, I) + np.einsum('ik,jl->ijkl', I, I) + np.einsum('il,jk->ijkl', I, I))
  six = (np.einsum('ij,xkl->xijkl', I, nn) + np.einsum('ik,xjl->xijkl', I, nn) + np.einsum('il,xjk->xijkl', I, nn)
         + np.einsum('jk,xil->xijkl', I, nn) + np.einsum('jl,xik->xijkl', I, nn) + np.einsum('kl,xij->xijkl', I, nn))
  four = np.einsum('xi,xj,xk,xl->xijkl', n, n, n, n)
  K = K + 0.5*(3/r[:, None, None, None, None])*(three[None] - six + 3*four)/(96*math.pi)
  return K


def smoothStep(t):
  """1 for t <= 1, 0 for t >= 2, smooth (every derivative) between"""
  t = np.clip(t - 1, 0, 1)
  a = np.where(t < 1, np.exp(-1/np.maximum(1 - t, 1e-300)), 0.0)
  b = np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0.0)
  return a/(a + b)


def _gauss(n, a, b):
  x, w = np.polynomial.legendre.leggauss(n)
  return (b - a)/2*x + (a + b)/2, (b - a)/2*w


def _sphere(nt, nphi):
  c, wc = np.polynomial.legendre.leggauss(nt)
  p = 2*math.pi*(np.arange(nphi) + 0.5)/nphi
  C, P = np.meshgrid(c, p, indexing='ij')
  S = np.sqrt(1 - C*C)
  n = np.column_stack([(S*np.cos(P)).ravel(), (S*np.sin(P)).ravel(), C.ravel()])
  return n, (wc[:, None]*np.full(nphi, 2*math.pi/nphi)[None, :]).ravel()


def integrateSpace(f, Y, nr=48, nt=48, nphi=96, ball=0.2, chunk=100000):
  """the integral over all space of f (points (n, 3) -> values (n, ...)), singular at the points Y (each at least 4 ball
  from the others): a smooth partition into a ball about each point, integrated on rings symmetric through it (so a
  part odd about it cancels: the principal value), and the rest, about the origin out to infinity"""
  n, wn = _sphere(nt, nphi)
  def weights(P):
    return [smoothStep(np.linalg.norm(P - y, axis=1)/ball) for y in Y]
  def run(P, w):
    out = 0.0
    for s in range(0, len(P), chunk):
      out = out + np.tensordot(w[s:s + chunk], f(P[s:s + chunk]), axes=(0, 0))
    return out
  total = 0.0
  for k, y in enumerate(Y):
    for lo, hi in ((0.0, ball), (ball, 2*ball)):
      r, wr = _gauss(nr, lo, hi)
      P = (y[None, None, :] + r[:, None, None]*n[None, :, :]).reshape(-1, 3)
      total = total + run(P, (wr[:, None]*r[:, None]**2*wn[None, :]).ravel()*weights(P)[k])
  t, wt = _gauss(nr, 2/3, 1.0)
  for r, wr in (_gauss(2*nr, 0.0, 1.0), _gauss(2*nr, 1.0, 2.0), (t/(1 - t), wt/(1 - t)**2)):
    P = (r[:, None, None]*n[None, :, :]).reshape(-1, 3)
    w = (wr[:, None]*r[:, None]**2*wn[None, :]).ravel()
    ws = weights(P)
    total = total + run(P, w*(1 - sum(ws)))
  return total


class CrossStress:
  """two bodies at rest, G = 1: the cross stress Cx, D and the closed form of W's cross term"""

  def __init__(self, m1, m2, y1, y2):
    self.m1, self.m2 = m1, m2
    self.y1, self.y2 = np.asarray(y1, float), np.asarray(y2, float)
    self.r12 = np.linalg.norm(self.y1 - self.y2)
    self.n12 = (self.y1 - self.y2)/self.r12

  def fields(self, P):
    out = []
    for m, y in ((self.m1, self.y1), (self.m2, self.y2)):
      d = P - y
      r = np.linalg.norm(d, axis=1)
      out.append((-m*d/r[:, None]**3, m/r, d/r[:, None], r))     #grad U, U, n, r
    return out

  def Cx(self, P):
    (g1, _, _, _), (g2, _, _, _) = self.fields(P)
    return (g1[:, :, None]*g2[:, None, :] + g2[:, :, None]*g1[:, None, :])/(4*math.pi)

  def D(self, P):
    (g1, _, _, _), (g2, _, _, _) = self.fields(P)
    return np.einsum('ni,ni->n', g1, g2)/(4*math.pi)

  def W(self, P):
    """W_cross_ij = -m1 m2 (d1_i d2_j + d1_j d2_i) ln(r1 + r2 + r12), the derivatives with respect to the bodies'
    positions: d1_i d2_j ln S = (d1_i d2_j S)/S - (d1_i S)(d2_j S)/S^2, with d1 S = n12 - n1, d2 S = -n2 - n12 and
    d1_i d2_j S = -(delta - n12 n12)_ij/r12"""
    (_, _, n1, r1), (_, _, n2, r2) = self.fields(P)
    S = r1 + r2 + self.r12
    a = self.n12[None] - n1
    b = -n2 - self.n12[None]
    cross = -(np.eye(3) - np.outer(self.n12, self.n12))/self.r12
    d12 = cross[None]/S[:, None, None] - a[:, :, None]*b[:, None, :]/S[:, None, None]**2
    return -self.m1*self.m2*(d12 + d12.transpose(0, 2, 1))


def crossField(m1, m2, y1, y2, x, tt=True, ball=0.1, **quadrature):
  """W's cross part at the point x (G = 1), by quadrature over the cross stress: tt=True its TT part,
  4 pi integral K(x - y) : Cx(y) d^3y, the carried field's near zone; tt=False the whole, integral Cx(y)/|x - y| d^3y,
  which is Fock's closed form (CrossStress.W). x must be at least 4 ball from each body"""
  b = CrossStress(m1, m2, y1, y2)
  x = np.asarray(x, float)
  if tt:
    f = lambda P: 4*math.pi*np.einsum('nijkl,nkl->nij', ttKernel(x - P), b.Cx(P)).reshape(-1, 9)
  else:
    f = lambda P: (b.Cx(P)/np.linalg.norm(x - P, axis=1)[:, None, None]).reshape(-1, 9)
  return integrateSpace(f, [b.y1, b.y2, x], ball=ball, **quadrature).reshape(3, 3)


_CONSTANTS = {}


def fieldConstants(nr=48, nt=48, nphi=96):
  """alpha, beta and c0 (see the module's notes), by quadrature from the cross stress of two unit masses a unit apart.
  general relativity's ADM Hamiltonian less Wilson and Mathews' implies 3/(32 pi), -9/(32 pi) and 1/(8 pi)"""
  key = (nr, nt, nphi)
  if key in _CONSTANTS:
    return _CONSTANTS[key]
  y1, y2 = np.array([0.5, 0.0, 0.0]), np.array([-0.5, 0.0, 0.0])
  b = CrossStress(1.0, 1.0, y1, y2)
  Y = [y1, y2]
  q = dict(nr=nr, nt=nt, nphi=nphi)
  T = integrateSpace(lambda P: np.einsum('nijkl,nkl->nij', ttKernel(y1 - P), b.Cx(P)).reshape(-1, 9), Y, **q).reshape(3, 3)
  alpha, beta = T[1, 1], T[0, 0] - T[1, 1]
  i = integrateSpace(lambda P: np.einsum('nij,nij->n', b.Cx(P), b.W(P))/(4*math.pi), Y, **q)
  def phiD(P):
    (_, U1, _, r1), (_, U2, _, r2) = b.fields(P)
    return -U1*U2/(8*math.pi) + (1/r1 + 1/r2)/(8*math.pi)
  ii = -1.5*integrateSpace(lambda P: b.D(P)*phiD(P), Y, **q)
  a1, a2 = -b.n12, b.n12                       #each body's acceleration (G = m = r12 = 1)
  def iii(P):
    (_, _, n1, _), (_, _, n2, _) = b.fields(P)
    return b.D(P)*(n1 @ a1 + n2 @ a2)/(8*math.pi)
  iii_ = integrateSpace(iii, Y, **q)
  c0 = i + ii + iii_ - 1/(2*math.pi) + 1/(16*math.pi)
  _CONSTANTS[key] = dict(alpha=alpha, beta=beta, c0=c0, T=T, parts=(i, ii, iii_))
  return _CONSTANTS[key]


def kernelTerms():
  """the bodies' momentum fluxes against each other: p p : K(n) : p p = k1 p^4 + k2 p^2 (n.p)^2 + k3 (n.p)^4 at r = 1,
  found from the kernel at three momenta (the hand calculation gives (3, 2, 3)/(64 pi))"""
  K = ttKernel(np.array([[1.0, 0.0, 0.0]]))[0]
  rows, vals = [], []
  for t in (0.0, 0.7, 1.3):
    p = np.array([math.cos(t), math.sin(t), 0.0])
    P, q = p @ p, p[0]
    rows.append([P*P, P*q*q, q**4])
    vals.append(np.einsum('i,j,ijkl,k,l->', p, p, K, p, p))
  return np.linalg.solve(np.array(rows), np.array(vals))


def feedbackTerms(**quadrature):
  """H_TT/mu as Hamiltonian terms, from the field: -8 pi nu^2 (pp:K:pp)/r - 8 pi nu (alpha p^2 + beta (n.p)^2)/r^2
  - 4 pi c0 nu/r^3"""
  k1, k2, k3 = kernelTerms()
  c = fieldConstants(**quadrature)
  al, be, c0 = c['alpha'], c['beta'], c['c0']
  return [(lambda nu, k=k1: -8*math.pi*nu*nu*k, 2, 0, 1), (lambda nu, k=k2: -8*math.pi*nu*nu*k, 1, 2, 1),
          (lambda nu, k=k3: -8*math.pi*nu*nu*k, 0, 4, 1), (lambda nu: -8*math.pi*nu*al, 1, 0, 2),
          (lambda nu: -8*math.pi*nu*be, 0, 2, 2), (lambda nu: -4*math.pi*nu*c0, 0, 0, 3)]


class TwoBodies:
  """
  two bodies in their centre of mass, G = M = c = 1, at the second order beyond Newton. model: 'GR' (ADM's
  Hamiltonian), 'flow' (the flow alone: Wilson and Mathews') or 'flow+field' (the flow and the carried field's near
  zone fed back). state: (x, y, px, py), the separation over GM and the first body's momentum over mu, in a plane
  """

  def __init__(self, nu, model='flow+field', **quadrature):
    if model not in ('GR', 'flow', 'flow+field'):
      raise ValueError("model must be 'GR', 'flow' or 'flow+field', not %r" % model)
    self.nu, self.model = nu, model
    if model == 'flow+field':
      second = SECOND_FLOW + feedbackTerms(**quadrature)
    else:
      second = {'GR': SECOND_GR, 'flow': SECOND_FLOW}[model]
    self.terms = [(f(nu), a, b, c) for f, a, b, c in NEWTON + FIRST + second]

  def parts(self, r, P, q):
    """H and its derivatives in r, P = p^2 and q = n.p"""
    H = Hr = HP = Hq = 0.0
    for k, a, b, c in self.terms:
      v = k*P**a*q**b/r**c
      H += v
      Hr += -c*v/r
      if a:
        HP += a*k*P**(a - 1)*q**b/r**c
      if b:
        Hq += b*k*P**a*q**(b - 1)/r**c
    return H, Hr, HP, Hq

  def energy(self, s):
    x, p = np.asarray(s[:2]), np.asarray(s[2:])
    r = math.hypot(*x)
    return self.parts(r, p @ p, (x @ p)/r)[0]

  def derivative(self, s):
    x, p = s[:2], s[2:]
    r = math.hypot(*x)
    n = x/r
    q = n @ p
    _, Hr, HP, Hq = self.parts(r, p @ p, q)
    xdot = 2*HP*p + Hq*n
    pdot = -(Hr*n + Hq*(p - q*n)/r)
    return np.concatenate([xdot, pdot])

  def step(self, s, h):
    k1 = self.derivative(s)
    k2 = self.derivative(s + h/2*k1)
    k3 = self.derivative(s + h/2*k2)
    k4 = self.derivative(s + h*k3)
    return s + h/6*(k1 + 2*k2 + 2*k3 + k4)

  def circle(self, j):
    """the circular orbit of angular momentum j: (r, energy, Omega), r from dH/dr = 0 at p = j/r (Newton's iteration)"""
    def dHdr(r):
      H, Hr, HP, Hq = self.parts(r, (j/r)**2, 0.0)
      return Hr + HP*(-2*j*j/r**3)
    r = j*j
    for _ in range(60):
      h = 1e-6*r
      r -= dHdr(r)/((dHdr(r + h) - dHdr(r - h))/(2*h))
    H, Hr, HP, Hq = self.parts(r, (j/r)**2, 0.0)
    return r, H, 2*HP*j/(r*r)
