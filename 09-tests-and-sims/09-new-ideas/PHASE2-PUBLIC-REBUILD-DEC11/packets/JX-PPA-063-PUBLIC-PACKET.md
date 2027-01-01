# JX-PPA-063 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Air-gapped one-way optical prism gate with canal-lock chambers, optical diodes, Christmascene tree tiles, sunken parabola and ESD bleed rod

## 2. Technical Field

One-way optical entry for air-gapped computers.

## 3. Background and Verified Prior Art Distinction

Faraday isolators [C11], moth-eye surfaces [C12], nonimaging concentrators [C13], carbon nanotube black coatings [C14], dust shields [C25].

Distinction: Staged lock chambers with diode gates, stepped hexagonal tree tiles, a black-lined sunken parabola well and a grounded bleed rod in one gate are not shown.

- [C11] Aplet, L. J., Carson, J. W. (1964). A Faraday effect optical isolator. Applied Optics 3(4):544. doi:10.1364/AO.3.000544 https://doi.org/10.1364/ao.3.000544
- [C12] Clapham, P. B., Hutley, M. C. (1973). Reduction of lens reflexion by the moth eye principle. Nature 244:281-282. doi:10.1038/244281a0 https://www.nature.com/articles/244281a0
- [C13] Winston, R. (1974). Principles of solar concentrators of a novel design. Solar Energy 16:89-95. https://ui.adsabs.harvard.edu/abs/1974SoEn...16...89W/abstract
- [C14] Theocharous, E. et al. The partial space qualification of a vertically aligned carbon nanotube coating on aluminium substrates for EO applications. National Physical Laboratory publication 6188. https://eprintspublications.npl.co.uk/6188/
- [C25] NASA Kennedy Space Center, Electrodynamic Dust Shield (Calle et al.), lunar surface demonstration report, NASA NTRS 20250009407. https://ntrs.nasa.gov/api/citations/20250009407/downloads/EDS_ESA%20Newsletter%20paper%202025_Final_WithAuthors.pdf

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Baseline shared box 77.0774 [MODELED] dB; parts sum 181.99 [MODELED] dB; one-photon line 158.923 [MODELED] dB.
- Build chain: T1 126.054 [MODELED], T2 137.258 [MODELED], T2b 178.051 [MODELED], T3 181.99 [MODELED] dB.
- Lock chambers: 1 chamber 134.067 [MODELED], 2 chambers 181.482 [MODELED] dB.
- Christmascene CNT tree tiles alone add 64.3453 [MODELED] dB (tile return 3.03171e-05 [MODELED]).
- Diode-gate chain: 108.072 [MODELED], 149.131 [MODELED], 177.888 [MODELED], 181.586 [MODELED] dB.
- Forward-running stray with diodes plus tilt plus Brewster: 149.86373985983113 [MODELED] dB, still 9.059260140168874 [MODELED] dB under the line (honest).
- Sunken well lined with tree tiles returns 9.096441926537449e-06 [MODELED] (CNT-lined 0.00010500093839803712 [MODELED]); useful concentration cap 25.675349638629964 [MODELED].
- Diode window on the well cuts stray exiting back to 0.000349592 [MODELED].
- Bleed rod: decay 2e-06 [MODELED] s versus 20000 [MODELED] s isolated; dust force 8.12588 [MODELED] to 203.147 [MODELED] times weight.
- Vortex-cooled walls reach 173.373 [MODELED] dB but use 1624.13 [MODELED] W versus Peltier 16.2589 [MODELED] W (honest).

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Housing | black anodized enclosure |
| 2 | Entrance | graded-index face |
| 3 | Diode gates | Faraday isolators |
| 4 | Lock chambers | 2 or 3 with blade gates |
| 5 | Tiles | stepped CNT-black hexagonal tree tiles |
| 6 | Well | sunken parabola with absorber and diode window |
| 7 | Bleed rod | grounded via 1 Mohm |
| 8 | Receiver | single-mode fiber |

## 6. Assembly Steps

1. Fit entrance face.
2. Install diodes and lock chambers in series.
3. Line walls with tree tiles.
4. Set sunken well.
5. Mount bleed rod out of beam.
6. Couple to fiber.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Black paint, 2 isolators, open detector.
- Stage 2 - intermediate upgrades and retrofits: CNT black, 3 dual isolators, fiber, 250 K walls.
- Stage 3 - advanced integrated build: Tree tiles, 3 chambers, 77 K walls by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 1: 100 one-way optical gate housing; 102 entrance aperture with graded-index (moth-eye style) face; 104 optical diode gate (Faraday isolator); 106 first lock chamber; 108 second lock chamber; 110 mechanical blade gate between lock chambers; 112 stepped hexagonal tree tiles (Christmascene shape) in carbon-nanotube black; 114 sunken parabola well; 116 pinpoint absorber at the well focus; 118 diode window over the well; 120 electrostatic bleed rod, outside the beam path; 122 bleed resistor to ground; 124 single-mode fiber receiver; 126 photodiode catcher at the diode reject port; 128 cooled wall

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A one-way optical gate with staged lock chambers, diode gates, stepped hexagonal tree tiles, a sunken black-lined parabola well and a grounded bleed rod.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 1 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/detection/K1_wave2_consistent_spoof_main4/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 77.0774 | MODELED | 063-WAVE3-NEW-MATERIALS-DEC11/results/sim_063_new_materials.json | /A_wave2_reproduction/shared_black_paint_b2_dB/value | 063-WAVE3-NEW-MATERIALS-DEC11/063-NEW-MATERIALS-REPORT.md |
| 181.99 | MODELED | 063-WAVE3-NEW-MATERIALS-DEC11/results/sim_063_new_materials.json | /A_wave2_reproduction/best_dB/value | 063-WAVE3-NEW-MATERIALS-DEC11/063-NEW-MATERIALS-REPORT.md |
| 158.923 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /C_063_diodes_tilt_prism_black_parabola/C1_too_bright_cascade/rows/P0.001W/one_photon_line_needed_dB/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 126.054 | MODELED | 063-WAVE3-NEW-MATERIALS-DEC11/results/sim_063_new_materials.json | /I_build_chain/T1_cots/shared_box/stray_only_dB/value | 063-WAVE3-NEW-MATERIALS-DEC11/063-NEW-MATERIALS-REPORT.md |
| 137.258 | MODELED | 063-WAVE3-NEW-MATERIALS-DEC11/results/sim_063_new_materials.json | /F_thermal_floor/1550nm_0p8nm/T300K/open_floor_dB/value | 063-WAVE3-NEW-MATERIALS-DEC11/063-NEW-MATERIALS-REPORT.md |
| 178.051 | MODELED | 063-WAVE3-NEW-MATERIALS-DEC11/results/sim_063_new_materials.json | /I_build_chain/T2b_intermediate_single_mode_fiber/shared_box/total_dB_parts_sum/value | 063-WAVE3-NEW-MATERIALS-DEC11/063-NEW-MATERIALS-REPORT.md |
| 134.067 | MODELED | 063-WAVE3-NEW-MATERIALS-DEC11/results/sim_063_new_materials.json | /G_canal_lock/mechanical_blade_60dB_edge1e-06_K1/shared_box_parts_only_dB/value | 063-WAVE3-NEW-MATERIALS-DEC11/063-NEW-MATERIALS-REPORT.md |
| 181.482 | MODELED | 063-WAVE3-NEW-MATERIALS-DEC11/results/sim_063_new_materials.json | /G_canal_lock/mechanical_blade_60dB_edge1e-06_K2/shared_box_parts_only_dB/value | 063-WAVE3-NEW-MATERIALS-DEC11/063-NEW-MATERIALS-REPORT.md |
| 64.3453 | MODELED | 063-WAVE3-NEW-MATERIALS-DEC11/results/sim_063_new_materials.json | /I_single_levers_gain_dB_over_shared_77p0774/christmascene_tree_cnt_wall/value | 063-WAVE3-NEW-MATERIALS-DEC11/063-NEW-MATERIALS-REPORT.md |
| 3.03171e-05 | MODELED | 063-WAVE3-NEW-MATERIALS-DEC11/results/sim_063_new_materials.json | /D_wedge_and_tree_traps/christmascene_tree_4_tiers/cnt_return/value | 063-WAVE3-NEW-MATERIALS-DEC11/063-NEW-MATERIALS-REPORT.md |
| 108.072 | MODELED | 063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/results/sim_063_diodes_diamond_heat.json | /E_build_chain/T1_today_2_single_isolators_open_300K/value | 063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/063-DIODES-DIAMOND-CONES-REPORT.md |
| 149.131 | MODELED | 063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/results/sim_063_diodes_diamond_heat.json | /B_diode_light_gates/dual_stage_K3_f_co_sweep/f0.001_smf/with_300K_glow_dB/value | 063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/063-DIODES-DIAMOND-CONES-REPORT.md |
| 177.888 | MODELED | 063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/results/sim_063_diodes_diamond_heat.json | /E_build_chain/T2_3_dual_isolators_cnt_smf_300K/value | 063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/063-DIODES-DIAMOND-CONES-REPORT.md |
| 181.586 | MODELED | 063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/results/sim_063_diodes_diamond_heat.json | /E_build_chain/_3_dual_isolators_cnt_smf_250K/value | 063-DIODES-DIAMOND-CONES-HEAT-REUSE-DEC11/063-DIODES-DIAMOND-CONES-REPORT.md |
| 149.86373985983113 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /C_063_diodes_tilt_prism_black_parabola/C4_combined/rows/tir_only_pile10_oob0_tis0/open_with_glow_dB/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 9.059260140168874 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /C_063_diodes_tilt_prism_black_parabola/C4_combined/rows/tir_only_pile10_oob0_tis0/gap_to_one_photon_line_dB/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 9.096441926537449e-06 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /C_063_diodes_tilt_prism_black_parabola/C5_sunken_parabola/rows/f_over_a100/diffuse_return_sunken_tree_tile_lined_well/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.00010500093839803712 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /C_063_diodes_tilt_prism_black_parabola/C5_sunken_parabola/rows/f_over_a100/diffuse_return_sunken_black_lined_well/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 25.675349638629964 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /C_063_diodes_tilt_prism_black_parabola/C5_sunken_parabola/rows/f_over_a100/concentration/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.000349592 | MODELED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_B_well.json | /layers/L5_plus_diode_window/stray/return_fraction_with_diode/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 2e-06 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /esd_063/bleed/3/tau_s | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 20000 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /esd_063/bleed/0/tau_s | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 8.12588 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /esd_063/rows/1/electric_over_gravity | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 203.147 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /esd_063/rows/2/electric_over_gravity | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 173.373 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /B_063_vortex_wall_cooling/grid/p8bar_mu0.2/fixed_8scfm_tube_full_box_0p1m_25mm_foam/open_total_dB/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 1624.13 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /B_063_vortex_wall_cooling/grid/p8bar_mu0.2/compressor_W/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 16.2589 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /B_063_vortex_wall_cooling/competitors_250K/tec_two_stage/input_W_full_box_0p1m_25mm_foam/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
