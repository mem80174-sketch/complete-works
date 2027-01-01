# JX-PPA-050 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Earth-sheltered data center with condensing earth cover, heat channels, mount locks and coolant surface rule

## 2. Technical Field

Earth-sheltered data centers.

## 3. Background and Verified Prior Art Distinction

Riblets [C01], dimples [C22], skyhook mounts [C20].

Distinction: Combining the condensing earth cover with the three-way coolant surface rule and keyed admission is not shown.

- [C01] Bechert, D. W., Bruse, M., Hage, W., van der Hoeven, J. G. T., Hoppe, G. (1997). Experiments on drag-reducing surfaces and their optimization with an adjustable geometry. Journal of Fluid Mechanics 338:59-87. https://ui.adsabs.harvard.edu/abs/1997JFM...338...59B/abstract
- [C20] Karnopp, D., Crosby, M. J., Harwood, R. A. (1974). Vibration control using semi-active force generators. Journal of Engineering for Industry 96(2):619-626. doi:10.1115/1.3438373 https://doi.org/10.1115/1.3438373
- [C22] Chyu, M. K., Yu, Y., Ding, H., Downs, J. P., Soechting, F. O. (1997). Concavity enhanced heat transfer in an internal cooling passage. ASME 97-GT-437. doi:10.1115/97-GT-437 https://doi.org/10.1115/97-gt-437

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Vertical heat channels: 1 mm graphite with radial edge-on channels gives a best equal-mass hotspot rise of 6.926291465737231 [MODELED] K versus 51.99723559446349 [MODELED] K for copper in the same 2-D model.
- Mount vibration lock: a parallel tuned-mass bypass cut the two-stage mount resonance peak from 24.6427 [MODELED] to 4.3404695548557894 [MODELED]; adding a base-reacting voice coil driven by absolute velocity (skyhook) cut it to 1.0525536445110497 [MODELED] and the tuned-mass swing to 1.0133088606035368 [MODELED] (7.667772338539571 [MODELED] times less).
- Three-way surface rule (laminar): in laminar microchannels (Re 498.008 [MODELED] to 996.016 [MODELED]) grooves only add wetted area, up to 41.4214 [MODELED] % more friction, so these walls stay smooth.
- Turbulent supply manifold: 4666.85 [MODELED] to 4330.84 [MODELED] Pa.
- Keyed admission room in front of the controller: an earlier canal-lock admission room with two extra orthogonal channels caught the all-channel spoof at 1 [MODELED] with false reject 0.01175 [MODELED]; the Dec 11 asymmetric run with five channels, chaos-scaled time constants, equal apertures and keyed chaos-scheduled iris gating per channel reached a mean catch of 0.9704 [MODELED] over the sensor-side, step, ramp, replay and shaped-step attacks, catching a sensor-side shift at 0.954 [MODELED] with false reject 0.0135 [MODELED]. Honest limit: a change that is physically real upstream of admission is still missed 0.986 [MODELED] unless a signed outside reference is added (miss 0.03600000000000003 [MODELED]).

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Hall | earth-sheltered hall |
| 2 | Cover | cropped earth cover with condensate pool |
| 3 | Cooling | cold plates and riblet manifolds |
| 4 | Mounts | tuned-mass bypass mounts |

## 6. Assembly Steps

1. Build hall and cover.
2. Install cooling loops per surface rule.
3. Mount racks on vibration-lock mounts.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Standard hall with liquid cooling.
- Stage 2 - intermediate upgrades and retrofits: Add earth cover, riblet manifolds, mount locks.
- Stage 3 - advanced integrated build: Integrated campus by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 4: 408 laminar cold-plate microchannel; 410 smooth microchannel wall; 412 turbulent coolant supply manifold with riblets; 414 turbulent coolant return manifold with riblets
- FIG. 5: 504 tuned mass; 506 voice-coil actuator

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. An earth-sheltered hall whose coolant loop follows a riblet-dimple-smooth surface rule and whose racks sit on skyhook mounts.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 1 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/detection/K1_wave2_consistent_spoof_main4/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 0.01175 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/false_reject_test/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 0.9704 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/mean_catch_A2_to_A6/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.954 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/detection/A2_sensor_dc_offset_all_channels/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.0135 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/false_reject_test/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.986 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_width_family/fibonacci/detection/A5_replay_old_block_old_key_all_channels/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.03600000000000003 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /leftovers_to_watch/1/gap/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 24.6427 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L2_canal_lock_damping_two_stage_mount/baseline/two_stage_peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 4.3404695548557894 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L2_canal_lock_damping_two_stage_mount/best_within_1dB/peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 1.0525536445110497 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/peak/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 1.0133088606035368 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/stroke/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 7.667772338539571 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/stroke_reduction_x/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 6.926291465737231 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L3_thermal_extra_vertical_channels/best_equal_mass/peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 51.99723559446349 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L3_thermal_extra_vertical_channels/copper_equal_mass_peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 4666.85 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/4/tips/0/head_loss_Pa_smooth | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 4330.84 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/4/tips/2/head_loss_Pa_riblets | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 498.008 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/laminar_microchannels/0/Re | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 996.016 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/laminar_microchannels/1/Re | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 41.4214 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/laminar_microchannels/0/laminar_friction_increase_pct_full_groove | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
