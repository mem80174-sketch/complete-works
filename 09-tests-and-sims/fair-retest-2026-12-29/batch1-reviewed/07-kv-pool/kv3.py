# Corrected follow-up: exact token counting, cache-aware routing with fair ties, infinite-pool validation,
# and a cleaner arbiter that also tests a priority-first reading of Mode D.
import json, os, math, random
from collections import OrderedDict, deque
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('kv2.py').read()
exec(src[:src.index('def run')])
def run(tr,pool,aware=False):
    loc=[LRU(LOCAL) for _ in range(H)]; load=[0]*H
    tot=hit=0; ttft=0.
    for t,r in enumerate(tr):
        ids=r['hash_ids']
        if aware:
            sc=[]
            for hh in range(H):
                n=0
                for b in ids:
                    if b in loc[hh]: n+=1
                    else: break
                sc.append((n,-load[hh],hh))
            h=max(sc)[2]
        else: h=t%H
        load[h]+=1
        L=loc[h]; nl=npl=0
        for b in ids:
            if b in L: nl+=1
            elif pool is not None and b in pool: npl+=1
            else: break
        toks=r['input_length']; c=min(toks,(nl+npl)*512); cl=min(toks,nl*512)
        tot+=toks; hit+=c; ttft+=(c-cl)*KV/LINK+(toks-c)*REC
        for b in reversed(ids):
            L.add(b)
            if pool is not None: pool.add(b,h,t)
    return dict(hit=hit/tot,ttft_s=ttft/len(tr))
R={}
for name in ('conversation_trace','toolagent_trace'):
    tr=[json.loads(l) for l in open(f'../data/{name}.jsonl')]
    seen=set(); ideal=0; tot=0
    for r in tr:
        n=0
        for b in r['hash_ids']:
            if b in seen: n+=1
            else: break
        ideal+=min(r['input_length'],n*512); tot+=r['input_length']; seen.update(r['hash_ids'])
    o={'ideal':ideal/tot,'infinite_pool':run(tr,LRU(10**9))}
    o['local_aware']=run(tr,None,True)
    o['lru_20000']=run(tr,LRU(20000)); o['modeD_20000']=run(tr,Heat(20000,'modeD'))
    o['lru_20000_aware']=run(tr,LRU(20000),True); o['modeD_20000_aware']=run(tr,Heat(20000,'modeD'),True)
    o['local_rr']=run(tr,None)
    R[name]=o; print(name,o,flush=True)

def arb(policy,load,seed=0,T=100000,skew=False):
    rng=np.random.default_rng(seed)
    size=(4,16,64); share=(0.4,0.4,0.2)
    arr=[[] for _ in range(3)]
    for k in range(3):
        n=rng.poisson(load*share[k]/size[k]*T)
        ts=np.sort(rng.integers(0,T,n))
        hs=rng.choice(H,n,p=([0.5]+[0.5/15]*15) if skew else None)
        arr[k]=list(zip(ts.tolist(),hs.tolist()))
    ptr=[0,0,0]; q=[deque() for _ in range(3)]; fifo=deque()
    t=0; lat=[]; credit=np.full(H,128.); last=0; wrr=deque([0,0,0,0,0,0,0,0,1,1,1,1,2])
    while t<T:
        for k in range(3):
            while ptr[k]<len(arr[k]) and arr[k][ptr[k]][0]<=t:
                a,h=arr[k][ptr[k]]; ptr[k]+=1
                q[k].append((a,k,h)); fifo.append((a,k,h))
        credit=np.minimum(credit+(t-last)*load/H*1.5,512); last=t
        it=None
        if policy=='fifo':
            if fifo: it=fifo.popleft()
        elif policy in ('strict','modeD_priority'):
            for k in range(3):
                if q[k]:
                    if policy=='strict' or k==0: it=q[k].popleft()
                    else:
                        j=next((i for i,x in enumerate(q[k]) if credit[x[2]]>0),0); it=q[k][j]; del q[k][j]; credit[it[2]]-=size[k]
                    break
        elif policy=='modeD_wrr':
            for _ in range(len(wrr)):
                k=wrr[0]; wrr.rotate(-1)
                if q[k]:
                    j=next((i for i,x in enumerate(q[k]) if credit[x[2]]>0),0); it=q[k][j]; del q[k][j]; credit[it[2]]-=size[k]; break
        if it is None:
            nx=[arr[k][ptr[k]][0] for k in range(3) if ptr[k]<len(arr[k])]
            if not nx: break
            t=min(nx); continue
        t+=size[it[1]]
        if it[1]==0: lat.append(t-it[0])
    lat=np.array(lat); return dict(mean_us=float(lat.mean()),p99_us=float(np.percentile(lat,99)),n=len(lat))
R['arbiter']={f'{p}_{l}_{s}':arb(p,l,skew=s) for l in (0.6,0.85) for s in (False,True) for p in ('fifo','strict','modeD_priority','modeD_wrr')}
for k,v in R['arbiter'].items(): print(k,v)
json.dump(R,open('results3.json','w'),indent=1)
