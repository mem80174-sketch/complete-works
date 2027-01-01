# STEP 4 RESULTS - PRIVATE BUNDLE 11 (3D conical spread-entry wave)

**Date:** Sunday Dec 27, 2026 (PT) | **Inventor:** the project | **Status:** private working run, nothing filed, sent, or published.
**Scope:** the new wave - (Dec 27, 2026). Bundle 10 (MYSTERIUM-BUNDLE-10, 29 sheets, ready to sign) was not modified; checksums verified before and after.
**Honesty label:** all benchmark numbers are first-order software models (modeled, not taped-out silicon, not measured hardware).
**Content scope:** civilian commercial/industrial compute hardware and software only. Private mixes mentioned in are not reproduced and carry no number here.

## 1. Day-One all-against-all combine
- Engine: copy of the Bundle 10 engine (\`step4/run_bundle11_combine.py\`, from read-only copy \`backups/run_bundle10_combine.py.readonly-copy\`), same day-one loader, tag fix, and hub-fair scorer.
- **Total items:** 3,035 (Bundle 10 upgrade-2 run had 3,031; +4 new B11 knobs) | **Directed pairs:** 9,208,190 | **Messages counted:** 7,609 (7,601 + 8 new messages -)
- **Hub-fair scorer:** top10_concentration 0.3545 -> 0.1483; max hub share 0.5977 -> 0.2488 (under 0.40).
- Bundle 10 focus knobs (Parts I-IV) stayed in the registry so the new pieces were scored against them too.

### Important scoring caveat
The engine scores by keyword **tag overlap** (15 tags: make, thin, light, electron, heat, energy, compute, security, sense, bio, mobility, structure, mats, space, path). It does not test function. Two consequences showed up:
- \`B11_CONE_ENTRY\` has the same tag vector (compute, path) as \`B10_COLLATZ_FOLD\`, so its raw top list is identical to that knob's.
- \`B11_HG_RAPID_EXIT\` has only the tag (path), the same as \`B10_EVERY_LANE_SUB1\` and \`B10_PRIME_MOBIUS_PACK\`, so its raw top list is identical to theirs. "HoldGate", "door", and "exit" are not tag words, so this knob is under-described by the scorer.
- \`B11_3D_HEX_CUBE_STACK\` picked up the "energy" tag only because the tag pattern for energy contains the word "cube".
So raw top hits below are **weak generic matches**, not proven engineering fits. A second, labeled list ranks partners inside the compute / thermal / lane / stack family. Pair scores of 0.0 between some B11 and B10 knobs mean no tag link in the scorer, not that the ideas conflict.

## 2. Raw top open hits (engine order)
### B11_CONE_ENTRY (-)
1. INV434 1.8302 - LightGate deformed-loop directional store and release
2. PICK10 1.7834 - resonant micro-rings (public)
3. HSTAGE1 / INV115 1.7623 - Card 2 answer: filters, walls, gates, meshes, prisms placed in shapes
4. HMATMAKE1 1.7326 - materials-making angle
5. HWRING-T4537U1 1.7249 - wring-out energy release

### B11_3D_HEX_CUBE_STACK (-)
1. HSYSCOOL1 1.7749 - system-wide distributed cooling network 
2. INV453 1.7526 - graphite-free steel recovery furnace (the word "stack" drives this)
3. INV325 1.7298 - in-situ hunger model (generic)
4. HENG-ENGINE-FROM-DRAWINGS-T4128U1 / INV398 1.7189 - engine entries (generic)
5. INV411 1.7119 - alternating coolant channels in interlocking hex store layers
6. HLANE2 1.7094 - stacked / nested parallel-lane topology, 3D parallel stacks 

### B11_CERAMIC_THERMAL_FRAME (-)
1. HFUELBATT-INDEX-T4128U1 1.4910 - fuels/batteries index (generic)
2. INV396 1.4894 - fuels, batteries, energy conversion index (generic)
3. INV453 1.4857 - steel recovery furnace (generic)
4. INV319 1.4631 - new fuel combos (generic)
5. HENG-INOUT-FRAME-AND-ENGINE-T4128U1 1.4427 - outside/inside shapes as frames

### B11_HG_RAPID_EXIT (-)
1. HWRING-T4537U1 1.2606 - wring-out energy release (generic)
2. INV434 1.2159 - LightGate (generic)
3. HHYPERID-NEWSTATE-T4536U1 / HD1M / INV077 1.1712 - generic
4. HMATMAKE1 1.1688 - generic

## 3. Compute-family ranking (secondary, keyword-filtered, same engine scores)
Filter: partner text mentions compute, chip, GPU/HBM, memory, lane, interconnect, cache, silicon, thermal/cooling, ceramic, stack, crystal/optical, gate, throughput, wire. Still tag-based scores.

### B11_CONE_ENTRY
- PENTRY1 1.6951 - PUBLIC multi-face, side-entry, and bottom-entry packaging practice (prior-art flag for entry geometry)
- HC5THIN1 1.6909 - chip un-warp with thinning tech
- Within the wave: B10_3D_CUBE 1.1635, B11_3D_HEX_CUBE_STACK 1.0797, B10_HG_CARRY 0.9196, B10_CER_HEX 0.9102, B10_HYB_OPT_SI 0.8962, B10_INROAD_SWITCH 0.8810

### B11_3D_HEX_CUBE_STACK
- HSYSCOOL1 1.7749 - system-wide distributed cooling
- INV411 1.7119 - alternating coolant channels in interlocking hex store layers
- HLANE2 1.7094 - stacked / nested parallel lanes, 3D parallel stacks
- HGATE1 1.6953 - gate geometry / many gates of different sizes
- INV413 / HSANDLN-SHAPER1 1.6818 - alternating-turn sections inside wide and thin lanes
- Within the wave: B10_HG_CARRY 1.5294, B10_INROAD_SWITCH 1.3839, B10_3D_CUBE 1.3438, B10_CER_HEX 1.2014, B11_CERAMIC_THERMAL_FRAME 1.1445, B10_INV_PATH_BAL 1.1142, B11_CONE_ENTRY 1.0797, B10_HYB_OPT_SI 1.0765

### B11_CERAMIC_THERMAL_FRAME
- HSYSCOOL1 1.4254 - system-wide distributed cooling
- Within the wave: B10_CER_HEX 1.2061 (ceramic-hex panel), B11_3D_HEX_CUBE_STACK 1.1445, B10_3D_CUBE 1.1332, B10_INV_PATH_BAL 1.1186, B10_HG_CARRY 1.1089, B10_OVF_LANE 1.1019 (power-gated overflow layers)

### B11_HG_RAPID_EXIT
- PUNITIMP1 1.1349 - storage at top, HoldGate latch reference
- Within the wave: B11_3D_HEX_CUBE_STACK 0.9017, B10_3D_CUBE 0.8503, B10_HYB_OPT_SI 0.7859, B10_CER_HEX 0.5701, B10_HG_CARRY 0.5376, B10_INROAD_SWITCH 0.5151. Scores are low only because this knob carries one tag.

Full lists: \`step4/COMBINE-RESULTS.json\`, \`step4/B11-TAG-AND-FAMILY-RANKING.json\`.

## 4. First-order benchmark summary (see BENCHMARK-RESULTS.txt)
### A. Conical 3D spread-entry vs flat 90-degree T-junction bus (middle case, 256 endpoints, 8x8x4)
| | mean path | arrival skew | wire-energy proxy | mean arrival |
|---|---|---|---|---|
| Flat T-bus | 6.575 mm | 1122.5 ps | 1784.2 | 726.2 ps |
| Conical spread | 5.144 mm | 761.4 ps | 1316.8 | 514.4 ps |
| Change | -21.8% | -32.2% | -26.2% | -29.2% |
Worst (2048 endpoints) and best (compact pitch) cases: mean path -22.0% / -21.4%, skew -33.1% / -33.7%, energy -26.4% / -25.8%.
Honest limit: a balanced H-tree reference has **zero skew** but much longer paths (11.650 mm mean) and higher energy (3161.3). The cone beats the T-bus on skew, but it does not beat a deliberately length-matched tree on skew; its advantage over that tree is path length and energy. Cone skew is reduced, not removed.

### B. Cluster shape
| shape | nodes | mean hops | diameter | surface/volume | pairs within 2 hops | hops / nodes^(1/3) |
|---|---|---|---|---|---|---|
| cube solid 7x7x7 | 343 | 6.877 | 18 | 0.857 | 0.0533 | 0.983 |
| hex-prism solid R4 H6 | 366 | 6.015 | 13 | 0.924 | 0.0690 | 0.841 |
| hollow cube shell, door pairings | 448 | 7.353 | 21 | 1.071 | 0.0395 | 0.961 |
| hollow hex ring, door pairings | 324 | 6.039 | 13 | 1.667 | 0.0680 | 0.879 |
| hollow hex ring, no pairings | 324 | 8.564 | 19 | 1.667 | 0.0554 | 1.247 |
- **Hop winner: solid hex-prism** (shortest normalized hops, diameter 13, highest share of near pairs).
- **Cooling-surface winner: hollow hex ring with door pairings.** Door pairings are what make the hollow ring competitive on hops (mean hops 8.56 -> 6.04, diameter 19 -> 13). Its inner surface helps cooling only if the cavity is a real coolant or heat-extraction path.
- Hollow cube shell with pairings did not beat the solid hex-prism on hops or diameter.

### B2. Ceramic thermal frame (8 layers, 12x12 mm, 40 W, modeled)
- Bare stacked silicon: hottest-layer rise 12.14 K; headroom to a 60 K rise = 197.7 W.
- AlN frame 0.25 / 0.50 / 1.00 mm: rise 9.00 / 7.12 / 5.00 K; headroom 266.8 / 337.0 / 480.0 W (+35% / +70% / +143%).
- SiC 0.50 mm: headroom 420.7 W. 50-70% composite (modeled 150 W/mK) 0.50 mm: 320.4 W. Si3N4 0.50 mm: 270.9 W.
- Sensitivity: with low-resistance hybrid bonds and the ceramic **not** in the vertical path, bare 1447 W vs AlN 0.50 mm 1584 W (+9%). If a 0.50 mm AlN spreader sits **in** the vertical heat path with hybrid bonds, hottest rise goes 1.66 K -> 4.01 K, i.e. worse. So the ceramic helps most as a lateral spreader / perimeter frame when bonds or vertical paths are resistive, and thick ceramic between tiers can hurt a well-bonded vertical path.

### C. Exit bay (64 lanes, 8 clusters, 6,000 cycles)
| case | offered/cyc | single door throughput | single mean stall | 8 HoldGate doors, 8 channels throughput | multi mean stall |
|---|---|---|---|---|---|
| light 0.379/cyc | 0.379 | 0.379 | 0.297 cyc | 0.379 | 0.000 cyc |
| middle 0.768/cyc | 0.768 | 0.768 | 1.429 cyc | 0.768 | 0.000 cyc |
| overload 3.806/cyc | 3.806 | 1.000 | 2212 cyc | 3.806 | 0.005 cyc |
| bursty overload 13.75/cyc | 13.751 | 1.000 | 2849 cyc | 8.000 | 1324 cyc |
- Below one packet per cycle, both deliver everything; the multi-door bay mainly removes queueing stall (1.43 -> 0.00 cycles in the middle case).
- Above one packet per cycle, the single door caps at 1/cycle and backs up; 8 doors reach up to 8/cycle.
- **If the 8 doors feed only 1 shared downstream channel, the multi-door bay falls back to the single-door result** (1.0/cycle). The gain needs matching interconnect channels.
- HoldGate exact-sum drift: **0.000000** in every exit case and in the 100,000-value residual-carry check with final flush.
- Stagger is modeled as service ordering only; no extra phase-wait cost was charged.

## 5. Tier C / M / P civilian build recommendations (for a possible Bundle 11 provisional; project decides)
Each tier holds multiple options.

**Tier C - commercial, day one, existing fabs**
- C1: Software-only logical 3D mapping: conical spread-entry scheduling from the one logical front door (64/205,094 universal chip translator) into cube or hex-prism lane clusters held in local cache / GPU register shuffles, draining to multi-door HoldGate exits. Runs on flat 2D chips.
- C2: Standard HBM / 2.5D stacked silicon with a thin ceramic (AlN or Si3N4) heat spreader lid or perimeter frame, multi-channel exit fabric.
- C3: FPGA / RTL prototype of cone fan-out + 8 HoldGate-fenced exit doors for NDA demo traces.

**Tier M - middle, advanced packaging**
- M1: True 3D-stacked silicon logic tiers with hybrid bonding, hex-prism cluster floorplan, 0.25-0.50 mm AlN or SiC lateral spreaders tied to a perimeter frame (keep thick ceramic out of a well-bonded vertical path).
- M2: Hollow hex-ring clusters with door pairings across a coolant-carrying cavity, plus power-gated overflow layers from Bundle 10 Part III.
- M3: Ceramic-composite (50-70%) interposer frame using silicon-bearing mixes only as generic composite descriptions; any private mix stays private.

**Tier P - top-end**
- P1: Optical-crystal all-in-one core  with bonded silicon edge, 3D hex-prism or hollow-ring clusters, AlN/SiC frame, cone spread-entry and staggered multi-door HoldGate rapid-fire exit into a multi-channel fabric.
- P2: P1 plus Bundle 10 Part IV sandwiched sub-1 / wide lanes, in-road switching, and chunked folding inside each cluster.
- P3: P1 with hollow-ring door pairings and cavity cooling as the highest modeled cooling-surface option.

## 6. Carry-forward
If project turns this into a Bundle 11 packet, carry: the four B11 pieces, the within-wave pairings in section 3, the benchmark caveats (H-tree skew, shared-channel exit limit, ceramic-in-path penalty), and public entry-packaging practice PENTRY1 as a prior-art flag. Prior-patent and prior-art searches are still required before any filing.
