# JX-PPA-046 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Internal anode-pin grid that protects and senses water pipes, with magnet-electrode flow and fouling readout

## 2. Technical Field

Cathodic protection and in-pipe sensing.

## 3. Background and Verified Prior Art Distinction

Electromagnetic flow measurement [C10]; cathodic protection practice (zinc and magnesium anodes) is published.

Distinction: Using the same internal pin grid as both sacrificial protection and an electrode set for a magnet-electrode flow and fouling readout is not shown.

- [C10] Shercliff, J. A. (1962). The Theory of Electromagnetic Flow-Measurement. Cambridge University Press. https://catalog.hathitrust.org/Record/007065404

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Anode drive: zinc 0.23 [MODELED] V, magnesium 0.75 [MODELED] V.
- Honest limit: plain streaming potential in conductive water is tiny (0.00237335 [MODELED] V) and shorts out in 1.275e-10 [MODELED] s; the magnet-electrode reading is the useful signal.
- Pipe riblets as in packet 040: 126.193 [MODELED] um spacing.
- Keyed admission room in front of the controller: an earlier canal-lock admission room with two extra orthogonal channels caught the all-channel spoof at 1 [MODELED] with false reject 0.01175 [MODELED]; the Dec 11 asymmetric run with five channels, chaos-scaled time constants, equal apertures and keyed chaos-scheduled iris gating per channel reached a mean catch of 0.9704 [MODELED] over the sensor-side, step, ramp, replay and shaped-step attacks, catching a sensor-side shift at 0.954 [MODELED] with false reject 0.0135 [MODELED]. Honest limit: a change that is physically real upstream of admission is still missed 0.986 [MODELED] unless a signed outside reference is added (miss 0.03600000000000003 [MODELED]).

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Anode pins | zinc or magnesium pins through sealed bosses |
| 2 | Magnet pair | permanent magnets outside the pipe |
| 3 | Electrode readout | pins wired as electrode pairs to a high-impedance amplifier |
| 4 | Controller | keyed admission controller |

## 6. Assembly Steps

1. Install pin grid.
2. Mount magnet pair across one pin pair.
3. Wire pins to the readout and admission room.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Clamp-on anodes and commercial magnetic flowmeter.
- Stage 2 - intermediate upgrades and retrofits: Pin grid doubling as electrode set.
- Stage 3 - advanced integrated build: Integrated pin-sensor pipe by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 2: 224 electrode pair; 226 permanent magnet; 230 sacrificial anode

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A pipe whose internal anode pins also serve as electrodes of a magnet-electrode flow and fouling sensor.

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
| 126.193 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/2/spacing_s15_um | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.23 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /galvanic/anodes/0/V_drive_V | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 0.75 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /galvanic/anodes/6/V_drive_V | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 0.00237335 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /streaming/064 seawater/V_oc_check_Isc_times_R | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 1.275e-10 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /streaming/064 seawater/charge_relaxation_tau_s | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
