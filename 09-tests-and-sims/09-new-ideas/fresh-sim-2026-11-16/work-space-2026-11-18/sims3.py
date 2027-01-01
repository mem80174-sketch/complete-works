#!/usr/bin/env python3
"""PHASE 2c: recombination tables from saved results only (no ev() calls). Reads cmp_fill.json (Gen-1/Gen-2 per cell/line), part1 resize results, gen25/gen34 projections,
tiers_gens_organize key points. Finds ladder gaps (ratio between neighbouring slots) and per-tier best by TB/s, by TB/s per kW and cheapest by cost index."""
import json, math
from pathlib import Path
H=Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"); OUT=Path(__file__).resolve().parent
P1=json.load(open(OUT/"results/space_sims_part1.json"))
cf=json.load(open(H/"results/cmp_fill.json"))["rows"]
resize={(r["key"],r["line"]):r for r in P1["B_resize"]}
LV={"Value":0,"Middle":1,"Best":2}; TI=["T1 Edge","T2 Workstation","T3 Datacentre","T4 Hyperscale"]
tab=[]
for r in cf:
    if r["version"]!="Cheapest/fastest": continue            # one row per cell/line; version = SKU timing variant, same TB/s
    cell=r["cell"].split("|") if "|" in r["cell"] else None
    gen,lv,tier=r["cell"].split("|")
    for L in "CMP":
        x=r[L]; key=f"{gen}|{lv}|{tier}"
        rz=resize.get((key,L))
        tab.append(dict(gen=gen,level=lv,tier=tier,line=L,TBs=x["TBs"],kW=x["kW"],TBs_per_kW=round(x["TBs"]/x["kW"],1),cost_idx=x["cost_idx"],
                        resize_gain_pct=(rz["gain_pct"] if rz else 0.0)))
RES={"table":tab}
# per tier x gen x line: best by TB/s, best by TB/s/kW, cheapest cost index
best=[]
for gen in ("Gen-1","Gen-2"):
    for t in TI:
        for L in "CMP":
            xs=[x for x in tab if x["gen"]==gen and x["tier"]==t and x["line"]==L]
            if not xs: continue
            b1=max(xs,key=lambda z:z["TBs"]); b2=max(xs,key=lambda z:z["TBs_per_kW"]); b3=min(xs,key=lambda z:z["cost_idx"] if z["cost_idx"] else 1e9)
            best.append(dict(gen=gen,tier=t,line=L,n_levels=len(xs),best_TBs=b1["level"],best_TBs_val=b1["TBs"],best_eff=b2["level"],best_eff_val=b2["TBs_per_kW"],cheapest=b3["level"],cheapest_idx=b3["cost_idx"]))
RES["best_per_tier"]=best
# ladder gaps: order cells within a gen/line by TB/s; ratio of neighbours
gaps=[]
for gen in ("Gen-1","Gen-2"):
    for L in "CMP":
        xs=sorted([x for x in tab if x["gen"]==gen and x["line"]==L],key=lambda z:z["TBs"])
        for a,b in zip(xs,xs[1:]):
            gaps.append(dict(gen=gen,line=L,lo=f'{a["level"]}|{a["tier"]}',lo_TBs=a["TBs"],hi=f'{b["level"]}|{b["tier"]}',hi_TBs=b["TBs"],ratio=round(b["TBs"]/a["TBs"],2)))
RES["ladder_gaps"]=sorted(gaps,key=lambda z:-z["ratio"])
RES["ladder_gap_summary"]={g:dict(max_ratio=max(z["ratio"] for z in gaps if z["gen"]==g),median_ratio=sorted(z["ratio"] for z in gaps if z["gen"]==g)[len([1 for z in gaps if z["gen"]==g])//2]) for g in ("Gen-1","Gen-2")}
# bottom of the ladder: smallest saved rows (scale extremes) vs T1 Edge
kp=json.load(open(H/"results/tiers_gens_organize_2026_11_17.json"))["key_points"]
RES["bottom_points"]=[dict(name=k["name"],TBs=k["row"]["TBs"],pkg_W=k["row"]["pkg_W"],bits=k["row"]["bits"],gen=k["row"]["gen"],line=k["row"]["line"]) for k in kp]
RES["T1_edge_min_TBs"]={g:min(x["TBs"] for x in tab if x["gen"]==g and x["tier"]=="T1 Edge") for g in ("Gen-1","Gen-2")}
# Gen-2.5 / 3 / 4 saved projections: best shape by TB/s and by TB/s per kW (P line)
g25=json.load(open(H/"results/gen25_projection.json"))["rows"]; g34=json.load(open(H/"results/gen34_cmp_projection.json"))["rows"]
proj=[]
def add(src,rows):
    for k,v in rows.items():
        if not v.get("feasible",True) or "P" not in v: continue
        gname,shape=k.split("|")[0],k.split("|")[1]
        proj.append(dict(src=src,gen=gname,shape=shape,C=v["C"]["pkg_TBs"],M=v["M"]["pkg_TBs"],P=v["P"]["pkg_TBs"],P_kW=v["P"]["pkg_kW"],P_eff=v["P"]["TBs_per_pkg_kW"],P_margin=v["P"]["margin"],P_towers=v["P"]["towers"]))
add("gen25",g25); add("gen34",g34)
RES["projections"]=proj
bestp={}
for p in proj:
    k=p["gen"]; 
    if k not in bestp or p["P"]>bestp[k]["P"]: bestp[k]=p
RES["best_projection_by_TBs"]=bestp
beste={}
for p in proj:
    k=p["gen"]
    if k not in beste or p["P_eff"]>beste[k]["P_eff"]: beste[k]=p
RES["best_projection_by_eff"]=beste
json.dump(RES,open(OUT/"results/space_sims_part3.json","w"),indent=1)
print("part3 done",RES["ladder_gap_summary"],RES["T1_edge_min_TBs"]); print([ (g["gen"],g["line"],g["lo"],g["hi"],g["ratio"]) for g in RES["ladder_gaps"][:6]])
print({k:(v["shape"],v["P"],v["P_eff"]) for k,v in bestp.items()}); print({k:(v["shape"],v["P"],v["P_eff"]) for k,v in beste.items()})
