import ast, glob, os, hashlib, collections
root='/Users/tom/code'
names=collections.defaultdict(list); bodies=collections.defaultdict(list)
for f in sorted(glob.glob(root+'/studies/*.py')+glob.glob(root+'/engine/*.py')):
  src=open(f).read(); tree=ast.parse(src)
  for n in tree.body:
    if isinstance(n,(ast.FunctionDef,ast.ClassDef)):
      names[n.name].append(os.path.relpath(f,root))
      # normalised body dump without docstring
      b=n.body[1:] if (n.body and isinstance(n.body[0],ast.Expr) and isinstance(getattr(n.body[0],'value',None),ast.Constant)) else n.body
      d=''.join(ast.dump(x) for x in b)
      bodies[hashlib.md5(d.encode()).hexdigest()].append((n.name,os.path.relpath(f,root),n.end_lineno-n.lineno+1))
print('--- same top-level name in >1 file')
for k,v in sorted(names.items(), key=lambda kv:-len(kv[1])):
  if len(v)>1: print(len(v),k,' '.join(x.replace('studies/','') for x in v))
print('--- identical bodies')
for k,v in bodies.items():
  if len(v)>1 and v[0][2]>=4: print(v)
# constants
import re
consts=collections.defaultdict(list)
for f in sorted(glob.glob(root+'/studies/*.py')):
  for i,l in enumerate(open(f)):
    m=re.match(r'^([A-Z][A-Z0-9_]*(?:,\s*[A-Z][A-Z0-9_]*)*)\s*=\s*(.+?)(\s*#.*)?$',l)
    if m: consts[m.group(1)+' = '+m.group(2).strip()].append(os.path.basename(f))
print('--- repeated constants')
for k,v in sorted(consts.items(), key=lambda kv:-len(kv[1])):
  if len(v)>2: print(len(v),k[:90],' '.join(v)[:200])
