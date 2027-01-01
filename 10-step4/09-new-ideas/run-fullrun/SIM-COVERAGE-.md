# SIM-COVERAGE — full run
. No over-unity. Labels as in RESULTS. needs bench never blocks.

## New dedicated sims this run (27) + Q57 bench + mats screen + #379-on-every-row
| sim | serves | worst / mid / best | unit | label |
|---|---|---|---|---|
| sim_q55_stick_power_cut_A_DDR5_DIMM_NOSYL_ | #378, Q55, HSTICK-A-NOSYL | 67.8 / 24.2 / 20.8 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W) |
| sim_q55_stick_power_cut_A_DDR5_DIMM_SYL_ | #378, Q55, HSTICK-A-SYL | 67.8 / 17.0 / 10.4 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W); Syldrun duty ASSUMED |
| sim_q55_stick_power_cut_B_E3S_NOSYL_ | #378, Q55, HSTICK-B-NOSYL | 16.0 / 5.7 / 4.9 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W) |
| sim_q55_stick_power_cut_B_E3S_SYL_ | #378, Q55, HSTICK-B-SYL | 16.0 / 4.0 / 2.5 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W); Syldrun duty ASSUMED |
| sim_q55_stick_power_cut_B_E3S_2T_NOSYL_ | #378, Q55, HSTICK-B-NOSYL | 10.0 / 3.6 / 3.1 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W) |
| sim_q55_stick_power_cut_B_E3S_2T_SYL_ | #378, Q55, HSTICK-B-SYL | 10.0 / 2.5 / 1.5 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W); Syldrun duty ASSUMED |
| sim_q55_stick_power_cut_B_E3L_2T_NOSYL_ | #378, Q55, HSTICK-B-NOSYL | 5.7 / 2.0 / 1.8 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W) |
| sim_q55_stick_power_cut_B_E3L_2T_SYL_ | #378, Q55, HSTICK-B-SYL | 5.7 / 1.4 / 0.9 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W); Syldrun duty ASSUMED |
| sim_q55_stick_power_cut_B_EDSFF_connector_max_NOSYL_ | #378, Q55, HSTICK-B-NOSYL | 5.1 / 1.8 / 1.5 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W) |
| sim_q55_stick_power_cut_B_EDSFF_connector_max_SYL_ | #378, Q55, HSTICK-B-SYL | 5.1 / 1.3 / 0.8 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W); Syldrun duty ASSUMED |
| sim_q55_stick_power_cut_B_AIC_slot_NOSYL_ | #378, Q55, HSTICK-B-NOSYL | 5.3 / 1.9 / 1.6 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W) |
| sim_q55_stick_power_cut_B_AIC_slot_SYL_ | #378, Q55, HSTICK-B-SYL | 5.3 / 1.3 / 0.8 | x power cut needed to fit sustained slot budget (1.0 = fits) | derived (quote slot W, screen/quote/sim part W); Syldrun duty ASSUMED |
| sim_q55_stick_C_fit_ | #378, Q55, HSTICK-C-SYL, HSTICK-C-NOSYL | 1.0 / 1.0 / 1.0 | x power cut on the stick (1.0 = fits as-is) | derived |
| sim_q55_stick_area_towers_ | #378, Q55 | 24 / 62 / 301 | max tower footprints by bare board area (one face, no PHY/PMIC/routing) | derived (quote outlines; tower footprint sim) |
| sim_q55_stick_link_ceiling_ | #378, Q55 | 31.5 / 44.8 / 63.0 | GB/s per stick link ceiling (B x8 / A DDR5-5600 / B x16) | derived (public PCIe 5.0 / DDR5 rates) |
| sim_q379_carnot_chip_rack_ | #379, Q-HEAT-SPLIT, HHEATGATE1, card | 4.79 / 13.11 / 20.1 | % Carnot ceiling heat->work | derived (Carnot, cold side 25 C) |
| sim_q379_te_chip_rack_ | #379, Q-HEAT-SPLIT, HHEATGATE1 | 0.49 / 2.38 / 4.91 | % heat->electric (thermoelectric skin) | sim (TE formula; ZT 0.5/1.0/1.5 ASSUMED from public typical range) |
| sim_q379_carnot_engine_exhaust_ | #379, Q-HEAT-SPLIT, HHEATGATE1, card | 43.01 / 55.71 / 65.85 | % Carnot ceiling heat->work | derived (Carnot, cold side 25 C) |
| sim_q379_te_engine_exhaust_ | #379, Q-HEAT-SPLIT, HHEATGATE1 | 5.39 / 12.43 / 19.91 | % heat->electric (thermoelectric skin) | sim (TE formula; ZT 0.5/1.0/1.5 ASSUMED from public typical range) |
| sim_q379_breakeven_chip_rack_ | #379, HHEATCOOL1, | 10110.0 / 841.0 / 102.0 | W heat load needed before recovery pays its own overhead | sim (ASSUMED fixed overhead 50/20/5 W; TE eta above) |
| sim_q379_breakeven_engine_exhaust_ | #379, HHEATCOOL1, | 928.0 / 161.0 / 25.0 | W heat load needed before recovery pays its own overhead | sim (ASSUMED fixed overhead 50/20/5 W; TE eta above) |
| sim_q379_path_all_light_path_ | #379, HHEATCOOL1, | 2.38 / 2.62 / 2.86 | % heat->electric at the path outlet | sim (chip-rack mid 70 C + ASSUMED outlet rise; ZT 1.0) |
| sim_q379_path_full_pipe_top_vented_stacking_ | #379, HHEATCOOL1, | 2.62 / 3.09 / 3.76 | % heat->electric at the path outlet | sim (chip-rack mid 70 C + ASSUMED outlet rise; ZT 1.0) |
| sim_q379_path_jumping_for_traffic_ | #379, HHEATCOOL1, | 2.38 / 2.52 / 2.67 | % heat->electric at the path outlet | sim (chip-rack mid 70 C + ASSUMED outlet rise; ZT 1.0) |
| sim_q379_rescore_threshold_ | #379, HHEATCOOL1, Q20 | 0.37 / 2.329 / 19.905 | % max energy-gap an under-the-best item can close (chip rack worst/mid, exhaust site best) | derived |
| sim_q380_cube_rooms_pointer_ | #380, | None / None / None | see registered run | pointer |
| sim_q381_altermag_pointer_ | #381, HMAGGATE1 | None / None / None | see registered run | pointer |
| bench Q57 wikitext (q57_ppl.py) | HCUDAHYB1, HCUDAGAP1, Q56, Q57, | see RESULTS §2a | perplexity | BENCH |
| bench Q57 GSM8K (q57_gsm.py, q57_train_gsm.py) | HCUDAHYB1, HCUDAGAP1, Q56, Q57 | see RESULTS §2b | accuracy | BENCH |
| mats_ion_screen_ | #379, card | 99 mats, classes {"MAGNETIC": 2, "OPTICAL_THERMAL_FILM": 8, "UNKNOWN_NEEDS_BENCH": 23, "LOW_T_PROTON_HOST": 26, "NAMED_ONLY": 18, "ELECTRONIC_CONDUCTOR": 18, "HIGH_T_OXIDE_HOST": 3, "ION_DEVICE_ALREADY": 1} | class flag | keyword class |
| heat_all_rows_ | #379 on rows #1–#381, | lanes {"recovery pays (sim mid)": 41, "recovery pays only in best case": 161, "gates as modes only (no recovery lane)": 134, "recovery does not pay; heat-triggered capsule/gate modes only": 15, "private": 30} | lane | sim |

## Registered sims pulled in and re-run
797 registered: {"ok": 723, "ok_script_rerun": 70, "bench_reused (baselines reproduced in Q57 bench)": 4}. Library verdict prefixes: {"PASS": 260, "FAIL": 38, "PART": 36, "PICK": 32, "SEAL": 20, "All ": 17, "IMPR": 13, "MIXE": 8}. Sandboxed script outputs: 22 identical to the originals; 3 differ only by later text/keys (no shared number changed). Details: step4/REGISTRY-RERUN-.json.

## Gaps found and added
- Q55 sticks: size/power/link sims added (height still needs_sim: tower height is not modelled).
- Q-HEAT-SPLIT: both heat types, breakeven, paths and the re-score rule added; per-item energy-per-work figures are still needs_sim (sealed option 9).
- Q57: hybrid and gap BENCH added.
- Q1–Q54: covered by the re-run registered sims and the combine. Their bench/lab leftovers stay open as needs-bench (none closed silently).
