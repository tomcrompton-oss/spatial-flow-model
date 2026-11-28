"""the same check as binary_model_time.py, for ANY orbit: two bodies at a general place on a general orbit (not a
circle), each body's regularized first post-Newtonian acceleration worked out in harmonic time and in the model's time.

at the instant looked at (t = 0), G = M = 1 and the bodies are 1 apart along x, about their centre of mass; their
relative velocity is (vr, vt, 0), any radial and transverse parts. each path is its Taylor series to t^3 with Newton's
acceleration and jerk (enough: the first post-Newtonian terms need the paths' third time derivative at most, at
Newton's order).

printed, for each body: the first post-Newtonian part of its acceleration (x and y) in the model's time less that in
harmonic time - zero if the argued step holds on any orbit; and the two bodies' relative acceleration in harmonic time
less Einstein, Infeld and Hoffmann's (the standard two-body equations) - zero if the setup is right.

run: python3 binary_any_orbit.py     (sympy; slow)"""
import sys, time
import sympy as sp
import binary_model_time as B
t, q, eta, masses = B.t, B.q, B.eta, B.masses
vr, vt = sp.symbols('v_r v_t', real=True)
xrel = sp.Matrix([1, 0, 0])
vrel = sp.Matrix([vr, vt, 0])
arel = -xrel                                              #Newton: -M x/R^3, M = R = 1
jrel = -vrel + 3*xrel*(xrel.T*vrel)[0]                    #its rate of change: -v/R^3 + 3 x (x.v)/R^5
rel = xrel + vrel*t + arel*t**2/2 + jrel*t**3/6
B.paths = [masses[1]*rel, -masses[0]*rel]

if __name__ == '__main__':
  both = {}
  for label, model in (('harmonic time', False), ("the model's time", True)):
    for body in (0, 1):
      L = B.lagrangian(1, body if model else None)
      a0, a1 = B.acceleration(L)
      both[(model, body)] = [B.finitePart(a1[0], body), B.finitePart(a1[1], body), B.finitePart(a0[0], body), B.finitePart(a0[1], body)]
      print(label, 'body', body, 'done', time.strftime('%H:%M:%S'), flush=True)
  for body in (0, 1):
    d = [sp.simplify(both[(True, body)][i] - both[(False, body)][i]) for i in range(4)]
    print('body %d: the model\'s time less harmonic time: 1PN part (x, y) = (%s, %s); Newtonian part (x, y) = (%s, %s)'
          % (body, d[0], d[1], d[2], d[3]), flush=True)
  v2, rdot = vr**2 + vt**2, vr
  eih = [(4 + 2*eta) - (1 + 3*eta)*v2 + sp.Rational(3, 2)*eta*rdot**2 + (4 - 2*eta)*rdot*vr, (4 - 2*eta)*rdot*vt]
  got = [sp.simplify(both[(False, 0)][i] - both[(False, 1)][i]) for i in (0, 1)]
  print('relative 1PN acceleration in harmonic time less EIH\'s: (%s, %s)'
        % (sp.simplify(got[0] - eih[0]), sp.simplify(got[1] - eih[1])), flush=True)
  print('  (it is: x %s; y %s)' % (sp.factor(got[0]), sp.factor(got[1])), flush=True)
