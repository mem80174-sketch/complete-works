#!/usr/bin/env python3
"""Rack-level and x-NVL72 view of the environment screen (merged model) + second-method checks. No random draws (seed n/a).
Rack TB/s per IT kW scales with the package TB/s per IT kW ratio vs the 30 C baseline (A). Base rack: Gen-2 Best T4 103.1 TB/s per kW
(FRESH-SIM §3, no derate). VR NVL72 6.17 TB/s per kW (public datasheet, 45 C liquid inlet max)."""
import json, os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","results")
out={}
for tag in ("env_merged_s23","env_merged_s1116104","env_rngfix_s23"):
    p=os.path.join(R,tag,"env_screen.json")
    if not os.path.exists(p): continue
    d=json.load(open(p)); cv=d["curve"]["Gen-2|ceiling"]; base=cv["30"]; b_it=base["TBs"]/base["wall_kW"]
    rows={}
    for nm,r in d["env"]["Gen-2|ceiling"].items():
        e=r if "TBs" in r else r["best_TBs_per_kW"]
        c=cv[str(e["inlet"])]; it=c["TBs"]/c["wall_kW"]
        rack=103.1*it/b_it; tot_cool=e["cool_pct"]
        rows[nm]=dict(inlet=e["inlet"],mode=e["mode"],pkg_TBs=e["TBs"],pkg_vs_base_pct=round(100*(e["TBs"]/base["TBs"]-1),1),
            TBs_per_kW_incl_cooling=e["TBs_per_kW"],rack_TBs_per_ITkW=round(rack,1),x_NVL72_IT=round(rack/6.17,1),
            cooling_pct_IT=tot_cool,cooling_vs_baseline_x=round(tot_cool/2.5,2),
            facility_kW_per_IT_kW_cooling_only=round(1+tot_cool/100,3))
    out[tag]=rows
# second-method checks
out["checks"]=dict(
  natick_style=dict(model_cooling_only=1.015,plus_electrical_losses_A=0.05,est_PUE=1.065,public_natick_PUE=1.07),
  uptime_2024_avg_PUE=1.56, note="Uptime 1.56 includes power conversion and lighting; model counts cooling only (fans/pumps/chiller)")
json.dump(out,open(os.path.join(R,"env_rack.json"),"w"),indent=1)
for tag,rows in out.items():
    if tag=="checks": continue
    print("==",tag)
    for nm,r in rows.items(): print(f"  {nm[:55]:55s} {r['inlet']:>3} {r['pkg_TBs']:>9} {r['pkg_vs_base_pct']:>6}% {r['TBs_per_kW_incl_cooling']:>7} rack {r['rack_TBs_per_ITkW']:>6} x{r['x_NVL72_IT']:>5} cool {r['cooling_pct_IT']}% ({r['cooling_vs_baseline_x']}x)")
