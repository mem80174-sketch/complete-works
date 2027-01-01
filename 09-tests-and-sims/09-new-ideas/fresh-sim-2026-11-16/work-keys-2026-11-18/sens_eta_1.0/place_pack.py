# -*- coding: utf-8 -*-
"""PHASE B4: media pack per place (18 places) = best media per slot after place filters. Choices MC11/MC12 (optional-found, stay choices). Writes results/place_pack.json"""
import json, math
import c_media as C, c_places as P, media_lib as L
MAT=C.MATS; R=json.load(open("results/media.json")); VCAP=json.load(open("results/media_stack.json"))["vapour_cap"]; places=P.all_places; OUT={}
HYGRO={"cellulose","down","wool","hemp","sawdust","wood","leather","cacl2h","mgcl2h","mgo","cnf","hydrogel","kformate","cacl2br","chitin"}
def wt(slot,exposed_space):
    w=dict(C.WEIGHTS[slot])
    if not exposed_space: w["space"]=0.0
    t=sum(w.values); return {k:v/t for k,v in w.items}
def pick(items,w,n=3):
    sc=[(sum(w[d]*it[d] for d in w),it) for it in items]; sc.sort(key=lambda x:-x[0]); return [dict(name=i["name"],score=round(s,3),**{k:i[k] for k in i if k.startswith("v_")}) for s,i in sc[:n]]
def mk(name,perf,a,cs,Treq,extra=None):
    d=L.dims_for(dict(a,cost=1.0),perf,Treq); d["cost"]=cs; d["name"]=name; d.update(extra or {}); return d
for pl in places:
    Tmin,Tmax=pl["Tmin"],pl["Tmax"]; vac=pl["vac"]; space=vac
    Thold=Tmin if (not vac and pl["id"] not in ("P03",)) else max(Tmin,-20)     # sealed enclosures in space, Moon and Mars are held at -20 C or above by insulation and heater (X04 night-hold screen)
    pack={"id":pl["id"],"name":pl["name"],"the":pl["the"],"env":{k:pl[k] for k in("Tmin","Tmax","p","hum","salt","dust","vac","rad","g")},"flags":[]}
    # LOOP fluid (survive unpowered at Tmin unless drained)
    items=[]
    for x in R["loop"]:
        if x["id"]=="seawater" and pl["salt"]<2: continue
        m=MAT[x["id"]]
        need_freeze=Thold>=m["Tlo"]
        a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=m["safety"],vac=0)
        it=mk(x["id"],L.norm_log(x["Mo"],0.05,10),a,1-L.norm_log(max(x["cost"],0.01),0.01,20000),(min(Thold,5),60),dict(v_Mo=x["Mo"],ok=need_freeze))
        if need_freeze: items.append(it)
    pack["loop"]=pick(items,wt("LOOP",False)) if items else ["none stays liquid unpowered at this temperature: use drain-back, heat-on-demand, or a two-phase or ammonia sealed loop"]
    # CAVITY (sealed in the tower): all fluids that stay liquid or two-phase usable at Tmin (sealed, can be heated before start)
    items=[]
    for f in R["fluids"]:
        if f["Rcav"] is None or "mid" not in f["name"] and f["kind"]=="2ph": continue
        if f["kind"] in("nano",): continue
        if f["kind"]=="2ph" and (VCAP.get(f["name"].split[0],{}).get("tower_cap_W_every_die") or 0)<1123.0: continue      # F8: vapour-flow cap
        ok=f["Tlo"]<=Thold if Thold<0 else True
        if not ok: continue
        a=dict(Tlo=f["Tlo"],Thi=f["Thi"],supply=f["supply"],safety=f["safety"],vac=0)
        items.append(mk(f["name"],1-L.norm_log(f["Rcav"],10,1500),a,1-L.norm_log(max(f["cost"],0.01),0.01,20000),(max(Thold,-60),90),dict(v_Rcav=f["Rcav"],mat=f["mat"],diel=f["diel"])))
    w=wt("CAVITY",False)
    pack["cavity_any"]=pick(items,w,3); pack["cavity_dielectric"]=pick([i for i in items if i["diel"]=="Y"],w,3); pack["cavity_near"]=pick([i for i in items if i["mat"] in ("today","near")],w,2); pack["cavity_near_dielectric"]=pick([i for i in items if i["mat"] in ("today","near") and i["diel"]=="Y"],w,2)
    # STORE
    items=[]
    for s in R["store"]:
        if s["win"]!="inpkg": continue
        m=MAT[s["id"]]; E=s["E"]*min(1.0,s["P_Wcm3"]/5.0)
        a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=s["safety"],vac=m["vac"])
        if m["Tlo"]>Tmin and s["kind"]=="pure" and "Tm" in m and m["Tlo"]>0 and Tmin<m["Tlo"]-5: pass
        items.append(mk(f"{s['id']} {s['kind']}",L.norm_log(E,10,600),a,1-L.norm_log(max(s["cost"],0.01),0.01,20000),(45,85),dict(v_E=s["E"])))
    pack["store"]=pick(items,wt("STORE",False),2)
    # HEATER if cold
    if Tmin<=0:
        items=[]
        for h in R["heater"]:
            if not (40<=h["T_release"]<=100): continue
            m=MAT[h["id"]]
            if m["Tlo"]>Tmin and h["id"] not in("naac",) and "Tm" in m and m["Tm"]>0 and m["Tlo"]>Tmin: continue
            a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=h["safety"],vac=m["vac"])
            items.append(mk(h["id"],L.norm_log(h["Whkg"],20,300),a,1-L.norm_log(max(h["cost"],0.01),0.01,20000),(Tmin,100),dict(v_Whkg=h["Whkg"])))
        pack["heater"]=pick(items,wt("HEATER",False),2)
    else: pack["heater"]=["not needed (Tmin above freezing)"]
    # COVER
    items=[]
    for c in R["cover"]:
        q=c["q_vac_W_m2"] if vac else c["q_air_W_m2"]
        if q is None: continue
        if not vac and c["id"] in("xe","he","air","wood","glass","cement","geopoly","basalt","regolith","sand","mli"): continue
        if vac and c["vac"]==0: continue
        if pl["hum"]==2 and c["id"] in HYGRO: continue
        if pl["rad"]>=3 and MAT[c["id"]]["cats"] and any(k in MAT[c["id"]]["cats"] for k in ("ORG-P","ORG-A")): continue
        m=MAT[c["id"]]; a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=m["safety"],vac=m["vac"])
        items.append(mk(c["id"],1-L.norm_log(q,0.3,200),a,1-L.norm_log(max(c["cost_usd_m2"],0.01),0.01,500),(Tmin,min(Tmax,150)),dict(v_q=q,v_kg=c["mass_kg_m2"])))
    pack["cover"]=pick(items,wt("COVER",bool(vac)),3)
    # SURFACE (radiator) for vacuum or thin-air places
    if vac or pl["id"] in("P03",):
        items=[]
        for s in R["surface"]:
            if s["T"]!=65 or not s["area_m2_per_100kW"]: continue
            m=MAT[s["id"]]; a=dict(Tlo=m["Tlo"],Thi=m["Thi"],supply=m["supply"],safety=m["safety"],vac=m["vac"])
            alpha=s["alpha"]
            if pl["dust"]==2: alpha=0.3*alpha+0.7*0.45     # 70 percent dust cover at alpha 0.45 (A)
            q=2*m["eps"]*5.670374419e-8*(65+273.15)**4-150.0*(alpha/0.15)
            if q<=10: continue
            items.append(mk(s["id"],L.norm_log(q,50,1500),a,1-L.norm_log(max(m["cost"],0.01),0.01,20000),(-60,120),dict(v_q=round(q,0))))
        pack["surface"]=pick(items,wt("SURFACE",True),2)
    # flags
    if vac: pack["flags"].append("no convection: radiator and sealed liquid loops only; exposed organics outgas")
    if pl["dust"]==2: pack["flags"].append("dust fouls radiators and seals: sealed case, wipe or shield, dust-tolerant radiator")
    if pl["hum"]==2: pack["flags"].append("condensing humidity: sealed dry case, no hygroscopic covers")
    if pl["salt"]>=1: pack["flags"].append("salt: corrosion category C4 to CX, sealed case and coatings")
    if pl["rad"]>=2: pack["flags"].append("radiation: single-event upsets matter, polymer media tolerance checked")
    if pl["p"]>0 and pl["p"]<1: pack["flags"].append("thin gas: weak convection, gravity loops weakened by low g")
    if pl["g"]<5 and pl["g"]>0: pack["flags"].append("low gravity: no gravity-driven loops (use wick or pump)")
    if pl["p"]>=300: pack["flags"].append("high external pressure: oil-filled pressure-compensated case or thick vessel; foam glass crushes")
    if pl["p"]>=9000: pack["flags"].append("NOT A TARGET: 737 K surface, 92 bar")
    OUT[pl["id"]]=pack
json.dump(OUT,open("results/place_pack.json","w"),indent=1)
for k,v in OUT.items: print(k,v["name"][:40],"| loop",(v["loop"][0]["name"] if isinstance(v["loop"][0],dict) else "none"),"| cav",v["cavity_any"][0]["name"],"|",v["cavity_dielectric"][0]["name"] if v["cavity_dielectric"] else "-","| store",v["store"][0]["name"][:20],"| cover",v["cover"][0]["name"] if v["cover"] else "-")
