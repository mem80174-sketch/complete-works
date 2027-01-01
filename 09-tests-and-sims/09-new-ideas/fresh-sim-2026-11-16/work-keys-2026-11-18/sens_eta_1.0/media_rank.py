# -*- coding: utf-8 -*-
"""PHASE B1b: per-slot ranking with the documented weights (c_media.WEIGHTS) + Monte-Carlo weight noise (seed 77, 1000 draws). Writes results/media_rank.json"""
import json, math
import c_media as C, media_lib as L
MAT=C.MATS; R=json.load(open("results/media.json")); OUT={}
TREQ=(-40,110)
def mk(name,perf,a,cost_score=None,mat="today",extra=None):
    d=L.dims_for(dict(a,cost=1.0),perf,TREQ)
    if cost_score is not None: d["cost"]=cost_score
    d.update(name=name,maturity=mat); d.update(extra or {}); return d
def ctxw(w,ctx):
    w=dict(w)
    if ctx=="ground": w["space"]=0.0
    else: w["space"]=w["space"]*3
    t=sum(w.values()); return {k:v/t for k,v in w.items()}
def rank(slot,items,topn=10,Treq=None):
    for ctx in ("ground","space"):
        wts=ctxw(C.WEIGHTS[slot],ctx); base,top1,mrank=L.mc_rank(items,wts)
        rows=[]
        for r,i in enumerate(base[:topn]):
            it=items[i]; rows.append(dict(rank=r+1,name=it["name"],score=round(sum(wts[d]*it[d] for d in wts),3),top1_freq=round(top1[i],3),mean_rank=round(mrank[i],1),maturity=it["maturity"],**{k:it[k] for k in it if k.startswith("v_")}))
        bm={}
        for m in ("today","near","ceiling"):
            ok=[i for i in base if {"today":1,"near":2,"ceiling":3}[items[i]["maturity"]]<={"today":1,"near":2,"ceiling":3}[m]]
            bm[m]=items[ok[0]]["name"] if ok else None
        OUT[slot+"|"+ctx]=dict(n=len(items),top=rows,best_by_maturity=bm,weights={k:round(v,3) for k,v in wts.items()})
    return None
# TOP-TIM: best-per-pair from sweep + pure
pairs={}
for t in R["tim_pairs_top"]: pass
import media_lib as L2
F=L.formulations(); T=L.tim_rows(F)
CAL=R["tim_calibration"]["offset_mm2KW"]
best={}
for t in T:
    key=(t["matrix"],t["filler"])
    if key not in best or t["R"]<best[key]["R"]: best[key]=t
items=[]
for (mx,fl),t in best.items():
    a=L.comp_attr([mx,fl]); Rc=t["R"]+CAL
    items.append(mk(f"{mx}+{fl} {t['shape']} d{t['d_um']}um phi{t['phi']}",1-L.norm_log(Rc,2,30),a,1-L.norm_log(max(t["cost"],0.01),0.01,20000),L.maturity(mx,fl),dict(v_R=round(Rc,2),v_k=round(t["k"],1))))
for p in R["tim_best_permanent"]+[dict(matrix="pgs",filler="-",Rcal=0,mat="today")]:
    pass
PUR=[("[REDACTED media A]",15,None,"today"),("gaslid",15,None,"near"),("bialloy",50,0.7,"near"),("pgs",25,3.0,"today")]
for i,b,rc,mt in PUR:
    k=15.0 if i=="pgs" else MAT[i]["k"]; Rc=L.r_tim(k,b,rc)+CAL; a=L.comp_attr([i])
    items.append(mk(f"{i} (pure)",1-L.norm_log(Rc,2,30),a,1-L.norm_log(max(MAT[i]["cost"],0.01),0.01,20000),mt,dict(v_R=round(Rc,2))))
rank("TOP-TIM",items,12)
# SIDE-WRAP
items=[]
for w in R["wraps"]:
    i=w["mat"]; a=L.comp_attr([i]) if i in MAT else L.comp_attr(["cu"])
    items.append(mk(f"{i} {w['t_um']} um",w["g"]/6.0,a,1-L.norm_log(max(w["cost_usd_per_tower"],1e-4),1e-4,10),w["maturity"],dict(v_g=w["g"])))
rank("SIDE-WRAP",items,10)
# BOND-FILL (hybrid)
items=[]
for b in R["bond_hybrid"]:
    a=dict(Tlo=-200,Thi=400,supply="allies",safety=1,vac=2)
    items.append(mk(f"{b['fill']} + Cu pillars {b['signal_area_lost_pct']:.0f}%",(1-b["f"])/0.7,a,0.5,b["maturity"],dict(v_f=b["f"])))
rank("BOND-FILL",items,8)
# CAVITY (all fluids, rank any and dielectric-only)
VCAP=json.load(open("results/media_stack.json"))["vapour_cap"]; CAP_MIN=1123.0     # F8: two-phase rows need a vapour-flow tower cap of at least the best water one-phase class (MB 1,123 W)
INVALID=[]
def cap_ok(f):
    if f["kind"]!="2ph": return True
    key=f["name"].split()[0]; cap=VCAP.get(key,{}).get("tower_cap_W_every_die")
    ok=cap is not None and cap>=CAP_MIN
    if not ok and f["name"] not in INVALID: INVALID.append(f["name"])
    return ok
def cav_items(diel_only):
    items=[]
    for f in R["fluids"]:
        if not cap_ok(f): continue
        if diel_only and f["diel"]!="Y": continue
        if f["Rcav"] is None: continue
        a=dict(Tlo=f["Tlo"],Thi=f["Thi"],supply=f["supply"],safety=f["safety"],vac=f["vac"])
        items.append(mk(f["name"],1-L.norm_log(f["Rcav"],10,1500),a,1-L.norm_log(max(f["cost"],0.01),0.01,20000),f["mat"],dict(v_Rcav=f["Rcav"],v_Rtop=f["Rtop"])))
    return items
TREQ=(15,90)
rank("CAVITY",cav_items(False),12)
for c in ("ground","space"): OUT["CAVITYany|"+c]=OUT.pop("CAVITY|"+c)
rank("CAVITY",cav_items(True),12)
for c in ("ground","space"): OUT["CAVITYdiel|"+c]=OUT.pop("CAVITY|"+c)
# LOOP
TREQ=(5,60)
items=[]
for x in R["loop"]:
    a=dict(Tlo=x["Tlo"],Thi=x["Thi"],supply=x["supply"],safety=x["safety"],vac=0)
    items.append(mk(x["id"],L.norm_log(x["Mo"],0.05,10),a,1-L.norm_log(max(x["cost"],0.01),0.01,20000),"today",dict(v_Mo=x["Mo"])))
rank("LOOP",items,8)
# STORE (in-package window)
TREQ=(45,85)
items=[]; PN=5.0
seen=set()
for s in R["store"]:
    if s["win"]!="inpkg": continue
    m=MAT[s["id"]]; E=s["E"]*min(1.0,s["P_Wcm3"]/PN)
    a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=s["safety"],vac=m["vac"])
    mt="today" if s["kind"]=="pure" or "graphite flake" in s["kind"] or "al foam" in s["kind"] or "cu foam" in s["kind"] else "near"
    items.append(mk(f"{s['id']} {s['kind']}",L.norm_log(E,10,600),a,1-L.norm_log(max(s["cost"],0.01),0.01,20000),mt,dict(v_E=s["E"],v_k=s["k"],v_P=s["P_Wcm3"])))
rank("STORE",items,12)
# HEATER (release T 40-100)
TREQ=(40,100)
items=[]
for h in R["heater"]:
    if not (40<=h["T_release"]<=100) and h["id"]!="zeolite": continue
    m=MAT[h["id"]]; a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=h["safety"],vac=m["vac"])
    items.append(mk(h["id"],L.norm_log(h["Whkg"],20,300),a,1-L.norm_log(max(h["cost"],0.01),0.01,20000),"today" if h["id"] not in("zeolite","silicagel") else "near",dict(v_Whkg=h["Whkg"],v_WhL=h["WhL"])))
rank("HEATER",items,8)
# MOVE by temperature band (a fluid can only be compared with others that work at the same temperature)
TREQ=(-10,100)
for band,Tsel in (("cold -10 C",-10),("warm 40 C",40),("hot 100 C",100)):
    items=[]
    for x in R["merit"]:
        if x["T"]!=Tsel: continue
        m=MAT[x["fluid"]]; a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=m["safety"],vac=0)
        items.append(mk(f"{x['fluid']} at {x['T']} C",L.norm_log(x["N_l"],0.3,500),a,1-L.norm_log(max(m["cost"],0.01),0.01,20000),"today",dict(v_N=x["N_l"])))
    rank("MOVE",items,8)
    for c in ("ground","space"): OUT["MOVE "+band+"|"+c]=OUT.pop("MOVE|"+c)
# COVER air / vacuum
TREQ=(-40,60)
for kind in ("air","vac"):
    items=[]
    for c in R["cover"]:
        q=c["q_air_W_m2"] if kind=="air" else c["q_vac_W_m2"]
        if q is None: continue
        if kind=="air" and c["id"] in ("xe","he","air","wood","glass","cement","geopoly","basalt","regolith","sand"): continue
        if kind=="vac" and c["vac"]==0: continue
        m=MAT[c["id"]]; a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=m["safety"],vac=m["vac"])
        items.append(mk(c["id"],1-L.norm_log(q,0.3,200),a,1-L.norm_log(max(c["cost_usd_m2"],0.01),0.01,500),"today",dict(v_q=q,v_kg=c["mass_kg_m2"])))
    rank("COVER",items,8)
    for c in ("ground","space"): OUT["COVER_"+kind+"|"+c]=OUT.pop("COVER|"+c)
# SURFACE at 65 C
TREQ=(-60,120)
items=[]
for s in R["surface"]:
    if s["T"]!=65 or not s["area_m2_per_100kW"]: continue
    m=MAT[s["id"]]; a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=m["safety"],vac=m["vac"])
    items.append(mk(s["id"],L.norm_log(s["q_net"],50,1500),a,1-L.norm_log(max(m["cost"],0.01),0.01,20000),"today",dict(v_q=s["q_net"],v_area=s["area_m2_per_100kW"])))
rank("SURFACE",items,6)
# SHELL insulation
TREQ=(-40,40)
items=[]
for x in R["shell_insul"]:
    m=MAT[x["id"]]; a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=m["safety"],vac=m["vac"])
    items.append(mk(x["id"],1-L.norm_log(x["leak_kW_200mm"],5,50),a,1-L.norm_log(max(m["cost"]*m["rho"],0.01),0.01,100),"today",dict(v_leak=x["leak_kW_200mm"],v_t=x["thick_mm_for_draft_leak"])))
rank("SHELL",items,8)
json.dump(OUT,open("results/media_rank.json","w"),indent=1)
for k,v in OUT.items():
    print(k,v["n"],[ (r["name"][:34],r["top1_freq"]) for r in v["top"][:3]],v["best_by_maturity"])
OUT['CAVITY_invalid_two_phase']=sorted(set(INVALID)); json.dump(OUT,open('results/media_rank.json','w'),indent=1); print('invalid 2ph:',OUT['CAVITY_invalid_two_phase'])
