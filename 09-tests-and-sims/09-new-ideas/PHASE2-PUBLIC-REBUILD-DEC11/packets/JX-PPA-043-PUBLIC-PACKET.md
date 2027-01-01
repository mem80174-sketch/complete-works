# JX-PPA-043 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Interlocking crossing-lamella layers with local-bending hexcomb panels, hydrostatic pad lift and air-vessel mounts

## 2. Technical Field

Layered structural panels locked by crossing lamellae, and their support mounts.

## 3. Background and Verified Prior Art Distinction

Steel sandwich panels [C06]; [C07]; [C08] and hydrostatic bearings [C17] are known.

Distinction: Interlocking lamella layers carried on a hydrostatic pad with mid restrictor plus an air-vessel gas-spring mount, with hexcomb cores used where local bending governs, are not shown together.

- [C06] US 6,050,208 (Kennedy), Composite structural laminate, issued Apr 18, 2000 (steel-elastomer-steel sandwich plate system, SPS). https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6050208
- [C07] US 5,778,813 (Kennedy), Composite steel structural plastic sandwich plate systems. https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5778813
- [C08] Kujala, P., Klanac, A. (2005). Steel sandwich panels in marine applications. Brodogradnja 56(4). https://hrcak.srce.hr/457
- [C17] Rowe, W. B. (2012). Hydrostatic, Aerostatic and Hybrid Bearing Design. Butterworth-Heinemann. ISBN 978-0-12-396994-1. https://shop.elsevier.com/books/hydrostatic-aerostatic-and-hybrid-bearing-design/rowe/978-0-12-396994-1

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Hexcomb sandwich (2 mm faces, 80 mm core) reaches 1.47048 [MODELED] times a thick unstiffened plate's stiffness while saving 235.52 [MODELED] kg/m2. Honest limit: against stiffened steel the saving is smaller and holds only where local bending governs.
- Hydrostatic pad with mid restrictor floats 100 kg on 1.41281 [MODELED] W with horizontal isolation -71.6648 [MODELED] dB (no vertical isolation).
- Air-vessel mount reaches -73.7432 [MODELED] dB at 1 Hz.
- Mount vibration lock: a parallel tuned-mass bypass cut the two-stage mount resonance peak from 24.6427 [MODELED] to 4.3404695548557894 [MODELED]; adding a base-reacting voice coil driven by absolute velocity (skyhook) cut it to 1.0525536445110497 [MODELED] and the tuned-mass swing to 1.0133088606035368 [MODELED] (7.667772338539571 [MODELED] times less).

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Lamella layers | crossing lamellae in three or four sets |
| 2 | Hexcomb core | steel or aluminum hexcomb core with bonded or laser-welded faces |
| 3 | Hydrostatic pad | pad, mid restrictor, pump |
| 4 | Air-vessel mount | gas spring with surge vessel |
| 5 | Tuned mass and voice coil | for the skyhook option |

## 6. Assembly Steps

1. Stack lamella sets at crossing angles and lock.
2. Use hexcomb cores only in panels governed by local bending.
3. Seat the assembly on hydrostatic pads for horizontal float and air-vessel mounts for vertical.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Commercial honeycomb panels and air springs.
- Stage 2 - intermediate upgrades and retrofits: Add hydrostatic pads and tuned-mass bypass.
- Stage 3 - advanced integrated build: Integrated printed lamella-hexcomb panels by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 5: 500 supported core or payload mass; 502 base; 518 hydrostatic pad; 520 mid restrictor; 522 air-vessel gas spring
- FIG. 2: 216 hexcomb sandwich deck panel

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. An interlocking lamella panel seated on a hydrostatic pad with a mid restrictor and on an air-vessel gas-spring mount.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 1 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/detection/K1_wave2_consistent_spoof_main4/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 1.47048 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /hull_064/displacement_margin/0/stiffness_ratio | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 235.52 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /hull_064/displacement_margin/0/mass_saved_kg_m2 | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 1.41281 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /H_hydrostatic_lift/rows/m100kg_gap50um/pump_W/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| -71.6648 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /H_hydrostatic_lift/rows/m100kg_gap50um/horizontal_worst_10_200Hz_dB/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| -73.7432 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /H2_air_vessel_gas_spring_mount/rows/fn1Hz/two_stage_mu3_kequal_worst_dB/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 24.6427 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L2_canal_lock_damping_two_stage_mount/baseline/two_stage_peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 4.3404695548557894 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L2_canal_lock_damping_two_stage_mount/best_within_1dB/peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 1.0525536445110497 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/peak/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 1.0133088606035368 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/stroke/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 7.667772338539571 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/stroke_reduction_x/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
