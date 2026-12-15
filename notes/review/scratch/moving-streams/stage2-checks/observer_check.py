"""
why the light that ends in the Sun's stream sits 0.6 uas (1 R_J) and 0.35 uas (10 R_J) above the light that ends in
Jupiter's, in both forms. the study measures each ray with its stream's flow at the observer at the ray's own
arrival time, and general relativity's with one velocity, the flow when the reference ray arrives, for both. the rays
arrive 1.5 s (10 R_J) and 1.9 s (1 R_J) after the reference ray, and the flow at a fixed place changes meanwhile.
this measures that change in each stream, and redoes the comparison both consistent ways: one observer for both rays
in the model as in GR, or each ray's own observer in GR as in the model. it reads a run's rays.log.

python3 notes/review/scratch/moving-streams/stage2-checks/observer_check.py logs/streamsTurning/<run>
"""
import os, re, sys, math
sys.path.insert(0, 'studies'); sys.path.insert(0, '.')
import numpy as np
import streams_turning as st
from engine.constants import C

lr = st.lr
LINE = re.compile(r"^(\w+), (.*), (\d+) R_J, step ([\d.]+): v \[([^,]+), ([^\]]+)\], t ([\d.]+), stream (\w+),")
rays = {}
for line in open(os.path.join(sys.argv[1], 'rays.log')):
  m = LINE.match(line)
  if m:
    form, carrier, b, f, vx, vy, t, side = m.groups()
    rays[(form, carrier, int(b), float(f))] = (np.array([float(vx), float(vy)]), float(t),
                                               None if side == 'None' else int(side))
steps = sorted({k[3] for k in rays}, reverse=True)
x = lr.observer()
B = lr.bodies(st.GR_CASE)
forms = sys.argv[2].split(',') if len(sys.argv) > 2 else ['exact', 'flow']
carriers = ["Jupiter's stream all the way", "the Sun's after a line 0.3 AU past Jupiter",
            "the Sun's beyond 0.3 AU of Jupiter"]
for form in forms:
  for carrier in carriers:
    S = st.spacetime(form, carrier, B)
    print('%s, %s:' % (form, carrier))
    rows = {}
    for f in steps:
      vRef, tRef, sRef = rays[(form, carrier, st.REFERENCE, f)]
      gRef, gtRef = rays[('GR', 'None', st.REFERENCE, f)][:2]
      uRef = S.flow(x, tRef, sRef)
      h = S.space(x, tRef, sRef)
      g = np.eye(2) if h is None else np.eye(2) + h
      for b in st.NEAR:
        v, t, s = rays[(form, carrier, b, f)]
        gv = rays[('GR', 'None', b, f)][0]
        u = S.flow(x, t, s)
        n = lambda a: a/np.linalg.norm(a)
        asStudy = lr.signedAngle(vRef - uRef, v - u, g)
        oneObserver = lr.signedAngle(vRef - uRef, v - uRef, g)
        grOne = lr.signedAngle(lr.aberrate(n(gRef), uRef/C), lr.aberrate(n(gv), uRef/C))
        grOwn = lr.signedAngle(lr.aberrate(n(gRef), uRef/C), lr.aberrate(n(gv), u/C))
        d = u - uRef
        across = (d[0]*n(v)[1] - d[1]*n(v)[0])
        rows.setdefault(b, []).append(((asStudy - grOne)*lr.UAS, (oneObserver - grOne)*lr.UAS,
                                       (asStudy - grOwn)*lr.UAS, t - tRef, np.linalg.norm(d), across))
        if f == steps[-1]:
          print('  %2d R_J: arrives %.3f s after the reference; the flow there changes meanwhile by %.2e m/s, '
                '%.2e m/s across the ray (%.3f uas)' % (b, t - tRef, np.linalg.norm(d), across, across/C*lr.UAS))
    for b in st.NEAR:
      ext = [st.extrapolated([r[i] for r in rows[b]]) for i in range(3)]
      print('  %2d R_J off GR, extrapolated: as the study %+.3f; one observer in both %+.3f; each its own in both %+.3f'
            % (b, *ext))
