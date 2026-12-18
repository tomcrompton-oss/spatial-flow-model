"""on the ellipse, for masses 1 and 0.1: S_0 - S_1 at the darkest place, where the two densities are equal, against
its value for the bodies held still the same distance apart, and how much of the difference is the term each stream
gains from its own body's motion along the line between the bodies, -V_k.(x - X_k)

  python3 notes/review/scratch/moving-streams/stage4-waves/darkest_place.py <summary.log> [S_0 - S_1 held still D apart]

the value held still D apart is read from the summary's check, if it has one, or else given, or else the check's
3.150966e14 m^2/s from logs/streamsWaves/streamsWaves_2026-12-15_23-07-59. held still, S_0 - S_1 there grows as the
square root of the distance apart. the bodies' places and velocities are Kepler's: periastron at t = 0, eccentricity
0.5, semi-major axis D, body 0 at -m_1/M of the separation from the centre of mass and body 1 at +m_0/M"""
import sys, re, math

text = open(sys.argv[1]).read()
found = re.search(r'masses 1 and 0.1, at places.*?there S_0 - S_1 = ([-+0-9.e]+)', text, re.S)
still = float(found.group(1)) if found else float(sys.argv[2]) if len(sys.argv) > 2 else 3.150966e14
part = text[text.index('the bodies on ellipses'):]
part = part[part.index('masses 1 and 0.1, the orbit'):]
part = part[part.index('t (orbit)'):]
G, MS, D, e, mu = 6.674e-11, 1.989e30, 2e8, 0.5, 0.1/1.1
n = math.sqrt(G*MS*1.1/D**3)
print('S_0 - S_1 held still D apart: %.6e m^2/s' % still)
print('  t (orbit)  apart (D)  S_0 - S_1 there  held still     less          of it      motion term   its share')
for line in part.split('\n')[1:]:
  f = line.split()
  if len(f) < 8 or not re.match(r'^[0-9.]+$', f[0]):
    break
  t, dS, eq = float(f[0]), float(f[5]), float(f[3])
  E = 2*math.pi*t
  for _ in range(50):
    E -= (E - e*math.sin(E) - 2*math.pi*t)/(1 - e*math.cos(E))
  s = 1 - e*math.cos(E)                                  #the distance apart, in D
  sdot = e*math.sin(E)*n/s*D                             #how fast it grows, m/s
  held = still*math.sqrt(s)
  less = dS - held
  #-V_0.(x - X_0) + V_1.(x - X_1) along the line, with V_0 = -mu sdot, X_0 = -mu s D, V_1 = (1 - mu) sdot, X_1 = (1 - mu) s D
  motion = sdot*(eq - (1 - 2*mu)*s)*D
  share = motion/less if abs(less) > 1e-3*held else float('nan')
  print('  %.4f     %.4f     %.6e     %.6e  %+.3e  %+6.2f%%  %+.3e    %.3f' % (t, s, dS, held, less, 100*less/held,
                                                                             motion, share))
