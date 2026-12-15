"""
step F4b (notes/second-order-flow-design.md): each body's whole clock at the second order, read the model's way, with
smeared bodies, against general relativity's value with Hadamard's rule (Blanchet, Faye and Ponsot 1998,
gr-qc/9804079, read through ar5iv), at a fixed configuration

F1 (studies/second_order_flow_rule.py) found that the model's clock is general relativity's at every point, divided by
the rate dT/dt. so the question here is the averaging: does general relativity's clock expression, averaged over a
Gaussian body of width w, with w taken to 0 and the poles in 1/w dropped, give Hadamard's value? in harmonic
coordinates (G = 1, eps = 1/c; BFP eqs. 2.5), with v the body's velocity,

  A = -g_mn v^m v^n/c^2 = 1 - (2V + v^2) eps^2 + (2V^2 + 8 V_i v^i - 2 V v^2) eps^4
      + (-8 X - 8 V_i V_i - (4/3) V^3 - 2 V^2 v^2 + 16 R_i v^i - 4 W_ij v^i v^j) eps^6,     z = sqrt A

  V    retarded: U + (eps^2/2) dt^2 int sigma |x - y| + (eps^4/24) dt^4 int sigma |x - y|^3, sigma = mu~_a rho_a (BFP
       eq. 4.8 for mu~ with its regularized values, as W6 takes the bodies' weights); for a Gaussian body the integrals
       are the Gaussian averages of r and r^3 (s1, s3), and dt^n acts through the body's path: the accelerations from
       BFP eq. 3.11 (the first order) and Newton's beyond
  V_i  mu_a v_a rho_a, with its retardation at eps^2
  W_ij, R_i, X   Poisson integrals of BFP eqs. 2.4b to 2.4d's sources at the leading order. their averages over body 1
       are -(1/4 pi) int S s0_1 (Green's function averaged over the body), one integral over space each. X's source
       holds W_ij d_ij U; there W is W^(C) (closed form), each body's own W^(dU dU) (radial equations, solved once on a
       grid) and Fock's cross part (engine CrossStress.W, the point bodies': smearing it changes the average only at
       O(w), see the notes)

each quantity is split into body 1 alone (less the terms with no field, which are kept), dropped (it depends only on m1, v1 and w, so it is a pure power of 1/w with
no finite part), and the rest, which is computed at the widths WIDTHS and fitted as c_-2/w^2 + c_-1/w + c0 + c1 w +
c2 w^2. c0 is compared with BFP's regularized values at body 1, eqs. B2a to B2e, and the clock with eqs. 7.6a to 7.6c
(the two were checked against each other exactly with sympy before use). the rate: F1's form near a body,
1 + a_1 . xi eps^2, divided out of the clock.

the configuration: masses X1 and 1 - X1 at a unit separation on the x axis about their centre, velocities of a
circle at Newton's frequency 1 (n12 . v = 0). the comparison holds at any fixed configuration.

settings (environment): RATIOS (default "0.2 0.5"), WIDTHS (default "0.04 0.032 0.025 0.02 0.016 0.0125 0.01
0.008": small, so that the fit's higher powers of w are negligible beside the poles), QUAD (the integral over space: Gauss
points per radial panel near each body, nt, nphi, and the outer grid's nr; default 8,32,64,64; the panels grow
geometrically from w/8, so each width is resolved alike), LOCAL (the average about body 1: nr, nt, nphi, default
48,24,48)
writes logs/modelChecks/secondOrderClockWhole_<datetime>/summary.log. no integrator or step: quadrature, at the
resolutions shown

run: python3 studies/second_order_clock_whole.py      (about a minute)
"""
import math
import os
import sys
import time
from datetime import datetime
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import numpy as np
from engine.second_order import CrossStress, _sphere, _gauss, smoothStep
from second_order_clock_smeared import rad

I3 = np.eye(3)


def radialDerivs(name, top, d, s):
  """for a Gaussian average of width s (s0, s1, s3) at separations d (n, 3): value, gradient, Hessian, and if top >= 3
  the third and fourth derivatives, by d_i f = x D f, d_ij f = delta D f + x x D^2 f, d_ijk f = (delta x, three) D^2 f
  + x x x D^3 f, d_ijkl f = (delta delta) D^2 f + (delta x x, six) D^3 f + x x x x D^4 f"""
  x = np.linalg.norm(d, axis=1)
  D = [rad(name, k, x, s) for k in range(top + 1)]
  out = [D[0], d*D[1][:, None], I3[None]*D[1][:, None, None] + np.einsum('na,nb->nab', d, d)*D[2][:, None, None]]
  if top >= 3:
    t3 = (np.einsum('ij,nk->nijk', I3, d) + np.einsum('ik,nj->nijk', I3, d) + np.einsum('jk,ni->nijk', I3, d))
    out.append(t3*D[2][:, None, None, None] + np.einsum('ni,nj,nk->nijk', d, d, d)*D[3][:, None, None, None])
    three = (np.einsum('ij,kl->ijkl', I3, I3) + np.einsum('ik,jl->ijkl', I3, I3) + np.einsum('il,jk->ijkl', I3, I3))
    dd = np.einsum('na,nb->nab', d, d)
    six = (np.einsum('ij,nkl->nijkl', I3, dd) + np.einsum('ik,njl->nijkl', I3, dd) + np.einsum('il,njk->nijkl', I3, dd)
           + np.einsum('jk,nil->nijkl', I3, dd) + np.einsum('jl,nik->nijkl', I3, dd) + np.einsum('kl,nij->nijkl', I3, dd))
    out.append(three[None]*D[2][:, None, None, None, None] + six*D[3][:, None, None, None, None]
               + np.einsum('ni,nj,nk,nl->nijkl', d, d, d, d)*D[4][:, None, None, None, None])
  return out


class SelfW:
  """a Gaussian body's own W^(dU dU) = Delta^-1(-dU dU) for unit mass and width 1: m^2/w^2 times
  phi0(r) delta + phi2(r)(n n - delta/3), r in widths; from g = (d s0/dr)^2, Delta phi Y = -h Y solved by
  phi_l = (1/(2l+1))[r^-(l+1) int_0^r s^(l+2) h + r^l int_r^inf s^(1-l) h], h = g/3 (l = 0) and g (l = 2)"""
  def __init__(self):
    r = np.concatenate([np.linspace(0, 1, 2001)[1:]*1e-3, np.geomspace(1e-3, 400.0, 20000)[1:]])
    r = np.unique(r)
    g = (r*rad('s0', 1, r, 1.0))**2
    def cum(f):
      seg = 0.5*(f[1:] + f[:-1])*np.diff(r)
      return np.concatenate([[0.0], np.cumsum(seg)])
    def tail(f, p):
      """int_r^inf f, f ~ r^-p beyond the grid"""
      c = cum(f)
      return c[-1] - c + f[-1]*r[-1]/(p - 1)
    h0 = g/3
    in0 = cum(r**2*h0)
    self.tot0 = in0[-1] + h0[-1]*r[-1]**3/(4 - 3)            #int_0^inf s^2 h0, h0 ~ s^-4
    phi0 = in0/r + tail(r*h0, 3)
    phi2 = (cum(r**4*g)/r**3 + r**2*tail(g/r, 5))/5
    self.r, self.phi0, self.phi2 = r, phi0, phi2

  def __call__(self, m, y, w, P):
    d = P - y
    x = np.linalg.norm(d, axis=1)
    u = x/w
    big = u > self.r[-1]
    us = np.minimum(u, self.r[-1])
    p0 = np.interp(us, self.r, self.phi0)
    p2 = np.interp(us, self.r, self.phi2)
    #beyond the grid: phi0 = tot0/u - 1/(6 u^2), phi2 = -3/(20 u^2)... taken from the point field m^2(nn - delta)/4r^2
    p0 = np.where(big, self.tot0/np.maximum(u, 1) - 1/(6*np.maximum(u, 1)**2), p0)
    p2 = np.where(big, 1/(4*np.maximum(u, 1)**2), p2)
    n = d/np.maximum(x, 1e-300)[:, None]
    nn = np.einsum('na,nb->nab', n, n)
    return m*m/w**2*(p0[:, None, None]*I3[None] + p2[:, None, None]*(nn - I3[None]/3))


_SELFW = None


class Config:
  def __init__(self, X1, om=1.0):
    """om scales the velocities from the Newtonian circle's (F4c uses it to leave the circle); the accelerations
    stay the order-reduced ones of the configuration"""
    self.X1, self.om = X1, om
    m1, m2 = X1, 1 - X1
    self.m = (m1, m2)
    self.y = (np.array([m2, 0.0, 0.0]), np.array([-m1, 0.0, 0.0]))
    self.v = (np.array([0.0, om*m2, 0.0]), np.array([0.0, -om*m1, 0.0]))
    n12 = np.array([1.0, 0.0, 0.0])
    r = 1.0
    self.n = n12
    v1, v2 = self.v
    #BFP eq. 3.11, with n12 . v = 0, and body 2 by exchange
    def acc1(ma, mb, va, vb, n):
      return -(mb/r**2)*n, -(mb/r**2)*n*(-5*ma/r - 4*mb/r + va @ va + 2*vb @ vb - 4*va @ vb)
    aN1, aP1 = acc1(m1, m2, v1, v2, n12)
    aN2, aP2 = acc1(m2, m1, v2, v1, -n12)
    self.aN, self.aP = (aN1, aN2), (aP1, aP2)
    #Newton's jerk and snap, d/dt of -m_b n/r^2 along the motion with n . v = 0 and r = 1: y''' = -v,
    #y'''' = (3 om^2 - 2) y (on the circle, om = 1: y'' = -y, y''' = -v, y'''' = y)
    self.j = (-v1, -v2)
    self.snap = tuple((3*om*om - 2)*y for y in self.y)
    #BFP eq. 4.8, mu~ = m (1 + eps^2 t2 + eps^4 t4), n12 . v = 0
    def mut(ma, mb, va, vb):
      t2 = -mb/r + 1.5*(va @ va)
      t4 = (mb/r)*(0.5*(va @ va) - 4*(va @ vb) + 2*(vb @ vb) - 0.5*ma/r + 1.5*mb/r) + 7/8*(va @ va)**2
      return t2, t4
    self.mt = (mut(m1, m2, v1, v2), mut(m2, m1, v2, v1))
    #d^2/dt^2 of t2 along the motion (its first derivative is 0 with n12 . v = 0): r'' = om^2 - 1, and
    #(v_a^2)'' = 2(a_a^2 + v_a . y_a''') = 2 m_b^2 (1 - om^2); 0 on the circle
    self.mtdd = (m2*(om*om - 1)*(1 - 3*m2), m1*(om*om - 1)*(1 - 3*m1))

  def bfp(self):
    """BFP's regularized values at body 1 (eqs. B2a to B2e), with n12 . v = 0 and G = r12 = 1"""
    m1, m2 = self.m
    v1, v2 = self.v
    n = self.n
    V1s, V2s, v12 = v1 @ v1, v2 @ v2, v1 @ v2
    V = dict(V0=m2, V2=m2*(-1.5*m1 + 2*V2s),
             V4=m2*(m1*(5.5*m1 + 1.25*m2 + 15/8*V1s - 1.75*v12 - 25/8*V2s) + 2*V2s**2))
    Vi0 = m2*v2
    Vi2 = m2*(v2*(-2*m1 + V2s) + 0.5*m1*v1)
    W = m2*(np.outer(v2, v2) - I3*V2s + m1*(-2*np.outer(n, n) + I3) + m2/4*(np.outer(n, n) - I3))
    R = m1*m2*(-0.75*v1 + 1.25*v2) + m2**2*(-v2/8)
    X = m1*m2*(-1.5*m1 + 0.25*V1s - 2*v12 + 9/4*V2s) + m2**2*(m2/12 - V2s/8)
    return V, Vi0, Vi2, W, R, X

  def bfpClock(self):
    """z from BFP eqs. 7.6a to 7.6c, even orders: z2, z4, z6"""
    m1, m2 = self.m
    v1, v2 = self.v
    n = self.n
    V1s, V2s, v12 = v1 @ v1, v2 @ v2, v1 @ v2
    g00 = [-1, 2*m2, m2*(4*V2s - 3*m1 - 2*m2),
           m2*4*V2s**2 + m1*m2*(23/4*V1s - 39/2*v12) + 47/4*m1*m2*V2s + m2*(-m2*V2s - m1**2 + 8.5*m1*m2 + 2*m2**2)]
    g0i = [-4*m2*v2, m2*(4*m1*v1 + v2*(-4*V2s - 2*m1 + m2))]   #the n12 terms meet n12 . v1 = 0
    gij = [I3, 2*m2*I3, m2*I3*(m1 + m2) + m2*(np.outer(n, n)*(-8*m1 + m2) + 4*np.outer(v2, v2))]
    A2 = -g00[1] - v1 @ gij[0] @ v1
    A4 = -g00[2] - 2*(g0i[0] @ v1) - v1 @ gij[1] @ v1
    A6 = -g00[3] - 2*(g0i[1] @ v1) - v1 @ gij[2] @ v1
    return clock(A2, A4, A6)


def clock(A2, A4, A6):
  return A2/2, A4/2 - A2**2/8, A6/2 - A2*A4/4 + A2**3/16


class Fields:
  """the smeared bodies' local fields at points P, body by body (tags: 1 or 0 for each body)"""
  def __init__(self, cf, w):
    self.cf, self.w = cf, w

  def local(self, P, tags):
    cf, w = self.cf, self.w
    n = len(P)
    V0, V2, V4 = np.zeros(n), np.zeros(n), np.zeros(n)
    Vi0, Vi2 = np.zeros((n, 3)), np.zeros((n, 3))
    for a in (0, 1):
      if not tags[a]:
        continue
      m, y, v = cf.m[a], cf.y[a], cf.v[a]
      aN, aP, jk, sn = cf.aN[a], cf.aP[a], cf.j[a], cf.snap[a]
      t2, t4 = cf.mt[a]
      d = P - y
      s0, g0, H0 = radialDerivs('s0', 2, d, w)
      _, g1, H1 = radialDerivs('s1', 2, d, w)
      _, g3, H3, T3, Q3 = radialDerivs('s3', 4, d, w)
      dt2s1N = np.einsum('i,j,nij->n', v, v, H1) - g1 @ aN
      dt4s3 = (np.einsum('i,j,k,l,nijkl->n', v, v, v, v, Q3) - 6*np.einsum('i,j,k,nijk->n', aN, v, v, T3)
               + 3*np.einsum('i,j,nij->n', aN, aN, H3) + 4*np.einsum('i,j,nij->n', jk, v, H3) - g3 @ sn)
      V0 = V0 + m*s0
      V2 = V2 + m*t2*s0 + 0.5*m*dt2s1N
      #V_i: mu = mu~/(1 + v^2 eps^2); d_t^2 (v s1) = v'' s1 - 2 v' (v . grad s1) + v (v v : H1 - a . grad s1)
      s1v = rad('s1', 0, np.linalg.norm(d, axis=1), w)
      V4 = V4 + m*t4*s0 + 0.5*m*t2*dt2s1N - 0.5*m*(g1 @ aP) + m/24*dt4s3 + 0.5*m*cf.mtdd[a]*s1v
      Vi0 = Vi0 + m*np.outer(s0, v)
      Vi2 = Vi2 + m*(t2 - v @ v)*np.outer(s0, v) + 0.5*m*(np.outer(s1v, jk) - 2*np.outer(g1 @ v, aN)
                                                              + np.outer(dt2s1N, v))
    return V0, V2, V4, Vi0, Vi2

  def zLocal(self, P, tags, v):
    V0, V2, V4, Vi0, Vi2 = self.local(P, tags)
    vv = v @ v
    A2 = -2*V0 - vv
    A4 = -2*V2 + 2*V0**2 + 8*(Vi0 @ v) - 2*V0*vv
    A6 = -2*V4 + 4*V0*V2 + 8*(Vi2 @ v) - 2*V2*vv - 8*np.einsum('ni,ni->n', Vi0, Vi0) - 4/3*V0**3 - 2*V0**2*vv
    return A2, A4, A6

  def sources(self, P, tags, selfW):
    """BFP 2.4b to 2.4d's sources at the leading order, at points P: S_W (n, 3, 3), S_R (n, 3), S_X (n)"""
    cf, w = self.cf, self.w
    n = len(P)
    U = np.zeros(n); g = np.zeros((n, 3)); H = np.zeros((n, 3, 3))
    Ui = np.zeros((n, 3)); dUi = np.zeros((n, 3, 3))                    #dUi[n, k, i] = d_k U_i
    dtU = np.zeros(n); dtg = np.zeros((n, 3)); dt2U = np.zeros(n)
    sig = np.zeros(n); sigi = np.zeros((n, 3)); sigij = np.zeros((n, 3, 3))
    WC = np.zeros((n, 3, 3)); Wd = np.zeros((n, 3, 3))
    for a in (0, 1):
      if not tags[a]:
        continue
      m, y, v, aN = cf.m[a], cf.y[a], cf.v[a], cf.aN[a]
      d = P - y
      s0, g0, H0 = radialDerivs('s0', 2, d, w)
      x = np.linalg.norm(d, axis=1)
      rho = np.exp(-x*x/(2*w*w))/((2*math.pi)**1.5*w**3)
      U += m*s0; g += m*g0; H += m*H0
      Ui += m*np.outer(s0, v); dUi += m*np.einsum('nk,i->nki', g0, v)
      dtU += -m*(g0 @ v); dtg += -m*np.einsum('nik,k->ni', H0, v)
      dt2U += m*(np.einsum('i,j,nij->n', v, v, H0) - g0 @ aN)
      sig += m*rho; sigi += m*np.outer(rho, v); sigij += m*rho[:, None, None]*np.outer(v, v)[None]
      WC += m*s0[:, None, None]*(np.outer(v, v) - I3*(v @ v))[None]
      Wd += selfW(m, y, w, P)
    if tags[0] and tags[1]:
      Wd += CrossStress(cf.m[0], cf.m[1], cf.y[0], cf.y[1]).W(P)
    skk = np.einsum('nii->n', sigij)
    SW = -4*math.pi*(sigij - I3[None]*skk[:, None, None]) - np.einsum('ni,nj->nij', g, g)
    SR = (-4*math.pi*(U[:, None]*sigi - Ui*sig[:, None]) - 2*np.einsum('nk,nik->ni', g, dUi)
          - 1.5*dtU[:, None]*g)
    #2 U_i d_t d_i U + U d_t^2 U + (3/2)(d_t U)^2 - 2 d_i U_j d_j U_i + W_ij d_ij U - 4 pi U sigma_ii
    SX = (2*np.einsum('ni,ni->n', Ui, dtg) + U*dt2U + 1.5*dtU**2 - 2*np.einsum('nij,nji->n', dUi, dUi)
          + np.einsum('nij,nij->n', WC + Wd, H) - 4*math.pi*U*skk)
    return SW, SR, SX


def integrateSpace(f, Y, w, nr=8, nt=32, nphi=64, ball=0.2, ratio=1.4, nout=64, chunk=100000):
  """engine.second_order.integrateSpace with the balls about the bodies on geometric radial panels from w/8 (nr Gauss
  points each), so that the smeared bodies are resolved at every width; the rest about the origin as there"""
  n, wn = _sphere(nt, nphi)
  edges = [0.0, w/8]
  while edges[-1] < 2*ball:
    edges.append(min(edges[-1]*ratio, 2*ball))
  def weights(P):
    return [smoothStep(np.linalg.norm(P - y, axis=1)/ball) for y in Y]
  def run(P, wt):
    out = 0.0
    for s in range(0, len(P), chunk):
      out = out + np.tensordot(wt[s:s + chunk], f(P[s:s + chunk]), axes=(0, 0))
    return out
  total = 0.0
  for k, y in enumerate(Y):
    for lo, hi in zip(edges[:-1], edges[1:]):
      r, wr = _gauss(nr, lo, hi)
      P = (y[None, None, :] + r[:, None, None]*n[None, :, :]).reshape(-1, 3)
      total = total + run(P, (wr[:, None]*r[:, None]**2*wn[None, :]).ravel()*weights(P)[k])
  t, wt = _gauss(nout, 2/3, 1.0)
  for r, wr in (_gauss(2*nout, 0.0, 1.0), _gauss(2*nout, 1.0, 2.0), (t/(1 - t), wt/(1 - t)**2)):
    P = (r[:, None, None]*n[None, :, :]).reshape(-1, 3)
    wgt = (wr[:, None]*r[:, None]**2*wn[None, :]).ravel()
    ws = weights(P)
    total = total + run(P, wgt*(1 - sum(ws)))
  return total


def averages(cf, w, q, loc, tags, nonlocal_=True):
    """body 1's averages: the local clock's A2, A4, A6 (rate divided out), and the nonlocal W, R, X"""
    F = Fields(cf, w)
    m1, y1, v1 = cf.m[0], cf.y[0], cf.v[0]
    #the local average over body 1's Gaussian, on spheres about it
    nr, nt, nphi = loc
    x, wx = np.polynomial.legendre.leggauss(nr)
    R = 10*w
    rr, wr = (x + 1)*R/2, wx*R/2
    nh, wn = _sphere(nt, nphi)
    P = (y1[None, None, :] + rr[:, None, None]*nh[None, :, :]).reshape(-1, 3)
    rho = np.exp(-rr**2/(2*w*w))/((2*math.pi)**1.5*w**3)
    wt = ((wr*rr**2*rho)[:, None]*wn[None, :]).ravel()
    A2, A4, A6 = F.zLocal(P, tags, v1)
    #the rate, 1 + a1 . xi eps^2, divided out: A -> A (1 - 2 a.xi eps^2 + 3 (a.xi)^2 eps^4 - 4 (a.xi)^3 eps^6)
    ax = (P - y1) @ cf.aN[0]
    B2 = A2 - 2*ax
    B4 = A4 - 2*ax*A2 + 3*ax**2
    B6 = A6 - 2*ax*A4 + 3*ax**2*A2 - 4*ax**3
    z = clock(B2, B4, B6)
    zl = [float(np.sum(wt*zz)) for zz in z]
    if not nonlocal_:
      return zl, None, None, None
    #the nonlocal potentials by Green's function: <P> = -(1/4 pi) int S s0_1
    def f(Pp):
      SW, SR, SX = F.sources(Pp, tags, _SELFW)
      s0 = rad('s0', 0, np.linalg.norm(Pp - y1, axis=1), w)
      return np.concatenate([(SW*s0[:, None, None]).reshape(len(Pp), 9), SR*s0[:, None], (SX*s0)[:, None]], axis=1)
    out = -integrateSpace(f, list(cf.y), w, **q)/(4*math.pi)
    W, Rv, X = out[:9].reshape(3, 3), out[9:12], out[12]
    return zl, W, Rv, X


def fitLaurent(ws, vals):
  ws = np.asarray(ws)
  A = np.column_stack([ws**-2, ws**-1, np.ones(len(ws)), ws, ws**2])
  c, *_ = np.linalg.lstsq(A, np.asarray(vals), rcond=None)
  return c


def main():
  global _SELFW
  ratios = [float(x) for x in os.environ.get('RATIOS', '0.2 0.5').split()]
  widths = [float(x) for x in os.environ.get('WIDTHS', '0.04 0.032 0.025 0.02 0.016 0.0125 0.01 0.008').split()]
  nr, nt, nphi, nout = (int(x) for x in os.environ.get('QUAD', '8,32,64,64').split(','))
  loc = tuple(int(x) for x in os.environ.get('LOCAL', '48,24,48').split(','))
  q = dict(nr=nr, nt=nt, nphi=nphi, nout=nout, ball=0.2)
  folder = os.path.join('logs', 'modelChecks', 'secondOrderClockWhole_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  _SELFW = SelfW()
  say('step F4b: body 1\'s whole clock at the second order, averaged over a Gaussian body, against BFP\'s Hadamard values')
  say('quadrature: integrateSpace %s; the local average %s; widths %s' % (q, loc, widths))
  #a check of the self field: far from the body it is the point body's m^2 (n n - delta)/4 r^2 plus the self-energy's
  #monopole tot0/(w r)
  P = np.array([[0.0, 0.0, 30.0], [20.0, 0.0, 0.0]])
  Wt = _SELFW(1.0, np.zeros(3), 1.0, P)
  for p, Wp in zip(P, Wt):
    rr = np.linalg.norm(p); n = p/rr
    point = (np.outer(n, n) - I3)/(4*rr*rr) + I3*_SELFW.tot0/rr
    say('  own W at %g widths less the point body\'s (with the self-energy\'s monopole): %.1e' % (rr, np.max(np.abs(Wp - point))))
  say()
  for X1 in ratios:
    cf = Config(X1)
    V, Vi0, Vi2, Wb, Rb, Xb = cf.bfp()
    zb = cf.bfpClock()
    say('X1 = %.2f' % X1)
    rows = []
    t0 = time.time()
    for w in widths:
      zf, Wf, Rf, Xf = averages(cf, w, q, loc, (1, 1))
      zs, Ws, Rs, Xs = averages(cf, w, q, loc, (1, 0))
      z0, _, _, _ = averages(cf, w, q, loc, (0, 0), nonlocal_=False)
      #drop body 1 alone less the terms with no field (v^2 and the like are finite and kept)
      rows.append(dict(z=[a - b + c for a, b, c in zip(zf, zs, z0)], W=Wf - Ws, R=Rf - Rs, X=Xf - Xs))
      say('  w = %.4f: z2 %+.7f z4 %+.7f z6(local) %+.7f  W_yy %+.7f  R_y %+.7f  X %+.7f  (%.0f s)' %
          (w, rows[-1]['z'][0], rows[-1]['z'][1], rows[-1]['z'][2], rows[-1]['W'][1, 1], rows[-1]['R'][1],
           rows[-1]['X'], time.time() - t0))
    def fit(get):
      return fitLaurent(widths, [get(r) for r in rows])
    say('  each fitted as c_-2/w^2 + c_-1/w + c0 + c1 w + c2 w^2; c0 against BFP:')
    Wc = np.array([[fit(lambda r: r['W'][i, j])[2] for j in range(3)] for i in range(3)])
    Rc = np.array([fit(lambda r: r['R'][i])[2] for i in range(3)])
    Xc = fit(lambda r: r['X'])[2]
    for i, j in ((0, 0), (1, 1), (2, 2), (0, 1)):
      c = fit(lambda r: r['W'][i, j])
      say('    W_%s%s  %+.7f  BFP %+.7f  difference %+.1e   (poles %+.2e/w^2 %+.2e/w)' %
          ('xyz'[i], 'xyz'[j], c[2], Wb[i, j], c[2] - Wb[i, j], c[0], c[1]))
    for i in range(3):
      c = fit(lambda r: r['R'][i])
      say('    R_%s   %+.7f  BFP %+.7f  difference %+.1e   (poles %+.2e/w^2 %+.2e/w)' %
          ('xyz'[i], c[2], Rb[i], c[2] - Rb[i], c[0], c[1]))
    c = fit(lambda r: r['X'])
    say('    X     %+.7f  BFP %+.7f  difference %+.1e   (poles %+.2e/w^2 %+.2e/w)' % (c[2], Xb, c[2] - Xb, c[0], c[1]))
    zc = [fit(lambda r, k=k: r['z'][k])[2] for k in range(3)]
    v1 = cf.v[0]
    z6 = zc[2] + 0.5*(-8*Xc + 16*(Rc @ v1) - 4*(v1 @ Wc @ v1))
    for k, (a, b) in enumerate(zip(zc[:2] + [z6], zb)):
      say('  the clock at eps^%d: smeared %+.7f  BFP (7.6) %+.7f  difference %+.1e' % (2*k + 2, a, b, a - b))
    say()
  say('no integrator or step: quadrature only, at the resolutions shown')
  with open(os.path.join(folder, 'summary.log'), 'w') as fh:
    fh.write('\n'.join(lines) + '\n')
  say('written to %s' % folder)


if __name__ == '__main__':
  main()
