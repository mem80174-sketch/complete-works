# -*- coding: utf-8 -*-
"""Combine derating results, re-pick run, counters (cw/cm), combo search into rb_summary.json. All tier numbers = saved paper x survival (transfer), the-only classes."""
import json, os
HERE=os.path.dirname(os.path.abspath(__file__)); DER=os.path.join(os.path.dirname(HERE),"work-derate-2026-11-18/results")
S=json.load(open(DER+"/der_summary.json")); RB=json.load(open(HERE+"/results/rb_run.json")); RT=json.load(open(HERE+"/results/rb_tier.json")) if os.path.exists(HERE+"/results/rb_tier.json") else []
CS=json.load(open(HERE+"/results/cs_run.json")) if os.path.exists(HERE+"/results/cs_run.json") else {}
DS=S["commercial"]["datasheet"]; ST=S["commercial"]["strongest"]
def pk(r): return r["P"]["TBs_per_kW"] if r and r.get("feasible") and r.get("P") else None
O={"sets":{},"tiers":[],"DS":DS,"ST":ST}
for sk,v in RB.items:
    ver=v["verify"]; paper=pk(ver["Rbase|paper"])
    d={c:pk(ver["Rbase|"+c]) for c in ("paper","worst","mid","best","cw","cm")}
    d["s"]={c:(d[c]/paper if d[c] else None) for c in ("worst","mid","best","cw","cm")}
    d["TBs"]={c:ver["Rbase|"+c]["P"]["TBs"] if ver["Rbase|"+c].get("P") else None for c in ("paper","worst","mid","best","cw","cm")}
    d["repick"]=v["adopt"]; d["designs"]=v["designs"]
    d["Rmid"]={c:pk(ver["Rmid|"+c]) for c in ("paper","worst","mid","best","cw","cm")}
    O["sets"][sk]=d
NT={r["tid"]:r for r in RT}
cs={}
for sk,v in CS.items:
    c={}
    for ob,o in v.get("opt",{}).items:
        b=o["base_verify"]; ver=o["verify"]
        c[ob]=dict(design=o["design"],hist=o["hist"],
                   base={k:pk(b[k]) for k in b},opt={k:pk(ver[k]) for k in ver},
                   baseTBs={k:(b[k]["P"]["TBs"] if b[k].get("P") else None) for k in b},optTBs={k:(ver[k]["P"]["TBs"] if ver[k].get("P") else None) for k in ver})
    c["random"]=v.get("random"); cs[sk]=c
O["cs"]=cs
# tier cells
for t in S["tiers"]:
    sk=t["set"]; row=dict(gen=t["gen"],tier=t["tier"],paper=t["paper"],set=sk,mode=t["mode"],worst=t["worst"],mid=t["mid"],best=t["best"])
    ss=O["sets"][sk]
    if t["mode"]=="full": scw,scm=ss["s"]["cw"],ss["s"]["cm"]
    else:
        p=pk(RB[sk]["verify"]["Rbase|paper"]); ntw=NT.get(f"ntcw|{sk}"); ntm=NT.get(f"ntcm|{sk}")
        scw=pk(ntw)/p if ntw and p else None; scm=pk(ntm)/p if ntm and p else None
    row["bb_worst"]=None if scw is None else round(t["paper"]*scw,2); row["bb_mid"]=None if scm is None else round(t["paper"]*scm,2)
    c=cs.get(sk,{})
    ob="best_open" if t["mode"]=="full" else "best"
    if c.get(ob) and c[ob]["opt"].get("best") and c[ob]["base"].get("paper"):
        row["ceiling"]=round(t["paper"]*c[ob]["opt"]["best"]/c[ob]["base"]["paper"],2)
    else: row["ceiling"]=None
    row["gap_mid_to_ceiling"]=None if not row["ceiling"] else round(row["ceiling"]/row["mid"],2)
    row["bbmid_pct_of_ceiling"]=None if not row["ceiling"] or not row["bb_mid"] else round(100*row["bb_mid"]/row["ceiling"])
    row["verdict_worst"]="behind the datasheet" if row["worst"]<1 else ("modest (1 to 2x)" if row["worst"]<2 else ("clear (2 to 3x)" if row["worst"]<3 else "vast (3x or more)"))
    row["verdict_bbworst"]=None if row["bb_worst"] is None else ("behind" if row["bb_worst"]<1 else ("modest" if row["bb_worst"]<2 else ("clear" if row["bb_worst"]<3 else "vast")))
    row["verdict_paper"]="vast" if t["paper"]>=3 else ("clear" if t["paper"]>=2 else "modest")
    O["tiers"].append(row)
json.dump(O,open(HERE+"/results/rb_summary.json","w"),indent=1,default=str)
if __name__=="__main__":
    for r in O["tiers"]: print(r["gen"],r["tier"],r["paper"],r["worst"],r["mid"],r["best"],r["bb_worst"],r["bb_mid"],r["ceiling"],r["verdict_worst"],r["verdict_bbworst"])
    for sk,d in O["sets"].items: print(sk,{k:round(v,3) if v else v for k,v in d["s"].items})
