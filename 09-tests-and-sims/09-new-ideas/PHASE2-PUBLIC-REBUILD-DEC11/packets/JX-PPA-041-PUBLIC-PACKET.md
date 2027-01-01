# JX-PPA-041 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Battery plus capacitor hybrid store with pulse-and-peak selector and keyed sensor admission

## 2. Technical Field

Hybrid electrical energy stores that route pulses to capacitors and steady loads to batteries.

## 3. Background and Verified Prior Art Distinction

Challenge-response authentication of active sensors is known [C24].

Distinction: The selector rule is fed only through a keyed, asymmetric multi-channel admission room so a spoofed current or temperature reading cannot force a wrong routing.

- [C24] Shoukry, Y., Martin, P., Yona, Y., Diggavi, S., Srivastava, M. (2015). PyCRA: physical challenge-response authentication for active sensors under spoofing attacks. ACM CCS 2015. doi:10.1145/2810103.2813679 https://dl.acm.org/doi/10.1145/2810103.2813679

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Keyed admission room in front of the controller: an earlier canal-lock admission room with two extra orthogonal channels caught the all-channel spoof at 1 [MODELED] with false reject 0.01175 [MODELED]; the Dec 11 asymmetric run with five channels, chaos-scaled time constants, equal apertures and keyed chaos-scheduled iris gating per channel reached a mean catch of 0.9704 [MODELED] over the sensor-side, step, ramp, replay and shaped-step attacks, catching a sensor-side shift at 0.954 [MODELED] with false reject 0.0135 [MODELED]. Honest limit: a change that is physically real upstream of admission is still missed 0.986 [MODELED] unless a signed outside reference is added (miss 0.03600000000000003 [MODELED]).
- Honest limit: no Dec 11 run changed the store chemistry figures; this packet adds the admission and safety blocks only.

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Battery string | off-the-shelf LFP cells |
| 2 | Capacitor bank | supercapacitor modules |
| 3 | Selector | DC-DC converter and contactor pair |
| 4 | Admission controller | 5 sensor channels (current, voltage, two temperatures, pressure), keyed iris schedule |
| 5 | Fault path | fuse, pre-charge resistor, safe-state contactor |

## 6. Assembly Steps

1. Connect battery and capacitor bank through the selector.
2. Wire all sensors through the keyed admission room.
3. Set the safe state: contactors open on any failed admission check.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Off-the-shelf battery, supercapacitor modules, BMS.
- Stage 2 - intermediate upgrades and retrofits: Add the selector rule and keyed admission controller.
- Stage 3 - advanced integrated build: Integrated hybrid module built by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 6: 600 input field; 602 canal-lock admission room; 604 entry gate; 606 exit gate; 608 first channel; 610 second channel; 612 third channel; 614 fourth channel; 616 fifth channel; 618 per-channel iris; 620 keyed chaotic schedule generator; 622 per-block key store; 624 cross-channel consistency check (D1); 626 keyed challenge injector (C2); 628 closed-hold step check (C3); 630 constrained hold-trend check (C4); 632 signed outside reference input; 634 release controller

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A hybrid store in which the pulse-and-peak selector acts only on readings released by a keyed multi-channel admission room.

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
