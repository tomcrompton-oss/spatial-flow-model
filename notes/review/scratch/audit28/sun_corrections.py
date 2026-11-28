"""light passing the Sun, with and without one potential's first post-Newtonian corrections: studies/lapse_moving.py's
test (the bending 0.5 AU either side of the Sun, the Sun and the Earth going round each other, less the same with the
Sun alone, against GR's the same way), for
  without the corrections       'turning J = 0, Einstein's space' (what the pages run for light)
  with the corrections          engine/carried.py FreeFallTurning(lapse=False, chi=0, jacobi=0): the lapse 1, its
                                first post-Newtonian part moved into the flow round the Sun, which the light passes
  GR in the model's time        FreeFallTurning(jacobi=0), its lapse kept: the simulation's own floor
run: python3 sun_corrections.py [step fraction, default 0.001]"""
import os, sys
sys.path.insert(0, '/Users/tom/code/studies'); sys.path.insert(0, '/Users/tom/code')
FRACTION = float(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith('models=') else 0.001
sys.argv[1:] = []
import lapse_moving as L
WITH, GRT = 'J = 0 with its corrections', 'J = 0, GR in the turning time'
L.MODELS = ["turning J = 0, Einstein's space", WITH, GRT, 'GR (first post-Newtonian)']
L.bend.__defaults__ = (L.bend.__defaults__[0], FRACTION)
old = L.spacetime
def spacetime(model, alone=False):
    if not alone and model in (WITH, GRT):
        from engine.carried import FreeFallTurning
        return FreeFallTurning(L.bodies(), jacobi=0.0) if model == GRT else FreeFallTurning(L.bodies(), lapse=False, chi=0, jacobi=0.0)
    return old(model, alone)
L.spacetime = spacetime
if __name__ == '__main__':
    print('fraction', FRACTION, flush=True)
    L.main()
