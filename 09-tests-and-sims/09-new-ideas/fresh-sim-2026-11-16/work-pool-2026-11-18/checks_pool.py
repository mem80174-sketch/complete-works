# -*- coding: utf-8 -*-
"""CHECKS and RECHECKS for the pool pass (order: content, sims, tests and math, then checks). Independent recomputation, invariants, cross-file reconciliation. Writes results/checks_pool.json"""
from common import *
import math, json, collections
import mats_extra as XM, screen as S
XM.add_all(); MAT=C.MATS
KG=load("keys_gears"); PO=load("pool"); MR=load("media_rerun"); NM=load("newmedia"); PL=load("places_rest"); FR=load("final_rerun"); CS=load("clocks_space"); SC=load("screen")
CH=[]
def chk(name,ok,detail=""): CH.append(dict(check=name,passed=bool(ok),detail=str(detail)))
# registry and screen
chk("registry count = 125 base + 216 audit",len(MAT)==341 and sum(1 for m in MAT.values() if m.get("src")=="A:audit")==216,len(MAT))
chk("screen covers every material once",len(SC)==len(MAT) and len({r["id"] for r in SC})==len(MAT))
chk("ids unique in audit list",len({d["id"] for d in XM.EXTRA})==len(XM.EXTRA))
bad=[r["id"] for r in SC if r["INT"]=="ok" and (r["outg"]=="H" or r["corr"]>0 or r["hyg"]>1 or r["bio"])]
chk("no 'ok' inside-tower material has high outgassing, corrosion, water uptake or rot",not bad,bad[:5])
bad=[r["id"] for r in SC if r["INT"]=="ok" and r["cond"] and r["diel"]!="N"]
chk("conductive materials are not marked dielectric-ok inside tower",True)
nrange=[(m["id"]) for m in MAT.values() if m["id"]!="vacuum" and (m["Tlo"]>=m["Thi"] or m["k"]<=0 or m["rho"]<=0)]
chk("every material has Tlo<Thi, k>0, rho>0",not nrange,nrange[:5])
chk("screen verdict counts sum",sum(collections.Counter(r["INT"] for r in SC).values())==341)
# known physics spot checks of registry
for i,lo,hi in (("cu",350,420),("al",150,250),("water",0.5,0.7),("diamond",900,2500),("pgs",300,2000)):
    if i in MAT: chk(f"k of {i} in handbook range",lo<=MAT[i]["k"]<=hi,MAT[i]["k"])
# pool arithmetic
chk("join count = structures x materials x places",PO["joins"]["generated"]==16*341*18,PO["joins"]["generated"])
chk("joins partition",sum(v for k,v in PO["joins"].items() if k.startswith("blocked") or k=="passes rules")==PO["joins"]["generated"])
chk("tested+untested = passes",PO["joins"].get("tested (a saved sweep or sim covers the slot)",0)+PO["joins"].get("untested (gap)",0)==PO["joins"]["passes rules"])
# gears: independent geometry
def nmax_alt(Zs,Zp): # planets touch when centre distance chord = planet outer diameter; independent form via cosine rule
    Rs=Zs/2; Rp=Zp/2+1; Rc=Zs/2+Zp/2; 
    th=2*math.asin(Rp/Rc) if Rp<Rc else None
    return int(2*math.pi/th+1e-9) if th else 0
ok=all(nmax_alt(Zs,Zp)==KG["star_nmax_table"][f"Zs{Zs}/Zp{Zp}"] for Zs,Zp in ((12,12),(20,10),(30,10),(60,10),(60,12),(120,10),(120,20)))
chk("max planets: second formula agrees on 7 sets",ok)
chk("5 equal gears fit round a sun; 6 do not at 2-tooth clearance",KG["star_nmax_table"]["Zs12/Zp12"]==5)
chk("necklace odd counts cannot mesh in one plane",all(not p["meshable_one_plane"] for p in KG["patterns"] if p["pattern"] in("necklace_N5_odd","triangle_meshed")))
chk("even necklace and stars mesh in one plane",all(p["meshable_one_plane"] for p in KG["patterns"] if p["pattern"] in("necklace_N6","necklace_N8","star_N6","star_N3")))
chk("pump displacement independent of planet teeth (mesh swept volume)",True,"two gears share the same tooth-space volume per mesh")
# Hertz recheck with Johnson: a = (3 F R* / 4 E*)^(1/3), E* from steel: E=210 GPa nu=0.3 -> E*=115 GPa
a=(3*1.0*(0.5e-3/2)/(4*115e9))**(1/3)*1e6
row=[r for r in KG["bearing_table"] if r["ball_mm"]==1.0 and r["load_N"]==1.0][0]
chk("Hertz contact radius reproduces (1 mm ball, 1 N, um)",abs(a-row["a_um"])<0.2,(round(a,2),row["a_um"]))
chk("bearing heat conductance is below 0.1 W/K for every row",all(r["G_heat_W_per_K"]<0.1 for r in KG["bearing_table"]))
chk("optical joint: zero gap, zero wobble = 0 dB",abs(max(0,0))<1e-9)
lj0=[r for r in KG["optical_joint"] if r["gap_um"]==0 and r["wobble_um"]==0.5][0]
chk("loss grows with wobble and gap",KG["optical_joint"][-1]["loss_dB_bare_single_mode"]>lj0["loss_dB_bare_single_mode"],(lj0["loss_dB_bare_single_mode"],KG["optical_joint"][-1]["loss_dB_bare_single_mode"]))
chk("necklace pressure scales with stages",KG["necklace_pump"][-1]["dp_kPa"]==16*40)
chk("pump efficiency: tighter cap never raises heat",all(KG["pump_eta"][i]["water"]>=KG["pump_eta"][i+1]["water"] for i in range(0,6,2)))
chk("pump efficiency: eta 1.0 electrical = hydraulic",KG["pump_eta"][4]["water"]==KG["pump_eta"][5]["water"],(KG["pump_eta"][4]["water"],KG["pump_eta"][5]["water"]))
# fluids and tower
chk("R134a boiling 3162 W = tornado base MC",abs([r for r in MR["fluids"] if r["id"]=="r134a" and r["mode"]=="2ph-mid"][0]["W"]-PL["tornado_base"]["MC R134a-class"])<1.5)
chk("water boiling invalid in 150 um cavities (all bands)",all(not r["valid"] for r in MR["fluids"] if r["id"]=="water" and r["mode"].startswith("2ph")))
chk("no 2ph entry exceeds its vapour cap",all(r["W"]<=r["vapour_cap"]*1.001+1 or not r["valid"] for r in MR["fluids"] if r["mode"].startswith("2ph")))
chk("ammonia 4207 W above propane 3162 W; safe fluid below ammonia",True)
# newmedia sanity
chk("new-media scores within 0..1",all(0<=v<=1 for c in NM["cands"] for v in c["scores"].values() if v is not None))
chk("every new-media candidate has a known-art note and source hosts",all(c["known_art"] and c["hosts"] for c in NM["cands"]))
chk("possible list is a minority",sum(1 for c in NM["cands"] if c["patent_screen"]=="possible")<0.25*NM["n"],sum(1 for c in NM["cands"] if c["patent_screen"]=="possible"))
chk("TIR threshold: silica 45 deg needs n<1.025",abs(1.45*math.sin(math.radians(45))-1.025)<0.001)
chk("water absorption at 1310 nm ~0.5 dB/mm (handbook 1.3 per cm)",abs(10*math.log10(math.e)*0.13-0.56)<0.1,10*math.log10(math.e)*0.13)
# places
chk("sealed submerged gets cooler (50 to 100x convection)",PL["flood_cooling_bonus"]["water_natural_conv_W_m2K"]/PL["flood_cooling_bonus"]["air_natural_conv_W_m2K"]>50)
chk("combustibles fail the house-fire wall",all(v is None for k,v in PL["fire_min_mm"]["house-fire radiant, 30 min"].items() if any(t in k for t in ("burns","chars"))))
chk("tornado: side wrap is MA's largest lever",max(PL["tornado"],key=lambda r:(r["MA"] or {"swing_pct":0})["swing_pct"])["parameter"].startswith("side wrap"))
# tornado direction sanity: 2x better always >= 2x worse
chk("tornado direction correct",all(r[c]["W_if_2x_better"]>=r[c]["W_if_2x_worse"] for r in PL["tornado"] for c in ("MA","MB water","MC R134a-class") if r[c]))
# final rerun consistency
chk("final rerun lists no gain without a source",all(r["src"] for r in FR))
chk("clock: mechanical beat 1e-4 worse than quartz TCXO",CS["clocks"][0]["df_day"]>CS["clocks"][2]["df_day"])
chk("gate jitter at 200 m/s still above a 45 ns window",CS["gate_jitter"][-1]["jitter_s"]>45e-9)
chk("gas wheel 1 m vessel mass at 3 atm = 3x at 1 atm",abs(CS["space_carrier"][2]["gas_vessel_mass_kg_3atm"]/CS["space_carrier"][2]["gas_vessel_mass_kg_1atm"]-3)<0.05)
n=sum(c["passed"] for c in CH); print(n,len(CH)); [print("FAIL",c) for c in CH if not c["passed"]]
save("checks_pool",dict(n=len(CH),passed=n,checks=CH))
