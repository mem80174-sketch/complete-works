# JX-PPA-051 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Watercraft with passive counter-wave splitting, damper-first gyro stack, eddy-current rod and retractable waterline collar

## 2. Technical Field

Watercraft stabilization and mounts.

## 3. Background and Verified Prior Art Distinction

Skyhook control [C20], eddy-current damping [C21], hydrostatic bearings [C17].

Distinction: A damper-first gyro stack with eddy-current rod, shorted coil and skyhook tuned mass, plus a retractable baffled waterline collar, is not shown.

- [C17] Rowe, W. B. (2012). Hydrostatic, Aerostatic and Hybrid Bearing Design. Butterworth-Heinemann. ISBN 978-0-12-396994-1. https://shop.elsevier.com/books/hydrostatic-aerostatic-and-hybrid-bearing-design/rowe/978-0-12-396994-1
- [C20] Karnopp, D., Crosby, M. J., Harwood, R. A. (1974). Vibration control using semi-active force generators. Journal of Engineering for Industry 96(2):619-626. doi:10.1115/1.3438373 https://doi.org/10.1115/1.3438373
- [C21] Sodano, H. A., Bae, J.-S. (2004). Eddy current damping in structures. The Shock and Vibration Digest 36(6). doi:10.1177/0583102404048517 https://doi.org/10.1177/0583102404048517

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Shorted voice coil lifts damping ratio from 0.02 [ASSUMED] to 0.0624413 [MODELED]; eddy-current rod reaches 0.115387 [MODELED].
- Mount vibration lock: a parallel tuned-mass bypass cut the two-stage mount resonance peak from 24.6427 [MODELED] to 4.3404695548557894 [MODELED]; adding a base-reacting voice coil driven by absolute velocity (skyhook) cut it to 1.0525536445110497 [MODELED] and the tuned-mass swing to 1.0133088606035368 [MODELED] (7.667772338539571 [MODELED] times less).
- Air-vessel mount -73.7432 [MODELED] dB at 1 Hz.
- Baffled waterline collar damps 94.6672 [MODELED] J per roll cycle (plain 63.1115 [MODELED]) and 278.219 [MODELED] J per heave cycle (plain 185.48 [MODELED]); stowed drag share 0.188852 [MODELED] versus 3.77705 [MODELED] to 4.91016 [MODELED] if left submerged.

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Gyro stack | gyro with damper-first mounting |
| 2 | Eddy rod | copper tube and magnet array |
| 3 | Voice coil | shorted or regenerative |
| 4 | Collar | retractable baffled hexcomb collar with actuator |

## 6. Assembly Steps

1. Mount gyro on damper stack.
2. Install eddy rod in parallel.
3. Fit collar at waterline with retraction actuator.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Commercial gyro stabilizer and dampers.
- Stage 2 - intermediate upgrades and retrofits: Add eddy rod, skyhook coil, retractable collar.
- Stage 3 - advanced integrated build: Integrated stack by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 5: 500 supported core or payload mass; 502 base; 504 tuned mass; 506 voice-coil actuator; 508 inertial velocity sensor; 510 skyhook amplifier controller; 512 eddy-current damper rod; 514 conductive tube; 516 permanent magnet array; 518 hydrostatic pad; 520 mid restrictor; 522 air-vessel gas spring; 524 shorted or regenerative coil load; 526 energy store
- FIG. 2: 212 retractable waterline collar with baffled hexcomb cells; 214 collar retraction actuator

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A watercraft stabilizer stack combining an eddy-current rod, a skyhook voice coil on a tuned mass and a retractable baffled waterline collar.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 1 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/detection/K1_wave2_consistent_spoof_main4/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| -73.7432 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /H2_air_vessel_gas_spring_mount/rows/fn1Hz/two_stage_mu3_kequal_worst_dB/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 24.6427 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L2_canal_lock_damping_two_stage_mount/baseline/two_stage_peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 4.3404695548557894 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L2_canal_lock_damping_two_stage_mount/best_within_1dB/peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 1.0525536445110497 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/peak/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 1.0133088606035368 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/stroke/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 7.667772338539571 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/stroke_reduction_x/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.0624413 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /damping/zeta_short_plus_passive | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 0.115387 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /damping/zeta_eddy_rod | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 94.6672 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /hull_064/waves/roll/2/energy_per_roll_cycle_J | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 63.1115 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /hull_064/waves/roll/1/energy_per_roll_cycle_J | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 278.219 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /hull_064/waves/heave/1/energy_per_cycle_J | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 185.48 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /hull_064/waves/heave/0/energy_per_cycle_J | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 0.188852 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /hull_064/waves/forward_drag/3/share_of_hull_friction | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 3.77705 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /hull_064/waves/forward_drag/0/share_of_hull_friction | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 4.91016 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /hull_064/waves/forward_drag/1/share_of_hull_friction | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
