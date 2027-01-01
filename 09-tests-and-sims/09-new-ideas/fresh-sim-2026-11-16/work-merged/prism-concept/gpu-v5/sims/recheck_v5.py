#!/usr/bin/env python3
"""Recheck pass for gpu_v5.json: (1) fix cells whose 30-stack recheck went over the package cap (MC noise) by re-running with a tighter
internal cap until the 30-stack result is <= cap; (2) C<M<P in every cell; (3) Value<=Middle<=Best per tier (else flag 'sell lower build');
(4) GPU-saving sensitivity (pessimistic/optimistic assumptions)."""
import os, sys, json
H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.argv=[os.path.join(H,"gpu_v5.py")]
src=open(os.path.join(H,"gpu_v5.py")).read().split('if __name__=="__main__":')[0]; g={"__name__":"x","__file__":os.path.join(H,"gpu_v5.py")}; exec(src,g)
P=os.path.join(H,"..","results","gpu_v5.json"); D=json.load(open(P)); sv=D["gpu_best"]; fixed=[]
for key,c in D["cells"].items():
    cap=c["cap_kW"]
    if cap and any(x["pkg_kW"]>cap for x in c["family"].values()):
        gen,lv,tier=key.split("|"); inner=cap
        for _ in range(8):
            inner*=0.97; T=g["TIERS"][tier]; gW=T["gpu"]*(1-sv["total"]); g["GPU"][gen]=gW; g["GPU_FLUX"][gen]=gW/1600; g["_C"].clear()   # FIX (fresh sim pass): cache key omits GPU watts
            ex={k:v for k,v in c["knobs"].items() if k in("inlet","margin","around","topP","shape") and v is not None}; ex.update(intercept=6.0) if ex.get("topP") else None; K=g["knobs"](gen,lv,tier,ex); f=g["family"](gen,K,inner*1000)   # FIX (fresh pass): on-top towers need the intercept that the gpu_v5 loop set with them
            r=g["rows_of"](f,gW)
            if r and all(x["pkg_kW"]<=cap for x in r.values()): break
        c["family"]=r; c["recheck"]=f"refit under {cap} kW cap"; fixed.append(key)
        c["order_ok"]=bool(r) and r["C"]["bits"]<r["M"]["bits"]<r["P"]["bits"] and r["C"]["pkg_TBs"]<r["M"]["pkg_TBs"]<r["P"]["pkg_TBs"]
lev={}
for gen in ("Gen-1","Gen-2"):
    for tier in g["TIERS"]:
        v=[D["cells"][f"{gen}|{lv}|{tier}"]["family"]["P"]["pkg_TBs"] for lv in ("Value","Middle","Best")]
        lev[f"{gen}|{tier}"]=dict(P_TBs=v,monotone=v[0]<=v[1]<=v[2],advice="all 3 builds" if v[0]*1.1<v[1]*1.0 and v[1]*1.1<v[2] else "sell one build (best-value) in this tier")
sens={"pessimistic (laser 0.30 pJ/b, no gating, keep 50 % HBM control, no guardband cut, d0 15 mm)":g["gpu_saving"](15,laser_pJ=0.30,keep_hbm_ctrl=0.5,guardband=0.0,gate=False),
      "base":sv,"optimistic (laser 0.10, gating, keep 20 %, guardband 8 %, d0 5 mm)":g["gpu_saving"](5,laser_pJ=0.10,keep_hbm_ctrl=0.2,guardband=0.08)}
D["recheck"]=dict(fixed_cells=fixed,all_order_ok=all(c["order_ok"] for c in D["cells"].values()),all_under_cap=all(not c["cap_kW"] or all(x["pkg_kW"]<=c["cap_kW"] for x in c["family"].values()) for c in D["cells"].values()),
                  levels=lev,gpu_sensitivity=sens)
json.dump(D,open(P,"w"),indent=1)
print(json.dumps(D["recheck"],indent=1))
