"""fit GR's Moon (k free) to a saved track and describe what is left: by direction and by period"""
import sys, os, math
sys.path.insert(0, '/Users/tom/code/studies'); sys.path.insert(0, '/Users/tom/code')
import numpy as np
from multiprocessing import Pool
import lapse_moon as L

def fitResid(pool, ts, target, D):
    n = 7
    steps = np.array([1.0, 1.0, 1e-6, 1e-6, 0.01, 1e-9, 1e-9])
    p = np.concatenate([L.START[0], L.START[1], np.zeros(3)])
    L.setC(1.0)
    base = lambda p: L.grTrack(p, ts, D)
    r = (base(p) - target).ravel()
    for _ in range(8):
        cols = pool.map(L.column, [(p, k, steps[k], ts, D, False) for k in range(n)])
        J = np.array([((c - target).ravel() - r)/steps[k] for k, c in enumerate(cols)]).T
        before = math.sqrt(np.mean(r*r))
        p = p - np.linalg.lstsq(J, r, rcond=None)[0]
        r = (base(p) - target).ravel()
        if abs(before - math.sqrt(np.mean(r*r))) < 1e-4*before: break
    return p, base(p)

if __name__ == '__main__':
    path = sys.argv[1]; names = sys.argv[2].split('|')
    d = np.load(path); ts = d['ts']
    out = {}
    with Pool(8) as pool:
        for m in names:
            p, g = fitResid(pool, ts, d[m], L.radius(m.replace(' step', '')))
            r = d[m] - g
            rad = g/np.linalg.norm(g, axis=1)[:, None]; tan = np.stack([-rad[:, 1], rad[:, 0]], 1)
            rr, rt = (r*rad).sum(1), (r*tan).sum(1)
            print('%s: k %+.4f rms %.4f (per axis, as the study)  radial rms %.4f  along-track rms %.4f' % (m, p[4], math.sqrt(np.mean(r*r)), rr.std(), rt.std()))
            days = ts/86400
            for nm, s in (('radial', rr), ('along', rt)):
                best = []
                for P in np.arange(5, 60, 0.25):
                    A = np.stack([np.cos(2*np.pi*days/P), np.sin(2*np.pi*days/P), np.ones_like(days), days], 1)
                    c = np.linalg.lstsq(A, s, rcond=None)[0]
                    best.append((math.hypot(c[0], c[1]), P))
                best.sort(reverse=True)
                print('   %s: strongest periods (amp m, days):' % nm, ['%.4f@%.2f' % b for b in best[:4]], ' drift %.2e m/day' % np.polyfit(days, s, 1)[0])
            out[m] = r
    np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'resid_' + sys.argv[3] + '.npz'), ts=ts, **out)
