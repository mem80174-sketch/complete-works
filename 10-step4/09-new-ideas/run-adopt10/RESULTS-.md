# RESULTS — ADOPT-10 run (Nov 27, 2026, 11:44–11:5x PM PST)
Owner: the project (sole inventor). Free screen only — NOT a paid FTO. Nothing filed, sent, paid, ordered or contacted.

## What happened
project adopted all 10 sealed choices (SC--1..5, SC--1..5). They are now the: tag "adopted-by-pick ", keys PICK--1..5 and PICK--1..5. They are registered as permanent knobs, together with 15 knobs for extras (HADOPT-*). All of them were run two-way against every item, and the results were dumped for the GPU side, the qubit side, batteries, the CPU core, superunit/superlink and the other families. Every option stays selectable, with both sides of every either/or kept.

## Run facts
- Items: 2,171.
- Pairs: 4,711,070. All scored; 0 skipped; 0 missing.
- New/edited knobs in NEWK_: 282.
- Rows: 327/327 in the combine.
- Messages audited: 2,653 (last). Mean coverage 0.981.
- All 25 adopt knobs (10 PICK + 15 HADOPT) have nonzero partners (1,885–2,118 each). Zero-score rows: 45, the same intentional set as in.
- Sims: 553 registered (11 new in). 552 ran OK, plus the _sectors_92 data table. 0 errors.
- Tests: 154/154 pass (9 new in class).
- **needs_sim = 0.**
- Checksums: START 54/54 protected + 132/132 packets. END: see the bottom of this file.

## Per pick (the words → result; numbers are worst / mid / best; ASSUMED is labelled)
| Pick | The extra | Sim result | Winner (all modes kept) | Screen |
|---|---|---|---|---|
| PICK--1 qubit capsule + hex trap + getter wall | all textures, combos, hybrids; edges vs middle; stacks/layers | getter H2 pumping 50 / 75 / 126 L/s; CO about 12x (TiZrV, 0.4 L/s/cm² H2; texture gain ASSUMED). Perimeter gives 1.8 / 2.4 / 2.7x the middle line; edges + middle 2.8 / 3.4 / 3.7x. Layers multiply zones but optical access per layer falls to 1/N | **Textures:** HYBRID, smooth near the ion and rough or hex-comb on the far wall. **Placement:** edges + middle. **Stack:** a mode that needs a bench test | combination-only |
| PICK--2 GPU capsule tube + TwinPath ring seam | OPEN link like the thin necks of sausage links, chamber-like | pressure drop vs a straight tube: neck at 0.3 of body 13.25x; 0.5 gives 2.5x; 0.7 gives 1.32x. Ring hops unchanged: 42.7 / 37.3 / 32.0 | **Sausage neck:** YES if the neck is ≥0.6–0.7 of the body. Keep the valved-neck hybrid for fault isolation, plus neck-as-chamber | holds on free screen (no close compute art found) |
| PICK--3 capsule rack gaps as coolant channels | wraps, racks, all-one-unit, one mini-rack per thing, others | gaps give 16.9 / 19.4 / 24.4 % of volume as channels in every form. All-one-unit saves 3.4 / 6.5 / 10.1 % overhead vs one mini-rack per thing (overhead ASSUMED) | **Least overhead:** all-one-unit. **Isolation:** mini-rack per thing. **Both:** mini-racks docked into one unit | combination-only |
| PICK--4 GPU capsule PCM end caps + coolant core | does the path/polar stacking apply? | the nested "polar car cup" stacking (HNESTPACK1): a PCM sleeve gives 2 / 3 / 5x the contact area of end caps (L/r ASSUMED). Same 66.7 s per 100 g capacity, charged faster | **Path/polar: YES** for the GPU capsule, qubit jacket, cells and cables. Not inside the CPU logic | combination-only |
| PICK--5 qubit double jacket | extra jacket or sealed layer, empty or filled, between and/or ends; shapes, hybrids | radiative heat reaching the inner: 0.5 → 0.333 → 0.25 (1/(N+1)). Extra layer at both ends only: 0.433 | **Extra jacket: YES**, empty (vacuum) or MLI-filled. Gas fill loses. Sphere/capsule shape is best (4.84 / 5.25 area per V^2/3 vs cube 6.0) | combination-only (shield art) |
| PICK--1 graded link | answered by the others + the stuff | runs through pick1_link_modes_ and the everywhere map (46/50 side cells fit) | graded link in every side, all link modes kept | combination-only |
| PICK--2 two dimple depths | sealed-or-not part UNDER, side channels + bottom; AIR GAP | cylinder cell, side-only 0.176 W/K vs side + bottom 0.477 W/K = **2.71x**. Axial k 30.4 vs radial 0.20 W/mK (Drake 2014). | **Bottom part: YES**, both sealed plate and open/vented modes. **Air gap:** feasible as a selectable mode | combination-only; air gap per se anticipated (mode only) |
| PICK--3 adaptive amber band | PRISM to spread amber; better measuring; tongue + other methods | prism/spectral spreading gives 8 staged sub-bands (levels ASSUMED). Tongue/off-gas gives 2–30 min of lead (6.4 min in a DNV-GL test) vs 5–50 s for temperature amber = 2.4 / 38.4 / 360x | **Prism-amber: YES.** Best extra measure: **tongue (off-gas)**. All measures fused as a mode | combination-only |
| PICK--4 n+1 module in the one pack | inside one / all / some / spread / HIVE, into one superunit/superlink | 4 packs x 16 modules, p = 5 / 2 / 1 % (ASSUMED). Chance of an uncovered loss: hive with 4 pooled spares 25.29 / 1.18 / 0.06 % vs inside-all with 4 spares 60.61 / 16.68 / 4.83 %. Hive with only 2 pooled spares: 64.73 / 14.59 / 2.87 % | **HIVE wins** (needs the superlink/superunit connections). All placements kept | combination-only |
| PICK--5 hybrid fold | is FLAT best? shapes, sizes, whole/strips/dots/hex/comb/hollow; holes; flexible | packing: square dots 0.785, hex 0.907 (+15.5 %), strips about 0.95 (ASSUMED). Breathing holes keep 95 / 90 / 80 % of active area | **Flat whole sheet** is best per area when footprint is free. **Hex** beats dots. **Strips** are the best flexible form. **Holes** only where air-cooled. **Folded/flexible** when footprint is tight | combination-only |

## Air-gapped: what it is, and can we use it or execute the step, or both
- **What it is:** a computer with no wired or wireless link to any network. Data moves only by hand, or IN-only through a hardware one-way "data diode" (NIST CSRC; NIST SP 800-82; Waterfall US 7,649,452 B2).
- **Can we use it?** Yes. It is a selectable mode for the sealed/secret build: A = full air gap; B = air gap + one-way diode in; C = air gap + light-tight shielded case.
- **Can we execute the step?** Yes. It is a design mode, not a new invention: air gapping itself is anticipated.
- **Honest caveat:** the designs use light lanes and LEDs. Researchers have leaked data from air-gapped machines through LEDs at 10 b/s to >1 kb/s (Guri, arXiv 1706.01140). At those rates a 256-bit key leaks in 25.6 / 2.56 / 0.26 s. So mode C (light-tight case) is required if any of the light lanes are visible. The sealed specifics are named-only in the sealed file.

## Two-way, every side
Every adopted pick and every extra scored against all six sides (ADOPT10-ALL-SIDES-.json). Strongest partners by side:
- **GPU side:** INV124 / HSYSCOOL1.
- **Qubit side:** HQUBITBUILD1 / PCPU3IN1.
- **Batteries:** INV319 / PICK196.
- **CPU core:** INV140.
- **Superunit:** INV290 / INV286.
- **Other families:** PICK236 / INV275 / INV317.

Top new pair: PICK--4 x PICK236, scoring 3.883. The extras HADOPT-HIVE1 (3.77) and HADOPT-NEST1 (3.59) are the strongest new hubs.

## Standalone vs combination-only
- **Candidate new standalone keeper (free screen):** the open "sausage-neck" segmented GPU capsule chain. The narrow neck carries both the shared coolant run and the TwinPath/light link, with an optional valve or latch in the neck. No close compute art was found; the nearest is Intel EMIB US 8,064,224 B2 (a closed silicon bridge) and fluid couplings US 5,178,191. Confidence is LOW to MID: this is a free screen, so it needs a paid search.
- **Everything else is combination-only.** Air gap per se is anticipated and kept as a mode.

## Sealed
- 8 new optional design choices SC--1..8 (in sealed/ only).
- Named-only: SEAL-MIL-ADOPT10- and SEAL-AIRGAP-.
- Still-sealed choice count: 15 older (SC--1..5, SC--1..6, SC--1..4) + 8 new = **23**.
- The 10 picked are marked PICKED in SEALED-.md and SEALED-.md.

## Interpretation flags
- "path polar stacking" is read as the logged "polar car cup stacking" (HNESTPACK1: things nested inside things).
- If intended polarization lanes instead: polarization multiplexing doubles per-waveguide capacity, but it is known art (AvicenaTech US 11,815,712; GlobalFoundries US 10,429,581). It is kept as a mode on the TwinPath neck link.

No over-unity: every sim moves or stores heat and energy. None creates it.

## End checksums
END : 54/54 protected + 132/132 packets OK (scratch/verify-end-.log).

## ERRATA (Nov 28, 2026)
- "8 new optional design choices SC--1..8" and "Still-sealed choice count... = 23": the eight were PICKED in and are now the (PICK--1..8). Still sealed after: 15 older + 8 new SC--1..8 = 23. See run-adopt8-full-/RESULTS-.md.
- The pick-4 reading "path polar stacking = polar car cup stacking" is CONFIRMED . Polarization stacking was then tried as a separate mode (HPOLSTACK1).
- Sausage-neck "candidate standalone keeper": confidence lowered to LOW after nearer valve/isolation art was found (US 11,882,678; US 2025/0311172 A1; US 11,812,587). See PRIOR-ART-CLAIM-SCREEN-.md.
