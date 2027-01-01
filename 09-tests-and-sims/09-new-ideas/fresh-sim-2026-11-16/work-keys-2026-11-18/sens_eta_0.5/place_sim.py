# -*- coding: utf-8 -*-
"""PHASE B5: place study with Gen-1 today, Gen-2 near/ceiling, Gen-2.5, Gen-3 low/mid/high, Gen-4 low/high x 18 places x C/M/P x cooling variant (saved class vs media-derived dielectric vs media-derived best).
Method copied from the space pass (sims2.py: free cooling / chiller COP = 0.5 Carnot / radiator only; mode chosen on the P line, applied to C and M). Writes results/place_sim.json"""
import json, math
import c_places as P
GRID=(15,20,25,30,35,40,45,50,55)
ENV={
 "E01":dict(sink=None,base=True),
 "E02":dict(sink=46,appr=8,ovh=0.035,amb=46),
 "E03":dict(sink=24,appr=6,ovh=0.03,amb=46),
 "E04":dict(sink=35,appr=8,ovh=0.03,amb=35,dew=26),
 "E05":dict(sink=32,appr=8,ovh=0.025,amb=32),
 "E06":dict(sink=20,appr=8,ovh=0.02,amb=20),
 "E07":dict(sink=25,appr=8,ovh=0.025*(1/0.70)**2,amb=25),
 "E08":dict(sink=32,appr=8,ovh=0.03,amb=32),
 "E09":dict(sink=8,appr=4,ovh=0.02,amb=8),
 "E10":dict(sink=12,appr=3,ovh=0.015,amb=12),
 "E11":dict(sink=6,appr=3,ovh=0.015,amb=6),
 "E12":dict(sink=None,space=True),
 "E13":dict(sink=32,appr=8,ovh=0.025,amb=32),      # vacuum enclosure on Earth: liquid-cooled inside, wall to ambient like E05 (new in this pass)
 "E14":dict(sink=15,appr=3,ovh=0.015,amb=15),      # pools, lakes, rivers (new in this pass)
 "P01":dict(sink=None,space=True,moon=True),"P02":dict(sink=None,space=True,moon=True),"P03":dict(sink=None,space=True,mars=True),"P04":dict(venus=True)}
def chiller(Q_kW,Tin,amb):
    Th=amb+10+273.15; Tc=Tin-5+273.15; cop=0.5*Tc/max(Th-Tc,1.0); return Q_kW/cop, round(cop,1)
def eval_opt(cvL,e,opt):
    c=cvL[opt["inlet"]]
    if c is None: return None
    if opt["mode"]=="baseline": return dict(inlet=30,mode="baseline",TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*1.025),2))
    if opt["mode"].startswith("radiator"): return dict(inlet=opt["inlet"],mode=opt["mode"],TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*1.01),2))
    if opt["mode"]=="free cooling": return dict(inlet=opt["inlet"],mode=opt["mode"],TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*(1+e["ovh"])),2))
    ch,cop=chiller(c["wall_kW"],opt["inlet"],e["amb"]); return dict(inlet=opt["inlet"],mode=opt["mode"].split(" (COP")[0]+f" (COP {cop})",TBs=c["TBs"],TBs_per_kW=round(c["TBs"]/(c["wall_kW"]*(1+e["ovh"])+ch),2))
def best_option(cvP,e):
    if e.get("base"): return dict(inlet=30,mode="baseline")
    if e.get("space"): return dict(inlet=45,mode="radiator only (pump 1%, A)")
    opts=[]; fc=max(15,min(55,5*math.ceil((e["sink"]+e["appr"])/5)))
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
    return max(opts,key=lambda o:o["TBs_per_kW"]) if opts else None
CUR=json.load(open("results/pkg_curves.json")); curves={}
for r in CUR:
    if not r.get("feasible"): continue
    curves.setdefault(r["key"],{}).setdefault(r["cool"],{})[r["inlet"]]={L:r[L] for L in "CMP"}
GAP=json.load(open("results/gaps.json"))
OUT={"env":{},"variants":{}}
variant_of=lambda cl:("saved" if cl.startswith("C") else ("media-dielectric-safe" if cl in("MB-d","MC-r") else ("media-best" if cl in("MA","MB","MC-p") else ("media-ammonia" if cl=="MC-a" else cl))))
def allowed(cname,pl):
    if cname=="MB": return pl["Tmin"]>=-20 or bool(pl["vac"])     # water-based passivated loops need Tmin >= -20 C unless held warm (space, Moon, Mars)
    return True
places={p["id"]:p for p in P.all_places()}
for key,cl in curves.items():
    OUT["env"][key]={}
    for cname,cv in cl.items():
        var=variant_of(cname); OUT["env"][key][var]={"class":cname,"places":{}}
        for pid,e in ENV.items():
            pl=places[pid]
            if e.get("venus"):
                OUT["env"][key][var]["places"][pid]=dict(feasible=False,note="not a target: 737 K, 92 bar; heat pump needs about 3.4x package power"); continue
            if not allowed(cname,pl): OUT["env"][key][var]["places"][pid]=dict(feasible=False,note="variant not allowed here (freeze risk)"); continue
            cvP={t:cv.get(t,{}).get("P") if t in cv else None for t in GRID}
            if any(cvP[t] is None for t in GRID if t in(15,20,25,30,35,40,45,50,55)) and not e.get("space") and not e.get("base"): pass
            bo=best_option(cvP,e)
            row={}
            for L in "CMP":
                cvL={t:(cv[t][L] if t in cv and cv[t][L] else None) for t in GRID}
                row[L]=eval_opt(cvL,e,bo) if bo else None
            if e.get("moon") or e.get("mars"):
                pass
            OUT["env"][key][var]["places"][pid]=dict(feasible=bool(bo and row["P"]),option=bo,lines=row)
# moon / mars radiator area per package kW (from gaps) is added to each P01..P03 row
m=GAP["X04_moon_radiator"]
def a_of(geom,T,surf,phase): 
    r=[x for x in m if x["geom"]==geom and x["T_loop_C"]==T and x["surface"]==surf and x["phase"]==phase][0]; return r["area_m2_per_100kW"]
OUT["radiator_area_m2_per_100kW"]=dict(
  LEO_OSR=dict(T45=118,T65=None),
  moon_noon_clean_horizontal=dict(T45=a_of("horizontal facing up (OSR)",45,"clean OSR","noon"),T65=a_of("horizontal facing up (OSR)",65,"clean OSR","noon"),T85=a_of("horizontal facing up (OSR)",85,"clean OSR","noon")),
  moon_noon_dusty_horizontal=dict(T45=a_of("horizontal facing up (OSR)",45,"dust-coated","noon"),T65=a_of("horizontal facing up (OSR)",65,"dust-coated","noon"),T85=a_of("horizontal facing up (OSR)",85,"dust-coated","noon")),
  moon_night=dict(T45=a_of("horizontal facing up (OSR)",45,"clean OSR","night"),T65=a_of("horizontal facing up (OSR)",65,"clean OSR","night")),
  mars_night_clean={str(x["T_loop_C"]):x["area_m2_per_100kW"] for x in GAP["X04_mars_radiator"]},
  moon_pole_65C_two_sided=[x for x in GAP["X04_moon_pole"] if x["radiator_C"]==65][0]["area_m2_per_100kW"])
json.dump(OUT,open("results/place_sim.json","w"),indent=1)
n=sum(len(v) for v in OUT["env"].values()); print("place sim done",len(OUT["env"]),"sets",n,"variants")
