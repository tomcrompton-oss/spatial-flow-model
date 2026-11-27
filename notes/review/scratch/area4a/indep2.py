# independent checks of standard numbers (mpmath only; nothing imported from the repo)
from mpmath import mp, mpf, quad, sqrt, pi, log, findroot
mp.dps = 40
c = mpf(299792458); G = mpf('6.6743e-11'); MS = mpf('1.989e30'); AU = mpf('1.495979e11')
GMrepo = G*MS; GMiau = mpf('1.32712440018e20')
asec = pi/(180*3600)
print('rs repo', 2*GMrepo/c**2, 'rs IAU', 2*GMiau/c**2)
# bending at the limb
for GM, b, nm in ((GMiau, mpf('6.957e8'), 'IAU GM, R=6.957e8'), (GMrepo, mpf('7e8'), 'repo GM, b=7e8')):
  print('4GM/c2b', nm, 4*GM/(c**2*b)/asec, 'arcsec')
def deflect(b, rs):
  u0 = findroot(lambda u: 1/b**2 - u*u + rs*u**3, 1/b)
  g = lambda u: (u + u0) - rs*(u*u + u*u0 + u0*u0)
  return 2*quad(lambda s: 2*sqrt(u0)/sqrt(g(u0*(1 - s*s))), [0, 1]) - pi
rs = 2*GMrepo/c**2
uoverc = sqrt(2*GMrepo/sqrt((10*AU)**2 + mpf('7e8')**2))/c
bgr = mpf('7e8')/(1 + uoverc*(10*AU)/sqrt((10*AU)**2 + mpf('7e8')**2))
print('exact deflection at b/(1+u/c):', deflect(bgr, rs), ' (page 8.4407891e-6); u/c', uoverc)
print('7 rs: exact', deflect(7*rs/(1+uoverc), rs), 'weak/exact at 7rs', (2/mpf(7))/deflect(7*rs, rs))
# precession
def prec(rp, ra, rs):
  u1, u2 = 1/ra, 1/rp; u3 = 1/rs - u1 - u2
  return 4*quad(lambda th: 1/sqrt(rs*(u3 - (u1 + (u2 - u1)*mp.sin(th)**2))), [0, pi/2]) - 2*pi
# Mercury, accepted elements
a = mpf('5.790905e10'); e = mpf('0.205630'); T = mpf('87.9691')
lead = 6*pi*GMiau/(c**2*a*(1 - e*e))
print('Mercury leading, IAU: rad/orbit', lead, 'arcsec/century', lead*(36525/T)/asec)
print('Mercury exact, IAU elements:', prec(a*(1-e), a*(1+e), 2*GMiau/c**2)*(36525/T)/asec)
rp, ra = mpf('4.598955e10'), mpf('6.982e10')
pe = prec(rp, ra, rs); print('repo orbit exact rad/orbit', pe, 'arcsec/century at 87.9463 d', pe*(36525/mpf('87.9463'))/asec)
print('43 arcsec: rad/century', 43*asec, 'per day', 43*asec/36525, 'per orbit', 43*asec/36525*T)
for k in (mpf(1e4), mpf(1e5), mpf(3e5)):
  ex = prec(rp/k, ra/k, rs); aa = (rp+ra)/2/k; ee = (ra-rp)/(ra+rp)
  ld = 3*pi*rs/(aa*(1-ee*ee))
  print('scaled', k, 'a/rs', aa/rs, 'exact', ex, 'leading/exact-1', ld/ex-1)
print('20-60 rs orbit: exact deg/orbit', prec(20*rs, 60*rs, rs)*180/pi)
# Shapiro: exact round trip delay, closest approach r0 = 1 Rsun (7e8), ends at rE = AU, rV = 0.723 AU? (repo RV = 1.08e11)
def ray(r0, r, rs):
  b = r0/sqrt(1 - rs/r0)
  h = lambda R: (R + r0) - r0*rs/(R*(1 - rs/r0))
  X = sqrt(r - r0)
  pts = [0, X/1000, X/100, X/10, X]
  phi = quad(lambda x: 2*b/((r0 + x*x)*sqrt(h(r0 + x*x))), pts)
  t = quad(lambda x: 2*(r0 + x*x)/((1 - rs/(r0 + x*x))*sqrt(h(r0 + x*x))), pts)/c
  return phi, t
for n, RV in ((1, (mpf('0.723')*AU)), (30, (mpf('0.723')*AU))):
  r0 = n*mpf('7e8')
  p1, t1 = ray(r0, AU, rs); p2, t2 = ray(r0, RV, rs)
  ang = p1 + p2
  dist = sqrt(AU**2 + RV**2 - 2*AU*RV*mp.cos(ang))
  delay = 2*(t1 + t2) - 2*dist/c
  shap = 4*GMrepo/c**3*log((AU + RV + dist)/(AU + RV - dist))
  print('Shapiro r0 =', n, 'Rsun: exact delay us', delay*1e6, 'formula us', shap*1e6, 'one way s', t1 + t2)
def off(r): 
  x = sqrt(r/rs); return rs/c*(2*x + log((x - 1)/(x + 1)))
print('GP - S offsets: Earth', off(AU), 'Venus', off((mpf('0.723')*AU)), 'diff', off(AU) - off((mpf('0.723')*AU)), '2rs/c us', 2*rs/c*1e6)
# clocks
GME = G*mpf('5.972e24'); RE = mpf(6371000)
print('Earth surface u', sqrt(2*GME/RE), 'loss us/day', GME/(RE*c**2)*86400*1e6, 'sun rs km', rs/1000)
M = 4e6*MS; rsb = 2*G*M/c**2; print('SgrA rs', rsb, 'rs/c', rsb/c, 'in Rsun', rsb/mpf('6.957e8'), 'horizon tau', mpf(2)/3*rsb/c*(mpf(20)**1.5 - 1), 'centre', mpf(2)/3*rsb/c)
