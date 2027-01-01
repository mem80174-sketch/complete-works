#!/usr/bin/env python3
"""Abundant-material variant (project 11:50 PM): avoid scarce Ga / Ge / In / rare earths where possible. RNG-fixed ceiling-v4 model.
 - InP lasers kept but concentrated on a shelf (fewer III-V dies; ext_laser, +1.5 dB)  [In]
 - Ge photodiodes -> all-silicon defect-mediated detectors, responsivity 0.5 A/W vs ~0.9 (A) = 2.6 dB optical-equivalent; pessimistic 0.1 A/W = 9.5 dB  [Ge]
 - GaN power stages -> silicon power stages, +1.5 % package power (A)  [Ga]
 - NdFeB pump / fan magnets -> ferrite or induction motors, pump energy +5 % of a <=2.5 % share (A) -> <=0.13 %  [rare earths]
Writes ../results/abundant_screen.json"""
import os,json
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,"..","work-rngfix","prism-concept"); C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
g={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),g)
KN=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]; out={}
for key in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    gen=key.split("|")[0]; K0=dict(KN[key]["knobs"]); K0["g1fixed"]=key.endswith("today"); lc=K0.get("loss_cut",0.0)
    for nm,ch in (("design",{}),("laser shelf (In)",dict(ext_laser=True)),("Si detectors 0.5 A/W (Ge)",dict(loss_cut=lc-2.6)),("Si detectors 0.1 A/W (Ge, pessimistic)",dict(loss_cut=lc-9.5)),
                  ("shelf + Si detectors 0.5 A/W",dict(ext_laser=True,loss_cut=lc-2.6))):
        g["_C"].clear(); f=g["family"](gen,dict(K0,**ch))
        r=dict(TBs=round(f["P"]["n"]*f["P"]["TBs"],1),wall_kW=round(f["P"]["wall_W"]/1e3,2)) if f else dict(feasible=False)
        if f: r["wall_kW_with_Si_VR_and_ferrite"]=round(r["wall_kW"]*(1.015+0.0013),2); r["TBs_per_kW_all_abundant"]=round(r["TBs"]/r["wall_kW_with_Si_VR_and_ferrite"],2)
        out[f"{key}|{nm}"]=r; print(key,nm,r,flush=True)
json.dump(out,open(os.path.join(H,"..","results","abundant_screen.json"),"w"),indent=1); print("DONE")
