"""what is one potential's 2.7 cm? two variants of it over 90 days at the 120 s step (the step isn't the cause: the
120 s track and the zero-step one leave the same), each differenced (c less c x 1000) as the study does:
  A  'GR in the turning time, chi'            the lapse the chi table leaves kept, not dropped
  B  'GR in the turning time, chi, no lapse'  with a chi table twice as fine in radius and angle
tracks saved to variants.npz beside this file, in GR's coordinates, for resid.py"""
import sys, os
sys.path.insert(0, '/Users/tom/code/studies'); sys.path.insert(0, '/Users/tom/code')
import numpy as np
from multiprocessing import Pool
import lapse_moon as L

DT, DAYS = 120.0, 90.0

def work(job):
    variant, model, scale = job
    if variant == 'fine':
        import engine.carried as Cr
        old = Cr.ChiTable.__init__
        def init(self, source, k, rmin=1e6, rmax=3e9, radii=768, angles=192, nodes=32, transport='flow'):
            old(self, source, k, rmin, rmax, radii, angles, nodes, transport)
        Cr.ChiTable.__init__ = init
    _, out = L.run((model, DT, DAYS, scale))
    return job, out

if __name__ == '__main__':
    A, B = 'GR in the turning time, chi', 'GR in the turning time, chi, no lapse'
    jobs = [('plain', A, 1.0), ('plain', A, 1e3), ('fine', B, 1.0), ('fine', B, 1e3)]
    ts = L.samples(DAYS)
    with Pool(5) as pool:
        newton = pool.apply_async(L.newtonTrack, [ts])
        runs = dict(pool.map(work, jobs, chunksize=1))
        newton = newton.get()
    saved = {}
    for variant, model in (('plain', A), ('fine', B)):
        L.setC(1.0)
        times, track = L.harmonic(model, ts, runs[(variant, model, 1.0)])
        raw = np.array([x - earth for x, sun, earth, I in runs[(variant, model, 1e3)]])
        vel = np.gradient(track, ts, axis=0)
        saved[model] = newton + track + vel*(ts - times)[:, None] - raw
    np.savez(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'variants.npz'), ts=ts, **saved)
    print('saved')
