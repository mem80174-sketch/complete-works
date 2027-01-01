# -*- coding: utf-8 -*-
"""Final rework: combo search (coordinate descent with greedy combination of the best single moves, plus random full-grid samples for Gen-1)
over the pooled knobs and the saved cooling classes, applying the pool counters. Objective = P-line TB/s per kW with TB/s >= 80 % of the saved design (same case).
The-only: every class is the saved class; no optional media. Objectives: cm (counter-improved normal), cw (counters on the worst corner), best (over-capped)."""
import os, sys, json, time, random
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); DER=os.path.join(os.path.dirname(HERE),"work-derate-2026-11-18"); sys.path.insert(0,DER)
import der_pkg as D, der_params as DP, pkg_sim as P
from rb_run import KN_ALL
def cw:
    w=DP.case("worst"); w.update(loss_db=0.35,Rtop=1.15,gside=0.90,Rif=1.1,Rcav=1.1,inlet=40.0,pump_drop=0.0,hotspot=0.03,rate=0.95,deliver=0.98,E=1.10,wpe=0.92); return w
def cm:
    m=DP.case("mid"); m.update(loss_db=0.30,E=1.0,deliver=1.0,wpe=0.95); return m
OBJ={"cm":cm,"cw":cw,"best":lambda:DP.case("best"),"paper":lambda:DP.case("paper"),"worst":lambda:DP.case("worst"),"mid":lambda:DP.case("mid")}
CLS={"Gen-1":["C1","C2","C3","C3+","C4","C5"],"Gen-2":["C4","C5"]}
CORE=("Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling")
def ranges(sk,K0):
    if sk in CORE: r={k:v for k,v in KN_ALL["ceiling"].items if k not in("loss_cut","wpe","margin","inlet")}
    else:
        r=dict(shape=KN_ALL["ceiling"]["shape"],rateP=sorted({max(18,int(K0["rateP"]*f)) for f in (0.8,1,1.2)}),lam=sorted({int(K0["lam"]*f) for f in (0.67,1,1.33)}),rows=sorted({max(2,K0["rows"]+d) for d in (-1,0,1)}),topP=sorted({max(0,K0["topP"]+d) for d in (-4,0,4)}),around=sorted({K0["around"]+d for d in (-4,0,4)}),ext_laser=[False,True])
    return r
def go(t):
    tid,sk,cn,sh,par,km=t; return D.run((tid,sk,cn,sh,par,km))
def sc(r): return (r["P"]["TBs_per_kW"],r["P"]["TBs"]) if r.get("feasible") and r.get("P") else (0,0)
def score(r,ref): 
    x=sc(r); return x[0] if x[1]>=0.8*ref[1] else 0.0
def variants(sk,gen,K0,sh0,cn0,rng,cur,openc=False):
    sh,km,cn=cur; out=[]
    for k,vals in rng.items:
        for v in vals:
            if k=="shape":
                if v!=sh: out.append((k,v,(v,km,cn)))
            else:
                if km.get(k,K0.get(k))!=v: out.append((k,v,(sh,dict(km,**{k:v}),cn)))
    if gen in CLS and openc:
        for c in CLS[gen]:
            if c!=cn: out.append(("cool",c,(sh,km,c)))
    return out
if __name__=="__main__":
    NP=int(os.environ.get("NP","8")); SH=D.best_shapes; out={}
    only=os.environ.get("SETS"); objs_core=("cm","cw","best","cm_open","best_open")
    with Pool(NP,initializer=D.init) as pool:
        D.init; SETS=P.sets
        for sk,cn0 in D.SAVED.items:
            if only and sk not in only.split(","): continue
            gen,K0=SETS[sk]; sh0=SH[(sk,cn0)]; rng=ranges(sk,K0)
            out[sk]=dict(saved=dict(shape=sh0,cool=cn0),opt={})
            for ob in (objs_core if sk in CORE else ("cm",)):
                t0=time.time; par=OBJ[ob.replace("_open","")]; openc=ob.endswith("_open")
                base=go((f"base|{ob}",sk,cn0,sh0,par,None)); ref=sc(base); cur=(sh0,{},cn0); best=score(base,ref); hist=[]
                for rnd in range(4 if sk in CORE else 2):
                    vs=variants(sk,gen,K0,sh0,cn0,rng,cur,openc)
                    tasks=[(f"{k}|{v}",sk,c[2],c[0],par,c[1]) for k,v,c in vs]
                    res=pool.map(go,tasks,chunksize=1)
                    sc_=[(score(r,ref),k,v,c) for r,(k,v,c) in zip(res,vs)]
                    sc_.sort(key=lambda x:-x[0])
                    if not sc_ or sc_[0][0]<best*1.01: break
                    # greedy combination of best single moves (one per knob)
                    sh,km,cn=cur; used=set; comb=(sh,dict(km),cn)
                    for s,k,v,c in sc_:
                        if s<best*1.01 or k in used: continue
                        used.add(k)
                        if k=="shape": comb=(v,comb[1],comb[2])
                        elif k=="cool": comb=(comb[0],comb[1],v)
                        else: comb[1][k]=v
                    rc=go(("comb",sk,comb[2],comb[0],par,comb[1])); scc=score(rc,ref)
                    if scc>=sc_[0][0]: cur,best=comb,scc; hist.append(dict(rnd=rnd,adopt=sorted(used),score=round(scc,2)))
                    else: cur,best=sc_[0][3],sc_[0][0]; hist.append(dict(rnd=rnd,adopt=[sc_[0][1]],score=round(best,2)))
                sh,km,cn=cur
                ver={}
                for c in ("paper","worst","mid","best","cw","cm"):
                    ver[c]=go((f"ver|{c}",sk,cn,sh,OBJ[c],km))
                bver={c:go((f"bver|{c}",sk,cn0,sh0,OBJ[c],None)) for c in ("paper","worst","mid","best","cw","cm")}
                out[sk]["opt"][ob]=dict(design=dict(shape=sh,cool=cn,knobs=km),hist=hist,secs=round(time.time-t0),verify=ver,base_verify=bver)
                print(sk,ob,"done",round(time.time-t0),"s",hist,flush=True)
                json.dump(out,open(HERE+"/results/cs_run_b.json","w"),indent=1,default=str)
            # random full-grid samples for Gen-1 sets (cross-check of the descent)
            if sk.startswith("Gen-1"):
                rr=random.Random(18112026); par=OBJ["cm"]; samples=[]
                for i in range(200):
                    sh=rr.choice(rng["shape"]); km={k:rr.choice(v) for k,v in rng.items if k!="shape"}; cn=rr.choice(CLS["Gen-1"])
                    samples.append((f"rnd{i}",sk,cn,sh,par,km))
                res=pool.map(go,samples,chunksize=1); ref=sc(go(("b",sk,cn0,sh0,par,None)))
                bs=max(res,key=lambda r:score(r,ref)); out[sk]["random"]=dict(n=len(res),best_perkW=sc(bs)[0],best_TBs=sc(bs)[1],cool=bs["cool"],shape=bs["shape"],feasible=sum(1 for r in res if r.get("feasible")))
                json.dump(out,open(HERE+"/results/cs_run_b.json","w"),indent=1,default=str)
    print("ALLDONE",flush=True)
