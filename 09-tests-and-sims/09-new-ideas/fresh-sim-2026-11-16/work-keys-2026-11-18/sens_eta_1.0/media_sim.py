# -*- coding: utf-8 -*-
"""PHASE B1: media sims. Reads c_media.py (frozen). Writes results/media.json. Seed 77 for Monte-Carlo weights."""
import json, math, itertools, collections
import c_media as C, media_lib as L
MAT=C.MATS; R={}
# ---------------- 1. TIM formulations
F=L.formulations; R["n_formulations"]=len(F)
T=L.tim_rows(F); R["n_tim_rows"]=len(T)
# pure TIMs (interface solids and liquid metals): (id, blt um, rc per interface, maturity)
PURE=[("[REDACTED media A]",15,None,"today"),("gaslid",15,None,"near"),("agsinter",20,0.5,"today"),("snagcu",50,0.5,"today"),("bialloy",50,0.7,"near"),("pgs",25,3.0,"today")]
pure=[]
for i,b,rc,mt in PURE:
    k=15.0 if i=="pgs" else MAT[i]["k"]          # PGS through-sheet 15 W/mK
    a=L.comp_attr([i]); pure.append(dict(matrix=i,filler="-",shape="-",d_um=0,phi=0,k=k,blt=b,R=L.r_tim(k,b,rc),mat=mt,Thi=a["Thi"],Tlo=a["Tlo"],safety=a["safety"],supply=a["supply"],vac=a["vac"],diel=a["diel"],cost=MAT[i]["cost"]))
LM=[p for p in pure if p["matrix"]=="[REDACTED media A]"][0]
CAL=4.0-LM["R"]            # in-service calibration (A): the saved model's 4 mm2K/W includes dry-out and pump-out margin
R["tim_calibration"]=dict(R_LM_model=round(LM["R"],2),assumed=4.0,offset_mm2KW=round(CAL,2),grease_k3_30um=round(L.r_tim(3.0,30)+CAL,1))
for t in T+pure: t["Rcal"]=t["R"]+CAL
# best per (matrix,filler) pair, plus optimum size curves
best={}
for t in T:
    key=(t["matrix"],t["filler"])
    if key not in best or t["R"]<best[key]["R"]: best[key]=t
pairs=sorted(best.values,key=lambda t:t["R"])
R["tim_pairs_top"]=[{k:(round(v,3) if isinstance(v,float) else v) for k,v in t.items} for t in pairs[:40]]
# size optimum curves: R vs d for the standard cases
curves={}
for (mx,fl,sh,phi) in [("silicone","al2o3","sphere",0.6),("silicone","bn","flake",0.4),("silicone","diampow","bimodal sphere",0.6),("silicone","ag","bimodal sphere",0.6),("[REDACTED media A]","cu","sphere",0.3),("soyester","al2o3","sphere",0.5),("paraffin","graphite","flake",0.2),("silicone","aln","sphere",0.6)]:
    cv=[]
    for d in [0.05,0.1,0.3,0.6,1,2,3,5,10,20,30,60,100]:
        m,f=MAT[mx],MAT[fl]; k=L.mix_k(m["k"],f["k"],phi,sh,d)
        if k is None: continue
        er=L.eta_rel(phi,sh); b=L.blt_um(d,phi,sh); cv.append(dict(d=d,k=round(k,2),blt=round(b,1),R=round(L.r_tim(k,b)+CAL,2),spread=er<=C.PASTE_ETA_REL_MAX))
    ok=[c for c in cv if c["spread"]]; curves[f"{mx}+{fl} {sh} phi{phi}"]=dict(curve=cv,best_d=min(ok,key=lambda c:c["R"])["d"] if ok else None,best_R=min(ok,key=lambda c:c["R"])["R"] if ok else None)
R["tim_size_curves"]=curves
# per-maturity best TIM
PERM={"agsinter","snagcu","bialloy"}
def bestby(rows,mat_ok,permanent=False):
    rs=[r for r in rows if r["mat"] in mat_ok and r["Thi"]>=110 and r["Tlo"]<=0 and (permanent or r["matrix"] not in PERM)]
    return sorted(rs,key=lambda r:r["Rcal"])
tim_today=bestby(T+pure,("today",)); tim_near=bestby(T+pure,("today","near")); tim_ceil=bestby(T+pure,("today","near","ceiling"))
fmt=lambda r:{k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items if k in("matrix","filler","shape","d_um","phi","k","blt","Rcal","mat","cost","safety","supply")}
R["tim_best"]=dict(today=[fmt(r) for r in tim_today[:6]],near=[fmt(r) for r in tim_near[:6]],ceiling=[fmt(r) for r in tim_ceil[:6]])
R["tim_best_permanent"]=[fmt(r) for r in bestby(T+pure,("today","near","ceiling"),True) if r["matrix"] in PERM]
R["tim_cold_soak_flags"]=[dict(id=p["matrix"],Tlo=p["Tlo"]) for p in pure if p["Tlo"]>-40]
# cheapest that still beats the saved grease (15) and liquid metal (4)
def cheapest(rows,Rmax): 
    rs=[r for r in rows if r["Rcal"]<=Rmax and r["matrix"] not in PERM]; return fmt(min(rs,key=lambda r:r["cost"])) if rs else None
R["tim_cheapest_le"]={str(x):cheapest(tim_ceil,x) for x in (15,8,4,3)}
# the words: plant/animal organic matrices as TIM (do they work?)
org=[r for r in T if r["matrix"] in ("soyester","beeswax","soywax","tallow","paraffin","peg")]
R["tim_organic_best"]=[fmt(min([r for r in org if r["matrix"]==m],key=lambda r:r["Rcal"])) for m in ("soyester","beeswax","soywax","tallow","paraffin","peg")]
# ---------------- 2. side wraps
WR=[]
for i in ("cu","ag","al","pgs","diamond","pitchfibre","steel","polal"):
    for t in C.WRAP["thick_um"]:
        g=min(C.WRAP["cap"],C.WRAP["g_ref"]*MAT[i]["k"]*t*1e-6/C.WRAP["kt_ref"]); area=88e-6   # 44 mm perimeter x 2 mm height (A)
        mass_g=MAT[i]["rho"]*1e6*t*1e-6*area*1e3/1e3*1000/1e6
        WR.append(dict(mat=i,t_um=t,g=round(g,2),cost_usd_per_tower=round(MAT[i]["rho"]*1000*t*1e-6*area*MAT[i]["cost"],4),supply=MAT[i]["supply"],safety=MAT[i]["safety"],
            maturity="today" if i in("cu","al","pgs","ag","steel","polal") else ("near" if i in("pitchfibre",) else "ceiling")))
# laminates: Cu 25 + PGS 25
WR.append(dict(mat="cu25+pgs25",t_um=50,g=round(min(C.WRAP["cap"],C.WRAP["g_ref"]*(400*25e-6+1950*25e-6)/C.WRAP["kt_ref"]),2),cost_usd_per_tower=0.002,supply="allies",safety=1,maturity="today"))
R["wraps"]=sorted(WR,key=lambda x:-x["g"])
# ---------------- 3. bond fill (hybrid-bond gap, 1 um) and micro-bump underfill (20 um)
base_gap=C.BOND["gap_um"]*1e-6/C.BOND["k_oxide"]*1e6+C.BOND["R_fixed_mm2KW"]
BF=[]
thin=dict(aln=0.15,si3n4=0.2,diamond=0.1,sic=0.15,al2o3=0.2,bn=0.15)    # thin-film conductivity knock-down vs bulk (A)
dielectrics=[("oxide (SiO2)",1.4,"today"),("SiCN film",5.0,"today"),("Si3N4 film",90*thin["si3n4"],"today"),("AlN film",170*thin["aln"],"near"),("diamond-like film",2000*thin["diamond"],"ceiling"),("alumina film",30*thin["al2o3"],"near")]
for nm,k,mt in dielectrics:
    for a in (0,0.05,0.10,0.20):
        keff=a*400+(1-a)*k; Rg=C.BOND["gap_um"]*1e-6/keff*1e6+C.BOND["R_fixed_mm2KW"]
        BF.append(dict(fill=nm,pillar_frac=a,keff=round(keff,1),f=round(Rg/base_gap,3),maturity=mt if a==0 else ("near" if mt=="today" and a>=0.05 else mt),signal_area_lost_pct=round(a*100,0)))
R["bond_hybrid"]=sorted(BF,key=lambda x:x["f"])
R["bond_base_mm2KW"]=round(base_gap,3)
# micro-bump underfills (20 um gap, particulate-filled): only silicone/epoxy diel matrices, diel fillers
UF=[]
for t in T:
    if t["matrix"] in ("silicone","epoxy") and t["diel"]=="Y":
        Rg=20e-6/t["k"]*1e6+C.BOND["R_fixed_mm2KW"]; UF.append(dict(matrix=t["matrix"],filler=t["filler"],d_um=t["d_um"],phi=t["phi"],k=round(t["k"],2),f=round(Rg/base_gap,2),d_over_gap=t["d_um"]/20))
UF=[u for u in UF if u["d_over_gap"]<=0.25]
R["underfill_best"]=sorted(UF,key=lambda u:u["f"])[:6]
# ---------------- 4. moving fluids: top micro and cavity (single-phase + two-phase bands + nano + slurry)
FL=[]
def addfl(name,F,kind,mat,diel,saf,sup,cost,Tlo,Thi,vac=0,note=""):
    r=L.anchored(F)
    FL.append(dict(name=name,kind=kind,mat=mat,diel=diel,safety=saf,supply=sup,cost=cost,Tlo=Tlo,Thi=Thi,vac=vac,Rtop=round(r["top"]["R"],1) if r["top"] else None,Rcav=round(r["cavity"]["R"],1) if r["cavity"] else None,
        dp_top=r["top"]["dp"] if r["top"] else None,dp_cav=r["cavity"]["dp"] if r["cavity"] else None,pump_cav_W=round(r["cavity"]["pump"],2) if r["cavity"] else None,note=note,k=round(F["k"],3),mu=round(F["mu"],2),rhocp=round(F["rho"]*F["cp"],2)))
for i in ("water","egw","pgw","ethw","glycw","kformate","cacl2br","seawater","mineraloil","pao","siloil","soyester","hfe","fc72","r1233","ammonia","co2","propane","methanol","acetone","[REDACTED media A]","therminol"):
    m=MAT[i]
    if "mu" not in m: continue
    mt="today" if i in("water","egw","pgw","glycw","mineraloil","pao","siloil","hfe","fc72","kformate","cacl2br","therminol","seawater","soyester","ethw") else ("near" if i in("r1233","propane","co2","ammonia","methanol","acetone") else "ceiling")
    addfl(i+" single-phase",L.fluid_prop(i),"1ph",mt,m["diel"],m["safety"],m["supply"],m["cost"],m["Tlo"],m["Thi"],m["vac"],m["note"] if "note" in m else "")
for b in ("water","egw"):
    for fl,ph in [("al2o3",0.02),("al2o3",0.04),("diampow",0.02),("cu",0.02),("graphite",0.02),("gnp",0.01),("cnt",0.005)]:
        F1=L.nanofluid(b,fl,ph); mt="near" if fl in("al2o3","diampow","cu","graphite") else "ceiling"
        addfl(f"{b}+{fl} nanofluid {ph*100:g}%vol",F1,"nano",mt,"N",max(MAT[b]["safety"],MAT[fl]["safety"]),"allies",MAT[b]["cost"]+ph*MAT[fl]["cost"]*MAT[fl]["rho"]/1.0,MAT[b]["Tlo"],MAT[b]["Thi"],0,"settling and clogging risk in 50 um channels")
for b in ("water","pgw"):
    for ph in (0.05,0.10,0.20):
        F1=L.slurry(b,ph); addfl(f"{b}+PCM-capsule slurry {ph*100:g}%vol",F1,"slurry","near","N",1,"allies",MAT[b]["cost"]+ph*MAT["pcmcapsule"]["cost"],MAT[b]["Tlo"],min(MAT[b]["Thi"],90),0,"capsule wear in pump; melt window 10 K (A)")
for i in C.TWOPH_H:
    m=MAT[i]
    for band,bn in ((0,"low"),(1,"mid"),(2,"high")):
        r=L.twophase(i,band); FL.append(dict(name=f"{i} two-phase ({bn} band)",kind="2ph",mat="ceiling",diel=m["diel"],safety=m["safety"],supply=m["supply"],cost=m["cost"],Tlo=m["Tlo"],Thi=m["Thi"],vac=m["vac"],Rtop=round(r["top"]["R"],1),Rcav=round(r["cavity"]["R"],1),dp_top=None,dp_cav=None,pump_cav_W=0.3,note="published-range band (A)",k=m["k"],mu=m.get("mu"),rhocp=round(m["rho"]*m["cp"],2)))
R["fluids"]=FL
# water anchor sanity
R["water_anchor_raw"]={k:round(v,2) for k,v in L.water_anchor.items}
# ---------------- 5. loop fluid merit (turbulent Mouromtseff, water=1) at 40 C
def mo(F): return (F["rho"]*1e3)**0.8*F["k"]**0.6*(F["cp"]*1e3)**0.4/(F["mu"]*1e-3)**0.4
wmo=mo(L.fluid_prop("water")); LOOP=[]
for i in ("water","egw","pgw","glycw","ethw","kformate","cacl2br","seawater","mineraloil","pao","siloil","soyester","hfe","fc72","therminol","[REDACTED media A]"):
    m=MAT[i]; LOOP.append(dict(id=i,Mo=round(mo(L.fluid_prop(i))/wmo,3),Tlo=m["Tlo"],Thi=m["Thi"],safety=m["safety"],diel=m["diel"],supply=m["supply"],cost=m["cost"],note=m.get("note","")))
R["loop"]=sorted(LOOP,key=lambda x:-x["Mo"])
# ---------------- 6. thermosyphon / heat-pipe merit
MV=[]
for i,rows in C.MERIT.items:
    for (T_,rho,sig,hfg,mu) in rows:
        N=rho*(sig*1e-3)*(hfg*1e3)/(mu*1e-3); MV.append(dict(fluid=i,T=T_,N_l=round(N/1e9,2),unit="GW/m2 (rho sigma hfg / mu)",safety=MAT[i]["safety"],supply=MAT[i]["supply"],cost=MAT[i]["cost"]))
R["merit"]=sorted(MV,key=lambda x:-x["N_l"])
# ---------------- 7. STORE: sensible + PCM + composites (in-package window 45-85 C; external window 45-120 C)
def store_E(m,win,phi_f=0.0,filler=None,eps=None,foam=None):
    lo,hi=win; rho=m["rho"]; E=0
    if "Tm" in m and lo+3<=m["Tm"]<=hi-3: E=rho*(m["cp"]*(m["Tm"]-lo)+m["Lh"]+m["cp"]*(hi-m["Tm"]))
    elif "Tm" in m: E=rho*m["cp"]*(hi-lo)*0.0 if True else 0   # melts outside window: not counted as a store in this window
    else: E=rho*m["cp"]*(hi-lo)
    return E          # J/cm3
STO=[]
for win_name,win in C.STORE_WIN.items:
    for i,m in MAT.items:
        if m["form"] not in ("phase-change","liquid","solid","gel","paste","powder"): continue
        if m["Thi"]<win[1] or m["Tlo"]>win[0]: continue
        if i in("nak","beo","vacuum","ice","steam"): continue
        E=store_E(m,win)
        if E<=0: continue
        Lh=0.5*C.STORE_SLAB_mm*1e-3; alpha=m["k"]/(m["rho"]*1e3*m["cp"]*1e3)*1.0; tau=Lh**2/alpha
        STO.append(dict(win=win_name,kind="pure",id=i,E=round(E,1),k=m["k"],tau_s=round(tau,1),P_Wcm3=round(E/tau,3),safety=m["safety"],supply=m["supply"],cost=m["cost"],Tm=m.get("Tm"),vac=m["vac"]))
        if "Tm" in m:   # composites with graphite flake (Lewis-Nielsen) and with foams (A: k = ks (1-eps)^1.5)
            for phi in (0.05,0.10,0.15,0.20):
                f=MAT["graphite"]; k=L.mix_k(m["k"],f["k"],phi,"flake",100.0)
                if k is None: continue
                Ec=(1-phi)*E+phi*f["rho"]*f["cp"]*(win[1]-win[0]); rho=(1-phi)*m["rho"]+phi*f["rho"]; cp=((1-phi)*m["rho"]*m["cp"]+phi*f["rho"]*f["cp"])/rho
                al=k/(rho*1e3*cp*1e3); tau=Lh**2/al
                STO.append(dict(win=win_name,kind=f"+graphite flake {phi*100:g}%",id=i,E=round(Ec,1),k=round(k,2),tau_s=round(tau,1),P_Wcm3=round(Ec/tau,3),safety=max(m["safety"],1),supply=m["supply"],cost=m["cost"]*(1-phi)+1.5*phi,Tm=m["Tm"],vac=m["vac"]))
            for fm,eps in (("graphfoam",0.85),("graphfoam",0.92),("cu",0.92),("al",0.92)):
                fo=MAT[fm]; ks=fo["k"] if fm!="graphfoam" else 1500.0     # graphite-foam ligament k high; bulk foam value gives 150 at 0.5 g/cc
                k=ks*(1-eps)**1.5+eps*m["k"]; Ec=eps*E+(1-eps)*fo["rho"]*fo["cp"]*(win[1]-win[0]) ; rho=eps*m["rho"]+(1-eps)*fo["rho"]; cp=(eps*m["rho"]*m["cp"]+(1-eps)*fo["rho"]*fo["cp"])/rho
                al=k/(rho*1e3*cp*1e3); tau=Lh**2/al
                STO.append(dict(win=win_name,kind=f"in {fm} foam, porosity {eps:g}",id=i,E=round(Ec,1),k=round(k,2),tau_s=round(tau,1),P_Wcm3=round(Ec/tau,3),safety=m["safety"],supply=m["supply"],cost=m["cost"]*eps+fo["cost"]*(1-eps)*fo["rho"]/m["rho"],Tm=m["Tm"],vac=m["vac"]))
R["store"]=STO
# ---------------- 8. HEATER (cold start / reverse mode): Wh/kg and Wh/L, release T
HT=[]
def heater(i,Whkg,WhL,Trel,how,note=""):
    m=MAT[i]; HT.append(dict(id=i,name=m["name"],Whkg=round(Whkg,1),WhL=round(WhL,1),T_release=Trel,how=how,safety=m["safety"],supply=m["supply"],cost=m["cost"],diel=m["diel"],note=note))
for i in ("naac","[REDACTED media B]","xylitol","paraffin","soywax","beeswax","stearic","lauric","tallow","peg","glauber","cacl2h","mgcl2h","mgno3h","solarsalt"):
    m=MAT[i]; swing=40 if m["Tm"]<100 else 100; E=m["Lh"]+m["cp"]*swing; heater(i,E/3.6,E*m["rho"]/3.6,m["Tm"],"phase-change (latent plus %d K sensible)"%swing, m.get("note",""))
w=MAT["water"]; heater("water",w["cp"]*50/3.6,w["cp"]*50*w["rho"]/3.6,90,"hot water tank, 50 K swing")
b=MAT["basalt"]; heater("basalt",b["cp"]*200/3.6,b["cp"]*200*b["rho"]*0.6/3.6,250,"rock bed, 200 K swing, 0.6 packing")
z=MAT["zeolite"]; heater("zeolite",z["Lsorb"]*1e3/z["rho"]/3.6,z["Lsorb"]*1e3/3.6,150,"water-sorption heat (charge at 130 to 180 C), heat released on wetting")
sg=MAT["silicagel"]; heater("silicagel",sg["Lsorb"]*1e3/sg["rho"]/3.6,sg["Lsorb"]*1e3/3.6,70,"water-sorption heat (charge 70 to 90 C)")
R["heater"]=sorted(HT,key=lambda x:-x["Whkg"])
# ---------------- 9. COVER (1 m2, 50 mm, 50 K) in air and in vacuum (A values)
VACK={"aerogel":0.004,"mli":0.0003,"regolith":0.01,"ash":0.01,"pumice":0.003,"vermic":0.008,"diatom":0.006,"sand":0.01,"foamglass":0.03,"rockwool":0.03,"cellulose":0.02,"down":0.02,"wool":0.02,"hemp":0.02,"cork":0.03,"cnf":0.004,"pir":0.015,"xps":0.015,"basaltfibre":0.03,"silica":0.01,"kaolin":0.02,"basaltdust":0.01}
CV=[]
for i in ("aerogel","cnf","down","wool","cellulose","hemp","cork","pir","xps","foamglass","rockwool","basaltfibre","pumice","vermic","diatom","ash","sawdust","sand","regolith","mli","xe","he","air","wood","glass","cement","geopoly","basalt"):
    m=MAT[i]; t=C.COVER_REF["thick_mm"]*1e-3; dT=C.COVER_REF["dT"]
    q_air=m["k"]*dT/t if i!="mli" else None; kv=VACK.get(i)
    CV.append(dict(id=i,name=m["name"],k_air=m["k"],q_air_W_m2=round(q_air,1) if q_air else None,k_vac=kv,q_vac_W_m2=round(kv*dT/t,2) if kv else None,mass_kg_m2=round(m["rho"]*1000*t,2),cost_usd_m2=round(m["cost"]*m["rho"]*1000*t,2),Tlo=m["Tlo"],Thi=m["Thi"],safety=m["safety"],supply=m["supply"],vac=m["vac"]))
R["cover"]=CV
# ---------------- 10. SURFACE radiators: area for 100 kW at loop T, edge-on 150 W/m2 environment (A)
SU=[]
for i in ("osr","whitepaint","blackpaint","goldfoil","polal","blackchrome","basaltdust"):
    m=MAT[i]
    for Tc in C.RAD["T_loop_C"]:
        q=2*m["eps"]*C.RAD["sigma"]*(Tc+273.15)**4-C.RAD["env_W_m2"]*m["alpha"]/0.15*0.0-150.0*(m["alpha"]/0.15)*0.0   # env load carried on the sink side (A)
        env=C.RAD["env_W_m2"]*(m["alpha"]/0.15); qn=2*m["eps"]*C.RAD["sigma"]*(Tc+273.15)**4-env
        SU.append(dict(id=i,T=Tc,alpha=m["alpha"],eps=m["eps"],q_net=round(qn,1),area_m2_per_100kW=round(1e5/qn,0) if qn>10 else None,alpha_over_eps=round(m["alpha"]/m["eps"],2)))
R["surface"]=SU
# ---------------- 11. SHELL (PPA-2)
P2=C.PPA2; Aenv=2*(P2["L"]*P2["D"])+2*(P2["W"]*P2["D"])+P2["L"]*P2["W"]
SH=[]
ref=MAT["pir"]["k"]*P2["dT"]*Aenv/(P2["t_ins_mm"]*1e-3)/1e3
bridge=P2["draft_leak_kW"]/ref
for i in ("pir","xps","foamglass","aerogel","rockwool","cellulose","hemp","wool","down","cork","pumice","vermic","cnf","basaltfibre","sawdust"):
    m=MAT[i]; leak=bridge*m["k"]*P2["dT"]*Aenv/(P2["t_ins_mm"]*1e-3)/1e3; need=m["k"]*P2["dT"]*Aenv*bridge/(P2["draft_leak_kW"]*1e3)*1e3
    SH.append(dict(id=i,k=m["k"],leak_kW_200mm=round(leak,1),thick_mm_for_draft_leak=round(need,0),mass_t_per_200mm=round(m["rho"]*Aenv*0.2,1),cost_k=round(m["cost"]*m["rho"]*1000*0.2*Aenv/1e3,1),safety=m["safety"],supply=m["supply"],note=m.get("note","")))
R["shell_insul"]=sorted(SH,key=lambda x:x["leak_kW_200mm"]); R["shell_geom"]=dict(A_env_m2=Aenv,bridge_factor=round(bridge,2),ref_pir_kW=round(ref,2))
# fibre-ice conductivity (Maxwell, ice matrix)
FI=[]
for fib,kf in (("wood/sawdust (cell wall)",0.4),("basalt fibre (bulk)",1.7),("cellulose nanofibre",0.5),("PIR-foam beads",0.03)):
    for ph in P2["fibres"]:
        km=MAT["ice"]["k"]; ke=km*(kf+2*km+2*ph*(kf-km))/(kf+2*km-ph*(kf-km)); FI.append(dict(fibre=fib,phi=ph,k=round(ke,2)))
R["fibre_ice"]=FI
# ---------------- 12. PPA mini-screens
PP={}
# PPA-1 battery: pack heat during fast charge and cold start
pack_kWh=700; Pheat=6.0; E_buf=Pheat*1e3*1800   # 30-min buffer of a 6 kW peak
pcm=[(i,E_buf/(MAT[i]["Lh"]*1e3)/0.8) for i in ("paraffin","soywax","lauric","eicosane")]
cold_E=3500*1.0e3*30   # 3.5 t pack, 1 J/gK, -20 -> +10
PP["PPA-1"]=dict(pcm_buffer_kg={i:round(m,0) for i,m in pcm},cold_start_MJ=round(cold_E/1e6,0),cold_start_kWh=round(cold_E/3.6e6,1),
   naac_pack_kg_for_cold_start=round(cold_E/(MAT["naac"]["Lh"]*1e3),0),pct_of_pack=round(100*cold_E/3.6e6/pack_kWh,1),note="A: pack 700 kWh, 3.5 t, 1 J/gK average, 6 kW peak heat 30 min")
# PPA-2: thermosyphon pick, leak, fibre ice -> already above
PP["PPA-2"]=dict(thermosyphon_top3_at_minus10=[x for x in R["merit"] if x["T"]==-10][:3],leak_note="see shell_insul")
# PPA-3: foam-glass void ingress: stacked blocks leave gap fraction
PP["PPA-3"]=dict(void_gap_fraction=0.15,ingress_reduction_pct=85,foamglass_kg_per_m3=120,crush_depth_m_closed_cell=round(1.0e6/(1025*9.81),0),note="A: closed-cell foam glass crushes near 1 MPa = about 100 m depth; PPA-3 floods are surface events")
# PPA-4: 1 MWh_th store 50->86 C, and heat pump COP
S4=[]
for i,(lo,hi) in (("water",(50,86)),("basalt",(50,86)),("paraffin",(40,70)),("naac",(40,75)),("[REDACTED media B]",(100,135)),("soywax",(40,70))):
    m=MAT[i]; E=store_E(m,(lo,hi)) if "Tm" in m else m["cp"]*m["rho"]*(hi-lo)*(0.6 if i=="basalt" else 1.0)
    S4.append(dict(id=i,kWh_per_m3=round(E/3.6,1),m3_per_MWh=round(1000/(E/3.6),1)))
PP["PPA-4"]=dict(store_1MWh=S4,cop_50to86=round(0.5*(359.15)/36,1),cop_50to70=round(0.5*(343.15)/20,1),note="COP = 0.5 x Carnot (A)")
# PPA-5: radiators (see surface), loop fluid ranking (loop)
PP["PPA-5"]=dict(note="radiator surface and loop fluid tables above")
# PPA-6: ice thermal storage vs chilled water for 1 MWh_th cooling
PP["PPA-6"]=dict(ice_kWh_m3=round(334*0.92/3.6,1),chilled_water_kWh_m3=round(4.18*8*1.0/3.6,1),ratio=round((334*0.92)/(4.18*8),1))
R["ppa"]=PP
json.dump(R,open("results/media.json","w"),indent=1,default=str)
print("media sims part1 done", R["n_formulations"],R["n_tim_rows"],R["tim_calibration"])
