import numpy as np, math, csv
G=6.6743e-11; MS=1.989e30; AU=1.495979e11; GM=G*MS
B=np.array([[5.288661e-06,8.637039e+10],[-7.479895e+10,-4.318519e+10],[7.479895e+10,-4.318519e+10]])
def acc(x):
  d=B-x; r=np.linalg.norm(d,axis=1)
  return (GM*d/r[:,None]**3).sum(0)
def run(frac):
  x=np.array([2991958000,-4.487937e+11]); v=np.zeros(2); t=0; T=3*365.25*86400
  closest=1e99; tc=0; out=[]
  while t<T:
    r=np.linalg.norm(B-x,axis=1).min()
    if r<closest: closest=r; tc=t
    sp=max(np.linalg.norm(v),1.0)
    dt=min(frac*r/sp, T-t, 3e4)
    k1v=acc(x); k1x=v
    k2v=acc(x+k1x*dt/2); k2x=v+k1v*dt/2
    k3v=acc(x+k2x*dt/2); k3x=v+k2v*dt/2
    k4v=acc(x+k3x*dt); k4x=v+k3v*dt
    x=x+dt*(k1x+2*k2x+2*k3x+k4x)/6; v=v+dt*(k1v+2*k2v+2*k3v+k4v)/6; t+=dt
  return x, closest, tc
for f in (1e-3, 3e-4):
  x,c,tc=run(f); print('frac',f,'end AU',x/AU,'closest km',c/1e3,'at yr',tc/3.15576e7)
def load(p):
  rows=list(csv.DictReader(open(p)))
  return np.array([[float(r['t']),float(r['pos_x']),float(r['pos_y'])] for r in rows])
a=load('docs/runs/threeBodies/fall.csv'); b=load('docs/runs/threeBodies/fall_newton.csv')
for nm,arr in (('flow',a),('newton',b)):
  d=np.min(np.linalg.norm(arr[:,None,1:]-B[None],axis=2),axis=1); i=d.argmin()
  print(nm,'csv closest km',d[i]/1e3,'at yr',arr[i,0]/3.15576e7)
# separation over time
for ty in (0.5,1.0,1.5,2.0,2.2,2.4,2.6,2.8,3.0):
  t=ty*3.15576e7
  pa=[np.interp(t,a[:,0],a[:,k]) for k in (1,2)]; pb=[np.interp(t,b[:,0],b[:,k]) for k in (1,2)]
  print(ty,'yr apart AU', math.hypot(pa[0]-pb[0],pa[1]-pb[1])/AU)
