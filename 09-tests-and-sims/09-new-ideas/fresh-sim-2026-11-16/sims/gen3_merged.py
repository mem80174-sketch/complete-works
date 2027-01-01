#!/usr/bin/env python3
"""MERGE M5/M6: Gen-3/Gen-4 PROJECTIONS (not proven sims) and cut-down versions, rerun on the main job's work-merged ceiling-v4 model
(per-call fixed RNG + M1 shape knob). Set definitions copied verbatim from parallel-shapes-gen3/sims/t5_gen3_gen4.py (read-only; that
folder is not written). New cooling levels C6a/C6b/C7 are (A). Writes ../results/gen3_merged.json"""
import os,json,time
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,"..","work-merged","prism-concept"); C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
G={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),G)
M=G["M"]; oc=G["cool"]; EXTRA={"C6a":dict(Rcav=25,Rtop=5.5),"C6b":dict(Rcav=20,Rtop=4.5),"C7":dict(Rcav=15,Rtop=3.5)}
def cool(name,shape="square"):
    if name in EXTRA:
        d=oc("C5",shape); d.update(cav_every=1,Rcav=M.mm(EXTRA[name]["Rcav"]),Rtop=M.mm(EXTRA[name]["Rtop"])); return d
    return oc(name,shape)
G["cool"]=cool
KN=json.load(open(os.path.join(H,"..","work-rngfix","prism-concept","ceiling-v4","results","ceiling_v4.json")))["results"]
base=dict(KN["Gen-2|ceiling"]["knobs"])
SETS={"Gen-2 ceiling (reference)":dict(base),
 "Gen-3 low (A)":dict(base,rateP=40,rows=4,loss_cut=4.5,wpe=0.35,cool="C6a",around=16,margin=0.07,E=0.45),
 "Gen-3 mid (A)":dict(base,rateP=45,lam=192,rows=4,loss_cut=4.75,wpe=0.375,cool="C6b",around=20,topP=14,margin=0.06,E=0.40),
 "Gen-3 high (A)":dict(base,rateP=50,lam=256,rows=5,loss_cut=5.0,wpe=0.40,cool="C6b",around=24,topP=16,margin=0.05,E=0.35),
 "Gen-4 low (A)":dict(base,rateP=56,lam=256,rows=5,loss_cut=5.0,wpe=0.42,cool="C7",around=24,topP=20,margin=0.05,E=0.30),
 "Gen-4 high (A)":dict(base,rateP=64,lam=256,rows=6,loss_cut=5.0,wpe=0.45,cool="C7",around=24,topP=24,margin=0.05,E=0.25)}
CUT={"Edge server card (GPU 350 W, 4 towers, 1.2 kW cap)":dict(gen="Gen-1",key="Gen-1|today",gpuW=350,K=dict(around=4),cap=1200),
 "Workstation / budget (GPU 600 W, 4 towers, 2 kW cap)":dict(gen="Gen-1",key="Gen-1|today",gpuW=600,K=dict(around=4),cap=2000),
 "Laptop / small device (GPU 60 W, 1 tower, 150 W cap)":dict(gen="Gen-1",key="Gen-1|today",gpuW=60,K=dict(around=1),cap=150),
 "Partial build: 2 towers on a Gen-1 GPU (no cap)":dict(gen="Gen-1",key="Gen-1|today",gpuW=1000,K=dict(around=2),cap=None),
 "Gen-2 near, half package (6 towers, 2.5 kW cap)":dict(gen="Gen-2",key="Gen-2|near",gpuW=1200,K=dict(around=6,topP=0,intercept=None),cap=2500)}
def run(a):
    kind,nm,shape=a; G["_C"].clear(); t0=time.time(); gw=None
    if kind=="gen": K=dict(SETS[nm],shape=shape); gen="Gen-2"; cap=None
    else:
        c=CUT[nm]; gen=c["gen"]; K=dict(KN[c["key"]]["knobs"],**c["K"],shape=shape); K["g1fixed"]=True; cap=c["cap"]; gw=G["GPU"][gen]; G["GPU"][gen]=c["gpuW"]
    try: f=G["family"](gen,K,cap)
    finally:
        if gw is not None: G["GPU"][gen]=gw
    if not f: return kind,nm,shape,dict(feasible=False)
    P=f["P"]; tb=P["n"]*P["TBs"]; return kind,nm,shape,dict(pkg_TBs=round(tb,1),pkg_kW=round(P["pkg_W"]/1e3,2),TBs_per_pkg_kW=round(tb/(P["pkg_W"]/1e3),1),towers=P["n"],secs=round(time.time()-t0))
if __name__=="__main__":
    T=[("gen",n,s) for n in SETS for s in ("square","rect4","hollow_rect4_c20","hollow_rect4_c30")]+[("cut",n,s) for n in CUT for s in ("square","rect4")]
    T.sort(key=lambda x:-("Gen-4" in x[1])-("high" in x[1])); out={}
    with Pool(int(os.environ.get("NP","2"))) as p:
        for kind,nm,s,r in p.imap_unordered(run,T):
            out[f"{kind}|{nm}|{s}"]=r; print(kind,nm,s,r,flush=True); json.dump(out,open(os.path.join(H,"..","results","gen3_merged.json"),"w"),indent=1)
    print("DONE")
