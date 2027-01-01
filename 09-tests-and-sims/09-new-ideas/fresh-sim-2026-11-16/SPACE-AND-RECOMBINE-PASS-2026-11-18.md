# SPACE, SIZE AND RECOMBINE PASS — 18 Nov 2026  — PRIVATE

[Chat quote omitted]

Every idea here stays the. Items I found by testing are tagged **optional-found option** and become the only when selection open them. Nothing was filed, sent, paid or contacted. No drawings, claims or market work.

## A. Order of work, and the request checklist

**Order requested for : content, sims, tests and checks, rechecks and fixes, then the report.** What happened:

1. **Content first.** `content.py` lists 32 components with every count, size, shape, material and position option, plus 14 climates, 7 extra places, lines, generations and tiers, all from the words and drafts. No number was computed in it.
2. **Then sims.** Written after the content was final. One test call to load the model ran earlier, and nothing from it was used.
3. **Then tests, math, physics and quantum checks** (`checks_phys.py`).
4. **Then stringent rechecks and fixes.** Two sims were re-run after a fix, and the final results used the re-runs: part 1 (a label bug in the package-edge table and a knob flag) and the part 2 environment step (one cooling mode per place, applied to all three lines, so C <= M <= P is comparable).
5. **Then this pass, the full report with charts, and the rebuilt questions.**
No content changed after the sims ran, so no sim was invalidated.

**Request checklist (the words, where each was done):**

| The words | Where done |
|---|---|
| 12:58 "check every component for optimal amounts" | Part B (all 32 components), counts column and optimum column. |
| "sizes" | Part B, Part C (endpoint, tile, edge, slot, shaft ledgers). |
| "in all shapes and mats" | Part B; shape sims (12 shapes, hollow core sweep) in Part C; materials from the saved §23.17 and §23.18 screens (no new materials sim). |
| "in every position and placement" | Part B position column; Part D (latch positions); package edge packing in Part C. |
| "one or more latches or holdgates etc" | Part D. |
| "" | Part C, with the honest limits. |
| "" | Part E. |
| "" | Part F (ladder, level 0 to 7). |
| "" | Part F (best per tier, Gen-1 and Gen-2 sims, Gen-2.5 to Gen-4 saved projections). |
| "" | Part F choices N1 to N12. |
| "All and any combos" | Part G. |
| "save my always mine instruction" | Already saved (memory and every doc). Restated here. |
| 12:59 "Then ask questions again" | `CPU-OPEN-PROBLEMS-2026-11-18.md`, rebuilt. |
| 12:59 "" | Part H and `FULL-REPORT-2026-11-18.md` with PDF. |
| 1:01 "Reread ... restart ... " | This part A. |
| 1:06 "When all done ... redo all inventions" | Logged verbatim. Not started. Waits for the parent's go. |


## B. Every component: options, then the optimum

**B1. Options (content, written first).** Source codes follow `content.py`. Basis W = the words, D = the drafts, A = assumption.

| ID | Level | Component | Count options | Size | Shape | Material | Position | How decided |
|---|---|---|---|---|---|---|---|---|
| K01 | 0 | HoldGate latch cell | 1 per lane (receiving end) / 2 per lane (both ends, 'two-way') / k per lane inside the tower / 1 per group of g lanes / 1 per tile (hub) | cell area per latch (not in the drafts: A); energy 0.005 pJ/b (D); hold time = until the value changes | electronic hold-until-change cell is what the sims model; optical latch, photonic SRAM, photoswitchable cell, phase-change cell named, not modelled | silicon (modelled); optical or phase-change materials (named only) | top of stack, along the sides, receiving end, sending end, both ends, hub tile, inside the tower every m layers, per layer | SIM-L1 SIM-L2 SIM-L3 SAVED:base_v6 choice 3 |
| K02 | 0 | TwinPath path pair (short path for the common value, long path for the other) | 1 pair per lane; pair on the base lane only / inside the tile only / both (continues to the latch) | long-path extra length sets the delay (CONCEPT §6.2); bounces add delay without more length | straight, folded, bounced; flip variant | glass ion-exchange waveguide, silicon nitride, polymer (named) | base lane, inside tile, in the tower layers | SAVED:base_v6 choice 2 (lane+tile best) SIM-T1 |
| K03 | 0 | Path selector / switch | 1 per layer per colour (prism) / 1 per lane (gate) / none (non-prism steering) | prism split angle and face; TFLN thickness (CONCEPT §11.1) | prism; polarization; movable lens; path length; sound | lithium niobate, silicon nitride, mirror coat, silicon face | in the layer, in the shaft, at the edge, mid-elevator then edges | SAVED:location_screen (3.4% to +3.8%) SAVED:angle_screen |
| K04 | 0 | Modulator and receiver pair | 1 per lane | ring or EAM size sets the lane pitch (40/30/20 µm today/near/ceiling) | ring, EAM, Mach-Zehnder (named) | silicon photonics | in the endpoint tile (receive-and-send) | SIM-E1 SAVED:base_v6 |
| K05 | 0 | Light source | 1 shared comb per tray/rack plus 1 SOA booster per lane; or LED base; gas laser or pure light named | laser W per lane follows the loss budget (8.54 dB, D) | comb, LED, gas laser (named), fibre to the base | III-V comb, GaN LED (Ga import risk), QD laser (named) | off-stack (tray/rack shelf), at the base edge by fibre, in the stack (not preferred) | SAVED:led_screen SAVED:base_v6 SIM-G1 |
| K06 | 0 | Laser gate (change-only light) | 1 per lane (SOA) or 1 per group of g lanes (shared) or whole-comb gate when the stack is idle | gate window 32 bits at ~1 ns (D); one window early (claim 21) | SOA, EOM, MEMS shutter, source modulation | SOA, TFLN, MEMS | at the lane, at the comb, at the tray | SIM-G1 SAVED:gating.py (§23.15) |
| K07 | 0 | Shutters and the cycling element (eye-test machine) | 1 cycler per tower / per tile / per package; N lens strengths | not given in the words or drafts | wheel of lenses/filters; MEMS; flip mirrors (A) | glass, MEMS silicon | at the base lane, at the layer, at the edge | OPEN (no model, no sizes in drafts) |
| K08 | 0 | Waveguide | shaft: ceil(bits per tower / colours) waveguides; edge: same; 1 lane up to 16,384 bits | shaft pitch 25 µm; edge pitch no tighter than 69.4 µm (D) | straight, serpentine, hollow-core vertical (published art K1) | glass ion-exchange 0.034 dB/cm, SiN, polymer, hollow core | central shaft, edge ring, in the base glass | MATH-F1 MATH-F2 |
| K09 | 0 | Prism and angles | 1 per layer (split) plus 1 transition prism shaft-to-edge | split angle, TIR margin, turn angle | wedge, two-reflection turn | LN, SiN, mirror-coated | in the layer, in the shaft, at the edge | SAVED:angle_screen SAVED:location_screen |
| K10 | 0 | Colour (wavelength) per layer | 16 / 32 / 64 / 128 colours (family uses 16 to 128) | 100 GHz grid; 32 colours per waveguide in §23.14 | per-layer colour tap | comb lines | per layer | SAVED:ceiling_v4 (lam 128 base_lam) MATH-F1 |
| K11 | 3 | Tower height (layers) | 4 / 8 / 12 / 16 layers (16 is the model); taller = Gen-3 'in-tower latches' | layer 50-100 µm class (A) | stack | DRAM dies, hybrid bond | vertical | SIM-L3 SAVED:gen34_cmp_projection |
| K12 | 3 | Tower column footprint and width | 1 to 48 towers; 1 lane to 16,384 bits per tower | 121 mm² column inside a 12.8×11 mm (140.8 mm²) HBM4-class top | square, 4:1 rectangle, golden 1.618, golden², hexagon / honeycomb, egg 2:1 and 1.3:1, nautilus, hollow 4:1 c20, ribbed core | silicon DRAM, glass, ceramic carrier (named) | beside the GPU, on top over a cooling die, around | MATH-F2 SAVED:shapes (ranked tower planforms) SAVED:a7 a13 |
| K13 | 3 | Hollow core | 0 or 1 core per tower; up to 5 uses at once | bore fraction of the 121 mm² column (A) | core with axial ribs, not pins; oval | glass, ceramic, copper wires/filaments | center of the column; shaft inside | SAVED:shapes (hollow 4:1 c20 14,794.8 TB/s) MATH-F3 |
| K14 | 3 | Heat parts inside the tower | TIM 1 layer; side foil 2 sides; microchannels in the top die; interlayer cavities every 4 dies; thermal vias | pins 30% silicon; cavity 150 µm (D) | pin-fin in-line circular, egg micropillars, leaf-vein channels, oval pins | liquid-metal TIM, graphite or diamond foil, cubic BAs, BN or AlN filler, copper, PCM | top, sides, between dies, base | SAVED:prism_materials (C1 278 W, C2 425 W, C3 658 W) |
| K15 | 2 | Endpoint tile | tiles of about 50 mm²; 15% to 50% of the GPU underside | pitch 40 / 30 / 20 µm | square site grid; hex lattice (0% gain on file) | silicon photonic, known-good-tested | under the GPU and under each memory die | SIM-E1 SAVED:upgrade_pitch20 |
| K16 | 2 | Hub tile (activity signal) | 1 per tile group; sends the latch-change count to power and cooling | 0.5 to 2 W per package (D) | small tile | silicon | with the receiving-end latches | SAVED:base_v6 choice 3 |
| K17 | 4 | Base core | glass core B2 (recommended); bridge B0opt; big silicon B1 | panel 510×515 mm; 10-15 cm routes | flat panel | glass, glass-ceramic, ceramic | under the package | SAVED:base_v6 options |
| K18 | 4 | Package: towers around / on top / sites | around 8 / 12 / 16 sites; on top 0 / 4 / 8 / 12 (needs a cooling die) | tower edge 11 mm (12.8 mm other way); GPU die about 800 mm² | tower orientation along the die edge | n/a | around the GPU, over a microfluidic cooling die | MATH-P1 SAVED:placement (§23.16) |
| K19 | 5 | Pump (heat plus electric hybrid) | 1 per package / per tray / per rack; 0 to 2 assist pumps | flow set by W per tower | nautilus coolant path; magnetic-bearing or MHD (named) | copper, ceramic, magnetic fluid | at the loop, at the radiator, at the base | SAVED:hot_tower_screen nautilus_pd_and_gate_bounds MATH-H1 |
| K20 | 5 | Flood gate (gravity valve; gas, liquid, solid, powder) | 1 per loop branch / per tower / none | not given | gravity gate; nautilus bound on file | copper, ceramic; fluids: water, glycol, dielectric, powders | at the manifold, at the tower inlet | SAVED:nautilus_pd_and_gate_bounds OPEN (counts) |
| K21 | 5 | Coolant path, cold plate, manifold | 1 loop per package; leaf-vein / Murray manifold; cross-loops | oval pin aspect ladder (D) | leaf vein (pumping 0.744 vs H-tree), H-tree, nautilus | copper, silicon, glass | base cold plate, in-tower channels | SAVED:shapes nature |
| K22 | 5 | Heat store, battery, heat reuse | 0 to N stores; reverse mode (run hot, store the heat) | not given | tallow Earth store, fibre-ice cold store (A9 concept only), PCM pocket | paraffin, metal PCM, water, tallow | at the top piece, at the loop, at the rack | SAVED:reverse_cover_screen SAVED:prism_heatreuse |
| K23 | 5 | Magnets, shielding, spinning parts | 4 uses; shielding layers 0 to 3 | not given | ring, plate | mu-metal, ferrite, copper | around lasers, around pumps | SAVED:magnets screen OPEN (sizes) |
| K24 | 5 | Sound and vibration helpers | 0 or 1 per tower or tray | not given | piezo part (adopted species) | piezo ceramic | at the cold plate, at the tower | SAVED:acoustic_screen |
| K25 | 5 | Covers, insulation, foil, powders | 0 to 3 layers | blanket thickness (A) | blanket, foil, powder fill, shell powder | space foil, aerogel, volcanic glass, crushed shell, graphite foil | outside the tower, outside the enclosure | SAVED:reverse_cover_screen |
| K26 | 5 | Power parts (IVR, bus, outlets) | 800 V DC to 12 V to core; IVR in the base | IVR 5x vertical power density (D) | n/a | GaN or SiC power stages (Ga export risk) | next to the package, in the base | SAVED:base_v6 power |
| K27 | 5 | Fan and the freed space | 0 fans; freed volume used for other parts | freed volume (A) | n/a | n/a | where the fan was | MATH-V1 OPEN |
| K28 | 6 | Tray, rack, campus | 12 to 24 sites per rack; tray combs plus rack backup laser; CDU | 1 MW rack example | n/a | n/a | rack, tray, campus loop | SAVED:cmp_rack_x |
| K29 | 7 | Radiator and vacuum parts | area per package; variable emissivity; heat pump to a hotter radiator | area from Stefan-Boltzmann | flat panel, two-sided | high-emissivity ceramic, coatings | space-facing | SIM-R1 SAVED:radiator_screen |
| K30 | 7 | Enclosure | sealed dry N2, vacuum, hermetic ceramic, immersion (single-phase) | wall load 0.1 MPa class under vacuum | box, sphere (A) | ceramic, metal, glass | at the site | SAVED:vacuum_screen |
| K31 | 1 | Spare lanes and reroute | 0% / 5% / 20% spare lanes (Military 20%) | spare area comes out of the tile | partly-failed tower as a lower tier (A6 pick) | n/a | in the tile and the column | SIM-E1 SAVED:a7 |
| K32 | 1 | Special variants (cryo, rad-hard, tamper) | 1 variant each | not given | n/a | n/a | tile, path | OPEN (D-basis only; export flags) |


**B2. Optimum and verdict (after the sims).**

| ID | Component | Optimum |
|---|---|---|
| K01 | HoldGate latch cell | **1 latch per lane at the receiving end, plus 1 hub tile per tile group.** Two per lane (both ends) never beat it at its own best settings in the 12 Private cells and lose up to 20.7% (Gen-2|Best|T4 Hyperscale). Extra latch sets inside the tower fit the heat margin (at least 10 full-width sets per tower on the P line, median 103); each costs 0.005 pJ/b, so energy, not heat, limits the count. Keep two-way for the rugged / space line. |
| K02 | TwinPath path pair (short path for the common value, long path for the other) | **TwinPath on the base lane and inside the tile (one pair continues to the latch).** Best or tied in every saved cell (BASE-v6 choice 2). Lane-only loses up to 23%, tile-only up to 52%. |
| K03 | Path selector / switch | **Hybrid shaft to edge** stays the reference. Saved screen: prism in the layer -3.4%, edge only -1.4%, shaft only +1.0 to +3.8% only if the columns fit (they do not). |
| K04 | Modulator and receiver pair | **1 per lane; 20 um endpoint pitch at the ceiling.** Saved: Gen-2 Best T4 15,286 TB/s at 20 um against 14,754 at 30 um (+3.6%). |
| K05 | Light source | **One shared comb plus one booster per lane.** LED base costs 18% (Gen-1 today) and 85% (Gen-2 near). Saved. |
| K06 | Laser gate (change-only light) | **One gate per lane.** Bursty traffic at 10% activity keeps 30% of the ungated laser power; random traffic saves only 0.3% and costs more than it saves above 25% activity. A shared gate for a group of lanes only helps if lanes change together (not measured). |
| K07 | Shutters and the cycling element (eye-test machine) | **No optimum can be computed.** No sizes or counts exist in the words or drafts. Problem for the owner (Q10). |
| K08 | Waveguide | **Spread waveguides evenly over the whole edge (0% unused edge).** Pitch is set by the width, not by a fixed grid. Tightest of the 36 builds still has 4.9% spare pitch over the 69.4 um rule; median 71.8%. A 52-waveguide shaft is 14.3 mm2 = 11.8% of the silicon. |
| K09 | Prism and angles | **Same as K03.** |
| K10 | Colour (wavelength) per layer | **64 to 128 colours at the ceiling** (saved ceiling_v4 knobs). Per-layer taps are known art (K1). |
| K11 | Tower height (layers) | **16 layers modelled.** Taller needs in-tower re-timing: with 32 layers and 1 re-timing latch the per-hop timing spread can be up to 1.62 ps with 1 re-timing latch against 1.14 ps with none (3-sigma rule, A). |
| K12 | Tower column footprint and width | **Best by speed: hollow 4:1 core 30% (14,942.2 TB/s). Best per mm2: rect8 8:1.** Only the square (11 x 11) and the slot-fill hollow fit the 12.8 x 11 mm HBM4-class slot; the 4:1 and 8:1 outlines (and 20% / 30% cores) need more footprint. The plain-square and slot-fill rows are the fair comparison inside the slot (+7.9% for the slot-fill core). See the shape table. |
| K13 | Hollow core | **Core near 50% of outer area is best by speed (15,237.1 TB/s); 0% is best per mm2.** In the model more core is always a little faster (more cooled wall) but the outer area grows from 121 to 242 mm2, so speed per mm2 falls. Steps are quantised (30% and 35% tie). See Chart 7. |
| K14 | Heat parts inside the tower | **Today: liquid-metal TIM + graphite or diamond side foil (278 W per tower). Near: add microchannels in the top die (425 W). Future: interlayer cavities (658 W).** Saved §23.17. |
| K15 | Endpoint tile | **Size the area to need: one fraction per line.** The saved allocation leaves a median 19.2% of the allocated area unused, 13 builds too small. Tile ladder 6.25 mm2 leaves 4.1% round-up extra area against 42.3% at 50 mm2. |
| K16 | Hub tile (activity signal) | **1 hub tile per tile group**, 0.5 W (T1, T2) or 2.0 W (T3, T4). Same speed as no hub (saved). |
| K17 | Base core | **B2 glass core with silicon endpoint tiles** (saved base-v6 recommendation). Bridge B0opt is the cost-cap tier; big silicon B1 costs 34% speed. |
| K18 | Package: towers around / on top / sites | **8 or 12 around, 0 on top without a cooling die.** Edge rule: long edge 2 towers (2 turned 12.8 mm, 0 turned 11 mm): leftover 4.2 mm = 13.6%; short edge 2 towers (1 turned 12.8 mm, 1 turned 11 mm): leftover 1.2 mm = 4.6%. |
| K19 | Pump (heat plus electric hybrid) | **1 pump per package or tray, hybrid heat plus power.** Saved nautilus and pump bounds. Counts above 1 not modelled. |
| K20 | Flood gate (gravity valve; gas, liquid, solid, powder) | **No optimum.** Gate counts and sizes not in the words. Problem for the owner (Q10). |
| K21 | Coolant path, cold plate, manifold | **Leaf-vein / Murray manifold with cross-loops; longer oval pins in the base cold plate.** Saved nature screen (pumping 0.744 vs H-tree). |
| K22 | Heat store, battery, heat reuse | **Heat store sized to the burst, not the peak.** Saved radiator_screen predicted-store numbers. Heat-to-power at chip temperature is tiny. |
| K23 | Magnets, shielding, spinning parts | **No optimum.** Sizes not in the drafts. Problem for the owner (Q10). |
| K24 | Sound and vibration helpers | **0 or 1 per tower.** Saved acoustic screen shows no big gain. |
| K25 | Covers, insulation, foil, powders | **Foil blankets and powder covers help hot / space builds only.** Saved reverse_cover_screen. |
| K26 | Power parts (IVR, bus, outlets) | **800 V DC to 12 V to core, IVR in the base.** Saved base-v6. |
| K27 | Fan and the freed space | **No optimum.** The freed fan volume is not measured. Problem for the owner (Q10). |
| K28 | Tray, rack, campus | **12-site rack beats 16-site per kW** (16.8x vs 13.9x, saved). |
| K29 | Radiator and vacuum parts | **Radiator area at 45 C, e 0.9, two-sided:** about 1.12 m2 per kW. Gen-2 ceiling package (P, 45 C loop): 72.5 kW = 81.0 m2. |
| K30 | Enclosure | **Sealed dry N2 case on Earth, vacuum in space; hermetic ceramic for rugged.** Saved vacuum screen. |
| K31 | Spare lanes and reroute | **Charge spare-lane area; 5% for C and P, 20% for M.** 13 saved builds need more endpoint area when spares are charged. |
| K32 | Special variants (cryo, rad-hard, tamper) | **No optimum.** D-basis only, export-flagged. Held for counsel. |


Still open (no model or no numbers in the files): **K07 shutters and cycler, K20 flood gates, K23 magnets, K27 fan space, K32 cryo / rad-hard / tamper.** They are an open question, not guesses.

## C. Zero-waste fill, and what must stay empty

**Answer: literal 0% leftover is only possible where nothing needs clearance.** Heat spreading (1.0 W/mm2 limit on the endpoint layer), waveguide spacing (69.4 um rule) and tower-to-tower gaps must stay empty. Everything else can be filled exactly, and I show how.

**C1. Tower slot (12.8 x 11 mm = 140.8 mm2).** The 121 mm2 column fills 85.9% of it and leaves **19.8 mm2 (14.1%)**. A hollow core of **14.1% of the outer area** makes silicon plus core equal the slot exactly. The saved hollow towers do not fit the slot: c20 needs 151.2 mm2 and c30 needs 172.9 mm2.

| Shape (121 mm2 silicon) | Outer mm2 | Edge mm | Channels per row at 69.4 um | Own bounding-box fill | Plane-tiling fill | Note |
|---|---|---|---|---|---|---|
| square 1:1 | 121 | 44.0 | 634 | 1.0 | 1.0 | model SHAPE square (11 x 11) |
| rect4 4:1 | 121 | 55.0 | 792 | 1.0 | 1.0 | model SHAPE rect4 (5.5 x 22) |
| rect8 8:1 | 121 | 70.0 | 1008 | 1.0 | 1.0 | model SHAPE rect8 |
| golden 1.618:1 | 121 | 45.3 | 652 | 1.0 | 1.0 | the golden-ratio proportion |
| golden^2 2.618:1 | 121 | 49.2 | 708 | 1.0 | 1.0 | saved shape row 'golden^2' |
| egg/ellipse 2:1 | 121 | 42.5 | 612 | 0.785 | 0.907 | ellipse stand-in for egg |
| hexagon / honeycomb | 121 | 40.9 | 589 | 0.75 | 1.0 | tiles the plane with no gap; own bounding box fill 0.75 |
| circle | 121 | 39.0 | 561 | 0.785 | 0.907 | stand-in for round / nautilus outer |
| hollow 4:1 core 20% (model c20) | 151.2 | 61.5 | 886 | 1.0 | 1.0 | model SHAPE hollow_rect4_c20; outer area 151.2 mm2 is 107% of the 140.8 mm2 HBM4-class slot |
| hollow 4:1 core 30% (model c30) | 172.9 | 65.7 | 946 | 1.0 | 1.0 | model SHAPE hollow_rect4_c30; outer area 172.9 mm2 is 123% of the slot |
| slot-fill hollow 12.8x11 (core 14.1%) | 140.8 | 47.6 | 685 | 1.0 | 1.0 | THIS PASS: core sized so 121 mm2 of silicon plus the core equals the slot exactly (square core stand-in) |


**C2. Model run of the shapes, Gen-2 ceiling, Private line (saved ceiling_v4 model, my shape rows built the way the model builds its own).**

| Shape | Outer mm2 | Package TB/s | TB/s per outer mm2 | DRAM margin % | Package kW |
|---|---|---|---|---|---|
| square 1:1 | 121 | 13,025.3 | 107.6 | 25.5 | 88.8 |
| rect4 4:1 | 121 | 14,499.8 | 119.8 | 17.6 | 99.3 |
| rect8 8:1 | 121 | 14,598.1 | 120.6 | 17.9 | 100.2 |
| hollow 4:1 core 20% | 151.2 | 14,794.8 | 97.8 | 17.9 | 100.7 |
| hollow 4:1 core 30% | 172.9 | 14,942.2 | 86.4 | 17.7 | 102.5 |
| golden 1.618:1 | 121 | 13,369.3 | 110.5 | 23.4 | 92.4 |
| golden² 2.618:1 | 121 | 14,352.4 | 118.6 | 17.9 | 99.3 |
| egg 2:1 | 121 | 12,582.9 | 104.0 | 28.0 | 85.9 |
| egg 1.3:1 | 121 | 11,698.2 | 96.7 | 33.0 | 79.7 |
| hexagon | 121 | 12,091.4 | 99.9 | 30.6 | 83.0 |
| circle | 121 | 11,550.7 | 95.5 | 33.6 | 79.7 |
| slot-fill hollow 12.8x11 | 140.8 | 14,057.5 | 99.8 | 20.6 | 96.5 |


Best by speed: **hollow 4:1 core 30%**. Best per footprint: **rect8 8:1**. Slot-fill hollow against the plain square: **+7.9%**.

**C3. Hollow core size sweep (4:1 outer, 121 mm2 silicon kept).**

| Core % of outer | Outer mm2 | Package TB/s (P) | DRAM margin % |
|---|---|---|---|
| 0 | 121.0 | 14,499.8 | 17.6 |
| 5 | 127.4 | 14,598.1 | 17.8 |
| 10 | 134.4 | 14,647.3 | 18.1 |
| 15 | 142.4 | 14,696.4 | 18.1 |
| 20 | 151.2 | 14,794.8 | 17.9 |
| 25 | 161.3 | 14,843.9 | 17.7 |
| 30 | 172.9 | 14,942.2 | 17.7 |
| 35 | 186.2 | 14,942.2 | 18.0 |
| 40 | 201.7 | 15,040.5 | 17.8 |
| 50 | 242.0 | 15,237.1 | 17.7 |


Best by speed at **50%**; best per mm2 at **0%**.

**C4. Endpoint area ledger (36 saved builds).** Allocated area against area needed for lanes, spare lanes and heat.

| Build | Line | Pitch um | Allocated mm2 | Lanes+spares mm2 | Heat mm2 | Left over % | Smallest area fraction |
|---|---|---|---|---|---|---|---|
| Gen-1|Value|T1 Edge | C | 40 | 30.0 | 10.7 | 7.0 | 64.3 | 0.054 |
| Gen-1|Value|T1 Edge | M | 40 | 30.0 | 13.2 | 9.0 | 56.2 | 0.066 |
| Gen-1|Value|T1 Edge | P | 40 | 30.0 | 12.0 | 11.0 | 59.9 | 0.06 |
| Gen-1|Value|T2 Workstation | C | 40 | 112.5 | 38.7 | 26.0 | 65.6 | 0.052 |
| Gen-1|Value|T2 Workstation | M | 40 | 112.5 | 43.7 | 30.0 | 61.2 | 0.058 |
| Gen-1|Value|T2 Workstation | P | 40 | 112.5 | 37.9 | 35.0 | 66.4 | 0.05 |
| Gen-1|Value|T3 Datacentre | C | 40 | 240.0 | 116.1 | 77.0 | 51.6 | 0.073 |
| Gen-1|Value|T3 Datacentre | M | 40 | 240.0 | 131.1 | 91.0 | 45.4 | 0.082 |
| Gen-1|Value|T3 Datacentre | P | 40 | 240.0 | 113.5 | 105.0 | 52.7 | 0.071 |
| Gen-1|Value|T4 Hyperscale | C | 40 | 480.0 | 232.4 | 152.0 | 51.6 | 0.073 |
| Gen-1|Value|T4 Hyperscale | M | 40 | 480.0 | 262.1 | 180.0 | 45.4 | 0.082 |
| Gen-1|Value|T4 Hyperscale | P | 40 | 480.0 | 227.1 | 209.0 | 52.7 | 0.071 |
| Gen-1|Middle|T4 Hyperscale | C | 40 | 480.0 | 322.6 | 188.0 | 32.8 | 0.101 |
| Gen-1|Middle|T4 Hyperscale | M | 40 | 480.0 | 340.7 | 204.0 | 29.0 | 0.106 |
| Gen-1|Middle|T4 Hyperscale | P | 40 | 480.0 | 278.7 | 230.0 | 41.9 | 0.087 |
| Gen-1|Best|T4 Hyperscale | C | 30 | 800.0 | 840.0 | 518.0 | -5.0 | 0.263 |
| Gen-1|Best|T4 Hyperscale | M | 30 | 800.0 | 960.0 | 602.0 | -20.0 | 0.3 |
| Gen-1|Best|T4 Hyperscale | P | 30 | 800.0 | 824.5 | 700.0 | -3.1 | 0.258 |
| Gen-2|Value|T1 Edge | C | 30 | 30.0 | 26.6 | 20.0 | 11.2 | 0.133 |
| Gen-2|Value|T1 Edge | M | 30 | 30.0 | 28.2 | 23.0 | 5.9 | 0.141 |
| Gen-2|Value|T1 Edge | P | 30 | 30.0 | 23.2 | 25.0 | 16.7 | 0.125 |
| Gen-2|Value|T2 Workstation | C | 30 | 112.5 | 87.1 | 65.0 | 22.6 | 0.116 |
| Gen-2|Value|T2 Workstation | M | 30 | 112.5 | 90.9 | 71.0 | 19.2 | 0.121 |
| Gen-2|Value|T2 Workstation | P | 30 | 112.5 | 73.5 | 78.0 | 30.7 | 0.104 |
| Gen-2|Value|T3 Datacentre | C | 30 | 560.0 | 588.0 | 440.0 | -5.0 | 0.368 |
| Gen-2|Value|T3 Datacentre | M | 30 | 560.0 | 648.8 | 508.0 | -15.9 | 0.405 |
| Gen-2|Value|T3 Datacentre | P | 30 | 560.0 | 516.8 | 543.0 | 3.0 | 0.339 |
| Gen-2|Value|T4 Hyperscale | C | 30 | 480.0 | 486.3 | 364.0 | -1.3 | 0.152 |
| Gen-2|Value|T4 Hyperscale | M | 30 | 480.0 | 501.3 | 393.0 | -4.4 | 0.157 |
| Gen-2|Value|T4 Hyperscale | P | 30 | 480.0 | 400.6 | 422.0 | 12.1 | 0.132 |
| Gen-2|Middle|T4 Hyperscale | C | 40 | 1120.0 | 1176.0 | 680.0 | -5.0 | 0.367 |
| Gen-2|Middle|T4 Hyperscale | M | 40 | 1120.0 | 1344.0 | 799.0 | -20.0 | 0.42 |
| Gen-2|Middle|T4 Hyperscale | P | 40 | 1120.0 | 1145.7 | 940.0 | -2.3 | 0.358 |
| Gen-2|Best|T4 Hyperscale | C | 30 | 1600.0 | 1680.0 | 1033.0 | -5.0 | 0.525 |
| Gen-2|Best|T4 Hyperscale | M | 30 | 1600.0 | 1920.0 | 1202.0 | -20.0 | 0.6 |
| Gen-2|Best|T4 Hyperscale | P | 30 | 1600.0 | 1680.0 | 1424.0 | -5.0 | 0.525 |


- Left over: min -20.0%, median 19.2%, max 66.4%. **13 builds are too small** once spare lanes (5% C / P, 20% M) are charged; the saved model does not charge them. 4 builds are limited by heat, not lanes.
- **Fix R1 (size area per line):** 5 of 36 builds gain, mean 9.4%, max 16.0%. My recompute of all 36 saved delivered numbers has 0 mismatches, so the same formulas are used.

| Build | Line | Saved area fraction | Better fraction | Saved TB/s | New TB/s | Gain % |
|---|---|---|---|---|---|---|
| Gen-1|Best|T4 Hyperscale | C | 0.25 | 0.35 | 3090.1 | 3585.8 | 16.0 |
| Gen-1|Best|T4 Hyperscale | M | 0.25 | 0.35 | 4075.2 | 4300.8 | 5.5 |
| Gen-2|Value|T3 Datacentre | C | 0.35 | 0.5 | 995.6 | 1069.1 | 7.4 |
| Gen-2|Middle|T4 Hyperscale | C | 0.35 | 0.5 | 2154.0 | 2455.6 | 14.0 |
| Gen-2|Middle|T4 Hyperscale | M | 0.35 | 0.5 | 3106.6 | 3238.4 | 4.2 |


**C5. Tile size ladder (mean round-up extra area over the 36 builds, as a share of the area needed).**

| Tile mm2 | 6.25 | 12.5 | 25 | 50 | 100 |
|---|---|---|---|---|---|
| Waste % | 4.1 | 9.2 | 19.8 | 42.3 | 110.7 |


By tier: T1 Edge: 6.25 mm2 -> 15.2%, 12.5 mm2 -> 30.7%, 25.0 mm2 -> 82.8%, 50.0 mm2 -> 204.7%, 100.0 mm2 -> 509.3%; T2 Workstation: 6.25 mm2 -> 6.1%, 12.5 mm2 -> 16.4%, 25.0 mm2 -> 21.4%, 50.0 mm2 -> 21.4%, 100.0 mm2 -> 84.0%; T3 Datacentre: 6.25 mm2 -> 1.4%, 12.5 mm2 -> 4.4%, 25.0 mm2 -> 6.0%, 50.0 mm2 -> 13.2%, 100.0 mm2 -> 36.9%; T4 Hyperscale: 6.25 mm2 -> 0.6%, 12.5 mm2 -> 1.2%, 25.0 mm2 -> 2.8%, 50.0 mm2 -> 4.7%, 100.0 mm2 -> 11.3%.

**C6. Edge waveguides.** Spread evenly over the whole edge there is 0% unused edge. The spare pitch over the 69.4 um rule is a crosstalk margin and must stay empty: min 4.9%, median 71.8%, max 89.9%. All 36 builds meet the rule.

**C7. Package edge (towers beside a GPU die, die about 26 x 30.8 mm).** Mixing tower orientations beats turning all the same way.

| Edge | Gap 0.5 mm (A) | Gap 1.0 mm (A) | Gap 2.0 mm (A) |
|---|---|---|---|
| long edge 30.8 mm | 2 towers, leftover 15.3% | 2 towers, leftover 13.6% | 2 towers, leftover 10.4% |
| short edge 26.0 mm | 2 towers, leftover 6.5% | 2 towers, leftover 4.6% | 2 towers, leftover 0.8% |


**Honest limits.** The vertical direction (775 um Z-height) was not ledgered. The thermal model is 1-D, uniform flux, no hotspots. Latch cell area is not in the drafts, so no latch-area fill was computed. Tower gap is an assumption.

## D. One latch or many: counts, positions, timing, gates

**D1. Position and count, saved runs read back (each placement at its own best settings).** Receiving end only equals receiving end plus hub in all 36 saved rows. Two latches per lane never beat it in the 12 Private rows and lose up to 20.7% (Gen-2|Best|T4 Hyperscale). C and M rows share the P line's area choice, so their large swings are the area effect (fixed by R1), not the latch.

| Cell (P line) | Hub TB/s | Receiving end only | Both ends | Both vs hub % |
|---|---|---|---|---|
| Gen-1|Value|T1 Edge | 16.1 | 16.1 | 16.1 | 0.0 |
| Gen-1|Value|T2 Workstation | 50.7 | 50.7 | 50.7 | 0.0 |
| Gen-1|Value|T3 Datacentre | 304.1 | 304.1 | 304.1 | 0.0 |
| Gen-1|Value|T4 Hyperscale | 456.2 | 456.2 | 456.2 | 0.0 |
| Gen-1|Middle|T4 Hyperscale | 1036.8 | 1036.8 | 1036.8 | 0.0 |
| Gen-1|Best|T4 Hyperscale | 5234.7 | 5234.7 | 5234.7 | 0.0 |
| Gen-2|Value|T1 Edge | 55.3 | 55.3 | 55.3 | 0.0 |
| Gen-2|Value|T2 Workstation | 175.1 | 175.1 | 170.5 | -2.6 |
| Gen-2|Value|T3 Datacentre | 1230.3 | 1230.3 | 1124.9 | -8.6 |
| Gen-2|Value|T4 Hyperscale | 1907.7 | 1907.7 | 1880.1 | -1.4 |
| Gen-2|Middle|T4 Hyperscale | 4262.4 | 4262.4 | 4224.0 | -0.9 |
| Gen-2|Best|T4 Hyperscale | 15049.2 | 15049.2 | 11938.1 | -20.7 |


**D2. Extra latch sets inside the tower (P line).** Heat room per tower and how many full-width sets fit. One set costs 0.005 pJ/b.

| Build | In-stack W | Heat room W | One set W | Sets that fit |
|---|---|---|---|---|
| Gen-1|Value|T1 Edge | 178.9 | 132.7 | 0.323 | 411 |
| Gen-1|Value|T2 Workstation | 281.2 | 30.4 | 0.507 | 60 |
| Gen-1|Value|T3 Datacentre | 282.1 | 47.6 | 0.507 | 93 |
| Gen-1|Value|T4 Hyperscale | 282.1 | 72.0 | 0.507 | 142 |
| Gen-1|Middle|T4 Hyperscale | 956.5 | 520.1 | 1.728 | 300 |
| Gen-1|Best|T4 Hyperscale | 3215.3 | 267.0 | 5.816 | 45 |
| Gen-2|Value|T1 Edge | 135.6 | 474.6 | 1.106 | 429 |
| Gen-2|Value|T2 Workstation | 215.1 | 395.6 | 1.751 | 225 |
| Gen-2|Value|T3 Datacentre | 508.1 | 101.6 | 4.101 | 24 |
| Gen-2|Value|T4 Hyperscale | 393.3 | 175.8 | 3.18 | 55 |
| Gen-2|Middle|T4 Hyperscale | 871.1 | 732.2 | 7.104 | 103 |
| Gen-2|Best|T4 Hyperscale | 3224.2 | 288.9 | 26.46 | 10 |


**D3. Re-timing latches and timing (math, A).** Largest per-hop timing spread that still meets the 0.349 UI skew budget (3-sigma). More latches allow a sloppier hop.

| Rate Gb/s | Layers | 0 latches | 1 | 2 | 3 | 5 |
|---|---|---|---|---|---|---|
| 16 | 16 | 1.82 | 2.57 | 3.15 | 3.64 | 4.45 |
| 16 | 32 | 1.29 | 1.82 | 2.23 | 2.57 | 3.15 |
| 18 | 16 | 1.62 | 2.29 | 2.8 | 3.23 | 3.96 |
| 18 | 32 | 1.14 | 1.62 | 1.98 | 2.29 | 2.8 |
| 25 | 16 | 1.16 | 1.65 | 2.01 | 2.33 | 2.85 |
| 25 | 32 | 0.82 | 1.16 | 1.42 | 1.65 | 2.01 |
| 32 | 16 | 0.91 | 1.29 | 1.57 | 1.82 | 2.23 |
| 32 | 32 | 0.64 | 0.91 | 1.11 | 1.29 | 1.57 |


**D4. Gate group size (math, A).** Laser power with one gate per lane, 1 = no gating.

| Traffic | Activity % | Gate cost 1% | 3% | 10% |
|---|---|---|---|---|
| bursty | 10 | 0.282 | 0.295 | 0.34 |
| bursty | 25 | 0.419 | 0.432 | 0.477 |
| bursty | 50 | 0.647 | 0.66 | 0.706 |
| iid | 10 | 0.984 | 0.997 | 1.043 |
| iid | 25 | 1.006 | 1.019 | 1.065 |
| iid | 50 | 1.006 | 1.019 | 1.065 |


Grouping gates only wins when lanes change together. I assumed independent lanes (worst case for grouping); real lane correlation is not measured.

## E. Climates, space and C / M / P

**Result: 36 of 36 environment x horizon rows are feasible for all three lines, and 36 keep C <= M <= P.** The mode is chosen once per place (best TB/s per kW on the Private line) and applied to all three lines. Hot places run at about half the baseline speed on the efficiency pick; a chiller or water source raises it (saved env_screen options). Numbers are package TB/s as C / M / P.

| Place | Gen-1 today | Gen-2 near | Gen-2 ceiling | Gen-2 ceiling mode (P) |
|---|---|---|---|---|
| E01 Baseline data centre (temperate, chiller to 30 C) | 82 / 96 / 111 | 3,965 / 5,211 / 6,835 | 8,968 / 11,635 / 14,942 | baseline, inlet 30 C |
| E02 Hot desert (46 C dry, little water) | 82 / 96 / 111 | 1,960 / 2,591 / 3,418 | 4,454 / 5,798 / 7,471 | free cooling, inlet 55 C |
| E03 Hot desert with evaporative (24 C wet-bulb) | 82 / 96 / 111 | 3,965 / 5,211 / 6,835 | 8,968 / 11,635 / 14,942 | free cooling, inlet 30 C |
| E04 Hot humid / tropical (35 C dry, 28 C wet-bulb, dew 26 C) | 49 / 61 / 74 | 2,771 / 3,651 / 4,800 | 6,266 / 8,141 / 10,469 | free cooling, inlet 45 C |
| E05 Temperate (32 C dry design) | 57 / 70 / 83 | 3,176 / 4,180 / 5,491 | 7,157 / 9,293 / 11,944 | free cooling, inlet 40 C |
| E06 Cold / arctic (20 C summer design) | 82 / 96 / 111 | 3,965 / 5,211 / 6,835 | 8,968 / 11,635 / 14,942 | free cooling, inlet 30 C |
| E07 High altitude 3,000 m (air density 0.70) | 66 / 78 / 92 | 3,559 / 4,681 / 6,144 | 8,048 / 10,445 / 13,418 | free cooling, inlet 35 C |
| E08 Underground, dry rock 12 C | 57 / 70 / 83 | 3,176 / 4,180 / 5,491 | 7,157 / 9,293 / 11,944 | free cooling, inlet 40 C |
| E09 Underground with fjord / aquifer water 8 C | 106 / 122 / 138 | 4,123 / 5,417 / 7,104 | 11,670 / 15,130 / 19,415 | free cooling, inlet 15 C |
| E10 Underwater, seawater 12 C | 106 / 122 / 138 | 4,123 / 5,417 / 7,104 | 11,670 / 15,130 / 19,415 | free cooling, inlet 15 C |
| E11 Underwater, deep lake 6 C | 106 / 122 / 138 | 4,123 / 5,417 / 7,104 | 11,670 / 15,130 / 19,415 | free cooling, inlet 15 C |
| E12 Space / orbital (radiator only, warm 45 C loop) | 49 / 61 / 74 | 2,771 / 3,651 / 4,800 | 6,266 / 8,141 / 10,469 | radiator only (pump 1%, A), inlet 45 C |


**Space radiator (E12, 45 C loop, e 0.9, two-sided, 150 W/m2 absorbed, A):** wall kW and area as C / M / P.

| Horizon | C | M | P |
|---|---|---|---|
| Gen-1|today | 2.4 kW / 2.7 m2 | 2.7 kW / 3.0 m2 | 3.1 kW / 3.4 m2 |
| Gen-2|near | 23.9 kW / 26.7 m2 | 30.7 kW / 34.2 m2 | 38.5 kW / 43.0 m2 |
| Gen-2|ceiling | 45.2 kW / 50.4 m2 | 57.5 kW / 64.1 m2 | 72.5 kW / 81.0 m2 |


**Mapped, not separate:** E13 vacuum enclosure on Earth uses the space row plus the saved vacuum screen (thermal break, wall load). E14 pools, lakes and rivers use the underwater rows (E10, E11).

**Seven places with no screen row:**

| ID | Place | Verdict | Why |
|---|---|---|---|
| X01 | Humid corrosion / salt air (coastal) | PARTLY | Sealed dry N2 case, hermetic ceramic enclosure (claims 81-84, CONCEPT §23.20). No screen row, no corrosion life number. |
| X02 | Dust, sand storms | PARTLY | Same sealed enclosure answers it by design. No screen row. |
| X03 | Deep sea pressure (beyond a subsea module) | PARTLY | The subsea module is a sealed vessel (Natick-type). No wall-load or depth number beyond the vacuum wall-load screen. |
| X04 | Planet or moon surface (not orbit) | STILL GAP | No words on record and no screen row. Radiator-only math (E12) is the nearest. ask. |
| X05 | Radiation environment (orbit, high altitude) | PARTLY | Rad-hard latches are a draft piece (CONCEPT §11.3, D-basis, export flag X). No dose or upset-rate number. |
| X06 | Shock, vibration, seismic | STILL GAP | The sound/vibration piece is a helper, not a shock test. No screen row. |
| X07 | Winter start-up below 0 C ambient | PARTLY | Reverse mode (run hot, store the heat) and heat reuse are the pieces. DRAM normal range starts at 0 C (draft source). No sim; the cold row uses a 20 C summer design only. |


**Words cross-check.** Space: 16 Nov ; radiator:; "optimize for each place and climate": (all climates). C / M / P:  (17 Nov). The check script finds each quote in the idea log.

**Not rerun:** Gen-2.5, Gen-3, Gen-4 are saved projections; the place study was run on Gen-1 today, Gen-2 near and Gen-2 ceiling only. Offered as a follow-up in the redo.

## F. Recombine: smallest part to the full system

| Level | What | Pieces | Best form (this pass) |
|---|---|---|---|
| 0 Part | latch, path pair, switch, modulator, gate, waveguide | K01-K10 | 1 latch/lane at receiver + hub; TwinPath lane+tile; per-lane gate; even edge spacing |
| 1 Lane | path pair + latch + spare lane | K01 K02 K31 | spare area charged (5% C/P, 20% M) |
| 2 Tile | endpoint tile + hub | K15 K16 | area sized per line; tile ladder 6.25 to 50 mm2 |
| 3 Column | tower: height, footprint, hollow core | K11-K14 | shape and core from Part C; heat C1/C2/C3 |
| 4 Package | processor + towers + glass base | K17 K18 | B2 glass; 8/12 around; mixed orientation on the edge |
| 5 Heat loop | pump, flood gate, coolant path, store, covers | K19-K27 | hybrid pump; leaf-vein manifold; fan-less |
| 6 Rack | tray, rack, campus | K28 | 12-site rack |
| 7 Place | radiator, enclosure, climate | K29 K30 + E01-E12 | place packs (N3) |


**Best per tier, saved Gen-1 and Gen-2 cells (C / M / P):** the best level by speed, by TB/s per kW, and the cheapest by cost index.

| Gen | Tier | Line | Levels | Best speed | TB/s | Best per kW | TB/s per kW | Cheapest | Cost idx |
|---|---|---|---|---|---|---|---|---|---|
| Gen-1 | T1 Edge | C | 1 | Value | 9.9 | Value | 24.8 | Value | 185.9 |
| Gen-1 | T1 Edge | M | 1 | Value | 12.7 | Value | 27.0 | Value | 144.9 |
| Gen-1 | T1 Edge | P | 1 | Value | 15.6 | Value | 27.9 | Value | 118.0 |
| Gen-1 | T2 Workstation | C | 1 | Value | 35.8 | Value | 23.4 | Value | 158.8 |
| Gen-1 | T2 Workstation | M | 1 | Value | 42.2 | Value | 24.5 | Value | 134.7 |
| Gen-1 | T2 Workstation | P | 1 | Value | 49.2 | Value | 25.9 | Value | 115.5 |
| Gen-1 | T3 Datacentre | C | 1 | Value | 143.1 | Value | 33.1 | Value | 151.7 |
| Gen-1 | T3 Datacentre | M | 1 | Value | 211.1 | Value | 35.7 | Value | 102.9 |
| Gen-1 | T3 Datacentre | P | 1 | Value | 295.0 | Value | 37.4 | Value | 73.6 |
| Gen-1 | T4 Hyperscale | C | 3 | Best | 1961.2 | Middle | 38.3 | Best | 17.7 |
| Gen-1 | T4 Hyperscale | M | 3 | Best | 2714.4 | Middle | 39.5 | Best | 12.8 |
| Gen-1 | T4 Hyperscale | P | 3 | Best | 3642.6 | Best | 41.8 | Best | 9.5 |
| Gen-2 | T1 Edge | C | 1 | Value | 29.1 | Value | 56.0 | Value | 63.3 |
| Gen-2 | T1 Edge | M | 1 | Value | 34.7 | Value | 62.0 | Value | 53.1 |
| Gen-2 | T1 Edge | P | 1 | Value | 40.9 | Value | 69.3 | Value | 45.0 |
| Gen-2 | T2 Workstation | C | 1 | Value | 109.2 | Value | 61.3 | Value | 52.0 |
| Gen-2 | T2 Workstation | M | 1 | Value | 130.4 | Value | 68.6 | Value | 43.6 |
| Gen-2 | T2 Workstation | P | 1 | Value | 153.5 | Value | 77.5 | Value | 37.0 |
| Gen-2 | T3 Datacentre | C | 1 | Value | 407.6 | Value | 83.2 | Value | 53.8 |
| Gen-2 | T3 Datacentre | M | 1 | Value | 658.2 | Value | 104.6 | Value | 33.3 |
| Gen-2 | T3 Datacentre | P | 1 | Value | 944.2 | Value | 119.8 | Value | 23.2 |
| Gen-2 | T4 Hyperscale | C | 3 | Best | 3545.5 | Value | 139.1 | Best | 9.8 |
| Gen-2 | T4 Hyperscale | M | 3 | Best | 5992.3 | Value | 147.6 | Best | 5.8 |
| Gen-2 | T4 Hyperscale | P | 3 | Best | 8887.2 | Value | 153.9 | Best | 3.9 |


**Saved projections (not proven), Private line.** Best shape by speed and by TB/s per kW.

| Gen | Best by speed: shape | TB/s | kW | TB/s per kW | Best per kW: shape | TB/s per kW |
|---|---|---|---|---|---|---|
| Gen-2 ceiling (reference) | hollow_rect4_c30 | 14,942.2 | 102.5 | 145.8 | hollow_rect4_c20 | 146.9 |
| Gen-3 low (A) (reference) | hollow_rect4_c30 | 26,019.8 | 140.3 | 185.5 | hollow_rect4_c20 | 186.5 |
| Gen-2.5 (A) | hollow_rect4_c30 | 16,473.6 | 108.0 | 152.5 | hollow_rect4_c20 | 153.1 |
| Gen-3 mid (A) | hollow_rect4_c30 | 42,497.3 | 200.7 | 211.7 | hollow_rect4_c30 | 211.7 |
| Gen-3 high (A) | hollow_rect4_c30 | 57,344.0 | 241.1 | 237.9 | rect4 | 238.4 |
| Gen-4 low (A) | hollow_rect4_c30 | 91,621.4 | 341.6 | 268.2 | hollow_rect4_c30 | 268.2 |
| Gen-4 high (A) | hollow_rect4_c30 | 118,554.6 | 383.9 | 308.8 | rect4 | 308.9 |


**Ladder jumps.** Largest neighbour step: Gen-1 6.0x, Gen-2 6.15x, both between Value T2 Workstation and Value T3 Datacentre. Median step: Gen-1 3.32x, Gen-2 2.95x.

**Choices (numbered, tagged to the pieces; none is adopted until selection open):**

| No. | Choice | The pieces | Evidence | Cost or risk |
|---|---|---|---|---|
| N1 | New tier slot T2.5 'Rack node' between T2 Workstation and T3 Datacentre | TW SZ | The biggest step on the saved ladder is Value T2 to Value T3: 6.15x in Gen-2 and 6.0x in Gen-1 (Private). Every other neighbouring step is 1.2x to 3.8x. | Fills the gap with 6 to 8 towers. Needs a sim run once picked. |
| N2 | New tier slot T0 'Micro / wearable' below T1 Edge | SZ TW | Saved bottom points: Gen-2 1 tower 1,080 bits = 2.43 TB/s at 80 W; 1 bit = 0.0022 TB/s. The smallest named slot today (T1 Edge) is 9.9 TB/s (Gen-1) and 29.1 TB/s (Gen-2). | Uses the 'single light lane' and ' scale down' words. Cooling is air or conduction only. |
| N3 | Place packs as a new level axis: Cold pack, Hot pack, Space pack, Subsea pack, Underground pack | CL RD | Section E shows the best cooling mode differs by place (free cooling, chiller, sealed dry case, radiator only). Each pack fixes the inlet and mode. | Gives each place its own best setting instead of one setting for all. Sims already run for 12 places. |
| N4 | Level above Best-in-slot: 'Ultra' with in-stack cooling class C4 or C5 | CC HC | A13 (the pick) shows only C4 and C5 reach the highest Gen-1 widths; Gen-2.5 and later projections use C5 to C6b. | Research grade. Needs two-phase or microfluidic parts (known-art flags on cooling). |
| N5 | Name the saved projection steps as slots: Gen-3a/b/c and Gen-4a/b (low / mid / high) | SZ | Saved projections already carry low / mid / high for Gen-3 and low / high for Gen-4 (projection, not proven). | Labels only. No new numbers. |
| N6 | Rule R1: size endpoint area per line (C, M, P each get their own area fraction) | LP TW SZ | Saved builds size the endpoint area for the P line and let C and M share it. Giving each line its own fraction gains 9.4% on average in 5 of 36 builds (up to 16.0%). | A build rule, not a new tier. Uses only the saved model formulas. |
| N7 | Rule R2: tile size ladder 6.25 / 12.5 / 25 / 50 mm2 instead of one 50 mm2 tile | SZ LP | Mean round-up extra area over the 36 builds (extra tile area as a share of the area needed): 42.3% at 50 mm2, 19.8% at 25, 9.2% at 12.5, 4.1% at 6.25. | Small builds (T1, T2) gain most. Makes tile test yield part of the slot choice. |
| N8 | Rule R3: slot-fill hollow core of exactly 14.1% so 121 mm2 of silicon fills the 12.8 x 11 mm HBM4-class slot | HC SH | Model run: +7.9% TB/s against the plain square column at Gen-2 ceiling. The saved c20 and c30 hollow towers need 151.2 and 172.9 mm2 (107% and 123% of the slot). | Zero leftover inside the slot. Hollow core in vertical waveguides is published art (K1, US 2026/0299193 A1). |
| N9 | Latch level slot: none / receiving end / receiving end + hub / two-way (rugged) / multi-latch in the tower | HG LP | Section D: the first three cost nothing in speed; two-way costs up to 20.7% (P line); in-tower sets fit the heat margin but each adds 0.005 pJ/b. | Maps the 'more latches, two-way thingy' words onto a sellable ladder. Two-way stays the rugged / space option. |
| N10 | Gate level slot: one gate per lane / shared gate per group / whole-comb gate only | LG W1 SC | Section D: one gate per lane is best when lanes move independently; shared gates help only if lanes move together (not measured). | Cheap version uses whole-comb gating. Needs a traffic measurement before any group size is picked. |
| N11 | Spare-lane level slot: 0% / 5% / 20% (Military 20%) and charge the spare area | RR | Saved model does not charge spare-lane area; 13 of 36 builds would need up to +5% (C, P) or +20% (M) more endpoint area when saturated. | Reliability level. Pairs with A6 (partly failed tower as a lower tier). |
| N12 | Package edge rule: mix tower orientations along each die edge | PK TW | Long edge 30.8 mm: 2 towers (2 turned 12.8 mm, 0 turned 11 mm): leftover 4.2 mm = 13.6%. Short edge 26.0 mm: 2 towers (1 turned 12.8 mm, 1 turned 11 mm): leftover 1.2 mm = 4.6% (gap 1.0 mm is an assumption). | Free: only changes how towers are turned. No tier change. |


Stays as is: A7 six standard ratings per generation (distinct tiers optional), five selling generations, Gen-5 concept only, Military generic, nuclear separate.

## G. All and any combos

- **Grid:** 6 cells x 3 lines x 5 generations x 3 regions x 12 places = 3,240 combinations. Sim-backed: Gen-1 and Gen-2 cells x lines (36 builds) and 12 places x 3 lines x 3 horizons (108 points). The rest rides on saved projections or on the same formulas.
- **The 28 new joins from the combo pass:** now the pick, tagged **inventor pick Nov 18**. They are listed below and are folded into the redo the owner queued. They were not re-run here.

| Join | Problem | Pieces | Plain text | Strength | Flags |
|---|---|---|---|---|---|
| 1.3 | P1 | TP+HG+LG | The more common bit value takes the short path and arrives first. A value that has not changed sends no light. Both can sit on the instruction and data feed. | ASSIST | N,O |
| 1.5 | P1 | W1+AS | The one-window-early gate opens before a predicted change. The prediction today is the latch-activity prediction for control. Nothing of the says what to predict in an instruction stream. | WEAK | N |
| 2.3 | P2 | TP+FS+BN+W1 | A 0 and a 1 reach the end at different times. The timing tools can move those times. Whether that can do math is not in the words. | WEAK | N,K1 |
| 3.3 | P3 | LP+TW+SZ | Three placements already named: standalone stack, stack on the processor, stack beside the processor. They give near, middle and far levels by distance. | DIRECT | K1,N |
| 3.4 | P3 | SZ+TW+MT | Small stacks near the core (1, 2 or 4 towers), larger ones farther out (up to 48). | ASSIST | N |
| 3.6 | P3 | HG+AS | The activity signal shows which latch changed. It looks like a change marker in a cache. This is an analogy only. | WEAK | N,O |
| 4.5 | P4 | LG+PF+HG | The pulse train that times the memory links is the one reference the latches align to. | ASSIST | K1,N |
| 4.6 | P4 | LG+HG+AS | No change means no light, and no idle tick on the link. | ASSIST | K1,O |
| 5.6 | P5 | FN+ST+RS | A battery or storage device in the freed volume, as a hold-up store. | DIRECT | N |
| 5.7 | P5 | FN+ST+HR | A heat store and a loop where one side feeds heat and one feeds power. | DIRECT | N |
| 5.8 | P5 | FN+MG+MA | Magnetic shielding material where a magnet-using pump or bearing sits near latches or detectors. | ASSIST | N,TS |
| 5.9 | P5 | FN+MG+PU | A coil next to a pump to harvest power from moving or changing fields. | WEAK | N |
| 5.11 | P5 | FN+RD+CL | A finned condenser or radiator extension in the freed volume. | ASSIST | N |
| 5.12 | P5 | FN+MA | A foil or space-blanket cover that holds heat where it helps, from the words. | WEAK | N |
| 6.3 | P6 | MG+QR | The shielding options protect a magnet-sensitive rack neighbour from the magnets. | WEAK | Q,N,TS |
| 6.4 | P6 | MG+PU+QR | A magnetic-bearing or no-moving-part magnetic pump (claim 88) in the warm loop avoids pump vibration. | WEAK | Q,N |
| 6.5 | P6 | TP+PR | One split, a 0 path and a 1 path. This looks like the two-path way some photon qubits are encoded. The split routes by the bit value. It is not a superposition. It is not a qubit. | NONE | Q,K2 |
| 7.1 | P7 | QR+HG+W1+TP | The classical side holds data and times a gate for someone else's decoder. | WEAK | Q,K1,N |
| 7.2 | P7 | LG+AS | Change-only light and an activity signal move sparse events. | WEAK | Q,K1,O |
| 8.5 | P8 | HR+ST+PU | Reuse heat taken off the warm stages as energy. | WEAK | Q,N |
| 8.6 | P8 | FI+LS+CT | Light fed by fibre to the cold stage keeps wired heat out. That is how published qubit control links work. | WEAK | Q,K1,X |
| 8.7 | P8 | CL+MA+RD | Vacuum enclosure, insulation and foil covers around a cold stage. | WEAK | Q,K1,O |
| 9a.2 | P9 | FI+CT+TM | Fibre to a cold stage with a latch and a path monitor on the classical side. | ASSIST | Q,K1,I,X |
| 9b.1 | P9 | HG+PF+W1 | Quantum timing: the common timing reference is a slot that could take any reference. The latch aligns to it. | ASSIST | Q,K1,N |
| 9b.2 | P9 | LG+CT | Pulsed light and cold operation keep timing marks steady in a cold rack. | WEAK | Q,N,K1 |
| 9d.2 | P9 | HG+CT | Photon detectors: the detector plus latch can sit in a classical readout path. Cold lowers some detector noise per §11.4. | ASSIST | Q,I,X,N |
| 9e.1 | P9 | HG+LG+AS | Quantum sensing: a change-only readout and data path for a sensor. | WEAK | Q,K1,O |
| 9f.2 | P9 | TM+TW+SZ | The monitor can sit on links from one lane up to orbital blocks. | WEAK | Q,K1,X,N |


- **Component-level combos tested in this pass:** latch count x placement (Part D), shape x core size (Part C), endpoint area x line (Part C), tile size x tier (Part C), place x line x horizon (Part E), slot rules x ladder (Part F).

## H. Math, physics and quantum checks (summary; full list in the report)

35 of 35 checks pass and 27 of 27 second-method rechecks pass (math, physics, quantum). Details and every number are in `FULL-REPORT-2026-11-18.md`. Quantum, in plain words: **nothing here is a qubit, error correction, quantum memory, sensor or key link.** The only quantum-level checks are photon counting at the receiver and the cold-stage heat budget for any latch placed near a quantum system.

## I. Risk flags

| Flag | Item |
|---|---|
| Optional-found options | Slot-fill hollow core (R3), per-line endpoint area (R1), tile ladder (R2), mixed edge orientation (N12), T2.5 and T0 slots. Tagged as options until selection open them; counsel decides inventorship. |
| Known art K1 | Hollow-core vertical waveguides (US 2026/0299193 A1); interlayer cooling and microfluidics (IBM US9748218B1, Microsoft US20250284075A1, Bakir); PCM pockets (AMD US9331053B2); optical latch and cache; per-layer colour taps. All from §23.17 and earlier prior-art passes. |
| Correction to a saved statement | The saved text "both ends -21% to -23%" mixes the latch with a different endpoint area chosen by the optimizer. At each cell's own best settings the Private-line loss is up to 20.7%. |
| Export X | Cryogenic and quantum-rack items stay generic (BIS 6 Sep 2024: 3A904, 3A901, 4A906). Military stays generic and held for counsel. |
| Trade secrets | Settings, cutoffs and recipes stay out of public text. The only outside search this pass was generic public specs of dilution refrigerators (cooling power). No claim text was used. |
| Not measured | All timing and gate-group numbers are math with flagged assumptions. No bench data. |


Nuclear stays separate. Claims v9, v10, v11 were not touched.

*Snapshot, backups and checks are listed at the end of `FULL-REPORT-2026-11-18.md`.* 