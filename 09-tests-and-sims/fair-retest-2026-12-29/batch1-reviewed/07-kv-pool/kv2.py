import json, os, math, heapq, random
from collections import OrderedDict
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
KV=2*80*8*128*2
assert KV==327680
H=16; LOCAL=2000
# Llama-3-70B on 4 H100: 2*70e9 FLOP/token, 4*989e12 peak, assume 40% utilization
REC=2*70e9/(4*989e12*0.40)
LINK=64e9  # PCIe5 x16 / CXL x16 one direction
SSD=7e9

class LRU:
    def __init__(s,c): s.c=c; s.d=OrderedDict()
    def __contains__(s,k): return k in s.d
    def touch(s,k,h=0,t=0): s.d.move_to_end(k)
    def add(s,k,h=0,t=0):
        if k in s.d: s.d.move_to_end(k); return None
        s.d[k]=1
        if len(s.d)>s.c: return s.d.popitem(last=False)[0]
class Heat:
    # sampled eviction approximating a global heat score
    def __init__(s,c,mode):
        s.c=c; s.mode=mode; s.d={}; s.keys=[]; s.idx={}; s.r=random.Random(1)
    def __contains__(s,k): return k in s.d
    def touch(s,k,h=0,t=0):
        e=s.d[k]; e[0]+=1; e[1]=t; e[2]|=1<<h
    def score(s,k,t):
        n,last,sh=s.d[k]; age=t-last
        if s.mode=='modeD': return (1+n)*(1+bin(sh).count('1'))/(1+age)
        return (1+n)/(1+age)
    def add(s,k,h=0,t=0):
        if k in s.d: s.touch(k,h,t); return None
        v=None
        if len(s.keys)>=s.c:
            smp=s.r.sample(s.keys,min(32,len(s.keys)))
            v=min(smp,key=lambda x:s.score(x,t))
            i=s.idx.pop(v); last=s.keys.pop()
            if last!=v: s.keys[i]=last; s.idx[last]=i
            del s.d[v]
        s.d[k]=[0,t,1<<h]; s.idx[k]=len(s.keys); s.keys.append(k)
        return v
class SampledLRU(Heat):
    def score(s,k,t): return -(t-s.d[k][1])

def run(tr,pool,cold=None,aware=False):
    loc=[LRU(LOCAL) for _ in range(H)]
    tot=hitl=hitp=hitc=0; ttft=0.0
    for t,r in enumerate(tr):
        ids=r['hash_ids']
        if aware:
            best=-1
            for hh in range(H):
                n=0
                for b in ids:
                    if b in loc[hh]: n+=1
                    else: break
                if n>best: best=n; h=hh
        else: h=t%H
        L=loc[h]; n_l=n_p=n_c=0
        for b in ids:
            if b in L: n_l+=1
            elif pool is not None and b in pool: n_p+=1
            elif cold is not None and b in cold: n_c+=1
            else: break
        toks=r['input_length']; cached=min(toks,(n_l+n_p+n_c)*512)
        tot+=toks; hitl+=n_l*512; hitp+=n_p*512; hitc+=n_c*512
        ttft+=n_p*512*KV/LINK+n_c*512*KV/SSD+(toks-cached)*REC
        for b in reversed(ids):
            L.add(b)
            if pool is not None:
                ev=pool.add(b,h,t)
                if cold is not None:
                    if b in cold: cold.d.pop(b)
                    if ev is not None: cold.add(ev)
    return dict(hit=(hitl+hitp+hitc)/tot, local=hitl/tot, pool=hitp/tot, cold=hitc/tot, ttft_s=ttft/len(tr))

R={'inputs':dict(kv_bytes=KV,recompute_s_per_token=REC,link=LINK,ssd=SSD)}
for name in ('conversation_trace','toolagent_trace'):
    tr=[json.loads(l) for l in open(f'../data/{name}.jsonl')]
    seen=set(); rep=0; allb=0
    for r in tr:
        for b in r['hash_ids']:
            allb+=1; rep+= b in seen; seen.add(b)
    out={'ideal_block_reuse':rep/allb,'unique_blocks':len(seen)}
    out['local_rr']=run(tr,None); out['local_aware']=run(tr,None,aware=True)
    for cap in (5000,20000,60000):
        c={}
        c['lru']=run(tr,LRU(cap))
        c['sampled_lru']=run(tr,SampledLRU(cap,'x'))
        c['freq']=run(tr,Heat(cap,'f'))
        c['modeD']=run(tr,Heat(cap,'modeD'))
        c['lru_2tier']=run(tr,LRU(cap),LRU(cap))
        c['modeD_2tier']=run(tr,Heat(cap,'modeD'),LRU(cap))
        out[str(cap)]=c
        print(name,cap,{k:(round(v['hit'],4),round(v['ttft_s'],4)) for k,v in c.items()},flush=True)
    R[name]=out
    print(name,out['ideal_block_reuse'],out['local_rr'],out['local_aware'],flush=True)

# Arbiter
def arb(policy,load=0.85,seed=0,T=200000):
    rng=np.random.default_rng(seed)
    # time in microseconds; link 64 GB/s => 64 kB/us
    # class0: 16-token x 1 layer? use 256 kB reads (4 us); class1 1 MB (16 us); class2 4 MB (64 us)
    sizes={0:4,1:16,2:64}
    share={0:0.4,1:0.4,2:0.2}
    rate={k:load*share[k]/sizes[k] for k in sizes}
    q={k:[] for k in sizes}; fifo=[]
    busy=0; lat=[]; credit=np.full(H,64.0); rr=0
    wrr=[0,0,0,0,1,1,2]
    for t in range(T):
        for k in sizes:
            for _ in range(rng.poisson(rate[k])):
                h=int(rng.integers(H)); item=(t,k,h)
                if policy=='fifo': fifo.append(item)
                else: q[k].append(item)
        credit=np.minimum(credit+load/H*1.2,256)
        if busy>0: busy-=1; continue
        it=None
        if policy=='fifo':
            if fifo: it=fifo.pop(0)
        elif policy=='strict':
            for k in (0,1,2):
                if q[k]: it=q[k].pop(0); break
        elif policy=='modeD':
            for _ in range(len(wrr)):
                k=wrr[rr%len(wrr)]; rr+=1
                if q[k]:
                    j=next((i for i,x in enumerate(q[k][:32]) if credit[x[2]]>0),0)
                    it=q[k].pop(j); credit[it[2]]-=sizes[k]; break
            if it is None:
                for k in (0,1,2):
                    if q[k]: it=q[k].pop(0); break
        elif policy=='strict_credit':
            for k in (0,1,2):
                if q[k]:
                    j=next((i for i,x in enumerate(q[k][:32]) if credit[x[2]]>0),0)
                    it=q[k].pop(j); credit[it[2]]-=sizes[k]; break
        if it:
            busy=sizes[it[1]]-1
            if it[1]==0: lat.append(t-it[0]+sizes[0])
    lat=np.array(lat)
    return dict(mean_us=float(lat.mean()),p99_us=float(np.percentile(lat,99)))
R['arbiter']={f'{p}_{l}':arb(p,l) for l in (0.6,0.85) for p in ('fifo','strict','strict_credit','modeD')}
print(R['arbiter'])

# Mode B
budget=132000; unit=3600
full=budget//unit
adm={'full_power_only':full}
for nm,ps,pl in (('inference_20pct_7pct',0.20,0.07),('training_22pct_10pct',0.22,0.10),('bloom_13pct_5pct',0.13,0.05)):
    n=int(budget//(unit*(1-ps)))
    adm[nm]=dict(units=n,throughput=n*(1-pl),gain=n*(1-pl)/full-1)
R['admission']=adm
print(adm)
json.dump(R,open('results.json','w'),indent=1)
