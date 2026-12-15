"""
studies/light_two_rays.py's test, measured with one observer for both rays, for general relativity written in one
potential's time (engine/carried.py FreeFallTurning, jacobi = 0, its lapse kept), beside one potential's model 3.2:
the simulation's own floor. One Potential quotes it at 2 AU, and light_two_rays.py's notes give it there.
notes/review/scratch/audit28/light_corrections.py did this with the old measurement

run from the project folder: python3 notes/review/scratch/moving-streams/observer-fix/grt.py [H in AU] [step]
"""
import os
import sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *['..']*5))
sys.path.insert(0, os.path.join(ROOT, 'studies'))
sys.path.insert(0, ROOT)
import light_two_rays as L

GRT = 'GR in the turning time, on its orbit'
L.CASES = {"turning J = 0, Einstein's space, on its orbit": 'GR, on its orbit', GRT: 'GR, on its orbit'}
_spacetime = L.spacetime


def spacetime(case):
  if case == GRT:
    from engine.carried import FreeFallTurning
    return FreeFallTurning(L.bodies(case), jacobi=0.0)
  return _spacetime(case)


L.spacetime = spacetime   #at import, so that the pool's workers have it too

if __name__ == '__main__':
  L.main()
