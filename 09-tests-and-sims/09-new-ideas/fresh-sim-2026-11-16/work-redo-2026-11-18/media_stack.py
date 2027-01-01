# -*- coding: utf-8 -*-
"""PHASE B1c: media stacks through the saved tower thermal model (M.ceiling). Reads results/media.json. Writes results/media_stack.json"""
import json, itertools, sys
import c_media as C, media_lib as L, mlib
G=mlib.load(); M=G["M"]; mm=M.mm; MAT=C.MATS
R=json.load(open("results/media.json")); OUT={}
RTOP,RIF=M.RTOP,M.RIF
def W(cf): return M.ceiling(cf)
# saved classes for reference
OUT["saved"]={c:round(W(G["cool"](c,"square")),1) for c in ("C1","C2","C3","C3+","C4","C5")}
CAL=R["tim_calibration"]["offset_mm2KW"]
# option lists (all values come from the media results)
TIM=[("grease 15 (saved)",15.0,"today",1),("silicone+MgO paste (cheapest <=8)",7.85,"today",1),("Ga-alloy LM pure (saved 4)",4.0,"today",3),("Ga-alloy + SiC filler",None,"today",3)]
_T=L.tim_rows(L.formulations()); _g=min([t for t in _T if t["matrix"]=="[REDACTED media A]" and t["filler"]=="sic"],key=lambda t:t["R"])
TIM[3]=(f"Ga-alloy+SiC d{_g['d_um']}um phi{_g['phi']}",_g["R"]+CAL,"today",3)
WRAP=[("Cu foil 100 um",1.64,"today",1),("graphite sheet 25 um (saved)",2.0,"today",2),("graphite sheet 50 um",4.0,"today",2),("graphite sheet 100 um (contact cap)",6.0,"near",3)]
BOND=[("oxide only (saved base)",1.0,"today",0),("filled bond x0.5 (saved L3)",0.5,"near",1),("oxide + 5% Cu pillars (model)",0.34,"near",1),("diamond-like film + pillars (model)",0.30,"ceiling",2)]
def fl(name,kind=None):
    for f in R["fluids"]:
        if f["name"]==name: return f
FLU=[("none (no top micro, no cavity)",None,None,"today",0,"-")]
for n,lab,cx in [("water single-phase","water 1ph (passivated walls)",2),("egw single-phase","glycol-water 1ph (passivated)",2),("siloil single-phase","silicone oil 1ph (dielectric)",1),("r1233 single-phase","R1233zd 1ph (dielectric)",1),("hfe single-phase","HFE-class 1ph (dielectric)",1),
                 ("water two-phase (mid band)","water 2ph mid",3),("co2 two-phase (mid band)","CO2 2ph mid (dielectric)",3),("r1233 two-phase (mid band)","R1233zd 2ph mid (dielectric)",3),("ammonia two-phase (mid band)","ammonia 2ph mid (toxic)",4),("propane two-phase (mid band)","propane 2ph mid (flammable)",3),("hfe two-phase (mid band)","HFE 2ph mid (dielectric, PFAS)",3)]:
    f=fl(n); mt=f["mat"]; FLU.append((lab,f["Rtop"],f["Rcav"],mt,cx,f["diel"]))
def _vap_cap(key,ce,micro=True):
    v=C.VAP; pr=v["fluids"].get(key)
    if pr is None: return 0.0
    rho,hfg=pr; qc=rho*hfg*1e3*v["v_max_m_s"]*v["A_flow_cavity_m2"]; qt=rho*hfg*1e3*v["v_max_m_s"]*v["A_flow_top_m2"] if micro else 0.0
    return {0:0,1:16,2:8,4:4}[ce]*qc+qt
_FKEY={"water 2ph":"water","CO2 2ph":"co2","R1233zd 2ph":"r1233","ammonia 2ph":"ammonia","propane 2ph":"propane","HFE 2ph":"hfe"}
combos=[]
for (tn,tr,tm,tc),(wn,wg,wm,wc),(bn,bf,bm,bc),(fn,rt,rc,fm,fc,fd) in itertools.product(TIM,WRAP,BOND,FLU):
    for micro in ((False,) if fn.startswith("none") else (False,True)):
        for ce in ((0,) if fn.startswith("none") else (0,4,2,1)):
            if not micro and ce==0 and not fn.startswith("none"): continue
            cf=dict(g_side=wg,Rif=RIF*bf)
            cf["Rtop"]=mm(rt) if micro else RTOP*0.8-mm(15-(tr+0.0))
            if ce: cf.update(cav_every=ce,Rcav=mm(rc))
            w=W(cf)
            for _k,_v in _FKEY.items():
                if fn.startswith(_k): w=min(w,_vap_cap(_v,ce,micro)) if (micro or ce) else w
            if w<=0: continue
            feat="ceiling" if ce==1 else ("near" if (micro or ce in (4,2)) else "today"); mats=[m for m in (tm,wm,bm,fm,feat) if m]; order={"today":1,"near":2,"ceiling":3}; mt=max(mats,key=lambda m:order[m])
            cx=tc*0+wc+bc+(fc*(1+(0 if ce==0 else 1))+(1 if micro else 0)+(0 if ce==0 else {4:1,2:2,1:3}[ce])) +(1 if fd=="N" and (micro or ce) else 0)
            saf=max(MAT[{"grease 15 (saved)":"silicone"}.get(tn,"silicone")]["safety"],3 if "Ga-alloy" in tn else 1,{"ammonia":4,"propane":4,"hfe":2,"r1233":2,"co2":2,"water":1,"glycol":3,"silicone":1}.get(fn.split()[0].lower().replace("glycol-water","glycol"),1) if fn!="none (no top micro, no cavity)" else 1)
            combos.append(dict(W=round(w,1),tim=tn,wrap=wn,bond=bn,fluid=fn,micro_top=micro,cav_every=ce,maturity=mt,complexity=cx,safety=saf,dielectric=fd))
OUT["n_combos"]=len(combos)
def pareto(rows):
    P=[]
    for r in sorted(rows,key=lambda r:(-r["W"],r["complexity"],r["safety"])):
        if not any(q["W"]>=r["W"] and q["complexity"]<=r["complexity"] and q["safety"]<=r["safety"] and (q["W"]>r["W"] or q["complexity"]<r["complexity"] or q["safety"]<r["safety"]) for q in P): P.append(r)
    return P
for mat in ("today","near","ceiling"):
    ok=[c for c in combos if {"today":1,"near":2,"ceiling":3}[c["maturity"]]<={"today":1,"near":2,"ceiling":3}[mat]]
    for dsl in ("any","dielectric"):
        rows=[c for c in ok if dsl=="any" or c["dielectric"] in("Y","-") ]
        P=pareto(rows); P=sorted(P,key=lambda r:-r["W"])
        OUT[f"pareto|{mat}|{dsl}"]=dict(n=len(rows),best_W=P[0]["W"],front=P[:14])
# vapour-flow (choking) cap per tower for two-phase fluids (physics check, fix F6)
def vap_cap(key,ce,micro=True):
    v=C.VAP; pr=v["fluids"].get(key)
    if pr is None: return 0.0
    rho,hfg=pr; qc=rho*hfg*1e3*v["v_max_m_s"]*v["A_flow_cavity_m2"]; qt=rho*hfg*1e3*v["v_max_m_s"]*v["A_flow_top_m2"] if micro else 0.0
    ncav={0:0,1:16,2:8,4:4}[ce]; return ncav*qc+qt
OUT["vapour_cap"]={k:dict(Q_per_cavity_W=round(vap_cap(k,1,False)/16,1) if C.VAP["fluids"][k] else None,tower_cap_W_every_die=round(vap_cap(k,1),0)) for k in C.VAP["fluids"]}
def capped(cf,cap):
    if cap<=0: return None
    W0=W(cf)
    if W0<=cap: return cf
    lo,hi=1.0,2000.0
    for _ in range(60):
        s_=(lo*hi)**0.5; c2=dict(cf,Rtop=cf["Rtop"]*s_,Rcav=cf["Rcav"]*s_)
        if W(c2)>cap: lo=s_
        else: hi=s_
    return dict(cf,Rtop=cf["Rtop"]*hi,Rcav=cf["Rcav"]*hi)
# derived classes (named explicit stacks)
def stack(name,tim,wrap,bond,fluid,micro,ce):
    t=[x for x in TIM if x[0].startswith(tim)][0]; w=[x for x in WRAP if x[0].startswith(wrap)][0]; b=[x for x in BOND if x[0].startswith(bond)][0]; f=[x for x in FLU if x[0].startswith(fluid)][0]
    cf=dict(g_side=w[1],Rif=RIF*b[1]); cf["Rtop"]=mm(f[1]) if micro else RTOP*0.8-mm(15-t[1])
    if ce: cf.update(cav_every=ce,Rcav=mm(f[2]))
    return dict(name=name,cf={k:(round(v,5) if isinstance(v,float) else v) for k,v in cf.items()},W=round(W(cf),1),tim=t[0],wrap=w[0],bond=b[0],fluid=f[0],micro=micro,ce=ce)
CL=[stack("MA today (media-derived)","Ga-alloy LM","graphite sheet 50","oxide only","none",False,0),
    stack("MA-lite today (cheap)","silicone+MgO","Cu foil","oxide only","none",False,0),
    stack("MB near, water passivated","Ga-alloy LM","graphite sheet 100","filled bond x0.5","water 1ph",True,2),
    stack("MB-d near, dielectric 1ph (R1233zd)","Ga-alloy LM","graphite sheet 100","filled bond x0.5","R1233zd 1ph",True,2),
    stack("MC-w ceiling, water 2ph","Ga-alloy LM","graphite sheet 100","oxide + 5% Cu","water 2ph",True,1),
    stack("MC-d ceiling, CO2 2ph (dielectric)","Ga-alloy LM","graphite sheet 100","oxide + 5% Cu","CO2 2ph",True,1),
    stack("MC-r ceiling, R1233zd 2ph (dielectric)","Ga-alloy LM","graphite sheet 100","oxide + 5% Cu","R1233zd 2ph",True,1),
    stack("MC-a ceiling, ammonia 2ph (toxic)","Ga-alloy LM","graphite sheet 100","oxide + 5% Cu","ammonia 2ph",True,1),
    stack("MC-p ceiling, propane 2ph (flammable)","Ga-alloy LM","graphite sheet 100","oxide + 5% Cu","propane 2ph",True,1)]
KEYMAP={"MC-w":"water","MC-d":"co2","MC-r":"r1233","MC-a":"ammonia","MC-p":"propane"}
for c in CL:
    k=c["name"].split(" ")[0]
    if k in KEYMAP:
        cap=vap_cap(KEYMAP[k],c["ce"],c["micro"]); c["W_thermal_uncapped"]=c["W"]; c["vapour_cap_W"]=round(cap,0)
        if cap<=0: c["valid"]=False; c["W"]=0.0; c["why"]="CO2 has no liquid phase above 31 C; towers run coolant at 30 to 55 C"
        else:
            c2=capped(c["cf"],cap) if False else None
            cf2=capped({kk:(vv) for kk,vv in c["cf"].items()},cap)
            c["valid"]=cap>=W(c["cf"]); 
            if not c["valid"]:
                c["why"]="vapour-flow cap %.0f W per tower is below the thermal value %.0f W"%(cap,c["W"])
                if cap>=300: c["cf"]={kk:(round(vv,5) if isinstance(vv,float) else vv) for kk,vv in cf2.items()}; c["W"]=round(W(cf2),1); c["valid"]="capped"
                else: c["W"]=0.0; c["valid"]=False
            else: c["why"]="cap above thermal value"
    else: c["valid"]=True
OUT["classes"]=CL
# sensitivity of the two-phase classes to the published bands (low/mid/high)
sens=[]
for i in ("water","co2","r1233","ammonia","propane","hfe"):
    for band,bn in ((0,"low"),(1,"mid"),(2,"high")):
        r=L.twophase(i,band); cf=dict(g_side=6.0,Rif=RIF*0.34,Rtop=mm(r["top"]["R"]),cav_every=1,Rcav=mm(r["cavity"]["R"])); sens.append(dict(fluid=i,band=bn,Rcav=round(r["cavity"]["R"],1),W=round(W(cf),0)))
OUT["twoph_sens"]=sens
# model-derived cavity vs saved assumptions
OUT["assumption_check"]=dict(saved_Rcav_C4=40,saved_Rcav_C5=30,saved_Rtop_C4=10,saved_Rtop_C5=6.5,water_1ph_Rtop=fl("water single-phase")["Rtop"],water_1ph_Rcav=fl("water single-phase")["Rcav"],
   note="the saved C4 and C5 assume cavity 40 and 30 mm2K/W; single-phase water gives 60. Only a two-phase fluid reaches C4/C5 values (model, band mid).")
json.dump(OUT,open("results/media_stack.json","w"),indent=1)
print(OUT["saved"]); print(OUT["n_combos"])
for c in CL: print(c["name"],c["W"])
for k,v in OUT.items():
    if k.startswith("pareto"): print(k,v["n"],v["best_W"],[(r["W"],r["complexity"],r["fluid"][:14],r["cav_every"]) for r in v["front"][:3]])
