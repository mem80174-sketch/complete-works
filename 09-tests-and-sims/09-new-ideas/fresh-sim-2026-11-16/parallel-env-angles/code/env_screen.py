#!/usr/bin/env python3
"""Environment-optimized variants (project, 16 Nov 2026 10:55 PM): space, Earth climates, underground, underwater.
Step 1 (sim): RNG-fixed ceiling-v4 families (Gen-1 today, Gen-2 near, Gen-2 ceiling knobs) rerun at coolant inlet 15-55 C.
  Below 30 C is OUTSIDE the climb's tested range (extrapolation, A). Above 40 C the DRAM 85 C limit bites.
Step 2 (closed form): each environment picks the best of free cooling (inlet = sink + approach) or a chiller to the best inlet,
  counting fan/pump overhead and chiller power (COP = 50 % of Carnot, A). Output: package TB/s, TB/s per total kW, cooling % vs baseline.
Every environment value is a typical design value (A). Writes ../results/env_screen.json"""
import os,json,math
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work-rngfix","prism-concept")); C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
g={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),g)
KN=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]
GRID=(15,20,25,30,35,40,45,50,55); curve={}
for key in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    gen=key.split("|")[0]; K0=dict(KN[key]["knobs"]); K0["g1fixed"]=key.endswith("today"); curve[key]={}
    for t in GRID:
        g["_C"].clear(); f=g["family"](gen,dict(K0,inlet=t))
        curve[key][t]=dict(TBs=round(f["P"]["n"]*f["P"]["TBs"],1),wall_kW=round(f["P"]["wall_W"]/1e3,2)) if f else None
        print(key,t,curve[key][t],flush=True)
# environments: sink temperature for free cooling (design, A), approach K, fan/pump overhead (fraction of IT), notes
ENV={
 "Baseline data centre (temperate, chiller/dry cooler to 30 C)":dict(sink=None,base=True),
 "Hot desert (46 C dry-bulb, little water)":dict(sink=46,appr=8,ovh=0.035,amb=46),
 "Hot desert with evaporative (24 C wet-bulb, uses water)":dict(sink=24,appr=6,ovh=0.03,amb=46),
 "Hot humid / tropical (35 C dry, 28 C wet-bulb, dew 26 C)":dict(sink=35,appr=8,ovh=0.03,amb=35,dew=26),
 "Temperate (32 C dry design)":dict(sink=32,appr=8,ovh=0.025,amb=32),
 "Cold / arctic (20 C summer design; glycol, heat reuse)":dict(sink=20,appr=8,ovh=0.02,amb=20),
 "High altitude 3,000 m (25 C dry, air density 0.70)":dict(sink=25,appr=8,ovh=0.025*(1/0.70)**2,amb=25),
 "Underground, dry rock 12 C (surface dry cooler still needed)":dict(sink=32,appr=8,ovh=0.03,amb=32),
 "Underground with fjord / aquifer water 8 C (Lefdal-type)":dict(sink=8,appr=4,ovh=0.02,amb=8),
 "Underwater, seawater 12 C (Natick-type subsea module)":dict(sink=12,appr=3,ovh=0.015,amb=12),
 "Underwater, deep lake 6 C":dict(sink=6,appr=3,ovh=0.015,amb=6),
 "Space / orbital (radiator, warm 45 C loop)":dict(sink=None,space=True),
}
def chiller(Q_kW,Tin,amb):
    Th=amb+10+273.15; Tc=Tin-5+273.15; cop=0.5*Tc/max(Th-Tc,1.0); return Q_kW/cop, round(cop,1)
out={"curve":curve,"env":{}}
for key in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    cv=curve[key]; base=cv[30]; base_tot=base["wall_kW"]*(1+0.025); base_eff=base["TBs"]/base_tot
    out["env"][key]={}
    for nm,e in ENV.items():
        if e.get("base"): r=dict(inlet=30,mode="baseline",TBs=base["TBs"],cool_pct=2.5,TBs_per_kW=round(base_eff,2))
        elif e.get("space"):
            c=cv[45]; r=dict(inlet=45,mode="radiator only (pump 1 %, A)",TBs=c["TBs"],cool_pct=1.0,TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*1.01),2))
        else:
            opts=[]
            fc=max(15,min(55,5*math.ceil((e["sink"]+e["appr"])/5)))          # free-cooling inlet, rounded up to grid
            if e.get("dew") and fc<e["dew"]: fc=5*math.ceil(e["dew"]/5)       # stay above dew point unless sealed dry case
            c=cv[fc]; opts.append(dict(inlet=fc,mode="free cooling",TBs=c["TBs"],cool_pct=round(100*e["ovh"],2),TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*(1+e["ovh"])),2)))
            if e.get("dew"):   # sealed dry-N2 / vacuum case allows below dew point
                t2=max(15,5*math.ceil((e["sink"]+e["appr"]-10)/5)); c=cv[t2]; ch,cop=chiller(c["wall_kW"],t2,e["amb"])
                opts.append(dict(inlet=t2,mode=f"sealed dry case + chiller (COP {cop})",TBs=c["TBs"],cool_pct=round(100*(e["ovh"]+ch/c["wall_kW"]),2),TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*(1+e["ovh"])+ch),2)))
            for tin in (20,25,30,35,40):
                if tin>=fc: continue
                c=cv[tin]; ch,cop=chiller(c["wall_kW"],tin,e["amb"])
                opts.append(dict(inlet=tin,mode=f"chiller (COP {cop})",TBs=c["TBs"],cool_pct=round(100*(e["ovh"]+ch/c["wall_kW"]),2),TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*(1+e["ovh"])+ch),2)))
            best_eff=max(opts,key=lambda o:o["TBs_per_kW"]); best_tb=max(opts,key=lambda o:o["TBs"])
            r=dict(best_TBs_per_kW=best_eff,best_TBs=best_tb,options=opts)
        out["env"][key][nm]=r
json.dump(out,open(os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"env_screen.json"),"w"),indent=1)
for key in out["env"]:
    for nm,r in out["env"][key].items():
        b=r.get("best_TBs_per_kW",r); t=r.get("best_TBs",r); print(key,"|",nm[:45],"| eff:",b["inlet"],b["mode"][:30],b["TBs"],b["TBs_per_kW"],b["cool_pct"],"| max:",t["inlet"],t["TBs"],t["TBs_per_kW"])
