"""stage 2: the Sun's stream fitted in two boxes round the light (streams_turning.py StripAction). where in the boxes
its paths reach, how well the fit keeps Bernoulli's equation along the three rays (straight lines from the emitters to
the observer, at harmonic time 0), and how far it is from the table's flow there"""
import math, os, sys
sys.path.insert(0, os.path.join(os.getcwd(), 'studies'))
sys.path.insert(0, os.getcwd())
os.environ['STREAMS_FLOWS'] = 'strips'
import numpy as np
import streams_turning as st
from engine.constants import AU, C
from engine.flow import turn

bodies = st.lr.bodies(st.GR_CASE)
calc = st.turningCalc(bodies)
field = calc.rayField()
sa = st.StripAction.of(field)
om = field.omega
jx, jy = field.pos[1]
print('the fit: degrees', sa.degrees)
for b, (n, dS, dg, e) in enumerate(sa.checks):
  print('  box %d: %d samples; on others S to %.2g m^2/s, gradient to %.2g m/s, Bernoulli to %.2g c^2' % (b, n, dS, dg, e))

#where the paths reach in each box: rebuild the sample cloud cheaply by asking which grid points the fit covers is not
#possible (the fit covers the whole box), so count the paths' samples per cell instead, from a second build that keeps them
class Keep(st.StripAction):
  pass
import types
kept = []
orig = np.concatenate
def grab(seq, axis=0, **kw):
  out = orig(seq, axis=axis, **kw)
  if axis == 1 and out.ndim == 2 and out.shape[0] == 4:
    kept.append(out)
  return out
st.np.concatenate = grab
Keep(field)
st.np.concatenate = orig
for b, ((x0, x1), (y0, y1)) in enumerate(st.BOXES):
  X, Y = (kept[b][0] - jx)/AU, (kept[b][1] - jy)/AU
  H, xe, ye = np.histogram2d(X, Y, bins=[int(round((x1 - x0)/0.005)), int(round((y1 - y0)/0.01))], range=[[x0, x1], [y0, y1]])
  empty = np.argwhere(H == 0)
  print('box %d: %d of %d cells (0.005 by 0.01 AU) have no samples' % (b, len(empty), H.size))
  for i, j in empty[:12]:
    print('   x %.3f to %.3f, y %.2f to %.2f AU from Jupiter' % (xe[i], xe[i + 1], ye[j], ye[j + 1]))

#along the rays
print('along the rays (straight, at t = 0), in the boxes:')
for bRJ in (1, 10, 100):
  e0, o = st.lr.emitter(bRJ*st.RJ), st.lr.observer()
  worst, apart = {}, {}
  for s in np.linspace(0, 1, 4001):
    x = e0 + s*(o - e0)
    y = turn(x, 0.0)
    got = sa.at(y)
    if got is None:
      continue
    g = got[1]
    n2 = field.accel(np.array([y[0]]), np.array([y[1]]))[2][0]
    e = abs(((g[0] - om*y[1])**2 + (g[1] + om*y[0])**2 - n2)/2)/C**2
    d = math.hypot(y[0] - jx, y[1] - jy)/AU
    band = 'before' if y[1] < jy else 'after'
    key = (band, '0.08-0.1' if d < 0.1 else '0.1-0.2' if d < 0.2 else '0.2-0.4' if d < 0.4 else '0.4+')
    worst[key] = max(worst.get(key, 0.0), e)
    u = calc.flow(x, 0, 0)          #the engine's flow for the Sun's stream (the table's)
    apart[key] = max(apart.get(key, 0.0), float(np.linalg.norm(-g - u)))
  for key in sorted(worst):
    print('  %3d R_J, %s Jupiter, %s AU from it: Bernoulli to %.1e c^2; the table\'s flow %.3g m/s away'
          % (bRJ, key[0], key[1], worst[key], apart[key]))
