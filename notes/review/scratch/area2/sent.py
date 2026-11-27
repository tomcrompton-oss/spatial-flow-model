import re,glob,sys
skip={'index.md','preface.md','conclusion/index.md','appendix-b/index.md'}
files=[f for f in sorted(glob.glob('docs/**/*.md',recursive=True)) if f[5:] not in skip]
long=[];nest=[];alts=[]
for f in files:
    lines=open(f).read().split('\n')
    # build paragraphs with starting line
    para=[];start=0;incode=False
    def flush():
        global para
        if not para: return
        text=' '.join(para)
        if text.lstrip().startswith(('|','$$','<iframe','![','```','#')): para=[];return
        t=re.sub(r'\$[^$]*\$','MATH',text); t=re.sub(r'\[([^\]]*)\]\([^)]*\)',r'\1',t)
        for s in re.split(r'(?<=[.?!])\s+(?=[A-Z("*])',t):
            n=len(s.split())
            if n>=48: long.append((n,f[5:],start,s[:110]))
        # nested parens
        depth=0
        for ch in t:
            if ch=='(':
                depth+=1
                if depth==2: nest.append((f[5:],start,t[:90])); break
            elif ch==')': depth=max(0,depth-1)
        para=[]
    for i,l in enumerate(lines,1):
        if l.strip().startswith('```'): incode=not incode; continue
        if incode: continue
        m=re.match(r'!\[(.*)\]\(([^)]*)\)',l.strip())
        if m: alts.append((len(m.group(1)),f[5:],i,m.group(2)))
        if not l.strip() or l.strip().startswith(('|','$$','<','!!!')):
            flush(); continue
        if not para: start=i
        para.append(l.strip())
    flush()
print('LONG SENTENCES (>=48 words):',len(long))
for x in sorted(long,reverse=True)[:45]: print(x)
print('NESTED PARENS:',len(nest))
for x in nest: print(x)
print('ALT lengths: n=%d, max=%d, >600: %s'%(len(alts),max(a[0] for a in alts),[(a[0],a[3]) for a in alts if a[0]>600]))
print('short alts',[(a[0],a[3]) for a in alts if a[0]<150])
