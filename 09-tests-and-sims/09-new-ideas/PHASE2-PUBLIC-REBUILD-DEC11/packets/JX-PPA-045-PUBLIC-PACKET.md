# JX-PPA-045 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Waste hubs with mobile conversion units, equal-path feed manifolds and outward heat reuse

## 2. Technical Field

Waste-to-energy hubs with mobile conversion units and a haul-energy dispatcher.

## 3. Background and Verified Prior Art Distinction

Vortex tubes and heat reuse [C18]; challenge-response sensor checks [C24].

Distinction: Equal-path feed manifolds, mount vibration locks and keyed admission of dispatch sensors applied to mobile hubs are not shown.

- [C18] US 1,952,281 (Ranque), Method and apparatus for obtaining from a fluid under pressure two currents of fluids at different temperatures (vortex tube). https://patents.google.com/patent/US1952281A/en
- [C24] Shoukry, Y., Martin, P., Yona, Y., Diggavi, S., Srivastava, M. (2015). PyCRA: physical challenge-response authentication for active sensors under spoofing attacks. ACM CCS 2015. doi:10.1145/2810103.2813679 https://dl.acm.org/doi/10.1145/2810103.2813679

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Equal-path tree manifold: a 16-outlet ladder manifold shows maldistribution 1.7795751161996836 [MODELED]; the equal-path tree brings it to zero [DERIVED].
- Mount vibration lock: a parallel tuned-mass bypass cut the two-stage mount resonance peak from 24.6427 [MODELED] to 4.3404695548557894 [MODELED]; adding a base-reacting voice coil driven by absolute velocity (skyhook) cut it to 1.0525536445110497 [MODELED] and the tuned-mass swing to 1.0133088606035368 [MODELED] (7.667772338539571 [MODELED] times less).
- Low-grade heat reuse 0.866726 [MODELED] to 0.869299 [MODELED] of input.
- Keyed admission room in front of the controller: an earlier canal-lock admission room with two extra orthogonal channels caught the all-channel spoof at 1 [MODELED] with false reject 0.01175 [MODELED]; the Dec 11 asymmetric run with five channels, chaos-scaled time constants, equal apertures and keyed chaos-scheduled iris gating per channel reached a mean catch of 0.9704 [MODELED] over the sensor-side, step, ramp, replay and shaped-step attacks, catching a sensor-side shift at 0.954 [MODELED] with false reject 0.0135 [MODELED]. Honest limit: a change that is physically real upstream of admission is still missed 0.986 [MODELED] unless a signed outside reference is added (miss 0.03600000000000003 [MODELED]).

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Conversion unit | containerized digester or gasifier |
| 2 | Feed manifold | equal-path tree |
| 3 | Mounts | tuned-mass bypass mounts |
| 4 | Dispatcher | keyed admission controller |

## 6. Assembly Steps

1. Site the mobile units; connect feed through the tree manifold.
2. Mount rotating equipment on vibration-lock mounts.
3. Route all dispatch sensors through the admission room.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Containerized units with standard mounts.
- Stage 2 - intermediate upgrades and retrofits: Add tree manifolds, mount locks, keyed dispatcher.
- Stage 3 - advanced integrated build: Integrated hub by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 5: 504 tuned mass; 506 voice-coil actuator; 510 skyhook amplifier controller
- FIG. 6: 600 input field; 602 canal-lock admission room; 604 entry gate; 606 exit gate; 608 first channel; 610 second channel; 612 third channel; 614 fourth channel; 616 fifth channel; 618 per-channel iris; 620 keyed chaotic schedule generator; 622 per-block key store; 624 cross-channel consistency check (D1); 626 keyed challenge injector (C2); 628 closed-hold step check (C3); 630 constrained hold-trend check (C4); 632 signed outside reference input; 634 release controller

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A waste hub whose mobile units are fed through an equal-path tree manifold and whose dispatcher reads only keyed-admitted sensors.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 1.7795751161996836 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /X_christmascene_sweep/tree_manifold_maldistribution/ladder_N16_header_over_branch_0.05/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 1 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/detection/K1_wave2_consistent_spoof_main4/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 0.01175 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/false_reject_test/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 0.9704 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/mean_catch_A2_to_A6/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.954 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/detection/A2_sensor_dc_offset_all_channels/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.0135 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/false_reject_test/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.986 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_width_family/fibonacci/detection/A5_replay_old_block_old_key_all_channels/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.03600000000000003 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /leftovers_to_watch/1/gap/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.866726 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /D_outward_heat_reuse/rows/p8bar_mu0.7/useful_out_per_electric_in_cooling_plus_heat_reuse/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 0.869299 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /D_outward_heat_reuse/rows/p6.9bar_mu0.5/useful_out_per_electric_in_cooling_plus_heat_reuse/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 24.6427 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L2_canal_lock_damping_two_stage_mount/baseline/two_stage_peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 4.3404695548557894 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L2_canal_lock_damping_two_stage_mount/best_within_1dB/peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 1.0525536445110497 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/peak/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 1.0133088606035368 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/stroke/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 7.667772338539571 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /B_tuning_fork_amplifier/selected/active_em_sky_core__min_stroke_any_peak_and_band/stroke_reduction_x/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
