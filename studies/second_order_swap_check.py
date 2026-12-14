"""
step F4a's one argued step, checked by quadrature (notes/second-order-flow-design.md): each body's X^TT

studies/second_order_clock_bodies.py splits X^TT between the bodies by integrating by parts, which gives
  m1 X^TT(y1) = m2 X^TT(y2) = 2 pi G Q(S, Cx)
and, since it is linear in the source S = A1 + A2 + Cx, piece by piece (v_a across the line of the bodies):
  X_A1(y1) = 2 pi alpha m1 m2 v1^2,   X_A2(y1) = 2 pi alpha m2^2 v2^2,   X_Cx(y1) = 2 pi c0 m1 m2^2   (G = r12 = 1)
and body 2's with 1 <-> 2. here each is computed directly,
  X(y_a) = -(1/4 pi) integral W^TT_ij(x) d_i d_j V(x)/|x - y_a| d^3x,   V = U1 + U2,
by quadrature (engine/second_order.py's integrateSpace: rings about each body, symmetric through it, so the parts odd
about it cancel). the risk the check is for is at the bodies, where a body's own field meets the potentials' second
derivatives, so it is computed with no use of the integration by parts:
  velocity  W^TT of A_a is closed: 4 pi m_a K(x - y_a) : v_a v_a. a body's own field against its own potential is a
            pure power of the distance from it (scale free), whose finite part is 0; that term is subtracted exactly,
            by replacing 1/|x - y_a| with 1/|x - y_a| - 1/|y_b - y_a| in it (the subtracted piece, over all space, is
            scale free too, so its finite part is also 0)
  cross     W^TT of Cx at each point by quadrature (engine/second_order.py's crossField), in parallel: a nested
            integral, slow. its own small ball scales with the distance to the nearer body
settings, from the environment: CASES (velocity,cross; default both), OUTER (the outer quadrature's nr, nt, nphi;
default 16,12,24 for velocity's coarse run), INNER (crossField's; default 16,16,32), WORKERS (8)

masses X1 = 0.2 and 0.8 at a unit separation on the x axis about their centre, on the circle (Omega = 1).
writes logs/modelChecks/secondOrderSwapCheck_<datetime>/summary.log

run: python3 studies/second_order_swap_check.py      (velocity: a minute; cross: tens of minutes, run it in the
background)
"""
import math
import os
import sys
import time
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
from engine.second_order import integrateSpace, ttKernel, crossField

M1, M2 = 0.2, 0.8
Y1, Y2 = np.array([M2, 0.0, 0.0]), np.array([-M1, 0.0, 0.0])
V1, V2 = np.array([0.0, M2, 0.0]), np.array([0.0, -M1, 0.0])
ALPHA, C0 = 3/(32*math.pi), 1/(8*math.pi)
BODIES = [(M1, Y1, V1), (M2, Y2, V2)]


def ddU(m, y, P):
  """d_i d_j (m/|x - y|) away from y: m (3 n n - delta)/r^3"""
  d = P - y
  r = np.linalg.norm(d, axis=1)
  n = d/r[:, None]
  return m*(3*n[:, :, None]*n[:, None, :] - np.eye(3)[None])/r[:, None, None]**3


def Wvel(a, P):
  m, y, v = BODIES[a]
  return 4*math.pi*m*np.einsum('nijkl,k,l->nij', ttKernel(P - y), v, v)


def predicted(piece, a):
  """X_piece(y_a) from the split"""
  ma = BODIES[a][0]
  if piece == 'Cx':
    return 2*math.pi*C0*M1**2*M2**2/ma
  b = int(piece[1]) - 1
  mb, _, vb = BODIES[b]
  return 2*math.pi*ALPHA*mb*vb @ vb*M1*M2/ma


def velocityPiece(b, a, q):
  """X_{A_b}(y_a), with the scale-free self term subtracted"""
  _, ya, _ = BODIES[a]
  _, yb, _ = BODIES[b]
  dab = np.linalg.norm(ya - yb)
  def f(P):
    W = Wvel(b, P)
    ra = np.linalg.norm(P - ya, axis=1)
    out = 0.0
    for c, (mc, yc, _) in enumerate(BODIES):
      g = np.einsum('nij,nij->n', W, ddU(mc, yc, P))
      if c == b:                                   #body b's own field against its own potential
        if b == a:
          continue                                 #pure self: finite part 0
        out = out + g*(1/ra - 1/dab)
      else:
        out = out + g/ra
    return -out/(4*math.pi)
  return integrateSpace(f, [Y1, Y2], **q)


def _cross(args):
  p, inner = args
  d = min(np.linalg.norm(p - Y1), np.linalg.norm(p - Y2))
  ball = min(0.1, d/5)
  return crossField(M1, M2, Y1, Y2, p, tt=True, ball=ball, **inner)


def crossPieces(q, inner, workers, say):
  """X_Cx(y1) and X_Cx(y2), W^TT of Cx at each outer point by quadrature"""
  pts = []
  integrateSpace(lambda P: (pts.append(P.copy()), np.zeros(len(P)))[1], [Y1, Y2], **q)
  P = np.concatenate(pts)
  say('  outer points: %d; each needs a quadrature of its own (inner %s)' % (len(P), inner))
  t0 = time.time()
  with Pool(workers) as pool:
    W = np.array(pool.map(_cross, [(p, inner) for p in P], chunksize=16))
  say('  the field at the outer points took %.0f s' % (time.time() - t0))
  out = []
  for a in (0, 1):
    _, ya, _ = BODIES[a]
    store = iter(np.split(W, np.cumsum([len(x) for x in pts])[:-1]))
    def f(Pc):
      Wc = next(store)
      ra = np.linalg.norm(Pc - ya, axis=1)
      g = sum(np.einsum('nij,nij->n', Wc, ddU(mc, yc, Pc)) for mc, yc, _ in BODIES)
      return -g/ra/(4*math.pi)
    out.append(integrateSpace(f, [Y1, Y2], **q))
  return out


def triple(s):
  a, b, c = (int(x) for x in s.split(','))
  return dict(nr=a, nt=b, nphi=c)


def main():
  cases = os.environ.get('CASES', 'velocity,cross').split(',')
  workers = int(os.environ.get('WORKERS', '8'))
  folder = os.path.join('logs', 'modelChecks', 'secondOrderSwapCheck_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = []

  def say(t=''):
    print(t, flush=True)
    lines.append(t)

  say('F4a\'s split of X^TT between the bodies, checked by quadrature. X1 = %.2f, unit separation, Omega = 1' % M1)
  if 'velocity' in cases:
    say()
    say('VELOCITY PIECES (W^TT of A_b closed): X_{A_b}(y_a), direct against the split')
    for q in (dict(nr=24, nt=16, nphi=32), dict(nr=48, nt=24, nphi=48), dict(nr=96, nt=32, nphi=64)):
      say('  outer quadrature %s' % q)
      for b in (0, 1):
        for a in (0, 1):
          x = velocityPiece(b, a, q)
          p = predicted('A%d' % (b + 1), a)
          say('    X_A%d(y%d): direct %+.8f, split %+.8f, difference %+.2e' % (b + 1, a + 1, x, p, x - p))
  if 'cross' in cases:
    say()
    say('CROSS PIECE (W^TT of Cx by quadrature at each point): X_Cx(y_a), direct against the split')
    q = triple(os.environ.get('OUTER', '16,12,24'))
    inner = triple(os.environ.get('INNER', '16,16,32'))
    say('  outer quadrature %s' % q)
    x1, x2 = crossPieces(q, inner, workers, say)
    for a, x in ((0, x1), (1, x2)):
      p = predicted('Cx', a)
      say('    X_Cx(y%d): direct %+.6f, split %+.6f, difference %+.2e (%.2f%%)' % (a + 1, x, p, x - p,
                                                                                 100*(x - p)/abs(p)))
    say('    m1 X_Cx(y1) - m2 X_Cx(y2): %+.2e (split: 0)' % (M1*x1 - M2*x2))
  say()
  say('no integrator or step: quadrature only, at the resolutions shown')
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
