#!/usr/bin/env python3
"""How much better with more package power / cooling? Private, Best + Middle levels, v3 upgrades, package caps 4-35 kW.
Re-uses the model part of lineup_v3.py (executed up to the lineup loop)."""
import os, json
H=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(H,"lineup_v3.py")).read().split("rows=[]")[0]
g={"__file__":os.path.join(H,"lineup_v3.py")}; exec(src,g)
out={}
for gen in ("Gen-1","Gen-2"):
    for lv in ("Middle","Best"):
        L=g["LEVELS"][lv]; res=[]
        for cap_kW in (4,6,8,10,12,15,20,25,35):
            w=1024
            while g["fits"]("P",w+512,gen,L,cap_kW*1000) and w<120000: w+=512
            x=g["ev"]("P",w,gen,L) if w>1024 and g["fits"]("P",w,gen,L,cap_kW*1000) else None
            res.append(dict(cap_kW=cap_kW,bits=None if x is None else w,pkg_TBs=None if x is None else round(x["n"]*x["TBs"]),pkg_kW=None if x is None else round(x["pkg_W"]/1000,1),
                            limit=None if x is None else ("package power" if g["fits"]("P",w+512,gen,L,None) else "tower heat / link / pitch")))
        out[f"{gen} {lv} Private"]=res
json.dump(out,open(os.path.join(H,"power_sensitivity.json"),"w"),indent=1)
for k,v in out.items(): print(k,[(r["cap_kW"],r["pkg_TBs"],r["limit"]) for r in v])
