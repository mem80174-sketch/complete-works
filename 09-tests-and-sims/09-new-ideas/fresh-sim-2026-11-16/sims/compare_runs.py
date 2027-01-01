#!/usr/bin/env python3
"""Old-vs-new table across runs: fresh pass (work, shared RNG stream) -> RNG-fixed (work-rngfix) -> shape-merged (work-merged, if done).
Writes ../results/compare_runs.json and ../results/compare_runs.md"""
import os,json
H=os.path.dirname(os.path.abspath(__file__)); B=os.path.join(H,"..")
RUNS=[("fresh (old RNG)","work"),("RNG-fixed","work-rngfix"),("shape-merged","work-merged")]
def J(run,*p):
    f=os.path.join(B,run,"prism-concept",*p); return json.load(open(f)) if os.path.exists(f) else None
rows={}
def put(name,vals): rows[name]=vals
v={}
for lab,run in RUNS:
    c4=J(run,"ceiling-v4","results","ceiling_v4.json"); bc=J(run,"base-v6","results","base_cells.json"); t6=J(run,"base-v6","results","tiers_v6.json"); cs=J(run,"base-v6","results","cost_supply_v6.json"); rk=J(run,"ceiling-v4","results","rack_v4.json")
    d={}
    if c4:
        for k,x in c4["results"].items(): d[f"ceiling-v4 {k} P package TB/s"]=x["family"]["P"]["pkg_TBs"]; d[f"ceiling-v4 {k} shape"]=x["knobs"].get("shape","square")
    if rk:
        s3=[s for s in rk["steps"]["Gen-2|ceiling"] if s["step"].startswith("S3")][0]; d["rack_v4 Gen-2 ceiling S3 rack TB/s per kW"]=s3["rack_TBs_per_kW"]
    if bc:
        for k in ("Gen-1|Best|T4 Hyperscale","Gen-2|Best|T4 Hyperscale","Gen-2|Middle|T4 Hyperscale","Gen-2|Value|T4 Hyperscale","Gen-2|Value|T3 Datacentre","Gen-1|Value|T3 Datacentre","Gen-2|Value|T2 Workstation","Gen-2|Value|T1 Edge"):
            if k in bc["cells"]: x=bc["cells"][k]["v6"]["P"]; d[f"base-v6 pref {k} delivered TB/s"]=x["delivered_TBs"]; d[f"base-v6 pref {k} pkg kW"]=x["pkg_kW_with_base"]
    if t6:
        for sk,sc in t6["scenarios"].items():
            g=sk.split("|")[0]
            for i,l in enumerate(sc["ladder"]):
                nm=("Cheapest","In-between","Best")[i]; d[f"tiers {g} {nm} pkg geo-mean TB/s"]=round(l["pkg_gm"],1); d[f"tiers {g} {nm} rack geo-mean TB/s per kW"]=round(l["rack_gm"],1)
    if cs:
        for g,rr in cs["gens"].items():
            for r in rr: d[f"cost {g} {r['tier']} {r['cell'].split('|',1)[1]} x VR NVL72"]=r["x_NVL72"]; d[f"cost {g} {r['tier']} {r['cell'].split('|',1)[1]} rack TB/s per kW"]=r["rack_TBs_kW"]
    v[lab]=d
keys=[]
for lab in v:
    for k in v[lab]:
        if k not in keys: keys.append(k)
md=["| Number | "+" | ".join(l for l,_ in RUNS)+" | change fresh→fixed | change fixed→merged |","|---|"+"---|"*(len(RUNS)+2)]
def ch(a,b):
    if isinstance(a,(int,float)) and isinstance(b,(int,float)) and a: return f"{100*(b/a-1):+.1f} %"
    return "—" if a==b or b is None else "changed"
for k in keys:
    vals=[v[l].get(k) for l,_ in RUNS]
    md.append(f"| {k} | "+" | ".join("—" if x is None else (f"{x:,.1f}" if isinstance(x,float) else str(x)) for x in vals)+f" | {ch(vals[0],vals[1])} | {ch(vals[1],vals[2])} |")
json.dump(v,open(os.path.join(B,"results","compare_runs.json"),"w"),indent=1); open(os.path.join(B,"results","compare_runs.md"),"w").write("\n".join(md)+"\n"); print(len(keys))
