"""studies/light_two_rays.py with the step fraction taken from the environment (JUP_FRACTION; the study's is 0.002),
to see whether its numbers hold as the step is made smaller. run: JUP_FRACTION=0.001 python3 jup.py [H in AU]"""
import os, sys
sys.path.insert(0, '/Users/tom/code/studies'); sys.path.insert(0, '/Users/tom/code')
import light_two_rays as L
L.trace.__defaults__ = (float(os.environ.get('JUP_FRACTION', '0.002')),)
if __name__ == '__main__':
    print('H', L.H/L.AU, 'AU, fraction', L.trace.__defaults__[0], flush=True)
    L.main()
