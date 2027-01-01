# -*- coding: utf-8 -*-
import sys, json, re, os
from pathlib import Path
WK=Path(__file__).resolve.parent; FS=WK.parent; WR=FS/"work-redo-2026-11-18"
sys.path.insert(0,str(WK)); sys.path.insert(0,str(WR))
import c_keys as K
from doc_keys import T, box, TS, O, CK, PD, W146
import doc_fold as F
STR=json.load(open(WK/"results/stringent_keys.json")) if (WK/"results/stringent_keys.json").exists else None
REDO=json.load(open(WR/"results/checks_redo.json")) if (WR/"results/checks_redo.json").exists else None
def build:
    vb=O["X1_vs_copper_bar"]; npass=sum(c["ok"] for c in CK)
    sc=f"{sum(c['pass_'] for c in STR['checks'])} of {len(STR['checks'])}" if STR else "pending"
    o=f"# FINAL COMBINED REPORT — keys, locks, clocks, overlapping rotors, plus the full redo — {TS} — PRIVATE\n\n"
    o+=box(["You asked () to rerun key and lock and clock principles, try overlapping rotating parts that pass bits, energy, heat, laser light or cooling, try all patterns, shapes and sizes, then fold it into everything and redo with checks. It is done.",
            f"Main answer: rotating overlap is good for slow jobs (pumping, heat wheels, routing, setup, slow timing). It cannot switch single bits or be a GHz core clock. Heat passing by overlapping rotors beats a plain copper bar only for big slow copper pockets ({vb['best']['gain_vs_cu_bar']:.1f}x at best).",
            f"{npass} of {len(CK)} new checks and {sc} process checks pass; older suites (25, 35, 27, 44) still pass. One earlier number moved: near-term water cooling is 15 to 18 percent lower if the pump is inefficient.",
            "Nothing was filed, sent or paid. Claims are untouched. All new ideas are choices until you pick them. Newest questions are 35 to 46."])
    o+="All of it is yours (inventor basis; counsel decides inventorship). Nuclear stays separate. HoldGate and TwinPath are classical; rotating parts do not make them quantum. Military stays generic and held for counsel. Trade secrets stay under NDA.\n\n"
    o+="## 1. What happened, in plain words\n\n"
    o+="1. I saved your  words word for word in the idea log and the decisions file, after backing up every file I edit.\n"
    o+="2. **Content first:** 10 lock principles and 12 clock principles, 17 mappings to your parts (each tied to your  words and your earlier eye-doctor, pump, flood-gate and freed-fan words), 11 lines of existing art.\n"
    o+=f"3. **Sims:** {O['X1_n']:,} heat rows, {len(O['X2_aperture'])} aperture rows, {len(O['X3_pump'])} pump rows, plus energy, limits, clocks and 18 places. 13 patterns including 3 in a triangle and the triangle spinning; sizes 0.1 mm to 1 m.\n"
    o+=f"4. **Checks:** {npass} new checks; I found and fixed six problems on the way (F9 to F14, in `KEYS-LOCKS-CLOCKS-2026-11-18.md`).\n"
    o+="5. **Fold-in and redo:** eight new part types (K33 to K40) were added to the inventions file with sizes, counts, materials, places and attachment points; a pump-efficiency sensitivity reran the media model and package stage; the questions and summary were rebuilt.\n"
    o+="6. **Honest limits:** the best mechanical gate window is about 45 ns (about 4,500 bit times at 100 Gb/s); the event ceiling is about 1.9e8 per second; bearings wear (13 to 127 rpm-years if rubbing); vacuum forbids oils; dust jams 10 µm gaps; thermal mismatch can exceed the gap.\n\n"
    o+="## 2. Request checklist (every phrase of your  message)\n\n"
    o+="> "+W146+"\n\n"
    o+=T(["Phrase","Answer","Where"],[
     ["\"Thank u.\"","Noted with thanks","-"],
     ["\"add in at end\"","Added after the redo content and before the final report; the redo files were kept and extended (marked Pass 3 sections)","Section 9"],
     ["\"rerun all key and lock principles\"","10 lock principles screened and mapped","`KEYS-LOCKS-CLOCKS` section 2"],
     ["\"clocks like Swiss and grandfather principles\"","12 clock principles: Swiss lever, balance wheel, hairspring, anchor and grandfather pendulum, regulator, gear train, remontoire, complications, tourbillon, planetary, jewels, quartz and MEMS","section 3"],
     ["\"having them overlap while rotating\"","Overlap geometry, lens areas, triple overlap, meshing test","section 5"],
     ["\"\"","Bits and laser: aperture windows (X2). Energy: magnetic coupling and momentum (X4). Heat: hand-over chains and heat wheel (X1). Cooling: gear and planetary pumps (X3)","section 6"],
     ["\"\"","1 to 9 rotors; triangle, square, pentagon, hex ring, hex plus centre, grid, nested 3 in 6","section 5 and 6.1"],
     ["\"\"","Spinning-carrier versions of triangle, square and hex (rotating and stationary compared)","section 5.2"],
     ["\"try all patterns shapes sizes etc.\"","13 patterns, lobes 1 to 24, 9 sizes, 6 speeds, 6 media, 2 rotor materials","section 6"],
     ["\"\"","Pass 3 addenda in the inventions and media files; media model, rank and package stage rerun for pump efficiency; question list and summary rebuilt","section 9"],
     ["\"plus checks\"","43 new checks; four older suites rerun; process checks","section 8"],
     ["\"then end with reports and questions\"","This report (md and PDF), morning summary, question list 35 to 46, snapshot","sections 10 to 12"]])
    o+="## 3. Key findings of the keys pass\n\n"
    o+=f"- **Heat passing:** rotation beats a plain copper bar in {vb['frac_rows_beating_cu_bar']*100:.1f}% of rows; best {vb['best']['gain_vs_cu_bar']:.1f}x for solid copper pockets at 0.3 m and 1 rpm (the nested 3-in-6 conveyor). With water, oil, gas or PCM in a 10 µm gap the gain is about 1.0 to 1.1x.\n"
    o+="- **Triangle of three, and spinning:** the three discs share a common region only if r > 0.577 d. Three rotors in a ring cannot mesh in one plane (odd ring). The spinning triangle adds no more than the plain triangle; put rotors at different heights (KC1) or add a sun gear.\n"
    o+="- **Laser and bit gating:** shortest window about 45 ns; up to 0.8 million windows per second; per-bit gating is not possible, but a slow burst or time-slot gate and a router are.\n"
    o+="- **Pumps:** a 10 to 20 mm water gear pump meets one tower's 43 mL/s at 0.6 to 0.8 total efficiency; planetary multiples work only on meshable (even) patterns.\n"
    o+="- **Heat wheel:** about 350 W per 20 K for 3 W fan at 0.3 m (model upper limit; plan with ×0.85); not for vacuum.\n"
    o+="- **Clocks:** balance wheel is gravity independent; the grandfather pendulum needs 0.994 m on Earth, 0.164 m on the Moon, nothing in zero g. A mechanical beat cannot be the core clock (P4): ceiling about 1.9e8 events per second at 1 µm features.\n"
    o+="- **Magnets and momentum:** contactless coupling works; counter-rotating pairs cancel momentum (even counts only).\n\n"
    o+="### Charts\n\n"+"".join(f"![{n}](work-keys-2026-11-18/charts/{n}.png)\n\n" for n in ("k1_gain_vs_size","k2_patterns","k3_aperture","k4_bearing_life","k5_ceiling","k6_heatwheel","k7_pump_eta","k8_mismatch"))
    o+="## 4. Best builds (choices; none adopted)\n\n"
    o+=T(["#","Build","Choice ids","Gain","Limit"],[
     ["B1","Disc-detainer aperture stack as slow burst or time-slot gate and cycler step (detent wheel, cam schedule)","KC4 KC6","Windows 45 ns to ms; up to 0.8 M/s","Not per-bit; wear"],
     ["B2","Gear pump (10 to 20 mm) with remontoire-style buffer; planetary on even rings","KC3","Meets 43 mL/s per tower","Bearings, seals, filtering; known art"],
     ["B3","Heat wheel in the freed fan volume","KC2","About 350 W per 20 K at 0.3 m","No vacuum; known art"],
     ["B4","Balance-wheel or MEMS slow reference","KC5","Gravity independent","Not the core clock"],
     ["B5","Counter-rotating pairs, magnet coupling, contactless bearings","KC7 KC8 KC9","Zero net momentum; years of life","Cost"],
     ["B6","Nested rotary thermal conveyor (copper pockets, 0.1 to 0.3 m)","KC1 KC10","3.6 to 3.8x a copper bar","A heat pipe or loop is simpler"]])
    o+="## 5. Where they can run\n\nSee the place table in `REDO-ALL-INVENTIONS-2026-11-18.md` (Pass 3 addendum): gas heat wheels not in vacuum; pendulum not in zero g; dry film or contactless bearings in vacuum; dust seals on Moon and Mars; Invar housings or matched materials to hold a 10 µm gap.\n\n"
    o+="## 6. Sims in one table\n\n"
    o+=T(["Sim","What","Rows","Headline"],[
     ["X0","Overlap geometry, meshing, triple overlap","13 patterns","Odd rings cannot mesh in one plane"],
     ["X1","Heat chain and heat wheel","15,288","Beats copper bar 8.4% of rows, best 3.8x"],
     ["X2","Aperture windows","680","Shortest 45 ns; 0.8 M windows/s max"],
     ["X3","Gear and planetary pumps","864","10 to 20 mm meets one tower"],
     ["X4","Magnet coupling, flywheel, momentum","32","Even pairs cancel momentum"],
     ["X5","Speed, life, drag, mismatch","9 sizes","Contactless needed for kilo-rpm years"],
     ["X6","Clocks","5 places","Balance wheel anywhere; no mechanical GHz"],
     ["X7","18 places","18","Vacuum, dust, mismatch rules"],
     ["Sens","Pump efficiency 0.5 and 0.25 on media model and package stage 1","132 package runs","Near water class -15 to -18%"]])
    o+="## 7. Folded into everything else\n\n- `REDO-ALL-INVENTIONS-2026-11-18.md`: Pass 3 addendum (K33 to K40, attachment points, place table, tiers and gens).\n- `HEATING-COOLING-MEDIA-2026-11-18.md`: pumps, rotary carriers, vacuum and cold rules.\n- `CPU-OPEN-PROBLEMS-2026-11-18.md`: questions 35 to 46 added; P4 note.\n- Tower classes, tiers and place results are unchanged except the pump-efficiency sensitivity (disclosed; base numbers kept).\n\n"
    o+=f"## 8. Checks\n\n- New checks: {npass} of {len(CK)} pass (geometry Monte-Carlo vs analytic lens area, triple overlap, meshing parity, tip-speed, bearing-life arithmetic, event ceiling, pendulum lengths, balance wheel, heat-wheel bounds, gear pump formula, drag, momentum, aperture hand calculation, flywheel and magnet, coverage, quantum honesty, thermal mismatch).\n- Older suites rerun: combo 25 of 25, space physics 35 of 35, space stringent 27 of 27, redo checks 44 of 44.\n- Process checks (stringent): {sc}. File: `STRINGENT-CHECK-keys-2026-11-18.md`.\n- Problems found and fixed: F9 to F14 (heat-wheel low-rpm factor, aperture timing, aperture summary, copper bar baseline, pump anchor, mapping coverage).\n- Disclosure: rerunning older check scripts rewrites their own status files with identical pass counts.\n\n"
    o+="## 9. Honest physics and risk flags\n\n"
    o+="- Mechanical rotation cannot do per-bit switching or a GHz clock; it suits setup, routing, pumping, heat or cooling exchange, slow timing.\n- Wear and bearing life; vacuum lubrication (dry film or contactless); dust vs gaps; thermal mismatch vs a 10 µm gap; vibration and shock.\n- Existing art is wide: gear and Roots pumps, heat wheels, rotary joints, slip rings, optical rotary joints, MEMS micromotors, chopper wheels, magnetic gears, Geneva drives, escapements, tourbillons. Nothing is claimed as new here; counsel decides.\n- Values marked A are assumptions or published ranges; the model heat-wheel effectiveness is an upper limit.\n- Hazard fluids from the media pass (ammonia toxic, propane flammable) still need review.\n- Export: optical and precision-rotor parts may carry export rules; counsel to confirm. Military use stays generic and held for counsel. Trade secrets stay under NDA. Nuclear stays separate.\n- No claims touched; nothing filed, sent, paid or shared.\n\n"
    o+="## 10. Choices (optional-found; none adopted)\n\n"+T(["ID","Choice"],[[c[0],c[1]] for c in K.CHOICES_KEYS])+"The earlier choices MC1 to MC12 and N1 to N12 are listed in Part B and stay choices.\n\n"
    o+="## 11. Newest questions (35 to 46; full merged list 1 to 46 in the questions file)\n\n"+"".join(f"**{n}. {t}** {q}\n\n" for n,t,q,w in F.NEWQ)
    o+="## 12. Files\n\n"
    o+=T(["File","What"],[
     ["`FULL-REPORT-FINAL-2026-11-18.md` / `.pdf`","This report"],
     ["`KEYS-LOCKS-CLOCKS-2026-11-18.md`","Content, sims, checks and choices of this pass"],
     ["`MORNING-SUMMARY-2026-11-18.md`","One page for all overnight results"],
     ["`CPU-OPEN-PROBLEMS-2026-11-18.md`","Merged questions 1 to 46"],
     ["`REDO-ALL-INVENTIONS-2026-11-18.md`, `HEATING-COOLING-MEDIA-2026-11-18.md`","Pass 3 addenda"],
     ["`STRINGENT-CHECK-keys-2026-11-18.md`","Process checks"],
     ["`work-keys-2026-11-18/`","c_keys.py, keys_sim.py, checks_keys.py, charts, results, pump-efficiency side runs"],
     ["`../IDEA-PRISM-OPTICAL-STACK.md`, `DECISIONS-ROUND-2026-11-17.md`","The  words, appended verbatim"],
     ["`../prism-concept/CONCEPT-PRISM-OPTICAL-STACK.md` §35, `CORRECTIONS-LOG.md` entry 47","Logged"],
     ["`/workspace/legal/backups/FRESH-SIM-keys-20261118-pass3.tgz` (+ `.sha256`)","Snapshot"]])
    o+="\n---\n\n# PART B. The earlier full-redo report (unchanged), included so this is one combined report\n\n"
    b=open(FS/"FULL-REPORT-REDO-2026-11-18.md").read
    b="\n".join(("#"+l if l.startswith("#") else l) for l in b.split("\n"))
    o+=b
    return o
if __name__=="__main__":
    (FS/"FULL-REPORT-FINAL-2026-11-18.md").write_text(build); print("ok")
