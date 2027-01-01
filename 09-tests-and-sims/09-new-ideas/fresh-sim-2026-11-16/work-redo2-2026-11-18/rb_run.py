# -*- coding: utf-8 -*-
"""Redo 2: worst-case-aware re-pick of every package design, inside the saved cooling classes and the saved knob ranges.
Baseline = the saved paper-optimal design (headline). The re-picked design is a separate numbered choice R (never the headline).
Round 1: every single-knob change evaluated at NORMAL and WORST; adopt per knob the best change that keeps >=90 % of saved TB/s and raises TB/s per kW >=2 %.
Then combined design verified at paper/worst/mid/best."""
import os, sys, json, time
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); DER=os.path.join(os.path.dirname(HERE),"work-derate-2026-11-18"); sys.path.insert(0,DER)
import der_pkg as D, der_params as DP, pkg_sim as P
KN_ALL={ # saved climb grid (ceiling_v4.KNOBS) per horizon; cool class never changes (the saved class)
 "today":dict(shape=["square","rect4"],rows=[1,2],loss_cut=[0,1.5],wpe=[0.15,0.20],inlet=[40,35,30],ext_laser=[False,True]),
 "near":dict(shape=["square","rect4","rect8","hollow_rect4_c20"],rateP=[18,25],lam=[32,64],rows=[2,3],loss_cut=[1.5,3.0],wpe=[0.20,0.25],topP=[0,8,12],intercept=[None,6.0],inlet=[40,35,30],ext_laser=[False,True],margin=[0.15,0.10]),
 "ceiling":dict(shape=["square","rect4","rect8","hollow_rect4_c20","hollow_rect4_c30"],rateP=[18,25,32],lam=[32,64,128],rows=[2,3,4],loss_cut=[1.5,3.0,4.0],wpe=[0.20,0.25,0.30],topP=[0,8,12],intercept=[None,6.0,3.0],inlet=[40,35,30],ext_laser=[False,True],margin=[0.15,0.10])}
HZ={"Gen-1|today":"today","Gen-1|near":"near","Gen-1|ceiling":"ceiling","Gen-2|near":"near","Gen-2|ceiling":"ceiling"}
def hz(sk): return HZ.get(sk,"ceiling")
def go(t):
    tid,sk,cn,sh,par,km=t
    r=D.run((tid,sk,cn,sh,par,km)); return r
def tb(r): 
    return (r["P"]["TBs"],r["P"]["TBs_per_kW"]) if r.get("feasible") and r.get("P") else (0,0)
if __name__=="__main__":
    NP=int(os.environ.get("NP","8")); SH=D.best_shapes
    sets=P.sets if False else None
    with Pool(NP,initializer=D.init) as pool:
        D.init
        SETS=P.sets
        out={}
        for sk,cn in D.SAVED.items:
            gen,K0=SETS[sk]; sh0=SH[(sk,cn)]; rng=KN_ALL[hz(sk)]
            base=dict(K0); base["shape"]=sh0
            tasks=[]
            for c in ("mid","worst"):
                tasks.append((f"base|{c}",sk,cn,sh0,DP.case(c),None))
                for k,vals in rng.items:
                    for v in vals:
                        if k=="shape":
                            if v==sh0: continue
                            tasks.append((f"var|shape|{v}|{c}",sk,cn,v,DP.case(c),None))
                        else:
                            if base.get(k)==v: continue
                            tasks.append((f"var|{k}|{v}|{c}",sk,cn,sh0,DP.case(c),{k:v}))
            t0=time.time; res=pool.map(go,tasks,chunksize=1)
            R={t[0]:r for t,r in zip(tasks,res)}
            adopt={}
            for c in ("mid","worst"):
                b=tb(R[f"base|{c}"]); best={}
                for t in tasks:
                    if not t[0].startswith("var|") or not t[0].endswith("|"+c): continue
                    r=R[t[0]]; x=tb(r)
                    if x[0]>=0.9*b[0] and x[1]>=1.02*b[1]:
                        k=t[0].split("|")[1]
                        if k not in best or x[1]>best[k][1][1]: best[k]=(t[0].split("|")[2],x)
                adopt[c]={k:v for k,v in best.items}
            # build combined designs
            designs={}
            for c in ("mid","worst"):
                km={}; sh=sh0
                for k,(v,x) in adopt[c].items:
                    if k=="shape": sh=v
                    else:
                        try: v=float(v) if v not in("True","False","None") else {"True":True,"False":False,"None":None}[v]
                        except: pass
                        if k in("rows","lam","topP","rateP"): v=int(v)
                        km[k]=v
                designs[c]=(sh,km)
            ver=[]
            def cw:
                w=DP.case("worst"); w.update(loss_db=0.35,Rtop=1.15,gside=0.90,Rif=1.1,Rcav=1.1,inlet=40.0,pump_drop=0.0,hotspot=0.03,rate=0.95,deliver=0.98,E=1.10,wpe=0.92); return w
            def cm:
                m=DP.case("mid"); m.update(loss_db=0.30,E=1.0,deliver=1.0,wpe=0.95); return m
            alld=dict(designs); alld["base"]=(sh0,{})
            for dn,(sh,km) in alld.items:
                for c in ("paper","worst","mid","best"): ver.append((f"R{dn}|{c}",sk,cn,sh,DP.case(c),km))
                ver.append((f"R{dn}|cw",sk,cn,sh,cw,km)); ver.append((f"R{dn}|cm",sk,cn,sh,cm,km))
            vres=pool.map(go,ver,chunksize=1)
            out[sk]=dict(cool=cn,base_shape=sh0,adopt={c:{k:[v[0],v[1]] for k,v in a.items} for c,a in adopt.items},designs={d:dict(shape=s,knobs=k) for d,(s,k) in designs.items},
                         base={c:R[f"base|{c}"] for c in ("mid","worst")},verify={t[0]:r for t,r in zip(ver,vres)},secs=round(time.time-t0))
            print(sk,"done",round(time.time-t0),"s adopt",{c:list(a) for c,a in adopt.items},flush=True)
            json.dump(out,open(HERE+"/results/rb_run.json","w"),indent=1,default=str)
