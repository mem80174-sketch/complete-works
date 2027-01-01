# JX-PPA-048 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Gel-carried computing medium with vertical heat channels and three-way coolant surface rule

## 2. Technical Field

Computing media carried in gel with cooled skins.

## 3. Background and Verified Prior Art Distinction

Dimple heat transfer [C22]; [C23] and riblets [C01]; [C02] are known.

Distinction: Assigning riblets to turbulent manifolds, smooth walls to laminar cold-plate microchannels and dimples to turbulent heat walls, under edge-on graphite channels and tree manifolds, is not shown.

- [C01] Bechert, D. W., Bruse, M., Hage, W., van der Hoeven, J. G. T., Hoppe, G. (1997). Experiments on drag-reducing surfaces and their optimization with an adjustable geometry. Journal of Fluid Mechanics 338:59-87. https://ui.adsabs.harvard.edu/abs/1997JFM...338...59B/abstract
- [C02] Garcia-Mayoral, R., Jimenez, J. (2011). Drag reduction by riblets. Philosophical Transactions of the Royal Society A 369:1412-1427. doi:10.1098/rsta.2010.0359 https://royalsocietypublishing.org/doi/10.1098/rsta.2010.0359
- [C22] Chyu, M. K., Yu, Y., Ding, H., Downs, J. P., Soechting, F. O. (1997). Concavity enhanced heat transfer in an internal cooling passage. ASME 97-GT-437. doi:10.1115/97-GT-437 https://doi.org/10.1115/97-gt-437
- [C23] Ligrani, P. M., Oliveira, M. M., Blaskovich, T. (2003). Comparison of heat transfer augmentation techniques. AIAA Journal 41(3). doi:10.2514/2.1964 https://arc.aiaa.org/doi/10.2514/2.1964

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Vertical heat channels: 1 mm graphite with radial edge-on channels gives a best equal-mass hotspot rise of 6.926291465737231 [MODELED] K versus 51.99723559446349 [MODELED] K for copper in the same 2-D model.
- Turbulent supply manifold 40 mm: spacing 155.742 [MODELED] um, 4666.85 [MODELED] to 4330.84 [MODELED] Pa; return 25 mm: 103.112 [MODELED] um, 17034.9 [MODELED] to 15808.4 [MODELED] Pa.
- Three-way surface rule (laminar): in laminar microchannels (Re 498.008 [MODELED] to 996.016 [MODELED]) grooves only add wetted area, up to 41.4214 [MODELED] % more friction, so these walls stay smooth.
- Three-way surface rule (heat walls): concave dimples reach thermal performance factor 1.63988 [DERIVED] to 1.77625 [DERIVED] at the published dimple point [C22]; [C23], while rounded-tip riblets on a heat wall score only 0.988313 [MODELED].
- Vortex spot cooling COP 0.166658 [MODELED] versus liquid plus fan 33.6641 [MODELED]: liquid wins (honest).
- Equal-path tree manifold: a 16-outlet ladder manifold shows maldistribution 1.7795751161996836 [MODELED]; the equal-path tree brings it to zero [DERIVED].

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Gel medium | holding gel with function-class ballast |
| 2 | Heat channels | edge-on graphite radial channels |
| 3 | Cold plate | smooth laminar microchannels |
| 4 | Manifolds | riblet-lined turbulent supply and return |
| 5 | Tree manifold | equal-path distributor |

## 6. Assembly Steps

1. Lay heat channels under the hottest units.
2. Bond cold plate with smooth microchannels.
3. Fit riblet-lined manifolds and the equal-path tree.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Commercial cold plates and manifolds.
- Stage 2 - intermediate upgrades and retrofits: Add riblet liners and graphite channels.
- Stage 3 - advanced integrated build: Integrated gel module by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 4: 402 rounded-tip micro-riblets; 408 laminar cold-plate microchannel; 410 smooth microchannel wall; 412 turbulent coolant supply manifold with riblets; 414 turbulent coolant return manifold with riblets

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A cooled gel computing module whose cold-plate microchannels are smooth, whose turbulent manifolds carry rounded-tip riblets and whose heat walls carry concave dimples.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 1.63988 | DERIVED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_D_fluid.json | /tpf_secondary_protrusion_range/low/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 1.77625 | DERIVED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_D_fluid.json | /tpf_secondary_protrusion_range/high/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 0.988313 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/heat_transfer/rows/2/TPF | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 1.7795751161996836 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /X_christmascene_sweep/tree_manifold_maldistribution/ladder_N16_header_over_branch_0.05/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 1 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/detection/K1_wave2_consistent_spoof_main4/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 6.926291465737231 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L3_thermal_extra_vertical_channels/best_equal_mass/peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 51.99723559446349 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L3_thermal_extra_vertical_channels/copper_equal_mass_peak/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 155.742 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/4/spacing_s15_um | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 4666.85 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/4/tips/0/head_loss_Pa_smooth | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 4330.84 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/4/tips/2/head_loss_Pa_riblets | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 103.112 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/5/spacing_s15_um | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 17034.9 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/5/tips/0/head_loss_Pa_smooth | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 15808.4 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/5/tips/2/head_loss_Pa_riblets | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 498.008 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/laminar_microchannels/0/Re | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 996.016 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/laminar_microchannels/1/Re | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 41.4214 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/laminar_microchannels/0/laminar_friction_increase_pct_full_groove | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.166658 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /F_048_050_spot_cooling/vortex_best_COP_chip_330K/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 33.6641 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /F_048_050_spot_cooling/liquid_plus_radiator_fan_COP/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
