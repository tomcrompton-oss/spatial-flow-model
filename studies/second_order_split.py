"""
step E2 of notes/second-order-design.md: the carried field's part of space, point by point, and the split the flow's
rule at the second order rests on

the flow's rule at the second order is Einstein's equations in the slicing N = 1, split by job (step E): the ball law
(Raychaudhuri's equation) for the flow's divergence, the momentum constraint for its curl, the Hamiltonian constraint
for space's scale, and the evolution equation's trace-free part carried as a field. without the carried field the rule
is general relativity less W's TT part and what that part makes (step E1: the clocks' X through the ball law). this
is Wilson and Mathews' truncation, whose energy step C found, if the TT part is the only part of W the rule does not
supply. so this checks, for two bodies at rest a unit apart (masses 1 and 1, and 1 and 1/4; G = 1):
  the field     W's cross part at points by quadrature over the cross stress (engine/second_order.py crossField),
                whole against Fock's closed form, and its TT part: traceless, and transverse (d_j W^TT_ij = 0, by
                central differences of step H)
  the rest      W - W^TT = d_i xi_j + d_j xi_i + f delta is (1 - Pi) of the source, a change of coordinates and of
                scale by construction, which the constraints and the choice of coordinates supply (an identity in
                Fourier space, not checked here: a Cotton-York tensor from differences of a quadrature is too noisy)
  the share     the TT part's share of the clocks' source W_ij d_i d_j V at the points

settings (environment): SPLIT_H (the difference step, 0.05), SPLIT_NR/NT/NP (the quadrature, 48, 48, 96; 32, 32, 64 gives the same to 4 figures)

run: python3 studies/second_order_split.py     (a few minutes; it uses every core)
writes logs/modelChecks/secondOrderSplit_<datetime>/summary.log
"""
import math
import os
import sys
from datetime import datetime
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   #the project folder, for engine/
import numpy as np
from engine.logger import LOG_DIR
from engine.second_order import CrossStress, crossField

H = float(os.environ.get('SPLIT_H', 0.05))
Q = dict(nr=int(os.environ.get('SPLIT_NR', 48)), nt=int(os.environ.get('SPLIT_NT', 48)),
         nphi=int(os.environ.get('SPLIT_NP', 96)))
Y1, Y2 = np.array([0.5, 0.0, 0.0]), np.array([-0.5, 0.0, 0.0])
POINTS = (np.array([0.0, 0.0, 0.0]), np.array([0.3, 0.9, 0.2]), np.array([-1.4, 0.4, -0.3]), np.array([2.0, -1.1, 0.7]))
CASES = ((1.0, 1.0), (1.0, 0.25))


def field(args):
  m1, m2, x, tt = args
  return crossField(m1, m2, Y1, Y2, x, tt=tt, **Q)


def neighbours(x):
  """x and the six points x +- H e_i, for central differences"""
  return [x] + [x + sgn*H*np.eye(3)[i] for i in range(3) for sgn in (1, -1)]


def divergence(vals):
  """d_j F_ij at the centre, from the values at neighbours(x)"""
  return np.array([sum((vals[1 + 2*j][i, j] - vals[2 + 2*j][i, j])/(2*H) for j in range(3)) for i in range(3)])


def main():
  folder = os.path.join(LOG_DIR, 'modelChecks', 'secondOrderSplit_' + datetime.now().strftime('%Y-%m-%d_%H-%M-%S'))
  os.makedirs(folder, exist_ok=True)
  lines = ['SECOND-ORDER SPLIT (step E2 of notes/second-order-design.md): W\'s cross part, whole and TT, at points',
           'method: quadrature over the cross stress (engine/second_order.py crossField, %d x %d x %d, balls 0.1); '
           'first derivatives by central differences of step %g; bodies at x = +-0.5, G = 1' % (Q['nr'], Q['nt'], Q['nphi'], H),
           '']
  def say(s):
    lines.append(s)
    print(s, flush=True)
  with Pool() as pool:
    for m1, m2 in CASES:
      say('MASSES %g AND %g' % (m1, m2))
      b = CrossStress(m1, m2, Y1, Y2)
      for x in POINTS[:2] if m2 != 1.0 else POINTS:
        whole = pool.apply_async(field, ((m1, m2, x, False),))
        near = neighbours(x)
        tt = pool.map(field, [(m1, m2, p, True) for p in near])
        whole = whole.get()
        centre = tt[0]
        div = divergence(tt)
        divW = divergence([b.W(p[None])[0] for p in near])
        V = lambda P: m1/np.linalg.norm(P - Y1, axis=1) + m2/np.linalg.norm(P - Y2, axis=1)
        hess = np.zeros((3, 3))
        e = np.eye(3)
        for i in range(3):
          for j in range(3):
            hess[i, j] = (V((x + 1e-4*(e[i] + e[j]))[None]) - V((x + 1e-4*(e[i] - e[j]))[None])
                          - V((x - 1e-4*(e[i] - e[j]))[None]) + V((x - 1e-4*(e[i] + e[j]))[None]))[0]/4e-8
        say('  at %s' % np.round(x, 2).tolist())
        say('    whole against Fock\'s closed form   %.1e   (largest component %.3f)'
            % (np.abs(whole - b.W(x[None])[0]).max(), np.abs(whole).max()))
        say('    TT part: trace %.1e, divergence %.1e (the whole\'s divergence %.3f; the TT part\'s size %.3f)'
            % (abs(np.trace(centre)), np.abs(div).max(), np.abs(divW).max(), np.abs(centre).max()))
        say('    the clocks\' source W_ij d_i d_j V: whole %.4f, TT part %.4f'
            % (np.sum(b.W(x[None])[0]*hess), np.sum(centre*hess)))
  with open(os.path.join(folder, 'summary.log'), 'w') as f:
    f.write('\n'.join(lines) + '\n')
  print('written to', folder)


if __name__ == '__main__':
  main()
