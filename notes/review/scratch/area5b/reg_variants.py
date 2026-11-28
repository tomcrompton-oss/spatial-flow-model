"""reviewer's variant of studies/binary_regularized.py part 2: which ingredient gives -3 + eta?
own field kept and averaged but the other's binding term dropped, vs the other's field alone with binding term"""
import sys
sys.path.insert(0, '/Users/tom/code'); sys.path.insert(0, '/Users/tom/code/studies')
import binary_regularized as br
br.METRICS = (('own field kept (Hadamard), NO binding term in psi', 1, True, False),
              ('own field kept, no binding, less 4U_j', 0, True, False),
              ('other body alone, WITH binding term (no self field at all)', 1, False, True))
lines = []
br.regularized(lines)
