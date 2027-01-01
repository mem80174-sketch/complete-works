# -*- coding: utf-8 -*-
from doc_common import *
def pick(slot):
    def bm(k):
        d=RK[k]["best_by_maturity"]; return d
    if slot=="COVER":
        a=RK["COVER_air|ground"]["top"][0]["name"]; v=RK["COVER_vac|space"]["top"][0]["name"]; return f"air: {a}; vacuum: {v}"
    if slot=="MOVE":
        return "cold: "+RK["MOVE cold -10 C|ground"]["top"][0]["name"]+"; warm: "+RK["MOVE warm 40 C|ground"]["top"][0]["name"]+"; hot: "+RK["MOVE hot 100 C|ground"]["top"][0]["name"]
    k={"CAVITY":"CAVITYany"}.get(slot,slot)+"|ground"
    if k not in RK: return "-"
    d=RK[k]["best_by_maturity"]
    s=f'today {d["today"]}; near {d["near"]}'
    if slot=="CAVITY": s+="; ceiling (heat-first) propane or ammonia boiling, hazard-reviewed"
    elif d["ceiling"]!=d["near"]: s+=f'; ceiling {d["ceiling"]}'
    return s
def tierrows:
    best={}
    for x in ST1:
        if x.get("feasible") and x.get("P"):
            k=(x["key"],x["cool"])
            if k not in best or x["P"]["TBs"]>best[k]["P"]["TBs"]: best[k]=x
    rows=[]
    order=["Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling","Gen-2.5 (A)","Gen-3 low (A)","Gen-3 mid (A)","Gen-3 high (A)","Gen-4 low (A)","Gen-4 high (A)"]
    for k in order:
        cl=[(c,v) for (kk,c),v in best.items if kk==k]
        if not cl: continue
        saved=[v for c,v in cl if c.startswith("C")][0]; bestc=max(cl,key=lambda t:t[1]["P"]["TBs"])
        # best that is safe: no toxic/flammable (not MC-a, MC-p)
        safe=max([t for t in cl if t[0] not in("MC-a","MC-p")],key=lambda t:t[1]["P"]["TBs"])
        rows.append((k,saved,bestc,safe))
    return rows
def build:
    o="# REDO OF ALL INVENTIONS — smallest part to full system, with the new media — "+TS+" — PRIVATE\n\n"
    o+=box([
     "Every invention of yours, from the smallest part up to the full system, redone with the best sizes, counts, shapes, materials and places, now using the heating and cooling media pass.",
     "The chip line (32 parts), the CPU package (9 pieces) and the original six (PPA-1 to 6) are all here. Nuclear stays in its own folder.",
     "What changed: a thicker graphite side wrap, water in tiny channels near term, ammonia or propane boiling as the ceiling (a hazard choice), and a heat-store and heater pack for cold starts and reverse mode.",
     "What did not change: your parts, your words, your claims. New tiers, gens and slots are choices for you."])
    o+="Basis marks: W your words, D your drafts, P your pick, A assumption. Anything marked CHOICE becomes yours only on your pick. Counsel decides inventorship.\n\n"
    o+="## 1. The ladder (level 0 smallest to level 7 largest)\n\n"+T(["Level","Meaning"],[[k,v] for k,v in SPC.LEVELS.items])
    o+="## 2. Media picks per slot (from the media pass, ground ranking)\n\n"
    o+=T(["Slot","Role","Best by maturity"],[[s,C.SLOTS[s]["what"],pick(s)] for s in C.SLOTS])
    o+="Space settings change the ranking (steel store, MLI or pumice cover, OSR surface): see the media doc and place table.\n\n"
    o+="## 3. Chip line, K01 to K32, smallest to largest\n\n"
    o+="Each row: the optimum from the space pass (counts, sizes, shapes, materials, positions; unchanged, reused), plus which media slots touch it. Sim names point to the saved sims; the new media sims are in the media doc.\n\n"
    rows=[]
    for k in SPC.COMP:
        kid,lv,name,codes,cnt,size,shape,mat,pos,sims,the=k
        sl=I.CHIP_SLOTS.get(kid,[])
        rows.append([kid,lv,name,codes,cnt,size,shape,mat,pos,", ".join(sl) or "none",the])
    o+=T(["ID","Lvl","Part","Codes","Counts tried (optimum in space pass)","Sizes","Shapes","Materials","Positions","Media slots","The words / basis"],rows)
    o+="### What the media pass changes in the chip line\n\n"
    o+="- **K14 heat parts in the tower:** side wrap 50 to 100 um graphite sheet (was 25 um): side conductance 2.0 to 4 to 6 W/K per tower (+31 percent tower heat today, class MA). Top layer liquid metal with SiC filler or a cheap silicone-MgO paste. Cavities: water single-phase near term, propane or ammonia boiling for the ceiling.\n"
    o+="- **K13 / K12 cavity and pillars:** 150 um cavity unchanged; water needs passivated walls. Dielectric option (R1233zd single-phase) costs about half the heat (525 W vs 1,123 W per tower).\n"
    o+="- **K22 / K27 stores:** sodium acetate in aluminium or graphite foam sized to the gating burst (choice MC5); copper block as the fast cheap store.\n"
    o+="- **K23-K25, K30, K32 covers:** PIR or aerogel on the ground; MLI or pumice in vacuum.\n"
    o+="- **K01-K10 optics and latches:** no media slot; the chip line optics is unchanged by this pass.\n\n"
    o+="## 4. CPU package, pieces 0 to 8\n\n"
    o+=T(["Level","Piece","Basis","Media slots","Media pick"],[[a,b,c,", ".join(d) or "none","; ".join(f"{s}: "+pick(s).split(";")[0] for s in d[:2]) if d else "-"] for a,b,c,d in I.CPU_PKG])
    o+="Package sizing (unchanged from saved work): towers 1/2/4 up to 48 per package, hollow core 20 or 30 percent (slot-fill 14.1 percent is choice R3), tile ladder, spare-lane area 5 percent C and P, 20 percent M (choice).\n\n"
    o+="## 5. The original six (PPA-1 to PPA-6)\n\n"
    for pid,p in I.PPAS.items:
        o+=f"### {pid}: {p['name']}\n\n"+T(["Level","Part","Draft basis","Media slots","Media pick"],[[a,b,c,", ".join(d) or "none","; ".join(f"{s}: "+pick(s).split(";")[0] for s in d[:2]) if d else "-"] for a,b,c,d in p["parts"]])
    o+="Specific media changes for the six (all options): PPA-2 thermosyphon keeps ammonia or CO2 (works in pipes; the micro-cavity limit does not apply); fibre-ice and foam-glass use the SHELL ranking (PIR or foam glass); PPA-4 loop is water at 40 to 45 C with sodium acetate or copper store for bursts; PPA-5 radiator uses an OSR surface at about 1,100 W/m2 (45 C loop); PPA-6 uses chilled-water and nitrogen media from the manufacturing list.\n\n"
    o+="## 6. Best builds per generation and level (package level, P line, TB/s)\n\n"
    o+="Method: the saved package model (reproduces the saved headline exactly), cooling class swapped for the media-derived class, best of the shapes tried, inlet 30 C. A tower count column shows the package towers that fit. Gen-2.5, Gen-3, Gen-4 are saved projections (A), not proven.\n\n"
    rows=[]
    for k,saved,bestc,safe in tierrows:
        sc=[c for (kk,c),v in {} .items]
        rows.append([k,saved["cool"],f1(saved["P"]["TBs"]),bestc[0],f1(bestc[1]["P"]["TBs"]),f"{100*(bestc[1]['P']['TBs']/saved['P']['TBs']-1):+.0f}%",safe[0],f1(safe[1]["P"]["TBs"]),f"{100*(safe[1]['P']['TBs']/saved['P']['TBs']-1):+.0f}%",bestc[1]["P"]["n"],f1(bestc[1]["P"]["pkg_kW"])])
    o+=T(["Set","Saved class","Saved P TB/s","Best class","Best P TB/s","vs saved","Best without toxic or flammable","Its P TB/s","vs saved","Towers","Package kW"],rows)
    o+="Reading: the saved classes C5, C6a, C6b and C7 are assumed cavity values, not built from a named fluid. This pass shows that no named safe medium reaches them: only ammonia (toxic) or propane (flammable) boiling in the cavities does (and R1233zd boiling stays below C5). So every 'ceiling' number needs a hazard-reviewed boiling fluid, or it stays a goal. Media raise absolute speed where the heat ceiling was the limit (Gen-2 ceiling, Gen-2.5, Gen-3). At Gen-4 the saved C7 class already sits above every media class (its cavity value is assumed, not built from a named fluid). TB/s per kW is nearly flat across classes: media buy density, not efficiency. Chart 13.\n\n"
    o+="Tier note (honest limit): T1 Edge, T2 Workstation and T3 Datacentre are not heat-limited in any class, so media change their cost and size, not their speed. The T4 Hyperscale-class package family was re-run in full for each class above. The saved 12-cell tier builds were not re-opened one by one.\n\n"
    o+="## 7. Climates, space, and lines C / M / P\n\n"
    o+="Every place keeps C (Commercial), M (Military, generic, held for counsel) and P (Private); the place table is in the full report (section 6). Moon, Mars, Venus (stated not a target), corrosion, dust, deep sea, radiation, shock and cold start are screened (full report section 7). Media per place are in the place packs.\n\n"
    o+="## 8. Added tiers, gens, levels, slots: CHOICES, not adopted\n\n"
    o+=T(["ID","Choice","Why (source)"],[
     ["N1","T2.5 'Rack node' slot between T2 Workstation and T3 Datacentre","largest step on the ladder is T2 to T3 (6.15x Gen-2, 6.0x Gen-1)"],
     ["N2","T0 micro slot below T1","from the space pass"],
     ["N3","Place packs (a medium set per place)","now filled with media: see place packs (choice MC11)"],
     ["N4","Ultra level above Best","from the space pass"],
     ["N5","Gen-3a/b/c and Gen-4a/b labels for the saved projections","Gen-3 low/mid/high and Gen-4 low/high were run here as (A)"],
     ["N6","Per-line endpoint area rule","from the space pass"],["N7","Tile ladder","from the space pass"],["N8","Slot-fill hollow core (14.1 percent)","from the space pass"],
     ["N9","Latch level","from the space pass"],["N10","Gate level","from the space pass"],["N11","Spare-lane level","from the space pass"],["N12","Package edge rule: mixed tower orientation along each die edge","leftover 13.6 percent to 4.6 percent, free"]]+[[c[0],c[1],"media pass choice"] for c in I.CHOICES_NEW])
    o+="## 9. Nuclear\n\n"+I.NUCLEAR+"\n"
    import re
    return re.sub(r"(\b\d{1,2}:\d{2} ?(?:AM|PM))\b(?! PT)",r"\1 PT",o)
if __name__=="__main__":
    open(FS/INV_DOC,"w").write(build); print("ok")
