"""is one potential's 12 uas at 2 AU real, or the simulation's? the same two-ray test with general relativity's
metric in the one potential's time (engine/carried.py FreeFallTurning, J = 0, its lapse kept): it is GR, run through
the same flow tables. if it too is 12 uas off at 2 AU, the 12 uas is numerical; if it is near 0, the flow without
its corrections really does differ there. run: python3 jup_gr.py [H in AU]"""
import os, sys
sys.path.insert(0, '/Users/tom/code/studies'); sys.path.insert(0, '/Users/tom/code')
import light_two_rays as L
L.trace.__defaults__ = (float(os.environ.get('JUP_FRACTION', '0.002')),)
NEW = 'GR in the turning time, on its orbit'
L.CASES = {NEW: 'GR, on its orbit', "turning J = 0, Einstein's space, on its orbit": 'GR, on its orbit'}
old = L.spacetime
def spacetime(case):
    if case == NEW:
        from engine.carried import FreeFallTurning
        return FreeFallTurning(L.bodies(case), jacobi=0.0)
    return old(case)
L.spacetime = spacetime
if __name__ == '__main__':
    print('H', L.H/L.AU, 'AU, fraction', L.trace.__defaults__[0], flush=True)
    L.main()
