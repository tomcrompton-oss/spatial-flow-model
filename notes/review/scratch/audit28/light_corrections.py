"""does light past a moving Jupiter change when one potential's flow has its first post-Newtonian corrections?
studies/light_two_rays.py's two-ray test, three ways, each against GR for the same observer:
  without the corrections      'turning J = 0, Einstein's space' (what the One Potential page runs for light)
  with the corrections         engine/carried.py FreeFallTurning(lapse=False, chi=1, jacobi=0): the Moon's model
  GR in the model's time       FreeFallTurning(jacobi=0), its lapse kept: the simulation's own floor
run: python3 light_corrections.py [H in AU] [step fraction]"""
import os, sys
sys.path.insert(0, '/Users/tom/code/studies'); sys.path.insert(0, '/Users/tom/code')
import light_two_rays as L
WITH, GRT = 'one potential with its corrections, on its orbit', 'GR in the turning time, on its orbit'
L.CASES = {"turning J = 0, Einstein's space, on its orbit": 'GR, on its orbit', WITH: 'GR, on its orbit', GRT: 'GR, on its orbit'}
old = L.spacetime
def spacetime(case):
    from engine.carried import FreeFallTurning
    if case == WITH:
        return FreeFallTurning(L.bodies(case), lapse=False, chi=1, jacobi=0.0)
    if case == GRT:
        return FreeFallTurning(L.bodies(case), jacobi=0.0)
    return old(case)
L.spacetime = spacetime
if __name__ == '__main__':
    print('H', L.H/L.AU, 'AU, fraction', L.FRACTION, flush=True)
    L.main()
