"""Does the pair's centre stay put?  Each body's own acceleration on any orbit, by the rule (the finite part, in
harmonic time, which binary_any_orbit.py showed equals the model's time), against Einstein, Infeld and Hoffmann's
acceleration for that body; and then the acceleration of the pair's first post-Newtonian centre,

    G = sum over bodies of  m_i x_i (1 + eps (v_i^2/2 - m_j/(2 r))),

worked out from the rule's accelerations.  Zero means the centre stays put.

Same setup as binary_any_orbit.py: G = M = 1, the bodies 1 apart along x, relative velocity (vr, vt, 0).
run: python3 binary_centre.py     (sympy; a few minutes)"""
import time
import sympy as sp
import binary_any_orbit as A
B, t, vr, vt, masses = A.B, A.t, A.vr, A.vt, A.masses

if __name__ == '__main__':
  got = {}
  for body in (0, 1):
    a0, a1 = B.acceleration(B.lagrangian(1, None))
    got[body] = sp.Matrix([B.finitePart(a1[0], body), B.finitePart(a1[1], body)])
    print('body', body, 'done', time.strftime('%H:%M:%S'), flush=True)
  n = sp.Matrix([1, 0]); vrel = sp.Matrix([vr, vt])
  v = [masses[1]*vrel, -masses[0]*vrel]
  eih = {}
  for i, j, sign in ((0, 1, 1), (1, 0, -1)):
    ni = sign*n
    br = -(v[i].dot(v[i]) + 2*v[j].dot(v[j]) - 4*v[i].dot(v[j]) - sp.Rational(3, 2)*ni.dot(v[j])**2
           - 5*masses[i] - 4*masses[j])
    eih[i] = masses[j]*ni*br + masses[j]*ni.dot(4*v[i] - 3*v[j])*(v[i] - v[j])
    d = (got[i] - eih[i]).applyfunc(sp.simplify)
    print("body %d: the rule's 1PN acceleration less EIH's: (%s, %s)" % (i, d[0], d[1]), flush=True)
  # the centre: m_i a_i(1PN) summed, plus the second time derivative of the 1PN weights on Newton's paths
  paths = [sp.Matrix(p[:2]) for p in B.paths]
  r = sp.sqrt(sum(c**2 for c in (paths[0] - paths[1])))
  G1 = sp.zeros(2, 1)
  for i, j in ((0, 1), (1, 0)):
    vi = paths[i].diff(t)
    G1 += masses[i]*paths[i]*(vi.dot(vi)/2 - masses[j]/(2*r))
  acc = (masses[0]*got[0] + masses[1]*got[1] + G1.diff(t, 2).subs(t, 0)).applyfunc(sp.simplify)
  print("the centre's acceleration at the first order beyond Newton: (%s, %s)" % (acc[0], acc[1]), flush=True)
