#!/usr/bin/env python3
"""Fallback check: Gen-3 low/mid projection if the new C6a/C6b cooling levels fail -> keep Gen-2's C5 cooling (square towers, work-merged model).
Writes ../results/gen3_c5_fallback.json"""
import os,json,sys
sys.argv=["x"]; H=os.path.dirname(os.path.abspath(__file__)); exec(open(os.path.join(H,"gen3_merged.py")).read().rsplit('if __name__=="__main__":',1)[0])
out={}
for nm in ("Gen-3 low (A)","Gen-3 mid (A)"):
    K=dict(SETS[nm],cool="C5",shape="square"); G["_C"].clear(); f=G["family"]("Gen-2",K)
    out[nm+" with C5"]=dict(pkg_TBs=round(f["P"]["n"]*f["P"]["TBs"],1),pkg_kW=round(f["P"]["pkg_W"]/1e3,2)) if f else dict(feasible=False); print(nm,out[nm+" with C5"],flush=True)
json.dump(out,open(os.path.join(H,"..","results","gen3_c5_fallback.json"),"w"),indent=1)
