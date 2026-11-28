import os, re, glob, time, datetime, collections
root='/Users/tom/code/logs'
STAMP=re.compile(r'(\d{4}-\d\d-\d\d_\d\d-\d\d-\d\d)')
rows=[]
for study in sorted(os.listdir(root)):
  d=os.path.join(root,study)
  if not os.path.isdir(d): continue
  for run in sorted(os.listdir(d)):
    p=os.path.join(d,run)
    m=STAMP.search(run)
    if not m: continue
    start=time.mktime(datetime.datetime.strptime(m.group(1),'%Y-%m-%d_%H-%M-%S').timetuple())
    if os.path.isdir(p):
      mt=[os.path.getmtime(os.path.join(p,f)) for f in os.listdir(p)]
      if not mt: continue
      end=max(mt)
    else: end=os.path.getmtime(p)
    rows.append((study,run,end-start))
best=collections.defaultdict(list)
for s,r,dur in rows:
  key=s+'/'+STAMP.sub('',r).rstrip('_').replace('.csv','').replace('.log','')
  best[key].append(dur)
out=sorted(((max(v),sorted(v)[len(v)//2],len(v),k) for k,v in best.items()), reverse=True)
for mx,med,n,k in out[:45]: print('%8.0f s max %8.0f s median  n=%-3d %s'%(mx,med,n,k))
