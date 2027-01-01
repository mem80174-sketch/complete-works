import numpy as np
rng=np.random.default_rng(0)
def run(mode,lo,hi,F=0.6,w0=1.0):
  ws=np.linspace(lo,hi,12); ph=rng.uniform(0,2*np.pi,12)
  dt=0.02; x=1.0 if mode=='b' else 0.0; v=0.0; P=0.0; N=20000
  for i in range(N):
    t=i*dt
    f=F*np.sum(np.sin(ws*t+ph))/np.sqrt(12)
    k=(x**3-x) if mode=='b' else w0**2*x
    a=f-0.2*v-k
    v+=a*dt; x+=v*dt
    if i>N//4: P+=0.1*v*v
  return P/(N*3//4)
bands=[(0.2,0.8),(0.8,1.2),(0.2,2.0)]
res=[]
for lo,hi in bands:
  l=np.mean([run('l',lo,hi) for _ in range(3)]); b=np.mean([run('b',lo,hi) for _ in range(3)])
  tu=np.mean([run('l',lo,hi,w0=(lo+hi)/2) for _ in range(3)])
  s=b if hi<=0.8 else (l if lo>=0.8 else max(l,b))
  res.append((l,b,s,tu)); print((lo,hi),'linear',l,'bistable',b,'switched',s,'tuned linear',tu)
r=np.array(res).mean(0); print('means linear,bistable,switched,tuned',r)
