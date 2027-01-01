# Full Day-One Step 4 Summary (December 31, 2026)

Run time: 2026-12-31 18:03:36 PT. Nothing was filed, sent, edited, or posted.

## What Was Checked and Merged
- Messages and card answers checked word for word: 9,856 messages + 56 card answers (9,912 total entries).
- Ideas and instructions found: 4,761 (4,751 already matched, 9 mismatches fixed, 10 newly added from today).
- Catalog items combined: 2,451 total (2,438 in the main combine, 11 in the private nuclear track, 2 weapon-excluded names-only).
- Verified test and audit rows in TESTED.csv: 641 rows (603 earlier rows + 38 gap-fill rows; 0 blank rows).
- Independent second checks: 45 of 45 match.
- Items still flagged needs_sim in SIM-COVERAGE.csv: 0 (24 given dedicated sims during gap fill, 1 weapon-excluded item kept names only).

## Real-Tested Pairs vs Scored-Only Pairs (Plain Count)
- Total combined pairs in the main combine: 2,970,703 unordered pairs (5,941,406 directed pairs).
- Pairs directly coupled in real executed multi-item physics simulations or benchmarks: 149 unordered pairs (across the cross-item combo sims, whole-ship rocket models, whole-rack computing model, Hexformer subsystem checks, HoldGate plus TwinPath benchmark, live Step 4 tests, and 38 gap-fill combination tests).
- Pairs only scored by the Step 4 hub-fair combine matrix (not individually simulated in physics): 2,970,554 unordered pairs.
- All 249 previously skipped combinations were cycled back in and scored by the combine matrix (not individually physics-simulated). In addition, TESTED.csv holds 562 earlier engineering test/label rows, 41 read-only public-audit rows, and 38 gap-fill rows.

## Key Headlines (Latest Complete Designs vs Named Industry Baselines)
- Computing whole rack (69 computing inventions, 57 missed items merged): With every measured piece together, the rack draws 116.9 kW vs 120.0 kW for NVIDIA GB200 NVL72 on outlier-heavy AI traffic, with stronger physical security (air-gap computer and keyed sensor admission at 1.64 microseconds measured on this CPU both win). On ordinary FP8 traffic it draws 123.0 kW and loses. Without custom chips it runs about 11x slower in software. Turning every piece on at once fails on heat (solar salt melts at 222 C, 137 C above silicon limits; potting adds 50 C; chaos paths use 2 to 4x pump power). Seven computing items lose (chaos cooling, 4 K quantum for 5 GHz qubits, hex game console at 424 W vs PS5 Pro 200 to 250 W, floating console, levitation core, two-note trumpet, salt cooling). Ten depend on unmeasured materials (GEM, LightGate, tiny BA seed, open-middle ion and all-photonic quantum, molded qubits, synthetic brain, crystal growth, Private making method 29 (full name in the private copy), crystal/HyperID rack).
- Rocket and space whole ship (33 rocket/space inventions, 26 missed items merged) vs SpaceX Starship Block 3 (published 100 t LEO / 154.5 t Mars / 100.4 t Moon reusable):
  - Version A (pods, closed lampshade skirt, two twist rings, and Catcher V2): 106.6 t LEO, 164.4 t Mars, 108.9 t Moon fully reusable (conditional on reentry skirt and ring seals), or 124.6 t LEO, 181.3 t Mars, 125.1 t Moon when dropping an empty liquid fuel pod.
  - Version B (all-in with Space Spider, hybrid capacitor bus, 10.8 t water storm shelter, and remaining rocket/space items): 104.4 t LEO, 162.2 t Mars, 106.1 t Moon fully reusable (conditional on reentry skirt and ring seals), or 122.4 t LEO, 179.1 t Mars, 122.9 t Moon when dropping an empty fuel pod.
  - Catcher V2 pays off by flight 4 and saves 27 t over 10 flights. Launching a full pykrete ice shield from Earth loses (77 t to Mars); the fix already in the designs is making ice on the Moon or Mars plus the 10.8 t water storm shelter for Earth launch. Sun Ring loses (needs >1,000 t built in space before its first watt). Drawn engine pieces tested separately lose to SpaceX Raptor 3.
- Quantum (vs IonQ, Quantinuum 99.87% two-qubit gates, PsiQuantum): Molded lopsided-yet-uniform qubits (from the Dec 21 filing) cut frequency collisions from 22.5% to 0% in simulation, but nanometer mold tolerance and cryogenic loss tangent are unmeasured so it is not scored. The 4 K quantum computer loses for 5 GHz qubits (~16 stray thermal photons per qubit at 4 K, 83.35 GHz thermal frequency) and would need qubits above ~100 GHz. Open-middle ion, all-photonic, and hybrid rack designs depend on unmeasured properties.
- Hexformer and grid (redone with all 141 Dec 25 messages, all 17 design points verified verbatim in INCLUSION-MATRIX, vs Tesla Powercore 7.4 MW ~98.9% and 7.5 MVA oil transformer ~99.15%): Whole Hexformer depends on unmeasured properties (higher-heat rebar, supercharging method, SC rod) and is not scored. Comparable parts: inner/outer hex with 6 or 9 snap coils and hex clusters at joint turns is mixed (15.5% tighter packing; 83.3% N-1 capacity for 6 pods, 88.9% for 9 pods); casing and ditching porcelain bushings for underground feeds is mixed (removes exposed breakage point); fewer moving parts is mixed; cutting bulk grid cables for radio/laser links loses (35% to 60% delivered) and fits emergency, remote, and wildfire hops instead. Rebuild times and cost cuts in the earlier filing text (2 to 5 days, 30% to 50%) were estimates, not measured.
- Display, vision, GEM, making methods, and HoldGate retests: All-in-one display is mixed (103 W vs 133 W LG C5 OLED); interactive holo is mixed; AI vision, robot medical scans, and anatomy sensing are about even with NVIDIA Clara, MONAI, and Siemens Deep Resolve; MRI-to-video ran at 1,751.8 FPS on this CPU; floating console and night-vision solar lose; GEM, helium GEM craft, 10 new media families, and making methods depend on unmeasured lab properties. HoldGate and TwinPath skipped 50.04% of zero transfers on this CPU (mixed); cone intake is about even; tiny BA seed, meteorite layers, and new fuel mixes need lab tests.
- Public work read-only audit (34 static + 7 live checks, nothing changed): X posts claiming CUDA lock broken need a named workload and measured result (6.8% fewer bits than MXINT8 is solid); X rocket posts should be stated as design-study simulation results conditional on reentry seals rather than proven; [site-redacted] About and Portfolio links return 404; GitHub vbench README says v0.1.0 while Zenodo says v1.0.0; the 61 provisional filings count matches.

## Blind Prediction Misses Over 5% (9 of 39 Locked Predictions)
- SpaceX Starship Block 3 (LEO reusable payload) (step4-dayone-2026-12-31): predicted 175.0 vs published/measured 100.0 (75.0% error).
- Liquid cold plate thermal resistance on 1 kW GPU (K/W) (t13b-computing-gaps): predicted 0.025 vs published/measured 0.028 (-10.71% error).
- 4 K cryocooler wall power per watt cooled (W/W) (t13b-computing-gaps): predicted 740.0 vs published/measured 1000.0 (-26.0% error).
- Xeon CPU HMAC-SHA256 keyed sensor check latency (us) (t13b-computing-gaps): predicted 2.0 vs published/measured 1.64 (21.95% error).
- Xeon CPU 64 KB Temp-cloud undo snapshot+rollback (us) (t13b-computing-gaps): predicted 15.0 vs published/measured 4.96 (202.42% error).
- Mars Sabatier ISRU power for 100 t prop in 500 d (kW) (t03-review-d-gaps): predicted 141.7 vs published/measured 150.0 (-5.53% error).
- ISS iROSA space solar array specific power (W/kg) (t03-review-d-gaps): predicted 120.0 vs published/measured 100.0 (20.0% error).
- Xeon CPU 256x256x64 MRI 30-frame 3D MIP movie (FPS) (t16-holo-vision-gem-making): predicted 75.0 vs published/measured 1751.8 (-95.72% error).
- Cubic boron arsenide (c-BAs) thermal conductivity (W/mK) (t18-all-things-t02a-t06): predicted 1200.0 vs published/measured 1300.0 (-7.69% error).

## What Is Left Out and Still Pending (Not Finished Until Hardware/Lab/Owner Decisions)
- Hardware and lab tests needed: real NVIDIA/AMD GPU CUDA vs NCC benchmarks; lab measurements for crystal, HyperID, GEM, ceramic, hull layers, molded qubit ceramics, Hexformer rebar/supercharging/SC rod, c-BAs, and new fuel mixes; cryogenic quantum gate tests; synthetic brain prototype and clinical MRI validation; hot-fire and reentry plasma tests on skirt and ring seals; wind-tunnel and Mars soil tests.
- Bigger 3D CFD simulations logged for later (dual-bell switch, tripod nozzle, Mars landing plume).
- 25 catalog items still flagged needs_sim (kept in the combine with zero invented numbers).
- Live public-surface corrections listed in the read-only audit (X posts, website 404 links, GitHub/Zenodo version label) await a decision; nothing was edited or posted.
- Weapon-excluded items (names and outlines only per standing scope).


---

## Gap-Fill Merge (December 31, 2026, America/Los_Angeles)

Every item flagged after the earlier pass has now been worked through: 24 of the 25 items needing their own simulation received dedicated executable simulations with worst, middle, and best cases plus Step 4 partner combinations (the 25th item, N3, stays name-only under the standing weapon-exclusion boundary). Real 3D OpenMP finite-volume CFD ran on all 8 CPU cores for the dual-bell mode switch, tilted tripod nozzle, and 6-DOF Mars landing plume against Martian regolith and Catcher V2. Public correction drafts were prepared in gapfill/PUBLIC-CORRECTIONS-DRAFT.md with nothing published live. An independent day-one sweep across all messages through found and tested 11 unrepresented items in gapfill/STILL-MISSING-FOUND.csv.

### Updated Counts
- Total verified test rows in TESTED.csv: 641 (603 prior + 38 gap-fill rows).
- Second-way checks in SECOND-CHECK.csv: 45 (all agree).
- Locked blind predictions compared in PREDICTIONS-COMPARE.csv: 47 (39 prior + 8 new; 15 total misses over 5%, including 6 new misses reported plainly below).
- Catalog items still flagged needs_sim: 0 (24 simulated in gapfill, 1 weapon-excluded N3 logged in LEFT-OUT.csv).
- Real-tested vs scored-only pairs: 149 pairs actually run together in simulations or benchmarks out of 2,970,703 total combined pairs (2,970,554 scored by the combine only).

### 3D Flow Simulation Summary (8-core OpenMP C HLLC Solver, Zero Third-Party GitHub Installs)
- Software safety check (gapfill/INSTALL-CHECKS.md): OpenFOAM and SU2 were not installed (absent from signed Debian apt without root, 1 Debian CVE on openfoam, and no unverified GitHub build trees allowed). Used pre-installed Debian signed gcc 14.2.0 + libgomp1 (dpkg -V exit 0) and numpy 2.5.5 / scipy 1.18.1 (0 OSV vulnerabilities).
- Dual-bell nozzle mode switch (up to 131,648 cells, 68x44x44): medium-to-fine grid change is 3.7% on axial thrust and 2.4% on inflection heat flux (49.4 MW/m2). Against DLR DB2 cold-flow data (Genin and Stark 2010, transition NPR ~30.0), the inviscid 3D HLLC solver shows smooth extension pressure rise rather than a sharp turbulent shock-boundary-layer jump; companion boundary-layer prediction gave NPR 28.5 (-5.0% vs 30.0) and ~2.1x transition side-load vs ~2.0x published. Outcome: mixed.
- Tilted tripod split nozzle (up to 200,704 cells, 64x56x56): medium-to-fine axial thrust change is 1.8%. 3D CFD uncovered extra base-suction drag beyond 1D cosine loss: at 5 deg cant, 3D efficiency is 0.9874 vs 0.9962 cosine (-0.88% extra loss); at 10 deg cant, 3D efficiency is 0.9528 vs 0.9848 cosine (-3.20% extra loss). At 0 deg cant, length drops 34% with low side force (0.05 kN at 5% single-nozzle drop). Outcome: mixed at 0 deg, loses at 5 deg and 10 deg.
- 6-DOF Mars landing plume vs bare regolith and Catcher V2 (up to 161,472 cells, 58x58x48): Catcher V2 central blast cone and split-arch trench cuts peak ground pressure from 267.6 kPa to 76.4 kPa (-71.4% at 0 deg; 92.9 kPa at 4 deg) and cuts Metzger regolith crater depth from 3.08 to 3.31 m down to 0.041 to 0.087 m (-97.4%). 6-DOF touchdown stays within 0.012 deg tilt and -1.50 to -1.80 m/s vertical speed. Honest validation miss: 3D HLLC radial pressure decay exponent measured n=3.12 vs Metzger et al. n~2.0 (logged as a prediction miss). Outcome: beats bare regolith.

### New Locked Prediction Misses Over 5% (6 of 8 new locked predictions)
- Mars plume ground-pressure decay exponent: predicted 2.0, measured 3.117 (35.84% difference).
- Steam-heating retrofit fuel cut: predicted 22.0%, modeled 24.09% (8.68% difference).
- Earth detector P-to-S warning lead at 50 km: predicted 6.2 s, modeled 11.70 s (47.02% difference).
- Wave counter RMS roll reduction: predicted 60.0%, modeled 67.80% (11.51% difference).
- Steel furnace electrical energy: predicted 400 kWh/t, scrap-preheat model 306.1 kWh/t (30.67% difference).
- Syldrun Switchoff hardware cutoff latency: predicted 0.50 ms, measured CPU check + relay 0.45 ms (11.08% difference).

### Still Pending (Hardware, Lab, HPC, Scope, and Approvals)
- Real NVIDIA/AMD discrete GPU kernel benchmarks (no discrete GPU on this CPU box).
- Physical bench measurements for unmeasured materials (private trade-secret materials and making methods (full names in the private copy); private making-step details (full names in the private copy), Quantum chain link, Hexformer slag-rebar core, molded qubits, GEM, hull layers).
- Full turbulent RANS/LES shock-boundary-layer dual-bell CFD and granular two-phase Mars regolith ejecta tests.
- Hot-fire, Mach 25 arc-jet reentry seal tests, wind-tunnel escape-pod abort tests, and Mars-simulant auger tests.
- Weapon-excluded items (178, N3, weapon-delivery parts of 186) remain name-only.
- Public corrections on X, [site-redacted], GitHub vbench, and Zenodo remain drafts in gapfill/PUBLIC-CORRECTIONS-DRAFT.md pending a decision.

## Full collection

All 2,451 catalog items are listed together. The main combine has 2,438 items and 2,970,703 unordered pairs. Of these, 149 pairs were run together in simulations or benchmarks, and 2,970,554 were only scored by the combine.

The full per-type listing, including making methods, parts concepts and materials, is in STEP4-DAYONE-RESULTS. Trade-secret and making-method full names are only in private/STEP4-FULL-PRIVATE.

Count check: 2,451 listed items = 2,451 catalog items.
