#!/usr/bin/env python3
"""Upgrade screen on the RNG-fixed model: Gen-2 Best T4 and Gen-1 Best T4 preferred towers with (a) 20 um endpoints, (b) 5 % margin (vents),
(c) both. Full cell() refit for each (same optimiser, same caps). Writes ../results/upgrade_screen.json"""
import os,json,sys
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work-rngfix","prism-concept")); B6=os.path.join(W,"base-v6","sims","base_v6.py")
b={"__file__":B6,"__name__":"b6"}; exec(compile(open(B6).read().split('\nif __name__=="__main__":')[0],B6,"exec"),b)
which=sys.argv[1]; out={}
if which=="pitch20": b["PITCH"]["ceiling"]=[20]; b["PITCH"]["near"]=[20]
if which=="margin5": b["PRED_MARGIN"]=0.05
if which=="both": b["PITCH"]["ceiling"]=[20]; b["PITCH"]["near"]=[20]; b["PRED_MARGIN"]=0.05
for gen,lv in ((("Gen-2","Best"),("Gen-1","Best"),("Gen-2","Middle")) if which!="sites" else ()):
    c=b["cell"](gen,lv,"T4 Hyperscale",None); r=b["rack"](c,"T4 Hyperscale",b["PREF_LEV"])
    out[f"{gen}|{lv}"]=dict(TBs=c["v6"]["P"]["delivered_TBs"],kW=c["v6"]["P"]["pkg_kW_with_base"],order_ok=c["v6"]["order_ok"],knobs=c["v6_knobs"],rack_TBs_kW=r["TBs_per_kW"],rack_unfl=r["TBs_per_kW_unfloored"],pkgs=r["pkgs"])
    print(which,gen,lv,out[f"{gen}|{lv}"],flush=True)
if which!="sites":
    p=os.path.join(H,"..","results","upgrade_screen.json"); d=json.load(open(p)) if os.path.exists(p) else {}; d[which]=out; json.dump(d,open(p,"w"),indent=1)
# --- forced site counts (project: list BOTH the 16-site max build and the 12-site rack-best build) ---
if which=="sites":
    out={}
    for base in ("B2","B0opt"):
        b["CFG"].update(dict(base=base,tp="lane+tile",latch="hub"))
        src=os.path.join(W,"base-v6","results","base_cells.json" if base=="B2" else "variants/base_B0opt.json")
        c=json.load(open(src))["cells"]["Gen-2|Best|T4 Hyperscale"]; kn=dict(c["v6_knobs"]); kn.pop("endpoint_pitch_um"); kn.pop("io_area_frac")
        for n in (12,16,20,24):
            if n>b["BASEV"][base]["sites"]["T4 Hyperscale"]: continue
            K,f,_,_=b["run"]("Gen-2","Best","T4 Hyperscale",dict(kn,around=n)); best=None
            for p in b["PITCH"]["ceiling"]:
                for fi in b["BASEV"][base]["fio"]:
                    bc=b["base_check"]("T4 Hyperscale","ceiling",K,f,(p,fi))
                    if bc["order_ok"] and (best is None or bc["P"]["delivered_TBs"]>best[1]["P"]["delivered_TBs"]+0.01): best=((p,fi),bc)
            ep,bc=best; r=b["rack"](dict(c,v6=bc),"T4 Hyperscale",b["PREF_LEV"])
            out[f"{base}|around{n}"]=dict(ep=ep,built=bc["P"]["TBs"],delivered=bc["P"]["delivered_TBs"],derated=round(bc["P"]["delivered_TBs"]*0.97,1),kW=bc["P"]["pkg_kW_with_base"],
                rack_TBs_kW=r["TBs_per_kW"],rack_derated=round(r["TBs_per_kW"]*0.97,1),x_NVL72_derated=round(r["TBs_per_kW"]*0.97/(1400/227),1),pkgs=r["pkgs"])
            print("sites",base,n,out[f"{base}|around{n}"],flush=True)
    p=os.path.join(H,"..","results","upgrade_screen.json"); d=json.load(open(p)) if os.path.exists(p) else {}; d["sites"]=out; json.dump(d,open(p,"w"),indent=1)
