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
  POST /api/sim/cancel   {id}       stop a sim
a finished sim's csv gets a view (<run>.full.json, .config.json and .prefs.json beside it), so it opens like any run

POST requests must carry the header X-Studio: 1. a page from another site can't add it without the server agreeing
first (which it never does), so only the studio's own page can write files or start runs
"""
import argparse
import glob
import json
import os
import re
import signal
import subprocess
import sys
import threading
import time
import webbrowser
from datetime import datetime
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS = os.path.join(ROOT, 'logs')
CONFIGS = os.path.join(ROOT, 'configs')
SIMS = os.path.join(LOGS, '.sims')   #the desktop viewer's Sim tab keeps its runs' status files here too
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
    if status.get('state') == 'done' and status.get('file') and os.path.exists(status['file']):
      status['view'] = relative(giveView(status['file']))
      status['file'] = relative(status['file'])
    out.append(status)
  return sorted(out, key=lambda s: -(s.get('started') or 0))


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
  if status.get('state') in ('starting', 'running') and status.get('pid') and alive(status['pid']):
    os.kill(status['pid'], signal.SIGTERM)   #run_study.py marks itself cancelled
  elif status.get('state') in ('starting', 'running'):
    status['state'] = 'cancelled'
    writeJson(path, status)
  return {'ok': True}


class Handler(SimpleHTTPRequestHandler):
  def __init__(self, *args, **kwargs):
    super().__init__(*args, directory=ROOT, **kwargs)

  def log_message(self, format, *args):
    if not self.path.startswith('/api/'):   #the files are many; the api is what is worth seeing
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
      if path == '/api/calculators':
        import engine.flow as flow
        return self.reply({'calculators': list(flow.CALCULATORS)})
      return self.reply({'error': 'no such request'}, 404)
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
      if path == '/api/sim/cancel':
        return self.reply(cancel(doc.get('id')))
      return self.reply({'error': 'no such request'}, 404)
    except ValueError as e:
      return self.reply({'error': str(e)}, 400)
    except Exception as e:
      return self.reply({'error': '%s: %s' % (type(e).__name__, e)}, 500)


def main():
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
