# -*- coding: utf-8 -*-
"""Sims for the 12:06 PM software answers. All numbers are (A) assumptions chosen as worst / middle / best spreads. the pieces modelled:
 - 'strength x duration' vs 'strength + duration' rule for sending a job to the brain (the words: 'strength of task plus or times duration')
 - brain and boxes routing overhead (the words: '')
 - server-side unlock (''), with variants made only from the pieces (overlapping rotating keys, lower-tier fallback, spare + reroute)."""
import numpy as np, json, heapq
rng0=np.random.default_rng(2611181206)
# ---------------- Sim 2: routing overhead ----------------
S2={"worst":dict(rtt=0.150,bw=12.0,filt=100.0,data=200.0),"mid":dict(rtt=0.030,bw=125.0,filt=1000.0,data=20.0),"best":dict(rtt=0.003,bw=1250.0,filt=10000.0,data=2.0)}
SB=16.0  # brain server speed (capacity units) (A)
def overhead(c): return 2*c["rtt"]+2*c["data"]/c["bw"]+2*c["data"]/c["filt"]
out={"overhead_s":{k:overhead(v) for k,v in S2.items},"breakeven":{}}
for k,v in S2.items:
    ov=overhead(v); rows={}
    for cap in (1,2,4,8):
        w=ov/(1/cap-1/SB)          # work units where brain time = local time
        rows[cap]=dict(work_units=round(w,2),duration_s_at_strength_eq_cap=round(w/cap,2))
    out["breakeven"][k]=rows
# overhead share of a brain trip for 1 s, 1 min, 1 h jobs run at strength 4 on brain speed 16 (A)
out["overhead_share"]={}
for k,v in S2.items:
    ov=overhead(v); out["overhead_share"][k]={}
    for name,d in (("1 s",1.0),("1 min",60.0),("1 h",3600.0)):
        w=4*d; tb=w/SB; out["overhead_share"][k][name]=round(ov/(ov+tb),4)
# ---------------- Sim 1: scheduler rule ----------------
M=40; CAPS=np.repeat([1,2,4,8],M//4); FLEET=CAPS.sum
S1={"worst":dict(sig=1.2,corr=0.7,rho=0.9,share=0.10,ov=out["overhead_s"]["worst"]),
    "mid":dict(sig=1.0,corr=0.0,rho=0.7,share=0.20,ov=out["overhead_s"]["mid"]),
    "best":dict(sig=0.8,corr=-0.3,rho=0.5,share=0.30,ov=out["overhead_s"]["best"])}
T=30000.0; D50=60.0  # median duration 60 s (A); median strength 2 capacity units (A)
def gen(par,rng):
    jobs=[]
    cov=np.array([[1,par["corr"]],[par["corr"],1]])*par["sig"]**2
    # mean work E[s*d] by sampling
    z=rng.multivariate_normal([0,0],cov,200000); Ew=np.mean(2*np.exp(z[:,0])*D50*np.exp(z[:,1]))
    for b,c in enumerate(CAPS):
        lam=par["rho"]*c/Ew; n=rng.poisson(lam*T); t=np.sort(rng.uniform(0,T,n))
        z=rng.multivariate_normal([0,0],cov,n); s=2*np.exp(z[:,0]); d=D50*np.exp(z[:,1])
        jobs.append((b,t,s,d))
    return jobs
def run(par,jobs,rule,f,rng):
    # score
    allS=np.concatenate([j[2] for j in jobs]); allD=np.concatenate([j[3] for j in jobs])
    if rule=="none": thr=None
    def score(s,d):
        if rule=="x": return s*d
        if rule=="+": return s/np.median(allS)+d/np.median(allD)
        if rule=="random": return rng.random(len(s))
        return np.zeros(len(s))
    allsc=np.concatenate([score(j[2],j[3]) for j in jobs]) if rule!="none" else None
    if rule=="none": thr=None
    else:
        allW=allS*allD; target=f*allW.sum   # f = share of total WORK offloaded (work-matched across rules)
        o=np.argsort(-allsc); cw=np.cumsum(allW[o]); k=int(np.searchsorted(cw,target)); thr=allsc[o[min(k,len(o)-1)]]
    K=3; bs=par["share"]*FLEET/K
    brain_arr=[]; resp=[]; wait_local=[]; busy=np.zeros((M,int(T)+1)); waitc=np.zeros(int(T)+1)
    off=[]
    def mark(arr,a,b):
        a=int(max(0,min(T,a))); b=int(max(0,min(T,b)))
        if b>a: arr[a]+=1; arr[b]-=1 if b<=int(T) else 0
    busyd=np.zeros((M,int(T)+2)); waitd=np.zeros(int(T)+2)
    for (b,t,s,d) in jobs:
        sc=score(s,d) if rule!="none" else None
        free=0.0; c=CAPS[b]
        for i in range(len(t)):
            if rule!="none" and sc[i]>=thr:
                off.append((t[i],s[i]*d[i],b)); continue
            start=max(t[i],free); dur=s[i]*d[i]/c; free=start+dur
            resp.append(free-t[i]); wait_local.append(start-t[i])
            busyd[b,int(min(T,start))]+=1; busyd[b,int(min(T,free))+1 if free<T else int(T)+1]-=1
            if start>t[i]:
                waitd[int(min(T,t[i]))]+=1; waitd[int(min(T,start))+1 if start<T else int(T)+1]-=1
    off.sort; heap=[0.0]*K; heapq.heapify(heap); resp_off=[]
    for (ta,w,b) in off:
        arr=ta+par["ov"]/2; fr=heapq.heappop(heap); st=max(arr,fr); end=st+w/bs; heapq.heappush(heap,end)
        done=end+par["ov"]/2; resp_off.append(done-ta)
        if st>arr:
            waitd[int(min(T,arr))]+=1; waitd[int(min(T,st))+1 if st<T else int(T)+1]-=1
    busy=np.cumsum(busyd,axis=1)[:,:int(T)]>0; waitn=np.cumsum(waitd)[:int(T)]>0
    idle_w=((~busy)*CAPS[:,None])[:,waitn].sum/(FLEET*int(T))
    allr=np.array(resp+resp_off)
    return dict(idle_while_waiting=float(idle_w),mean_resp=float(allr.mean),p95_resp=float(np.quantile(allr,0.95)),mean_wait_local=float(np.mean(wait_local)) if wait_local else 0.0,off_frac=len(off)/max(1,len(allr)))
res1={}
SEEDS=30
for case,par in S1.items:
    res1[case]={}
    for rule,u in (("none",0.0),("random",0.7),("x",0.5),("x",0.7),("x",0.9),("+",0.5),("+",0.7),("+",0.9)):
        f=u*par["share"]/par["rho"]   # offloaded work share so the brain runs at utilisation u (A)
        acc=[]
        for sd in range(SEEDS):
            rng=np.random.default_rng(1000+sd); jobs=gen(par,rng)
            acc.append(run(par,jobs,rule,f,np.random.default_rng(5000+sd)))
        res1[case][f"{rule}@u{int(u*100)}"]={k:float(np.mean([a[k] for a in acc])) for k in acc[0]}
        res1[case][f"{rule}@u{int(u*100)}"]["per_seed_resp"]=[a['mean_resp'] for a in acc]; res1[case][f"{rule}@u{int(u*100)}"]["per_seed_p95"]=[a['p95_resp'] for a in acc]
        res1[case][f"{rule}@u{int(u*100)}"]["idle_min"]=float(np.min([a['idle_while_waiting'] for a in acc])); res1[case][f"{rule}@u{int(u*100)}"]["idle_max"]=float(np.max([a['idle_while_waiting'] for a in acc]))
    print(case,{k:(round(v['idle_while_waiting'],4),round(v['mean_resp'],1),round(v['p95_resp'],1)) for k,v in res1[case].items},flush=True)
out["sim1"]=res1
out["paired"]={}
for case in res1:
    for u in (50,70,90):
        a=np.array(res1[case][f"x@u{u}"]["per_seed_resp"]); b=np.array(res1[case][f"+@u{u}"]["per_seed_resp"]); d=(a-b)
        out["paired"][f"{case}@u{u}"]=dict(mean_diff_x_minus_plus=float(d.mean),se=float(d.std(ddof=1)/np.sqrt(len(d))),x_better_in=int((d<0).sum),n=len(d))
json.dump(out,open('sw_sims.json','w'),indent=1)
