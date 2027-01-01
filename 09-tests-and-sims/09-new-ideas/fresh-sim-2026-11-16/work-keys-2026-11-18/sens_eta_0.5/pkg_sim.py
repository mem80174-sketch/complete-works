#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PHASE B2: package-level re-runs with media-derived cooling classes. Same model as the FRESH-SIM report headline (work-merged ceiling_v4 + work-rngfix knobs, per-call fixed RNG).
Stage 1: every (set, class, shape) at the set's own inlet (30 C). Stage 2: inlet grid 15..55 C for the best shape (feeds the place study).
Writes results/pkg_stage1.json and results/pkg_curves.json. NP env = processes."""
import os, sys, json, time
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import mlib
G=None
def init():
    global G
    G=mlib.load(); oc=G["cool"]; MS=json.load(open(os.path.join(HERE,"results/media_stack.json")))["classes"]
    CL={c["name"].split(" ")[0]:c["cf"] for c in MS}
    EXTRA={"C6a":dict(Rcav=25,Rtop=5.5),"C6b":dict(Rcav=20,Rtop=4.5),"C7":dict(Rcav=15,Rtop=3.5)}
    SH=G["SHAPE"]
    def cool(name,shape="square"):
        if name in CL:
            d=dict(CL[name]); d["g_side"]=d.get("g_side",0.0)*SH[shape]["side_mm"]/44.0; return d
        if name in EXTRA:
            d=oc("C5",shape); d.update(cav_every=1,Rcav=G["M"].mm(EXTRA[name]["Rcav"]),Rtop=G["M"].mm(EXTRA[name]["Rtop"])); return d
        return oc(name,shape)
    G["cool"]=cool
def run(a):
    key,gen,K,shape,cname,inlet=a
    G["_C"].clear(); t0=time.time()
    K=dict(K,cool=cname,shape=shape); 
    if inlet is not None: K["inlet"]=inlet
    f=G["family"](gen,K,None)
    out=dict(key=key,gen=gen,shape=shape,cool=cname,inlet=K["inlet"],secs=round(time.time()-t0,1))
    if not f: out["feasible"]=False; return out
    out["feasible"]=True
    for L in "CMP":
        x=f.get(L)
        out[L]=dict(TBs=round(x["n"]*x["TBs"],1),wall_kW=round(x["wall_W"]/1e3,2),pkg_kW=round(x["pkg_W"]/1e3,2),n=x["n"],bits=x["bits"],margin=x["margin"]) if x else None
    return out
def sets():
    KN=json.load(open(os.path.join(mlib.H,"work-rngfix/prism-concept/ceiling-v4/results/ceiling_v4.json")))["results"]
    S={}
    for k in ("Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling"):
        K=dict(KN[k]["knobs"]); S[k]=(k.split("|")[0],K)
    base=dict(KN["Gen-2|ceiling"]["knobs"])
    S["Gen-2.5 (A)"]=("Gen-2",dict(base,rateP=36,rows=4,loss_cut=4.25,wpe=0.325,cool="C5",around=14,margin=0.085))
    S["Gen-3 low (A)"]=("Gen-2",dict(base,rateP=40,rows=4,loss_cut=4.5,wpe=0.35,cool="C6a",around=16,margin=0.07,E=0.45))
    S["Gen-3 mid (A)"]=("Gen-2",dict(base,rateP=45,lam=192,rows=4,loss_cut=4.75,wpe=0.375,cool="C6b",around=20,topP=14,margin=0.06,E=0.40))
    S["Gen-3 high (A)"]=("Gen-2",dict(base,rateP=50,lam=256,rows=5,loss_cut=5.0,wpe=0.40,cool="C6b",around=24,topP=16,margin=0.05,E=0.35))
    S["Gen-4 low (A)"]=("Gen-2",dict(base,rateP=56,lam=256,rows=5,loss_cut=5.0,wpe=0.42,cool="C7",around=24,topP=20,margin=0.05,E=0.30))
    S["Gen-4 high (A)"]=("Gen-2",dict(base,rateP=64,lam=256,rows=6,loss_cut=5.0,wpe=0.45,cool="C7",around=24,topP=24,margin=0.05,E=0.25))
    return S
CLASSES={"Gen-1|today":["C1","MA","MA-lite"],"Gen-1|near":["C4","MB","MB-d"],"Gen-2|near":["C4","MB","MB-d"],
 "Gen-1|ceiling":["C5","MC-r","MC-p","MC-a"],"Gen-2|ceiling":["C5","MC-r","MC-p","MC-a"],"Gen-2.5 (A)":["C5","MC-r","MC-p","MC-a"],
 "Gen-3 low (A)":["C6a","MC-r","MC-p","MC-a"],"Gen-3 mid (A)":["C6b","MC-r","MC-p","MC-a"],"Gen-3 high (A)":["C6b","MC-r","MC-p","MC-a"],"Gen-4 low (A)":["C7","MC-r","MC-p","MC-a"],"Gen-4 high (A)":["C7","MC-r","MC-p","MC-a"]}
SHAPES={"Gen-1|today":["square","rect4"],"Gen-1|near":["square","hollow_rect4_c20"],"Gen-2|near":["square","hollow_rect4_c20"],"Gen-1|ceiling":["square","hollow_rect4_c20","hollow_rect4_c30"],"Gen-2|ceiling":["square","hollow_rect4_c20","hollow_rect4_c30"]}
if __name__=="__main__":
    NP=int(os.environ.get("NP","8")); S=sets(); stage=sys.argv[1]
    if stage in("1","1d"):
        done=set()
        if stage=="1d":
            old=json.load(open(os.path.join(HERE,"results/pkg_stage1.json")))
            bad=[r for r in old if r["cool"] in ("MC-w","MC-d") or (r["cool"]=="MC-r")]
            keep=[r for r in old if r not in bad]
            json.dump(bad,open(os.path.join(HERE,"results/pkg_stage1_invalid_uncapped.json"),"w"),indent=0)
            json.dump(keep,open(os.path.join(HERE,"results/pkg_stage1.json"),"w"),indent=0)
            done={(r["key"],r["cool"],r["shape"]) for r in keep}
        tasks=[(k,S[k][0],S[k][1],sh,c,None) for k in S for c in CLASSES[k] for sh in SHAPES.get(k,["square","hollow_rect4_c20","hollow_rect4_c30"]) if (k,c,sh) not in done]
        print(len(tasks),"tasks",flush=True); res=list(keep) if stage=="1d" else []
        with Pool(NP,initializer=init) as p:
            for r in p.imap_unordered(run,tasks):
                res.append(r); json.dump(res,open(os.path.join(HERE,"results/pkg_stage1.json"),"w"),indent=0)
                print(r["key"],r["cool"],r["shape"],r.get("P",{}) and r["P"]["TBs"],r["secs"],flush=True)
    else:
        st1=json.load(open(os.path.join(HERE,"results/pkg_stage1.json")))
        best={}
        for r in st1:
            if not r.get("feasible") or not r["P"]: continue
            k=(r["key"],r["cool"])
            if k not in best or r["P"]["TBs"]>best[k]["P"]["TBs"]: best[k]=r
        want={}
        for k in S:
            cl=CLASSES[k]; want[k]=list(cl) if k!="Gen-1|today" else ["C1","MA"]
        GRID=(15,20,25,30,35,40,45,50,55); tasks=[]
        for k in S:
            for c in want[k]:
                b=best.get((k,c))
                if not b: continue
                for t in GRID: tasks.append((k,S[k][0],S[k][1],b["shape"],c,t))
        print(len(tasks),"tasks",flush=True); res=[]
        with Pool(NP,initializer=init) as p:
            for r in p.imap_unordered(run,tasks):
                res.append(r); json.dump(res,open(os.path.join(HERE,"results/pkg_curves.json"),"w"),indent=0)
                print(r["key"],r["cool"],r["inlet"],r.get("P",{}) and r["P"]["TBs"],flush=True)
