import json,os,glob,re
bad=0;n=0; used=set()
# which full.json are referenced by pages
refs=set()
for md in glob.glob('docs/**/*.md',recursive=True):
    for m in re.finditer(r'run=\.\./runs/([^)"\s]+)',open(md).read()):
        refs.add('docs/runs/'+m.group(1))
allfull=set(glob.glob('docs/runs/*/*.full.json'))
print('referenced',len(refs),'existing full',len(allfull))
print('referenced but missing:',sorted(refs-allfull))
print('published but not referenced:',sorted(allfull-refs))
for f in sorted(allfull):
    d=json.load(open(f)); base=os.path.dirname(f)
    for key in ('preferences','config','backgrounds'):
        v=d.get(key)
        if v:
            if not os.path.exists(os.path.join(base,v)): print('MISSING',f,key,v); bad+=1
    extra=[k for k in d if k not in('kind','version','preferences','config','backgrounds')]
    if extra: print(f,'extra keys',extra)
    c=d.get('config')
    if c and os.path.exists(os.path.join(base,c)):
        cfg=json.load(open(os.path.join(base,c)))
        for r in cfg.get('results',[]):
            n+=1
            rp=os.path.join(base,r['relative'])
            if not os.path.exists(rp): print('MISSING CSV',f,r['relative']); bad+=1
            else:
                used.add(os.path.normpath(rp))
                if os.path.getsize(rp)<50: print('TINY',rp)
print('results',n,'bad',bad)
allcsv=set(os.path.normpath(p) for p in glob.glob('docs/runs/**/*.csv',recursive=True))
print('csv total',len(allcsv),'unused',len(allcsv-used))
for p in sorted(allcsv-used)[:40]: print('  unused',p)
# dirs with no full.json
for d in sorted(glob.glob('docs/runs/*')):
    if not glob.glob(d+'/*.full.json'): print('no full.json in',d, os.listdir(d)[:6])
import subprocess
print(subprocess.run('du -sh docs/runs; du -sh docs/runs/* | sort -h | tail -5',shell=True,capture_output=True,text=True).stdout)
