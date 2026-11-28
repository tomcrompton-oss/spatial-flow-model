import ast, glob, os, re
root='/Users/tom/code'
files=[f for d in ('engine','studies','tests','scripts','viewer') for f in glob.glob('%s/%s/*.py'%(root,d))]
src={f:open(f).read() for f in files}
alltext='\n'.join(src.values())
def count(name): return len(re.findall(r'(?<![A-Za-z0-9_])'+re.escape(name)+r'(?![A-Za-z0-9_])', alltext))
for d in ('engine','studies','scripts'):
  print('=====',d)
  for f in sorted(glob.glob('%s/%s/*.py'%(root,d))):
    tree=ast.parse(src[f]); out=[]
    for n in tree.body:
      if isinstance(n,(ast.FunctionDef,ast.ClassDef)):
        if n.name=='main': continue
        c=count(n.name)
        if c<=1: out.append('%s(%d lines)'%(n.name,n.end_lineno-n.lineno+1))
        if isinstance(n,ast.ClassDef):
          for m in n.body:
            if isinstance(m,ast.FunctionDef) and not m.name.startswith('__'):
              if count(m.name)<=1: out.append('%s.%s(%d)'%(n.name,m.name,m.end_lineno-m.lineno+1))
      elif isinstance(n,ast.Assign) and d!='scripts':
        for t in n.targets:
          if isinstance(t,ast.Name) and t.id.isupper() and count(t.id)<=1: out.append(t.id)
    if out: print(os.path.basename(f)+':', ', '.join(out))
