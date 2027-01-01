# Corrected weighted fair arbiter using deficit round robin in bytes.
import json, os, numpy as np
from collections import deque
os.chdir(os.path.dirname(os.path.abspath(__file__)))
H=16
def arb(policy,load,w0,seed=0,T=100000,skew=False):
    rng=np.random.default_rng(seed); size=(4,16,64); share=(0.4,0.4,0.2)
    W=(w0,(1-w0)*2/3,(1-w0)/3)
    arr=[]
    for k in range(3):
        n=rng.poisson(load*share[k]/size[k]*T); ts=np.sort(rng.integers(0,T,n))
        hs=rng.choice(H,n,p=([0.5]+[0.5/15]*15) if skew else None); arr.append(list(zip(ts.tolist(),hs.tolist())))
    ptr=[0,0,0]; q=[deque() for _ in range(3)]; dfc=[0.,0.,0.]; t=0; lat=[]; cr=np.full(H,128.); last=0; low=[]
    while t<T:
        for k in range(3):
            while ptr[k]<len(arr[k]) and arr[k][ptr[k]][0]<=t:
                q[k].append(arr[k][ptr[k]]); ptr[k]+=1
        act=[k for k in range(3) if q[k]]
        if not act:
            nx=[arr[k][ptr[k]][0] for k in range(3) if ptr[k]<len(arr[k])]
            if not nx: break
            t=min(nx); continue
        cr=np.minimum(cr+(t-last)*load/H*1.5,512); last=t
        while max(dfc[k] for k in act)<4:
            for k in act: dfc[k]+=W[k]*16
        k=max(act,key=lambda j:dfc[j]); dfc[k]-=size[k]
        if policy=='modeD':
            j=next((i for i,x in enumerate(q[k]) if cr[x[1]]>0),0); a,h=q[k][j]; del q[k][j]; cr[h]-=size[k]
        else: a,h=q[k].popleft()
        if not q[k]: dfc[k]=min(dfc[k],0.)
        t+=size[k]
        if k==0: lat.append(t-a)
        if k==2: low.append(t-a)
    return dict(p99=float(np.percentile(lat,99)),mean=float(np.mean(lat)),low_p99=float(np.percentile(low,99)))
R={}
for w0 in (0.6,0.8,0.95):
  for s in (False,True):
    for p in ('drr','modeD'):
        R[f'{p}_{w0}_{s}']=arb(p,0.85,w0,skew=s); print(p,w0,s,{a:round(b,1) for a,b in R[f'{p}_{w0}_{s}'].items()},flush=True)
json.dump(R,open('arb3.json','w'),indent=1)
