#!/usr/bin/env python3
"""Does a 5 % tower margin (vented enclosure floor) raise DELIVERED TB/s in the base-v6 preferred cells? (endpoint layer may cap it)"""
import io,contextlib,json,sys,os
W="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work/prism-concept/base-v6/sims"; os.chdir(W); sys.path.insert(0,W)
src=open("base_v6.py").read().split('\nif __name__=="__main__":')[0]
g={"__file__":os.path.join(W,"base_v6.py"),"__name__":"bv6"}
with contextlib.redirect_stdout(io.StringIO()): exec(src,g)
g["CFG"].update(g["VARIANTS"]["pref"]); out={}
for cellk in ("Gen-2|Best|T4 Hyperscale","Gen-2|Value|T4 Hyperscale","Gen-1|Value|T3 Datacentre"):
    gen,lv,tier=cellk.split("|"); row={}
    for m in (0.10,0.05):
        g["PRED_MARGIN"]=m
        with contextlib.redirect_stdout(io.StringIO()): c=g["cell"](gen,lv,tier,None)
        x=c["v6"]["P"]; row[m]=dict(delivered=x["delivered_TBs"],built=x["TBs"],kW=x["pkg_kW_with_base"],knobs=c["v6_knobs"])
    out[cellk]=row; print(cellk,row,flush=True)
json.dump(out,open("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/results/headroom_base_v6.json","w"),indent=1,default=str)
