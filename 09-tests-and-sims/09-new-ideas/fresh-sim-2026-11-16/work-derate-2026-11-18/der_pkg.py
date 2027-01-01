# -*- coding: utf-8 -*-
"""Package-level derating with the saved package model (same loader as the redo pass). Baseline = the-ONLY saved classes (C1..C7). optional media picks only as numbered choices."""
import os, sys, json, time, random
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); RED=os.path.join(os.path.dirname(HERE),"work-redo-2026-11-18"); sys.path.insert(0,RED); sys.path.insert(0,HERE)
import pkg_sim as P, der_params as DP
G=None; BASEC=None
def init:
    global G,BASEC
    os.chdir(RED); P.init; G=P.G; BASEC=G["cool"]
    G["_BASE_MIN_PITCH"]=G["MIN_PITCH"]
def apply(par,name,shape):
    cf=dict(BASEC(name,shape)); M=G["M"]
    cf["Rtop"]=cf.get("Rtop",M.RTOP)*par["Rtop"]
    cf["g_side"]=cf.get("g_side",0.0)*par["gside"]
    cf["Rif"]=cf.get("Rif",M.RIF)*par["Rif"]
    if cf.get("cav_every"):
        pm=1.0/(1.0-par["pump_drop"]); cf["Rcav"]=cf["Rcav"]*par["Rcav"]*pm; cf["Rtop"]=cf["Rtop"]*pm
    return cf
def run(task):
    tid,setkey,cname,shape,par,kmods=task
    gen,K=P.sets[setkey]; K=dict(K,cool=cname,shape=shape); K.update(kmods or {})
    G["_C"].clear; t0=time.time
    if par.get("inlet") is not None: K["inlet"]=par["inlet"]
    K["loss_cut"]=K["loss_cut"]-par["loss_db"]; K["wpe"]=K["wpe"]*par["wpe"]; K["E"]=K["E"]*par["E"]; K["margin"]=K["margin"]+par["hotspot"]
    G["MIN_PITCH"]=G["_BASE_MIN_PITCH"]*par["pitch"]
    G["cool"]=lambda n,sh="square": apply(par,n,sh)
    try: f=G["family"](gen,K,None)
    except Exception as e: f=None
    out=dict(tid=tid,set=setkey,cool=cname,shape=shape,secs=round(time.time-t0,1),par={k:par[k] for k in par})
    if not f: out["feasible"]=False; return out
    out["feasible"]=True
    for L in "CMP":
        x=f[L]; tb=x["n"]*x["TBs"]*par["rate"]*par["deliver"]
        out[L]=dict(TBs=round(tb,2),wall_kW=round(x["wall_W"]/1e3,3),pkg_kW=round(x["pkg_W"]/1e3,3),n=x["n"],bits=x["bits"],margin=x["margin"],TBs_per_kW=round(tb/(x["wall_W"]/1e3),3))
    return out
SAVED={"Gen-1|today":"C1","Gen-1|near":"C4","Gen-1|ceiling":"C5","Gen-2|near":"C4","Gen-2|ceiling":"C5","Gen-2.5 (A)":"C5","Gen-3 low (A)":"C6a","Gen-3 mid (A)":"C6b","Gen-3 high (A)":"C6b","Gen-4 low (A)":"C7","Gen-4 high (A)":"C7"}
def best_shapes:
    r=json.load(open(os.path.join(RED,"results/pkg_stage1.json"))); b={}
    for x in r:
        if x.get("feasible") and x["P"]:
            k=(x["key"],x["cool"])
            if k not in b or x["P"]["TBs"]>b[k]["P"]["TBs"]: b[k]=x
    return {k:v["shape"] for k,v in b.items}
if __name__=="__main__":
    NP=int(os.environ.get("NP","8")); SH=best_shapes; rng=random.Random(20261118)
    tasks=[]
    for sk,cn in SAVED.items:
        sh=SH[(sk,cn)]
        heavy=sk not in("Gen-1|today","Gen-1|near","Gen-1|ceiling")
        for c in ("paper","worst","mid","best"): tasks.append((f"the|{sk}|{c}",sk,cn,sh,DP.case(c),None))
        N=24 if heavy else 60
        for i in range(N): tasks.append((f"the|{sk}|mc{i}",sk,cn,sh,DP.mc(rng),None))
        if sk in("Gen-1|today","Gen-1|near","Gen-2|ceiling"):   # tornado: one loss at its worst, others at paper
            for k in DP.KEYS:
                p=DP.case("paper"); p[k]=DP.CASE[k]["worst"]; tasks.append((f"the|{sk}|only_{k}",sk,cn,sh,p,None))
    # numbered choices (optional-derived or the un-picked): never in the headline
    CH=[("C1","Gen-1|today","MA","rect4",None),("C2","Gen-1|near","MB","hollow_rect4_c20",None),("C2","Gen-2|near","MB","hollow_rect4_c20",None)]
    for cid,sk,cn,sh,km in CH:
        for c in ("paper","worst","mid","best"): tasks.append((f"{cid}|{sk}|{c}",sk,cn,sh,DP.case(c),km))
    for sk in ("Gen-1|today","Gen-1|near","Gen-2|near","Gen-2|ceiling"):
        cn=SAVED[sk]; sh=SH[(sk,cn)]
        for c in ("paper","worst","mid","best"): tasks.append((f"C4|{sk}|{c}",sk,cn,sh,DP.case(c),dict(ext_laser=True)))
    # counters (worst case with one counter applied)
    for sk in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
        cn=SAVED[sk]; sh=SH[(sk,cn)]
        w=DP.case("worst")
        a=dict(w,loss_db=0.35); tasks.append((f"ctr_lowloss|{sk}|worst",sk,cn,sh,a,None))
        a=dict(w,Rtop=1.15,gside=0.90); tasks.append((f"ctr_contact|{sk}|worst",sk,cn,sh,a,None))
        a=dict(w,inlet=40.0); tasks.append((f"ctr_inlet40|{sk}|worst",sk,cn,sh,a,None))
        a=dict(w,pump_drop=0.0); tasks.append((f"ctr_pump|{sk}|worst",sk,cn,sh,a,None))
        a=dict(w,hotspot=0.03); tasks.append((f"ctr_hot|{sk}|worst",sk,cn,sh,a,None))
        a=dict(w,rate=0.95); tasks.append((f"ctr_rate|{sk}|worst",sk,cn,sh,a,None))
        a=dict(w,deliver=0.98); tasks.append((f"ctr_deliver|{sk}|worst",sk,cn,sh,a,None))
    print(len(tasks),"tasks",flush=True)
    # heavy first
    order=sorted(range(len(tasks)),key=lambda i:-("Gen-3" in tasks[i][1] or "Gen-4" in tasks[i][1] or "2.5" in tasks[i][1]))
    res=[]; t0=time.time
    with Pool(NP,initializer=init) as pool:
        for r in pool.imap_unordered(run,[tasks[i] for i in order]):
            res.append(r)
            if len(res)%20==0:
                json.dump(res,open(os.path.join(HERE,"results/der_pkg.json"),"w")); print(len(res),round(time.time-t0),flush=True)
    json.dump(res,open(os.path.join(HERE,"results/der_pkg.json"),"w")); print("done",len(res),round(time.time-t0),flush=True)
