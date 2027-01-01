#!/usr/bin/env python3
"""Second method for the vented-enclosure performance claim: rerun the real tower model (ceiling-v4 family, and the base-v6 cell)
with the tower thermal margin set to 15 %, 10 % (current) and 5 % (vent floor) and see whether TB/s actually moves (is the design thermally bound?)."""
import os,sys,json,io,contextlib
W="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work/prism-concept"
src=open(f"{W}/ceiling-v4/sims/ceiling_v4.py").read().split('\nif __name__=="__main__":')[0]
g={"__file__":f"{W}/ceiling-v4/sims/ceiling_v4.py","__name__":"cv4"}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
R=json.load(open(f"{W}/ceiling-v4/results/ceiling_v4.json"))["results"]; out={}
for key in ("Gen-1|today","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling"):
    K=dict(R[key]["knobs"]); gen=key.split("|")[0]; row={}
    for m in (0.15,0.10,0.07,0.05):
        K2=dict(K,margin=m); f=g["family"](gen,K2)
        row[m]=None if not f else round(f["P"]["n"]*f["P"]["TBs"],1)
    out[key]=dict(knob_margin=K["margin"],P_TBs=row); print(key,K["margin"],row,flush=True)
json.dump(out,open("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/results/headroom_check.json","w"),indent=1)
