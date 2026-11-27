import csv, importlib
import rows1, rows2
rows = rows1.rows + rows2.rows
with open('/Users/tom/code/notes/review/claims-a.csv', 'w', newline='') as f:
  w = csv.writer(f, quoting=csv.QUOTE_MINIMAL)
  w.writerow(['page', 'line', 'claim', 'source', 'verdict', 'checked by', 'note'])
  for r in rows:
    assert len(r) == 7 and r[4] in ('supported', 'overstated', 'unsupported', 'contradicted') and r[5] in ('rerun', 'read'), r
    w.writerow(r)
from collections import Counter
print(len(rows), Counter(r[4] for r in rows), Counter(r[5] for r in rows))
