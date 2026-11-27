import re,glob,os
nav=open('mkdocs.yml').read()
pages=re.findall(r'([\w\-/]+\.md)',nav)
skip={'index.md','preface.md','conclusion/index.md','appendix-b/index.md'}
studies={os.path.basename(p) for p in glob.glob('studies/*.py')}
named=set()
def exists(n):
    b=os.path.basename(n)
    return [c for c in [n,'studies/'+b,'engine/'+b,'scripts/'+b,'tests/'+b,'web/'+b,b] if os.path.exists(c)]
for pg in pages:
    t=open('docs/'+pg).read(); lines=t.split('\n')
    code=[i for i,l in enumerate(lines) if l.startswith('*The code')]
    if not code: print(f'NO CODE LINE  {pg} (players {t.count("<iframe")})'+('  [unwritten]' if pg in skip else ''))
    for i in code:
        j=i; blk=''
        while j<len(lines) and lines[j].strip(): blk+=' '+lines[j]; j+=1
        prevdir=None
        for m in re.finditer(r'((?:studies|engine|scripts|tests|web)/)?([A-Za-z_0-9]+\.(?:py|js|sh))',blk):
            d,b=m.group(1),m.group(2)
            if d: prevdir=d
            path=(d or prevdir or '')+b
            named.add(b)
            if not os.path.exists(path): print('MISSING',pg,i+1,m.group(0),'->',path,'| found at',exists(b))
    for m in re.finditer(r'((?:studies|engine|scripts|tests|web)/)([A-Za-z_0-9]+\.(?:py|js|sh))',t):
        named.add(m.group(2))
        if not os.path.exists(m.group(0)):
            print('MISSING (body)',pg,t[:m.start()].count('\n')+1,m.group(0))
print('studies never named on any nav page:',sorted(studies-named))
