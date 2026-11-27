"""compare a fresh run folder with a published one: files matched with their date-times stripped"""
import sys, os, re, csv, json
STAMP = re.compile(r'_?\d{4}-\d\d-\d\d_\d\d-\d\d-\d\d')
def key(n): return STAMP.sub('', n)
def numbers(path):
  rows = []
  for r in csv.reader(open(path)):
    rows.append(r)
  return rows
def cmpcsv(a, b):
  ra, rb = numbers(a), numbers(b)
  if len(ra) != len(rb): return 'rows %d vs %d' % (len(ra), len(rb))
  worst = 0.0; nd = 0
  for x, y in zip(ra, rb):
    if x == y: continue
    if len(x) != len(y): return 'row widths differ'
    for p, q in zip(x, y):
      if p == q: continue
      try:
        p, q = float(p), float(q)
        rel = abs(p - q)/max(abs(p), abs(q), 1e-300); worst = max(worst, rel); nd += 1
      except ValueError: return 'text differs: %r %r' % (p, q)
  return 'identical' if nd == 0 else '%d cells differ, worst rel %.2e' % (nd, worst)
def cmptext(a, b):
  la = [STAMP.sub('<T>', l) for l in open(a).read().splitlines()]
  lb = [STAMP.sub('<T>', l) for l in open(b).read().splitlines()]
  if la == lb: return 'identical', []
  import difflib
  d = [l for l in difflib.unified_diff(lb, la, 'published', 'fresh', lineterm='', n=0) if not l.startswith(('---', '+++', '@@'))]
  return '%d diff lines (of %d/%d)' % (len(d), len(lb), len(la)), d
fresh, pub = sys.argv[1], sys.argv[2]
fa = {key(n): n for n in os.listdir(fresh)}; fb = {key(n): n for n in os.listdir(pub)}
print('only fresh:', sorted(set(fa) - set(fb))); print('only published:', sorted(set(fb) - set(fa)))
tally = {}
for k in sorted(set(fa) & set(fb)):
  a, b = os.path.join(fresh, fa[k]), os.path.join(pub, fb[k])
  if k.endswith('.csv'): res, d = cmpcsv(a, b), []
  else: res, d = cmptext(a, b)
  kind = 'identical' if res == 'identical' else 'differs'
  tally[kind] = tally.get(kind, 0) + 1
  if res != 'identical':
    print(' ', k, ':', res)
    show = [l for l in d if 'wall' not in l][:int(sys.argv[3]) if len(sys.argv) > 3 else 6]
    for l in show: print('      ', l[:200])
print(tally)
