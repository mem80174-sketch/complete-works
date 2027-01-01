# JX-PPA-040 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Multi-lane flow network with rounded-tip riblet lanes, equal-path tree lanes and self-powered flow sensing

## 2. Technical Field

Fluid distribution networks with multiple lanes, including water pipes and hydraulic-ram drive pipes.

## 3. Background and Verified Prior Art Distinction

Riblets [C01]; [C02]; [C03], electromagnetic flow measurement [C10] and multi-stage letdown trims [C15] are known individually.

Distinction: The combination of lane-shaping with riblet transport lanes, equal-path tree branching, zero-electricity ram drive lanes and a magnet-and-electrode self-powered lane sensor is not shown in these sources.

- [C01] Bechert, D. W., Bruse, M., Hage, W., van der Hoeven, J. G. T., Hoppe, G. (1997). Experiments on drag-reducing surfaces and their optimization with an adjustable geometry. Journal of Fluid Mechanics 338:59-87. https://ui.adsabs.harvard.edu/abs/1997JFM...338...59B/abstract
- [C02] Garcia-Mayoral, R., Jimenez, J. (2011). Drag reduction by riblets. Philosophical Transactions of the Royal Society A 369:1412-1427. doi:10.1098/rsta.2010.0359 https://royalsocietypublishing.org/doi/10.1098/rsta.2010.0359
- [C03] Walsh, M. J. (1983). Riblets as a viscous drag reduction technique. AIAA Journal 21(4):485-486. doi:10.2514/3.60126 https://doi.org/10.2514/3.60126
- [C10] Shercliff, J. A. (1962). The Theory of Electromagnetic Flow-Measurement. Cambridge University Press. https://catalog.hathitrust.org/Record/007065404
- [C15] US 3,514,074 (Self), High energy loss fluid control (multi-stage tortuous-path letdown trim; reissued as RE32197). https://www.freepatentsonline.com/3514074.html

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- 0.2 m water pipe: riblet spacing 126.193 [MODELED] um; head loss 28433.4 [MODELED] to 26386.2 [MODELED] Pa; flow gain at equal head 4.18082 [MODELED] %.
- 0.1 m hydraulic-ram drive pipe: spacing 170.998 [MODELED] um; head loss 15485.2 [MODELED] to 14370.2 [MODELED] Pa.
- Hydraulic ram lanes deliver 1512 [MODELED] to 30672 [MODELED] L/day with zero electricity where a natural fall exists.
- Jet-pump secondary lanes: planning efficiency 0.363065 [MODELED] (no moving parts).
- Vortex-shedding sensor rod in a 040 pipe yields only 1.39548e-08 [MODELED] W: a signal, not a power source.
- Rounded-tip micro-riblets at r_tip/s 0.05 keep a turbulent skin-friction cut of 0.072 [MODELED] (razor tips 0.08 [MODELED], r_tip/s 0.02 0.0768 [MODELED]), spacing set at s+ 15 [C01]; [C02]; [C03].
- Equal-path tree manifold: a 16-outlet ladder manifold shows maldistribution 1.7795751161996836 [MODELED]; the equal-path tree brings it to zero [DERIVED].
- Keyed admission room in front of the controller: an earlier canal-lock admission room with two extra orthogonal channels caught the all-channel spoof at 1 [MODELED] with false reject 0.01175 [MODELED]; the Dec 11 asymmetric run with five channels, chaos-scaled time constants, equal apertures and keyed chaos-scheduled iris gating per channel reached a mean catch of 0.9704 [MODELED] over the sensor-side, step, ramp, replay and shaped-step attacks, catching a sensor-side shift at 0.954 [MODELED] with false reject 0.0135 [MODELED]. Honest limit: a change that is physically real upstream of admission is still missed 0.986 [MODELED] unless a signed outside reference is added (miss 0.03600000000000003 [MODELED]).

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Lane pipes | HDPE or steel pipe, 0.1 to 0.2 m |
| 2 | Riblet liner | riblet film or extruded riblet liner, 126.193 um or 170.998 um spacing, rounded tips |
| 3 | Equal-path tree manifold | fabricated or molded tree branch |
| 4 | Hydraulic ram | waste valve, check valve, air vessel, drive pipe |
| 5 | Flow sensor | permanent magnet pair and stainless electrode pair, or piezo shedding rod |
| 6 | Lane controller | keyed admission room, 5 channels |

## 6. Assembly Steps

1. Lay lanes from the equal-path tree manifold.
2. Insert riblet liner into turbulent lanes; leave laminar or low-velocity branches smooth.
3. Fit ram lanes where a natural fall exists; size the air vessel.
4. Install the magnet and electrode flow sensor on each lane and route signals through the keyed admission room.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Standard pipe with retrofit riblet liner and clamp-on flow meters.
- Stage 2 - intermediate upgrades and retrofits: Equal-path tree manifold, ram lanes and self-powered magnet-electrode sensors added.
- Stage 3 - advanced integrated build: Integrated extruded riblet pipe with built-in sensor ports, produced by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 4: 402 rounded-tip micro-riblets; 416 water lane pipe with riblet liner; 418 hydraulic-ram drive pipe; 420 flow direction; 422 riblet detail showing spacing s and tip radius r_tip

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A multi-lane flow network whose turbulent lanes carry rounded-tip riblets and whose branches follow an equal-path tree.
2. The network of claim 1 with a zero-electricity ram lane and a magnet-electrode lane sensor read through a keyed admission room.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 0.072 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section3_riblets/rows/2/skin_friction_reduction | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.08 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section3_riblets/inputs/peak_sharp_reduction | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.0768 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section3_riblets/rows/1/skin_friction_reduction | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 1.7795751161996836 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /X_christmascene_sweep/tree_manifold_maldistribution/ladder_N16_header_over_branch_0.05/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 1 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/detection/K1_wave2_consistent_spoof_main4/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 0.01175 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/false_reject_test/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 0.9704 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/mean_catch_A2_to_A6/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.954 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/detection/A2_sensor_dc_offset_all_channels/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.0135 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/false_reject_test/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.986 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_width_family/fibonacci/detection/A5_replay_old_block_old_key_all_channels/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.03600000000000003 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /leftovers_to_watch/1/gap/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 126.193 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/2/spacing_s15_um | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 28433.4 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/2/tips/0/head_loss_Pa_smooth | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 26386.2 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/2/tips/2/head_loss_Pa_riblets | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 4.18082 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/2/tips/2/flow_gain_equal_head_pct | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 170.998 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/3/spacing_s15_um | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 15485.2 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/3/tips/0/head_loss_Pa_smooth | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 14370.2 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/3/tips/2/head_loss_Pa_riblets | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 1512 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /G_hydraulic_ram/rows/H1m_ratio20/delivered_L_per_day/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 30672 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /G_hydraulic_ram/rows/H1m_ratio2/delivered_L_per_day/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 0.363065 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /I_jet_pump/best_efficiency/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 1.39548e-08 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /vortex_rod/2/P_elec_W | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
