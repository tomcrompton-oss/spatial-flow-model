"""
the wave picture with three bodies at rest (docs/rabbit-holes/superposition.md, 'Three bodies'). flat space

each body's stream is the family of zero-energy newtonian paths straight out of it, through the pull of all the
bodies (engine/eikonal.py's paths, carried on over the whole of space). each path is followed with its two
neighbours (the linearised equations), which gives the stream's density: rho = M_i / |det[v, dx/dn1, dx/dn2]|, so
that each body takes space in evenly from all round at a rate in proportion to its mass. the path through a given
place is found by Newton's method on the launch direction and the time. nothing here uses the engine

the bodies are in a triangle, at (-0.5, 0), (0.5, 0) and (0.1, 0.8) D. units: lengths in D (200,000 km on the
page), GM in solar masses' GM, so speeds are in sqrt(GM_sun/D)

parts:
  check    one body (q r^2 = -3/16), two equal bodies on the seam 0.3 D out (flow_superposition.py: -0.084), and a
           two-to-one pair where the pull is zero (the two streams' densities equal)
  places   each stream at a few places: its density, its speed against the escape speed, and
           q = lap(sqrt rho)/sqrt rho by fourth-order differences at two spacings and two steps
  saddles  the places in the bodies' plane where the pull is zero, and the three streams' densities there
  tail     body 0's stream behind body 1, with and without body 2: where its paths in the bodies' plane fold (the
           out-of-plane neighbour's height, or the in-plane neighbour's distance, going through zero), and how
           many paths go through places 0.5 D behind body 1, found from a cone of 161 by 161 launch directions

the paths are stepped by fourth-order Runge-Kutta, each step THREE_SHARE (and half of it) of the distance to the
nearest body over the speed, from 1e-4 D out of the body

settings (environment variables, or KEY=value arguments):
  THREE_PARTS   comma-separated parts to run (all)
  THREE_SHARE   the step's share (0.01)
  THREE_MASSES  the three masses, in solar masses (1,0.5,0.25)
  THREE_FOLDER  where the summary goes (logs/threeWaves/threeWaves_<datetime>)
run: python3 studies/three_waves.py     (about ten minutes; writes summary.log)
"""
import math
import os
import sys
from datetime import datetime
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from engine.logger import LOG_DIR

for a in sys.argv[1:]:
  if '=' in a:
    k, v = a.split('=', 1)
    os.environ[k] = v
SHARE = float(os.environ.get('THREE_SHARE', '0.01'))
PARTS = os.environ.get('THREE_PARTS', 'check,places,saddles,tail').split(',')
MASSES = np.array([float(s) for s in os.environ.get('THREE_MASSES', '1,0.5,0.25').split(',')])
R0 = 1e-4
TRIANGLE = np.array([[-0.5, 0.0, 0.0], [0.5, 0.0, 0.0], [0.1, 0.8, 0.0]])


def field(x, P, M):
  d = x[:, None, :] - P[None, :, :]
  r2 = (d*d).sum(-1)
  r = np.sqrt(r2)
  w = M[None, :]/(r2*r)
  g = -(w[:, :, None]*d).sum(1)
  U = (M[None, :]/r).sum(1)
  T = 3*np.einsum('nb,nbi,nbj->nij', w/r2, d, d) - w.sum(1)[:, None, None]*np.eye(3)[None]
  return g, T, U, r


def frames(n):
  z = np.zeros_like(n)
  z[:, 2] = 1.0
  e1 = np.cross(z, n)
  norm = np.linalg.norm(e1, axis=1)
  bad = norm < 1e-9
  e1[bad] = np.array([1.0, 0.0, 0.0])
  norm[bad] = 1.0
  e1 = e1/norm[:, None]
  e2 = np.cross(n, e1)
  return e1, e2


def trace(P, M, body, n, T=None, rmax=None, share=SHARE, hist=False, targets=None, maxsteps=40000):
  n = n/np.linalg.norm(n, axis=1)[:, None]
  N = len(n)
  e1, e2 = frames(n)
  x = P[body] + R0*n
  g, Tt, U, r = field(x, P, M)
  sp = np.sqrt(2*U)
  v = sp[:, None]*n
  E = np.stack([e1, e2], axis=2)
  A = R0*E
  Ad = sp[:, None, None]*E
  S = np.full(N, 2*math.sqrt(2*M[body]*R0))
  t = np.zeros(N)
  centre = P.mean(0)
  dead = np.zeros(N, bool)
  best = bestT = None
  if targets is not None:
    best = np.full((N, len(targets)), np.inf)
    bestT = np.zeros((N, len(targets)))
  H = []

  def f(x, v, A, Ad):
    g, Tt, U, r = field(x, P, M)
    return v, g, (v*v).sum(1), Ad, Tt @ A

  for step in range(maxsteps):
    r = np.linalg.norm(x[:, None, :] - P[None], axis=2)
    rmin = r.min(1)
    speed = np.linalg.norm(v, axis=1)
    dt = share*rmin/speed
    if T is not None:
      dt = np.minimum(dt, T - t)
      done = T - t <= 0
    else:
      done = np.linalg.norm(x - centre, axis=1) > rmax
    dead |= rmin < 1e-6
    active = ~done & ~dead
    if not active.any():
      break
    dt = np.where(active, dt, 0.0)
    h = dt[:, None]
    hh = dt[:, None, None]
    k1 = f(x, v, A, Ad)
    k2 = f(x + h/2*k1[0], v + h/2*k1[1], A + hh/2*k1[3], Ad + hh/2*k1[4])
    k3 = f(x + h/2*k2[0], v + h/2*k2[1], A + hh/2*k2[3], Ad + hh/2*k2[4])
    k4 = f(x + h*k3[0], v + h*k3[1], A + hh*k3[3], Ad + hh*k3[4])
    x = x + h/6*(k1[0] + 2*k2[0] + 2*k3[0] + k4[0])
    v = v + h/6*(k1[1] + 2*k2[1] + 2*k3[1] + k4[1])
    S = S + dt/6*(k1[2] + 2*k2[2] + 2*k3[2] + k4[2])
    A = A + hh/6*(k1[3] + 2*k2[3] + 2*k3[3] + k4[3])
    Ad = Ad + hh/6*(k1[4] + 2*k2[4] + 2*k3[4] + k4[4])
    t = t + dt
    if targets is not None:
      d = np.linalg.norm(x[:, None, :] - targets[None], axis=2)
      better = d < best
      best = np.where(better, d, best)
      bestT = np.where(better, t[:, None], bestT)
    if hist:
      H.append((x.copy(), v.copy(), A.copy(), active.copy()))
  return dict(x=x, v=v, A=A, S=S, t=t, n=n, e1=e1, e2=e2, dead=dead, best=best, bestT=bestT, hist=H)


def solve(P, M, body, targets, n=None, T=None, share=SHARE, iters=40, tol=1e-11):
  """the path of body's stream through each target, from a first guess (the straight path if none is given)"""
  targets = np.atleast_2d(targets).astype(float)
  if n is None:
    d = targets - P[body]
    r = np.linalg.norm(d, axis=1)
    n = d/r[:, None]
    T = math.sqrt(2/(9*M[body]))*r**1.5
  n, T = n.copy(), T.copy()
  for it in range(iters):
    st = trace(P, M, body, n, T=T, share=share)
    R = targets - st['x']
    mat = np.stack([st['A'][:, :, 0], st['A'][:, :, 1], st['v']], axis=2)
    err = np.linalg.norm(R, axis=1)
    if err.max() < tol:
      break
    sol = np.zeros((len(n), 3))
    for i in range(len(n)):
      sol[i] = np.linalg.lstsq(mat[i], R[i], rcond=1e-12)[0]
    size = np.maximum(np.abs(sol[:, :2]).max(1)/0.2, np.abs(sol[:, 2])/(0.3*T))
    s = 1/np.maximum(size, 1.0)
    n = st['n'] + s[:, None]*(sol[:, 0:1]*st['e1'] + sol[:, 1:2]*st['e2'])
    n = n/np.linalg.norm(n, axis=1)[:, None]
    T = np.maximum(T + s*sol[:, 2], 1e-9)
  det = np.linalg.det(mat)
  st.update(err=err, T=T, det=det, rho=M[body]/np.abs(det))
  return st


def qAt(P, M, body, x, h, n=None, T=None, share=SHARE):
  """lap(sqrt rho)/sqrt rho for body's stream at x, by fourth-order differences of spacing h; and rho, S, v"""
  x = np.asarray(x, float)
  c = solve(P, M, body, x[None], n, T, share=share)
  offs = [np.zeros(3)]
  for a in range(3):
    for m in (-2, -1, 1, 2):
      o = np.zeros(3)
      o[a] = m*h
      offs.append(o)
  pts = x[None] + np.array(offs)
  st = solve(P, M, body, pts, np.repeat(c['n'], 13, 0), np.repeat(c['T'], 13), share=share)
  f = np.sqrt(st['rho'])
  lap = 0.0
  for a in range(3):
    m2, m1, p1, p2 = f[1 + 4*a:5 + 4*a]
    lap += (-m2 + 16*m1 - 30*f[0] + 16*p1 - p2)/(12*h*h)
  return lap/f[0], c, st['err'].max()


def saddles(P, M):
  """the places in the bodies' plane where the pull is zero"""
  found = []
  rng = np.random.default_rng(1)
  seeds = [(P[i] + P[j])/2 for i in range(len(P)) for j in range(i)] + [P.mean(0)]
  seeds += [P.mean(0) + rng.normal(0, 0.3, 3)*np.array([1, 1, 0]) for _ in range(40)]
  for x in seeds:
    x = x.copy()
    ok = True
    for it in range(60):
      g, T, U, r = field(x[None], P, M)
      try:
        dx = np.linalg.solve(T[0][:2, :2], -g[0][:2])
      except np.linalg.LinAlgError:
        ok = False
        break
      step = np.linalg.norm(dx)
      if step > 0.05:
        dx *= 0.05/step
      x[:2] += dx
      if step < 1e-13:
        break
    g, T, U, r = field(x[None], P, M)
    if ok and np.linalg.norm(g[0]) < 1e-9 and not any(np.linalg.norm(x - y) < 1e-6 for y, _ in found):
      found.append((x, np.linalg.eigvalsh(T[0][:2, :2])))
  return found


LINES = []


def say(*a):
  LINES.append(' '.join(str(x) for x in a))
  print(*a, flush=True)


def check():
  say('== check: one body, and two equal bodies (the page: q d^2 = -0.1875; -0.084 on the seam 0.3 D out) ==')
  P1, M1 = np.array([[0.0, 0.0, 0.0]]), np.array([1.0])
  x = np.array([0.3, 0.4, 0.0])
  for h in (0.02, 0.01):
    q, c, err = qAt(P1, M1, 0, x, h)
    say(f'one body, r 0.5, h {h}: q r^2 {q*0.25:.6f}  rho r^1.5 sqrt2 {c["rho"][0]*0.5**1.5*math.sqrt(2):.8f}  err {err:.1e}')
  P2, M2 = np.array([[-0.5, 0.0, 0.0], [0.5, 0.0, 0.0]]), np.array([1.0, 1.0])
  x = np.array([0.0, 0.3, 0.0])
  d2 = 0.25 + 0.09
  for share in (SHARE, SHARE/2):
    for h in (0.02, 0.01):
      q, c, err = qAt(P2, M2, 0, x, h, share=share)
      say(f'two bodies, share {share}, h {h}: q d^2 {q*d2:.6f}  rho {c["rho"][0]:.8f}  S {c["S"][0]:.8f}  err {err:.1e}')
  P3, M3 = P2, np.array([1.0, 0.5])
  for x, ev in saddles(P3, M3):
    rho = [solve(P3, M3, i, x[None])['rho'][0] for i in range(2)]
    say(f'two bodies, two to one, pull zero at ({x[0]:.6f}, {x[1]:.6f}): rho {rho[0]:.7f} {rho[1]:.7f}  ratio {rho[0]/rho[1]:.7f}')


def places(P, M):
  say('== places: each stream at a few places, three bodies ==')
  say('bodies', P[:, :2].tolist(), 'masses', M.tolist())
  spots = [('centroid', P.mean(0))]
  for i in range(3):
    j = (i + 1) % 3
    spots.append((f'0.05 D from body {i}, towards body {j}', P[i] + 0.05*(P[j] - P[i])/np.linalg.norm(P[j] - P[i])))
  spots.append(('far out, 3 D above the centroid', P.mean(0) + np.array([0.0, 3.0, 0.0])))
  spots.append(('out of the plane, 0.4 D above the centroid', P.mean(0) + np.array([0.0, 0.0, 0.4])))
  for name, x in spots:
    r = np.linalg.norm(x[None] - P, axis=1)
    d = r.min()
    g, T, U, _ = field(x[None], P, M)
    say(f'{name}  ({x[0]:.3f}, {x[1]:.3f}, {x[2]:.3f})  nearest body {d:.3f}  escape speed {math.sqrt(2*U[0]):.4f}')
    for i in range(3):
      out = []
      for share in (SHARE, SHARE/2):
        for h in (0.02*d, 0.01*d):
          q, c, err = qAt(P, M, i, x, h, share=share)
          out.append((q*d*d, c['rho'][0], c['S'][0], err))
      qs = [o[0] for o in out]
      lam = 2*math.pi*math.sqrt(0.01/abs(qs[-1]))
      speed = np.linalg.norm(c['v'][0])
      say(f'  stream {i}: rho {out[-1][1]:.6f} (coarser step {out[0][1]:.6f})  S {out[-1][2]:.6f}  speed/escape '
          f'{speed/math.sqrt(2*U[0]):.9f}  q d^2 {qs[-1]:+.5f} (others {qs[0]:+.5f} {qs[1]:+.5f} {qs[2]:+.5f})  '
          f'longest wavelength for 1% {lam:.3f} D  err {max(o[3] for o in out):.1e}')


def saddlePart(P, M):
  say('== saddles: where the pull is zero, and the streams\' densities there ==')
  for x, ev in saddles(P, M):
    kind = 'saddle' if ev[0]*ev[1] < 0 else ('least depth' if ev[0] > 0 else 'greatest depth')
    say(f'pull zero at ({x[0]:.6f}, {x[1]:.6f}): {kind}; distances to bodies {np.linalg.norm(x[None]-P, axis=1).round(4).tolist()}')
    for share in (SHARE, SHARE/2):
      rho, S = [], []
      for i in range(3):
        c = solve(P, M, i, x[None], share=share)
        rho.append(c['rho'][0])
        S.append(c['S'][0])
      say(f'  share {share}: rho {["%.7f" % r for r in rho]}  S {["%.6f" % s for s in S]}  '
          f'rho ratios 0/1 {rho[0]/rho[1]:.6f}  0/2 {rho[0]/rho[2]:.6f}  1/2 {rho[1]/rho[2]:.6f}')


def tailPart(P, M, body=0, other=1):
  say(f'== tail: stream {body} behind body {other} ==')
  axis = (P[other] - P[body])/np.linalg.norm(P[other] - P[body])
  perp = np.array([-axis[1], axis[0], 0.0])
  for label, PP, MM in (('two bodies only', P[[body, other]], M[[body, other]]), ('three bodies', P, M)):
    b = 0 if label.startswith('two') else body
    o = 1 if label.startswith('two') else other
    for share in (SHARE, SHARE/2):
      N = 4001
      ang = np.linspace(-0.6, 0.6, N)
      n = np.cos(ang)[:, None]*axis[None] + np.sin(ang)[:, None]*perp[None]
      st = trace(PP, MM, b, n, rmax=3.0, share=share, hist=True)
      # along each in-plane path: w = the out-of-plane neighbour's height (A[2, 1]); din = in-plane neighbour's
      # distance across the path. zeros of either are where the stream folds
      X = np.array([h[0] for h in st['hist']])
      V = np.array([h[1] for h in st['hist']])
      AA = np.array([h[2] for h in st['hist']])
      w = AA[:, :, 2, 1]
      din = V[:, :, 0]*AA[:, :, 1, 0] - V[:, :, 1]*AA[:, :, 0, 0]
      for name, arr in (('out-of-plane focus (w = 0)', w), ('in-plane fold', din)):
        rows = []
        for k in range(N):
          a = arr[:, k]
          idx = np.nonzero(a[:-1]*a[1:] < 0)[0]
          if len(idx):
            i0 = idx[0]
            fr = a[i0]/(a[i0] - a[i0 + 1])
            p = X[i0, k] + fr*(X[i0 + 1, k] - X[i0, k])
            rel = p - PP[o]
            rows.append((ang[k], rel @ axis, rel @ perp))
        say(f'{label}, share {share}: {name}: {len(rows)} of {N} paths')
        if rows:
          rows = np.array(rows)
          for side, sel in (('paths launched to the left of the body (angle > 0)', rows[:, 0] > 0),
                            ('paths launched to the right (angle < 0)', rows[:, 0] < 0)):
            r = rows[sel]
            if not len(r):
              continue
            line = []
            for behind in (0.1, 0.2, 0.3, 0.5, 1.0, 2.0):
              order = np.argsort(r[:, 1])
              if r[order[0], 1] < behind < r[order[-1], 1]:
                line.append(f'{behind}: {np.interp(behind, r[order, 1], r[order, 2]):+.5f}')
            say(f'    {side}: distance behind body {o} : offset across the line (D)   ' + '   '.join(line))
            say(f'      launch angles {r[:, 0].min():+.4f} to {r[:, 0].max():+.4f}, behind from {r[:, 1].min():.4f} to {r[:, 1].max():.4f}')

  # how many paths of the stream reach a place behind the other body: a cone of launch directions round the line
  say('-- paths of the stream through places 0.5 D behind the other body --')
  K = 161
  half = 0.5
  a = np.linspace(-half, half, K)
  aa, bb = np.meshgrid(a, a, indexing='ij')
  zhat = np.array([0.0, 0.0, 1.0])
  n = axis[None] + np.tan(aa).reshape(-1, 1)*perp[None] + np.tan(bb).reshape(-1, 1)*zhat[None]
  base = P[other] + 0.5*axis
  offsets = (0.0, 0.002, 0.005, 0.01, 0.02, 0.05, -0.005, -0.02)
  for label, PP, MM, b in (('two bodies only', P[[body, other]], M[[body, other]], 0), ('three bodies', P, M, body)):
    targets = np.array([base + off*perp for off in offsets])
    st = trace(PP, MM, b, n, rmax=1.6, share=2*SHARE, targets=targets)
    for ti, off in enumerate(offsets):
      best = st['best'][:, ti].reshape(K, K)
      seeds = []
      for i in range(1, K - 1):
        for j in range(1, K - 1):
          c = best[i, j]
          if c < 0.03 and c <= best[i-1:i+2, j-1:j+2].min():
            seeds.append(i*K + j)
      if not seeds:
        say(f'{label}, offset {off:+}: no seeds')
        continue
      sol = solve(PP, MM, b, np.repeat(targets[ti][None], len(seeds), 0), st['n'][seeds], st['bestT'][seeds, ti])
      got = []
      for k in range(len(seeds)):
        if sol['err'][k] < 1e-8 and not any(np.linalg.norm(sol['n'][k] - g[0]) < 1e-5 for g in got):
          got.append((sol['n'][k], sol['rho'][k], sol['S'][k], sol['det'][k]))
      got.sort(key=lambda g: -g[1])
      say(f'{label}, offset across the line {off:+}: {len(got)} paths (from {len(seeds)} seeds)')
      for g in got:
        say(f'    launch (along, across, up) ({g[0] @ axis:.5f}, {g[0] @ perp:+.5f}, {g[0][2]:+.5f})  rho {g[1]:.5f}  S {g[2]:.6f}  sign {int(np.sign(g[3])):+d}')


if __name__ == '__main__':
  say('share', SHARE, 'masses', MASSES.tolist(), 'parts', PARTS)
  if 'check' in PARTS:
    check()
  if 'places' in PARTS:
    places(TRIANGLE, MASSES)
  if 'saddles' in PARTS:
    saddlePart(TRIANGLE, MASSES)
  if 'tail' in PARTS:
    tailPart(TRIANGLE, MASSES)
  folder = os.environ.get('THREE_FOLDER') or os.path.join(LOG_DIR, 'threeWaves', 'threeWaves_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(LINES) + '\n')
  print('written to', folder)
