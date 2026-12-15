"""stage 4's full runs, carrier by carrier, beside stage 2's: each summary.log's extrapolated angles (uas off general
relativity, at 1 and 10 R_J), their spread over the carriers, and the angles at the finest step.
run: python3 compare_runs.py <stage 4 ellipse folder> <stage 4 circle folder> [<stage 2 folder>]"""
import os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../..'))
STAGE2 = os.path.join(ROOT, 'logs/streamsTurning/streamsTurning_2026-12-15_09-43-21')
LINE = re.compile(r'^\s+(\d+) R_J: ([-+]\d+\.\d+) uas extrapolated \((.*?)\)')


def read(folder):
  """{form: {carrier: {b: (extrapolated, {step: angle})}}}"""
  out, form, carrier = {}, None, None
  for line in open(os.path.join(folder, 'summary.log')):
    if line.startswith('General relativity written'):
      form = 'exact'
    elif line.startswith("One potential's flow model"):
      form = 'flow'
    elif form and line.startswith('  ') and not line.startswith('    '):
      carrier = line.strip()
    m = LINE.match(line)
    if m and form and carrier:
      steps = {float(s): float(a) for a, s in re.findall(r'([-+]\d+\.\d+) at ([\d.]+)', m.group(3))}
      out.setdefault(form, {}).setdefault(carrier, {})[int(m.group(1))] = (float(m.group(2)), steps)
  return out


runs = [('ellipse', read(sys.argv[1])), ('circles', read(sys.argv[2])),
        ('stage 2, circles', read(sys.argv[3] if len(sys.argv) > 3 else STAGE2))]
for form in ('exact', 'flow'):
  print('\n%s form: extrapolated, uas off general relativity at 1 and 10 R_J (at the finest step in brackets)' % form)
  carriers = list(runs[0][1].get(form, {}))
  print('%-64s' % 'carrier' + ''.join('%-36s' % name for name, _ in runs))
  for c in carriers:
    cells = []
    for name, r in runs:
      got = r.get(form, {}).get(c)
      if not got:
        cells.append('%-36s' % '-')
        continue
      fine = min(got[1][1])
      cells.append('%-36s' % ('%+.3f, %+.3f (%+.3f, %+.3f)' % (got[1][0], got[10][0], got[1][1][fine], got[10][1][fine])))
    print('%-64s' % c[:63] + ''.join(cells))
  for name, r in runs:
    rows = r.get(form, {})
    if not rows:
      continue
    first = rows[carriers[0]] if carriers[0] in rows else None
    for b in (1, 10):
      vals = [rows[c][b][0] for c in carriers if c in rows]
      fine = [rows[c][b][1][min(rows[c][b][1])] for c in carriers if c in rows]
      print('  %s, %2d R_J: the carriers span %.3f uas extrapolated (%+.3f to %+.3f), %.3f at the finest step;'
            ' the most any is from the first, %.3f'
            % (name, b, max(vals) - min(vals), min(vals), max(vals), max(fine) - min(fine),
               max(abs(v - first[b][0]) for v in vals)))
