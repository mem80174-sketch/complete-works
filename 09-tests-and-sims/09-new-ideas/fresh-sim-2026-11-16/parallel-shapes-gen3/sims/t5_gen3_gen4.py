#!/usr/bin/env python3
"""TASK 2: Gen-3 (~2031-2035) and Gen-4 (~2036+) FORWARD PROJECTIONS + cut-down versions. NOT proven sims: every knob beyond the
ceiling-v4 allowed range is an ASSUMPTION (A) and the model is being used OUTSIDE its validated range.
Uses this folder's private copy of the ceiling-v4 model. New cooling levels (A): C6a/C6b = diamond or AlN-composite interlayer cavities +
embedded two-phase; C7 = Gen-4 (same idea, lower resistance). Shapes from Task 1 enter as edge/side multipliers (same patch as t1).
SEEDS: 3201 (primary) and 3202 (repeat). Writes ../results/t5_gen3_gen4.json"""
import os,sys,json,math,time
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import common
G=common.load_c4(); M=G["M"]; oc=G["cool"]
EXTRA={"C6a":dict(Rcav=25,Rtop=5.5),"C6b":dict(Rcav=20,Rtop=4.5),"C7":dict(Rcav=15,Rtop=3.5)}
def cool(name):
    if name in EXTRA: d=oc("C5"); d.update(cav_every=1,Rcav=M.mm(EXTRA[name]["Rcav"]),Rtop=M.mm(EXTRA[name]["Rtop"])); return d
    return oc(name)
G["cool"]=cool
KN=common.known_knobs(); base=dict(KN["Gen-2|ceiling"]["knobs"])
def P_rect(r,a=121.0): w=math.sqrt(a/r); return 2*(w+r*w)
SHAPES={"square (current)":dict(edge=44.0,side=44.0),"rect 4:1":dict(edge=P_rect(4),side=P_rect(4)),
        "hollow rect 4:1, 20 % coolant core":dict(edge=P_rect(4,121/0.8),side=P_rect(4,121/0.8)+P_rect(4,121/0.8*0.2))}
SETS={
 "Gen-2 ceiling (reference)":dict(base),
 "Gen-3 low (A)":dict(base,rateP=40,rows=4,loss_cut=4.5,wpe=0.35,cool="C6a",around=16,margin=0.07,E=0.45),
 "Gen-3 mid (A)":dict(base,rateP=45,lam=192,rows=4,loss_cut=4.75,wpe=0.375,cool="C6b",around=20,topP=14,margin=0.06,E=0.40),
 "Gen-3 high (A)":dict(base,rateP=50,lam=256,rows=5,loss_cut=5.0,wpe=0.40,cool="C6b",around=24,topP=16,margin=0.05,E=0.35),
 "Gen-4 low (A)":dict(base,rateP=56,lam=256,rows=5,loss_cut=5.0,wpe=0.42,cool="C7",around=24,topP=20,margin=0.05,E=0.30),
 "Gen-4 high (A)":dict(base,rateP=64,lam=256,rows=6,loss_cut=5.0,wpe=0.45,cool="C7",around=24,topP=24,margin=0.05,E=0.25)}
CUT={  # cut-down versions on TODAY's Gen-1 knobs (buildable sooner); GPU watts and power caps are ASSUMPTIONS
 "Edge server card (GPU 350 W, 4 towers, 1.2 kW cap)":dict(gen="Gen-1",key="Gen-1|today",gpuW=350,K=dict(around=4),cap=1200),
 "Workstation / budget (GPU 600 W, 4 towers, 2 kW cap)":dict(gen="Gen-1",key="Gen-1|today",gpuW=600,K=dict(around=4),cap=2000),
 "Laptop / small device (GPU 60 W, 1 tower, 150 W cap)":dict(gen="Gen-1",key="Gen-1|today",gpuW=60,K=dict(around=1),cap=150),
 "Partial build: 2 towers on a Gen-1 GPU (no cap)":dict(gen="Gen-1",key="Gen-1|today",gpuW=1000,K=dict(around=2),cap=None),
 "Gen-2 near, half package (6 towers, 2.5 kW cap)":dict(gen="Gen-2",key="Gen-2|near",gpuW=1200,K=dict(around=6,topP=0,intercept=None),cap=2500)}
def run(args):
    kind,nm,shape,seed=args; sh=SHAPES[shape]; G["EDGE_UM"]=sh["edge"]*1000; G["_SF"]["f"]=sh["side"]/44.0; common.set_seed(G,seed); t0=time.time()
    if kind=="gen":
        K=SETS[nm]; gen="Gen-2"; cap=None; gw=None
    else:
        c=CUT[nm]; gen=c["gen"]; K=dict(KN[c["key"]]["knobs"],**c["K"]); cap=c["cap"]; gw=G["GPU"][gen]; G["GPU"][gen]=c["gpuW"]
    try: f=G["family"](gen,K,cap)
    except Exception as e: return (kind,nm,shape,seed,dict(error=str(e)))
    finally:
        if gw is not None: G["GPU"][gen]=gw
    if not f: return (kind,nm,shape,seed,dict(feasible=False))
    P=f["P"]; tb=P["n"]*P["TBs"]
    return (kind,nm,shape,seed,dict(knobs=K,bits=P["bits"],rate=P["rate"],towers=P["n"],pkg_TBs=round(tb,1),pkg_kW=round(P["pkg_W"]/1000,2),wall_kW=round(P["wall_W"]/1000,2),
            TBs_per_pkg_kW=round(tb/(P["pkg_W"]/1000),1),instack_W_per_tower=P["instack"],margin=P["margin"],secs=round(time.time()-t0)))
if __name__=="__main__":
    T=[("gen",n,s,sd) for sd in (3201,3202) for n in SETS for s in SHAPES]+[("cut",n,s,sd) for sd in (3201,3202) for n in CUT for s in ("square (current)","rect 4:1")]
    T.sort(key=lambda x:-("Gen-4" in x[1])-("high" in x[1]))   # longest first
    out={"seeds":[3201,3202],"sets":SETS,"cut":CUT,"shapes":SHAPES,"cooling_A":EXTRA,"rows":{}}
    with Pool(int(os.environ.get("NP","3"))) as p:
        for kind,nm,shape,seed,r in p.imap_unordered(run,T):
            out["rows"][f"{seed}|{kind}|{nm}|{shape}"]=r; print(seed,kind,nm,shape,{k:v for k,v in r.items() if k!="knobs"},flush=True)
            json.dump(out,open(os.path.join(common.RES,"t5_gen3_gen4.json"),"w"),indent=1,default=str)
    print("DONE",flush=True)
