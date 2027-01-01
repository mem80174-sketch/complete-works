#!/usr/bin/env python3
"""Optional-suggested implementation option (NOT the conception): memory towers + latches rated hotter than the model's DRAM 85 C limit.
Method: the work-merged fixed-seed ceiling-v4 family is re-evaluated with the DRAM/tower temperature limit raised by +10 K (95 C) and +20 K (105 C), A;
GPU limit kept at 105 C (A). Inlets 30/45/55 C. Radiator area from the parallel-env-angles radiator stack (σT⁴ physics, its factors). Projection only."""
import os,json,math
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work-merged","prism-concept")); C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
g={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read.split('\nif __name__=="__main__":')[0],C4,"exec"),g)
KN=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]
D0=g["DT0"]; out={"earth":{},"radiator":{}}
for key in ("Gen-1|today","Gen-2|ceiling"):
    gen=key.split("|")[0]; K0=dict(KN[key]["knobs"]); K0["g1fixed"]=key.endswith("today"); out["earth"][key]={}
    for dT in (0,10,20):
        g["DT0"]=D0+dT
        for t in (30,45,55):
            g["_C"].clear; f=g["family"](gen,dict(K0,inlet=t))
            r=dict(TBs=round(f["P"]["n"]*f["P"]["TBs"],1),wall_kW=round(f["P"]["wall_W"]/1e3,2)) if f else None
            out["earth"][key][f"+{dT}K|{t}C"]=r; print(key,dT,t,r,flush=True)
g["DT0"]=D0
s=5.670374419e-8; q=lambda T:2*0.9*s*(T+273.15)**4-150
plain=1605.0; stack45=0.839*0.821*0.975*0.986
for T in (45,60,80,95,105):
    a=plain*stack45*q(45)/q(T); out["radiator"][f"{T}C"]=dict(area_m2=round(a),cut_pct=round(100*(1-a/plain),1))
out["radiator"]["latch_methods_only_45C_no_ceramic"]=dict(area_m2=round(plain*0.839*0.975*0.986),cut_pct=round(100*(1-0.839*0.975*0.986),1))
json.dump(out,open(os.path.join(H,"..","results","hot_tower_screen.json"),"w"),indent=1); print(json.dumps(out["radiator"]))
