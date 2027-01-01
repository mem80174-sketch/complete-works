# JX-PPA-039 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Exhaust-heat graded zones with sealed storage cells, duct surface rule and keyed controller admission

## 2. Technical Field

Waste-heat recovery ducts, graded temperature zones and sealed heat-storage cells kept hot by a host's own exhaust.

## 3. Background and Verified Prior Art Distinction

Riblets reduce turbulent skin friction [C01]; [C02]; [C03]; concave dimples raise heat transfer with modest friction [C22]; [C23]; vortex tubes split compressed air into hot and cold streams [C18]; [C19]; electrodynamic dust control is known [C25].

Distinction: None of these sources assigns wall textures by duty inside one exhaust-recovery duct (riblets on transport legs, dimples on exchange legs, smooth laminar passages), nor pairs it with a grounded bleed rod and a keyed admission room in front of the zone controller.

- [C01] Bechert, D. W., Bruse, M., Hage, W., van der Hoeven, J. G. T., Hoppe, G. (1997). Experiments on drag-reducing surfaces and their optimization with an adjustable geometry. Journal of Fluid Mechanics 338:59-87. https://ui.adsabs.harvard.edu/abs/1997JFM...338...59B/abstract
- [C02] Garcia-Mayoral, R., Jimenez, J. (2011). Drag reduction by riblets. Philosophical Transactions of the Royal Society A 369:1412-1427. doi:10.1098/rsta.2010.0359 https://royalsocietypublishing.org/doi/10.1098/rsta.2010.0359
- [C03] Walsh, M. J. (1983). Riblets as a viscous drag reduction technique. AIAA Journal 21(4):485-486. doi:10.2514/3.60126 https://doi.org/10.2514/3.60126
- [C18] US 1,952,281 (Ranque), Method and apparatus for obtaining from a fluid under pressure two currents of fluids at different temperatures (vortex tube). https://patents.google.com/patent/US1952281A/en
- [C19] Hilsch, R. (1947). The use of the expansion of gases in a centrifugal field as cooling process. Review of Scientific Instruments 18(2):108. doi:10.1063/1.1740893 https://doi.org/10.1063/1.1740893
- [C22] Chyu, M. K., Yu, Y., Ding, H., Downs, J. P., Soechting, F. O. (1997). Concavity enhanced heat transfer in an internal cooling passage. ASME 97-GT-437. doi:10.1115/97-GT-437 https://doi.org/10.1115/97-gt-437
- [C23] Ligrani, P. M., Oliveira, M. M., Blaskovich, T. (2003). Comparison of heat transfer augmentation techniques. AIAA Journal 41(3). doi:10.2514/2.1964 https://arc.aiaa.org/doi/10.2514/2.1964
- [C25] NASA Kennedy Space Center, Electrodynamic Dust Shield (Calle et al.), lunar surface demonstration report, NASA NTRS 20250009407. https://ntrs.nasa.gov/api/citations/20250009407/downloads/EDS_ESA%20Newsletter%20paper%202025_Final_WithAuthors.pdf

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Transport duct leg: rounded-tip riblets at spacing 541.752 [MODELED] um (s+ 15) cut fan power by 7.2 [MODELED] % at r_tip/s 0.05.
- Rounded-tip micro-riblets at r_tip/s 0.05 keep a turbulent skin-friction cut of 0.072 [MODELED] (razor tips 0.08 [MODELED], r_tip/s 0.02 0.0768 [MODELED]), spacing set at s+ 15 [C01]; [C02]; [C03].
- Three-way surface rule (heat walls): concave dimples reach thermal performance factor 1.63988 [DERIVED] to 1.77625 [DERIVED] at the published dimple point [C22]; [C23], while rounded-tip riblets on a heat wall score only 0.988313 [MODELED].
- Vortex-tube water capture on the dryer leg: 0.183514 [MODELED] L/kWh, behind a dehumidifier at 2 [ASSUMED] L/kWh; most yield is aftercooler condensate (honest limit).
- Bleed rod in air paths: a grounded 1 Mohm rod drops charge decay time to 5e-06 [MODELED] s from long dry-air hold times.
- Equal-path tree manifold: a 16-outlet ladder manifold shows maldistribution 1.7795751161996836 [MODELED]; the equal-path tree brings it to zero [DERIVED].
- Keyed admission room in front of the controller: an earlier canal-lock admission room with two extra orthogonal channels caught the all-channel spoof at 1 [MODELED] with false reject 0.01175 [MODELED]; the Dec 11 asymmetric run with five channels, chaos-scaled time constants, equal apertures and keyed chaos-scheduled iris gating per channel reached a mean catch of 0.9704 [MODELED] over the sensor-side, step, ramp, replay and shaped-step attacks, catching a sensor-side shift at 0.954 [MODELED] with false reject 0.0135 [MODELED]. Honest limit: a change that is physically real upstream of admission is still missed 0.986 [MODELED] unless a signed outside reference is added (miss 0.03600000000000003 [MODELED]).

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Exhaust duct with graded zone sections | galvanized or stainless sheet duct, insulated |
| 2 | Riblet film for transport legs | adhesive polymer riblet film, spacing near 541.752 um, rounded tips |
| 3 | Dimpled exchanger plates | stamped concave dimple plates on heat-exchange legs |
| 4 | Sealed storage cells | sealed steel cells with salt or phase-change fill |
| 5 | Grounded bleed rod | stainless rod, 1 Mohm bleed resistor to earth, mounted out of the air stream core |
| 6 | Equal-path tree manifold | folded sheet or printed manifold with equal path lengths |
| 7 | Zone controller with keyed admission room | microcontroller, 5 sensor channels with unequal time constants, keyed iris schedule, signed reference input |

## 6. Assembly Steps

1. Fit the graded duct sections in temperature order from the host exhaust outlet.
2. Apply riblet film to transport legs with grooves aligned to flow; install dimpled plates on exchange legs only.
3. Mount sealed storage cells on the hottest zone with the equal-path tree manifold feeding each cell.
4. Install the bleed rod at the duct wall and bond it to earth through the 1 Mohm resistor.
5. Wire the five sensor channels through the keyed admission room to the zone controller; load the per-block key and set fault-safe venting.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Off-the-shelf duct, adhesive riblet film, stamped dimple plates, standard thermostat controller.
- Stage 2 - intermediate upgrades and retrofits: Retrofit equal-path manifold, storage cells and keyed admission controller on an existing exhaust line.
- Stage 3 - advanced integrated build: Integrated printed duct with molded riblet and dimple zones, built and installed by the automated build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 4: 400 turbulent transport duct wall; 402 rounded-tip micro-riblets; 404 heat-transfer wall; 406 concave dimples; 420 flow direction; 422 riblet detail showing spacing s and tip radius r_tip
- FIG. 6: 600 input field; 602 canal-lock admission room; 604 entry gate; 606 exit gate; 608 first channel; 610 second channel; 612 third channel; 614 fourth channel; 616 fifth channel; 618 per-channel iris; 620 keyed chaotic schedule generator; 622 per-block key store; 624 cross-channel consistency check (D1); 626 keyed challenge injector (C2); 628 closed-hold step check (C3); 630 constrained hold-trend check (C4); 632 signed outside reference input; 634 release controller

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A waste-heat duct in which transport legs carry rounded-tip riblets and exchange legs carry concave dimples, feeding sealed storage cells.
2. The duct of claim 1 with a grounded bleed rod and a keyed multi-channel admission room ahead of the zone controller.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 541.752 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/0/spacing_s15_um | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 7.2 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/turbulent/0/tips/2/fan_or_drag_power_cut_pct | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.072 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section3_riblets/rows/2/skin_friction_reduction | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.08 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section3_riblets/inputs/peak_sharp_reduction | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.0768 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section3_riblets/rows/1/skin_friction_reduction | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 1.63988 | DERIVED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_D_fluid.json | /tpf_secondary_protrusion_range/low/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 1.77625 | DERIVED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_D_fluid.json | /tpf_secondary_protrusion_range/high/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 0.988313 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/heat_transfer/rows/2/TPF | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.183514 | MODELED | VORTEX-AND-FLUIDIC-LIFT-DEC11/results/sim_vortex_fluidic.json | /C_039_042_vortex_water/best/L_per_kWh_all_three/value | VORTEX-AND-FLUIDIC-LIFT-DEC11/VORTEX-AND-FLUIDIC-LIFT-REPORT.md |
| 5e-06 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /galvanic/anodes/1/bond_harvest_limit_W | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 1.7795751161996836 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /X_christmascene_sweep/tree_manifold_maldistribution/ladder_N16_header_over_branch_0.05/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 1 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/detection/K1_wave2_consistent_spoof_main4/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 0.01175 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/false_reject_test/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 0.9704 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/mean_catch_A2_to_A6/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.954 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/detection/A2_sensor_dc_offset_all_channels/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.0135 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_N/N5/false_reject_test/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.986 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /A_asymmetric_channels/best_by_width_family/fibonacci/detection/A5_replay_old_block_old_key_all_channels/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
| 0.03600000000000003 | MODELED | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/results/sim_asym_channels_tuning_fork.json | /leftovers_to_watch/1/gap/value | ASYMMETRIC-CHANNELS-TUNING-FORK-DEC11/ASYMMETRIC-CHANNELS-TUNING-FORK-REPORT.md |
