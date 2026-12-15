"""
two flows at once for two bodies held still, against general relativity's exact solution for them: is the space of
each body's stream flat, as Gullstrand and Painleve's time makes it for one body, and to what order? and what does the
exact solution say about the model's field law, rule L of notes/moving-streams-design.md? (notes/streams-weyl.md)

the exact solution is Bach and Weyl's: two masses on an axis, held apart by a strut along the axis between them. it is
Weyl's static vacuum metric with an axis of symmetry, in his coordinates (rho, z, phi), G = c = 1,

    ds^2 = -e^{2U} dt^2 + e^{-2U} [e^{2 gamma} (drho^2 + dz^2) + rho^2 dphi^2]

where U = U_0 + U_1 is the sum of two Schwarzschild rods' potentials (each a rod of length 2 m_k on the axis, density
1/2), U_k = (1/2) ln((R+ + R- - 2 m_k)/(R+ + R- + 2 m_k)), and gamma follows from U by line integrals,
d_rho gamma = rho (U_rho^2 - U_z^2), d_z gamma = 2 rho U_rho U_z. gamma is quadratic in U, so it is each body's own
gamma_kk and a cross term 2 gamma_01 (Israel and Khan's closed form, with the rods' ends z_i, R_i their distances,
Y_ij = R_i R_j + (z - z_i)(z - z_j) + rho^2):

    e^{2 gamma} = Y_01 Y_23 Y_03 Y_12 / (4 R_0 R_1 R_2 R_3 Y_02 Y_13),   2 gamma_01 = (1/2) ln(Y_03 Y_12 / (Y_02 Y_13))

gamma is 0 on the axis outside the pair and far away, and on the axis between the bodies it is
ln((D^2 - (m_0 + m_1)^2)/(D^2 - (m_0 - m_1)^2)), all of it the cross term: a cone there, the strut, pushing with
m_0 m_1/(D^2 - (m_0 + m_1)^2). the bodies are D = 1 apart in Weyl's z, body 0 at z = -1/2 and body 1 at +1/2

body k's stream is its clocks that fall from rest far away onto it: the geodesics with energy -p_t = 1 that end on
body k. their action is S = -t + W_k, with h^ij d_i W d_j W = e^{-2U} - 1 (h the metric of space at a fixed t), and the
stream's own time is T_k = t - W_k, the time its clocks keep. that time's lapse is 1, so its slices T_k = const are
the stream's space, with the metric h_ij - e^{2U} d_i W_k d_j W_k. for one body this is Gullstrand and Painleve's
time, whose space is flat. a slice's curvature, by Gauss's equation for a vacuum spacetime and a slice whose normal is
the stream's 4-velocity u, is

    R_ij = E_ij + B_ik B^k_j - theta B_ij

E_ij = R_iajb u^a u^b the tides the stream's clocks feel, B_ij = nabla_j u_i how the stream spreads and shears, theta
its trace. in 3 dimensions R_ij gives the whole curvature, so the space is flat where R_ij = 0. for one body, B
exactly cancels E. the study measures how much of E is left, |R|/|E|, and R itself, in units of the compactness
eps = m_0/D

how. W is found along its rays, the geodesics run back from body k: in the plane through the axis they are the rays of
|grad W|^2 = n^2 = e^{2 gamma}(e^{-4U} - e^{-2U}), followed by fourth-order Runge-Kutta, each step WEYL_STEP of the
distance to the nearer body, put back on |p| = n after every step. W's second derivatives come from the variation of
the rays with their launch angle, a tangent to the stream's Lagrangian surface beside the ray's own (its part that
would change the clocks' energy is taken out after every step), so no derivative is taken by differences. the places
are measured from body k: measured from a point D/2 away, their rounding alone left the space of one body curved by a
part in 10^5 at eps = 1e-6. the rays start on a spheroid round body k, its harmonic radius WEYL_LAUNCH m_k. there W is
body k's own stream, with the other body's potential at its centre added, and the first-order part of the rest of the
other body's field, found along body k's own rays from its horizon, on which W is taken to be the same all over
(Weyl.launchSlope). in general relativity that is what rays that end on the body mean, as rays that end on a point do
in Newton's. Newton's pull term, (2/5)(g.d)|d|^(3/2)/sqrt(2 m_k), is too small so near the body: general relativity's
is 2.5 times it at 5 m_k, and comes down to it only as 1 + 7.5 m_k/r. started with Newton's term, the rays moved R by
up to 5e-3 of itself at eps = 1e-2. the rest of p follows from n. each place is reached by aiming (Newton's method,
the angle's slope from the same variation). places on the axis beyond body k are on the ray straight out along the
axis, started 1e-8 rad off it so that 1/rho stays finite

where. the stream's space is measured along the line through the bodies, on each stream's own side (the axis beyond
its body: beyond the other body is its tail, where its rays cross the axis, and between the bodies is the strut), and
across it: in the plane halfway between the bodies, and in the planes through each body, from 0.1 D to 4 D, and at
Newton's first order also from 8 D to 64 D. for two equal bodies the two streams are mirror images, and only body 0's
is run

against. the model's space at the first order beyond Newton is space stretched across the flow, model 2.2's
gamma = delta + (u^2 delta - u u)/c^2, which for one body is general relativity's (docs/part2/curved-space.md). its
curvature, to that order, is R_ij = -Phi_ij + B_ik B_kj - theta B_ij with Phi = sum m/r and B the second derivatives
of Newton's stream, |grad W|^2 = 2 Phi, for point masses in flat space at the same places, found by the same rays.
Weyl's coordinates are harmonic ones to that order, so the two can be compared at the same (rho, z). the 3 eigenvalues
of R_ij (two in the plane through the axis, one round it) are compared, so the frame does not enter

checks. the spacetime is vacuum (its Ricci tensor against its Riemann tensor); U is harmonic; gamma's closed form has
the derivatives the line integrals give and the strut's value; one body alone gives flat space, which tests the rays,
the variation, the curvature and the launch together; B u = 0 and B is symmetric; each eps again with the step halved
and with the rays started half as far out. a diagnostic: the streams' space with gamma's cross term left out (not
vacuum: what adding each body's space without it would give at the second order)

what to expect (the run of 16 December 2026, logs/streamsWeyl/streamsWeyl_2026-12-16_01-17-01): each stream's space
is curved at the first order beyond Newton. its curvature is a fixed share of the tides its clocks feel, the same at
every eps from 1e-6 to 1e-2 (at 1e-6 it is Newton's first order to 4 decimals): 0.10 to 0.41 of them on the line
beyond the stream's body, 0.32 to 1.66 across it halfway between the bodies, 0.52 to 0.97 across it through the other
body. close to its own body the share falls in proportion to the distance: the stream's clocks arrive with the other
body's potential as extra energy, and the space there is a cone, R = -2 Phi_other/r^2 across the flow. far away it
falls as about the inverse square root of the distance (0.07 at 64 D). to the first order the curvature is model
2.2's: the two differ by eps times 0.37 to 15, going as eps^0.99 to eps^1.00, so at the second order. U = U_0 + U_1
exactly, so rule L's clocks are exact for bodies held still. gamma's cross term is of the second order everywhere,
-4 m_0 m_1/D^2 on the axis between the bodies, which is the strut; leaving it out moves the streams' curvature by
0.09 to 1.8 eps of itself. one body alone gives flat space to 1e-11 of its tides; halving the step moves R by 4e-11
of itself, and starting the rays at half the distance by 6e-6 at eps = 1e-2 and 2e-10 or less below. about 2
minutes on 6 processes, 3 when the machine is busy

settings (environment variables, or KEY=value arguments):
  WEYL_EPS      the compactnesses m_0/D, comma-separated (1e-6,1e-5,1e-4,1e-3,1e-2)
  WEYL_RATIO    body 1's mass over body 0's (1); for unequal masses both streams are run
  WEYL_STEP     each step of the rays, as a share of the distance to the nearer body (2e-3); it is run again at half
  WEYL_LAUNCH   where the rays start: the harmonic radius round their body, in its masses (5); it is run again at half
  WEYL_NEWTON   where Newton's rays start, in D (1e-5)
  WEYL_CROSS    the compactnesses at which the space is also measured with gamma's cross term left out (1e-3,1e-2)
  WEYL_WORKERS  processes (6)
  WEYL_FOLDER   where the run goes (logs/streamsWeyl/streamsWeyl_<datetime>)
it draws nothing, so it writes no backgrounds. it writes targets.log (every place, every eps, every setting) and
summary.log
run: python3 studies/streams_weyl.py     (needs sympy)
"""
import math
import os
import sys
import time
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np

for _arg in sys.argv[1:]:
  if '=' in _arg:
    os.environ[_arg.split('=', 1)[0]] = _arg.split('=', 1)[1]

EPS = [float(e) for e in os.environ.get('WEYL_EPS', '1e-6,1e-5,1e-4,1e-3,1e-2').split(',') if e]
RATIO = float(os.environ.get('WEYL_RATIO', '1'))
STEP = float(os.environ.get('WEYL_STEP', '2e-3'))
LAUNCH = float(os.environ.get('WEYL_LAUNCH', '5'))
NEWTON_LAUNCH = float(os.environ.get('WEYL_NEWTON', '1e-5'))
CROSS = [float(e) for e in os.environ.get('WEYL_CROSS', '1e-3,1e-2').split(',') if e]
WORKERS = int(os.environ.get('WEYL_WORKERS', '6'))
AXIS_OFF = 1e-8                                  #the ray along the axis starts this far off it, in radians
CENTRES = (-0.5, 0.5)                            #the bodies' places in Weyl's z, D = 1


# ---------------------------------------------------------------- the spacetime's curvature, by sympy

_CURVATURE = None


def curvature():
  """Weyl's metric's Christoffel symbols and its Riemann tensor R_abcd, worked out by sympy for any U(rho, z) and
  gamma(rho, z), as numpy functions of (rho, U, U_rho, U_z, U_rhorho, U_rhoz, U_zz, gamma, and its derivatives).
  coordinates (t, rho, z, phi). returns ({(a, b, c, d): f}, {(a, b, c): f}), the first with a < b, c < d and
  (a, b) <= (c, d), the second with b <= c"""
  global _CURVATURE
  if _CURVATURE is not None:
    return _CURVATURE
  import sympy as sp
  t, r, z, ph = sp.symbols('t rho z phi', real=True)
  X = [t, r, z, ph]
  Uf, gf = sp.Function('U')(r, z), sp.Function('g')(r, z)
  g = sp.diag(-sp.exp(2*Uf), sp.exp(2*gf - 2*Uf), sp.exp(2*gf - 2*Uf), r**2*sp.exp(-2*Uf))
  gi = g.inv()
  Gam = [[[sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d])) for d in range(4))/2
           for c in range(4)] for b in range(4)] for a in range(4)]

  def lowered(a, b, c, d):
    return sum(g[a, e]*(sp.diff(Gam[e][d][b], X[c]) - sp.diff(Gam[e][c][b], X[d])
                        + sum(Gam[e][c][f]*Gam[f][d][b] - Gam[e][d][f]*Gam[f][c][b] for f in range(4)))
               for e in range(4))
  syms = sp.symbols('U Ur Uz Urr Urz Uzz G Gr Gz Grr Grz Gzz', real=True)
  U, Ur, Uz, Urr, Urz, Uzz, G, Gr, Gz, Grr, Grz, Gzz = syms
  swap = [(sp.Derivative(Uf, r, 2), Urr), (sp.Derivative(Uf, r, z), Urz), (sp.Derivative(Uf, z, 2), Uzz),
          (sp.Derivative(gf, r, 2), Grr), (sp.Derivative(gf, r, z), Grz), (sp.Derivative(gf, z, 2), Gzz),
          (sp.Derivative(Uf, r), Ur), (sp.Derivative(Uf, z), Uz), (sp.Derivative(gf, r), Gr),
          (sp.Derivative(gf, z), Gz), (Uf, U), (gf, G)]

  def plain(e):
    for a, b in swap:
      e = e.subs(a, b)
    return sp.simplify(e)
  pairs = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
  riemann = {}
  for i, (a, b) in enumerate(pairs):
    for c, d in pairs[i:]:
      v = plain(lowered(a, b, c, d))
      if v != 0:
        riemann[(a, b, c, d)] = sp.lambdify((r,) + syms, v, 'numpy')
  christoffel = {}
  for a in range(4):
    for b in range(4):
      for c in range(b, 4):
        v = plain(Gam[a][b][c])
        if v != 0:
          christoffel[(a, b, c)] = sp.lambdify((r,) + syms, v, 'numpy')
  _CURVATURE = (riemann, christoffel)
  return _CURVATURE


def riemannTensor(rho, F):
  """R_abcd, (n, 4, 4, 4, 4), from the field's values F = (U, ..., gamma_zz)"""
  n = len(rho)
  R = np.zeros((n, 4, 4, 4, 4))
  for (a, b, c, d), f in curvature()[0].items():
    v = f(rho, *F)*np.ones(n)
    for (p, q, s, w), sign in (((a, b, c, d), 1), ((b, a, c, d), -1), ((a, b, d, c), -1), ((b, a, d, c), 1)):
      R[:, p, q, s, w] = R[:, s, w, p, q] = sign*v
  return R


def christoffelSymbols(rho, F):
  """Gamma^a_bc, (n, 4, 4, 4)"""
  n = len(rho)
  out = np.zeros((n, 4, 4, 4))
  for (a, b, c), f in curvature()[1].items():
    out[:, a, b, c] = out[:, a, c, b] = f(rho, *F)*np.ones(n)
  return out


# ---------------------------------------------------------------- the two bodies

def gammaDerivatives(rho, P, Q):
  """the derivatives of gamma's bilinear part gamma[P, Q], symmetrized, from those of two potentials P and Q
  (each (P_rho, P_z, P_rhorho, P_rhoz, P_zz)): gamma_rho = rho (P_rho Q_rho - P_z Q_z),
  gamma_z = rho (P_rho Q_z + P_z Q_rho), and their derivatives"""
  Pr, Pz, Prr, Prz, Pzz = P
  Qr, Qz, Qrr, Qrz, Qzz = Q
  return np.array([rho*(Pr*Qr - Pz*Qz), rho*(Pr*Qz + Pz*Qr),
                   (Pr*Qr - Pz*Qz) + rho*(Prr*Qr + Pr*Qrr - Prz*Qz - Pz*Qrz),
                   rho*(Prz*Qr + Pr*Qrz - Pzz*Qz - Pz*Qzz),
                   rho*(Prz*Qz + Pr*Qzz + Pzz*Qr + Pz*Qrz)])


class Weyl:
  """Bach and Weyl's two bodies held still, in Weyl's coordinates, D = 1, G = c = 1: body 0 of mass eps at z = -1/2,
  body 1 of mass ratio*eps at +1/2. every place is given from one body, k: (rho, zeta), zeta = z - z_k, so that the
  places near it keep their precision. cross=False leaves gamma's cross term out (not vacuum: a diagnostic)"""

  exact = True

  def __init__(self, eps, ratio=RATIO, cross=True):
    self.m = (eps, ratio*eps)
    self.cross = cross

  def offset(self, k):
    """the other body's place, from body k"""
    return CENTRES[1 - k] - CENTRES[k]

  def half(self, k):
    """the half-length of body k's rod, which sets the spheroids round it"""
    return self.m[k]

  def ends(self, k):
    """the rods' four ends, from body k: body 0's lower and upper, body 1's lower and upper"""
    c0, c1 = CENTRES[0] - CENTRES[k], CENTRES[1] - CENTRES[k]
    return (c0 - self.m[0], c0 + self.m[0], c1 - self.m[1], c1 + self.m[1])

  def rod(self, k, b, rho, zeta):
    """body b's potential U_b and its derivatives (U, U_rho, U_z, U_rhorho, U_rhoz, U_zz), at places from body k"""
    m = self.m[b]
    if m == 0:
      return [np.zeros_like(rho)]*6
    e = self.ends(k)
    zp, zm = zeta - e[2*b + 1], zeta - e[2*b]
    Rp, Rm = np.sqrt(rho*rho + zp*zp), np.sqrt(rho*rho + zm*zm)
    S = Rp + Rm
    Sr, Sz = rho*(1/Rp + 1/Rm), zp/Rp + zm/Rm
    Srr, Srz, Szz = zp*zp/Rp**3 + zm*zm/Rm**3, -rho*(zp/Rp**3 + zm/Rm**3), rho*rho*(1/Rp**3 + 1/Rm**3)
    q = S*S - 4*m*m
    a, c = 2*m/q, 4*m*S/(q*q)
    return [0.5*np.log1p(-4*m/(S + 2*m)), a*Sr, a*Sz, a*Srr - c*Sr*Sr, a*Srz - c*Sr*Sz, a*Szz - c*Sz*Sz]

  @staticmethod
  def Y(rho, a, b):
    """Y = R_a R_b + a b + rho^2, a and b the heights above two ends, without the cancellation when they differ in
    sign (near the axis between the ends)"""
    Ra, Rb = np.sqrt(rho*rho + a*a), np.sqrt(rho*rho + b*b)
    same = a*b >= 0
    apart = rho*rho*(a*a + b*b + rho*rho)/np.where(same, 1.0, Ra*Rb - a*b) + rho*rho
    return np.where(same, Ra*Rb + a*b + rho*rho, apart)

  def gammas(self, k, rho, zeta):
    """gamma_00, gamma_11 (each body's own) and 2 gamma_01 (the cross term), at places from body k"""
    e = self.ends(k)
    h = [zeta - x for x in e]
    R = [np.sqrt(rho*rho + x*x) for x in h]
    Y = lambda i, j: self.Y(rho, h[i], h[j])
    zero = np.zeros_like(rho)
    g00 = 0.5*np.log(Y(0, 1)/(2*R[0]*R[1])) if self.m[0] else zero
    g11 = 0.5*np.log(Y(2, 3)/(2*R[2]*R[3])) if self.m[1] else zero
    g01 = 0.5*np.log(Y(0, 3)*Y(1, 2)/(Y(0, 2)*Y(1, 3))) if self.m[0] and self.m[1] else zero
    return g00, g11, g01

  def field(self, k, rho, zeta):
    """U, U_rho, U_z, U_rhorho, U_rhoz, U_zz, gamma, gamma_rho, gamma_z, gamma_rhorho, gamma_rhoz, gamma_zz"""
    A, B = self.rod(k, 0, rho, zeta), self.rod(k, 1, rho, zeta)
    U = [a + b for a, b in zip(A, B)]
    g00, g11, g01 = self.gammas(k, rho, zeta)
    d = gammaDerivatives(rho, A[1:], A[1:]) + gammaDerivatives(rho, B[1:], B[1:])
    if self.cross:
      return U + [g00 + g11 + g01] + list(d + 2*gammaDerivatives(rho, A[1:], B[1:]))
    return U + [g00 + g11] + list(d)

  def n2(self, k, rho, zeta):
    """n^2 = e^{2 gamma}(e^{-4U} - e^{-2U}) = |grad W|^2 in the plane through the axis, its gradient and Hessian"""
    U, Ur, Uz, Urr, Urz, Uzz, G, Gr, Gz, Grr, Grz, Gzz = self.field(k, rho, zeta)
    e2, x = np.exp(-2*U), np.expm1(-2*U)
    f, f1, f2 = e2*x, -2*e2*(1 + 2*x), e2*(16*e2 - 4)     #e^-4U - e^-2U and its derivatives in U
    E = np.exp(2*G)
    return (E*f, E*(2*Gr*f + f1*Ur), E*(2*Gz*f + f1*Uz),
            E*((2*Grr + 4*Gr*Gr)*f + 4*Gr*f1*Ur + f2*Ur*Ur + f1*Urr),
            E*((2*Grz + 4*Gr*Gz)*f + 2*Gr*f1*Uz + 2*Gz*f1*Ur + f2*Ur*Uz + f1*Urz),
            E*((2*Gzz + 4*Gz*Gz)*f + 4*Gz*f1*Uz + f2*Uz*Uz + f1*Uzz))

  def pull(self, k):
    """the other body's pull at body k, along z: -dU_other/dz there"""
    zero = np.zeros(1)
    return -float(self.rod(k, 1 - k, zero, zero)[2][0])

  def launchSlope(self, k, theta, r0, nodes=48):
    """dW/dtheta on the spheroid of harmonic radius r0 round body k, at the angles theta. in the prolate coordinates
    round its rod, rho = m sqrt(x^2 - 1) sin(theta), zeta = m x cos(theta), the spheroid is x = r0/m, and the meridian
    eikonal reads (x^2 - 1) W_x^2 + sin^2(theta) W_y^2 = m^2 (x^2 - 1) e^{2 gamma_r} F(U), F = e^-4U - e^-2U, gamma_r
    = gamma less body k's own part. body k's own stream, with the other body's U at its centre, c, added, is
    W_0' = m sqrt(F(U_k + c)), and its rays are the lines of constant theta. to the first order in the rest of the
    other body's field (all of it, tides included),
        W_x = W_0' + m (e^{2 gamma_r} F(U) - F(U_k + c))/(2 sqrt(F(U_k + c))),
    taken from the horizon, x = 1, where W is the same all over: the rays leave the body as they would leave a point.
    the parts that grow near the horizon are the same at every theta (a static horizon's surface gravity is the same
    all over it), so W's slope along the spheroid has none; it is found by Gauss and Legendre's rule in u,
    x = 1 + (x0 - 1) u^2. gamma's cross term is kept even when the field leaves it out: without it the horizon's
    surface gravity is not the same all over it, and W cannot be the same all over the horizon, so the diagnostic's
    rays start as the exact solution's do"""
    m, j = self.m[k], 1 - k
    if self.m[j] == 0:
      return np.zeros_like(theta)
    x0 = r0/m
    u, w = np.polynomial.legendre.leggauss(nodes)
    u, w = 0.5*(u + 1), 0.5*w
    t = np.repeat((x0 - 1)*u*u, len(theta))                  #x - 1, kept apart for its precision near the horizon
    wt = np.repeat(2*(x0 - 1)*u*w, len(theta))
    th = np.tile(theta, nodes)
    x, sq, cs, sn = 1 + t, np.sqrt(t*(2 + t)), np.cos(th), np.sin(th)
    rho, zeta = m*sq*sn, m*x*cs
    Uj, Ujr, Ujz = self.rod(k, j, rho, zeta)[:3]
    c = float(self.rod(k, j, np.zeros(1), np.zeros(1))[0][0])
    q = x*x - cs*cs
    Ukr, Ukz = x*sn/(m*sq*q), cs/(m*q)                         #body k's own U's derivatives, exact near its rod
    gr, gz = rho*(Ujr*Ujr - Ujz*Ujz), 2*rho*Ujr*Ujz            #gamma_jj's derivatives
    g00, g11, g01 = self.gammas(k, rho, zeta)
    G = (g11 if k == 0 else g00) + g01
    gr, gz = gr + 2*rho*(Ukr*Ujr - Ukz*Ujz), gz + 2*rho*(Ukr*Ujz + Ukz*Ujr)
    dr, dz = m*sq*cs, -m*x*sn                                  #d rho/d theta, d zeta/d theta
    Uk = 0.5*np.log(t/(2 + t))
    e, e0 = np.expm1(-2*(Uk + Uj)), np.expm1(-2*(Uk + c))
    F, F1, F0 = (1 + e)*e, -2*(1 + e)*(1 + 2*e), (1 + e0)*e0
    f = 0.5*m*np.exp(2*G)*(2*(gr*dr + gz*dz)*F + F1*(Ujr*dr + Ujz*dz))/np.sqrt(F0)
    return np.sum((wt*f).reshape(nodes, len(theta)), axis=0)

  def strut(self):
    """gamma on the axis between the bodies, and the strut's push, (1/4)(e^-gamma - 1)"""
    m0, m1 = self.m
    g = math.log1p(-4*m0*m1/(1 - (m0 - m1)**2))
    return g, 0.25*math.expm1(-g)


class Newton:
  """Newton's two point masses in flat space, 1 and ratio, D = 1, places from body k as in Weyl: the first order"""

  exact = False

  def __init__(self, ratio=RATIO):
    self.m = (1.0, ratio)

  def offset(self, k):
    return CENTRES[1 - k] - CENTRES[k]

  def half(self, k):
    return 0.0

  def phi(self, k, rho, zeta):
    """Phi = sum m/r (positive) and its derivatives"""
    out = [np.zeros_like(rho) for _ in range(6)]
    for b in (0, 1):
      if self.m[b] == 0:
        continue
      dz = zeta - (CENTRES[b] - CENTRES[k])
      r2 = rho*rho + dz*dz
      r = np.sqrt(r2)
      r3, r5 = r2*r, r2*r2*r
      m = self.m[b]
      for i, v in enumerate((m/r, -m*rho/r3, -m*dz/r3, m*(3*rho*rho/r5 - 1/r3), 3*m*rho*dz/r5, m*(3*dz*dz/r5 - 1/r3))):
        out[i] = out[i] + v
    return out

  def n2(self, k, rho, zeta):
    return tuple(2*v for v in self.phi(k, rho, zeta))

  def pull(self, k):
    d = self.offset(k)
    return self.m[1 - k]*d/abs(d)**3

  def launchSlope(self, k, theta, r0):
    """dW/dtheta on the sphere of radius r0 round body k: W there is the first-order part of the other body's pull,
    (2/5)(g.d)|d|^(3/2)/sqrt(2 m_k)"""
    return -0.4*self.pull(k)*r0**2.5/math.sqrt(2*self.m[k])*np.sin(theta)


# ---------------------------------------------------------------- the rays

def rates(field, k, y):
  """y = (rho, zeta, p_rho, p_z, and their variations), (n, 8): x' = p, p' = grad(n^2)/2, and the same linearized"""
  n2, gr, gz, hrr, hrz, hzz = field.n2(k, y[:, 0], y[:, 1])
  return np.column_stack([y[:, 2], y[:, 3], 0.5*gr, 0.5*gz, y[:, 6], y[:, 7],
                          0.5*(hrr*y[:, 4] + hrz*y[:, 5]), 0.5*(hrz*y[:, 4] + hzz*y[:, 5])])


def project(field, k, y):
  """each ray put back on |p| = n, and its variation back on dK = 0 (K = (p^2 - n^2)/2), by a change along p"""
  n2, gr, gz = field.n2(k, y[:, 0], y[:, 1])[:3]
  s = np.sqrt(n2/(y[:, 2]**2 + y[:, 3]**2))
  y[:, 2] *= s
  y[:, 3] *= s
  dK = y[:, 2]*y[:, 6] + y[:, 3]*y[:, 7] - 0.5*(gr*y[:, 4] + gz*y[:, 5])
  y[:, 6] -= dK*y[:, 2]/n2
  y[:, 7] -= dK*y[:, 3]/n2
  return y


def rk4(field, k, y, ds):
  ds = ds[:, None]
  k1 = rates(field, k, y)
  k2 = rates(field, k, y + 0.5*ds*k1)
  k3 = rates(field, k, y + 0.5*ds*k2)
  k4 = rates(field, k, y + ds*k3)
  return project(field, k, y + ds/6*(k1 + 2*k2 + 2*k3 + k4))


def launch(field, k, theta, r0):
  """body k's rays leaving the spheroid of harmonic radius r0 round it, at the angles theta from +z: (n, 8).
  p's part along the spheroid is W's slope there (the field's launchSlope) and the rest follows from n. the variation
  is the derivative in theta, by differences"""
  a = math.sqrt(r0*r0 - field.half(k)**2)

  def state(th):
    rho, zeta = a*np.sin(th), r0*np.cos(th)
    T = np.column_stack([a*np.cos(th), -r0*np.sin(th)])
    N = np.column_stack([r0*np.sin(th), a*np.cos(th)])
    N /= np.linalg.norm(N, axis=1)[:, None]
    T2 = np.sum(T*T, 1)
    along = field.launchSlope(k, th, r0)/T2
    n2 = field.n2(k, rho, zeta)[0]
    p = along[:, None]*T + np.sqrt(n2 - along*along*T2)[:, None]*N
    return np.column_stack([rho, zeta, p])
  dth = 1e-5
  y = np.column_stack([state(theta), (state(theta + dth) - state(theta - dth))/(2*dth)])
  return project(field, k, y)


def capture(field, k):
  """a ray that comes this near the other body's centre is dropped (it falls in, or is in the stream's tail)"""
  return max(4*field.half(1 - k), 1e-3)


def land(field, k, y0, ds, r0, r1, dstar):
  """the states where the rays, between y0 (at r0 < dstar from body k) and a step ds on (at r1 >= dstar), are exactly
  dstar from body k: regula falsi on the step (Illinois)"""
  lo, hi = np.zeros_like(ds), ds.copy()
  flo, fhi = r0 - dstar, r1 - dstar
  y = y0
  for _ in range(60):
    s = lo - flo*(hi - lo)/(fhi - flo)
    y = rk4(field, k, y0, s)
    f = np.hypot(y[:, 0], y[:, 1]) - dstar
    if np.all(np.abs(f) <= 1e-15*dstar):
      break
    left = f < 0
    lo, flo, fhi = np.where(left, s, lo), np.where(left, f, flo), np.where(left, 0.5*fhi, fhi)
    hi, fhi, flo = np.where(left, hi, s), np.where(left, fhi, f), np.where(left, flo, 0.5*flo)
  return y


def follow(field, k, y, dstar, h):
  """the rays y carried out to the distances dstar from body k: their states there, and which got there"""
  y = y.copy()
  out = np.full_like(y, np.nan)
  live = np.arange(len(y))
  other, near = field.offset(k), capture(field, k)
  for _ in range(400000):
    if not len(live):
      break
    yl = y[live]
    rk, rj = np.hypot(yl[:, 0], yl[:, 1]), np.hypot(yl[:, 0], yl[:, 1] - other)
    ds = h*np.minimum(rk, rj)/np.hypot(yl[:, 2], yl[:, 3])
    new = rk4(field, k, yl, ds)
    rn = np.hypot(new[:, 0], new[:, 1])
    over = rn >= dstar[live]
    if over.any():
      i = np.where(over)[0]
      out[live[i]] = land(field, k, yl[i], ds[i], rk[i], rn[i], dstar[live[i]])
    y[live] = new
    live = live[~over & (np.hypot(new[:, 0], new[:, 1] - other) > near)]
  return out, ~np.isnan(out[:, 0])


def aim(field, k, places, guess, h, r0, tol=1e-12):
  """body k's stream at the places (rho, z) (Weyl's z): the states of the rays that reach them, by Newton's method on
  the launch angle, the angle's slope from the variation. places on the axis (rho = 0) are on the ray straight out
  along it, which needs no aiming. returns the states, the launch angles and the misses (rad)"""
  rho, zeta = places[:, 0], places[:, 1] - CENTRES[k]
  dstar, want = np.hypot(rho, zeta), np.arctan2(rho, zeta)
  axis = rho == 0
  theta = np.where(axis, np.where(zeta < 0, math.pi - AXIS_OFF, AXIS_OFF), guess)
  states, miss = np.full((len(places), 8), np.nan), np.full(len(places), np.nan)
  todo = np.arange(len(places))
  for _ in range(15):
    y, ok = follow(field, k, launch(field, k, theta[todo], r0), dstar[todo], h)
    states[todo] = y
    got = np.arctan2(y[:, 0], y[:, 1])
    miss[todo] = np.where(axis[todo], 0.0, got - want[todo])
    x, dx, xp = y[:, 0:2], y[:, 4:6], y[:, 2:4]
    dX = dx - xp*(np.sum(x*dx, 1)/np.sum(x*xp, 1))[:, None]
    slope = (y[:, 1]*dX[:, 0] - y[:, 0]*dX[:, 1])/dstar[todo]**2
    left = ok & ~axis[todo] & (np.abs(miss[todo]) > tol)
    theta[todo[left]] -= miss[todo[left]]/slope[left]
    todo = todo[left]
    if not len(todo):
      break
  return states, theta, miss


# ---------------------------------------------------------------- the curvature of a stream's space

def secondDerivatives(field, k, y):
  """W's second derivatives in the plane through the axis, (n, 2, 2): W [dx, x'] = [dp, p'], and how far the
  solution is from symmetric (a check that the variation is on the stream's Lagrangian surface)"""
  n2, gr, gz = field.n2(k, y[:, 0], y[:, 1])[:3]
  A = np.stack([np.column_stack([y[:, 4], y[:, 2]]), np.column_stack([y[:, 5], y[:, 3]])], 1)
  P = np.stack([np.column_stack([y[:, 6], 0.5*gr]), np.column_stack([y[:, 7], 0.5*gz])], 1)
  W = P @ np.linalg.inv(A)
  return 0.5*(W + np.swapaxes(W, 1, 2)), np.abs(W[:, 0, 1] - W[:, 1, 0])/np.abs(W).max(axis=(1, 2))


def sliceCurvature(field, k, y):
  """the curvature of body k's stream's space at the states y, in the triad along the flow, across it in the plane
  through the axis, and round the axis: E, B and R = E + B^2 - theta B (+ the spacetime's Ricci tensor, projected,
  which is 0 in vacuum), with checks"""
  rho, zeta, pr, pz = y[:, 0], y[:, 1], y[:, 2], y[:, 3]
  n = len(rho)
  W2, asym = secondDerivatives(field, k, y)
  F = field.field(k, rho, zeta)
  U, G = F[0], F[6]
  inv = np.zeros((n, 4, 4))
  inv[:, 0, 0], inv[:, 1, 1], inv[:, 2, 2], inv[:, 3, 3] = -np.exp(-2*U), np.exp(2*U - 2*G), np.exp(2*U - 2*G), \
    np.exp(2*U)/rho**2
  ul = np.zeros((n, 4))
  ul[:, 0], ul[:, 1], ul[:, 2] = -1, pr, pz
  uu = np.einsum('nab,nb->na', inv, ul)
  H = np.zeros((n, 4, 4))
  H[:, 1:3, 1:3] = W2
  B = H - np.einsum('nlab,nl->nab', christoffelSymbols(rho, F), ul)
  Rm = riemannTensor(rho, F)
  E = np.einsum('nambl,nm,nl->nab', Rm, uu, uu)
  Ric = np.einsum('ncd,ncadb->nab', inv, Rm)
  #the triad: the static frame boosted to the stream (e_t = e^-U d_t, e_rho = e^(U - gamma) d_rho, ...)
  sc = np.exp(U - G)
  ur, uz = sc*pr, sc*pz
  speed = np.hypot(ur, uz)
  vr, vz = ur/speed, uz/speed
  T = np.zeros((n, 3, 4))
  T[:, 0, 0], T[:, 0, 1], T[:, 0, 2] = speed*np.exp(-U), np.exp(-U)*vr*sc, np.exp(-U)*vz*sc
  T[:, 1, 1], T[:, 1, 2] = -vz*sc, vr*sc
  T[:, 2, 3] = np.exp(U)/rho
  side = lambda X: np.einsum('nia,nab,njb->nij', T, X, T)
  Et, Bt, Rict = side(E), side(B), side(Ric)
  theta = np.trace(Bt, axis1=1, axis2=2)
  R = Et + Bt @ Bt - theta[:, None, None]*Bt + Rict
  norm = lambda X: np.sqrt(np.sum(X*X, axis=(1, 2)))
  checks = {'B.u': np.abs(np.einsum('nab,nb->na', B, uu)).max(1)/norm(Bt),
            'B asym': np.abs(Bt - np.swapaxes(Bt, 1, 2)).max(axis=(1, 2))/norm(Bt),
            'W asym': asym, 'tr E': np.abs(np.trace(Et, axis1=1, axis2=2))/norm(Et),
            'Ricci': np.abs(Ric).max(axis=(1, 2))/np.abs(Rm).max(axis=(1, 2, 3, 4)),
            'u.u': np.abs(np.einsum('na,nab,nb->n', ul, inv, ul) + 1)}
  return Et, Bt, R, checks


def flatCurvature(field, k, y):
  """the first order: R = -Phi'' + B^2 - theta B in flat space, B W's second derivatives, in the triad along the
  flow, across it in the plane through the axis, and round the axis"""
  rho, zeta, pr, pz = y[:, 0], y[:, 1], y[:, 2], y[:, 3]
  n = len(rho)
  W2, asym = secondDerivatives(field, k, y)
  P, Pr, Pz, Prr, Prz, Pzz = field.phi(k, rho, zeta)
  B, Ph = np.zeros((n, 3, 3)), np.zeros((n, 3, 3))
  B[:, :2, :2] = W2
  B[:, 2, 2] = pr/rho
  Ph[:, 0, 0], Ph[:, 0, 1], Ph[:, 1, 0], Ph[:, 1, 1], Ph[:, 2, 2] = Prr, Prz, Prz, Pzz, Pr/rho
  speed = np.hypot(pr, pz)
  vr, vz = pr/speed, pz/speed
  T = np.zeros((n, 3, 3))
  T[:, 0, 0], T[:, 0, 1], T[:, 1, 0], T[:, 1, 1], T[:, 2, 2] = vr, vz, -vz, vr, 1
  side = lambda X: np.einsum('nia,nab,njb->nij', T, X, T)
  Et, Bt = side(-Ph), side(B)
  theta = np.trace(Bt, axis1=1, axis2=2)
  return Et, Bt, Et + Bt @ Bt - theta[:, None, None]*Bt, {'W asym': asym}


def measures(E, R):
  """per place: |R|/|E|, R's eigenvalues (the two in the plane through the axis, least first, and the one round it),
  |R|, |E| and the scalar curvature"""
  norm = lambda X: np.sqrt(np.sum(X*X, axis=(1, 2)))
  eig = np.column_stack([np.linalg.eigvalsh(R[:, :2, :2]), R[:, 2, 2]])
  return {'share': norm(R)/norm(E), 'eig': eig, 'R': norm(R), 'E': norm(E), 'scalar': np.trace(R, axis1=1, axis2=2)}


# ---------------------------------------------------------------- the places

def places(k):
  """body k's stream's places: (name, rho, z), z Weyl's. along the line through the bodies on body k's own side, and
  across it halfway between the bodies and through each body"""
  zk, zj = CENTRES[k], CENTRES[1 - k]
  away = -1 if zk < zj else 1
  out = [('the axis beyond body %d, %g D from it' % (k, d), 0.0, zk + away*d) for d in (0.1, 0.25, 0.5, 1, 2, 4)]
  out += [('halfway between, %g D from the axis' % r, r, 0.5*(zk + zj)) for r in (0.1, 0.25, 0.5, 1, 2, 4)]
  out += [('across body %d (its own), %g D' % (k, r), r, zk) for r in (0.1, 0.25, 0.5, 1, 2)]
  out += [('across body %d (the other), %g D' % (1 - k, r), r, zj) for r in (0.25, 0.5, 1, 2)]
  return out


def farPlaces(k):
  """places far from the pair, for Newton's first order: along the line through the bodies beyond body k, across it
  halfway between them, and across it through body k, 8 to 64 D out"""
  zk, zj = CENTRES[k], CENTRES[1 - k]
  away = -1 if zk < zj else 1
  far = (8, 16, 32, 64)
  return ([('the axis beyond body %d, %g D from it' % (k, d), 0.0, zk + away*d) for d in far]
          + [('halfway between, %g D from the axis' % r, r, 0.5*(zk + zj)) for r in far]
          + [('across body %d (its own), %g D' % (k, r), r, zk) for r in far])


def job(args):
  """one worker's run: (label, kind, eps, ratio, k, h, launch factor, cross, guess) -> (label, results). kind is
  'newton' (Newton's first order), 'far' (the same, far from the pair), 'pair' or 'one' (body k alone)"""
  label, kind, eps, ratio, k, h, factor, cross, guess = args
  t0 = time.time()
  if kind in ('newton', 'far'):
    field = Newton(ratio)
    r0 = NEWTON_LAUNCH
  else:
    field = Weyl(eps, ratio, cross)
    if kind == 'one':                              #body k alone
      field.m = tuple(field.m[b] if b == k else 0.0 for b in (0, 1))
    r0 = factor*field.m[k]
  P = farPlaces(k) if kind == 'far' else places(k)
  xy = np.array([[r, z] for _, r, z in P])
  if guess is None:
    guess = np.arctan2(xy[:, 0], xy[:, 1] - CENTRES[k])
  far = np.hypot(xy[:, 0], xy[:, 1] - CENTRES[k]) > 1.5*r0   #places this near the body are inside the launch
  y, theta, miss = np.full((len(P), 8), np.nan), np.full(len(P), np.nan), np.full(len(P), np.nan)
  y[far], theta[far], miss[far] = aim(field, k, xy[far], np.array(guess)[far], h, r0)
  ok = ~np.isnan(y[:, 0])
  out = {'theta': theta, 'miss': miss, 'ok': ok, 'seconds': time.time() - t0, 'r0': r0}
  if ok.any():
    if kind in ('newton', 'far'):
      E, B, R, checks = flatCurvature(field, k, y[ok])
    else:
      E, B, R, checks = sliceCurvature(field, k, y[ok])
    out['measures'] = {key: _spread(ok, v) for key, v in measures(E, R).items()}
    out['checks'] = {key: _spread(ok, v) for key, v in checks.items()}
    out['R'], out['E'], out['B'] = _spread(ok, R), _spread(ok, E), _spread(ok, B)
    if kind in ('pair', 'one'):
      g00, g11, g01 = field.gammas(k, xy[:, 0], xy[:, 1] - CENTRES[k])
      out['gammas'] = np.column_stack([g00, g11, g01])
  return label, out


def _spread(ok, v):
  """v, given at the places that were reached, put back among all of them (nan where not)"""
  out = np.full((len(ok),) + v.shape[1:], np.nan)
  out[ok] = v
  return out


# ---------------------------------------------------------------- the field law

def streamsOf(ratio):
  """the streams run: for equal masses the two are mirror images, so only body 0's"""
  return [0] if ratio == 1 else [0, 1]


def fieldLaw(eps, ratio, k):
  """the field law at one eps, at body k's stream's places: U's Laplacian over its largest second derivative,
  gamma's parts (each body's own, and the cross term), gamma on the axis beyond the bodies, gamma just off the axis
  between them against the strut's, and gamma's derivatives against differences of its closed form"""
  W = Weyl(eps, ratio)
  P = places(k)
  rho = np.array([r for _, r, _ in P])
  zeta = np.array([z for _, _, z in P]) - CENTRES[k]
  off = rho > 0
  F = W.field(k, rho[off], zeta[off])
  out = {'laplacian': np.max(np.abs(F[3] + F[1]/rho[off] + F[5])/np.maximum(np.abs(F[3]), np.abs(F[5])))}
  g00, g11, g01 = W.gammas(k, rho, zeta)
  out['own'], out['cross'] = g00 + g11, g01
  out['beyond'] = np.max(np.abs((g00 + g11 + g01)[~off]))
  mid = np.array([0.5*W.offset(k)])
  out['strut'] = W.strut()
  out['strut check'] = abs(sum(W.gammas(k, np.array([1e-9]), mid))[0]/out['strut'][0] - 1)
  d = 1e-5
  total = lambda r, z: sum(W.gammas(k, r, z))
  dr = (total(rho[off] + d, zeta[off]) - total(rho[off] - d, zeta[off]))/(2*d)
  dz = (total(rho[off], zeta[off] + d) - total(rho[off], zeta[off] - d))/(2*d)
  out['derivatives'] = np.max(np.maximum(np.abs(dr - F[7]), np.abs(dz - F[8]))/np.maximum(np.abs(F[7]), np.abs(F[8])))
  return out


# ---------------------------------------------------------------- the run

def _label(L):
  kind, k, eps, h, factor, cross = L
  if kind in ('newton', 'far'):
    return "Newton's first order%s, body %d's stream, step %g" % (' far away' if kind == 'far' else '', k, h)
  return ('%s, body %d%s, eps %g, step %g, launch %g m%s'
          % ({'pair': 'the pair', 'one': 'body %d alone' % k}[kind], k, "'s stream" if kind == 'pair' else '', eps, h,
             factor, '' if cross else ", gamma's cross term left out"))


def main():
  from datetime import datetime
  from multiprocessing import Pool
  from engine.logger import LOG_DIR
  folder = os.environ.get('WEYL_FOLDER') or os.path.join(LOG_DIR, 'streamsWeyl', 'streamsWeyl_'
                                                         + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  start = time.time()
  h, L = STEP, LAUNCH
  streams = streamsOf(RATIO)
  res = {}
  newton = lambda k, hh=h: ('newton', k, None, hh, None, True)
  far = lambda k: ('far', k, None, h, None, True)
  pair = lambda k, eps, hh=h, ff=L, cross=True: ('pair', k, eps, hh, ff, cross)
  one = lambda k, eps: ('one', k, eps, h, L, True)

  def run(pool, jobs):
    for label, out in pool.imap_unordered(job, sorted(jobs, key=lambda j: j[5]), chunksize=1):
      res[label] = out
      print('%-90s %6.1f s, %d of %d places' % (_label(label), out['seconds'], out['ok'].sum(), len(out['ok'])),
            flush=True)
  with Pool(WORKERS) as pool:
    run(pool, [(newton(k), 'newton', 1.0, RATIO, k, h, None, True, None) for k in streams]
              + [(far(k), 'far', 1.0, RATIO, k, h, None, True, None) for k in streams])
    jobs = []
    for k in streams:
      guess = res[newton(k)]['theta']
      jobs.append((newton(k, h/2), 'newton', 1.0, RATIO, k, h/2, None, True, guess))
      for eps in EPS:
        for hh, ff in ((h, L), (h/2, L), (h, L/2)):
          jobs.append((pair(k, eps, hh, ff), 'pair', eps, RATIO, k, hh, ff, True, guess))
        jobs.append((one(k, eps), 'one', eps, RATIO, k, h, L, True, None))
      for eps in CROSS:
        jobs.append((pair(k, eps, cross=False), 'pair', eps, RATIO, k, h, L, False, guess))
    run(pool, jobs)
  minutes = (time.time() - start)/60

  with open(os.path.join(folder, 'targets.log'), 'w') as f:
    f.write('every run, at every place: whether it was reached, the launch angle (rad), the miss (rad), |R|/|E|, R\'s'
            ' eigenvalues (the two in the plane through the axis, least first, and the one round it), |R|, |E|, and'
            ' gamma_00 + gamma_11, 2 gamma_01 (D = 1, G = c = 1)\n')
    for label in sorted(res, key=lambda L: (L[0], L[1], L[2] or 0, -L[3], -(L[4] or 0), not L[5])):
      out = res[label]
      f.write('\n%s: %.1f s, the rays started %.3g from the body\n' % (_label(label), out['seconds'], out['r0']))
      for i, (name, r, z) in enumerate(farPlaces(label[1]) if label[0] == 'far' else places(label[1])):
        m = out.get('measures')
        line = '  %-40s %s theta %.12f miss %.1e' % (name, 'reached' if out['ok'][i] else 'missed ', out['theta'][i],
                                                     out['miss'][i])
        if m is not None and out['ok'][i]:
          line += ' share %.6e eig %s |R| %.6e |E| %.6e' % (m['share'][i], ' '.join('%+.9e' % v for v in m['eig'][i]),
                                                          m['R'][i], m['E'][i])
        if 'gammas' in out:
          line += ' gamma own %+.6e cross %+.6e' % (out['gammas'][i, 0] + out['gammas'][i, 1], out['gammas'][i, 2])
        f.write(line + '\n')
      if 'checks' in out:
        f.write('  checks (the largest): %s\n' % ', '.join('%s %.1e' % (key, np.nanmax(v))
                                                         for key, v in out['checks'].items()))

  def eig(L):
    return res[L]['measures']['eig']

  def change(A, B):
    """per place, the largest change in R's eigenvalues from run B to run A, over B's |R|"""
    return np.max(np.abs(eig(A) - eig(B)), 1)/res[B]['measures']['R']

  def second(k, eps, L=None):
    """per place, the largest difference between R's eigenvalues over eps and Newton's, over Newton's |R|"""
    N = newton(k, h/2)
    return np.max(np.abs(eig(L or pair(k, eps, h/2))/eps - eig(N)), 1)/res[N]['measures']['R']

  out = ['Two flows at once for two bodies held still, against general relativity\'s exact solution for them (Bach'
         ' and Weyl\'s, with a strut between the bodies). studies/streams_weyl.py; notes/streams-weyl.md.',
         'Body 1 is %g times as heavy as body 0; the bodies are D = 1 apart in Weyl\'s z; G = c = 1. The compactness'
         ' eps is body 0\'s mass over D: %s. Each stream\'s rays are followed back from its body by fourth-order'
         ' Runge-Kutta, each step %g of the distance to the nearer body, and put back on |p| = n after every step.'
         ' They start on the spheroid of harmonic radius %g of their body\'s masses round it (Newton\'s at %g D),'
         ' where W is general relativity\'s to the first order in the other body\'s field, the same all over the'
         ' horizon.'
         ' %.1f minutes on %d processes.' % (RATIO, ', '.join('%g' % e for e in EPS), h, L, NEWTON_LAUNCH, minutes,
                                             WORKERS), '']

  #1. the field law
  out.append('1. The field law (rule L of notes/moving-streams-design.md).')
  law = {(k, eps): fieldLaw(eps, RATIO, k) for k in streams for eps in EPS}
  out.append('  U = U_0 + U_1, exactly. Each U_k is a Schwarzschild rod\'s potential, and U\'s field equation in'
             ' Weyl\'s coordinates is Laplace\'s, which is linear. At the places its Laplacian is at most %.1e of its'
             ' largest second derivative. A still clock\'s rate is e^U = e^U_0 e^U_1, so the logarithms of the rates'
             ' add exactly, as rule L has them, for bodies held still.' % max(v['laplacian'] for v in law.values()))
  out.append('  The space of the still clocks is e^-2U [e^2gamma (drho^2 + dz^2) + rho^2 dphi^2]. Its e^-2U adds as'
             ' the clocks do, and gamma, which is quadratic in U, is each body\'s own part and a cross term. Both are'
             ' of the second order, so to the first order beyond Newton the spaces add. The cross term, in units of'
             ' m_0 m_1 (each body\'s own parts in eps^2):')
  lo, hi = min([e for e in EPS if e >= 1e-4] or EPS), max(EPS)     #below 1e-4, gamma's logarithms round
  for k in streams:
    out.append('    %-40s %26s %26s' % ("body %d's stream's places" % k, 'eps %g: own, cross' % lo,
                                         'eps %g: own, cross' % hi))
    for i, (name, r, z) in enumerate(places(k)):
      a, b = law[(k, lo)], law[(k, hi)]
      m0m1 = lambda e: e*e*RATIO
      out.append('    %-40s %12.4f %12.4f  %12.4f %12.4f' % (name, a['own'][i]/lo**2, a['cross'][i]/m0m1(lo),
                                                           b['own'][i]/hi**2, b['cross'][i]/m0m1(hi)))
  out.append('  On the axis beyond the bodies gamma is 0, and the axis is smooth. On the axis between them it is all'
             ' the cross term, ln((D^2 - (m_0 + m_1)^2)/(D^2 - (m_0 - m_1)^2)): a cone round the axis, which is the'
             ' strut. Its push, (1/4)(e^-gamma - 1), is m_0 m_1/(D^2 - (m_0 + m_1)^2), Newton\'s pull between the'
             ' bodies with D shortened by their masses:')
  for eps in EPS:
    g, push = law[(streams[0], eps)]['strut']
    out.append('    eps %-8g gamma between the bodies %+.6e, the strut\'s push %.6e, over Newton\'s m_0 m_1/D^2 %.8f'
               % (eps, g, push, push/(eps*eps*RATIO)))
  out.append('  So for bodies held still rule L is exact for the clocks, and right for the spaces to the first order'
             ' beyond Newton. The spaces fail to add at the second order, by gamma\'s cross term, which is where the'
             ' strut that holds the bodies apart enters.')
  out.append('')

  #2. checks
  pr = [L for L in res if L[0] == 'pair' and L[5]]
  big = lambda key, Ls: max(np.nanmax(res[L]['checks'][key]) for L in Ls)
  out.append('2. Checks.')
  out.append('  The spacetime is vacuum: at the places reached its Ricci tensor is at most %.1e of its Riemann'
             ' tensor\'s largest part.' % big('Ricci', pr))
  out.append('  gamma\'s closed form: its derivatives are the line integrals\' to %.1e, by differences; 1e-9 off the'
             ' axis between the bodies it is the strut\'s value to %.1e (both at eps %g); on the axis beyond the bodies'
             ' it is at most %.1e.' % (max(law[(k, hi)]['derivatives'] for k in streams),
                                       max(law[(k, hi)]['strut check'] for k in streams), hi,
                                       max(v['beyond'] for v in law.values())))
  out.append("  One body alone: its stream's space is flat, |R|/|E| at most %s." % ', '.join(
    '%.1e at eps %g' % (np.nanmax(res[one(k, eps)]['measures']['share']), eps) for k in streams for eps in EPS))
  out.append('  B u = 0 to %.1e of |B|; B is symmetric to %.1e and W\'s second derivatives to %.1e; E is trace-free'
             ' to %.1e; the stream\'s clocks have u.u = -1 to %.1e.' % (big('B.u', pr), big('B asym', pr),
                                                                       big('W asym', pr), big('tr E', pr),
                                                                       big('u.u', pr)))
  out.append('  The places: %d of %d reached, over every run; the largest miss %.1e rad.'
             % (sum(v['ok'].sum() for v in res.values()), sum(len(v['ok']) for v in res.values()),
                max(np.nanmax(np.abs(v['miss'])) for v in res.values())))
  for k in streams:
    out.append("  Body %d's stream. Halving the step moves R's eigenvalues by at most %.1e of |R| (Newton's), and %s."
               % (k, np.nanmax(change(newton(k), newton(k, h/2))),
                  ', '.join('%.1e at eps %g' % (np.nanmax(change(pair(k, eps), pair(k, eps, h/2))), eps)
                            for eps in EPS)))
    out.append('  Starting the rays at %g of their body\'s masses instead of %g moves them by at most %s.'
               % (L/2, L, ', '.join('%.1e at eps %g' % (np.nanmax(change(pair(k, eps, h, L/2), pair(k, eps))), eps)
                                    for eps in EPS)))
  out.append('')

  #3. each stream's space
  out.append("3. Each stream's space, at the first order beyond Newton.")
  out.append("  |R|/|E|: how much of the tides its clocks feel is left as the curvature of the stream's space. Newton's"
             " is the first order, the curvature of model 2.2's space stretched across the flow, delta + (2 Phi delta"
             " - u u)/c^2, with the stream's own u. R's eigenvalues are in units of eps/D^3: the two in the plane"
             " through the axis, least first, and the one round it.")
  for k in streams:
    N = res[newton(k, h/2)]['measures']
    out.append('    %-40s %8s %s   %s' % ("body %d's stream" % k, 'Newton', ' '.join('%8s' % ('%g' % e) for e in EPS),
                                          "R's eigenvalues, Newton's"))
    for i, (name, r, z) in enumerate(places(k)):
      out.append('    %-40s %8.4f %s   %s' % (name, N['share'][i],
                                              ' '.join('%8.4f' % res[pair(k, eps, h/2)]['measures']['share'][i]
                                                       for eps in EPS),
                                              ' '.join('%+10.4f' % v for v in N['eig'][i])))
  out.append("  Far away, at Newton's first order, |R|/|E| fades as a power of the distance, fitted from 16 to 64 D:")
  for k in streams:
    F, P = res[far(k)]['measures']['share'], farPlaces(k)
    d = np.array([float(n.split(', ')[-1].split(' D')[0]) for n, _, _ in P])
    out.append('    %-40s %s %8s' % ("body %d's stream" % k, ' '.join('%8s' % ('%g D' % v) for v in d[:4]), 'power'))
    for i, line in enumerate(('the axis beyond body %d' % k, 'halfway between', 'across body %d (its own)' % k)):
      sl = slice(4*i, 4*i + 4)
      power = np.polyfit(np.log(d[sl][1:]), np.log(F[sl][1:]), 1)[0]
      out.append('    %-40s %s %8.3f' % (line, ' '.join('%8.4f' % v for v in F[sl]), power))
  out.append('')

  #4. the order
  out.append('4. The order. The largest difference between R\'s eigenvalues over eps and Newton\'s, over Newton\'s |R|,'
             ' divided by eps, and the power of eps that it goes as (1 means R itself differs at eps^2, the second'
             ' order beyond Newton).')
  for k in streams:
    out.append('    %-40s %s %8s' % ("body %d's stream" % k, ' '.join('%8s' % ('%g' % e) for e in EPS), 'power'))
    d = np.array([second(k, eps) for eps in EPS])
    for i, (name, r, z) in enumerate(places(k)):
      good = np.isfinite(d[:, i]) & (d[:, i] > 0)
      power = np.polyfit(np.log(np.array(EPS)[good]), np.log(d[good, i]), 1)[0] if good.sum() > 1 else np.nan
      out.append('    %-40s %s %8.3f' % (name, ' '.join('%8.4f' % (d[j, i]/EPS[j]) for j in range(len(EPS))), power))
  out.append('')

  #5. the cross term left out
  if CROSS:
    out.append("5. A diagnostic: each stream's space with gamma's cross term left out, which is not vacuum (the"
               " projected Ricci tensor is kept in Gauss's equation; the rays start as the exact solution's do)."
               " |R|/|E|, and how far R moves from the exact"
               " solution's, over |R| and eps, against how far the exact solution is from Newton's first order (the"
               " same measure as in 4).")
    for k in streams:
      out.append('    %-40s %s' % ("body %d's stream" % k, '  '.join('%28s' % ('eps %g: share, moved, exact' % e)
                                                                    for e in CROSS)))
      for i, (name, r, z) in enumerate(places(k)):
        cells = []
        for eps in CROSS:
          moved = change(pair(k, eps, cross=False), pair(k, eps))[i]/eps
          exact = second(k, eps, pair(k, eps))[i]/eps
          cells.append('%8.4f %9.4f %9.4f' % (res[pair(k, eps, cross=False)]['measures']['share'][i], moved, exact))
        out.append('    %-40s %s' % (name, '  '.join('%28s' % c for c in cells)))
    out.append('')
  print('\n'.join(out), flush=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(out) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
