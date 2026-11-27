"""a large-step picture of light passing a body: still space | A, flowing forward and in | B, flowing back and in |
still. each change in the flow is along the boundary's normal (no swirl). the light's velocity through space, w,
after each boundary: plain addition, relativistic addition (the page's step 6), and the true path (the geodesic of
ds^2 = -c^2 dt^2 + |dx - u dt|^2: momentum along the boundary and the energy c|p| + u.p kept)"""
import math, numpy as np
def boost(w, b):   # light velocity w (units of c) seen from a frame moving at b relative to the old one
    bb = b @ b
    if bb == 0: return w
    g = 1/math.sqrt(1 - bb); wb = w @ b
    return (w/g - b + (1 - 1/g)*wb/bb*b)/(1 - wb)
def refract(p, u1, u2):   # p momentum (direction of w, any size); keeps p along the boundary and c|p| + u.p
    n = (u2 - u1)/np.linalg.norm(u2 - u1); t = np.array([-n[1], n[0]])
    pt = p @ t; E = np.linalg.norm(p) + u1 @ p
    # |p'| + u2.p' = E, p' = pt t + pn n: solve for pn
    a, bq = u2 @ n, E - (u2 @ t)*pt
    # sqrt(pt^2 + pn^2) = bq - a pn
    A, B, Cc = 1 - a*a, 2*a*bq, pt*pt - bq*bq
    roots = [(-B + s*math.sqrt(B*B - 4*A*Cc))/(2*A) for s in (1, -1)]
    pn = min((r for r in roots if bq - a*r > 0), key=lambda r: abs(r - p @ n))
    return pt*t + pn*n
for U, alpha in ((0.5, 45), (0.5, 30), (0.3, 45), (0.6, 45), (0.5, 60)):
    a = math.radians(alpha)
    us = [np.zeros(2), U*np.array([math.cos(a), -math.sin(a)]), U*np.array([-math.cos(a), -math.sin(a)]), np.zeros(2)]
    w = np.array([1.0, 0.0]); wp = w.copy(); p = w.copy()
    print('U = %.1fc, flow at %d degrees to the path' % (U, alpha))
    for k in range(1, 4):
        w = boost(w, us[k] - us[k-1]); wp = wp - (us[k] - us[k-1]); p = refract(p, us[k-1], us[k])
        wg = p/np.linalg.norm(p)
        f = lambda x: '(%+.3f, %+.3f) |%.3f| %+.1f deg' % (x[0], x[1], np.linalg.norm(x), math.degrees(math.atan2(x[1], x[0])))
        v = us[k] + w
        print('  region %d: plain w %s | relativistic w %s, v (%+.3f, %+.3f) | true w %s' % (k, f(wp), f(w), v[0], v[1], f(wg)))
