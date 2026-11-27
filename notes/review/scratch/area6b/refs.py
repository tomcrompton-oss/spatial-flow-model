import ast, os, re, glob, sys
root = '/Users/tom/code'
studies = sorted(os.path.basename(f)[:-3] for f in glob.glob(root+'/studies/*.py') if not f.endswith('__init__.py'))
def imports(path):
  out = set()
  try: tree = ast.parse(open(path).read())
  except Exception as e: return out
  for n in ast.walk(tree):
    if isinstance(n, ast.Import):
      for a in n.names: out.add(a.name)
    elif isinstance(n, ast.ImportFrom):
      if n.module: out.add(n.module)
      if n.module in ('studies',):
        for a in n.names: out.add('studies.'+a.name)
  return out
files = glob.glob(root+'/studies/*.py')+glob.glob(root+'/engine/*.py')+glob.glob(root+'/tests/*.py')+glob.glob(root+'/scripts/*.py')+glob.glob(root+'/viewer/*.py')
imp = {f: imports(f) for f in files}
docs = [f for f in glob.glob(root+'/docs/**/*.md', recursive=True) if '/archive/' not in f]
doctext = {f: open(f).read() for f in docs}
nav = open(root+'/mkdocs.yml').read()
for s in studies:
  by = sorted(os.path.relpath(f, root) for f, i in imp.items() if (s in i or 'studies.'+s in i) and not f.endswith('/'+s+'.py'))
  d = sorted(os.path.relpath(f, root+'/docs') for f, t in doctext.items() if re.search(r'\b'+s+r'\.py', t))
  print('%-22s docs:%-70s importedBy:%s' % (s, ','.join(d) or '-', ','.join(by) or '-'))
# engine modules
print()
for m in sorted(os.path.basename(f)[:-3] for f in glob.glob(root+'/engine/*.py')):
  by = sorted(os.path.relpath(f, root) for f, i in imp.items() if ('engine.'+m in i or m in i) and not f.endswith('engine/'+m+'.py'))
  print('%-20s n=%d %s' % (m, len(by), ','.join(by[:6])))
