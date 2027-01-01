# -*- coding: utf-8 -*-
"""MEDIA RERUN with the expanded registry (340 materials = 125 + 215 audit additions; screen.py verdicts), plus the safer-fluid screen (the 6:43 AM words).
Sections: A pastes and gels (TIM), B side wraps, C bond fill, D moving fluids single-phase and two-phase with vapour-flow cap, E stores, F covers and fills.
Compared against the saved redo bests (work-redo results/media.json). Writes results/media_rerun.json"""
from common import *
import itertools, copy
import mats_extra as XM, screen as S
XM.add_all; MAT=C.MATS
OLD=json.load(open(os.path.join(H,"work-redo-2026-11-18/results/media.json"))); CAL=OLD["tim_calibration"]["offset_mm2KW"]
SCR={r["id"]:r for r in S.run}
def ok(i,cls,allow_cond=True): v=SCR[i][cls]; return v=="ok" or (allow_cond and v=="cond")
OUT={}
# ======================================================= A. pastes and gels
NEWMAT=["vaseline","glycerin","olive","canola","castor","jojoba","palmoil","carnauba","candelilla","microwax","cocoabutter","lanolin","pgpure","pva","gelatin","agar","xanthan","cmc","alginate","greasecomm","pfpe","siliconegrease","motoroil","hydoil","honey","egpure","parylene"]
NEWFILL=["tio2","magnetite","hematite","mica","talc","ceo2","brass","bronze","tin","zinc","nickel","ti","ss316","indium","bismuth","w","mo","cuw","si","quartz","sapphire","borosil","mgf2","caf2","zro2","pencil","actcarbon","mos2","ws2","hgms","cenosphere","fumedsilica","shellpow","shell","bone","pearl","coral","ricehusk","sugar","cornstarch","flour","granite","marble","brick","portland","aac","gypsum","expclay","cufoam","steelwool","pet","hdpe","nylon","pmma"]
SHP={"mica":["flake"],"talc":["flake"],"pearl":["flake"],"pencil":["flake","sphere"],"cufoam":["sphere"],"steelwool":["fibre"],"pet":["fibre"],"nylon":["fibre"],"hdpe":["sphere"],"pmma":["sphere"],"fumedsilica":["sphere"],"mos2":["flake"],"ws2":["flake"],"ricehusk":["flake"],"bone":["sphere"],"shell":["sphere"],"shellpow":["sphere","flake"],"cornstarch":["sphere"],"flour":["sphere"],"sugar":["sphere"],"bismuth":["sphere"],"indium":["sphere","flake"],"tin":["sphere"],"zinc":["sphere","flake"],"nickel":["sphere","flake"]}
FILL_NEW=[f for f in NEWFILL if SCR[f]["PKG"]!="excl"]
MAT_NEW=[m for m in NEWMAT if SCR[m]["PKG"]!="excl"]
for f in FILL_NEW: L.FSHAPES[f]=SHP.get(f,["sphere","bimodal sphere"])
base_mx=list(C.MATRICES); base_fl=list(C.FILLERS)
C.MATRICES=base_mx+MAT_NEW; C.FILLERS=base_fl+FILL_NEW
for f in ("tio2","mica","talc","ceo2","brass","tin","zinc","nickel","pencil","hgms","fumedsilica","magnetite","hematite","shell","bone","quartz","granite","marble","gypsum","zro2","cenosphere","mos2"): C.TODAY_OK.add(f)
def maturity2(mx,fl): return L.maturity(mx,fl)
TODAY_MX={"silicone","epoxy","mineraloil","pao","siloil","soyester","paraffin","peg","water","egw","[REDACTED media A]","cement","beeswax","soywax","tallow","glycw","hydrogel","ice","vaseline","glycerin","olive","canola","castor","jojoba","palmoil","carnauba","candelilla","microwax","cocoabutter","lanolin","pgpure","greasecomm","siliconegrease","motoroil","hydoil","pfpe","gelatin","agar","xanthan","cmc","alginate","pva","egpure","honey","parylene"}
C.TODAY_MATRIX=TODAY_MX
F=L.formulations; OUT["n_formulations"]=len(F)
ALLOWED_MX=set(base_mx)|set(MAT_NEW)-{"ice","water","egw","hydrogel","cement","glycw"}
PASTE_MX=[m for m in (set(base_mx)|set(MAT_NEW)) if MAT[m]["form"] in("liquid","paste","gel","phase-change") and m not in("water","egw","hydrogel","cement","ice","glycw","gelatin","agar","xanthan","cmc","alginate","pva","egpure","honey","gaslid")]
rows=[]
for x in F:
    if x["matrix"] not in PASTE_MX: continue
    if x["eta_rel"]>C.PASTE_ETA_REL_MAX: continue
    if x["matrix"]=="[REDACTED media A]" and x["filler"] in ("cu","ag","al","zno","tin","zinc","brass","bronze","nickel","indium","bismuth","mg","cuw"): continue
    b=L.blt_um(x["d_um"],x["phi"],x["shape"]); R=L.r_tim(x["k"],b)+CAL
    vm,vf=SCR[x["matrix"]]["PKG"],SCR[x["filler"]]["PKG"]
    if "excl" in (vm,vf): continue
    a=L.comp_attr([x["matrix"],x["filler"]])
    if a["Thi"]<110 or a["Tlo"]>0: continue
    rows.append(dict(matrix=x["matrix"],filler=x["filler"],shape=x["shape"],d_um=x["d_um"],phi=x["phi"],k=x["k"],R=R,mat=x["mat"],cost=x["cost"],safety=a["safety"],verdict="cond" if "cond" in (vm,vf) else "ok",new_matrix=x["matrix"] in MAT_NEW,new_fill=x["filler"] in FILL_NEW,cond=a.get("diel")))
OUT["n_paste_rows"]=len(rows)
def fmt(r): return {k:(round(v,3) if isinstance(v,float) else v) for k,v in r.items}
rows_s=sorted(rows,key=lambda r:r["R"])
OUT["paste_best_all"]=[fmt(r) for r in rows_s[:10]]
OUT["paste_best_new_only"]=[fmt(r) for r in rows_s if r["new_matrix"] or r["new_fill"]][:12]
OUT["paste_best_old_registry"]=[fmt(r) for r in rows_s if not(r["new_matrix"] or r["new_fill"])][:5]
OUT["paste_best_ok_verdict"]=[fmt(r) for r in rows_s if r["verdict"]=="ok"][:6]
# cheapest to beat the saved grease (15) and 8
def cheapest(Rmax,only_new=False):
    rs=[r for r in rows if r["R"]<=Rmax and (not only_new or r["new_matrix"] or r["new_fill"])]; return fmt(min(rs,key=lambda r:r["cost"])) if rs else None
OUT["paste_cheapest"]={str(x):dict(any=cheapest(x),new_only=cheapest(x,True),old_saved=OLD["tim_cheapest_le"].get(str(x))) for x in (15,8,5)}
OUT["old_tim_best"]=OLD["tim_best"]["ceiling"][0]
OUT["tim_floor_note"]="contact floor: 2 interfaces x 1.0 mm2K/W = 2.0 plus bond line; best any mix about %.2f vs saved %.2f"%(rows_s[0]["R"],OLD["tim_best"]["ceiling"][0]["Rcal"])
# new matrices alone (unfilled and filled) ranking, organic and household
byfam={}
for r in rows:
    key=r["matrix"]; 
    if key not in byfam or r["R"]<byfam[key]["R"]: byfam[key]=r
OUT["paste_by_matrix_best"]={k:fmt(v) for k,v in sorted(byfam.items,key=lambda kv:kv[1]["R"])}
# the organic and household only (no metal or ceramic fillers): best organic-everything paste
ORGF={"cornstarch","flour","sugar","shell","shellpow","bone","pearl","coral","ricehusk","tio2","talc","mica","caco3","hydroxy","biochar","cnf","kaolin","basaltdust","silica","fumedsilica","granite","marble","quartz","gypsum","pencil","graphite","mgo","al2o3","zno","sic"}
ORGM={"vaseline","glycerin","olive","canola","castor","jojoba","palmoil","carnauba","candelilla","microwax","cocoabutter","lanolin","pgpure","beeswax","soywax","tallow","soyester","paraffin","peg","mineraloil","pao"}
household=[r for r in rows if r["matrix"] in ORGM and r["filler"] in ORGF]
OUT["paste_household_best"]=[fmt(r) for r in sorted(household,key=lambda r:r["R"])[:8]]
# ======================================================= B. side wraps
WR=[]
for i,m in MAT.items:
    if m["form"] not in("solid",) and i not in("cufoam",): continue
    if m["k"]<5: continue
    if SCR[i]["PKG"]=="excl": continue
    if SCR[i]["cond"] and False: pass
    for t in C.WRAP["thick_um"]:
        g=min(C.WRAP["cap"],C.WRAP["g_ref"]*m["k"]*t*1e-6/C.WRAP["kt_ref"]); area=88e-6
        WR.append(dict(mat=i,name=m["name"],t_um=t,g=round(g,2),cost_usd_per_tower=round(m["rho"]*1000*t*1e-6*area*m["cost"],4),new=i not in base_ids if (base_ids:=[j for j in MAT if MAT[j].get("src")!="A:audit"]) else False,verdict=SCR[i]["PKG"],safety=m["safety"]))
WR=[w for w in WR]
OUT["wraps_top"]=sorted(WR,key=lambda w:(-w["g"],w["cost_usd_per_tower"]))[:14]
def cheap_wrap(gmin): 
    rs=[w for w in WR if w["g"]>=gmin]; return min(rs,key=lambda w:w["cost_usd_per_tower"]) if rs else None
OUT["wrap_cheapest_for_g"]={str(g):cheap_wrap(g) for g in (2.0,4.0,6.0)}
OUT["wrap_cheapest_for_g_old"]={str(g):min([w for w in OLD["wraps"] if w["g"]>=g],key=lambda w:w["cost_usd_per_tower"]) for g in (2.0,4.0,6.0)}
OUT["wraps_new_best"]=sorted([w for w in WR if w["new"]],key=lambda w:(-w["g"],w["cost_usd_per_tower"]))[:8]
# ======================================================= C. bond fill (1 um gap)
base_gap=OLD["bond_base_mm2KW"]; BF=[]
thin={"sapphire":0.3,"quartz":0.3,"mgf2":0.2,"caf2":0.2,"mica":0.3,"borosil":1.0,"parylene":1.0,"zro2":0.5}
for nm,i in (("sapphire film","sapphire"),("quartz film","quartz"),("MgF2 film","mgf2"),("CaF2 film","caf2"),("parylene film","parylene"),("borosilicate film","borosil")):
    k=MAT[i]["k"]*thin.get(i,0.3)
    for a in (0,0.05,0.10,0.20):
        keff=a*400+(1-a)*k; Rg=C.BOND["gap_um"]*1e-6/keff*1e6+C.BOND["R_fixed_mm2KW"]; BF.append(dict(fill=nm,pillar_frac=a,f=round(Rg/base_gap,3)))
OUT["bond_new_best"]=sorted(BF,key=lambda b:b["f"])[:4]; OUT["bond_old_best"]=OLD["bond_hybrid"][:3]
# ======================================================= D. moving fluids with the tower model
T=model; mm,W,RIF,RTOP=T.mm,T.W,T.RIF,T.RTOP
# vapour-flow data at 45 C saturation: (rho_vapour kg/m3, hfg kJ/kg, Psat MPa) (A, handbook-class), boiling-h bands W/m2K (low, mid, high) (A)
VAP2={"water":(0.065,2394,0.0096),"ammonia":(13.5,1070,1.78),"propane":(33.0,330,1.53),"r1233":(14.3,172,0.22),"hfe":(4.5,110,0.07),"methanol":(0.85,1090,0.044),"acetone":(1.49,520,0.07),
"r134a":(57.0,163,1.16),"r410a":(106.0,156,2.7),"r32":(71.0,270,2.7),"r1234yf":(60.0,128,1.15),"r1234ze":(44.0,150,0.88),"r1336":(11.0,165,0.17),"r1224":(19.9,160,0.33),"r245fa":(15.3,185,0.28),"r600a":(15.4,330,0.63),"pentane":(4.2,350,0.15),
"ethanol":(0.40,900,0.023),"ipa":(0.32,700,0.014),"hfe7000":(10.7,140,0.135)}
HB={"r134a":(20e3,35e3,55e3),"r410a":(25e3,40e3,65e3),"r32":(25e3,40e3,65e3),"r1234yf":(20e3,32e3,50e3),"r1234ze":(20e3,32e3,50e3),"r1336":(18e3,28e3,45e3),"r1224":(18e3,28e3,45e3),"r245fa":(18e3,28e3,45e3),"r600a":(20e3,35e3,55e3),"pentane":(20e3,35e3,55e3),"ethanol":(22e3,36e3,63e3),"ipa":(20e3,34e3,60e3),"hfe7000":(8e3,15e3,25e3)}
C.TWOPH_H.update(HB)
V=C.VAP
def vcap(key,ce=1,micro=True):
    rho,hfg,_=VAP2[key]; qc=rho*hfg*1e3*V["v_max_m_s"]*V["A_flow_cavity_m2"]; qt=rho*hfg*1e3*V["v_max_m_s"]*V["A_flow_top_m2"] if micro else 0
    return {0:0,1:16,2:8,4:4}[ce]*qc+qt
def capped(cf,cap):
    W0=W(cf)
    if W0<=cap: return cf,W0
    lo,hi=1.0,5000.0
    for _ in range(60):
        s_=(lo*hi)**0.5; c2=dict(cf,Rtop=cf["Rtop"]*s_,Rcav=cf["Rcav"]*s_)
        if W(c2)>cap: lo=s_
        else: hi=s_
    c2=dict(cf,Rtop=cf["Rtop"]*hi,Rcav=cf["Rcav"]*hi); return c2,W(c2)
PEND={"water":(1,"A1 non-toxic"),"ammonia":(4,"B2L toxic"),"propane":(4,"A3 flammable"),"r1233":(2,"A1"),"hfe":(2,"A1"),"methanol":(4,"toxic flammable"),"acetone":(3,"flammable")}
FLU=[]
for i,m in MAT.items:
    if "mu" not in m or m["form"]!="liquid" and i not in ("water",): continue
    if m.get("mu",0)>200: continue                    # too viscous for 50 um channels (honey, glycerin, castor...)
    sc=SCR[i]
    try: Fp=L.fluid_prop(i); r=L.anchored(Fp)
    except Exception as e: continue
    if not r["top"] or not r["cavity"]: continue
    cf=dict(g_side=6.0,Rif=RIF*0.5,Rtop=mm(r["top"]["R"]),cav_every=2,Rcav=mm(r["cavity"]["R"]))
    FLU.append(dict(id=i,name=m["name"],mode="1ph",W=round(W(cf),1),Rtop=round(r["top"]["R"],1),Rcav=round(r["cavity"]["R"],1),pump_W=round(r["cavity"]["pump"],2),safety=m["safety"],diel=m["diel"],INT=sc["INT"],PKG=sc["PKG"],reg=sc["reg"],Tlo=m["Tlo"],Thi=m["Thi"],new=m.get("src")=="A:audit"))
for i in VAP2:
    m=MAT[i]; sc=SCR[i]
    if i not in C.TWOPH_H: continue
    for band,bn in ((0,"low"),(1,"mid"),(2,"high")):
        r=L.twophase(i,band); cf=dict(g_side=6.0,Rif=RIF*0.34,Rtop=mm(r["top"]["R"]),cav_every=1,Rcav=mm(r["cavity"]["R"]))
        w_th=W(cf); cap=vcap(i); cf2,w2=capped(cf,cap)
        if cap<300: w2=0.0
        FLU.append(dict(id=i,name=m["name"],mode="2ph-"+bn,W=round(w2,1),W_thermal=round(w_th,1),vapour_cap=round(cap,0),capped=w2<w_th-1,valid=w2>0,Rcav=round(r["cavity"]["R"],1),Psat45_MPa=VAP2[i][2],safety=m["safety"],diel=m["diel"],INT=sc["INT"],PKG=sc["PKG"],reg=sc["reg"],pump_W=0.3,new=m.get("src")=="A:audit"))
OUT["fluids"]=FLU
def best(mode,flt,n=8): return sorted([f for f in FLU if f["mode"].startswith(mode) and flt(f)],key=lambda f:-f["W"])[:n]
safe=lambda f:f["safety"]<=2 and f["INT"]!="excl"
OUT["fl_1ph_best_safe"]=best("1ph",safe)
OUT["fl_1ph_best_diel"]=best("1ph",lambda f:safe(f) and f["diel"]=="Y")
OUT["fl_2ph_mid_best_safe"]=best("2ph-mid",safe,14)
OUT["fl_2ph_mid_best_all"]=best("2ph-mid",lambda f:True,14)
OUT["fl_2ph_mid_nonflam_A1"]=best("2ph-mid",lambda f:f["id"] in("r1233","r1224","r1336","r245fa","r134a","r410a","hfe","hfe7000"),10)
OUT["water_note"]="water boiling (cap %.0f W) is invalid in 150 um cavities (vapour too thin); CO2 has no liquid above 31 C"%vcap("water")
# pressure check: bending stress of a 50 um die over a 110 um cell span (A): sigma = 0.31*P*(a/t)^2
OUT["pressure_stress_MPa"]={k:round(0.31*VAP2[k][2]*(110/50)**2,2) for k in VAP2}
OUT["si_flexural_strength_MPa"]=(100,300)
# ======================================================= E. stores (45 to 85 C window, per cm3)
STO=[]
for i,m in MAT.items:
    if "Tm" not in m or "Lh" not in m: continue
    if not (48<=m["Tm"]<=82): continue
    E=m["rho"]*(m["cp"]*(m["Tm"]-45)+m["Lh"]+m["cp"]*(85-m["Tm"]))
    STO.append(dict(id=i,name=m["name"],E_Jcm3=round(E,0),Tm=m["Tm"],k=m["k"],INT=SCR[i]["INT"],PKG=SCR[i]["PKG"],EXT=SCR[i]["EXT"],cost=m["cost"],new=m.get("src")=="A:audit",safety=m["safety"]))
OUT["stores"]=sorted(STO,key=lambda s:-s["E_Jcm3"])
# ======================================================= F. covers and fills (1 m2, 50 mm, 50 K, in air)
CV=[]
t=C.COVER_REF["thick_mm"]*1e-3; dT=C.COVER_REF["dT"]
for i,m in MAT.items:
    if m["form"] not in("foam","powder") and i not in("cork","balsa","felt","cottonfab","paper"): continue
    if m["k"]>0.2 or m["form"]=="liquid": continue
    sc=SCR[i]
    CV.append(dict(id=i,name=m["name"],k=m["k"],q_W_m2=round(m["k"]*dT/t,1),mass_kg_m2=round(m["rho"]*1000*t,2),cost_usd_m2=round(m["cost"]*m["rho"]*1000*t,2),Thi=m["Thi"],EXT=sc["EXT"],INT=sc["INT"],new=m.get("src")=="A:audit",reasons=sc["reasons"]["EXT"]))
OUT["covers"]=sorted(CV,key=lambda c:c["k"])
OUT["old_cover_best"]=OLD["cover"][:3]
save("media_rerun",OUT)
print(OUT["n_formulations"],OUT["n_paste_rows"]); print(OUT["tim_floor_note"])
print("paste best new",OUT["paste_best_new_only"][:3]); print("old best",OUT["paste_best_old_registry"][:2])
for k in ("fl_1ph_best_safe","fl_2ph_mid_best_safe","fl_2ph_mid_best_all","fl_2ph_mid_nonflam_A1"): print(k,[(f["id"],f["W"]) for f in OUT[k]])
