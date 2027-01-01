#!/usr/bin/env python3
"""FORWARD-LOOKING PROJECTION (not a sim of proven parts). Gen-3 (~2031-2035) and Gen-4 (~2036+) concept knobs pushed BEYOND the ceiling-v4
allowed ranges and run through the unchanged ceiling-v4 tower model (work copy, read-only). Every knob beyond ceiling is an ASSUMPTION (A);
results are model extrapolations outside the validated range. GPU watts kept at Gen-2 values (A). Writes ../results/ceramic/gen3_projection.json"""
import os,json,time
H=os.path.dirname(os.path.abspath(__file__)); C4=os.path.join(H,"..","work","prism-concept","ceiling-v4","sims","ceiling_v4.py")
g={"__file__":C4,"__name__":"c4"}; src=open(C4).read(); exec(compile(src.split('\nif __name__=="__main__":')[0],C4,"exec"),g)
M=g["M"]; orig_cool=g["cool"]
EXTRA={"C6a":dict(Rcav=25,Rtop=5.5),"C6b":dict(Rcav=20,Rtop=4.5),"C7":dict(Rcav=15,Rtop=3.5)}   # A: diamond/AlN-composite cavities + embedded two-phase
def cool(name):
    if name in EXTRA: d=orig_cool("C5"); d.update(cav_every=1,Rcav=M.mm(EXTRA[name]["Rcav"]),Rtop=M.mm(EXTRA[name]["Rtop"])); return d
    return orig_cool(name)
g["cool"]=cool
base=json.load(open(os.path.join(H,"..","work","prism-concept","ceiling-v4","results","ceiling_v4.json")))["results"]["Gen-2|ceiling"]["knobs"]
SETS={"Gen-2 ceiling (reference, model limits)":dict(base),
 "Gen-3 low (A)":dict(base,rateP=40,rows=4,loss_cut=4.5,wpe=0.35,cool="C6a",around=16,margin=0.07,E=0.45),
 "Gen-3 high (A)":dict(base,rateP=50,lam=256,rows=5,loss_cut=5.0,wpe=0.40,cool="C6b",around=24,topP=16,margin=0.05,E=0.35),
 "Gen-4 concept (A)":dict(base,rateP=64,lam=256,rows=6,loss_cut=5.0,wpe=0.45,cool="C7",around=24,topP=24,margin=0.05,E=0.25)}
# one-at-a-time from Gen-2 ceiling toward Gen-3 high, to show which invention carries the gain
for k,v in (("rateP",50),("lam",256),("rows",5),("wpe",0.40),("cool","C6b"),("around",24),("E",0.35),("margin",0.05)):
    SETS[f"one-at-a-time: {k}={v}"]=dict(base,**{k:v})
out={}
for nm,K in SETS.items():
    t0=time.time(); g["_C"].clear()
    try: f=g["family"]("Gen-2",K)
    except Exception as e: out[nm]=dict(error=str(e)); print(nm,"ERR",e,flush=True); continue
    if not f: out[nm]=dict(feasible=False); print(nm,"infeasible",flush=True); continue
    P=f["P"]; tb=P["n"]*P["TBs"]
    out[nm]=dict(knobs=K,P_TBs=round(tb,1),pkg_kW=round(P["pkg_W"]/1000,1),wall_kW=round(P["wall_W"]/1000,1),TBs_per_pkg_kW=round(tb/(P["pkg_W"]/1000),1),bits=P["bits"],rate=P["rate"],n=P["n"],secs=round(time.time()-t0))
    print(nm,out[nm],flush=True)
json.dump(out,open(os.path.join(H,"..","results","ceramic","gen3_projection.json"),"w"),indent=1,default=str)
