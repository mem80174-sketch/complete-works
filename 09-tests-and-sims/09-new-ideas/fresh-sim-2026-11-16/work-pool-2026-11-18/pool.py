# -*- coding: utf-8 -*-
"""THE POOL (the 6:43 AM words: ' ... ').
P1 atoms (the words, parts, media, rotor sets, places, tiers) counted from the saved indexes. P2 join enumeration: every structure x medium-category x place (x tier) = a join; each join is
filtered by hard rules (temperature, vacuum, wet, conductive, outgassing), then marked TESTED if a saved sim or sweep covers that structure's media slot, else UNTESTED (a gap, not a result).
P3 slot-by-slot: old best (redo) vs new best (expanded registry), so every improvement or non-improvement is explicit. P4 tier ladder smallest to largest. Writes results/pool.json"""
from common import *
import mats_extra as XM, screen as S
XM.add_all; MAT=C.MATS
import json, collections, itertools, re
sys_path=os.path.join(H,"work-space-2026-11-18"); sys.path.insert(0,sys_path)
import c_inv as I, c_places as P
OUT={}
SCR={r["id"]:r for r in S.run}
MR=load("media_rerun"); NM=load("newmedia"); KG=load("keys_gears"); PR=load("places_rest")
OLD=json.load(open(os.path.join(H,"work-redo-2026-11-18/results/media.json")))
# ---------------------------------------------------------- P1 atoms
idx=json.load(open(os.path.join(H,"work-redo-2026-11-18/results/ideas_index.json")))
words=0
for f in ("project-WORDS-FROM-CHAT.txt","project-WORDS-FULLTEXT-CHECK.txt","project-WORDS-ORIGINAL6-ERA.txt"):
    p=os.path.join(H,f); words+=sum(len(l.split) for l in open(p,encoding="utf-8",errors="ignore")) if os.path.exists(p) else 0
logw=sum(len(l.split) for l in open("/workspace/legal/09-new-ideas/IDEA-PRISM-OPTICAL-STACK.md",encoding="utf-8"))
cats=collections.Counter(c for m in MAT.values for c in m["cats"])
STR=[("tower top path","TOP-TIM"),("tower side wrap","SIDE-WRAP"),("hybrid bond layer","BOND-FILL"),("cavity or hollow core","CAVITY"),("cooling loop","LOOP"),("moving coolant, pump, rotor set","MOVE"),
     ("heat store","STORE"),("heater pack","HEATER"),("cover, blanket or insulation","COVER"),("outer surface or radiator","SURFACE"),("shell or hull or pontoon","SHELL"),("fibre-ice module","SHELL"),
     ("flood gate or valve","MOVE"),("magnet and shielding parts","COVER"),("optical layer or prism face","TOP-TIM"),("freed fan volume","STORE")]
rotor_sets=list(KG["carry_matrix"]["sets"])
places=P.all_places; NP=len(places)
OUT["atoms"]=dict(his_dated_log_entries=idx["n"],mapped=idx["n"]-idx["n_unmapped"],unmapped=idx["n_unmapped"],words_in_chat_extracts=words,words_in_idea_log=logw,
  chip_components=len(I.CHIP),cpu_package_pieces=len(I.CPU_PKG),ppa_parts={k:len(v["parts"]) for k,v in I.PPAS.items},structures_for_media=len(STR),rotor_sets=len(rotor_sets),
  materials=len(MAT),material_categories=len(cats),places=NP,tiers=3,gens="Gen-1, 2, 2.5 (C/M/P)")
# ---------------------------------------------------------- P2 joins
TEMP={ "tower top path":(-40,125),"tower side wrap":(-40,125),"hybrid bond layer":(-40,125),"cavity or hollow core":(-40,100),"cooling loop":(-40,100),"moving coolant, pump, rotor set":(-40,100),"heat store":(-40,100),
       "heater pack":(-40,150),"cover, blanket or insulation":(-100,125),"outer surface or radiator":(-100,100),"shell or hull or pontoon":(-60,80),"fibre-ice module":(-60,10),"flood gate or valve":(-40,100),
       "magnet and shielding parts":(-40,100),"optical layer or prism face":(-40,125),"freed fan volume":(-40,100)}
CLASS={"tower top path":"INT","tower side wrap":"PKG","hybrid bond layer":"INT","cavity or hollow core":"INT","cooling loop":"PKG","moving coolant, pump, rotor set":"PKG","heat store":"PKG","heater pack":"PKG","cover, blanket or insulation":"EXT","outer surface or radiator":"EXT",
       "shell or hull or pontoon":"EXT","fibre-ice module":"EXT","flood gate or valve":"PKG","magnet and shielding parts":"PKG","optical layer or prism face":"INT","freed fan volume":"PKG"}
SLOT_TESTED={"TOP-TIM","SIDE-WRAP","BOND-FILL","CAVITY","LOOP","MOVE","STORE","COVER","SHELL","SURFACE","HEATER"}      # slots with saved sweeps or sims
def cat_ok(cat,cls,Tlo,Thi,place):
    ms=[m for m in MAT.values if cat in m["cats"]]; good=[m for m in ms if SCR[m["id"]][cls]!="excl" and m["Tlo"]<=Tlo+40 and m["Thi"]>=min(Thi,60)]
    if place["vac"] and cls=="INT": good=[m for m in good if m["vac"]>=1]
    return len(good),len(ms)
JOINS=collections.Counter; BYV=collections.Counter
for sname,slot in STR:
    Tlo,Thi=TEMP[sname]; cls=CLASS[sname]
    for m in MAT.values:
        v=SCR[m["id"]][cls]
        for pl in places:
            JOINS["generated"]+=1
            vac=pl.get("vac",False)
            if v=="excl": JOINS["blocked: material screen"]+=1; continue
            if m["Tlo"]>pl["Tmin"] and cls!="INT" and pl["Tmin"]<-40: JOINS["blocked: freezes or embrittles in the place"]+=1; continue
            if m["Thi"]<min(Thi,pl["Tmax"]): JOINS["blocked: melts or degrades in the place or slot"]+=1; continue
            if vac and cls=="INT" and m["vac"]<1: JOINS["blocked: not vacuum-safe"]+=1; continue
            JOINS["passes rules"]+=1; BYV[v]+=1
            JOINS["tested (a saved sweep or sim covers the slot)" if slot in SLOT_TESTED else "untested (gap)"]+=1
OUT["join_verdicts"]=dict(BYV)
OUT["joins"]=dict(JOINS); OUT["joins"]["x3_tiers_C_M_P"]=JOINS["generated"]*3
# ---------------------------------------------------------- P3 slot by slot: old best vs new best
def old_best(slot):
    return None
slots={}
# paste (TOP-TIM)
slots["TOP-TIM (paste or gel)"]=dict(old=OLD["tim_calibration"].get("best_R_mm2KW") if isinstance(OLD["tim_calibration"],dict) else None,new=MR["paste_best_all"][0]["R"],unit="mm2K/W",
   verdict="no change: the contact floor (about 3.2) is the limit; tungsten-filled liquid metal reaches 3.30 at one-sixtieth the cost",extra=dict(cheapest_equal=MR["paste_best_new_only"][0]))
# side wrap
slots["SIDE-WRAP"]=dict(old="pyrolytic graphite 100 um, g=6.0",new=f'{MR["wraps_top"][0]["name"]} g={MR["wraps_top"][0]["g"]}; best new-only {MR["wraps_new_best"][0]["name"]} g={MR["wraps_new_best"][0]["g"]}',verdict="no change: graphite sheet still wins; new metals reach about 14 percent of it",unit="W/K")
# fluids
def best_fl(mode,flt=lambda r:True):
    rows=[r for r in MR["fluids"] if r["mode"]==mode and flt(r) and r.get("valid",True)]; return max(rows,key=lambda r:r["W"]) if rows else None
safe2=best_fl("2ph-mid",lambda r:r["safety"]<=2 and r["INT"]!="excl")
am=best_fl("2ph-mid",lambda r:r["id"]=="ammonia"); pr=best_fl("2ph-mid",lambda r:r["id"]=="propane")
slots["LOOP / CAVITY: single-phase"]=dict(old="water 1,123 W per tower",new=f'{best_fl("1ph",lambda r:r["safety"]==1)["name"]} {best_fl("1ph",lambda r:r["safety"]==1)["W"]} W',verdict="no change: water stays best non-boiling; a dielectric (R245fa class, 538 W) costs half",unit="W/tower")
slots["LOOP / CAVITY: boiling (the 'safer than ammonia or propane' ask)"]=dict(old=f'ammonia {am["W"]} W (toxic), propane {pr["W"]} W (flammable)',new=f'{safe2["name"]} {safe2["W"]} W (A1 non-flammable, non-toxic; GWP and PFAS flags are for counsel)',
   verdict=f'a safe fluid exists: R134a-class gives {safe2["W"]/am["W"]*100:.0f} percent of ammonia and 100 percent of propane; R1234yf {best_fl("2ph-mid",lambda r:r["id"]=="r1234yf")["W"]} W is mildly flammable (A2L)',unit="W/tower")
slots["STORE"]=dict(old="sodium acetate 506 J/cm3",new=f'{max(MR["stores"],key=lambda r:r.get("E_Jcm3",0) or 0)["name"]} {max(MR["stores"],key=lambda r:r.get("E_Jcm3",0) or 0).get("E_Jcm3")} J/cm3 (store table)',verdict="no change in the best salt; paraffin, waxes and fats are the cheap new ones",unit="J/cm3")
cv=MR["covers"]; cvb=min([r for r in cv if r["EXT"]!="excl"],key=lambda r:r["q_W_m2"])
slots["COVER"]=dict(old=f'{MR["old_cover_best"][0]["name"]} {MR["old_cover_best"][0]["q_air_W_m2"]} W/m2 in air',new=f'{cvb["name"]} {cvb["q_W_m2"]} W/m2',verdict="no change: space foil layers (MLI) win in vacuum, aerogel in air; down, kapok and wool are cheap natural fills but burn",unit="W/m2")
slots["BOND-FILL"]=dict(old="saved hybrid-bond layer",new=f'{MR["bond_new_best"][0]["fill"]} f={MR["bond_new_best"][0]["f"]}',verdict="tiny: bond interface is a 7 percent lever at most (tornado)",unit="")
OUT["slots"]=slots
# ---------------------------------------------------------- new media: distinct representatives
reps=collections.OrderedDict
for x in sorted(NM["cands"],key=lambda c:-(c["best_score"])):
    if x["patent_screen"]!="possible": continue
    key=x["family"].split(" ")[0]
    reps.setdefault(key,[]).append(x)
OUT["newmedia_possible_by_family"]={k:dict(n=len(v),best=dict(id=v[0]["id"],name=v[0]["name"],scores=v[0]["scores"],known_art=v[0]["known_art"],joins=v[0]["joins"],flags=v[0]["flags"])) for k,v in reps.items}
OUT["newmedia_counts"]=dict(total=NM["n"],possible=sum(len(v) for v in reps.values),trade_secret=NM["n"]-sum(len(v) for v in reps.values))
# ---------------------------------------------------------- P4 tier ladder smallest to largest (chip line K01..K32 by level, CPU package, PPA parts) with the best medium in each slot
SLOTBEST={"TOP-TIM":"tungsten-filled liquid-metal paste (3.30) or the saved best (3.23): floor-limited","SIDE-WRAP":"pyrolytic graphite sheet (g 6.0), copper-tungsten as a cheap metal","BOND-FILL":"saved hybrid bond (7 percent lever)","CAVITY":"water (1,123 W) near-term; R134a-class boiling (3,161 W) ceiling",
 "LOOP":"water loop today; R134a-class boiling ceiling; ammonia (4,207) only with counsel hazard review","MOVE":"gear pump at 20 mm and up (meets 43 mL/s), magnetic coupling for sealed cases","STORE":"sodium acetate in foam (506 J/cm3); waxes for cheap","HEATER":"resistive pack, no new medium",
 "COVER":"aerogel (air), MLI foil (vacuum); down, kapok, wool only below fire exposure","SURFACE":"radiator face: aluminium or graphite; cuni 90/10 sheet where fouling matters","SHELL":"foam-glass cell, fibre-ice, geopolymer (no change)"}
ladder=[]
for k in I.CHIP:
    cid,level,name=k[0],k[1],k[2]; slotsk=I.CHIP_SLOTS.get(cid,[])
    ladder.append(dict(tier=level,kind="chip",id=cid,name=name,slots=slotsk,best={s:SLOTBEST.get(s,"-") for s in slotsk}))
for level,piece,src,slotsk in I.CPU_PKG: ladder.append(dict(tier=level+100,kind="cpu package",id=f"CPU{level}",name=piece[:90],slots=slotsk,best={s:SLOTBEST.get(s,"-") for s in slotsk}))
OUT["ladder_n"]=len(ladder); OUT["ladder"]=ladder
save("pool",OUT)
print(json.dumps(OUT["atoms"])); print(OUT["joins"]); print(OUT["newmedia_counts"]); 
for k,v in slots.items: print(k,"|",v["old"],"|",v["new"],"|",v["verdict"])
