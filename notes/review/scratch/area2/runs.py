import json,re,os,glob,sys
docs='docs'
runs=set()
for f in glob.glob(docs+'/**/*.md',recursive=True):
    for m in re.finditer(r'player&run=\.\./runs/([^"]+)',open(f).read()):
        runs.add((m.group(1),f))
for r,f in sorted(runs):
    p=os.path.join(docs,"runs",r)
    if not os.path.exists(p): continue
    full=json.load(open(p)); d=os.path.dirname(p)
    prefs=json.load(open(os.path.join(d,full['preferences'])))['preferences']
    cfg=json.load(open(os.path.join(d,full['config'])))
    sels=set(); names=[]
    for res in cfg['results']:
        for s in res.get('selection',[]): sels.add(tuple(s))
        names.append(re.sub(r'_\d{4}-.*','',res['relative'])+('' if res.get('visible',True) else '(hidden)'))
    print(f"{r} [{f[5:]}]\n   mode={prefs.get('mode')} legend={prefs.get('showPathLegend')} flow={prefs.get('showFlow')} units={prefs.get('units')} sel={sorted(sels)} bg={cfg.get('background')}\n   results({len(names)}): {', '.join(names)[:300]}")
    extra={k:v for k,v in prefs.items() if k not in('mode','showPathLegend','showFlow','equalAspect','showTimeMarks','showMarkers','showBodies','showFieldKey')}
    if extra: print('   prefs+',extra)
