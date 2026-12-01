"""
the studio: the browser viewer with what needs this computer - opening the runs in logs/, saving and loading view
configs, and setting up and running simulations (studies/run_study.py, each in its own process)

run from the project folder:   python3 scripts/studio.py [--port 8770] [--no-browser]
then the studio is at http://localhost:8770/web/index.html?studio (opened in the browser unless --no-browser)

the server listens on this computer only (127.0.0.1). it serves the project's files, and answers /api/:
  GET  /api/studio                  that the studio is here, and where it keeps things
  GET  /api/runs                    the views that can be opened: every .full.json under logs/ and configs/
  POST /api/save   {path, text}     write a file under logs/ or configs/ (a view config the studio saved)
  GET  /api/sims                    the sims started from a viewer (logs/.sims/), newest first
  POST /api/sim/estimate {config}   how long a sim would take (studies/run_study.py's estimate)
  POST /api/sim/start    {config}   start a sim in its own process: it carries on if the studio is closed
  POST /api/sim/cancel   {id}       stop a sim, or a study
  GET  /api/studies                 the study files in studies/, each with its description
  GET  /api/study?file=<name>       a study file's named studies and their parameters (the files run by studies/cli.py)
  POST /api/study/start {file, study, params, args}   run a study file in its own process
  GET  /api/tail?path=<csv>&from=<byte>   a file's whole lines from a byte on, and where the next read starts: a
                                    running sim's new rows, without reading again the ones already drawn
  POST /api/background {logs}       a background worked out live from the runs' logs, for runs without a backgrounds
                                    file: the bodies and the flow's direction each log names (as
                                    scripts/convert_backgrounds.py rebuilds them), on a grid sized to the run's paths;
                                    kept in logs/.studio/backgrounds/, so the same runs are quick the next time
a finished sim's csv gets a view (<run>.full.json, .config.json and .prefs.json beside it), so it opens like any run.
a study runs under this script (--wrap), which keeps its status file up to date and, when it ends, lists the views it
wrote; its output, and that of any workers it starts, goes to logs/.sims/<id>.out.txt. Cancel stops all of them

POST requests must carry the header X-Studio: 1. a page from another site can't add it without the server agreeing
first (which it never does), so only the studio's own page can write files or start runs
"""
import argparse
import ast
import glob
import hashlib
import json
import math
import os
import re
import shlex
import signal
import subprocess
import sys
import threading
import time
import webbrowser
from datetime import datetime
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS = os.path.join(ROOT, 'logs')
CONFIGS = os.path.join(ROOT, 'configs')
SIMS = os.path.join(LOGS, '.sims')   #the desktop viewer's Sim tab keeps its runs' status files here too
STUDIES = os.path.join(ROOT, 'studies')
READABLE = (LOGS, os.path.join(ROOT, 'docs', 'runs'))   #where the runs a background is worked out for may be
BACKGROUNDS = os.path.join(LOGS, '.studio', 'backgrounds')
NOT_STUDIES = {'__init__.py', 'cli.py', 'run_study.py'}   #helpers, and the sims' runner (the Sim menu's New sim)
WRITABLE = (LOGS, CONFIGS)
sys.path.insert(0, ROOT)


def inside(path, folders):
  """the absolute path, if it is inside one of the folders; else None"""
  full = os.path.realpath(os.path.join(ROOT, path))
  return full if any(full == f or full.startswith(f + os.sep) for f in map(os.path.realpath, folders)) else None


def relative(path):
  return os.path.relpath(path, ROOT).replace(os.sep, '/')


def runs():
  """every view that can be opened, newest first: [{path, folder, name, modified}]"""
  found = []
  for top in (LOGS, CONFIGS):
    for path in glob.glob(os.path.join(top, '**', '*.full.json'), recursive=True):
      if os.sep + '.sims' + os.sep in path:
        continue
      found.append({'path': relative(path), 'folder': relative(os.path.dirname(path)),
                    'name': os.path.basename(path)[:-len('.full.json')], 'modified': os.path.getmtime(path)})
  return sorted(found, key=lambda r: -r['modified'])


def readJson(path, default=None):
  try:
    with open(path) as f:
      return json.load(f)
  except (OSError, ValueError):
    return default


def writeJson(path, doc):
  os.makedirs(os.path.dirname(path), exist_ok=True)
  tmp = path + '.tmp'
  with open(tmp, 'w') as f:
    json.dump(doc, f, indent=2)
  os.replace(tmp, path)


def alive(pid):
  try:
    os.kill(pid, 0)
    return True
  except (OSError, TypeError):
    return False


def giveView(csv):
  """a view beside a finished sim's csv, so it opens like any run: <run>.full.json naming a config and preferences"""
  base = csv[:-len('.csv')]
  if os.path.exists(base + '.full.json'):
    return base + '.full.json'
  name = os.path.basename(base)
  writeJson(base + '.prefs.json', {'kind': 'preferences', 'version': 1, 'preferences': {}})
  writeJson(base + '.config.json', {'kind': 'config', 'version': 1, 'results': [{'relative': name + '.csv', 'visible': True}],
                                    'selected': None, 'background': None, 'timeInterval': ''})
  writeJson(base + '.full.json', {'kind': 'full', 'version': 1, 'preferences': name + '.prefs.json', 'config': name + '.config.json'})
  when = os.path.getmtime(csv)   #dated as the run is, so it sorts with it, not as new
  for ext in ('.prefs.json', '.config.json', '.full.json'):
    os.utime(base + ext, (when, when))
  return base + '.full.json'


def sims():
  """the sims started from a viewer, newest first, each with its state; a finished one's view made if it has none"""
  out = []
  for path in glob.glob(os.path.join(SIMS, '*.status.json')):
    status = readJson(path, {})
    status['id'] = os.path.basename(path)[:-len('.status.json')]
    if status.get('state') in ('starting', 'running') and status.get('pid') and not alive(status['pid']):
      status['state'] = 'failed'   #it stopped without saying so
      status.setdefault('error', 'the run stopped unexpectedly: see %s.out.txt' % status['id'])
    if status.get('kind') == 'study' and status.get('state') in ('starting', 'running', 'failed'):
      status['last'] = lastLine(os.path.join(SIMS, status['id'] + '.out.txt'))
    if status.get('state') == 'done' and status.get('file') and os.path.exists(status['file']):
      status['view'] = relative(giveView(status['file']))
    if status.get('file') and os.path.isabs(status['file']):
      status['file'] = relative(status['file'])   #a running sim's csv too, so the studio can draw it as it goes
    out.append(status)
  return sorted(out, key=lambda s: -(s.get('started') or 0))


def lastLine(path):
  """the last line a run printed (a progress bar's last state, if it redraws one line)"""
  try:
    with open(path, 'rb') as f:
      f.seek(max(0, os.path.getsize(path) - 4000))
      text = f.read().decode('utf-8', 'replace')
  except OSError:
    return ''
  lines = [l.strip() for l in re.split(r'[\r\n]+', text) if l.strip()]
  return lines[-1][:300] if lines else ''


def studyFiles():
  """the study files, each with its description (its docstring, read without running it)"""
  out = []
  for path in sorted(glob.glob(os.path.join(STUDIES, '*.py'))):
    name = os.path.basename(path)
    if name in NOT_STUDIES:
      continue
    with open(path) as f:
      source = f.read()
    try:
      doc = ast.get_docstring(ast.parse(source)) or ''
    except SyntaxError:
      doc = ''
    out.append({'file': name, 'doc': doc, 'named': 'from studies.cli import main' in source})
  return out


def studyDetail(name):
  """a study file's named studies (studies/cli.py's listjson), or none if it runs as a whole"""
  study = next((s for s in studyFiles() if s['file'] == name), None)
  if study is None:
    raise ValueError('no study file %s' % name)
  if not study['named']:
    return {'file': name, 'studies': None}
  done = subprocess.run([sys.executable, os.path.join(STUDIES, name), 'listjson'], cwd=ROOT, capture_output=True,
                        text=True, timeout=120, env=dict(os.environ, PYTHONPATH=ROOT))
  if done.returncode:
    raise ValueError('could not list the studies in %s: %s' % (name, done.stderr.strip().split('\n')[-1]))
  return {'file': name, 'studies': json.loads(done.stdout)}


def startStudy(doc):
  """run a study file in its own process group, under --wrap, which keeps its status file up to date"""
  name = doc.get('file')
  study = next((s for s in studyFiles() if s['file'] == name), None)
  if study is None:
    raise ValueError('choose a study file')
  command = [sys.executable, '-u', os.path.join(STUDIES, name)]
  if study['named']:
    which = doc.get('study')
    if not which or not re.fullmatch(r'\w+', which):
      raise ValueError('choose one of the studies in %s' % name)
    command.append(which)
    for key, value in (doc.get('params') or {}).items():
      if not re.fullmatch(r'\w+', key):
        raise ValueError('no parameter %r' % key)
      if str(value).strip():
        command += ['--' + key, str(value).strip()]
  try:
    command += shlex.split(doc.get('args') or '')
  except ValueError as e:
    raise ValueError('the arguments: %s' % e)
  os.makedirs(SIMS, exist_ok=True)
  run = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
  while os.path.exists(os.path.join(SIMS, run + '.status.json')):
    run += 'b'
  base = os.path.join(SIMS, run)
  label = name[:-3] + (' ' + doc['study'] if study['named'] else '')
  writeJson(base + '.status.json', {'kind': 'study', 'name': label, 'command': ' '.join(shlex.quote(c) for c in ['studies/' + name] + command[3:]),
                                    'state': 'starting', 'started': time.time()})
  with open(base + '.out.txt', 'w') as out:
    subprocess.Popen([sys.executable, os.path.abspath(__file__), '--wrap', base + '.status.json', '--'] + command, cwd=ROOT,
                     stdout=out, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, start_new_session=True,
                     env=dict(os.environ, PYTHONPATH=ROOT))
  return {'id': run}


def wrap(statusPath, command):
  """run a study, keeping its status file up to date: running, then done (with the views it wrote), failed or
  cancelled. this process leads the study's process group, so Cancel stops the study and any workers it started"""
  status = readJson(statusPath, {})
  started = status.get('started') or time.time()
  cancelled = []
  def stop(signum, frame):
    cancelled.append(True)
  signal.signal(signal.SIGTERM, stop)
  status.update(pid=os.getpid(), group=os.getpgid(0), state='running')
  writeJson(statusPath, status)
  child = subprocess.Popen(command, cwd=ROOT)
  while True:
    try:
      code = child.wait()
      break
    except InterruptedError:
      continue
  status = readJson(statusPath, status)
  status['finished'] = time.time()
  if cancelled:
    status['state'] = 'cancelled'
  elif code:
    status.update(state='failed', error=lastLine(statusPath.replace('.status.json', '.out.txt')) or 'it stopped with code %d' % code)
  else:
    views = [r['path'] for r in runs() if r['modified'] >= started - 1]
    #an older study writes csvs and no view: one view of every new csv that no new view's folder holds
    covered = {os.path.dirname(os.path.join(ROOT, v)) for v in views}
    loose = sorted(p for p in glob.glob(os.path.join(LOGS, '**', '*.csv'), recursive=True)
                   if os.path.getmtime(p) >= started - 1 and os.sep + '.sims' + os.sep not in p
                   and os.path.dirname(p) not in covered and not os.path.basename(p).startswith('background_'))
    if loose:
      base = statusPath[:-len('.status.json')]
      name = os.path.basename(base)
      writeJson(base + '.prefs.json', {'kind': 'preferences', 'version': 1, 'preferences': {}})
      writeJson(base + '.config.json', {'kind': 'config', 'version': 1, 'selected': None, 'background': None, 'timeInterval': '',
                                        'results': [{'relative': os.path.relpath(p, SIMS).replace(os.sep, '/'), 'visible': True} for p in loose]})
      writeJson(base + '.full.json', {'kind': 'full', 'version': 1, 'preferences': name + '.prefs.json', 'config': name + '.config.json'})
      views.append(relative(base + '.full.json'))
    status.update(state='done', views=views)
  writeJson(statusPath, status)


def tail(path, start):
  """a file's whole lines from byte start on (a line still being written is left for the next read)"""
  full = inside(path, READABLE)
  if not full:
    raise ValueError('not a run file: %s' % path)
  with open(full, 'rb') as f:
    f.seek(max(0, int(start)))
    data = f.read()
  end = data.rfind(b'\n') + 1
  return {'text': data[:end].decode('utf-8', 'replace'), 'next': max(0, int(start)) + end, 'size': os.path.getsize(full)}


def extent(csv):
  """the box the run's x / y paths cover (pos_x and pos_y), or None"""
  box = [math.inf, -math.inf, math.inf, -math.inf]
  try:
    with open(csv) as f:
      header = None
      for line in f:
        if not line.strip() or line.lstrip().startswith('#'):
          continue
        cells = line.split(',')
        if header is None:
          header = [c.strip() for c in cells]
          if 'pos_x' not in header or 'pos_y' not in header:
            return None
          ix, iy = header.index('pos_x'), header.index('pos_y')
          continue
        try:
          x, y = float(cells[ix]), float(cells[iy])
        except (ValueError, IndexError):
          continue
        if math.isfinite(x) and math.isfinite(y):
          box = [min(box[0], x), max(box[1], x), min(box[2], y), max(box[3], y)]
  except OSError:
    return None
  return box if box[0] <= box[1] else None


def liveBackground(logs):
  """
  a backgrounds file (engine/backgrounds.py) for runs that have none: each log's steady flow, rebuilt from the bodies
  and the flow's direction it names (scripts/convert_backgrounds.py's calcFor), on a polar grid round the bodies sized
  to the paths of the results that share it. one background for each different flow. returns its text, or None if no
  log names a flow this can rebuild
  """
  sys.path.insert(0, os.path.join(ROOT, 'scripts'))
  from convert_backgrounds import calcFor, BODY
  from engine.backgrounds import Backgrounds, steadyBackground, describeFlow
  groups = {}
  for path in logs:
    full = inside(path, READABLE)
    if not full or not full.endswith('.log'):
      raise ValueError('not a run log: %s' % path)
    try:
      with open(full) as f:
        text = f.read()
    except OSError:
      continue
    bodies = tuple(BODY.findall(text))
    direction = (re.search(r'^flow direction: (.+)$', text, re.M) or [None, ''])[1]
    shear = 'through u = (0, -k x)' in text or 'through the same flow' in text
    if not bodies and not shear:
      continue
    box = extent(full[:-4] + '.csv')
    key = (bodies, direction, shear)
    if key not in groups:
      groups[key] = [text, box]
    elif box:
      old = groups[key][1] or box
      groups[key][1] = [min(old[0], box[0]), max(old[1], box[1]), min(old[2], box[2]), max(old[3], box[3])]
  if not groups:
    return None
  sign = hashlib.sha1(json.dumps(sorted([list(k[0]), k[1], k[2], [float('%.3g' % v) for v in (b or [])]]
                                        for k, (t, b) in groups.items())).encode()).hexdigest()[:16]
  cached = os.path.join(BACKGROUNDS, sign + '.backgrounds.json')
  if os.path.exists(cached):
    with open(cached) as f:
      return f.read()
  bg = Backgrounds()
  made = 0
  for n, (key, (text, box)) in enumerate(groups.items(), 1):
    calc = calcFor(text)
    if calc is None:
      continue
    bodies = getattr(calc, 'bodies', None) or []
    if not box:   #no x / y paths: a box round the bodies
      xs = [b.x for b in bodies] or [0.0]
      ys = [b.y for b in bodies] or [0.0]
      size = max(max(xs) - min(xs), max(ys) - min(ys), 1e3*max([b.GM for b in bodies] or [1.0])/9e16)
      box = [min(xs) - size, max(xs) + size, min(ys) - size, max(ys) + size]
    if box[1] - box[0] <= 0 and box[3] - box[2] <= 0:
      box = [box[0] - 1.0, box[1] + 1.0, box[2] - 1.0, box[3] + 1.0]
    name = 'the flow' if len(groups) == 1 else 'the flow (%d of %d)' % (n, len(groups))
    import numpy as np
    with np.errstate(all='ignore'):   #a point at a body's centre has no flow: it is left out, not worth a warning
      steadyBackground(bg, calc, tuple(box), name, describeFlow(calc) + ' Worked out by the studio from the run\'s log.')
    made += 1
  if not made:
    return None
  os.makedirs(BACKGROUNDS, exist_ok=True)
  bg.write(cached)
  with open(cached) as f:
    return f.read()


def checkConfig(cfg):
  """a sim's config as studies/run_study.py takes it, or a ValueError saying what is wrong"""
  import engine.flow as flow
  if not isinstance(cfg, dict):
    raise ValueError('no config')
  name = re.sub(r'[^\w.-]+', '_', str(cfg.get('name', '')).strip()) or 'sim'
  if cfg.get('calculator') not in flow.CALCULATORS:
    raise ValueError('choose a calculator')
  bodies = cfg.get('bodies') or []
  if not bodies:
    raise ValueError('add at least one body')
  def number(v, what):
    try:
      x = float(v)
    except (TypeError, ValueError):
      raise ValueError('%s is not a number' % what)
    if x != x or abs(x) == float('inf'):
      raise ValueError('%s is not a number' % what)
    return x
  out ={'name': name, 'calculator': cfg['calculator'],
         'bodies': [{'mass': number(b.get('mass'), 'a body\'s mass'), 'x': number(b.get('x', 0), 'a body\'s x'),
                     'y': number(b.get('y', 0), 'a body\'s y'), 'black': bool(b.get('black', True)),
                     'spin': number(b.get('spin', 0), 'a body\'s spin')} for b in bodies],
         'position': [number(v, 'the start') for v in cfg.get('position', [])],
         'velocity': [number(v, 'the velocity') for v in cfg.get('velocity', [])],
         'dt': number(cfg.get('dt'), 'dt'), 'every': number(cfg.get('every'), 'the row interval')}
  if len(out['position']) != 2 or len(out['velocity']) != 2:
    raise ValueError('the start and the velocity each need x and y')
  if out['dt'] <= 0 or out['every'] <= 0:
    raise ValueError('dt and the row interval must be more than 0')
  if cfg.get('stepFraction'):
    out['stepFraction'] = number(cfg['stepFraction'], 'the step fraction')
  ends = cfg.get('end')
  ends = ends if isinstance(ends, list) else [ends]
  kinds = ('time', 'properTime', 'min', 'max', 'orbits')
  out['end'] = [{'kind': e['kind'], 'value': number(e.get('value'), 'an end condition\'s value')}
                for e in ends if isinstance(e, dict) and e.get('kind') in kinds]
  if not out['end']:
    raise ValueError('choose an end condition')
  if len(out['end']) == 1:
    out['end'] = out['end'][0]
  return out


def estimate(cfg):
  import studies.run_study as simrun
  steps, seconds, how = simrun.estimate(cfg)
  return {'steps': steps, 'seconds': seconds, 'how': how}


def start(cfg):
  os.makedirs(SIMS, exist_ok=True)
  run = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
  base = os.path.join(SIMS, run)
  while os.path.exists(base + '.status.json'):   #two in one second
    run += 'b'
    base = os.path.join(SIMS, run)
  writeJson(base + '.config.json', cfg)
  writeJson(base + '.status.json', {'name': cfg['name'], 'state': 'starting', 'progress': 0.0, 'started': time.time(),
                                    'collected': False})
  with open(base + '.out.txt', 'w') as out:
    #its own session and no pipes back, so stopping the studio doesn't stop the run
    subprocess.Popen([sys.executable, '-u', os.path.join(ROOT, 'studies', 'run_study.py'), base + '.config.json',
                      '--status', base + '.status.json'], cwd=ROOT, stdout=out, stderr=subprocess.STDOUT,
                     stdin=subprocess.DEVNULL, start_new_session=True)
  return {'id': run}


def cancel(run):
  if not re.fullmatch(r'[\w-]+', run or ''):
    raise ValueError('no such sim')
  path = os.path.join(SIMS, run + '.status.json')
  status = readJson(path)
  if status is None:
    raise ValueError('no such sim')
  if status.get('state') in ('starting', 'running') and status.get('group') and alive(status.get('pid')):
    os.killpg(status['group'], signal.SIGTERM)   #a study, its wrapper and any workers it started
  elif status.get('state') in ('starting', 'running') and status.get('pid') and alive(status['pid']):
    os.kill(status['pid'], signal.SIGTERM)   #run_study.py marks itself cancelled
  elif status.get('state') in ('starting', 'running'):
    status['state'] = 'cancelled'
    writeJson(path, status)
  return {'ok': True}


class Handler(SimpleHTTPRequestHandler):
  def __init__(self, *args, **kwargs):
    super().__init__(*args, directory=ROOT, **kwargs)

  def log_message(self, format, *args):
    #only what changes something (starting or cancelling a run, saving) and what goes wrong: the files are many, and
    #the page asks how the runs are going every second while one runs
    quiet = self.command == 'GET' and (not self.path.startswith('/api/') or self.path.startswith(('/api/sims', '/api/tail')))
    if quiet and not (len(args) > 1 and str(args[1]).startswith(('4', '5'))):
      return
    super().log_message(format, *args)

  def end_headers(self):
    self.send_header('Cache-Control', 'no-store')   #the viewer and the runs change while the studio is open
    super().end_headers()

  def reply(self, doc, code=200):
    body = json.dumps(doc).encode()
    self.send_response(code)
    self.send_header('Content-Type', 'application/json')
    self.send_header('Content-Length', str(len(body)))
    self.end_headers()
    self.wfile.write(body)

  def do_GET(self):
    path = urlparse(self.path).path
    if not path.startswith('/api/'):
      return super().do_GET()
    try:
      if path == '/api/studio':
        return self.reply({'studio': True, 'logs': relative(LOGS), 'configs': relative(CONFIGS)})
      if path == '/api/runs':
        return self.reply({'runs': runs()})
      if path == '/api/sims':
        return self.reply({'sims': sims()})
      if path == '/api/studies':
        return self.reply({'studies': studyFiles()})
      if path == '/api/study':
        return self.reply(studyDetail((parse_qs(urlparse(self.path).query).get('file') or [''])[0]))
      if path == '/api/tail':
        query = parse_qs(urlparse(self.path).query)
        return self.reply(tail((query.get('path') or [''])[0], (query.get('from') or ['0'])[0]))
      if path == '/api/calculators':
        import engine.flow as flow
        return self.reply({'calculators': list(flow.CALCULATORS)})
      return self.reply({'error': 'no such request'}, 404)
    except ValueError as e:
      return self.reply({'error': str(e)}, 400)
    except Exception as e:
      return self.reply({'error': str(e)}, 500)

  def do_POST(self):
    path = urlparse(self.path).path
    if self.headers.get('X-Studio') != '1':
      return self.reply({'error': 'not from the studio'}, 403)
    try:
      length = int(self.headers.get('Content-Length') or 0)
      doc = json.loads(self.rfile.read(length) or b'{}')
      if path == '/api/save':
        target = inside(doc.get('path', ''), WRITABLE)
        if not target or not target.endswith('.json'):
          return self.reply({'error': 'the studio saves only .json files under logs/ or configs/'}, 400)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, 'w') as f:
          f.write(doc.get('text', ''))
        return self.reply({'path': relative(target)})
      if path == '/api/sim/estimate':
        return self.reply(estimate(checkConfig(doc.get('config'))))
      if path == '/api/sim/start':
        return self.reply(start(checkConfig(doc.get('config'))))
      if path == '/api/background':
        return self.reply({'text': liveBackground(doc.get('logs') or [])})
      if path == '/api/study/start':
        return self.reply(startStudy(doc))
      if path == '/api/sim/cancel':
        return self.reply(cancel(doc.get('id')))
      return self.reply({'error': 'no such request'}, 404)
    except ValueError as e:
      return self.reply({'error': str(e)}, 400)
    except Exception as e:
      return self.reply({'error': '%s: %s' % (type(e).__name__, e)}, 500)


def main():
  if len(sys.argv) > 3 and sys.argv[1] == '--wrap' and sys.argv[3] == '--':
    return wrap(sys.argv[2], sys.argv[4:])
  parser = argparse.ArgumentParser(description='the studio: the browser viewer, with saving and running sims')
  parser.add_argument('--port', type=int, default=8770)
  parser.add_argument('--no-browser', action='store_true', help="don't open the studio in the browser")
  args = parser.parse_args()
  server = ThreadingHTTPServer(('127.0.0.1', args.port), Handler)
  url = 'http://localhost:%d/web/index.html?studio' % args.port
  print('the studio is at', url, '(Ctrl+C to stop it; sims that are running carry on)', flush=True)
  if not args.no_browser:
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
  try:
    server.serve_forever()
  except KeyboardInterrupt:
    pass


if __name__ == '__main__':
  main()
