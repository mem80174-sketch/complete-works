# -*- coding: utf-8 -*-
"""Sim 3: server-side unlock latency and offline risk. All parameters (A). Minute resolution, one year per run."""
import numpy as np, json
MIN=525600
CASES={ # client outages/yr, mean h ; server outages/yr, mean h ; extra long server outage (h) ; launches/day ; latency ms (rtt+server) 
 "worst":dict(cn=24,cd=6.0,sn=6,sd=6.0,extra=72.0,L=0.5,lat=350),
 "mid":dict(cn=12,cd=2.0,sn=3,sd=1.0,extra=0.0,L=3.0,lat=80),
 "best":dict(cn=4,cd=0.5,sn=1,sd=0.25,extra=0.0,L=10.0,lat=15)}
TS=[("1 h",60),("1 day",1440),("7 days",10080),("30 days",43200)]
def down_arr(rng,n,mean_h,extra=0.0):
    a=np.zeros(MIN+1,bool)
    for _ in range(rng.poisson(n)):
        s=int(rng.uniform(0,MIN)); d=int(rng.exponential(mean_h*60)); a[s:s+d]=True
    if extra>0:
        s=int(rng.uniform(0,MIN-extra*60)); a[s:s+int(extra*60)]=True
    return a[:MIN]
def sim(par,seed):
    rng=np.random.default_rng(seed)
    cl=down_arr(rng,par["cn"],par["cd"]); s1=down_arr(rng,par["sn"],par["sd"],par["extra"]); s2=down_arr(rng,par["sn"],par["sd"],par["extra"])
    r1=~cl&~s1; r2=~cl&~(s1&s2)
    nl=rng.poisson(par["L"]*365); L=np.sort(rng.integers(0,MIN,nl))
    res={}
    for tag,reach in (("1srv",r1),("2srv",r2)):
        res[(tag,"A")]=(~reach[L]).mean() if nl else 0
        for Tn,T in TS:
            # B: hard expiry, contact only when expired at a launch
            last=-10**9; blocked=0
            for t in L:
                if t-last<=T: continue
                if reach[t]: last=t
                else: blocked+=1
            res[(tag,"B",Tn)]=blocked/max(1,nl)
            # C: overlapping refresh: attempts at launches and every 10 min once age > T/2; token valid T after last success
            last=-10**9; blocked=0; refresh_launch=0
            ev=np.union1d(np.arange(0,MIN,10),L)
            Lset=set(L.tolist())
            for t in ev:
                age=t-last
                is_launch=t in Lset
                if age>T/2 and reach[t]:
                    last=t; age=0
                    if is_launch: refresh_launch+=1
                if is_launch and (t-last)>T: blocked+=1
            res[(tag,"C",Tn)]=blocked/max(1,nl); res[(tag,"Cref",Tn)]=refresh_launch/max(1,nl)
    return res
out={}
for case,par in CASES.items():
    acc={}
    for sd in range(20):
        r=sim(par,7000+sd)
        for k,v in r.items(): acc.setdefault(k,[]).append(v)
    out[case]={"|".join(k):dict(mean=float(np.mean(v)),max=float(np.max(v))) for k,v in acc.items()}
    out[case]["latency_ms_per_launch_A"]=par["lat"]
    out[case]["latency_ms_per_launch_C(T=1day)"]=par["lat"]*out[case]["1srv|Cref|1 day"]["mean"]
    out[case]["reach_unavail_1srv_pct"]=None
    print(case,{k:round(v["mean"]*100,3) for k,v in out[case].items() if isinstance(v,dict) and k.split('|')[1] in('A','B','C')},flush=True)
json.dump(out,open('sim3.json','w'),indent=1)
