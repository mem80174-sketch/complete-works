#!/usr/bin/env python3
"""A13 reference add-on (17 Nov 2026 PT). Same copy of the model (work-a13-levers); not a lever from R40.
Shows which already-modelled in-stack cooling class (C1..C5, the earlier cooling classes) would make Gen-1 feasible at the three widths,
with and without the ALL-FOUR knob set (margin 0.10, inlet 26). Existing model knobs only. gpu60 case, around=1, seed 3203."""
import json, sys
from pathlib import Path
H = Path(__file__).resolve.parents[1]
sys.argv = [sys.argv[0]]
import importlib.util
spec = importlib.util.spec_from_file_location("a13", H/"sims/a13_gen1_levers_run_2026_11_17.py"); a13 = importlib.util.module_from_spec(spec); spec.loader.exec_module(a13)
Gmod = a13.Gmod; WORK = a13.WORK
Gmod["load_work"](WORK); Gw, _, W = Gmod["WORKS"][WORK]; g = Gw["g"]
cells = Gmod["load_cells"](WORK, "base_cells"); c = cells["Gen-1|Value|T2 Workstation"]
extra = {k: c["v6_knobs"][k] for k in ("inlet","margin","around","topP","shape")}; extra["around"]=1; extra["topP"]=0; extra["intercept"]=None
K0,_,_,_ = Gw["run"]("Gen-1","Value","T2 Workstation",extra); K0=dict(K0); K0.update(around=1,topP=0,intercept=None,shape=c["v6_knobs"]["shape"])
g["GPU"]["Gen-1"]=60.0; g["GPU_FLUX"]["Gen-1"]=60.0/1600
out=[]
for cool in ("C1","C2","C3","C4","C5"):
    for label,mod in (("baseline knobs",{}),("ALL FOUR knobs (margin 0.10, inlet 26)",{"margin":0.10,"inlet":26})):
        for w in (8192,12288,16384):
            for line in "CMP":
                K=dict(K0); K["cool"]=cool; K.update(mod); g["_C"].clear; a13.set_seed(g,3203)
                try: x=g["ev"](line,w,"Gen-1",K,stacks=4); out.append(dict(cool=cool,knobs=label,bits=w,line=line,ok=bool(x["ok"]),margin=x["margin"],worst=x["worst"],pitch=x["pitch"]))
                except Exception as e: out.append(dict(cool=cool,knobs=label,bits=w,line=line,ok=False,error=str(e)))
summ={}
for cool in ("C1","C2","C3","C4","C5"):
    for label in ("baseline knobs","ALL FOUR knobs (margin 0.10, inlet 26)"):
        sub=[r for r in out if r["cool"]==cool and r["knobs"]==label]
        summ[f"{cool} | {label}"]={str(w):[f"{r['line']}:{'ok' if r['ok'] else 'no'}({r.get('margin')})" for r in sub if r['bits']==w] for w in (8192,12288,16384)}
(H/"results/a13_ref_cooling_classes_2026_11_17.json").write_text(json.dumps(dict(rows=out,summary=summ),indent=1))
for k,v in summ.items: print(k,v)
