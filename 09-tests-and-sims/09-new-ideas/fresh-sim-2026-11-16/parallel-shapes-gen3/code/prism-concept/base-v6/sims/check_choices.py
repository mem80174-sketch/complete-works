"""Fix-check for the choices pass: C<M<P order in every variant, no stale cells, before/after tables. Writes ../results/choices_summary.json"""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","results"); V=os.path.join(R,"variants")
old=json.load(open(os.path.join(R,"pre-choices","base_cells.json"))); oldr=json.load(open(os.path.join(R,"pre-choices","board_tray_rack.json")))
new=json.load(open(os.path.join(R,"base_cells.json"))); newr=json.load(open(os.path.join(R,"board_tray_rack.json")))
vs={n:json.load(open(os.path.join(V,n+".json"))) for n in ("base_B1","base_B0opt","tp_lane","tp_tile","latch_rx","latch_both")}
vs["pref"]=new; issues=[]; S=dict(cells={},rack={},link_old=old["link"],link_new=new["link"],link_embodiments=new.get("link_embodiments"))
for k in new["cells"]:
    row={"old":old["cells"][k]["v6"]["P"]["delivered_TBs"]}
    for n,d in vs.items():
        c=d["cells"][k]; row[n]=c["v6"]["P"]["delivered_TBs"]
        if not c["v6"]["order_ok"]: issues.append(f"order fail {n} {k}")
        row[n+"_kW"]=c["v6"]["P"]["pkg_kW_with_base"]; row[n+"_ep"]=(c["v6_knobs"]["endpoint_pitch_um"],c["v6_knobs"]["io_area_frac"])
        if c["cap_kW"] is not None and c["v6"]["P"]["pkg_kW_with_base"]>c["cap_kW"]+1e-6: issues.append(f"cap exceeded {n} {k}")
    row["CMP"]=[new["cells"][k]["v6"][t]["delivered_TBs"] for t in "CMP"]; row["steps"]=new["cells"][k]["steps"]
    row["base_laser_kW"]=new["cells"][k]["v6"]["P"]["base_laser_kW"]; row["around"]=new["cells"][k]["v6_knobs"]["around"]; row["topP"]=new["cells"][k]["v6_knobs"]["topP"]
    row["margin"]=new["cells"][k]["v6_knobs"]["margin"]
    S["cells"][k]=row
for k,v in newr.items():
    if k=="light_reliability" or "rack" not in v: continue
    o=oldr[k]["rack"]; ob=max(o["final"]["TBs_per_kW"],o["both_all_on"]["TBs_per_kW"])
    f=v["rack"]["final"]; S["rack"][k]=dict(old_best=ob,old=o["final"] if o["final"]["TBs_per_kW"]>=o["both_all_on"]["TBs_per_kW"] else o["both_all_on"],new=f,s0=v["rack"]["s0"],loop=v["rack"]["loop"],
        emb={g:{n:(r["TBs_per_kW"],r["TBs_per_kW_unfloored"],r["pkgs"],r["per_pkg_wall_kW"]) for n,r in e.items()} for g,e in v["rack"]["embodiments"].items()})
    # sanity: preferred must not be below its own S0
    if f["TBs_per_kW_unfloored"]<v["rack"]["s0"]["TBs_per_kW_unfloored"]: issues.append("pref below S0 "+k)
    for g,e in v["rack"]["embodiments"].items():
        best=max(e,key=lambda n:e[n]["TBs_per_kW_unfloored"])
        S["rack"][k].setdefault("best_by_metric",{})[g]=best
S["issues"]=issues; S["light_reliability"]=newr["light_reliability"]
json.dump(S,open(os.path.join(R,"choices_summary.json"),"w"),indent=1)
print("issues:",issues or "none")
for k,r in S["cells"].items(): print(k,{n:r[n] for n in ("old","pref","base_B1","base_B0opt","tp_lane","tp_tile","latch_rx","latch_both")},r["CMP"],r["margin"],r["base_laser_kW"],r["steps"][-1][0][:60])
for k,r in S["rack"].items(): print(k,"old",r["old_best"],"new",r["new"]["TBs_per_kW"],r["new"]["TBs_per_kW_unfloored"],r["new"]["pkgs"],r["new"]["x_VR_NVL72_per_kW"],r["best_by_metric"])
