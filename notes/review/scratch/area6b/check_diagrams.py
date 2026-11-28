import sys, os, glob, re, time
sys.path.insert(0, '/Users/tom/code/scripts'); sys.dont_write_bytecode = True
import draw_diagrams as d
root = '/Users/tom/code'
same = diff = missing = 0; bad = []
t0 = time.time()
for name, make in d.DIAGRAMS.items():
  try:
    W, H, shapes = make()
    svg = d.Drawing(d.CHOSEN, seed=name).svg(W, H, shapes, name)
  except Exception as e:
    bad.append((name, 'ERROR %r' % e)); continue
  path = os.path.join(d.FOLDER.get(name, d.OUT), name + '.svg')
  if not os.path.exists(path): missing += 1; bad.append((name, 'no file ' + os.path.relpath(path, root))); continue
  if open(path).read() == svg: same += 1
  else: diff += 1; bad.append((name, 'DIFFERS from ' + os.path.relpath(path, root)))
print('diagrams', len(d.DIAGRAMS), 'same', same, 'differ', diff, 'missing', missing, 'secs %.1f' % (time.time() - t0))
for b in bad: print(' ', b)
# which svgs on disk are not drawn by the script; which are not used by any page
made = {os.path.join(d.FOLDER.get(n, d.OUT), n + '.svg') for n in d.DIAGRAMS}
svgs = [f for f in glob.glob(root + '/docs/**/*.svg', recursive=True) if '/archive/' not in f]
md = ''.join(open(f).read() for f in glob.glob(root + '/docs/**/*.md', recursive=True) if '/archive/' not in f)
print('svgs on disk', len(svgs))
for f in sorted(svgs):
  notes = []
  if f not in made: notes.append('not drawn by draw_diagrams (CHOSEN)')
  if os.path.basename(f) not in md: notes.append('not used in any page')
  if notes: print(' ', os.path.relpath(f, root), '|', '; '.join(notes))
fn = [n for n in dir(d) if callable(getattr(d, n)) and getattr(getattr(d, n), '__module__', '') == 'draw_diagrams']
