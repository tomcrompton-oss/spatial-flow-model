import math
G=6.67430e-11; c=299792458.0; hbar=1.054571817e-34; kB=1.380649e-23; Msun=1.98847e30
GMsun=1.32712440018e20
# Hulse-Taylor, Weisberg & Huang 2016: mp=1.438, mc=1.390, Pb=27906.9795859 s (0.322997448918 d), e=0.6171340
Tsun=GMsun/c**3
for (m1,m2) in [(1.438,1.390),(1.4398,1.3886)]:
  Pb=0.322997448918*86400; e=0.6171340
  f=(1+73/24*e**2+37/96*e**4)/(1-e**2)**3.5
  Pdot=-192*math.pi/5*(2*math.pi*Tsun/Pb)**(5/3)*f*m1*m2/(m1+m2)**(1/3)
  print('Peters Pdot',m1,m2,Pdot, 'page -2.40343e-12 ratio', -2.40343e-12/Pdot)
print('Pb s',0.322997448918*86400)
print('observed/GR WH2016 0.9983+-0.0016; observed intrinsic -2.398e-12')
# Hawking
def T(M): return hbar*c**3/(8*math.pi*G*M*kB)
def rs(M): return 2*G*M/c**2
sig=5.670374419e-8
for M,name in [(4e6*Msun,'SgrA'),(Msun,'sun'),(5e11,'micro')]:
  r=rs(M); k=c/(2*r)
  P_bb=sig*4*math.pi*r**2*T(M)**4   # blackbody area 4 pi rs^2
  P_std=hbar*c**6/(15360*math.pi*G**2*M**2)
  print(name,'rs',r,'kappa c/2rs',k,'T',T(M),'T from 0.49997',T(M)*0.49997/0.5,'P_bb(4pi rs^2)',P_bb,'P std',P_std, 'P 27/4 area',P_bb*27/4)
print('ln10/0.5',math.log(10)/0.5,'e-fold 2rs/c')
# light bending at 7e8 m from Sun
print('GR bend at 7e8',4*GMsun/c**2/7e8*206264.806,'at Rsun 6.957e8',4*GMsun/c**2/6.957e8*206264.806)
# models.md binary period
a=1e8; print('period',2*math.pi*math.sqrt(a**3/(G*2*Msun)))
# part5: two 1.4 Msun 100 km apart: GW freq
M=2.8*Msun
for a in (1e5,1.5e5):
  f=2*math.sqrt(G*M/a**3)/(2*math.pi); print('a',a,'fgw',f,'lambda km',c/f/1e3)
# time to merge from 150 km
a0=1.5e5; m=1.4*Msun; beta=64/5*G**3*m*m*(2*m)/c**5; print('merge time from 150km',a0**4/(4*beta))
# Peters 1PN circular: 1 - (743/336+11/4 eta) x
print('GR 1PN eta=.25',743/336+11/16,'model 2-2eta',2-0.5)
# flows-with-curl: frame dragging GM w/c^2 r^2
GMe=3.986004e14
print('LT order earth: GM w_m/c^2 r^2 with w=?', GMe*465/c**2/6.371e6**2, GMe*29780/c**2/6.371e6**2)
print('earth pull on moon',GMe/3.844e8**2,'0.024/..',0.024/(GMe/3.844e8**2), '1km/s*2.4e-5',1000*2.4e-5,1000*6.3e-7)
