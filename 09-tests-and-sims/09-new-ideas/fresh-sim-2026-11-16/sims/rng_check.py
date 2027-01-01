#!/usr/bin/env python3
"""Reproducibility check: the link model (verification/redesign.py) draws from one module-level RNG (seed 23), so a cell's result
depends on how many draws came before it. Re-evaluate fixed knobs under different RNG seeds and report the spread."""
import os,sys,json,io,contextlib,numpy as np
W="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work/prism-concept"; GV=f"{W}/gpu-v5/sims/gpu_v5.py"
g={"__file__":GV,"__name__":"g5"}; sys.argv=[GV]
with contextlib.redirect_stdout(io.StringIO()): exec(open(GV).read().split('if __name__=="__main__":')[0],g)
F=json.load(open(f"{W}/gpu-v5/results/gpu_v5.json")); sv=F["gpu_best"]; out={}
for cell in ("Gen-2|Best|T4 Hyperscale","Gen-2|Value|T2 Workstation","Gen-1|Value|T3 Datacentre"):
    gen,lv,tier=cell.split("|"); kn=F["cells"][cell]["knobs"]; ex={k:kn[k] for k in ("inlet","margin","around","topP")}
    if kn["topP"]: ex["intercept"]=6.0
    vals=[]
    for seed in (23,1,2,3,4,5):
        g["R"].rng=np.random.default_rng(seed) if hasattr(g["R"],"rng") else None
        for mod in [m for m in sys.modules.values() if hasattr(m,"rng") and "redesign" in getattr(m,"__name__","")]: mod.rng=np.random.default_rng(seed)
        K,f,gW,cap=g["run_cell"](gen,lv,tier,sv,ex); vals.append(None if not f else round(f["P"]["n"]*f["P"]["TBs"],1))
    out[cell]=dict(values=vals,spread_pct=round(100*(max(v for v in vals if v)/min(v for v in vals if v)-1),2)); print(cell,out[cell],flush=True)
print("R has rng:",hasattr(g["R"],"rng"),[n for n,m in sys.modules.items() if hasattr(m,"rng")])
json.dump(out,open("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/results/rng_check.json","w"),indent=1)
