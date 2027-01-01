#!/usr/bin/env python3
"""Prism-location alternates (project 12 Nov 7:41 / 8:07 PM): hybrid shaft-then-edge (preferred) vs shaft-only, edge-only, in-layer.
The tower model has no geometry switch for location, so each alternate is screened ONLY through its optical-loss difference (A):
 - shaft-only: no mid-stack transition (concept s17.8: ~1 dB redirect, ~4 dB with a WDM demux) -> loss_cut +1 dB (and +4 dB case);
   packing of 375-480 columns up one shaft is NOT modelled (concept s17.8 says it does not fit a 3,000-bit tower).
 - edge-only: longer path along the outside of every layer, assumed +1 dB extra loss (A); cooling benefit not modelled.
 - in-layer prisms: an extra die crossing per layer, assumed +2 dB extra loss (A).
Runs the RNG-fixed ceiling-v4 model. Writes ../results/location_screen.json"""
import os,json
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work-rngfix","prism-concept")); C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
g={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),g)
KN=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]; out={}
for key in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    gen=key.split("|")[0]; K0=dict(KN[key]["knobs"]); lc=K0.get("loss_cut",0.0)
    for nm,d in (("hybrid shaft-then-edge (design)",0.0),("shaft-only, redirect transition removed (+1 dB)",1.0),("shaft-only vs WDM-demux transition (+4 dB)",4.0),
                 ("edge-only (-1 dB, A)",-1.0),("in-layer prisms (-2 dB, A)",-2.0)):
        K=dict(K0,loss_cut=lc+d); g["_C"].clear(); f=g["family"](gen,K)
        out[f"{key}|{nm}"]=(dict(loss_cut=lc+d,P_TBs=round(f["P"]["n"]*f["P"]["TBs"],1),pkg_kW=round(f["P"]["pkg_W"]/1000,2),wall_kW=round(f["P"]["wall_W"]/1000,2),bits=f["P"]["bits"]) if f else dict(loss_cut=lc+d,feasible=False))
        print(key,nm,out[f"{key}|{nm}"],flush=True)
json.dump(out,open(os.path.join(H,"..","results","location_screen.json"),"w"),indent=1)
