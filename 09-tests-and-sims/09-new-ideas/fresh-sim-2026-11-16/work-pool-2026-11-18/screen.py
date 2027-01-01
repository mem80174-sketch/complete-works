# -*- coding: utf-8 -*-
"""Material screen (the 6:52 AM words: anything common or safe on earth, organic or not, that will not mess up the parts or claims). Three use classes:
INT = inside the tower, cavity, bond or optical path (strictest), PKG = package level (top paste, side wrap, base, rotor sets), EXT = covers, fills, stores, shells, racks, hulls.
Verdict ok / cond (conditional, with the condition) / excl (excluded, with the reason codes)."""
from common import *
import mats_extra as XM
XM.add_all
FL=("hfe","fc72","r1233","r1234yf","r1234ze","r1336","r1224","r245fa","hfe7000","pfpe","viton","ptfe","r134a","r410a","r32","r22")
CL_PFAS={"hfe","fc72","r1233","r1234yf","r1234ze","r1336","r1224","r245fa","hfe7000","pfpe","viton","ptfe","parylene"}
BASE_OV={ # outg, corr, hyg, cond, bio  for the base 125 (A: handbook class; silicone family flagged for siloxane)
"silicone":("H",0,0,0,0),"siloil":("H",0,0,0,0),"epoxy":("M",0,1,0,0),"mineraloil":("M",0,0,0,0),"pao":("M",0,0,0,0),"soyester":("M",0,0,0,1),
"beeswax":("M",0,0,0,1),"soywax":("M",0,0,0,1),"tallow":("M",0,0,0,1),"coconut":("M",0,0,0,1),"stearic":("L",0,0,0,0),"lauric":("L",0,0,0,0),"paraffin":("L",0,0,0,0),"eicosane":("L",0,0,0,0),
"peg":("M",0,2,0,0),"[REDACTED media B]":("M",0,1,0,1),"xylitol":("M",0,2,0,1),"mannitol":("M",0,1,0,1),"hydrogel":("M",0,2,0,1),"water":("L",1,0,0,0),"egw":("L",1,1,0,0),"pgw":("L",1,1,0,0),"glycw":("L",1,2,0,0),"ethw":("L",1,1,0,0),
"kformate":("L",1,2,1,0),"cacl2br":("L",2,2,1,0),"seawater":("L",2,2,1,0),"[REDACTED media A]":("L",1,0,1,0),"gaslid":("L",1,0,1,0),"nak":("L",2,0,1,0),"ammonia":("L",2,1,0,0),
"cellulose":("M",0,2,0,1),"sawdust":("M",0,2,0,1),"wood":("M",0,1,0,1),"hemp":("M",0,2,0,1),"cork":("M",0,1,0,1),"cnf":("M",0,2,0,1),"wool":("M",0,2,0,1),"down":("M",0,2,0,1),"leather":("M",0,2,0,1),"chitin":("L",0,1,0,1),
"biochar":("L",0,1,1,0),"graphite":("L",0,0,1,0),"gnp":("L",0,0,1,0),"cnt":("L",0,0,1,0),"carbonblack":("L",0,0,1,0),"pgs":("L",0,0,1,0),"pitchfibre":("L",0,0,1,0),"graphfoam":("L",0,0,1,0),
"cacl2h":("L",1,2,0,0),"glauber":("L",1,2,0,0),"naac":("L",1,1,0,0),"mgcl2h":("L",2,2,0,0),"mgno3h":("L",1,2,0,0),"solarsalt":("L",1,1,0,0),"nacl":("L",1,1,0,0),"zeolite":("L",0,2,0,0),"silicagel":("L",0,2,0,0),
"pir":("M",0,0,0,0),"xps":("M",0,0,0,0),"mli":("M",0,0,0,0),"pcmcapsule":("M",0,0,0,0),"mud":("L",1,2,0,0),"ironpow":("L",1,0,1,0),"kaolin":("L",0,1,0,0),"cement":("L",1,1,0,0),"geopoly":("L",1,1,0,0),
"whitepaint":("M",0,0,0,0),"blackpaint":("M",0,0,0,0),"h2":("L",0,0,0,0),
}
def prof(m):
    if "outg" in m: return dict(outg=m["outg"],corr=m["corr"],hyg=m["hyg"],cond=m["cond"],bio=m["bio"],reg=m.get("reg",""))
    o=BASE_OV.get(m["id"])
    if o: return dict(outg=o[0],corr=o[1],hyg=o[2],cond=o[3],bio=o[4],reg="PFAS" if m["id"] in CL_PFAS else "")
    cond=1 if ("MET" in m["cats"] and m["form"]!="liquid") or m["id"] in("cu","ag","al","steel") else 0
    return dict(outg="L",corr=0,hyg=0,cond=cond,bio=0,reg="PFAS" if m["id"] in CL_PFAS else "")
ORDER={"ok":0,"cond":1,"excl":2}
def screen(m):
    p=prof(m); v={}; why={"INT":[],"PKG":[],"EXT":[]}
    def put(cls,lvl,txt):
        if ORDER[lvl]>ORDER[v.get(cls,"ok")]: v[cls]=lvl
        why[cls].append((lvl,txt))
    form=m["form"]; fluidy=form in("liquid","paste","powder","gel","phase-change")
    for cls in ("INT","PKG","EXT"): v[cls]="ok"
    if m["safety"]>=4:
        for c in ("INT","PKG","EXT"): put(c,"excl","hazard (toxic, flammable or caustic) %d"%m["safety"])
    if p["reg"] and ("PFAS" not in p["reg"] or True):
        lvl="cond" if any(t in p["reg"] for t in ("PFAS","phase-down","GWP 858","GWP 2,088","GWP 1,430","maker exit")) else "excl"
        for c in ("INT","PKG","EXT"): put(c,lvl,"regulatory: "+p["reg"]+(" (counsel; claims 65/67 G14)" if "PFAS" in p["reg"] else ""))
    if p["corr"]>=2:
        put("INT","excl","corrodes Cu, Al, Si or solder (acid, alkali, chloride, sulphur, amine)"); put("PKG","excl","corrodes metals"); put("EXT","cond","corrosive: keep away from metals, sealed")
    elif p["corr"]==1:
        put("INT","cond","mild corrosion or ion source: passivate and seal"); put("PKG","cond","mild corrosion: seal")
    if p["outg"]=="H":
        put("INT","excl","outgassing deposits on optics"); put("PKG","cond","outgassing: bake or seal off from optics")
    elif p["outg"]=="M": put("INT","cond","outgassing: bake out and seal")
    if p["hyg"]==2:
        put("INT","excl","takes up water (moisture damage)"); put("PKG","cond","takes up water: sealed dry only")
    elif p["hyg"]==1: put("INT","cond","some water uptake: seal")
    if p["cond"]:
        if fluidy or form in("foam",): put("INT","excl","electrical short risk (conducting loose or liquid material)"); put("PKG","cond","conducts: keep off pads, coat or isolate")
        else: put("INT","cond","conducts: only as isolated solid")
    elif m["diel"]=="N" and form in("liquid","gel","paste"): put("INT","cond","conducts when it leaks or carries ions: passivated sealed loop only"); put("PKG","cond","water-like: sealed only")
    if p["bio"]:
        put("INT","excl","rots or feeds mould over a 15-year life"); put("PKG","cond","rots: dry sealed only"); put("EXT","cond","rots: keep dry and sealed")
    if m["Thi"]<85: put("INT","excl","too cool: tower runs near 85 to 105 C"); put("PKG","excl","melts or breaks down below 85 C")
    elif m["Thi"]<105: put("INT","cond","limit under 105 C"); put("PKG","cond","limit under 105 C")
    if m["id"] in CL_PFAS and "PFAS" in p["reg"]: pass
    if form=="powder" and m["id"] not in("graphite","gnp"): put("INT","cond","loose dust near optics: bind in a paste or gel")
    return v,why,p
def run:
    rows=[]
    base_ids=[i for i in C.MATS if C.MATS[i].get("src")!="A:audit"]
    for i,m in C.MATS.items:
        v,why,p=screen(m)
        rows.append(dict(id=i,name=m["name"],cats=list(m["cats"]),form=m["form"],added=m.get("src")=="A:audit",INT=v["INT"],PKG=v["PKG"],EXT=v["EXT"],
           reasons={c:[t for l,t in why[c] if l!="ok"] for c in why},k=m["k"],Thi=m["Thi"],Tlo=m["Tlo"],safety=m["safety"],diel=m["diel"],cost=m["cost"],outg=p["outg"],corr=p["corr"],hyg=p["hyg"],cond=p["cond"],bio=p["bio"],reg=p["reg"]))
    return rows
if __name__=="__main__":
    rows=run
    from collections import Counter
    tot=len(rows); print("total",tot,"base",len(base:=[r for r in rows if not r['added']]),"added",len([r for r in rows if r['added']]))
    for c in ("INT","PKG","EXT"):
        print(c,Counter(r[c] for r in rows),"| added:",Counter(r[c] for r in rows if r["added"]))
    allex=[r for r in rows if all(r[c]=="excl" for c in ("INT","PKG","EXT"))]
    print("excluded everywhere",len(allex),[r["id"] for r in allex])
    save("screen",rows)
