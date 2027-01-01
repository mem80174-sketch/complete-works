#!/usr/bin/env python3
"""PHASE 2b: climates / space x C/M/P x Gen-1 today, Gen-2 near, Gen-2 ceiling, and the recombination tables. Seed 3203. Reuses env_screen.py's method and ENV table (copied, unchanged),
but runs every line (C, M, P) instead of P only, on the merged ceiling_v4 (work-a13-levers copy). Writes results/space_sims_part2.json."""
import sys, json, math, time, statistics
from pathlib import Path
H = Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"); OUT = Path(__file__).resolve().parent
sys.argv=[sys.argv[0]]
import importlib.util
spec = importlib.util.spec_from_file_location("a13", H/"sims/a13_gen1_levers_run_2026_11_17.py"); a13 = importlib.util.module_from_spec(spec); spec.loader.exec_module(a13)
Gmod=a13.Gmod; WORK=a13.WORK; Gmod["load_work"](WORK); Gw,_,W=Gmod["WORKS"][WORK]; g=Gw["g"]
KN=json.load(open(H/"work-a13-levers/prism-concept/ceiling-v4/results/ceiling_v4.json"))["results"]
RES={"seed":3203}
a13.set_seed(g,3203)
GRID=(15,20,25,30,35,40,45,50,55); curve={}
CACHE=OUT/"results/curve_cache.json"
if CACHE.exists():
    curve={k:{int(t):v for t,v in d.items()} for k,d in json.load(open(CACHE)).items()}
for key in ()if curve else ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    gen=key.split("|")[0]; K0=dict(KN[key]["knobs"]); K0["g1fixed"]=key.endswith("today"); curve[key]={}
    for t in GRID:
        g["_C"].clear(); f=g["family"](gen,dict(K0,inlet=t))
        curve[key][t]={}
        for L in "CMP":
            x=f.get(L) if f else None
            curve[key][t][L]=dict(TBs=round(x["n"]*x["TBs"],1),wall_kW=round(x["wall_W"]/1e3,2),n=x["n"],bits=x["bits"],margin=x["margin"]) if x else None
    print(key,"done",flush=True)
json.dump(curve,open(CACHE,"w")); RES["curve"]=curve
ENV={
 "E01 Baseline data centre (temperate, chiller to 30 C)":dict(sink=None,base=True),
 "E02 Hot desert (46 C dry, little water)":dict(sink=46,appr=8,ovh=0.035,amb=46),
 "E03 Hot desert with evaporative (24 C wet-bulb)":dict(sink=24,appr=6,ovh=0.03,amb=46),
 "E04 Hot humid / tropical (35 C dry, 28 C wet-bulb, dew 26 C)":dict(sink=35,appr=8,ovh=0.03,amb=35,dew=26),
 "E05 Temperate (32 C dry design)":dict(sink=32,appr=8,ovh=0.025,amb=32),
 "E06 Cold / arctic (20 C summer design)":dict(sink=20,appr=8,ovh=0.02,amb=20),
 "E07 High altitude 3,000 m (air density 0.70)":dict(sink=25,appr=8,ovh=0.025*(1/0.70)**2,amb=25),
 "E08 Underground, dry rock 12 C":dict(sink=32,appr=8,ovh=0.03,amb=32),
 "E09 Underground with fjord / aquifer water 8 C":dict(sink=8,appr=4,ovh=0.02,amb=8),
 "E10 Underwater, seawater 12 C":dict(sink=12,appr=3,ovh=0.015,amb=12),
 "E11 Underwater, deep lake 6 C":dict(sink=6,appr=3,ovh=0.015,amb=6),
 "E12 Space / orbital (radiator only, warm 45 C loop)":dict(sink=None,space=True),
}
def chiller(Q_kW,Tin,amb):
    Th=amb+10+273.15; Tc=Tin-5+273.15; cop=0.5*Tc/max(Th-Tc,1.0); return Q_kW/cop, round(cop,1)
env={}
def eval_opt(cvL,e,opt):
    """evaluate the same cooling mode and inlet on another line's curve"""
    c=cvL[opt["inlet"]]
    if c is None: return None
    if opt["mode"]=="baseline": return dict(inlet=30,mode="baseline",TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*1.025),2),feasible=True)
    if opt["mode"].startswith("radiator"): return dict(inlet=45,mode=opt["mode"],TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*1.01),2),feasible=True)
    if opt["mode"]=="free cooling": return dict(inlet=opt["inlet"],mode=opt["mode"],TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*(1+e["ovh"])),2),feasible=True)
    ch,cop=chiller(c["wall_kW"],opt["inlet"],e["amb"]); return dict(inlet=opt["inlet"],mode=opt["mode"].split(" (COP")[0]+f" (COP {cop})",TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*(1+e["ovh"])+ch),2),feasible=True)
for key in curve:
    env[key]={"C":{},"M":{},"P":{}}
    cvP={t:curve[key][t]["P"] for t in GRID}
    for nm,e in ENV.items():
        if e.get("base"): bo=dict(inlet=30,mode="baseline")
        elif e.get("space"): bo=dict(inlet=45,mode="radiator only (pump 1%, A)")
        else:
            opts=[]
            fc=max(15,min(55,5*math.ceil((e["sink"]+e["appr"])/5)))
            if e.get("dew") and fc<e["dew"]: fc=5*math.ceil(e["dew"]/5)
            c=cvP[fc]
            if c: opts.append(dict(inlet=fc,mode="free cooling",TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*(1+e["ovh"])),2)))
            if e.get("dew"):
                t2=max(15,5*math.ceil((e["sink"]+e["appr"]-10)/5)); c=cvP[t2]
                if c: ch,cop=chiller(c["wall_kW"],t2,e["amb"]); opts.append(dict(inlet=t2,mode=f"sealed dry case + chiller (COP {cop})",TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*(1+e["ovh"])+ch),2)))
            for tin in (20,25,30,35,40):
                if tin>=fc: continue
                c=cvP[tin]
                if c: ch,cop=chiller(c["wall_kW"],tin,e["amb"]); opts.append(dict(inlet=tin,mode=f"chiller (COP {cop})",TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*(1+e["ovh"])+ch),2)))
            bo=max(opts,key=lambda o:o["TBs_per_kW"]) if opts else None
        for L in "CMP":
            cvL={t:curve[key][t][L] for t in GRID}
            r=eval_opt(cvL,e,bo) if bo else None
            env[key][L][nm]=r if r else dict(feasible=False)
RES["env"]=env
# summary: every env x line x horizon feasible? and C<M<P order kept
chk=[]; 
for key in env:
    for nm in ENV:
        vals={L:(env[key][L][nm]["TBs"] if env[key][L] and env[key][L][nm].get("feasible") else None) for L in "CMP"}
        chk.append(dict(horizon=key,env=nm,C=vals["C"],M=vals["M"],P=vals["P"],all_feasible=all(v is not None for v in vals.values()),order_ok=(all(v is not None for v in vals.values()) and vals["C"]<=vals["M"]<=vals["P"])))
RES["env_check"]=chk
RES["env_check_summary"]=dict(n=len(chk),n_all_feasible=sum(c["all_feasible"] for c in chk),n_order_ok=sum(c["order_ok"] for c in chk),
    bad=[(c["horizon"],c["env"],c["C"],c["M"],c["P"]) for c in chk if not c["order_ok"]])
# cross-check with the saved env_screen (P line): same numbers?
old=json.load(open(H/"results"/"env_screen.json"))["env"]
diffs=[]
for key in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    for nm_new,e in ENV.items():
        nm_old=[k for k in old[key] if k.split(" (")[0].lower().replace("-"," ").startswith(nm_new[4:].split(" (")[0].lower().replace("-"," ")[:12])]
        if not nm_old: continue
        o=old[key][nm_old[0]]; n=env[key]["P"][nm_new]
        ot=o.get("TBs") or (o.get("best_TBs_per_kW") or {}).get("TBs"); nt=n.get("TBs")
        diffs.append(dict(horizon=key,env=nm_new,saved=ot,now=nt,same=(ot is not None and nt is not None and abs(ot-nt)<=max(0.5,0.002*ot))))
RES["env_vs_saved_P"]=dict(rows=diffs,n=len(diffs),n_same=sum(d["same"] for d in diffs))
json.dump(RES,open(OUT/"results"/"space_sims_part2.json","w"),indent=1,default=str)
print("part2 done", RES["env_check_summary"]["n"],RES["env_check_summary"]["n_all_feasible"],RES["env_check_summary"]["n_order_ok"], RES["env_vs_saved_P"]["n"],RES["env_vs_saved_P"]["n_same"])
print(RES["env_check_summary"]["bad"][:6])
