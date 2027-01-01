#!/usr/bin/env python3
"""SECOND METHOD for Task 1a: thermal-only check (no link model, no random numbers). Allowed in-stack heat (thermal ceiling) of one tower
vs side-wall cooling multiplier, using the tower thermal model directly. If the shape gains in t1 come from side cooling, the ceiling ratio
should roughly match the bits ratio found in t1 (bits are heat-bound; one 512-bit step = 9.1 % at Gen-1 today). Writes ../results/t6_side_check.json"""
import os,sys,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import common
G=common.load_c4(); M=G["M"]; oc=G["cool"]
out={}
for lvl in ("C1","C4","C5"):
    base=None
    for nm,f in (("square",1.0),("rect 4:1",55.0/44),("rect 8:1",70.0/44),("hollow sq f0.2 coolant",71.2/44),("hollow rect 4:1 f0.2 coolant",89.0/44),("hollow rect 4:1 f0.3 coolant",101.7/44),("no side wall at all",0.0)):
        G["_SF"]["f"]=f; c=M.ceiling(G["cool"](lvl)); base=base or c
        out[f"{lvl}|{nm}"]=dict(side_multiplier=round(f,2),ceiling_W=round(float(c),1),vs_square_pct=round(100*(c/base-1),1))
        print(lvl,nm,out[f"{lvl}|{nm}"],flush=True)
json.dump(out,open(os.path.join(common.RES,"t6_side_check.json"),"w"),indent=1)
