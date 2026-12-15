"""
a run's rays measured again by the study as it now stands, without tracing them again: streams_turning.py's main,
its pool fed the rays from the run's rays.log. it writes a summary.log (and a copy of the rays) to the new folder.
used to measure the 08-47-51 run's rays with one observer for both rays, before a rerun did the same

STREAMS_FOLDER=<new folder> python3 notes/review/scratch/moving-streams/stage2-checks/remeasure.py logs/streamsTurning/<run>
"""
import os, re, sys
sys.path.insert(0, 'studies'); sys.path.insert(0, '.')
import numpy as np
import streams_turning as st

LINE = re.compile(r"^(\w+), (.*), (\d+) R_J, step ([\d.]+): v \[([^,]+), ([^\]]+)\], t ([\d.]+), stream (\w+), "
                  r"misses by (\S+) m, streams \[([^\]]*)\], (\d+) tries")
logged = {}
for line in open(os.path.join(sys.argv[1], 'rays.log')):
  m = LINE.match(line)
  form, carrier, b, f, vx, vy, t, side, miss, streams, tries = m.groups()
  logged[(form, None if carrier == 'None' else carrier, int(b), float(f))] = (
    np.array([float(vx), float(vy)]), float(t), None if side == 'None' else int(side), float(miss),
    [None if k.strip() == 'None' else int(k) for k in streams.split(',')], int(tries))


class Logged:
  def __init__(self, n):
    pass

  def __enter__(self):
    return self

  def __exit__(self, *a):
    return False

  def imap_unordered(self, fn, jobs, chunksize=1):
    for job in jobs:
      yield job, {f: logged[job + (f,)] for f in st.STEPS}


st.Pool = Logged
st.main()
