#!/usr/bin/env python3
"""Fallbacks if a demo fails (project, 16 Nov 2026 11:31 PM). For each lab-risk part, rerun the RNG-fixed ceiling-v4 model with the
fallback mechanism's knob (only where the model has a knob; everything else is taken from other result files and cited in the report).
Writes ../results/fallback_screen.json"""
import os,json
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,"..","work-rngfix","prism-concept"); C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
g={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),g)
KN=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]; out={}
def run(key,**ch):
    gen=key.split("|")[0]; K=dict(KN[key]["knobs"]); K["g1fixed"]=key.endswith("today"); K.update(ch); g["_C"].clear(); f=g["family"](gen,K)
    return dict(TBs=round(f["P"]["n"]*f["P"]["TBs"],1),wall_kW=round(f["P"]["wall_W"]/1e3,2)) if f else dict(feasible=False)
CASES={"design":{},
 "laser off-package (rack shelf, +1.5 dB)":dict(ext_laser=True),
 "discrete DFB array instead of comb (wpe 0.20, A)":dict(wpe=0.20),
 "fewer colours (32 per waveguide)":dict(lam=32),
 "slower latch (25 Gb/s lanes)":dict(rateP=25),
 "slowest latch (18 Gb/s lanes)":dict(rateP=18),
 "single-phase microfluidic (C4) if two-phase fails":dict(cool="C4"),
 "simpler cavities (C3+) if microfluidic fails":dict(cool="C3+"),
 "grating-coupler turns instead of prism (2 x 1.5 dB, A)":dict(loss_cut=None),
 "no towers on top of GPU (around only)":dict(topP=0,intercept=None)}
for key in ("Gen-2|ceiling","Gen-2|near","Gen-1|today"):
    for nm,ch in CASES.items():
        c=dict(ch)
        if "loss_cut" in c: c["loss_cut"]=KN[key]["knobs"].get("loss_cut",0.0)-3.0
        if key=="Gen-1|today" and ("cool" in c or "topP" in c or nm.startswith("slow")): continue
        out[f"{key}|{nm}"]=run(key,**c); print(key,nm,out[f"{key}|{nm}"],flush=True)
json.dump(out,open(os.path.join(H,"..","results","fallback_screen.json"),"w"),indent=1); print("DONE")
