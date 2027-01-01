#!/usr/bin/env python3
"""Honesty check for the golden-ratio-squared pin result: is it the golden number, or just 'longer ellipse is better'?
Ellipse 3:1 and 4:1 through the same LBM (deterministic; seed 1116108 logged). Normalised with circle rows from nature_pins.json."""
import os,sys,json
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import nature_pins_lbm as N
from multiprocessing import Pool
if __name__=="__main__":
    R=os.environ.get("OUTDIR",os.path.join(H,"..","results")); base=json.load(open(os.path.join(R,"nature_pins.json")))
    out={"seed":1116108,"rows":{}}
    with Pool(2) as P:
        for k,r in P.imap_unordered(N.job,[(s,20,Re) for Re in (60,150) for s in ("ellipse 3:1","ellipse 4:1")]): out["rows"][k]=r; print(k,r,flush=True)
    for k,r in out["rows"].items():
        Re=k.split("Re")[1]; c0=base["rows"][f"circle|D20|Re{Re}"]; r["Q_rel"]=round(r["Q_lu"]/c0["Q_lu"],3); r["dP_rel"]=round(r["dP_lu"]/c0["dP_lu"],3); r["merit_rel"]=round(r["Q_rel"]/r["dP_rel"]**(1/3),3)
    json.dump(out,open(os.path.join(R,"nature_pins_aspect.json"),"w"),indent=1); print("DONE")
