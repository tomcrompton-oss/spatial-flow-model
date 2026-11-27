import re,sys,os
nav = """index.md preface.md part1/hypothesis.md part1/mechanics/index.md part1/mechanics/newtonian.md part1/mechanics/special-relativistic.md part1/mechanics/four-clocks.md part1/tests/index.md part1/tests/redshift.md part1/tests/bending.md part1/tests/precession.md part1/tests/shapiro.md part1/black-holes.md part1/rotating-black-holes.md part1/white-holes.md part1/conclusion.md part2/two-body-problem.md part2/hollow-sphere.md part2/potential-flow.md part2/seams.md part2/curved-space.md part2/deriving-curved-space.md part2/multiple-bodies.md part2/conclusion.md part3/dynamic-models.md part3/carrying-the-flow.md part3/curving-the-turning-flow.md part3/one-potential.md part3/conclusion.md part4/bodies-moved-by-the-flow.md part4/each-body-in-the-others-flow.md part4/moving-with-its-own-space.md part4/spinning-bodies.md part4/conclusion.md part5.md part6/index.md conclusion/index.md conclusion/step-by-step.md conclusion/from-outside.md appendix-a/index.md appendix-a/simulator.md appendix-a/models.md appendix-a/viewers.md appendix-a/results.md appendix-a/formats.md appendix-b/index.md appendix-b/clocks.md appendix-b/each-body-separately.md appendix-b/two-checks.md appendix-b/flows-with-curl.md appendix-b/one-time-or-many.md appendix-b/step-and-geodesic.md appendix-c/index.md appendix-c/references.md appendix-c/prior-work.md""".split()
tot={}
for f in nav:
    t=open('docs/'+f).read()
    players=len(re.findall(r'<iframe',t)); imgs=len(re.findall(r'^!\[',t,flags=re.M))
    tables=len(re.findall(r'^\|[ -:|]+\|\s*$',t,flags=re.M))
    # prose words: drop image alt lines, iframes, table rows, code
    prose=re.sub(r'```.*?```','',t,flags=re.S)
    prose='\n'.join(l for l in prose.split('\n') if not l.startswith('![') and not l.startswith('<iframe') and not l.startswith('|'))
    w=len(t.split()); pw=len(prose.split())
    part=f.split('/')[0]; tot[part]=tot.get(part,0)+w
    print(f"| {f} | {w} | {pw} | {imgs} | {players} | {tables} |")
print(tot)
