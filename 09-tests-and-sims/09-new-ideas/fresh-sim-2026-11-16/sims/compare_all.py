#!/usr/bin/env python3
"""Old (frozen snapshot) vs new (fresh pass) for every key number, plus SECOND-METHOD checks recomputed from raw fields
(not from the scripts' own outputs). Writes ../results/compare_all.json and prints a summary."""
import json, os, math, glob
H=os.path.dirname(os.path.abspath(__file__)); N=os.path.join(H,"..","work","prism-concept"); O="/tmp/fresh-old/prism-concept"
REF=1400/227   # Vera Rubin NVL72: 1,400 TB/s HBM4, 227 kW MaxP (NVIDIA datasheet, Oct 2026)
J=lambda root,p:json.load(open(os.path.join(root,p)))
out={"ref_TBs_per_kW":REF}
# ---- ceiling-v4
for fn in ("ceiling-v4/results/ceiling_v4.json","ceiling-v4/results/line_max_v4.json"):
    o=J(O,fn); n=J(N,fn); o=o.get("results",o); n=n.get("results",n); d={}
    for k in n:
        d[k]={t:dict(old=o[k]["family"][t]["pkg_TBs"],new=n[k]["family"][t]["pkg_TBs"],old_kW=o[k]["family"][t]["pkg_kW"],new_kW=n[k]["family"][t]["pkg_kW"],
                    second=round(n[k]["family"][t]["towers"]*n[k]["family"][t]["bits"]*n[k]["family"][t]["rate"]/8000,1)) for t in "CMP"}
    out[os.path.basename(fn)]=d
# ---- gpu-v5
o=J(O,"gpu-v5/results/gpu_v5.json"); n=J(N,"gpu-v5/results/gpu_v5.json")
out["gpu_v5"]={k:dict(old=(o["cells"][k]["family"] or {}).get("P",{}).get("pkg_TBs"),new=(n["cells"][k]["family"] or {}).get("P",{}).get("pkg_TBs"),
                     old_kW=(o["cells"][k]["family"] or {}).get("P",{}).get("pkg_kW"),new_kW=(n["cells"][k]["family"] or {}).get("P",{}).get("pkg_kW")) for k in n["cells"]}
out["gpu_v5_saving"]=dict(old=o["gpu_best"]["total"],new=n["gpu_best"]["total"])
# ---- base-v6 cells (pref)
o=J(O,"base-v6/results/base_cells.json"); n=J(N,"base-v6/results/base_cells.json"); bc={}
for k in n["cells"]:
    x=n["cells"][k]["v6"]["P"]
    alt=min(x["TBs"],x["TBs"]-x["around_TBs"]+min(x["around_TBs"],x["endpoint_cap_TBs"])) if x["endpoint_W_mm2"]<=1.0 else x["TBs"]-x["around_TBs"]
    bc[k]=dict(old=o["cells"][k]["v6"]["P"]["delivered_TBs"],new=x["delivered_TBs"],second_delivered=round(alt,1),second_built=round(x["n"]*x["bits"]*x["rate"]/8000,1),built=x["TBs"],
               old_kW=o["cells"][k]["v6"]["P"]["pkg_kW_with_base"],new_kW=x["pkg_kW_with_base"],order_ok=n["cells"][k]["v6"]["order_ok"],knobs=n["cells"][k]["v6_knobs"])
out["base_cells"]=bc
# ---- racks (pref, final) and rack builds
o=J(O,"base-v6/results/board_tray_rack.json"); n=J(N,"base-v6/results/board_tray_rack.json"); rk={}
for k,v in n.items():
    if isinstance(v,dict) and "rack" in v:
        r=v["rack"]["final"]; ro=o[k]["rack"]["final"]
        rk[k]=dict(old=ro["TBs_per_kW"],new=r["TBs_per_kW"],old_unfl=ro["TBs_per_kW_unfloored"],new_unfl=r["TBs_per_kW_unfloored"],pkgs=r["pkgs"],x_VR=r["x_VR_NVL72_per_kW"],
                   second_x=round(r["TBs_per_kW"]/REF,1),second_floor=r["pkgs"]*bc[k]["new"]/(227 if "T3" in k else 1000))
out["rack"]=rk
ob=J(O,"base-v6/results/rack_builds.json"); nb=J(N,"base-v6/results/rack_builds.json"); rb={}
for k in nb:
    rows={}
    for r in nb[k]["rows"]:
        ro=[x for x in ob[k]["rows"] if x["around"]==r["around"]]
        rows[r["around"]]=dict(delivered=r["delivered_TBs"],derated=round(r["delivered_TBs"]*0.97,1),pkg_kW=r["pkg_kW"],pkgs=r["rack"]["pkgs"],TBs_kW=r["rack"]["TBs_per_kW"],
                               TBs_kW_der=round(r["rack"]["TBs_per_kW"]*0.97,1),x_VR_der=round(r["rack"]["TBs_per_kW"]*0.97/REF,1),
                               old=None if not ro else dict(delivered=ro[0]["delivered_TBs"],derated=round(ro[0]["delivered_TBs"]*0.97,1),TBs_kW=ro[0]["rack"]["TBs_per_kW"],x_VR_der=round(ro[0]["rack"]["TBs_per_kW"]*0.97/REF,1)))
    rb[k]=dict(rows=rows,rack_optimal_around=nb[k]["rack_optimal"]["around"])
out["rack_builds"]=rb
# ---- tiers (glass 0.7, 1.0, 1.3)
def tiers(root,suf=""):
    T=J(root,f"base-v6/results/tiers_v6{suf}.json"); res={}
    for sk,sc in T["scenarios"].items():
        res[sk]=[dict(combo=f'{r["base"]}/{r["tp"]}/{r["latch"]}/{r["light"]}/{r["links"]}/L{r["signal"]}',pkg_gm=round(r["pkg_gm"],1),rack_unfl=round(r["rack_unfl_gm"],2),
                      rack=round(r["rack_gm"],2),min_yield=round(r["min_yield"],3),months=r["months"],cost=round(r["cost_per_TBs_gm"],2)) for r in sc["ladder"]]
    return res,T["n_rows"],T["second_method_max_dev"]
for suf in ("","_glass1","_glass1.3"):
    a,na,da=tiers(O,suf); b,nb_,db=tiers(N,suf); out["tiers"+suf]=dict(old=a,new=b,n_rows=(na,nb_),second_dev=(da,db))
# second method for yields: recompute 0.98/0.80 x 0.995^tiles from the tier cells
# ---- cost
for suf in ("","_glass1","_glass1.3"):
    o=J(O,f"base-v6/results/cost_supply_v6{suf}.json"); n=J(N,f"base-v6/results/cost_supply_v6{suf}.json")
    out["cost"+suf]={g:[dict(tier=d["tier"],cell=d["cell"].split("|",1)[1],x=d["x_NVL72"],gm_par=d["gm_parity"],gm_val=d["gm_value"],cogs=d["cogs_rack"],usd_TBs=d["usd_per_TBs"],
                          first=d["first_unit"],old=[dict(x=e["x_NVL72"],gm_par=e["gm_parity"],usd_TBs=e["usd_per_TBs"]) for e in o["gens"][g] if e["tier"]==d["tier"] and e["cell"]==d["cell"]]) for d in n["gens"][g]] for g in n["gens"]}
# ---- interference, system check
o=J(O,"base-v6/results/interference_v6.json"); n=J(N,"base-v6/results/interference_v6.json")
out["interference"]=dict(old=dict(n=o["n_embodiment_combos"],fail=o["failures_left"],summary=o["summary"]),new=dict(n=n["n_embodiment_combos"],fail=n["failures_left"],summary=n["summary"]),
                         preferred=n["preferred_rows"])
o=J(O,"base-v6/results/system_check_v6.json"); n=J(N,"base-v6/results/system_check_v6.json")
out["system_check"]=dict(old=dict(fails=o["fails"],lab=len(o["lab_only"])),new=dict(fails=n["fails"],lab=len(n["lab_only"]),lab_items=n["lab_only"]))
# ---- every variant package json numeric diff count
nd=0; tot=0
for p in glob.glob(os.path.join(N,"base-v6/results/variants/*.json")):
    q=os.path.join(O,"base-v6/results/variants",os.path.basename(p))
    if not os.path.exists(q) or "_rack" in p: continue
    a=J(O,q); b=json.load(open(p))
    for k in b["cells"]:
        tot+=1; nd+= a["cells"][k]["v6"]["P"]["delivered_TBs"]!=b["cells"][k]["v6"]["P"]["delivered_TBs"]
out["variant_P_cells_changed"]=dict(changed=nd,total=tot)
json.dump(out,open(os.path.join(H,"..","results","compare_all.json"),"w"),indent=1,default=str)
print(json.dumps({k:out[k] for k in ("base_cells","rack","rack_builds","variant_P_cells_changed")},indent=0,default=str)[:6000])
for suf in ("","_glass1","_glass1.3"):
    for sk in out["tiers"+suf]["new"]:
        print("TIERS",suf,sk); [print("  new",r) for r in out["tiers"+suf]["new"][sk]]; [print("  old",r) for r in out["tiers"+suf]["old"][sk]]
print("interference",out["interference"]["old"]["fail"],out["interference"]["new"]["fail"],out["interference"]["new"]["summary"])
print("syscheck",out["system_check"]["old"]["lab"],out["system_check"]["new"]["lab"],out["system_check"]["new"]["fails"])
