# STEP 4 SUPER-COMBINE & SIMULATION RESULTS (MYSTERIUM-BUNDLE-10)

**Date:** Dec 27, 2026 | **Inventor:** the project | **All 15 Unit-Test Assertions:** PASSED (100%)

## 1. Day-One Combine Metrics
- **Total Items:** 3025 | **Directed Pairs Evaluated:** 9,147,600 | **Messages Checked:** 7,595
- **Hub-Fair Scorer:** `top10_concentration` dropped from `0.3555` to `0.1485`; `max_hub_share` dropped from `0.5987` to `0.2489` (< 0.40 threshold).

## 2. Verified Open Step 4 Combinations (Mandatory Carry-In to Spec & Claims)
### B10_HG_CARRY
1. **HRAILTHRU1** (score `1.7564`): settle the open absolute throughput of the rail and light path with all of the stuff ("") path ca
2. **PICK10** (score `1.6397`): Resonant micro-rings (public) to lower the all-optical switching power in RV1 further. spider factory robot arm leg build drive trailer
3. **INV081** (score `1.636`): Prism reflective coatings: reflective/mirror coatings on any or all of a prism's different surfaces (chosen per surface) to help speed up, focus, lower power co
4. **INV392** (score `1.633`): INNER-GYRO SHAPE-WITHIN-SHIP, SCALABLE:  uses  anythin
5. **INV453** (score `1.6274`): TIERED GRAPHITE-FREE STEEL RECOVERY FURNACE & STEEL-PLANT STACK/SLAG/DUST REFINERY (Filed Dec 23, 2026 - U.S. Provisional 64/228,045 (Conf 5598, PC 86609856, $6

### B10_3D_CUBE
1. **INV453** (score `1.8826`): TIERED GRAPHITE-FREE STEEL RECOVERY FURNACE & STEEL-PLANT STACK/SLAG/DUST REFINERY (Filed Dec 23, 2026 - U.S. Provisional 64/228,045 (Conf 5598, PC 86609856, $6
2. **HSYSCOOL1** (score `1.8386`): the system-wide distributed cooling network : build the cooling so it runs through the entire system, so as many sub-pieces inside every component (chip
3. **H-HYPERID-STD-1** (score `1.7883`): Standalone HyperID (MYSTERIUM-HID-001) deterministic hardware-routed identity, color-binning, and low-heat switching fabric; compute security path light. Verbat
4. **HFULLLOOP1** (score `1.7697`): FULL combine loop of all the filed and unfiled inventions, everything both ways /  (
5. **INV452** (score `1.7683`): PRE-DEPLOYED MODULAR MESH-WEAVE MARS/LUNAR STARSHIP CATCH-CRADLE & UNLOADING PAD (Filed Dec 22, 2026 - U.S. Provisional 64/227,522 (Conf 7243, PC 86581577, $65.

### B10_CER_HEX
1. **INV396** (score `2.0288`): the FUELS, BATTERIES AND ENERGY CONVERSION: INDEX + DERIVED INPUT (they are NOT gone; this row only points to the existing text, no new spec): #319 new fuel + b
2. **INV295** (score `2.0057`): FOOD SECURITY + SELF-SUFFICIENT FARMS: "Concepts to make sure ppl don't go hungry"; self-sufficient farms run by people brought in to operate them (staffing/imm
3. **HENG-INOUT-FRAME-AND-ENGINE-T4128U1** (score `2.0057`): BOTH USES kept and tried: the outside/inside shapes (photo shape both in and out + the three sketch drawings) as the FRAMES, and one or more as possibly 
4. **HFUELBATT-INDEX-T4128U1** (score `1.9408`): INDEX (pointers to the existing text, no new spec) of the fuels, batteries and energy conversion, so later runs stop re-searching: #319 new fuel + best fuel/pow
5. **INV403** (score `1.9339`): STEAM-RISER-PRESERVING HEATING RETROFIT = PN-6 (packet JX-PPA-028; this row only POINTS to the packet title and the pick, no new spec): packet title "Steam-rise

### B10_OVF_LANE
1. **HSPILL1** (score `1.8631`): #295 food/heat farm plus garbage-loop digester CO2 into greenhouses  farm greenhouse co2 heat food garbage
2. **HHYPO1** (score `1.8103`): Roman hypocaust-style wall/water heating and cooling principles (relay summary) wall heat cooling water
3. **PICK-SC5** (score `1.8103`): the pick: hypocaust folded as dependent in C2+C3 wall loop with fibre-ice/PCM; standalone kit kept heat cooling wall water ice
4. **HHURWEAK1** (score `1.8103`): weaken the storm or any other good or better outcome: cool sea, drag arrays, early seedlings, surge gates  cool water protect
5. **INV100** (score `1.8103`): Ocean-wave + water-viscosity / oscillatory-flow lever: apply the principles behind ocean waves and water viscosity as  wave

### B10_HYB_OPT_SI
1. **HSYSCOOL1** (score `1.6522`): the system-wide distributed cooling network : build the cooling so it runs through the entire system, so as many sub-pieces inside every component (chip
2. **INV285** (score `1.6265`): EYE-LIKE SENSING of all kinds: compound arrays (wide view, no moving parts), mantis-shrimp polarization/multi-band via the prisms and polarity flaps, cat-tapetu
3. **HSTAGE1** (score `1.6242`): the addition to the Card 2 answer (extends HC2ANS1): place filters, walls, or other already-the shapes (gates, meshes/teeth, prisms, converters, coating
4. **INV115** (score `1.6242`): Addition to the Card 2 answer: place filters, walls, or other elements of any shape or design already on record (gates, meshes/teeth, membranes, prisms, converters
5. **HGATE1** (score `1.6142`): the gate-geometry / multi-gate lever : try making the gate (bottleneck) larger, smaller, or a different shape, and also try many gates of different size

## 3. Extra Simulation Summary (Worst / Middle / Best Cases)
- **Part I - Early-Exit HoldGate Rescaling (64x64 matmul, depths 16/32/48/64):**
  - 4-bit static no-boost (worst): MAE vs quantized product `0.1659` to `0.2672`, sum drift up to `25.28`.
  - 4-bit Early-Exit HoldGate + T=1 carry + exact flush (middle): MAE vs quantized product `0.000000`, sum drift `0.000000` at all 4 exit depths; MAE vs FP64 `0.2298` (d=16) to `0.6083` (d=64).
  - 8-bit Early-Exit HoldGate + T=1 carry + exact flush (best): MAE vs quantized product `0.000000`; MAE vs FP64 `0.0126` (d=16) to `0.0342` (d=64).
- **Part I - 3D Compute Cube vs 2D Flat Grid (~2,560 nodes):**
  - Flat 2D `51x51x1`: diameter `100` hops, mean `33.987` hops.
  - Elongated 3D `8x64x5` (worst): diameter `74` hops (-26.0%), mean `25.553` hops (-24.81%).
  - Balanced 3D `16x16x10` (middle, exact 2,560 nodes): diameter `39` hops (-61.0%), mean `13.925` hops (-59.03%, `0.4097x` relative wire energy).
  - Cubic 3D `14x14x14` (best, 2,744 nodes): diameter `39` hops (-61.0%), mean `13.929` hops (-59.02%).
- **Part I - Hybrid Optical-Crystal + Bonded-Silicon-Edge Co-Design:**
  - Worst (180 ps O-E-O): `225 ps` cycle (`4.44 GHz`), `0.42 pJ/MAC`.
  - Middle (65 ps co-packaged): `93 ps` cycle (`10.75 GHz`), `0.16 pJ/MAC`.
  - Best (22 ps monolithic bonded): `37 ps` cycle (`27.03 GHz`), `0.07 pJ/MAC`.
- **Part II - Ceramic-Hex (r=10 mm) Tube-Foam Sandwich Panel:**
  - Tier C Mild Steel (1.2 mm A36): `21.16 kg/m2` (-55.1% vs 6 mm steel), `R_min = 1.45 m`, buoyant (`874.3 kg/m3`), `R_th = 0.365 m2K/W`.
  - Tier C E-Glass/VE (4.0 mm): `17.84 kg/m2` (-62.1% vs 6 mm steel), `R_min = 1.29 m`, buoyant (`660.7 kg/m3`), `R_th = 0.502 m2K/W`.
  - Tier M 5083 Marine Al (1.8 mm): `24.48 kg/m2` (-48.0% vs 6 mm steel), `R_min = 1.71 m`, buoyant (`683.8 kg/m3`), `R_th = 0.355 m2K/W`.
  - Tier P 5083 Marine Al (2.0 mm) + GEM/HyperID: `29.71 kg/m2` (-36.9% vs 6 mm steel), `R_min = 1.83 m`, buoyant (`645.9 kg/m3`), `R_th = 0.423 m2K/W`.
- **Part III - Power-Gated Congestion-Triggered Overflow Lane (4,000 cycles, 8 base + 4 overflow):**
  - Worst (95% sustained, 3-cycle wake): `0` dropped ops (vs `3,746` narrow), P99 queue `25` (vs `56`), `11.49%` static power saved vs always-on wide.
  - Middle (75% bursty, 2-cycle wake): `0` dropped ops (vs `1,583` narrow), P99 queue `20` (vs `56`), `22.09%` static power saved vs always-on wide.
  - Best (60% spiky, 1-cycle wake): `0` dropped ops (vs `678` narrow), P99 queue `16.01` (vs `56`), `27.34%` static power saved vs always-on wide.
---
## Part IV Expansion Update (Dec 27, 2026 -  to)
- **Updated Step 4 Totals:** `3,029` items, `9,171,812` directed pairs, `7,599` messages checked, `HSYLCTL1` present in registry (`$0` commercial credit, strictly excluded from open rankings).
- **Hub-Fair Scorer:** `top10_concentration` `0.3551 -> 0.1483` | `max_hub_share` `0.5972 -> 0.2486`.
- **Part IV Focus Knobs Added & Carried Into Spec/Claims (25-34):**
  - `B10_SANDWICH_SUB1` (top open: `HFILED269` 1.6167, `PICK79` 1.6064, `INV334` 1.6064) -> `part4_sim/sim_part4.py:bench_sandwiched_sub1`
  - `B10_INROAD_SWITCH` (top open: `PICK210` 1.5992, `HRAILTHRU1` 1.5359, `INV322` 1.5219) -> `part4_sim/sim_part4.py:bench_inroad_vs_tollbooth`
  - `B10_INV_PATH_BAL` (top open: `HFUELBATT-INDEX-T4128U1` 1.9757, `INV295` 1.9647, `PPATHFD1` 1.8967) -> `part4_sim/sim_part4.py:bench_inverse_path_balancing`
  - `B10_COLLATZ_FOLD` (top open: `INV434` 1.8311, `PICK10` 1.7841, `INV115`/`HSTAGE1` 1.7631) -> `part4_sim/sim_part4.py:bench_collatz_chunked_folding`
- **Part IV Unit Tests:** `13/13` assertions PASSED (`part4_sim/PART4-TEST-OUTPUT.txt`).


---
## Part IV Upgrade 2 (Dec 27, 2026)
- Items 3,031; directed pairs 9,183,930; messages counted 7,601; top10_concentration 0.3546 -> 0.1482; max_hub_share 0.5968 -> 0.2484.
- New knobs: B10_EVERY_LANE_SUB1 and B10_PRIME_MOBIUS_PACK. Both returned the same top open partners: HWRING-T4537U1 1.2609, INV434 1.2163, HHYPERID-NEWSTATE-T4536U1 1.1714, HD1M/INV077 1.1714, HMATMAKE1 1.1692. These are weak generic matches and are carried into spec Section 8 items 9-10, Table 4C, and claims 35-40.
- Sims: part4_sim/sim_part4_upgrade2.py.
