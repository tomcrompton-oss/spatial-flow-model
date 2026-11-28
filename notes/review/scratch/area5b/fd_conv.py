"""frame dragging convergence: 100 M, chi 0.5 and 0.1, at three step fractions (reviewer's scratch; imports the study, edits nothing)"""
import sys, os, math
sys.path.insert(0, '/Users/tom/code')
import studies.frame_dragging as fd
from engine.constants import *
from engine.exact import kerrPrecessionExact, grPrecessionExact
M = G*fd.MASS/C**2
for frac in (6e-4, 3e-4, 1.5e-4):
    fd.FRACTION = frac
    p0, rp0, ra0 = fd.precession(0.0, 100*M, 0.085*C, True)
    print('frac %g no spin %.8e exact %.8e' % (frac, p0, grPrecessionExact(rp0, ra0, fd.MASS)), flush=True)
    for chi in (0.5,):
        pw, rpw, raw = fd.precession(chi, 100*M, 0.085*C, True)
        pa, rpa, raa = fd.precession(chi, 100*M, 0.085*C, False)
        odd = (pw-pa)/2
        kw = kerrPrecessionExact(rpw, raw, fd.MASS, chi, True); ka = kerrPrecessionExact(rpa, raa, fd.MASS, chi, False)
        # how much of the 'odd part' is Schwarzschild's precession at the two orbits' different apsides
        sw = grPrecessionExact(rpw, raw, fd.MASS); sa = grPrecessionExact(rpa, raa, fd.MASS)
        print('frac %g chi %g odd %.6e kerr %.6e ratio %.5f | apsides with (%.4f, %.4f) against (%.4f, %.4f) M | Schw share of odd %.4e | even: model %.6e kerr %.6e schw %.6e'
              % (frac, chi, odd, (kw-ka)/2, odd/((kw-ka)/2), rpw/M, raw/M, rpa/M, raa/M, (sw-sa)/2, (pw+pa)/2, (kw+ka)/2, (sw+sa)/2), flush=True)
