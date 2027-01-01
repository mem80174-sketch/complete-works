# JX-PPA-064 Public Packet - Phase 2 Clean Rebuild


All [MODELED] figures are paper simulation results with picked inputs; they require bench, tank or structural testing before any performance statement. [PUBLISHED] = outside source; [DERIVED] = closed-form physics or arithmetic; [ASSUMED] = an input picked for the model. Published material is cited as background and as boundaries of the combination; it is not claimed on its own.

## 1. Title

Mobile underwater barge-road tunnels and cargo hulls: sleek slightly rounded bow, rounded-tip riblets, retractable collar, local-bending hexcomb, staged canal-lock ballast and self-powered sensors

## 2. Technical Field

Marine hulls, underwater tunnel modules and ballast systems.

## 3. Background and Verified Prior Art Distinction

Riblets [C01]; [C02]; [C03], axe and wave-piercing bows [C04]; [C05], sandwich plates [C06]; [C07]; [C08], resistance method [C09], magnetic flow measurement [C10], staged letdown [C15], pressure exchangers [C16].

Distinction: The stack of slightly rounded sleek bow, rounded-tip riblet foul-release film, retractable baffled collar, magnet-electrode and piezo fouling sensor, local-bending hexcomb decks and staggered-tooth staged ballast is not shown together. No net hull-girder steel saving on stiffened cargo hulls is asserted.

- [C01] Bechert, D. W., Bruse, M., Hage, W., van der Hoeven, J. G. T., Hoppe, G. (1997). Experiments on drag-reducing surfaces and their optimization with an adjustable geometry. Journal of Fluid Mechanics 338:59-87. https://ui.adsabs.harvard.edu/abs/1997JFM...338...59B/abstract
- [C02] Garcia-Mayoral, R., Jimenez, J. (2011). Drag reduction by riblets. Philosophical Transactions of the Royal Society A 369:1412-1427. doi:10.1098/rsta.2010.0359 https://royalsocietypublishing.org/doi/10.1098/rsta.2010.0359
- [C03] Walsh, M. J. (1983). Riblets as a viscous drag reduction technique. AIAA Journal 21(4):485-486. doi:10.2514/3.60126 https://doi.org/10.2514/3.60126
- [C04] Keuning, J. A., Toxopeus, S., Pinkster, J. (2001). The effect of bowshape on the seakeeping performance of a fast monohull. RINA FAST 2001. doi:10.3940/rina.ft.2001.21 (the axe-bow line of work). https://doi.org/10.3940/rina.ft.2001.21
- [C05] Comparative study on added resistance and seakeeping performance of X-bow and wave-piercing monohull in regular head waves. Journal of Marine Science and Engineering 10(6):813 (2022). https://www.mdpi.com/2077-1312/10/6/813
- [C06] US 6,050,208 (Kennedy), Composite structural laminate, issued Apr 18, 2000 (steel-elastomer-steel sandwich plate system, SPS). https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/6050208
- [C07] US 5,778,813 (Kennedy), Composite steel structural plastic sandwich plate systems. https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5778813
- [C08] Kujala, P., Klanac, A. (2005). Steel sandwich panels in marine applications. Brodogradnja 56(4). https://hrcak.srce.hr/457
- [C09] Holtrop, J., Mennen, G. G. J. (1982). An approximate power prediction method. International Shipbuilding Progress 29(335):166-170. doi:10.3233/isp-1982-2933501 https://doi.org/10.3233/isp-1982-2933501
- [C10] Shercliff, J. A. (1962). The Theory of Electromagnetic Flow-Measurement. Cambridge University Press. https://catalog.hathitrust.org/Record/007065404
- [C15] US 3,514,074 (Self), High energy loss fluid control (multi-stage tortuous-path letdown trim; reissued as RE32197). https://www.freepatentsonline.com/3514074.html
- [C16] US 4,887,942 (Hauge), Pressure exchanger for liquids. https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4887942

Full verification notes: PRIOR-ART-VERIFICATION.md.

## 4. Summary and Verified Performance Ceilings

Each figure carries its tag; the source JSON and report for every figure are listed in section 11.

- Combined stack: 100 m feeder 0.144465 [MODELED] resistance saving, 358.54 [MODELED] t/yr fuel; 200 m 0.13116 [MODELED], 2142.99 [MODELED] t/yr; 300 m 0.107107 [MODELED], 4603.3 [MODELED] t/yr (fuel 600 USD/t [ASSUMED]).
- Bow: rounding the stem nose to 0.05 m cuts edge stress 36.0939 [MODELED] % and debris contact pressure 66.1246 [MODELED] %; head-sea change -7.83064 [MODELED] % (100 m, 18 deg, 16 kt).
- Riblet spacing 62.1463 [MODELED] to 107.389 [MODELED] um across the ships; riblet total reduction 0.0402597 [MODELED] to 0.0506501 [MODELED].
- Honest limit: hexcomb main hull is heavier on the hull-girder basis (-41.3573 [MODELED] t at 100 m, -290.449 [MODELED] t at 200 m); 300 m reaches only 0.798978 [MODELED] of stiffness. Hexcomb is used in decks, hatch covers and bulkheads only.
- MHD sensor 0.429583 [MODELED] V, 0.00692031 [MODELED] W, 1 % speed change at 72.6609 [MODELED] dB SNR; fouling -0.827854 [MODELED] to -7.9588 [MODELED] dB.
- Ballast: gauge head 1.00518e+06 [MODELED] Pa, jet 42.9583 [MODELED] m/s; staggered teeth raise sigma from 0.105331 [MODELED] to 1.26397 [MODELED] at 12 teeth; pressure exchanger cuts expel energy to 287195 [MODELED] to 28719.5 [MODELED] J per m3.
- Intake riblets at 10.619 [MODELED] um with groove sigma 0.0674716 [MODELED]: keep smooth throat and staggered teeth (honest).

## 5. Parts List (BOM)

| Item | Part | Specification |
|---|---|---|
| 1 | Bow section | sleek bow, 0.05 to 0.15 m nose radius |
| 2 | Riblet film | foul-release film, rounded tips r_tip/s 0.05 |
| 3 | Collar | retractable baffled hexcomb collar |
| 4 | Hexcomb panels | decks, hatch covers, bulkheads |
| 5 | Sensor | magnet, electrode pair, piezo rod |
| 6 | Ballast | intake valve, staggered-tooth Venturi, pressure exchanger |

## 6. Assembly Steps

1. Apply riblet film in dry dock.
2. Fit bow section.
3. Install collar.
4. Fit hexcomb decks.
5. Install sea-chest sensor.
6. Plumb staged ballast.

## 7. Full Staged Build Chain

- Stage 1 - today, off-the-shelf existing equipment: Riblet film and hull sensor on existing hull.
- Stage 2 - intermediate upgrades and retrofits: Bow section, collar.
- Stage 3 - advanced integrated build: Hexcomb secondary structure and integrated tunnels by the build units when built.

## 8. Drawing Reference Callouts

Figures are in drawings/ and in COMBINED-FOLLOWON-PROVISIONAL/COMBINED-PROVISIONAL-DRAWINGS.pdf.
- FIG. 2: 200 cargo hull; 202 sleek slightly rounded bow; 204 stem nose radius; 206 rounded-tip micro-riblet film on the wetted hull; 208 riblet cross-section detail with spacing s; 210 rounded riblet tip of radius r_tip; 212 retractable waterline collar with baffled hexcomb cells; 214 collar retraction actuator; 216 hexcomb sandwich deck panel; 218 hexcomb sandwich hatch cover; 220 hexcomb sandwich bulkhead; 222 hull-flush sea-chest sampling channel; 224 electrode pair; 226 permanent magnet; 228 piezo sensing rod; 230 sacrificial anode; 232 foul-release coating layer carrying the riblets
- FIG. 3: 300 pressure hull or tunnel module; 302 valved seawater intake; 304 spring check valve; 306 motive nozzle; 308 staggered angled teeth (partial baffles); 310 throat; 312 diffuser; 314 first ballast compartment; 316 second ballast compartment; 318 third ballast compartment; 320 interlocking lock gate between compartments; 322 isobaric pressure exchanger; 324 booster pump; 326 one-atmosphere gas bag; 328 recovery turbine; 330 discharge to sea

## 9. Electronics and Safety Block

Electronics and safety block (applies to every powered embodiment): firmware with a signed image and a fixed boot order; calibration at assembly and on a schedule against a reference standard, with the calibration record stored next to the per-block key; EMI and grounding by a single-point ground, shielded sensor leads and the bleed path to earth; fault and safe state, in which any failed admission check, out-of-range reading or lost heartbeat drives actuators, valves and contactors to their safe position; diagnostics that log every check result and self-test at power-up; connectors and mounting with keyed, latched connectors and vibration-rated mounts.

## 10. Rough Placeholder Claim Outline

Placeholder only. Final claims are in COMBINED-FOLLOWON-PROVISIONAL/FINAL-CLAIMS-FOR-project-REVIEW.md for review all at once before filing.
1. A cargo hull stack with a slightly rounded sleek bow, rounded-tip riblet film, retractable baffled collar, hexcomb secondary structure and a magnet-electrode fouling sensor.

## 11. Figure Ledger (exact values and sources)

| Value | Tag | Source JSON (under 09-tests-and-sims/09-new-ideas) | JSON path | Report |
|---|---|---|---|---|
| 1 | MODELED | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/results/sim_canal_lock_leftovers.json | /L1_canal_lock_signal_admission/configs/full_canal_lock_plus_extra_channels/detection/K1_wave2_consistent_spoof_main4/value | PUBLIC-WAVE2-LEFTOVERS-CANAL-LOCK-DEC11/CANAL-LOCK-LEFTOVERS-REPORT.md |
| 0.144465 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section4_combined/rows/0/combined_resistance_saving | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 358.54 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section4_combined/rows/0/fuel_saved_t_per_year | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.13116 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section4_combined/rows/1/combined_resistance_saving | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 2142.99 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section4_combined/rows/1/fuel_saved_t_per_year | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.107107 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section4_combined/rows/2/combined_resistance_saving | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 4603.3 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section4_combined/rows/2/fuel_saved_t_per_year | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 36.0939 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section2_bow/sweet_spot/0/edge_stress_drop_vs_razor_pct | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 66.1246 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section2_bow/sweet_spot/0/contact_pressure_drop_vs_razor_pct | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| -7.83064 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section2_bow/volume_feasible_choice/2/change_vs_reference_pct | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 62.1463 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section3_riblets/rows/12/spacing_s15_um | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 107.389 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section3_riblets/rows/36/spacing_s15_um | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.0402597 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section4_combined/rows/0/riblet_total_resistance_reduction | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.0506501 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section4_combined/rows/2/riblet_total_resistance_reduction | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| -41.3573 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section1_structure/ships/0/cases/steel hexcomb/lightest_matching_local_bending/extra_payload_hull_girder_basis_t | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| -290.449 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section1_structure/ships/1/cases/steel hexcomb/lightest_matching_local_bending/extra_payload_hull_girder_basis_t | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.798978 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section1_structure/panel_rows/111/D_over_stiffened_long | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.429583 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /fouling_mhd/V_oc_V | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 0.00692031 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /mhd/rows/2/P_matched_W | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 72.6609 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /mhd/rows/2/SNR_1pct_speed_change_dB | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| -0.827854 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /fouling_mhd/rows/1/change_vs_clean_dB | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| -7.9588 | MODELED | STATIC-DAMPENER-ACDC-ROD-DEC11/results/sim_static_acdc_rod.json | /fouling_mhd/rows/3/change_vs_clean_dB | STATIC-DAMPENER-ACDC-ROD-DEC11/STATIC-DAMPENER-ACDC-ROD-REPORT.md |
| 1.00518e+06 | MODELED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_E_ballast.json | /energy/pump_ideal_expel_J/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 42.9583 | MODELED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_E_ballast.json | /self_start/nozzle_velocity_m_s/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 0.105331 | MODELED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_E_ballast.json | /self_start/cavitation_number_jet_at_1atm/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 1.26397 | MODELED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_E_ballast.json | /staggered_teeth/cavitation_by_N/12/labyrinth_angle_0/sigma/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 287195 | MODELED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_E_ballast.json | /exchanger_pair_electric_per_m3_expelled_J/eta_x_0.8/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 28719.5 | MODELED | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/results/sim_E_ballast.json | /exchanger_pair_electric_per_m3_expelled_J/eta_x_0.98/v | HOTSPOT-COATING-DIMPLES-SWEEP-DEC11/HOTSPOT-COATING-DIMPLES-REPORT.md |
| 10.619 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/intake_064/spacing_s15_um | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
| 0.0674716 | MODELED | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/results/sim_064_cargo_hull.json | /section5_cross_family/intake_064/cavitation_number_valley | 064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11/064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md |
