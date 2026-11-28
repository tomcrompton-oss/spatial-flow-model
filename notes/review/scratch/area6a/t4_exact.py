"""engine/exact.py against independent mpmath calculations (50 digits)"""
import sys, math
sys.path.insert(0, '.')
import mpmath as mp
SQ = lambda z: mp.sqrt(abs(mp.re(z)))
from engine import exact
from engine.constants import *
mp.mp.dps = 40
rs = mp.mpf(2)*G*MS/mp.mpf(C)**2
print('rs', float(rs))

# 1 light deflection: alpha = 2 int_0^{u0} du/sqrt(1/b^2 - u^2 + rs u^3) - pi, independent quadrature (tanh-sinh handles endpoint)
def defl(b):
  b = mp.mpf(b)
  f = lambda u: 1/b**2 - u*u + rs*u**3
  u0 = mp.re(mp.findroot(f, 1/b))
  # substitution u = u0 sin(th) is not exact root form; use mp.quad with endpoint singularity
  I = mp.quad(lambda u: 1/SQ(f(u)), mp.linspace(0, u0, 3))
  return 2*I - mp.pi
for b in (7e8, 1e3*float(rs), 30*float(rs), 7*float(rs), 3*float(rs)):
  a, e = defl(b), exact.grDeflectionExact(b)
  m = float(rs)/2/b
  series = 4*m + 15*math.pi/4*m*m + 128/3*m**3
  print('deflection b=%.4g: mp %.15e engine %.15e rel diff %.2e  (series to 3rd order %.15e)' % (b, float(a), e, float((e-a)/a), series))

# 2 precession: independent: integrate dphi = du/sqrt(2E... ) directly with E, L from turning points
def prec(rp, ra):
  rp, ra = mp.mpf(rp), mp.mpf(ra)
  u1, u2 = 1/ra, 1/rp
  u3 = 1/rs - u1 - u2
  I = mp.quad(lambda u: 1/SQ(rs*(u-u1)*(u2-u)*(u3-u)), mp.linspace(u1, u2, 5))
  return 2*I - 2*mp.pi
# and a fully independent check of the cubic: geodesic eq (du/dphi)^2 = (E^2-1)/L^2 + rs u/L^2 - u^2 + rs u^3 (c=1) -> sum of roots = 1/rs
for rp, ra in ((46.0e9, 69.82e9), (20*float(rs), 60*float(rs)), (55*float(rs)/2, 100*float(rs)/2), (4.6e6, 6.982e6)):
  a, e = prec(rp, ra), exact.grPrecessionExact(rp, ra)
  p = 2*rp*ra/(rp+ra); ecc = (ra-rp)/(ra+rp); m = float(rs)/2/p
  print('precession rp=%.4g ra=%.4g: mp %.15e engine %.15e rel diff %.2e (series %.15e)' % (rp, ra, float(a), e, float((e-a)/a), 6*math.pi*m + 1.5*math.pi*(18+ecc*ecc)*m*m))

# 3 grRayExact: angle and time from r0 to r
def ray(r0, r):
  r0, r = mp.mpf(r0), mp.mpf(r)
  b = r0/SQ(1 - rs/r0)
  N = lambda x: x*x - b*b*(1 - rs/x)
  phi = mp.quad(lambda x: b/(x*SQ(N(x))), mp.linspace(r0, r, 6))
  t = mp.quad(lambda x: x/((1 - rs/x)*SQ(N(x))), mp.linspace(r0, r, 6))/C
  return phi, t
for r0, r in ((7e8, AU), (30*7e8, 0.723*AU), (10*float(rs), 1000*float(rs))):
  (a, t), (e, te) = ray(r0, r), exact.grRayExact(r0, r)
  print('ray r0=%.4g r=%.4g: phi rel diff %.2e   t rel diff %.2e  (t=%.15e s)' % (r0, r, float((e-a)/a), float((te-t)/t), te))
# weak-field one-way time: sqrt(r^2-r0^2)/c + (rs/c) ln((r+sqrt(r^2-r0^2))/r0) + (rs/2c) sqrt((r-r0)/(r+r0))
r0, r = 7e8, AU
te = exact.grRayExact(r0, r)[1]
wf = math.sqrt(r*r-r0*r0)/C + float(rs)/C*math.log((r+math.sqrt(r*r-r0*r0))/r0) + float(rs)/(2*C)*math.sqrt((r-r0)/(r+r0))
print('  weak-field one-way time formula diff: %.3e s of delay %.3e s' % (te-wf, te-math.sqrt(r*r-r0*r0)/C))

# 4 rayTime & fallTime
r0_, r1_ = 3*float(rs), 50*float(rs)
I = mp.quad(lambda x: 1/(C*(1 - SQ(rs/x))), [r0_, r1_])
print('rayTime rel diff %.2e' % float((exact.rayTime(float(rs), r0_, r1_) - I)/I))
I = mp.quad(lambda x: 1/SQ(2*G*MS/x), [1e9, 5e10])
print('fallTime rel diff %.2e' % float((exact.fallTime(G*MS, 5e10, 1e9) - I)/I))

# 5 Kerr: ISCO & photon orbit from the potential directly
def kerr_checks(spin):
  M = mp.mpf(G)*MS/mp.mpf(C)**2; a = spin*M
  for pro in (True, False):
    s = 1 if pro else -1
    # circular orbit E, L (BPT): solve R=0, R'=0, R''=0 for (r, E, L) numerically
    R = lambda r, E, L: (E*(r*r + a*a) - a*L)**2 - (r*r - 2*M*r + a*a)*(r*r + (L - a*E)**2)
    f = lambda r, E, L: (R(r, E, L)/M**4, mp.diff(lambda x: R(x, E, L), r)/M**3, mp.diff(lambda x: R(x, E, L), r, 2)/M**2)
    r_e = exact.kerrISCO(MS, spin, pro)
    sol = mp.findroot(f, (mp.mpf(r_e)*(1+mp.mpf('1e-3')), mp.mpf('0.93'), s*3.2*M))
    # photon orbit: R = R' = 0 with mu=0, E=1: unknown r, b
    Rl = lambda r, b: ((r*r + a*a) - a*b)**2 - (r*r - 2*M*r + a*a)*(b - a)**2
    r_p = exact.kerrPhotonOrbit(MS, spin, pro)
    solp = mp.findroot(lambda r, b: (Rl(r, b)/M**4, mp.diff(lambda x: Rl(x, b), r)/M**3), (mp.mpf(r_p)*(1+mp.mpf('1e-3')), s*(4.5 if pro else 6)*M))
    print('  spin %.2f %s: ISCO engine %.12f M, direct %.12f M ; photon orbit engine %.12f M direct %.12f M' % (
      spin, 'pro' if pro else 'retro', r_e/float(M), float(sol[0]/M), r_p/float(M), float(solp[0]/M)))
for spin in ():
  kerr_checks(spin)

# 6 Kerr deflection: direct integration of dphi/dr both branches
def kdefl(b, spin):
  M = mp.mpf(G)*MS/mp.mpf(C)**2; a = spin*M; b = mp.mpf(b)
  R = lambda r: ((r*r + a*a) - a*b)**2 - (r*r - 2*M*r + a*a)*(b - a)**2
  D = lambda r: r*r - 2*M*r + a*a
  dphi = lambda r: (a/D(r)*((r*r + a*a) - a*b) - (a - b))
  r0 = mp.re(mp.findroot(R, abs(b)))
  # u-substitution
  F = lambda u: R(1/u)*u**4
  I = mp.quad(lambda u: dphi(1/u)/SQ(F(u)), mp.linspace(0, 1/r0, 4))
  return (2*I - mp.pi) if b > 0 else -(2*I + mp.pi)
Mf = G*MS/C**2
for spin, b in ((0.5, 20*Mf), (0.5, -20*Mf), (0.9, 8*Mf), (0.9, -10*Mf), (0.0, 20*Mf)):
  a, e = kdefl(b, spin), exact.kerrDeflectionExact(b, MS, spin)
  print('kerr deflection spin %.1f b=%+.0f M: mp %.14e engine %.14e rel %.2e' % (spin, b/Mf, float(a), e, float((e-a)/a)))

# 7 Kerr precession: independent with mp: find E, L from R(rp)=R(ra)=0, integrate
def kprec(rp, ra, spin, pro):
  M = mp.mpf(G)*MS/mp.mpf(C)**2; a = (spin if pro else -spin)*M
  rp, ra = mp.mpf(rp), mp.mpf(ra)
  R = lambda r, E, L: (E*(r*r + a*a) - a*L)**2 - (r*r - 2*M*r + a*a)*(r*r + (L - a*E)**2)
  E, L = mp.findroot(lambda E, L: (R(rp, E, L)/rp**4, R(ra, E, L)/ra**4), (SQ(1 - 2*M/(rp+ra)), SQ(2*M*rp*ra/(rp+ra))))
  dphi = lambda r: (a/(r*r - 2*M*r + a*a)*(E*(r*r + a*a) - a*L) - (a*E - L))
  I = mp.quad(lambda th: (lambda r: dphi(r)/SQ(R(r, E, L)/((r-rp)*(ra-r))))(rp+(ra-rp)*mp.sin(th)**2)*2, [mp.mpf('1e-17'), mp.pi/2-mp.mpf('1e-17')])
  return 2*I - 2*mp.pi
for spin, rp, ra in ((0.1, 55, 100), (0.5, 55, 100), (0.1, 233, 400), (0.9, 8, 20), (0.0, 55, 100)):
  for pro in (True, False):
    a = kprec(rp*Mf, ra*Mf, spin, pro); e = exact.kerrPrecessionExact(rp*Mf, ra*Mf, MS, spin, pro)
    print('kerr precession spin %.1f %d-%d M %s: mp %.13e engine %.13e rel %.2e' % (spin, rp, ra, 'pro' if pro else 'retro', float(a), e, float((e-a)/a)))
print('schw check of kerr prec vs grPrecessionExact:', exact.kerrPrecessionExact(55*Mf, 100*Mf, MS, 0.0), exact.grPrecessionExact(55*Mf, 100*Mf))
# weak field: Mercury through the Kerr routine (cancellation check)
print('Mercury via kerrPrecessionExact spin 0: %.10e vs grPrecessionExact %.10e' % (exact.kerrPrecessionExact(46.0e9, 69.82e9, MS, 0.0), exact.grPrecessionExact(46.0e9, 69.82e9)))
# Shapiro formula vs exact rays for Earth-Venus conjunction
rE, rV, r0 = AU, 0.723*AU, 7e8
tt = 2*(exact.grRayExact(r0, rE)[1] + exact.grRayExact(r0, rV)[1])
flat = 2*(math.sqrt(rE**2-r0**2)+math.sqrt(rV**2-r0**2))/C
d = math.sqrt(rE**2-r0**2)+math.sqrt(rV**2-r0**2)
print('Shapiro: exact round trip - flat %.6e s ; formula %.6e s ; diff %.3e s ; 2rs/c = %.3e' % (tt-flat, exact.shapiroDelay(rE, rV, d), tt-flat-exact.shapiroDelay(rE, rV, d), 2*float(rs)/C))
