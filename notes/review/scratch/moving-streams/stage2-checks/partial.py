"""stage 2: the angles from a streams_turning.py run's rays.log so far, for every carrier and step whose near and
reference rays are both done. run: python3 partial.py <the run's folder>"""
import sys, re
sys.path.insert(0, '/Users/tom/code/.claude/worktrees/stoic-thompson-075cf5/studies')
import numpy as np
import streams_turning as st
LINE = re.compile(r'^(\w+), (.*), (\d+) R_J, step ([\d.e-]+): v \[([^\]]*)\], t ([\d.e+-]+), stream (\S+), '
                  r'misses by (\S+) m, streams \[([^\]]*)\], (\d+) tries$')
rays = {}
for line in open(sys.argv[1] + '/rays.log'):
  m = LINE.match(line.strip())
  form, carrier, b, f, v, t, side, miss, streams, tries = m.groups()
  side = None if side == 'None' else int(side)
  rays[(form, None if carrier == 'None' else carrier, int(b), float(f))] = (np.array([float(a.strip().replace('np.float64(', '').rstrip(')')) for a in v.split(',')]), float(t), side, float(miss), streams)
B = st.lr.bodies(st.GR_CASE)
done = sorted({k[:2] + (k[3],) for k in rays if k[0] != 'GR'})
found = {}
for form, carrier, f in done:
  have = [b for b in st.NEAR if (form, carrier, b, f) in rays and (form, carrier, st.REFERENCE, f) in rays and ('GR', None, b, f) in rays]
  if not have:
    continue
  S = st.spacetime(form, carrier, B)
  vRef, tRef, sideRef = rays[(form, carrier, st.REFERENCE, f)][:3]
  x = st.lr.observer()
  u = S.flow(x, tRef, sideRef)
  h = S.space(x, tRef, sideRef)
  g = np.eye(2) if h is None else np.eye(2) + h
  for b in have:
    v, t, side = rays[(form, carrier, b, f)][:3]
    model = st.lr.signedAngle(vRef - u, v - S.flow(x, t, side), g)
    gv, gRef = rays[('GR', None, b, f)][0], rays[('GR', None, st.REFERENCE, f)][0]
    beta = u/st.C
    grA = st.lr.signedAngle(st.lr.aberrate(gRef/np.linalg.norm(gRef), beta), st.lr.aberrate(gv/np.linalg.norm(gv), beta))
    off = (model - grA)*st.lr.UAS
    found.setdefault((form, carrier, b), {})[f] = off
    print('%-6s %-62s step %g, %2d R_J: %+.3f uas off GR' % (form, carrier, f, b, off))
print()
for (form, carrier, b), byStep in sorted(found.items()):
  steps = sorted(byStep, reverse=True)
  if len(steps) >= 2:
    a, c = byStep[steps[-2]], byStep[steps[-1]]
    print('%-6s %-62s %2d R_J: %+.3f uas extrapolated from %g and %g%s' % (form, carrier, b, (4*c - a)/3, steps[-2], steps[-1],
          ', %+.3f from %g and %g' % ((4*byStep[steps[-2]] - byStep[steps[-3]])/3, steps[-3], steps[-2]) if len(steps) >= 3 else ''))
