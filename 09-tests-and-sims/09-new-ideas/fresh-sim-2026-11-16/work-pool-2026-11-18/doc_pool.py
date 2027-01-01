# -*- coding: utf-8 -*-
import json, subprocess, collections, os
from pathlib import Path
HERE=Path(__file__).resolve.parent; FS=HERE.parent
R=lambda n: json.load(open(HERE/f"results/{n}.json"))
MR=R("media_rerun"); NM=R("newmedia"); PL=R("places_rest"); KG=R("keys_gears"); SC=R("screen"); PO=R("pool"); FR=R("final_rerun"); CS=R("clocks_space"); CK=R("checks_pool")
BC2=json.load(open(HERE/'results/bio_checks.json'))
TS=subprocess.run(["date","+%-I:%M %p"],capture_output=True,text=True).stdout.strip+" PT 18 Nov 2026"
def T(h,rows):
    s="| "+" | ".join(h)+" |\n|"+"|".join("---" for _ in h)+"|\n"
    for r in rows: s+="| "+" | ".join(str(x).replace("|","/") for x in r)+" |\n"
    return s+"\n"
def w(i,mode): return [r["W"] for r in MR["fluids"] if r["id"]==i and r["mode"]==mode][0]
cI=collections.Counter(r["INT"] for r in SC); cP=collections.Counter(r["PKG"] for r in SC); cE=collections.Counter(r["EXT"] for r in SC)
nadd=sum(1 for r in SC if r["added"]); excl_all=[r for r in SC if r["INT"]=="excl" and r["PKG"]=="excl" and r["EXT"]=="excl"]
poss=collections.Counter(c["family"].split(" ")[0] for c in NM["cands"] if c["patent_screen"]=="possible")
tot=collections.Counter(c["family"].split(" ")[0] for c in NM["cands"])
J=PO["joins"]
md=[]
A=md.append
A(f"# Full report: the pool, the media, the places, the keys and the CPU core and qubits (18 Nov 2026, {TS})\n")
A("""> **Simple version (main point first)**
> 1. **CPU core and qubits: not covered yet.** Your pooled ideas cover the *package* around a core (memory link, gating, cooling, power, timing for the links). They do **not** cover the core itself (decode, math unit, cache rules, core clock) or any qubit, error correction or cold fridge. See Section 1. This is the section that decides provisional-now or keep-inventing.
> 2. **A safe boiling fluid exists.** R134a-class gets about 75 percent of ammonia's heat and equals propane (3,162 W per tower vs 4,207 and 3,162). It is non-toxic and non-flammable. Rules on refrigerants (GWP, PFAS) are for counsel.
> 3. **No new material beats the saved bests** for paste, side wrap, bond fill, stores or covers. The wider list brings cheaper options (tungsten-filled paste at one-sixtieth of the filler cost) and a safer paste (aligned boron-nitride, no metal), not more heat.
> 4. **The graphite is not yours.** Graphite sheet is a standard commodity. Using it as a wrap on the tower sides came from the optional reading of your tower words. It matters because a material can't be claimed, only a new use or combination, and counsel decides who is the owner of that use.
> 5. **Rotation helps only timing, pumping and indexing.** For heat, power, data and light a welded fixed path beats every rotor set. Best bundle: sun-with-planets pump + escapement clock + welded backbone.
> 6. **Nature:** 51 plant and root entries, 41 helix entries, 16 sims, best six listed in Section 9 (nature is prior art; only new uses of your own parts can be yours).
> 7. **Counts:** 341 materials (125 + 216 added), 22 excluded everywhere with reasons; 771 new-media candidates, 152 flagged possible (about 6 distinct ideas), 619 trade-secret recipes; 98,208 pool joins; 44 of 44 pool checks and 24 of 24 nature checks pass.
> Nothing was filed, sent, paid or shared. Everything here stays yours; where something came from the analysis, it says so.
""")
A("""Order kept (your rule): content first, then sims, then tests and math, then checks and rechecks, then questions after the report. Tags: **the** = your words or parts; **A** = an assumption or handbook-class value you can spot-check; **optional-derived** = not your words.\n""")
BIOSUM="""> **Simple version**
> Your words (, verbatim): "". Built: a 51-entry plants, roots and fungi library and a 41-entry helix library (public knowledge, architecture classes with representative species; 'all known' can't be listed species by species), 16 sims across five size tiers, 24 of 24 checks pass. Full tables, sims and charts: `BIOMIMETIC-LIBRARIES-2026-11-18.md` (with PDF).
> **Best six:** (1) Murray's-law tree manifold, 12 to 42x lower pressure drop than a uniform tree and 8 to 28x lower than straight parallel channels; (2) leaf-vein loops, +22 percent channel length keeps 99 percent served at 5 percent failures (tree: 55 percent), your reroute idea; (3) golden-angle aperiodic arrays, no grating lobes (0.24 to 0.38 vs about 1.0) but no packing gain; (4) spiral delay line for TwinPath, 3.2 mm per bit time at 64 Gb/s; (5) 54.7-degree winding, thinnest wound pressure wall; (6) helical bimetal gate, zero-power trigger for reverse mode.
> **Nature is prior art, and so is most of the engineering built on it.** Only new applications joined to your own parts could be yours; they go to counsel as candidates. Negative results: no packing gain, no micro-scale benefit from coils or Tesla valves, no fire or insulation edge over aerogel, DNA is archive only.
"""
# ---------------- 1 CPU core and qubits
A("## 1. CPU core and qubits: covered yet?\n")
A("""> **Simple version**
> Covered: the package (everything around a core). Partly covered: the memory feed path, cache levels by placement, timing for links, the warm side of a fridge, control racks for quantum computers. **Open: the core itself and every qubit piece.** Open pieces below are written as problems for you to invent, not as answers.
> Your own words (17 Nov ): "I did a cpu already I thought." What was found: you did a CPU *package*, not a core. Your 16 Nov  words, "", are recorded as a wish, not a design.

Using only your pooled ideas (the idea log, your word files, claim 14 and CONCEPT sections 11.4, 24 to 32), re-checked against the new pool pass. Status words: **COVERED** (your pieces do the job), **PARTLY** (some of the job), **OPEN** (nothing of yours does it yet).\n""")
rows=[
("Fetch (getting instruction bits from memory to the core)","PARTLY","Memory tower, TwinPath lane, HoldGate latch, one-window-early gate, activity signal (claims 1-3, 10-14). They carry bits to a core.","Nothing says what an instruction is or how the core asks for the next one.","How would your core ask for the next instruction and know the answer has arrived, using your two-path lane and early gate?"),
("Decode (knowing what an instruction means)","OPEN","None. No instruction set, no decoder, no pipeline in any file of yours (CPU finding, 17 Nov).","Everything.","What is the smallest set of instructions your chip needs, and how would light or latch states say which one it is?"),
("Math unit (ALU: add, subtract, compare)","OPEN","Nearest: same-or-different bit test, different arrival time of a 0 and a 1, early gate. That is a compare, not an adder.","Add, subtract, shift, multiply; carry handling.","Could a difference test plus your two unequal paths add two numbers? What happens to the carry?"),
("Caches and registers","PARTLY","Memory tower levels by placement (1, 2, 4, up to 48 towers), HoldGate as a held bit, latch at the receiving end with one hub tile per group.","The rules: what stays, what goes, what is shared. A register that the core reads and writes every cycle.","What should decide what stays in each level of your towers, and what holds the numbers the core is working on right now?"),
("Core clock","PARTLY","Common timing reference for the links, early gate, pulsed light, shutters. New this pass: a mechanical or MEMS beat is a slow reference (1e-4 to 1e-5 per day); quartz master plus a gear-train fan-out gives N phase-locked outputs. Mechanical beat can't be the core clock (ceiling about 1.9e8 events per second).","A clock for the core itself (GHz) or a design with no clock.","Does your core need a beat at all, or could the early gate and the latch change times replace it?"),
("Qubit","OPEN","None. Your two-path split routes by bit value; that is not a qubit. HoldGate holds a classical bit.","Everything. Nothing in the pool is quantum.","What would hold a 0 and a 1 at once without being disturbed, using something you already invented or something new?"),
("Quantum error correction","OPEN","None. Your fault tolerance (reroute, tamper monitor) is classical.","Everything.","How would you catch and fix an error in something you can't look at without changing it?"),
("Fridge / cryo","PARTLY","Warm side: cold-running latches (CONCEPT 11.4, honest limits written), warm-side pumps, fibre-ice cold store, fibre to the cold stage, cold space sites. Media pass: R134a and ammonia are room-to-cold fluids, not cryo.","The cold stage near absolute zero (smaller or cheaper cooling).","How would you make cooling near absolute zero smaller or cheaper, with one thing from your pool?"),
("Quantum tech beyond qubits: control and readout rack","COVERED (as a use)","Classical or optical side of a quantum control rack: claim 198 and CONCEPT 24.1 item 24.","What is yours to add beyond being the rack.","Which part of the link between the warm rack and the cold system should be yours?"),
("Quantum tech beyond qubits: timing, memory, sources and detectors, sensing, secure links","PARTLY / OPEN","Timing: latch to one reference (partly). Detector plus latch can sit in a classical readout path (assist only). Path monitor is not a quantum key link.","Quantum memory (none), single-photon sources and detectors (none of yours), sensing (none), eavesdrop-detecting link (none).","Which of these do you want to own: a quantum memory, a photon source or detector, a sensor, or a link that tells when someone listens, and what would it be made of?"),
]
A(T(["Piece","Status","What of yours covers it","What is still missing","Problem for you to invent"],rows))
A("""**What the new pass changed for this table (honest):** nothing in the core or qubit rows moved. The new pass adds (a) cooling headroom around a core (graphite wrap, water, a safe boiling fluid; Section 3), (b) a slow reference with mechanical fan-out (Section 8), (c) a shared coolant-and-light hollow core candidate (Section 5), (d) a magnet-closed flood gate. None of these is a core, a qubit or a fridge. Quantum honesty stays: classical gating is not a qubit, not error correction, not a quantum memory, not a sensor and not a quantum key link.

**How this bears on your decision (yours to make; nothing is filed):**

- **What you can file now** is what is already described: the memory tower, TwinPath, HoldGate, latch gating, activity signal and the computing package (claim 14), plus the new-media ideas you pick.
- **What you can't file yet** is anything you haven't described in your own words: a core, a math unit, cache rules, a core clock, any qubit piece. Inventions you make later go in a later filing, and counsel should tell you how the dates work.
- **Two ways to go:** (a) file the provisional now with the core and qubits open, and keep inventing; (b) wait and invent the open pieces first. This report's finding is plain: **the core and qubits are open, so file-now means filing without them.** Counsel question: does filing first hurt later core or qubit filings? (added to the counsel list; nothing is sent without your OK).
""")
# ---------------- 2 what was done
A("## 2. What was done, in your order\n")
A(f"""1. **Content:** every item in the pool was written down and tagged (Section 6). Pool: {PO['atoms']['his_dated_log_entries']} dated idea-log entries (all mapped), about {PO['atoms']['words_in_idea_log']:,} words of idea log and {PO['atoms']['words_in_chat_extracts']:,} words in your chat-word extracts, 32 chip components, 9 CPU package pieces, 6 original filings with 33 parts, 341 materials in 18 categories, 10 rotor sets, 18 places, 3 tiers.
2. **Sims:** media (250,551 paste formulations, 138,754 paste rows, fluids single and boiling, wraps, bond fills, stores, covers), new-media (771), keys and gears (sun with planets, open centres, bearings, joins, clock, space), places (lightning, fire, flood, hail and ice, biofouling, single-event upsets, tornado sensitivity).
3. **Tests and math:** 44 checks (Section 11): independent formula rechecks, invariants, cross-file reconciliation. **44 of 44 pass.**
4. **Questions** are after the report (Section 13).
""")
# ---------------- 3 heat cool mats
A("## 3. Heat and cool media: the safer option (your 6:43 AM ask)\n")
A("![safe fluid](work-pool-2026-11-18/charts/p1_safe_fluid.png)\n")
A(T(["Fluid (boiling in the cavity)","Heat per tower, W","Safety","Flags for counsel"],[
 ("Ammonia",f"{w('ammonia','2ph-mid'):,.0f}","toxic (B2L)","hazard review; stays a goal for the ceiling"),
 ("Propane",f"{w('propane','2ph-mid'):,.0f}","flammable (A3)","hazard review"),
 ("**R134a class**",f"**{w('r134a','2ph-mid'):,.0f}**","non-toxic, non-flammable (A1)","GWP 1,430 phase-down; 1.2 MPa at 45 C"),
 ("R1234yf class",f"{w('r1234yf','2ph-mid'):,.0f}","mildly flammable (A2L)","PFAS class"),
 ("R1224yd class",f"{w('r1224','2ph-mid'):,.0f}","A1","PFAS class"),
 ("Water, boiling","0 (invalid)","safe","vapour too thin in 150 um cavities (correction F6)")]))
A(f"""**Answer:** use an R134a-class fluid if you want no toxic or flammable fluid in the ceiling classes. It costs 25 percent against ammonia. Single-phase, water is still the best (1,123 W) and a dielectric costs about half (R245fa class 538 W). Boiling heats are **class values (A)**, not measured; the biggest unknown is boiling heat transfer in 50 by 150 um cavities (moves heat 80 to 120 percent when changed 2x). Lab test: single-cavity boiling cell.

**Speed, power, heat, cool, bits, light checks:** the tower is heat-limited, so speed and bits follow the heat number (+31 percent from the graphite wrap, 2.8x water to R134a boiling). Power: pump 8.7 W for the water loop; boiling needs 0.3 W. Light: no fluid touches the optical path inside the tower (screen rule); TS-M03 (Section 5) is the one place coolant and light share a channel.

**What moves the number most (tornado, Chart 2):** side-wrap contact quality (70 percent swing on the near-term class), then boiling heat transfer for the ceiling (80 to 120 percent), then top path (40 percent). The hybrid bond is a 7 percent lever at most, so it is a check, not a priority.
![tornado](work-pool-2026-11-18/charts/p2_tornado.png)
""")
# ---------------- 4 material audit
A("## 4. Material audit: final count\n")
A(f"""**Final count: {len(SC)} materials** = 125 you had + {nadd} added (metals, wood, paper, cotton, wool, rubber, plastics, concrete, cement, clay, brick, sand, salt, sugar, glycerin, vinegar, alcohols, vegetable oils, waxes, gelatin, agar, cornstarch, baking soda, chalk, mica, talc, pencil graphite, common gases, refrigerants, household and industrial fluids, plus down, feathers, fur, hair, silk, wool felt, kapok, hemp, jute, coir, cork, straw, bamboo, sawdust, cellulose fluff, leather, horn, bone, shell). Values are handbook-class (A), source-tagged "audit".

Screen by use (rule: it must not harm your parts or claims: corrosion, outgassing on optics, shorts, moisture, rot, regulation):
{T(["Where it goes","OK","Conditional","Excluded"],[("Inside the tower, cavity, bond or optical path",cI['ok'],cI['cond'],cI['excl']),("Package level (paste, wrap, base, rotor sets)",cP['ok'],cP['cond'],cP['excl']),("Outside (covers, fills, stores, shells)",cE['ok'],cE['cond'],cE['excl'])])}
![screen](work-pool-2026-11-18/charts/p3_screen.png)

**{len(excl_all)} excluded everywhere**, with the reason: """+"; ".join(f"{r['name'].split(' (')[0]} ({r['reasons']['INT'][0].split(' ')[0] if r['reasons']['INT'] else ''}{': '+r['reasons']['INT'][0][:40] if r['reasons']['INT'] else ''})" for r in excl_all[:0])+"""sodium-potassium alloy, beryllium oxide, ammonia and propane as general materials (toxic or flammable; they stay as the ceiling-class fluids pending hazard review), hydrogen, methanol, lead, Sn63/Pb37 solder, mercury, cadmium, rigid PVC (HCl on heating), ceramic fibre blanket (health), asbestos, bleach, lye, hydrochloric acid, gasoline, methane, SF6 (GWP 23,500), isobutane and pentane (flammable), R22 (ozone, banned).
Most common reasons inside the tower: outgassing (89 materials), takes up water (65), limit under 105 C (65), rots or feeds mould (65), loose dust near optics (51), conducts or shorts (38+27+21). Full per-material reasons for all three use classes: `work-pool-2026-11-18/results/screen.json`.

**Sweep results with the wider list** (`media_rerun.py`): no new material beats the saved bests (paste contact floor 3.23 mm2K/W; graphite wrap 6.0 W/K; water 1,123 W; sodium acetate 506 J/cm3; aerogel in air 16 W/m2 and foil in vacuum 0.3 W/m2). New and useful: tungsten-filled liquid-metal paste (R 3.30, about $95 per kg filler against $5,700), copper-tungsten as a cheap metal wrap (14 percent of graphite), waxes and fats as cheap stores (255 to 271 J/cm3), natural fills (down, kapok, wool at 35 to 40 W/m2, about 2x aerogel, 10 to 50x cheaper, but they burn and rot, so they are out near fire and out of the tower).
""")
# ---------------- 5 new media and graphite
A("## 5. New media invention (your 6:48 AM ask) and the graphite question\n")
A("""**Graphite: is it yours?** No. Pyrolytic graphite sheet and pencil graphite are standard commodities used all over (heat spreaders in phones and laptops). **Not yours; not claimable as a material.** What was in your drafts was a graphite wrap on the sides of your tower (25 um sheet, 2 W/K); the idea of sizing it 50 to 100 um and using it as the tower's main side path came from the optional analysis of your tower structure (**optional-derived**, built on your tower, cavity and stacking words). Why it matters: patents protect a new use or combination, not a common material; counsel decides whether the use is claimable and who is the owner. If it is kept as a trade-secret recipe, the choice is yours.
""")
A(f"""**New-media step:** {NM['n']} structured candidates (gels, solids, gases, pastes, powders, scaffolds) built from your parts (magnets, organic matrices, tower top path, hollow core, optical layers, flood gate, stores, fibre-ice, foam glass, down and kapok, reverse mode) and materials from every category. Each has six scores (heat, cooling, speed, power, bits, light; 0.5 = best commodity, 1.0 = 4x better, '-' = not acting), a known-art note and a screen flag. Scores saturate at 1.0, and they are model values (A).
{T(["Family","Candidates","Flagged possible","What it is (your part joined)"],[(f,NM['by_family'][f],poss.get(f.split(' ')[0],0),d) for f,d in zip(NM['by_family'],["aligned dielectric flakes in your organic matrices on the tower top path (magnets + organic + tower)","spacer or silicon face behind a prism face (optical layers + tower)","water or fluid as coolant and light guide in your hollow core","magnet-closed flood-gate plug and rotor-joint media (flood gate + magnets)","phase-change stores in a scaffold (fats, waxes, storage)","fibre-reinforced ice and PCM (your fibre-ice, pykrete principle)","natural-fill and aerogel covers (down, kapok, wool, foam glass)","fusible-alloy switch paste (reverse mode, activity signal)","gas mixes for gaps and sealed cases","powder and gel damping mounts"])])}
![new media](work-pool-2026-11-18/charts/p4_newmedia.png)

### 5a. Possibly patentable list (for counsel to screen; counsel decides, not us)
The 152 flagged variants are about **six distinct ideas**. The test used: two or more of your structures joined, removes a trade-off or does two jobs in one channel or goes beyond simple mixing, and is not a commodity family. Every one of them has known art nearby, listed.
{T(["Idea","Best variant (model values, A)","Known art nearby","Honest read"],[
("**TS-M03 shared coolant and data-light core** (your hollow core)","water core, nanoporous-silica wall: NA 0.57, 0.56 dB/mm, coolant 1,123 W unchanged","liquid-core waveguides (Teflon AF with water) are known","most tied to your claims (hollow core, light, coolant); limits length to about 1 mm for water unless a lower-loss liquid; sharing the tower core is not mapped"),
("**TS-M08 fusible-alloy switch paste** (reverse mode, activity signal)","Bi-Sn 138 C in soy-ester: k 0.38 cold to 3.5 hot (9.3x)","low-melt alloy TIMs are known","the switch tied to the tower's own activity heat is yours; shorts and aging unproven"),
("**TS-M02 TIR-safe spacer behind a prism face**","silicon face is safe behind any paste; on silica a 0.5 um MgF2 spacer keeps the bounce","low-index coatings and frustrated TIR are known optics","physics finding: a silica 45-degree face needs behind-index below 1.025, so pastes and liquids break it; the heat path that keeps the bounce is not mapped"),
("**TS-M04 magnet-closed flood-gate plug (MR fluid)**","holds 2,000 kPa across a 1 mm slot vs 200 kPa loop","MR and ferrofluid valves are known","as your flood gate with your shielding: not mapped; needs a magnet and shielding"),
("**TS-M01 field-aligned dielectric flakes on the top path**","aligned BN in paraffin: R 2.78 vs 3.23 mm2K/W; tower +0.3 percent (368 vs 367 W)","aligned BN and graphite composites are published","safety gain (no metal), almost no heat gain; needs a lab alignment test (break-even about 0.1)"),
("**TS-M06 fibre in your fibre-ice and PCM stores**","carbon fibre 5 vol percent in sodium acetate: 57x along the fibres","fibre-filled ice (pykrete) and carbon-graphite PCM composites are published","weakest of the six: known art is close; keep as trade secret unless counsel sees a hook")])}
### 5b. Trade-secret list
{NM['n']-sum(poss.values)} candidates stay trade-secret recipes: all TS-M05 stores (64, copper-foam and graphite-foam scaffolds are published art), all TS-M07 covers (165, aerogel with natural fibres), all TS-M09 gas mixes (18), all TS-M10 damping mounts (9), and the rest of TS-M01, TS-M04, TS-M06 and TS-M08. Recipes (ratios, sizes, cures) are **not** written in any filing draft by design; they stay under NDA and need-to-know. Per-recipe table: `work-pool-2026-11-18/results/newmedia.json`.
""")
# ---------------- 6 pool
A("## 6. The pool: all your words, parts and ideas, recombined and tiered\n")
A(f"""**Atoms:** {PO['atoms']['his_dated_log_entries']} dated entries ({PO['atoms']['mapped']} mapped to a part, 0 unmapped), 32 chip components, 9 CPU package pieces, 6 original filings (PPA-1 to PPA-6, 33 parts), {PO['atoms']['materials']} materials, 18 categories, 16 media slots, 10 rotor sets, 18 places, 3 tiers (C, M, P) and Gen-1, 2, 2.5.

**Joins (shuffling your words into every pair that makes sense):** 16 structures x 341 materials x 18 places = **{J['generated']:,}** joins (x3 tiers = {J['x3_tiers_C_M_P']:,}).
{T(["Result","Joins"],[("Blocked by the material screen (harm to parts or claims)",f"{J['blocked: material screen']:,}"),("Blocked: freezes or goes brittle in the place",f"{J['blocked: freezes or embrittles in the place']:,}"),("Blocked: melts or degrades in the place or slot",f"{J['blocked: melts or degrades in the place or slot']:,}"),("Blocked: not vacuum-safe",f"{J['blocked: not vacuum-safe']:,}"),("Pass the rules",f"{J['passes rules']:,}  (ok {PO['join_verdicts']['ok']:,}; conditional {PO['join_verdicts']['cond']:,})")])}
**What 'tested' means here:** a sweep or sim exists for the slot (all 16 do), not that each of the 60,071 joins was simulated. The best material per slot is what the sweeps found (table below). Joins in slots with only handbook rules (covers, shells) are marked A.

**Slot by slot, saved best vs best with the wider list:**
{T(["Slot","Before","After","Verdict"],[(k,v['old'],v['new'],v['verdict']) for k,v in PO['slots'].items])}
### Tier ladder, smallest to largest
Rule kept: the smallest piece is one latch cell on one optical lane; the largest is a campus or orbital block. Per tier the media pick is the same except where the size changes the answer:
{T(["Tier (smallest to largest)","Best medium choice (new pass)"],[("0 Single storage element on one lane","no medium; the bond layer is a small lever"),("1 to 2 Tile, tower, handheld (1 tower)","tungsten- or diamond-filled liquid-metal paste, graphite wrap, no boiling"),("3 to 4 Laptop, workstation, CPU package v2 (1, 2, 4 towers)","as above plus water loop; R134a-class boiling as the ceiling; mid-size gear pump (20 mm and up)"),("5 Fanless package (freed fan volume)","sodium acetate store in foam, gear or necklace pump with an open centre, covers by place"),("6 Tray or rack, 12 to 24 sites","water loop and pump; gas heat wheel only at 0.3 m and up; welded backbone"),("7 Campus, vacuum or orbital enclosure","solid conveyor with a liquid-metal film in vacuum; radiator is the limit (1.9 m2 per kW at 320 K, about 47 C); MLI foil"),("8 Quantum-rack control build (classical side only)","as 4 to 6; no qubit, no error correction, no fridge")])}
Per-component ladder (all 41 chip and package entries with their slots and best medium): `results/pool.json`, key `ladder`.
""")
# ---------------- 7 places
A("## 7. Places: the rest of the gaps (your 'run the rest')\n")
frm=PL["fire_min_mm"]["house-fire radiant, 30 min"]
A(f"""{T(["Hazard","Result (A where noted)","What to do","Residual: C / M / P"],[
("Lightning","Your optical links carry no current (induced 0 V on fibre). Weak spots: power lines, metal coolant pipes, data copper, radiator mast. Direct hit puts about 30 kA through the case.","Bonded Faraday case, rod, surge parts at the power entry, non-metal coolant hoses; fibre everywhere else","1.0 / 0.4 / 0.6 at a baseline site (E01)"),
("Fire and wildfire smoke","House-fire wall test (25 kW/m2, 30 min, implicit solver): foam glass, rock wool, geopolymer, pumice, calcium silicate and UHPC need 100 mm to keep the inside under 85 C; aerogel 50 mm; PIR, cellulose, kapok, down and wood fail. Smoke is conductive soot (100 to 1,000 ug/m3 loads filters 9 to 86 g/m2 a day).","Sealed case with an outside radiator in smoke zones; no natural fills on the fire side","0.5 / 0.25 / 0.3"),
("Flood and tsunami","1 m depth 9.8 kPa, 10 m 98 kPa; drag 3 to 111 kN/m2 at 2 to 12 m/s; debris 0.2 to 90 kJ. A sealed module with a foam fraction floats. **It runs cooler submerged** (water convection about 60x air); the risks are the seal, the power connection and silt.","Foam-glass cells, sealed case, watertight connector","0.5 / 0.3 / 0.25"),
("Hail and ice","25 mm hail 1 J, 50 mm 12 J; 2 to 3 mm aluminium radiator face or a hail screen above 50 mm. Freezing rain at 5 mm per hour needs about 460 W/m2 to stay ahead; a loaded radiator sheds 300 to 1,000 W/m2, so your reverse mode can clear ice in ordinary operation. 50 mm ice is 45 kg/m2.","Reverse mode routes waste heat to the cold face","0.5 / 0.25 / 0.35"),
("Biofouling (sea)","Slime film halves heat transfer in weeks (U ratio 0.55); barnacles 0.06 after a year in warm sea.","Copper-nickel 90/10 sheet (known, 0.1 mm/yr), hot flush (your reverse mode) or ultrasound (your sound words)","0 at non-marine sites"),
("Single-event upsets and radiation","Space and Moon rates are 500 to 2,000 times sea level (class estimates A, 10x range). Uncorrectable events per tower per year: space C-tier 3,232 vs private-tier 32 with ECC and scrubbing. **Total dose, not upsets, is the Moon, GEO and Jupiter killer**; your optical latch has no radiation data.","ECC and scrubbing by tier; regolith or water shielding; beam time is the test","see place matrix")])}
**Lab-data gaps (what to measure first):** side-wrap contact conductance; boiling heat transfer in a 50 by 150 um cavity for the chosen fluid; the vapour-flow limit; alignment of aligned flakes; the latch cell under proton or heavy-ion beam (a service); liquid-core light loss at 1,310 nm (spectrometer on 5 mm of liquid); outgassing of pastes, gels and waxes near optics (QCM test); pump efficiency of a mm-scale pump; bearing wear and contact resistance. Full table: `places_rest.json`, key `lab_gaps`; per-place and per-tier matrix: key `hazard_matrix`.
""")
# ---------------- 8 keys
A("## 8. Keys, locks and clocks (your Q35 to Q46 answers, run)\n")
A("""Your numbering: 15 is Q35, 16 is Q36, and so on to 6 as Q46 (from the second digit you could see). Your answers: all and combos; no particular order; mesh, weld, lock like a junk boat; both and combos; the bearing-touch uses; both separate and combined; no rotors may be best but tests are needed; layered and staggered.\n""")
A(f"""### 8a. Centre gear with radiating gears (sun and planets), optimal numbers
- **Most planets that fit** with the 2-tooth clearance rule (second formula agrees): sun 12 with planets 12 fits **5** (six only touch with zero clearance); sun 30 / planet 10: 10; sun 60 / planet 10: 18; sun 120 / planet 10: 33.
- **Pumping per footprint volume grows with N** (Chart 5). Unrestricted, the sweep prefers many tiny planets (sun 120 / planet 8 / 40 planets: 1.96), but that is hard to build. **Practical best** (planet at least 12 teeth, at most 8 planets): sun 30 / planet 12 / 8 planets, 0.57, about **9x a single pair**; with a ring gear around it (assembly rule), sun 36 / planet 12 / 8 planets, 0.56. Planet-to-sun ratio 2.5 to 3.
- **What it meets:** the water loop needs 43 mL/s at 200 kPa; one pair with a 20 mm sun, 12 teeth, 3,000 rpm gives 44.5 mL/s, so a 20 mm star set meets it with room (meshes are in parallel). **Caveat:** that is displacement times a 0.85 volumetric efficiency; the earlier leakage-based pump sim needs a tooth gap of 10 um or less at 3,000 rpm to hold that, and found only about 1 mL/s at 10 mm, so the 20 mm size is the smallest that can work and the gap is a lab test.
- **Heat through the meshes:** the film path carries less than a same-section copper bar below 30 mm (0.12 at 3 mm, 0.37 at 10, 0.99 at 30) and beats it only from 100 mm (2.4x) up to 4x at 300 mm. A weld is better still. Rotation is not a heat pipe.
- **Timing:** N planets give N phase-locked outputs at a fixed ratio; phase error is the backlash (about 20 um) over the radius.
![gears](work-pool-2026-11-18/charts/p5_gears.png)

### 8b. Open centre with smaller gears round the edge
- **Necklace of N gears** (N must be even to mesh in one plane): open centre 1.3 percent at N=4, 7.8 at 6, 15.8 at 8, 30 at 12, **41 at 16**, 49 at 20, 55 at 24. Each mesh is a stage: pressure adds (40 kPa per stage, 6 stages meet 200 kPa) but flow stays that of one stage (3.6 mL/s for a 12 mm, 16-tooth gear at 1,500 rpm; 43 needed), so a necklace is a **pressure** pump with an open centre for a light or coolant shaft.
- **Ring with planets and no sun:** up to 64 percent open centre (ring 90 teeth, planet 8 teeth, 2 to 3 planets).
- **Odd counts lock up** in one plane (triangle, pentagon); fix: different heights with no teeth, or a sun gear. Same finding as the earlier overlap pass.
- **More parts and patterns tested:** star of stars, double sun with shared planets, Ravigneaux-like, grid, sun plus necklace (17 patterns in all; table in `keys_gears.json`).

### 8c. Joining like a junk boat: mesh, weld, lock, ride along
{T(["Join","Heat W/K (50 mm2 area, 5 mm)","Power","Data and light","Timing","Rides"],[(j['join'],j['heat_W_per_K'] if j['heat_W_per_K'] is not None else '0.01 to 0.07 (bearing)',j['power_note'] if j['power_mohm'] in (None,) else (str(j['power_mohm'])+' mohm; '+j['power_note'] if isinstance(j['power_mohm'],(int,float)) else j['power_mohm']),j['data']+(f"; light loss {j['light_dB']} dB" if j['light_dB'] is not None else ''),j['timing'],j['rides']) for j in KG['junk_boat_joins']])}
**Verdict:** {KG['junk_boat_verdict']}

### 8d. Touching bearing parts as carriers (Q40)
{T(["Ball","Load","Contact radius um","Heat W/K","Capacitor pF","Impedance at 1 GHz, ohm"],[(r['ball_mm'],r['load_N'],r['a_um'],r['G_heat_W_per_K'],r['C_pF'],r['Z_at_1GHz_ohm']) for r in KG['bearing_table']])}
- **Heat:** {KG['bearing_verdict']['heat']}
- **Power:** {KG['bearing_verdict']['power']}
- **Data:** {KG['bearing_verdict']['data']}
- **Light:** {KG['bearing_verdict']['light']}
- **Best use:** {KG['bearing_verdict']['best_use']}
![bearing](work-pool-2026-11-18/charts/p7_bearing.png)

### 8e. What each rotor set carries, all combos, and no rotors (Q35, Q36, Q38, Q39, Q43)
{KG['carry_combos_n']} combinations of 1, 2 or 3 sets were scored on six carried items (scores are judged from the sims, A). **Best single: the welded backbone. Best pair: escapement clock + welded backbone. Best triple: sun-with-planets pump + escapement clock + welded backbone.** Placements: {KG['placement_cells_fit']} of {KG['placement_cells_total']} set-and-place cells fit (tower top, hollow core, hub tile, freed fan volume, base cold plate, tray, space radiator, flood-gate position); the open-centre sets go in the hollow core or the fan volume.
![carry](work-pool-2026-11-18/charts/p6_carry.png)
**Size bands (Q39):** micro (0.1 to 3 mm): apertures, regulators, indexing, lock codes; mid (10 to 30 mm): pumps (meets 43 mL/s), magnetic pairs, escapement, flood-gate plugs; macro (0.1 to 1 m): heat wheel (353 W per 20 K at 0.3 m), conveyor, campus pumps. **Combined:** micro apertures + mid pump + macro wheel in one system is allowed, one job per band.

**No rotors could be best (Q43): yes for most jobs.** The no-rotor baseline wins or ties for: heat (weld), burst gating (MEMS or electro-optic shutter), the clock rate (quartz or MEMS), key codes (electronic lock), sealed electrical power (inductive coupling), heat across a joint (weld wins 10 to 1,000x). Rotors win for: coolant flow per volume at mid size, unpowered air-gapped locks, and torque into a sealed case (magnetic gear). **Tests needed:** bench gear pump at 200 kPa (efficiency and flow), bearing life at one rpm and load, aperture-stack window jitter with an encoder lock, magnetic-gear pull-out torque, thermal conductance of a meshed pair at 10 mm and 100 mm. For vacuum places (Q43): dry-film (MoS2) rubbing parts for slow indexing, contactless bearings for anything that turns for years, **balance wheel, not pendulum** (pendulum fails in orbit and is weak on the Moon).

### 8f. Clock: mechanical, MEMS, quartz and combinations (Q41)
{T(["Reference","Stability per day","Power, W","Zero g","Role"],[(c['ref'],f"{c['df_day']:.0e}",c['power_W'],'yes' if c['zero_g'] else 'no',c['notes']) for c in CS['clocks']])}
**Verdict:** {CS['clock_verdict']}

### 8g. Space: gas wheel, sealed carrier and your other things (Q42)
{T(["Wheel size","Gas wheel W per 20 K (fan W)","Solid conveyor W per 20 K","Copper bar W per 20 K","Sealed vessel mass 1 atm, kg"],[(r['D_m'],f"{r['gas_wheel_Q20_W']:.0f} ({r['gas_wheel_fan_W']:.2f})",r['solid_conveyor_Q20_W'] if r['solid_conveyor_Q20_W'] else 'n/a',r['copper_bar_Q20_W'],r['gas_vessel_mass_kg_1atm']) for r in CS['space_carrier']])}
**Verdict:** {CS['space_verdict']}

### 8h. Pump efficiency, both ways (Q44)
The pump cap is 10 W per tower. Two readings: keep 10 W as hydraulic power (the saved one), or treat 10 W as the electric input so the hydraulic cap is 10 x efficiency.
{T(["Pump efficiency","Cap reading","Water","Water + glycol","R1233 class","Silicone oil","HFE"],[(p['eta'],p['mode'],p['water'],p['pgw'],p['r1233'],p['siloil'],p['hfe']) for p in KG['pump_eta']])}
**Result:** at the electrical reading the water class drops 18 percent at efficiency 0.25 (917 vs 1,123 W) and 0 percent at 1.0; dielectrics move 5 to 17 percent. The saved numbers hold as the best case.

### 8i. Layered, staggered and master keys (Q45)
{T(["Pins","Depths","System","Key space","Chance a random key opens"],[(l['pins'],l['depths'],l['system'],f"{l['keyspace']:,}",f"{l['p_random_key_opens']:.1e}") for l in KG['lock_levels'] if l['pins'] in (6,10)])}
{KG['lock_staggered']} **Yes to layered and staggered; no to multi-layer-for-its-own-sake:** one layer is cheapest and weakest; two staggered layers is the sweet spot for master-key and tamper levels (K32).
""")
# ---------------- 9 final rerun
A("## 9. Nature's libraries: trees, plants, roots, fungi and helices from all life (your 7:35 AM ask)\n")
A(BIOSUM)
A("## 10. Final rerun: improvements anywhere (your 6:53 AM ask)\n")
A("Every headline number was rerun with the wider materials and the new media. **Honest tally: 1 safety trade (safe boiling fluid), 2 small gains (aligned dielectric paste +0.3 percent heat, tungsten paste at one-sixtieth the cost), 1 pumping gain (star pump about 9x per volume at mid size), 1 new option (open centre), 4 candidates for counsel (TS-M03, TS-M02, TS-M08, TS-M04), the rest unchanged.** Nothing improved the tower numbers by more than a fraction of a percent except the graphite-contact quality, which is a lab test, not a design change.\n")
A(T(["Area","Item","Before","After","Verdict","Kind","Source"],[(r['area'],r['item'],r['before'],r['after'],r['verdict'],r['kind'],r['src']) for r in FR]))
# ---------------- 10 checks
A("## 11. Checks and rechecks\n")
A(f"**{CK['passed']} of {CK['n']} checks pass.** The checks: registry count (125 + 216 = 341, ids unique, no zero-property material), screen covers every material once, no 'ok' inside-tower material has high outgassing, corrosion, water uptake or rot, pool join arithmetic (16 x 341 x 18 = 98,208 and the partition adds up), planet count by a second formula, odd rings lock up, Hertz contact radius reproduced independently, optical joint loss physics, pump pressure scaling, pump efficiency monotone, R134a boiling = tornado base (3,162 W), water boiling invalid in 150 um cavities, no boiling result above its vapour cap, new-media scores within 0 to 1 and each with a known-art note, TIR threshold (silica needs index below 1.025), water absorption at 1,310 nm, flood cooling bonus, combustibles fail the wall test, tornado direction, clock and gas-wheel arithmetic.\n")
A("""**Corrections made during this pass (all disclosed):** (1) [REDACTED media A] corrosion rating lowered from severe to mild (conditional, not excluded); (2) two-phase fluids with a vapour cap under 300 W are zeroed (water boiling invalid); (3) the tornado side-wrap direction was inverted and was fixed; (4) the first fire simulation was too slow and unstable and was replaced by an implicit solver; (5) the unfair copper-bar comparison for the star heat path was replaced by a bar of the planets' cross-section (the star's 3.6x 'win' at 10 mm became a 0.37 loss); (6) the bearing heat estimate was too high (0.1 to 0.3 W/K) and is now computed (0.01 to 0.07); (7) registry count: the audit added 216 materials (an earlier note said 215), total 341; (8) the media and new-media sweeps were rerun after the final screen so all numbers use the same 341 screen.
**Still open, not checked:** all handbook-class values (A) need lab data; boiling bands, alignment efficiency, light loss and radiation data are the largest. The single-event upset and ECC numbers are class estimates with a 10x range; fire, flood and hail use public typical values.
""")
# ---------------- 11 the vs optional, counsel
A("## 12. What is yours, what is not, and for counsel\n")
A(T(["Item","Whose","Note"],[
("Memory tower, TwinPath, HoldGate, latch gating, activity signal, package","yours","claims 1-14 area; unchanged"),
("Hollow core, optical layers, prism faces, reverse mode, flood gate, magnets and shielding, sun-with-planets and open-centre words, junk-boat joining, fibre-ice, foam-glass hull, down and organic materials","yours (words and parts)","new-media joins tag these hosts"),
("Graphite sheet material","not yours (standard)","a use may be claimable; counsel"),
("Graphite wrap sized 50 to 100 um as the main side path","optional-derived, from your tower","inventorship question for counsel"),
("R134a-class safe fluid","not yours (standard refrigerant)","a safer pick, not an invention"),
("Counsel items","-","(1) hazard review of ammonia and propane; (2) refrigerant GWP and PFAS rules; (3) does filing now with core and qubits open hurt later filings; (4) the six new-media ideas against known art; (5) TwinPath against qubit-converter art; (6) export items; (7) inventorship of the analysis-derived uses; (8) which gears, pumps and rotary joints are claimable (Q46: yes, later, only with your OK)")]))
A("Nothing was sent to counsel. Nothing was filed. Nuclear stays separate. HoldGate and TwinPath stay classical. Military stays generic and held for counsel.\n")
# ---------------- 12 questions
A("## 13. New questions (from Q47), written as problems\n")
A("""Answer any, in any order, in your own words; whatever you write is logged word for word with the date. Q1 to Q46 are in `CPU-OPEN-PROBLEMS-2026-11-18.md`; Q67 to Q73 (nature libraries) are at the end of `BIOMIMETIC-LIBRARIES-2026-11-18.md` (Q1 to Q9f are the CPU and qubit problems from Section 1).

**47. Provisional or keep inventing.** The core and qubits are open. How would you decide: file the package now and invent the core later, or invent a core first?
**48. Safe boiling fluid.** Your ceiling classes lose 25 percent with a safe fluid. How much heat per tower do you actually need from the ceiling, so we know if the safe fluid is enough?
**49. Side wrap.** Contact quality of the graphite wrap moves the near-term number most. What is your own way to make the tower sides carry heat better than a graphite sheet?
**50. Shared coolant and light core.** If the same hollow core carried both coolant and data light, what liquid would you put in it and how long would it be?
**51. Prism face.** A silica prism face leaks light into any paste behind it; silicon doesn't. Which would you choose for each layer, or what would you put behind the face?
**52. Switch paste.** Should a paste insulate when the tower is cool and conduct when it is hot? What would trigger it in your design: the tower's own heat, the activity signal, or something else?
**53. Which new-media ideas.** Of the six (TS-M03, TS-M08, TS-M02, TS-M04, TS-M01, TS-M06), which do you want in your drafts, which stay trade secret, and which do you drop?
**54. Open centre.** What should go through the open centre of a necklace or ring: light, coolant, a shaft, or nothing?
**55. Star pump.** A 20 mm sun with 8 planets meets the water loop's flow. Do you want that as the default pump, and where does it go: hollow core, freed fan volume, or base?
**56. Rotation scope.** Welded paths beat rotors for heat, power, data and light. Which job do you want to keep rotation for: pumping, timing, indexing and key codes, or sealed torque?
**57. Clock.** The mechanical set can't set the rate. Do you want it as a phase-locked fan-out with a quartz or MEMS master, or dropped?
**58. Space carrier.** In orbit, do you want the solid conveyor with a liquid-metal film, or a sealed gas wheel, or neither?
**59. Pump efficiency.** Which efficiency do you want for the near-term numbers: 0.25, 0.5 or 1.0, and is the 10 W cap hydraulic or electric?
**60. Fire zones.** Natural fills burn and rot. Do you want a rule that natural fills are never used on the fire side or inside the tower?
**61. Sea sites.** For biofouling, do you want copper-nickel sheet, hot flush from your reverse mode, ultrasound, or a mix?
**62. First lab tests.** Which of these do you want first: side-wrap contact, boiling in a 50 by 150 um cavity, alignment of aligned flakes, latch cell in a radiation beam, or liquid-core light loss?
**63. The core.** What is the smallest set of instructions your chip would need, and how would your two-path lane say which one it is? (Problem C-decode.)
**64. The math unit.** How would your difference test and unequal paths add two numbers and carry? (Problem C-ALU.)
**65. A qubit.** What would hold a 0 and a 1 at once without being disturbed, using something of yours or something new? (Problems C-qubit and C-errors.)
**66. The cold stage.** How would you make cooling near absolute zero smaller or cheaper with one thing from your pool? (Problem C-fridge.)
""")
A(f"\nPrivate; not a filing; not legal advice. Files: `work-pool-2026-11-18/` (scripts, results, charts). Written {TS}.\n")
out=FS/"FULL-REPORT-POOL-2026-11-18.md"; out.write_text("\n".join(md),encoding="utf-8"); print(out, out.stat.st_size)
