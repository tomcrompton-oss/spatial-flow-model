"""do Part 2's light-past-Jupiter figures (studies/lapse_two_bodies.py jupiter: the bending with the Sun and Jupiter
together less each alone) hold as the step is made smaller? the study's step is a fraction 0.002 of the distance to the
nearest body, capped at 0.01 AU/c; here the fraction and the cap are halved twice together.
run: python3 jupiter_part2_conv.py"""
import math, os, sys
from multiprocessing import Pool
sys.path.insert(0, '/Users/tom/code/studies'); sys.path.insert(0, '/Users/tom/code')
import numpy as np
import lapse_two_bodies as L
from engine.flow import Body, Particle
from engine.metric import MetricCalculator
from engine.constants import *
MODELS = ['eikonal, lambda 0', 'eikonal, N = 1, space from u', 'GR (first post-Newtonian)']
SCALES = (1.0, 0.5, 0.25)

def bend(S, b, scale, half=10*AU):
    calc = MetricCalculator(S)
    p = Particle()
    p.pos = np.array([L.DJ + b, -half])
    calc.initLight(p, np.array([0.0, 1.0]))
    while p.pos[1] < half:
        calc.move(p, calc.stepSize(p, 0.002*scale, 0.01*scale*AU/C))
    return math.atan2(-p.v[0], p.v[1])

def work(job):
    model, radii, scale = job
    b = radii*L.RJ
    sun, jup = Body(MS, 0.0, 0.0), Body(L.MJ, L.DJ, 0.0)
    both, s, j = (bend(L.spacetime(model, bodies), b, scale) for bodies in ([sun, jup], [sun], [jup]))
    return job, (both - s - j)*180/math.pi*3600e6

if __name__ == '__main__':
    jobs = [(m, r, s) for s in SCALES for m in MODELS for r in (1, 10, 100)]
    with Pool(9) as pool:
        for job, uas in pool.imap_unordered(work, jobs):
            print('%-32s %3g R_J  step x %-5g %+.3f uas' % (job[0], job[1], job[2], uas), flush=True)
