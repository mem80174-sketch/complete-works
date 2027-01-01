#!/usr/bin/env python3
"""Own second check for MERGE M1 (does the rectangle gain come from side-wall cooling or lane edge?).
Loads the work-merged ceiling_v4 model in memory (read-only), takes the RNG-fixed chosen knobs, and for each shape runs:
full shape / side-wall cooling only (edge kept 44 mm) / lane edge only (side kept 44 mm). Writes ../results/shape_sidecheck.json"""
import os,json
H=os.path.dirname(os.path.abspath(__file__)); WM=os.path.join(H,"..","work-merged","prism-concept"); WR=os.path.join(H,"..","work-rngfix","prism-concept")
C4=os.path.join(WM,"ceiling-v4","sims","ceiling_v4.py")
g={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),g)
KN=json.load(open(os.path.join(WR,"ceiling-v4","results","ceiling_v4.json")))["results"]; S0=json.loads(json.dumps(g["SHAPE"])); out={}
for key in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    gen=key.split("|")[0]; K0=dict(KN[key]["knobs"]); K0["g1fixed"]=key.endswith("today")
    for shp in ("square","rect4","rect8","hollow_rect4_c20","hollow_rect4_c30"):
        for mode in ("full","side only","edge only"):
            g["SHAPE"].clear(); g["SHAPE"].update(json.loads(json.dumps(S0)))
            if mode=="side only": g["SHAPE"][shp]["edge_um"]=44000
            if mode=="edge only": g["SHAPE"][shp]["side_mm"]=44.0
            g["_C"].clear(); f=g["family"](gen,dict(K0,shape=shp))
            out[f"{key}|{shp}|{mode}"]=round(f["P"]["n"]*f["P"]["TBs"],1) if f else None
            print(key,shp,mode,out[f"{key}|{shp}|{mode}"],flush=True)
json.dump(out,open(os.path.join(H,"..","results","shape_sidecheck.json"),"w"),indent=1)
