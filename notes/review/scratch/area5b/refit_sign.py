"""reviewer: refit the published Moon tracks (logs/.../lapseMoon_90d_differenced_2026-11-26_18-56-47/tracks.npz) with the
EIH comparator's 0.5*(x_B - x_A).a_B term at the standard sign, and at the study's sign as a control.
Nothing in studies/ is edited: eihParticle is replaced in this process and the pool is forked from it."""
import sys, math, multiprocessing as mp
sys.path.insert(0, '/Users/tom/code'); sys.path.insert(0, '/Users/tom/code/studies')
import numpy as np
import lapse_moon as lm

def make(sign):
    def eihParticle(x, v, xs, vs, accs, gms):
        c2 = lm.C*lm.C
        acc = np.zeros(2)
        for b in range(len(gms)):
            d = xs[b] - x
            r = lm.length(d)
            nBA = d/r
            vb, ab = vs[b], accs[b]
            F = sum(gms[c]/lm.length(x - xs[c]) for c in range(len(gms)) if c != b)
            S = sum(gms[c]/lm.length(xs[b] - xs[c]) for c in range(len(gms)) if c != b)
            bracket = (1 - 4*gms[b]/(r*c2) - 4*F/c2 - S/c2 + v @ v/c2 + 2*(vb @ vb)/c2 - 4*(v @ vb)/c2 - 1.5*(vb @ -nBA)**2/c2
                       + sign*0.5*(d @ ab)/c2)
            acc += gms[b]*nBA/r**2*bracket + gms[b]/(c2*r*r)*(-nBA @ (4*v - 3*vb))*(v - vb) + 3.5*gms[b]*ab/(c2*r)
        return acc
    return eihParticle

path = '/Users/tom/code/logs/modelChecks/lapseMoon_90d_differenced_2026-11-26_18-56-47/tracks.npz'
data = np.load(path); ts = data['ts']
models = [k for k in data.files if k != 'ts' and not k.endswith(' step')]
for sign, label in ((-1, "study's sign  0.5*(-d.a_B)"), (+1, 'standard sign +0.5*(d.a_B)')):
    lm.eihParticle = make(sign)
    with mp.get_context('fork').Pool(8) as pool:
        for m in models:
            k, a, b, gm, rms = lm.fit(pool, ts, data[m], lm.radius(m), False)
            print('%s | %-44s k %+.4f  stretch along %+.2f across %+.2f  rms %.4f m' % (label, m, k, a/lm.EPS, b/lm.EPS, rms), flush=True)
