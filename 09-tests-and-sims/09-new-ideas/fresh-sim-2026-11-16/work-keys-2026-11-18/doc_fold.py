# -*- coding: utf-8 -*-
"""Pass 3 fold-in: appends marked sections to REDO-ALL-INVENTIONS and HEATING-COOLING-MEDIA, adds questions 35-46, writes the new MORNING-SUMMARY and the final report."""
import sys, json, re, subprocess
from pathlib import Path
WK=Path(__file__).resolve.parent; FS=WK.parent; WR=FS/"work-redo-2026-11-18"
sys.path.insert(0,str(WK)); sys.path.insert(0,str(WR))
import c_keys as K
from doc_keys import T, box, TS, O, CK, PD, SENS, BASE, W146
B1="<!-- PASS3-BEGIN (keys, locks, clocks; added "; E1="<!-- PASS3-END -->"
def put(path,body,before=None):
    s=Path(path).read_text
    s=re.sub(r"\n?<!-- PASS3-BEGIN.*?<!-- PASS3-END -->\n?","\n",s,flags=re.S)
    blk=f"\n{B1}{TS}) -->\n{body}\n{E1}\n"
    if before and before in s:
        i=s.rindex(before); s=s[:i]+blk.lstrip("\n")+"\n"+s[i:]
    else: s=s.rstrip("\n")+"\n"+blk
    Path(path).write_text(s)
# ------------------------------------------------------------ new components (all CHOICES until picked)
NEWC=[
("K33","Overlap rotor exchanger (pairs, lines, nested rings; rotors at different heights)","KC1 KC10","2 to 9 rotors; 30 to 300 mm (heat) or 3 to 10 mm (light only); disc, lobed disc; copper rotor with Invar housing; gap 10 µm; 1 to 100 rpm","COVER LOOP","Add function, not tower watts. Beats a copper bar only at 0.1 to 0.3 m with solid copper pockets (3.6 to 3.8x)"),
("K34","Heat wheel in the freed fan volume (air to air)","KC2","Ø 0.1 to 0.3 m, depth 0.3 D, 20 to 60 rpm, matrix aluminium or graphite, passage 0.5 mm, 80% open","COVER MOVE","About 350 W per 20 K at 0.3 m for about 3 W fan (model upper limit; plan with ×0.85). Needs gas on both sides: not for vacuum"),
("K35","Gear or planetary coolant pump with remontoire-style buffer","KC3","Ø 10 to 20 mm, 8 teeth, 10,000 to 30,000 rpm, gap 3 to 10 µm, steel or ceramic; planetary only on meshable (even) rings","LOOP MOVE","Meets one tower's flow (43 mL/s water) at 0.6 to 0.8 total efficiency; sets the pump-power cap"),
("K36","Disc-detainer aperture stack as slow burst gate and cycler step (detent wheel, cam schedule)","KC4 KC6","2 to 8 discs, Ø 10 to 100 mm, 3 to 24 apertures, 100 to 1e5 rpm","COVER","Windows 45 ns to ms, up to 0.8 M per second; routing and setup, never per-bit"),
("K37","Balance-wheel or MEMS slow reference","KC5","Balance wheel Ø 5 to 20 mm, 2 to 8 Hz; MEMS beam 1 kHz to 10 MHz","COVER","Gravity-independent slow beat; electronics multiply it; cannot be the core clock (P4)"),
("K38","Counter-rotating pairs with magnetic-gear coupling","KC7 KC8","Even count only; torque density 50 to 150 kN·m/m³ with 10% of volume engaged","COVER STORE","Zero net angular momentum (space, shock); contactless power pass"),
("K39","Contactless bearing set (gas, magnetic or flexure)","KC9","Per rotating part; life 1e12 to 1e13 revolutions","COVER","Needed for kilo-rpm over years; rubbing parts last about 13 to 127 rpm-years"),
("K40","Rotary joint and heat wheel between loops for orbit and Moon","KC11","Radiator rotary joint (art: solar array drive); liquid or solid-pocket carrier in vacuum","SURFACE MOVE","Existing art; dry film or contactless bearings; dust seals on the Moon"),
]
def place_rows:
    rows=[]
    for p in O["X7_places"]:
        n=" ".join(p["notes"]); vac="vacuum" in n
        wheel="no (vacuum): liquid or solid carrier" if vac else ("inside sealed case only" if ("Underwater" in p["name"] or "deep" in p["name"].lower) else "yes")
        pend="no" if p["g"]==0 else ("weak (0.16 m per second)" if p["g"]<2 else ("short (0.38 m)" if p["g"]<5 else "yes"))
        bear="dry film (MoS2) or contactless" if vac else ("sealed case, filtered" if ("dust" in n) else "any; sealed dry case")
        rows.append([p["name"][:46],p["g"],wheel,pend+"; balance wheel works",bear,p["mismatch_invar_housing_um"]])
    return rows
def inv_body:
    o="## Pass 3 addendum: rotating, key-and-lock and clock parts (K33 to K40)\n\n"
    o+=box(["Eight new part types came out of the key, lock and clock pass. They add function (pumping, gating, slow timing, heat passing), not tower watts.",
            "They are CHOICES until you pick them. Where they sit: chip line K33 to K40, CPU package levels 3 to 8, PPA-1, PPA-5 and PPA-2 pumps.",
            "The tower heat numbers and tiers do not change, except the near-term water class if the pump is inefficient (down 15 to 18 percent, table below)."])
    o+=f"Source of the request: your  18 Nov words (verbatim in `IDEA-PRISM-OPTICAL-STACK.md`). Earlier words tied in: 17 Nov  (eye-doctor lens machine, flood gates, pump), 17 Nov  (freed fan space). Basis: A for sizes and speeds (published or modeled), CHOICE for every mapping.\n\n"
    o+=T(["ID","Part","Choices","Count, size, shape, materials (A)","Media slots","Effect and limits"],[list(c) for c in NEWC])
    o+="### Where they attach (smallest to largest)\n\n"
    o+=T(["Level","Piece","Rotary parts that could attach (CHOICES)"],[
     ["Chip line","K07 shutters and cycler; K19 pumps; K20 flood gates; K21 heat movers; K22 store; K23 magnets; K27 heat exchange; K29 radiator","K36, K35, K36, K33, K34, K38, K34, K40"],
     ["CPU package 3 to 4","Laptop, workstation, one to four towers","K37 slow reference (sets pump and shutter schedule); K35 pump only if a loop is used"],
     ["CPU package 5","Fanless all-techniques package (freed fan volume)","K34 heat wheel (gas side), K35 pump, K36 cycler gate (W247)"],
     ["CPU package 6 to 7","Tray, rack, campus, vacuum or orbital enclosure","K35, K39; in vacuum K40 instead of K34"],
     ["CPU package 8","Quantum-rack control build (classical side only)","K37 only as a slow reference; no mechanical part touches qubits"],
     ["PPA-1","Starhitch / Lifehaven vehicle","K35 for care-bay coolant and thermal loops"],
     ["PPA-2","Cold-Core / Warmcrete","K35 for thermosyphon assist (optional)"],
     ["PPA-5","Space radiator and thermal parts","K40 rotary joint, K38 counter-rotating pairs, K39"]])
    o+="### Places where the rotary parts can run\n\n"+T(["Place","g (m/s²)","Heat wheel","Pendulum","Bearing rule","Gap shift, Invar housing (µm)"],place_rows)
    o+="### Tiers, generations and media after the fold-in\n\n"
    rows=[[r["key"],r["cool"],r["shape"].replace("hollow_rect4_c20","hollow"),f"{r['base']:.0f}",f"{r['sens']:.0f}",f"{(r['sens']/r['base']-1)*100:.0f}%"] for r in PD]
    o+="Only the pump-efficiency sensitivity touches the earlier results (TB/s, pump efficiency 0.25 against the 10 W hydraulic cap):\n\n"+T(["Gen and tier","Cooling class","Shape","Base TB/s","At pump eff 0.25","Change"],rows)
    o+="Everything else (MA, MA-lite, C4, C5, MC classes, Gen-2.5 to Gen-4, tiers T1 to T3, all place results) is unchanged because those classes do not use the pump-limited water cavity or sit under a different cap. The base numbers stay as reported; the sensitivity is disclosed. Place results were not rerun: only near-tier water-cavity places are affected, by at most 18 percent.\n"
    return o
def media_body:
    o="## Pass 3 addendum: pumps, carriers and rotating exchange\n\n"
    o+=box(["A pump for coolant is a rotating part, so pump efficiency now matters. At 0.25 efficiency the near-term water class drops 18 percent; dielectric 5 percent; others do not move.",
            "For rotary heat passing, the best carriers are solid copper pockets (macro size), then liquid metal; water, oil and gas in a 10 µm gap add under 10 percent.",
            "In vacuum: dry film (MoS2) or contactless bearings only; no oils; no gas heat wheel."])
    rows=[]
    for a,b,c in zip(BASE,SENS["0.5"],SENS["0.25"]):
        if abs(a["W"]-b["W"])>1e-9 or abs(a["W"]-c["W"])>1e-9: rows.append([a["name"],f"{a['W']:.0f}",f"{b['W']:.0f}",f"{c['W']:.0f}"])
    o+=T(["Class","W per tower (cap = 10 W hydraulic)","pump eff 0.5","pump eff 0.25"],rows)
    vb=O["X1_vs_copper_bar"]["by_medium"]; bm=O["X1_by_medium"]
    o+=T(["Rotary carrier","Best gain vs held still","Best gain vs copper bar","Use"],[[m,f"{bm[m]['max_gain']:.2f}x",f"{vb[m]:.2f}x","pocket carrier" if "copper" in m or "metal" in m or "PCM" in m else ("gap fluid" if m!="air/gas (1 atm)" else "heat wheel gas")] for m in bm])
    o+="Drag of a 30 mm disc at 3000 rpm, 10 µm gap: water 1.4 W, PAO oil 30 W, liquid metal 3.8 W, gas 0.03 W. Oil is a poor pump coolant at speed. Vacuum: no oil. Cold: oils thicken; use dry film or heat the bearing set. Details: `KEYS-LOCKS-CLOCKS-2026-11-18.md`.\n"
    return o
NEWQ=[
("35","What should rotating parts pass?","Heat only beats a plain copper bar at big sizes, while light, coolant and timing are where rotation is useful. Of heat, coolant, light, power and timing, which one do you most want overlapping rotors to pass?","Sims X1 to X4."),
("36","Which rotating set first?","Do you want us to open first the aperture stack (slow burst gate and cycler), the coolant gear pump, the heat wheel in the freed fan volume, the slow regulator clock, or the magnet-coupled pairs?","Order of work."),
("37","Three in a triangle, spinning.","For the three rotors in a triangle (and the triangle spinning), do you want them meshed (needs an even ring or a sun gear) or at different heights overlapping without teeth? And what rides along: light, heat or coolant?","Odd rings lock up in one plane (KC1, KC10)."),
("38","Layers or gears.","Do you prefer overlapping layers (no teeth, no wear from meshing) or true meshing gears (pumping flow multiple but wear)?","Choice KC1 vs KC3."),
("39","Size band.","Which size band do you want to focus on: micro (3 mm and under, light, apertures, regulators only), mid (10 to 30 mm pumps and gates), or macro (0.1 to 0.3 m wheels and conveyors)?","Heat passing only pays at macro size."),
("40","Bearings and life.","Do you accept contactless bearings (gas, magnetic, flexure) for anything that turns for years, or rubbing parts at low speed (about 13 to 127 rpm-years)?","Bearing life is the limit on continuous rotation."),
("41","Core clock (updates 4).","A mechanical beat cannot be the core clock (ceiling about 1.9e8 events per second). Is a slow mechanical or MEMS reference with electronics multiplying it acceptable for P4, or do you want the core to need no beat at all?","P4 stays open; this narrows it."),
("42","Heat wheel and gas.","In the freed fan volume do you want a gas heat wheel (not for vacuum) or a sealed liquid or solid-pocket carrier for sealed and space builds?","KC2 and KC11."),
("43","Moon, Mars and orbit.","For vacuum places do you want dry-film (MoS2) rubbing parts, contactless bearings, or no rotating parts at all? And for timing, the balance wheel instead of a pendulum?","Pendulum fails in zero g and is weak on the Moon."),
("44","Pump efficiency.","Do you want the near-term numbers rebuilt with a pump efficiency you choose, or keep the 10 W hydraulic cap and the disclosed sensitivity (water class down 15 to 18 percent at 0.25)?","The only place the pass moved earlier results."),
("45","Key hierarchy.","Do you want master-key style access and tamper levels on special variants (K32 idea)?","KC12."),
("46","Existing art.","Gear pumps, heat wheels, rotary joints, MEMS motors, escapements and magnetic gears are all known. Do you want counsel to look at which parts, if any, are claimable?","Nothing is sent to counsel without your OK."),
]
def q_update:
    p=FS/"CPU-OPEN-PROBLEMS-2026-11-18.md"; s=p.read_text
    s=s.replace("22 to 34 are new from the media, places and gaps pass.","22 to 34 are new from the media, places and gaps pass. 35 to 46 are new from the keys, locks and clocks pass (your  words).",1) if "35 to 46 are new" not in s else s
    note="   Keys pass (): a mechanical or MEMS beat can be a slow reference (Hz to MHz) with electronics multiplying it, but it cannot be the core clock (ceiling about 1.9e8 events per second). See 41."
    if note not in s:
        s=s.replace("A core clock is open.\n","A core clock is open.\n"+note+"\n",1)
    body="## New problems from the keys, locks and clocks pass (35 to 46)\n\n"+"".join(f"**{n}. {t}** {q}\n   Why it is asked: {w}\n\n" for n,t,q,w in NEWQ)
    p.write_text(s); put(p,body,before="Rules that still hold:")
import c_media as _C
NMAT=len(_C.MATS)
def summary:
    npass=sum(c["ok"] for c in CK); vb=O["X1_vs_copper_bar"]
    o=f"# MORNING SUMMARY — {TS} — PRIVATE (one page)\n\n"
    o+=box(["Three passes are done and checked overnight: the space pass, the full redo (heating and cooling media, all inventions), and now your  key, lock and clock pass.",
            "Rotating parts overlapping and passing things work for slow jobs: pumps, heat wheels, routing, setup, slow timing. They cannot gate single bits or run a GHz core clock.",
            "Nothing was filed, sent or paid. Claims were not touched. Everything the analysis found is a choice until you pick it."])
    o+="## What happened overnight\n\n"
    o+="- **Space pass:** 32 chip parts, 18 places (Moon, Mars, orbit, deep sea and more), gaps and tiers.\n"
    o+=f"- **Redo pass (media):** {NMAT} materials in all forms. Water and CO2 boiling in the tiny tower cavities turned out to be invalid (vapour limit), fixed. Paste is contact-limited, so a new paste is not a big win. Every invention redone smallest to largest with sizes, counts and materials.\n"
    o+=f"- **Keys, locks and clocks pass (this one):** 10 lock principles and 12 clock principles checked; 13 overlap patterns (including 3 in a triangle, and the triangle spinning), 9 sizes from 0.1 mm to 1 m, 6 speeds, 6 media; {O['X1_n']:,} heat rows, {len(O['X2_aperture'])} aperture rows, {len(O['X3_pump'])} pump rows. {npass} of {len(CK)} new checks pass, and all older suites still pass (25, 35, 27, 44).\n\n"
    o+="## What I found (plain)\n\n"
    o+=f"- **Overlapping rotors passing heat:** beats a plain copper bar only for big (0.1 to 0.3 m), slow, solid-copper pockets: best {vb['best']['gain_vs_cu_bar']:.1f}x. Small spinning parts pass almost nothing. A triangle of three spinning is the same as one; a nested 3-in-6 is the best chain.\n"
    o+="- **Laser or bit passing:** the best mechanical gate window is about 45 ns (about 4,500 bit times at 100 Gb/s). So aperture stacks make a slow time-slot gate and router, not a bit switch.\n"
    o+="- **Pumps:** a 10 to 20 mm gear pump meets one tower's coolant flow. A planetary set multiplies flow only if it can mesh (even rings). Odd rings, such as the triangle, lock up unless the rotors sit at different heights.\n"
    o+="- **Heat wheel in the freed fan volume:** about 350 W per 20 K at 0.3 m for 3 W of fan (plan on 85 percent of that). No use in vacuum.\n"
    o+="- **Clocks:** the balance wheel works anywhere; the grandfather pendulum fails in zero g and is weak on the Moon. A mechanical beat cannot be the core clock (ceiling about 190 MHz at 1 µm features).\n"
    o+="- **One earlier number moved:** if the coolant pump is inefficient (0.25), the near-term water class is 15 to 18 percent lower. Everything else is unchanged.\n"
    o+="- **Limits to remember:** bearing wear (13 to 127 rpm-years if rubbing), vacuum needs dry film, dust jams 10 µm gaps, thermal mismatch can exceed the gap. Most of these parts are existing art.\n\n"
    o+="## Best builds (all choices, none adopted)\n\n"
    o+="1. Aperture stack as slow burst gate and cycler (KC4, KC6). 2. Gear pump with buffer (KC3). 3. Heat wheel in the fan volume (KC2). 4. Slow regulator reference (KC5). 5. Counter-rotating pairs and contactless bearings (KC7, KC9).\n\n"
    o+="## Questions waiting for you (answer any, in your own words)\n\n"
    import doc_q_ref
    for n,t,q,w in doc_q_ref.keep: o+=f"- **{n}. {t}** {q}\n"
    o+="\nStill open from before: questions 1 to 34 (the original nine, the space pass, the media pass). They are all in the full list.\n"
    o+="\nAnswers are logged word for word. Full list: `CPU-OPEN-PROBLEMS-2026-11-18.md`. Report: `FULL-REPORT-FINAL-2026-11-18.pdf`. Key pass details: `KEYS-LOCKS-CLOCKS-2026-11-18.md`.\n"
    return o

if __name__=="__main__":
    put(FS/"REDO-ALL-INVENTIONS-2026-11-18.md",inv_body)
    put(FS/"HEATING-COOLING-MEDIA-2026-11-18.md",media_body)
    q_update
    (FS/"MORNING-SUMMARY-2026-11-18.md").write_text(summary)
    print("folded")
