# JX-PPA-042 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Salt-liquid drying ahead of evaporative cooling with vortex hot-stream regeneration and duct surface rule

## 2. Technical Field

Liquid-desiccant drying ahead of evaporative cooling.

## 3. Background and Verified Prior Art Distinction

Vortex tubes [C18]; [C19], riblets [C01]; [C02] and dimple heat transfer [C22]; [C23] are known.

Distinction: Routing a vortex-tube hot stream into desiccant regeneration while the transport ducts carry riblets and the exchange walls carry dimples is not shown.

- [C01] Bechert, D. W., Bruse, M., Hage, W., van der Hoeven, J. G. T., Hoppe, G. (1997). Experiments on drag-reducing surfaces and their optimization with an adjustable geometry. Journal of Fluid Mechanics 338:59-87. https://ui.adsabs.harvard.edu/abs/1997JFM...338...59B/abstract
- [C02] Garcia-Mayoral, R., Jimenez, J. (2011). Drag reduction by riblets. Philosophical Transactions of the Royal Society A 369:1412-1427. doi:10.1098/rsta.2010.0359 https://royalsocietypublishing.org/doi/10.1098/rsta.2010.0359
- [C18] US 1,952,281 (Ranque), Method and apparatus for obtaining from a fluid under pressure two currents of fluids at different temperatures (vortex tube). https://patents.google.com/patent/US1952281A/en
- [C19] Hilsch, R. (1947). The use of the expansion of gases in a centrifugal field as cooling process. Review of Scientific Instruments 18(2):108. doi:10.1063/1.1740893 https://doi.org/10.1063/1.1740893
- [C22] Chyu, M. K., Yu, Y., Ding, H., Downs, J. P., Soechting, F. O. (1997). Concavity enhanced heat transfer in an internal cooling passage. ASME 97-GT-437. doi:10.1115/97-GT-437 https://doi.org/10.1115/97-gt-437
- [C23] Ligrani, P. M., Oliveira, M. M., Blaskovich, T. (2003). Comparison of heat transfer augmentation techniques. AIAA Journal 41(3). doi:10.2514/2.1964 https://arc.aiaa.org/doi/10.2514/2.1964

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Heat reuse: the vortex hot stream and compressor heat return 0.866726 [MODELED] to 0.869299 [MODELED] of input as low-grade heat, while a thermoelectric harvester gets only 0.00102155 [MODELED] to 0.00162529 [MODELED].
- Transport duct riblets at 541.752 [MODELED] um.
- Three-way surface rule (heat walls): concave dimples reach thermal performance factor 1.63988 [DERIVED] to 1.77625 [DERIVED] at the published dimple point [C22]; [C23], while rounded-tip riblets on a heat wall score only 0.988313 [MODELED].
- Equal-path tree manifold: a 16-outlet ladder manifold shows maldistribution 1.7795751161996836 [MODELED]; the equal-path tree brings it to zero [DERIVED].
- Keyed admission room in front of the controller: an earlier canal-lock admission room with two extra orthogonal channels caught the all-channel spoof at 1 [MODELED] with false reject 0.01175 [MODELED]; the Dec 11 asymmetric run with five channels, chaos-scaled time constants, equal apertures and keyed chaos-scheduled iris gating per channel reached a mean catch of 0.9704 [MODELED] over the sensor-side, step, ramp, replay and shaped-step attacks, catching a sensor-side shift at 0.954 [MODELED] with false reject 0.0135 [MODELED]. Honest limit: a change that is physically real upstream of admission is still missed 0.986 [MODELED] unless a signed outside reference is added (miss 0.03600000000000003 [MODELED]).

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Desiccant contactor | LiCl or CaCl2 liquid-desiccant contactor |
| 2 | Regenerator | plate regenerator with dimpled walls |
| 3 | Vortex tube | commercial vortex tube on plant compressed air |
| 4 | Ducts | riblet-lined supply ducts |
| 5 | Manifold | equal-path tree distributor |
| 6 | Controller | keyed admission controller |

## 6. Assembly Steps

1. Install the contactor ahead of the evaporative cooler.
2. Pipe the vortex hot stream to the regenerator inlet.
3. Line supply ducts with riblet film; fit dimpled plates in the regenerator.
4. Distribute desiccant through the equal-path tree.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Commercial liquid-desiccant unit and vortex tube where compressed air is free.
- Stage 2 - intermediate upgrades and retrofits: Retrofit hot-stream routing, riblet ducts, dimpled regenerator.
- Stage 3 - advanced integrated build: Integrated unit by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 4: 400 turbulent transport duct wall; 402 rounded-tip micro-riblets; 404 heat-transfer wall; 406 concave dimples

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A drying stage ahead of an evaporative cooler whose regenerator is heated by a vortex-tube hot stream and whose exchange walls carry concave dimples.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 541.752 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/0/spacing_s15_um | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 1.63988 | DERIVED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_D_fluid.json | /tpf_secondary_protrusion_range/low/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 1.77625 | DERIVED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_D_fluid.json | /tpf_secondary_protrusion_range/high/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 0.988313 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/heat_transfer/rows/2/TPF | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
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
| 0.00102155 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /D_outward_heat_reuse/rows/p6.9bar_mu0.5/TEG_share_of_compressor/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 0.00162529 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /D_outward_heat_reuse/rows/p8bar_mu0.7/TEG_share_of_compressor/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
