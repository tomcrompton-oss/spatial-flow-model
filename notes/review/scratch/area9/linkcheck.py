import os,re,sys,json,urllib.parse
from html.parser import HTMLParser
site='notes/review/scratch/area9/site'
class P(HTMLParser):
    def __init__(s):
        super().__init__(); s.links=[]; s.ids=set(); s.inart=0
    def handle_starttag(s,tag,attrs):
        a=dict(attrs)
        if 'id' in a: s.ids.add(a['id'])
        if tag=='a' and 'name' in a: s.ids.add(a['name'])
        for k in ('href','src'):
            if k in a and a[k] is not None: s.links.append((tag,k,a[k]))
pages={}
for root,d,f in os.walk(site):
    for fn in f:
        if fn.endswith('.html'):
            p=os.path.join(root,fn)
            if '/viewer/' in p: continue
            h=P(); h.feed(open(p,encoding='utf8').read()); pages[p]=h
bad=0; nplayers=0
for p,h in sorted(pages.items()):
    for tag,k,u in h.links:
        if re.match(r'^(https?:|mailto:|data:|javascript:|//)',u): continue
        pr=urllib.parse.urlsplit(u)
        path=urllib.parse.unquote(pr.path)
        if path=='' : tgt=p
        else:
            tgt=os.path.normpath(os.path.join(os.path.dirname(p),path))
            if os.path.isdir(tgt): tgt=os.path.join(tgt,'index.html')
        if not os.path.exists(tgt):
            print('MISSING',p[len(site):],tag,u); bad+=1; continue
        if pr.fragment and tgt in pages:
            if urllib.parse.unquote(pr.fragment) not in pages[tgt].ids:
                print('BAD ANCHOR',p[len(site):],u); bad+=1
        if 'viewer/index.html' in path:
            q=urllib.parse.parse_qs(pr.query,keep_blank_values=True)
            run=q.get('run',[None])[0]
            if tag=='iframe': nplayers+=1
            if not run: print('NO RUN',p,u); bad+=1; continue
            rp=os.path.normpath(os.path.join(os.path.dirname(tgt),run))
            if not os.path.exists(rp): print('MISSING RUN',p[len(site):],u); bad+=1
print('pages',len(pages),'bad',bad,'players',nplayers)
