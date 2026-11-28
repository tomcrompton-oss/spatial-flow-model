"""An eccentric binary followed as an orbit, with the two-body equations that
binary_any_orbit.py showed the model's bodies obey (in the model's own time and
in harmonic time alike): the relative acceleration, in units G(m1 + m2) = 1,

    a = -n/r^2 + eps/r^2 { n [ (4 + 2 eta)/r - (1 + 3 eta) v^2 + (3/2) eta rdot^2 ]
                           + (4 - 2 eta) rdot v },        eps = 1/c^2.

The orbit is followed for ORBITS turns and the direction of each closest approach
is read off.  The turning per orbit is compared with general relativity's
6 pi G M / (a (1 - e^2) c^2), with a and e taken from the orbit's own nearest and
farthest distances.

Integrator: classical fourth-order Runge-Kutta with a fixed step in a stretched
time s, dt = r^(3/2) ds, so that the steps crowd in near closest approach.  Each
case is run with STEPS and 2*STEPS steps per orbit to show it has converged.
Usage: python3 binary_eccentric_orbit.py
"""
from math import sqrt, atan2, pi, hypot

ORBITS = 20
STEPS = 4000

def run(eta, e, eps, steps):
    def f(s):
        x, y, vx, vy = s
        r = hypot(x, y); nx, ny = x/r, y/r
        rd = nx*vx + ny*vy; v2 = vx*vx + vy*vy
        A = -1 + eps*((4 + 2*eta)/r - (1 + 3*eta)*v2 + 1.5*eta*rd*rd)
        B = eps*(4 - 2*eta)*rd
        w = r**1.5
        return (w*vx, w*vy, w*(A*nx + B*vx)/r**2, w*(A*ny + B*vy)/r**2)
    def step(s, h):
        k1 = f(s)
        k2 = f(tuple(a + h/2*b for a, b in zip(s, k1)))
        k3 = f(tuple(a + h/2*b for a, b in zip(s, k2)))
        k4 = f(tuple(a + h*b for a, b in zip(s, k3)))
        return tuple(a + h/6*(p + 2*q + 2*u + v) for a, p, q, u, v in zip(s, k1, k2, k3, k4))
    rdot = lambda s: (s[0]*s[2] + s[1]*s[3])/hypot(s[0], s[1])
    def crossing(s, h):                 # the point inside this step where rdot = 0
        lo, hi = 0.0, h
        for _ in range(60):
            mid = (lo + hi)/2
            if (rdot(step(s, mid)) > 0) == (rdot(step(s, h)) > 0): hi = mid
            else: lo = mid
        return step(s, (lo + hi)/2)
    h = 2*pi/steps
    s = step((1 - e, 0.0, 0.0, sqrt((1 + e)/(1 - e))), h/2)   # start just past closest approach
    angles, rmin, rmax, turns = [], [], [], 0.0
    last = None
    while len(angles) < ORBITS + 1:
        n = step(s, h)
        a, b = rdot(s), rdot(n)
        if a < 0 <= b:                  # closest approach
            p = crossing(s, h); ang = atan2(p[1], p[0])
            if last is not None:
                while ang - last > pi: ang -= 2*pi
                while ang - last < -pi: ang += 2*pi
            angles.append(ang); last = ang; rmin.append(hypot(p[0], p[1]))
        elif a > 0 >= b:                # farthest point
            p = crossing(s, h); rmax.append(hypot(p[0], p[1]))
        s = n
    per = (angles[-1] - angles[0])/ORBITS
    a = (rmax[0] + rmin[0])/2; ee = (rmax[0] - rmin[0])/(rmax[0] + rmin[0])
    return per, 6*pi*eps/(a*(1 - ee*ee)), a, ee

print("Integrator: fourth-order Runge-Kutta, %d and %d steps per orbit in stretched time, %d orbits" % (STEPS, 2*STEPS, ORBITS))
print("eta    e      G M/(a c^2)  turning per orbit (rad)  GR's formula (rad)  ratio      ratio at half the steps")
for eta in (0.0, 0.1, 0.25):
    for e in (0.2, 0.6, 0.9):
        for eps in (1e-5, 1e-6):
            p, g, a, ee = run(eta, e, eps, 2*STEPS)
            p2, g2, *_ = run(eta, e, eps, STEPS)
            print(f"{eta:<5} {ee:.4f}  {eps/a:.3e}    {p:.9e}         {g:.9e}     {p/g:.6f}   {p2/g2:.6f}", flush=True)
