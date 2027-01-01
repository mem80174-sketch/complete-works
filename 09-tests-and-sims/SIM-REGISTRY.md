# SIM REGISTRY (private, mode 600)

the rule : log these sims and any future sims so all bases are covered.

**Rule for every loop:** it must START with `coverage_audit.py` (in 09-new-ideas/fresh-sim-2026-11-16/, rules in coverage_lexicon.json) and must LOAD ALL REGISTERED SIMS below (vsms.py, v2sims.py, their plug-ins vsms_plugin.py / v2_plugin.py, vsms_items.py, and the combine / family / lock / software lanes). A sim that is not in this file does not count as covered. After each loop, add new sims here and re-run the audit; the gap list below is regenerated from it.

Status words: **in-combine** = enters the combine or items as a knob; **plug-in** = pluggable option built and tested, loaded by the loop; **first-pass** = estimate only, no combine hook; **earlier-screen** = screened in an older round only. All numbers are estimates (A), worst / middle / best.

## 1. Combine, items, families, lock, software, nuclear models

| Model | Script path (under 09-new-ideas/fresh-sim-2026-11-16/ unless absolute) | What it covers | Status |
|---|---|---|---|
| AI-stack combine (knobs mem, omtune, m, tim, fz, route, xchip, brains, core, qubit, base, pyk, qp, ql, tower, msg) | work-ultimate-2026-11-19/ultra_combine.py (+ fm.py in work-final-2026-11-19) | optical lanes (#0316-0319 family), memory tiers, towers, freezer, brains/core, quantum knobs, message paths A-D | in-combine, plateau r6 |
| Group-2 materials and items M1-M7, PPA-1..6 | work-ultimate-2026-11-19/ultra_g2.py; models2.py in work-race-g1-2026-11-19 | coolants, heat stores, covers, surfaces, structure, base, superconductor; place items | in-combine, pass 16 |
| Families (cold stage, linked holders, photon source, quantum memory, PPA families) | work-ultimate-2026-11-19/ultra_fam.py | quantum / cold-stage and family sims | in-combine, pass 11 |
| Lock stack (keys, clocks, gears, mazes, boards, cipher) | work-ultimate-2026-11-19/ultra_lock.py, lock_truth.py | the lock/key/clock/game ideas | in-combine, r4 |
| Audits (tier cap, waterfall, sensitivity, regret) | work-ultimate-2026-11-19/final_audit.py, extra_checks_final.py, checks_super.py | accuracy checks | in use every loop |
| Syldrun software lane (translator, overflow split / grow / divide-by-zero, memory, commands, layers, tiers, DMZ, mesh, restamp) | 11-software/10-software-code/swstack ; tests/test_all.py | the chip arithmetic (#1051, #1059, #1073, #1106), DMZ (#0969, #0993, #1025), restamp (#0990) | in-combine as software lane; safety 10/10 |
| Earlier screens (exotic: superfluid, supersolid, supergas, ionization; reverse mode; derating) | work-final-2026-11-19/exotic.py ; DERATING-2026-11-18.md | #0803, #0924-#0926, #0913 and reverse-loop items | earlier-screen |
| Nuclear | work-final-2026-11-19/NUCLEAR-SUMMARY-SECURE-2026-11-19.md and NUCLEAR-RACE-2026-11-19 (separate secure files) | nuclear tiers; N1 30 MWt +50% and N2 +2.5%  kept as tested options, to be included in the nuclear tiers later | separate; not opened or merged here |

## 2. VSMS sims (vacuum, sound, magnet, shape)

Script: work-vsms-2026-11-19/vsms.py (results ck/vsms_results.json); plug-in vsms_plugin.py (towers S1, path DH); items vsms_items.py (vacuum-panel pseudo-materials); checks vsms_checks.py; test test_plug.py.

| ID | Idea | The words (message #) | Status |
|---|---|---|---|
| VAC-1 | Vacuum-insulated panels (VIP) on the insulated stores (Lifehaven battery wall, ice module envel | #0673, #0674 | plug-in (items: vip_w/m/b) |
| VAC-2 | Light travelling in vacuum / air-core (hollow-core) instead of glass: flight time | #0673 | plug-in (path DH) |
| VAC-3 | Vacuum gap inside a heat path (between tower layers / base): what it does to heat flow | #0673 | first-pass |
| SND-1 | Sound / ultrasonic vibration to boost the coolant heat transfer at the towers | #0671, #0672, #0732 | plug-in (tower S1) |
| SND-2 | Thermoacoustic heat pump (sound-wave refrigerator) in place of the rack chiller | #0732, #0738 | first-pass |
| SND-3 | Sound (acousto-optic) steering of the light lanes | #0807, #1182 | first-pass |
| SND-4 | Colour / frequency as the matcher: how many distinct light colours fit (wavelength addressing) | #0970, #0972 | first-pass |
| MAG-1 | Magnetocaloric (gadolinium) cooling in place of / next to the rack chiller | #0734, #0958 | first-pass |
| MAG-2 | Lowering / dispersing / absorbing magnetic fields: shield factors | #0735 | first-pass |
| MAG-3 | Storing the field as energy (superconducting magnetic storage) and what a field can give back | #0737 | first-pass |
| MAG-4 | Spinning magnets: heater, generator, flywheel store; and a powder-driven spin ring (energy numb | #0733, #0738 | first-pass |
| MAG-5 | Forced gravity by spinning (orbital builds): how much pull a ring gives and what it does to nat | #1182 | first-pass |
| SHP-1 | Hexagon / honeycomb vs square vs triangle cells, and the golden ratio: wall material per cell | #0654, #0655, #0700 | first-pass |
| SHP-2 | Egg / shell / sphere vs cylinder vs box as an insulated or pressure-holding shell | #0700 | first-pass |
| SHP-3 | Helix (coiled) coolant tubes: heat transfer gain vs pumping penalty | #0910, #0911 | first-pass |
| SHP-4 | Tree / root / vein branching (Murray's law) for coolant networks | #0911, #0974 | first-pass |
| SHP-5 | Alphabet / geometric shapes as light-lane paths: extra length and corner loss | #0807, #0808, #0803 | first-pass |
| SHP-6 | Golden-angle (sunflower) spiral vs hexagonal lattice for placing cooling pins / vias | #0892, #1018 | first-pass |

## 3. V2 sims (nature shapes, pulsing, chip tests, eye-glass cycling)

Script: work-v2-2026-11-19/v2sims.py (results ck/v2_results.json); plug-in v2_plugin.py (paths DP, DHP, DP-flat; phoropter search eye_search_lib.py); experiments eye_search.py, eye_count_current.py; test test_plug2.py.

| ID | Idea | The words (message #) | Status |
|---|---|---|---|
| NAT-1 | Nautilus (log-spiral) coolant channel and chambered store: channel length per footprint, curvat | #1015, #0808 | first-pass |
| NAT-2 | Heat-powered coolant circulation: thermosiphon, bubble pump, or a small heat engine driving the | #0808 | first-pass |
| NAT-3 | Molecule and periodic-table layouts: coordination, packing and branch angles as layouts for lan | #1015, #1016, #1017 | first-pass |
| PUL-1 | Pulsed (gated) laser source: light only while the storage gate is open, against a continuous la | #0415, #0417 | plug-in (paths DP, DHP) |
| PUL-2 | Pulsed chip power: does bursting the compute raise TB/s? (lumped thermal model) | #0417, #0420 | first-pass |
| CHIP-1 | Chip split / grow / divide-by-zero rules, exercised against the existing Syldrun code (read onl | #1051, #1059, #1073, #1106 | first-pass (reads Syldrun code, read only) |
| CHIP-2 | Flip the 0 and 1 path lengths so the timing gap closes: how big is the gap in light-lane paths | #0316, #0318 | first-pass |
| CHIP-3 | Silent bit flips: parity, 3-brain vote, both (flip test) | #1106, #1105, #1107, #0318 | first-pass |
| EYE-1 | Phoropter-style pairwise better/worse cycling as a combine search method (vs the current combin | #0808, #0955 | plug-in (phoropter search method) |
| EYE-2 | Phoropter cycling on a real lens stack: find the best 3-lens combination for a target power, wi | #0808, | first-pass |

Eye-glass test (#0955 asks if it was included): the description is #0808 plus. EYE-1 / EYE-2 are built from the words only.

## 4. Future sims needed (from the coverage audit, COVERAGE-AUDIT-V2-2026-11-19.md)

| Gap class | Messages | Current status | Sim needed |
|---|---|---|---|
| shapes | 22 | VSMS | wire SHP results into the item models (helix tubes, hexagon cells, sphere shells) as options |
| vacuum | 1 | VSMS | VAC-1 items already plug-in; add VAC-2 hollow-core as a real path in the combine |
| sound-vibration | 12 | VSMS | lab-data version of SND-1 (needs measurement); SND-3/4 as lane options |
| magnets | 8 | VSMS | only if required magnet chillers (they lose); MAG-2 shielding as a package item |
| gravity | 2 | VSMS | orbital build family with spin ring |
| gunpowder-explosions | 3 | VSMS | safety review before any build sim (class 5) |
| superfluids-ionization | 4 | earlier-screen | first-pass sims for #0803, #0924, #0925, #0926 (superfluid, supersolid, supergas, ionization / electrolysis) |
| reverse-loop-pump | 10 | earlier-screen | first-pass sims for reverse mode / heat-fed power loop (#0733, #0738, #0739, #0741, #0742, #0808, #0810, #0867, #0892, #0973) |
| organic-molecule-shapes | 3 | V2 | NAT sims into items if required nautilus channels; clarify #1016 weights |
| pulsing | 3 | V2 | PUL-2 chip burst model is estimate only; measured laser turn-on data |
| eyeglass-test | 2 | V2 | plug phoropter search into the loop as a cross-check every round |
| derating-handicap | 1 | earlier-screen | rerun handicapped / over-capped tests each loop (final_audit) |

Other future sims named in the words and not yet separate sims: supply-chain / country variants as a cost knob (#0692, #0697), name-scoring equation (#0497), nature-shape layouts into the lock stack.

## 5. Rules

Every sim: worst / middle / best, labelled estimates pending measurement, no double counting, optional-engineering choices sealed and flagged (SEALED-VSMS-2026-11-19.md and later files), nuclear separate, privacy 600/700. Add each new sim to this file in the same turn it is built.

Loop 2 (19 Nov): ultra_loop2.py loaded vsms_plugin + v2_plugin (all registered sims); sealed phoropter check in work-loop2-2026-11-19/sealed2_phoropter.py. Not yet registered: any new sims (none added).

## 6. Step 2 security sims (2026-11-19; work-step2-security-2026-11-19/)

Real prototypes: s2_guard.py + s2_stage1-4 (runtime guard, 776 tests), s2_marks.py, s2_export.py, s2_update.py (sealed update dimension -> entry points -> first box), s2_failover.py, s2_compute.py / s2_compute2.py (separate vs shared compute), s2_rng.py, knowledge pack (build_pack.py). Monte Carlo sims (worst / mid / best, assumptions flagged A): s2_world.py (nested boxes, endless core, marks, gates, erase options, parallel worlds, failover, RNG layouts), s2_resources.py (isolated resources with backups). Placement and overhead: s2_place.py. Run drivers: run_driver.sh, run_driver2.sh. Sealed (optional-engineering) items: SEALED-STEP2-2026-11-19.md. Cards: CARDS-STEP2-2026-11-19.md. Not yet registered as combine knobs: all of the above (security side only; step 4 two-way combine applies the concept list in report section 16).

## 7. Step 4 sims (2026-11-19 / 20; 09-new-ideas/fresh-sim-2026-11-16/work-step4-combine-2026-11-19/)

All worst / middle / best, public physics, (A) = assumed; generic multi-chamber designs marked PUBLIC. Run order: s4_loop.sh. Coverage of every idea: SIM-COVERAGE-2026-11-20.md.

| Script | What it covers |
|---|---|
| s4_flow.py | AC/DC, pendulum, staged boost / slow-down, run-on-its-own, regenerative recovery, Carnot limits (-) |
| s4_bas.py, s4_film.py, s4_enable.py, s4_heatlight.py, s4_channels.py | BAs thin-film routes (-), film wraps, prism / materials enablers, heat as light and heat to power, coated tree / vein / helix channels |
| s4_pulse.py | pulsing instead of constant flow, heat-driven cooling, conduit fluids and gases  |
| s4_incl_sims.py | sound, gravity, magnets, superfluid / ion, explosives (cold, excluded) for the inclusion pass  |
| s4_growth.py | arsenic recapture, furnace heat recovery, dilution / flux growth, dosed injection, toxicity flag, recipe search, steady vs intermittent feed and liquid trap  |
| s4_fill.py | gap, void and grain-boundary fills with next-best conductors, larger vs smaller pieces  |
| s4_vessel.py | vessels / tub / hole in the ground, centrifugal and centripetal flows, multi-chamber, generic PUBLIC architectures vs the, webs, canals and locks, staged cooling / data / power paths (-) |
| s4_rocket.py | rocket-engine track with PUBLIC Raptor-class basics: nozzle, throat heat flux (Bartz), regen / film / transpiration cooling, the channel shapes and other inventions as pairings, system (heat to power, MHD, skirt), combustion instability and multi-chamber, re-entry tile model, fuels, parts, priorities, clog / wear, six engine goals (, cards); worst / middle / best; pointers not proof |
| s4_allcombos.py | every combination of the engine / throat options (12 axes: channels, BAs, film, transpiration, self-sealing sheets, swirl, magnets, suction, wall, multi-chamber, chamber pressure, five add-ons): 5,598,720 combinations, worst / middle / best  |
| s4_vehicle.py | VEHICLE-SHAPE track: 81 bodies (baseline, larger blunt top, reverse cone / bullet, diamond / double cone, 75 eggs) x fins x umbrella x vents x materials x heat to power x prisms; vent direction; fin / engine benefit; PUBLIC blunt-body physics; 244,944 combinations (-) |
| s4_spin.py | SPIN module: 4 spinning parts (16 subsets) x 5 speeds x channels x swirl x suction x flush x counter-rotation, ascent / landing burn / reentry separately, hypothesis verdicts; 26,352 combinations  |
| s4_shed.py | SHED-JACKET (disposable cheap outer layer) x SNAKE-DESIGN (8 features, 256 subsets) on heat shield, nozzle skirt, throat, fin leading edge, catch surface; Pareto of cost / weight / effectiveness, sweet spot, w/m/b; vehicle snake features; 2,211,840 combinations  |
| s4_counter.py | COUNTER-AGENT module : 18 counter agents (gas, liquid, gel, solid, supers) x 14 injection modes (continuous, open-loop pulses, sensor-triggered controlled bursts) x intensities x channels x jacket on throat, nozzle skirt, heat shield, w/m/b; pulsed vs continuous matched comparisons on warping and hole rate |
| combine/s4_cycle_in.py | combine-space cycle-in: all triples of knob values from the round-11 best + random sample, 72 jobs x 3 cases  |
| s4_mold.py | near-net-shape growth in a ported mold (routes, port count and placement, mold materials and release, the shapes, rebuild in place) and large seed crystals (seed size / orientation / quality vs rate and defects, slicing, reuse)  |
| s4_extra_sims.py | orbital spin-ring gravity, supply-chain / country variants cost knob (#0692, #0697), name-scoring equation (#0497) |
| s4_stack_opt.py | stacked optimizer: 16 knobs incl. staged_levels, per invention and case, exhaustive-checked |
| s4_module_tests.py, s4_final_checks.py, s4_gate.py | tests: per-module physical-limit tests, final checks, completeness gate G1-G5 |
| s4_earlier_rerun.py | reruns earlier VSMS / V2 / plug-in / derating / Syldrun tests in a sandbox COPY (originals untouched) |
| s4_inclusion.py, s4_simcov.py | INCLUSION-MATRIX and SIM-COVERAGE (every idea and invention -> sims, tests, worst / mid / best) |
| combine/s4_combine.py, s4_plateau.py, s4_sic.py | combine rounds r9-r11 and the plateau rule (improvement under 0.5% for two rounds) |
| s4_loop.sh | runs the step-4 sims, optimizer, earlier reruns, tests, inclusion + SIM-COVERAGE, gaps, report and gate in order |
| work-step4b-2026-11-20/s4b_physics_check.py (+ _report) | better-materials physics check, assume-better-boron pass, what-else + testability ; worst/mid/best; 11 tests |
| work-step4b-2026-11-20/s4b_crush28.py | crush the 2.8: lanes x rate x WDM to beat PUBLIC HBM4 ; worst/mid/best; 4 tests |
| work-step4b-2026-11-20/s4b_crush28_sweep.py (+ _report) | MAX STEP 4 crush-2.8 sweep: 10 rates x 7 WDM x 10 geometries (incl. the pillar shapes) x 7 dies x 2 memory sources x 3 cases = 29,400 runs ; 5 tests |
| work-step4b-2026-11-20/s4b_bwlevers.py (+ _report) | MAX STEP 4 bandwidth levers : bottom-up pJ/bit, WDM FSR/crosstalk, store feed, 23 levers, the 7 knobs exhaustive, minimum sets, free tests (BER MC, Shannon, alignment, ring-tuning MC, heat flux); 9 tests; sealed S1-S6 in SEALED-STEP4B-BANDWIDTH |
| standing/worth-sims-/sims.py (+ RESULTS.json) | worth-and-sims (Nov 26 2026): 5 open new rows (#295 F2-F4, #300 C2-C4, #301 A2-A3, #302 O5-O8, #305 HX7-HX11), 16 picks (PICK1-16; #1-#4 named only), 21 top-value needs_sim rows; first-order pointers; report standing/WORTH-AND-SIMS-2026-11-26.md |
| standing/audit-/rerun_fixes.py, sims_.py, count_register.py |: re-run O5/O6/O7/HX7/HX8/ROW264 after picks #17–#20; pointer sims for rows #309/#312–#315 and CRT combos CRT1–CRT5; canonical counter (315 rows, 29 named TS items) |

## full super combine — 09-new-ideas/supermax-step4-/
- Combine: 1,216 items (315 rows, 13 §2 mats, 43 register pointers, 752 knobs, 25 picks, HSYLCTL1, private pointers, 26 PUBLIC), 1,477,440 ordered pairs both ways, 0 skipped; 14,800 low pairs cycled back; nuclear private conceptual run 257,792 pairs, 0 skipped (counts only).
- Sims (sims_.py): spider/form SP1–SP7, cables C1–C14, picks #21–#25, observer learning passes, recapture check — 28 records: 24 PASS, 1 partial (C7 #240 heat wrap on power wires, wording caution), 3 needs_sim (#22, #23, #25).
- Regression: 176 tests OK, kit S7 24/24, fix re-runs all PASS.

## fuel/energy sweep for #305 superstructure — 09-new-ideas/fuel-energy-/
- 9 fuels + 5 battery chemistries + 9 hybrids, worst/mid/best: usable MWh per section, range, build hours at 400 kW, $/kWh work, US/international supply. Mid: diesel 66.9, HVO 68.5, LNG 54.6, methanol 29.4, H2 700 bar 16.5, ammonia 17.3, CNG 13.9, LFP 2.55 MWh. Recapture check PASS. the stores/converters needs_sim.

## energy options addendum — 09-new-ideas/fuel-energy-/options_.py
- Buyer menu (solar fold-out/site array/roof, small wind, grid/shore/MCS, swap sections, fuels, batteries, hybrids), worst/mid/best; picks #30–#32 quantified; best combos per tier: Commercial sunny 27/43/61%, grid site 100%, Military 1/4/9%, Private 15/26/42% of 9.6 MWh/day from sun/wind/grid.

## step-4 super combine — 09-new-ideas/supermax-step4-/
- Combine: 1,242 items (316 rows, 39 picks, 11 new the knobs), 1,541,322 pairs both ways, 0 skipped; nuclear private 263,304 pairs, 0 skipped.
- NEW KEPT SIM LIBRARY (standing rule): 09-new-ideas/STEP4-SIM-LIBRARY/simlib.py + REGISTRY.json + test_simlib.py — 35 sims (picks #22/#23/#25, tsunami spray/bore, scour, breaking, #44 landing, #45 two-line, the-store bar, site recapture, 26 needs_sim rows). Results: 26 PASS, 3 PARTIAL, 4 FAIL, 1 CORRECTION (hybrid recapture), 1 needs_sim. Every later step-4 run must load and reuse this library and add any missing sim to it.
- needs_sim rows: 53 of 161 done; 108 remain (7 named-only).

## picks #47-#50 incremental step-4  — 09-new-ideas/supermax-step4-picks47-50/
- Combine 1,246 items, 1,551,270 pairs both ways (9,948 new), 0 skipped; nuclear private 264,152 pairs, 0 skipped.
- New library sims (registered, kept): twoline_tuned (#49), wall_system_47_48_49, wall_worst_fix, apron_with_gap, vacuum_module_50. Library now 40 sims: 30 PASS, 3 PARTIAL, 5 FAIL, 1 CORRECTION, 1 needs_sim.
- Worst-wave wall FoS 1.12 at low pile band (FAIL) -> PASS with belt >= 1 km or piles+anchors >= 2.7 MN/m; #50 module ~5.7 yr (emitter-limited) mid.

## all outstanding sims + tsunami knobs + units/redundancy — 09-new-ideas/allsims-/, 09-new-ideas/supermax-step4-/
- needs_sim: 0 left. 161 rows closed (53 earlier + 108 now: 63 PASS, 14 PARTIAL, 1 FAIL #212, 30 physical-test-needed — 8 path-gain builds, 15 red-team security, #206 photonic bench, #43/#294 private regulated, #296–#299 private lab making). Master rows annotated "needs_sim closed".
- Library: 52 new sims registered (94 total): 67 PASS, 10 PARTIAL, 13 FAIL, 1 CORRECTION, 1 reference, 1 rule, 1 physical-test-needed (the-store kWh/kg). #52 sim fixed (sensors add to survey): worst 4.3% vs 15.5%, mid 0.01% vs 0.22%.
-: fans/thrusters/suction/active vortex/counter-wave FAIL (GW-scale power); passive vortex pile belt 50 rows leaves 20/51/73% crest; rising recurve breaker blocks mid/best fully, worst 23% (85% at 8 m recurve); near-field up-in-time 0.14/0.85/0.995 (30/10/5-min gates); belt+gate combo leaves 17.5/7.8/0.4%.
-: 40-gate whole/linked/mix x N/N+1/2N MC; mix best (no all-down; P95 0.65–0.68/0.99/1.0); whole/N P0 0.50 worst; monthly self-check 0.02 hidden-fault; ~128 kWh stored air per gate; rise automatic (reversible), irreversible steps ask-first (#302).
- Combine 1,260 items, 1,586,340 pairs both ways (30,216 new), 0 skipped; nuclear private 267,120 pairs, 0 skipped. Tests: library 8/8, software 176/176, kit S7 24/24. Sealed #53–#56 added (not picked), all simmed.

## #316 tier regrade C<M<P 
- New sims tier_316, tiers_316_check (library 96). Crest left worst/mid/best: C 0.533/0.142/0.125, M 0.046/0.045/0.038, P 0.013/0.011/0.009 — PASS C<M<P. Library tests 9/9 OK. Tier-order violations listed (not changed): FUEL-ENERGY- (options + by-tier), tsunami- RESULTS (versions, best combos, sizes), SUPERMAX-RESULTS- tiers, RESULTS-PICKS47-50 tiers.

## tier fix C<M<P across docs 
- Re-run: options_.py combos (C<=M<=P asserted): sunny C 13/24/37%, M 28/48/72%, P 53/90/100%; grid C 26/29/34%, M 100%, P 100% (3.75x headroom). tsunami tiers TIERS-.json (belt left C 1.0, M 0.38/0.72/0.87, P 0.20/0.51/0.73). Fixed: FUEL-ENERGY-, RESULTS-, SUPERMAX-RESULTS-, RESULTS-PICKS47-50, CEILING-v4 (+8 sim-tree copies, column order). Filed packets untouched, no mismatches. Checksums standing/tierfix-/SHA-START.txt / SHA-END.txt.

## full-run sims (Sun Nov 29, 2026, PT) — first-order, model-only, needs bench

| ID | Serves | Notes |
|---|---|---|
| sim_convection_loop_ | INV-371, INV-351, INV-276, #276, #151, #356 | model-only; needs bench; no over-unity |
| sim_ice_store_capacity_ | INV-351, INV-371, INV-332, #2 | model-only; needs bench; no over-unity |
| sim_ice_placement_buoyancy_ | INV-351, INV-371 | model-only; needs bench; no over-unity |
| sim_steam_riser_power_ | INV-343 | model-only; needs bench; no over-unity |
| sim_master_flush_sequence_ | INV-367, INV-368, #167, #321 | model-only; needs bench; no over-unity |
| sim_pumpfree_head_cost_ | INV-356, #151 | model-only; needs bench; no over-unity |
| sim_vibration_recapture_ | INV-345, #171 | model-only; needs bench; no over-unity |
| sim_latch_outage_battery_ | INV-361, INV-360 | model-only; needs bench; no over-unity |
| sim_ground_hub_receive_ | INV-369, INV-370, INV-372, #322 | model-only; needs bench; no over-unity |
| sim_nose_eye_beam_safety_ | STAND-NOSE-EYE, #277, #285, INV-369 | model-only; needs bench; no over-unity |
| sim_build_in_space_screen_ | STAND-SPACE-BUILD, INV-370, INV-365, INV-354 | model-only; needs bench; no over-unity |
| sim_twoway_cable_monitor_ | INV-358 | model-only; needs bench; no over-unity |


## Syldrun connection-safety handshake (Mon Nov 30, 2026, PT) — first-order, model-only, needs bench

| ID | Serves | Notes |
|---|---|---|
| sim_syldrun_connection_safety_ | Syldrun sealed design; one-way-first connection handshake (codes, coat both ends out-only, markings / bubbles / bait / bots, evaluate, then two-way only if ok); tiers C < M < P, lesser versions kept | model-only; needs bench; not a filing; private design note at syldrun-weekly/sealed/SYLDRUN-CONNECTION-SAFETY--PRIVATE-2026-11-30.md; pointer at trade-secrets-private/SYLDRUN-CONNECTION-SAFETY--PRIVATE-POINTER-2026-11-30.md; mid-case door catch of a bad peer (assumed) current 25% vs C 60% / M 78% / P 88%; mid false-reject and added latency rise with tier; filed packets untouched |

## CUDA-replacement weak-spot list (Mon Nov 30, 2026, PT) — inventory of existing-sim residuals, not a new sim

| ID | Serves | Notes |
|---|---|---|
| inventory_cuda_weak_spots_ | CUDA-replacement / Syldrun compute side (hybrid vendor path + pure path, DMZ matching zone, routing, brains / job routing, chip-to-chip, memory waits); weekly invent-against targets drawn only from already-run sims | ON HOLD per until real-world tests and the other inventions are in; not a new sim run; no new figures; private list at syldrun-weekly/sealed/CUDA-WEAK-SPOTS-.md; ten targets W1–W10 in that file, Week sent fields blank; nothing filed or sent; filed packets untouched |

## – Syldrun / offshoot security-gap list (Mon Nov 30, 2026, PT) — inventory of existing layers vs public defense-in-depth, not a new sim

| ID | Serves | Notes |
|---|---|---|
| inventory_security_gaps_ | Syldrun or offshoot goal: software against hacks, AI, SI, and unknowns; weekly invent-against targets for areas with no item of the yet | not a new sim run; no new figures; defensive / architecture-level only; private list at syldrun-weekly/sealed/SECURITY-GAPS-.md (26 grouped layers already on the record; 9 gaps S1–S9); combined outline at syldrun-weekly/sealed/OUTLINE-CUDA-AND-SECURITY-.md; CUDA weak-spot list remains on hold per; nothing filed or sent; filed packets untouched |
| altermag_c2c_ (16 sims: am_material_temp, am_bit_crosstalk, am_write_time, am_read_margin, am_nonvolatile_idle, am_cache_capacity_W2, unified_package_latency_W1, unified_die_yield, unified_package_heat, am_thz_link, am_field_robust, am_stray_qubit, am_ane_harvest, am_motor_shield, am_syldrun_learn, am_full_family_table; all _) | /: altermagnetism (PUBLIC, Science 394:541, Oct 29, 2026) on ALL the items + chip-to-chip / one whole unit (HUNI1, HC2C1, HAMALL1, HAMMAT1, HAM* family knobs) | first-order, model-only, needs_bench; code 09-new-ideas/run-altermag-c2c-/step4/sims_.py, wrapped in STEP4-SIM-LIBRARY/simlib.py, keys in REGISTRY.json, tests test_simlib.; reuses gpu_superunit_; W1/W2 are sim only (CUDA list on hold); sensitive tracks sealed in run-altermag-c2c-/sealed/; nothing filed or sent; filed packets untouched |

## / GPU block design + package vs 3D stack vs hybrids (Tue Dec 1, 2026, PT) — first-order, model-only, needs bench

| ID | Serves | Notes |
|---|---|---|
| gpu_block_ (5 sims: package_compare, gpu_block_design, gpu_eff_vs_public, gpu_vs_public, gpu_same_power_vs_rubin; all _) | "?"; build chain (GPU-v5 partial = lower tier, full own GPU C/M/P above); knobs PK0–PK9-, HGPUBLKC1/M1/P1, HGPUCHAIN1, HGPUPKGCMP1 | code 09-new-ideas/run-gpu-block-/step4/sims_.py (8/8 tests inline); keys in REGISTRY.json; reuses gpu_own_processor_, gpu_memory_compare/short_route/number_format_, gpu_superunit_, gpu_3d_shrink_, gpu_block_shapes_, gpu_capsule_, unified_* and am_nonvolatile_idle; public anchors B200/MI355X/Rubin/WSE-3/UCIe/SoIC/CoWoS-L cited; not yet wrapped in simlib.py; nothing filed or sent |

## "to the max" improvement pass on the GPU block (Tue Dec 1, 2026, PT) — first-order, model-only, needs bench

| ID | Serves | Notes |
|---|---|---|
| gpu_improve_ (9 sims: gpu_format_catchnet, gpu_reinvest_dvfs, gpu_short_hop_light, gpu_crsb_alltiers, gpu_guardband_inc, gpu_cold_leak, gpu_selffeed, gpu_p_hard, gpu_block_improved; all _) | / improve-to-max on block: levers 1–5 + the extra levers (PICK265 guardband, freezer/cold #1164/#1178/, self-feed, pulsing #0415 already counted, polarization stacking links only, diode joining needs_bench) | code 09-new-ideas/run-gpu-block-/step4/sims_improve_.py (11/11 tests inline; Monte-Carlo MX FP4/FP6 vs FP8); keys in REGISTRY.json; not yet wrapped in simlib.py; nothing filed or sent |

## – crystal single unit + shapes + water cube + full super-combine (Tue Dec 1, 2026, PT): first-order, model-only, needs bench
| ID | Serves | Notes |
|---|---|---|
| crystal_optics / crystal_shapes / crystal_surfaces / crystal_single_unit (_) | reverse prism WDM, prism both, PIN diodes, hex/capsule/hex-capsule, dimples/pimples, single unit, rack pads/wrap | step4/sims_crystal_.py (9/9) |
| shapes_all_ | every shape/surface: hollow vs solid, grooved, rifled, louvered, wavy, flat, pins, honeycomb, foam, gyroid; 34,944 combos | step4/sims_shapes_.py (6/6); reuses run-fin-hybrids- |
| watercube_ducts_ | tubes/channels/tunnels (Shah & London), gelled water cube, non-stick water, placements | step4/sims_watercube_.py (5/5) |
| combine_ | full two-way combine 2,682 items, 7,190,442 pairs, 0 skipped, top-10 concentration 0.16 | step4/combine_.py |

## (Dec 1, 2026): crystal improve pass
- run-gpu-block-/step4/sims_crystal_improve_.py (power_delivery, memory_heat, spares, package_size, light, burst, run) → SIM-CRYSTAL-IMPROVE-.json; 6/6 tests; model-only, needs bench. Report: CRYSTAL-IMPROVE-.md /.pdf.

## - (Dec 1, 2026): ladder, ledger, combine loop, PN-9A draft
- step4/ladder_.py → LADDER-.json; step4/ledger_.py → LEDGER-.json + CHAIN-LEDGER-.csv; step4/combine_.py → COMBINE-.json (fixed point, 8 rounds). Docs: BUILD-CHAIN-LADDER-, CHAIN-LEDGER-, GAP-LIST-; packet../packet-JX-PPA-037-PN-9A (draft, not filed).

## – (Dec 1, 2026, PT): CUDA W11 KV pack-and-free + Rubik's-cube light-trap rooms + room shapes (merged run). First-order, model-only, needs bench
| ID | Serves | Notes |
|---|---|---|
| w11_kv_compaction_ (run_paged, calibrate, evaluate, syldrun_learning) | W11 (/) vs public TriAttention / vLLM paged blocks; #117/#118, #147, #342, K4, #108, #107, #87, crystal unit HW engine, tunnel HBM | 09-new-ideas/run-cuda-w11-/step4/sims_w11_.py → SIM-W11-.json + PAGED-GRID-.json (62 paged runs); TriAttention anchor reproduced (563.5 tok/s, 10.7×); CUDA otherwise ON HOLD |
| combine_w11_ | two-way combine (210 ordered pairs, 0 skipped) + exhaustive 10,080 configs + merged W11+rooms loop to max (6 objectives, fixed point = exhaustive) | step4/combine_w11_.py → COMBINE-W11-.json |
| cube_rooms_ (cavity_capture, sweep_light, light_energy, cooling_rank, lattice_hops, speed_table, kv_rooms, improve_loop) | / cube light-trap rooms; shapes/materials/reflectors/channels; reuses bodies + ducts | step4/sims_cube_.py → SIM-CUBE-.json (1,440 room configs); tests step4/test_w11_.py 8/8; nothing filed or sent; filed packets untouched |

## (Dec 1, 2026, PT): cube rooms + diodes on every item, and CUDA crush vs the best public setup. First-order, model-only, needs bench
| ID | Serves | Notes |
|---|---|---|
| cube_all_ | part 1: rooms / doors / Rubik turns / shapes / mirror / funnel / PIN catch + blocking diodes across 25 items (68 cells); W7 | 09-new-ideas/run-cube-all-cuda-crush-/step4/sims_cube_all_.py → SIM-CUBE-ALL-.json (5/5) |
| crush_ | part 2: the CUDA vs TriAttention + KIVI/KVQuant/KVTuner + ArkVale/ShadowKV (PCIe/C2C) + SGLang; modes A/B/C (W11-1 D); #117, #147, #107, #108, K4 | step4/sims_crush_.py → SIM-CRUSH-.json (4/4; loop = exhaustive). Result: LEVEL anchored; conditional lead needs bench. Report RESULTS-.md/.pdf |

## – (Dec 1, 2026, PT): REAL software bench (not a model): KV packing + catch-net, learned recall. Qwen2.5-0.5B-Instruct on CPU; indicative, not full-scale
| ID | Serves | Notes |
|---|---|---|
| bench1_quant_ | ("2bit, is more or less better"), catch-net, W11, assumptions | 09-new-ideas/bench-sw-cuda-/step4/bench1_quant.py + kvq.py → data/RESULTS-T1-PPL.json (wikitext-2, 15,856 tokens), RESULTS-T1-GSM(-B).json (GSM8K n=64 seed 0). REAL measurements |
| bench2_recall_ | marking bits/wake-ahead, #107 Syldrun learning, #117 recall | step4/bench2_recall.py + attn_ctl.py → data/RESULTS-T2-RECALL.json (6 train / 8 test windows, seed 0). REAL measurements. Report RESULTS-.md/.pdf |

## – (Dec 1, 2026, PT): Bloom Energy SOFC vs the on-site power items, and ETH Zurich Ozaki II FP64 emulation vs the GPU block. Folder 09-new-ideas/run-bloom-fp64-/
| ID | Serves | Notes |
|---|---|---|
| bloom_derived_ | #319/#73-#75 SOFC, #340 denser fuel cells | sims/sims_.py → sims/RESULTS-SIMS-.json. DERIVED from Bloom ES6.5 datasheet (27.8 kW/m2 skid, 25 W/kg, 4.3 GW = 13,231 skids, fuel $/MWh at assumed gas prices). Public inputs; labeled derived |
| heat_bottoming_over_bloom_ | #106 waste-heat loop, #26, #119 | SIM: TEG on Bloom exhaust +1.1/+1.8/+2.9 points (assumed 3/5/8% TEG); public ORC shown separately |
| cooling_flow_turbine_ | – (free power from cooling flow), #151 | SIM: 0.12/0.29/0.67% of 1 MW heat, net ≤ 0 in a pumped loop (assumed 1 MW, 10 K, 1/2/4 bar, 50/60/70%) |
| sofc_power_density_check_ | #73–#75 section energy | Flag: assumed 0.05–0.3 kW/kg; Bloom stationary 0.025 kW/kg. Re-run with mobile SOFC datasheet |
| ozaki2_compare_ | GPU block C/M/P, crystal unit (PN-9A), W-series | PAPER ESTIMATE from arXiv 2609.37693 multiply counts (INT8 16, FP8 30, FP4 59) and calibration on B300 83x. Efficiency fraction 0.33/0.38/0.44 assumed to carry over. Model-only block peaks. Report RESULTS-.md/.pdf |

##: lower memory tiers (C, cut-downs, lesser buyer options) vs Micron's new 64GB DDR5 CSODIMM/CUDIMM modules. Folder 09-new-ideas/run-micron-ddr5-/
| ID | Serves | Notes |
|---|---|---|
| micron_ddr5_compare_ | #7 prism optical memory/HBM stack, #8 TwinPath, #9 HoldGate, #11 HBM/GPU base, #36/#19 optical CPU (DDR5 kept), #44/# tiers, #147 store compaction, memory-cooling layer, C/M/P and laptop/edge cut-downs | Derived compilation only (no new physics). Official Micron PR 2026-12-01 (64GB, 8000 MT/s launch, 8800/9200 planned, >20% power vs 1β CSODIMM GSAT). Bandwidth 64.0/70.4/73.6 GB/s DERIVED from JEDEC 64-bit width. The figures from PRODUCT-LADDER, cmp_perkw_tables.md, t2_small_stacks_screen.md, BUILD-CHAIN-LADDER-. Report RESULTS-.md/.pdf. Optional ideas sealed in OPTIONAL-IMPLEMENTATIONS-.md |

## / – (Dec 1, 2026, PT): REAL software bench rerun of learned recall, trained on recovered attention mass. Qwen2.5-0.5B-Instruct on CPU; indicative, not full-scale. Queued for the full run (Q56); full run not started
| ID | Serves | Notes |
|---|---|---|
| bench3_ppl_ | rerun;; / queue | 09-new-ideas/bench-sw-cuda-/step4/bench3_ppl.py → data/RESULTS--PPL.json. REAL. baselines reproduced exactly. Mass target closes most of the ppl gap, still slightly behind PUBLIC query-aware in all 4 settings |
| bench3_gsm_ | same; GSM8K n=200 seed 0 | step4/bench3_gsm.py + train_gsm_pred.py → data/GSM-TEST-C192-p1..p4.json. REAL. The C 40.5% vs public query-aware 40.0% (LEVEL, p=1.0). Report RESULTS-.md/.pdf. Queued as Q56 in FULL-RUN-QUEUE-.md (both sides of the whole Syldrun; every version a tier). Full run not started |
