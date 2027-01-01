#!/usr/bin/env python3
# PRIVATE - TRADE SECRET. Builds PRIVATE-OVERHAUL-REPORT.md from results JSON only (no new numbers).
import json, hashlib
J = "results/private_all_against_all_overhaul.json"
raw = open(J).read; R = json.loads(raw)
H = hashlib.sha256(raw.encode).hexdigest
def f(x): return format(float(x), ".6g")
A = R["A_syldrun_v4_plus"]; A1 = A["A1_egg_pod_shaft_and_inner_helix"]; A2 = A["A2_egg_chamber_shield_noise_gravity"]
A3 = A["A3_runtime_defenses"]; A4 = A["A4_operations"]; A5 = A["A5_v4_plus_copula"]; A6 = A["A6_cross_public"]
B = R["B_vaulted_056"]; C = R["C_energy_only"]; D = R["D_matrix"]
L = []
w = L.append
w("# PRIVATE - TRADE SECRET - DO NOT SHARE")
w("")
w("TRADE SECRET LEGEND: Confidential and proprietary to the project (sole inventor). Keep inside repo-path/legal/trade-secrets-private only. Never into any packet, public folder, safe summary, post or message. No claim text. Not legal advice. Nothing filed, signed, paid, sent or posted.")
w("")
w("# ref-item-147 Private and Sealed All-Against-All Overhaul Combine - Dec 11, 2026")
w("")
w("Written Fri Dec 11, 2026, afternoon PT (America/Los_Angeles). Simulation and math only: no vault spec, backup or public file was edited. The master words file was not opened.")
w("")
w("Tags: [PUBLISHED] figure as printed by a named source; [DERIVED] arithmetic or closed-form physics on stated inputs; [MODELED] output of this script or a prior private/public run; [ASSUMED] an input picked for a sweep. Every V4-plus figure is a paper model pointer, never a measured catch rate. Syldrun has never been red-teamed and nothing here has been bench-tested. Numbers are shown to 6 significant figures; the JSON holds every full value.")
w("")
w("Code: sims/private_all_against_all_overhaul.py (model, seeds 41 / 4141 / 42 / 7 / 56, fixed chaos seeds, Gauss-Hermite 120-node copula, no clock reads) and sims/build_report.py (this file, reads the JSON only). Results: results/private_all_against_all_overhaul.json, SHA-256 " + H + " [MODELED]; two independent runs gave byte-identical JSON (see VERIFY.txt).")
w("")
w("Baselines read only: SYLDRUN-V4-CEILING-DEC11 (SUMMARY.md, V1_V2_V3_V4_RESIDUAL_MISS.csv, V4-PLUS-ADDENDUM-NOTES-DEC11.md), VAULTED-056 (RUNS-DEC11.md), PRIVATE-DEEP-DEC10, PRIVATE-MAX-DEC10, PORTFOLIO-PRIVATE-GAP-AUDIT-DEC11, nuclear-private pointers (counts and rules only), and public PUBLIC-CEILING-AND-BENCHMARKS-DEC11, CEILING-UPGRADE-PASS-DEC11, VISION-062-FULL-PUBLIC-COMBINE-DEC11. V4 baseline values were re-read from the V4 CSV at run time; all 15 mid values match SUMMARY.md: " + str(all(all(v) for v in R["_baseline_check"]["values_found_in_v4_json"].values)) + ".")
w("")
w("## 1. Old V4 -> new V4-plus residual miss [MODELED]")
w("")
w("Method: the whole V4 stack (L1-L10 incl. the L9 K5 stage factor) is one correlated block whose miss equals the stored V4 value; six new layers join it under the same Gaussian equicorrelation copula and the same convention as V4 (layer catch = weight x detect). New-layer weights [ASSUMED]:")
w("")
w("| New layer | K1 | K2 | K3 | K4 | K5 |")
w("|---|---|---|---|---|---|")
for k, v in A5["weights_ASSUMED"].items:
    w("| " + k + " | " + " | ".join(f(x) for x in v) + " |")
w("")
for d, lab in [("0.5", "mid detect 0.5 (V4 mid block)"), ("0.3", "low detect 0.3 (V4 low block)"), ("0.7", "high detect 0.7 (V4 high block)")]:
    w("### " + lab)
    w("")
    w("| rho | K1 V4 -> V4+ | K2 V4 -> V4+ | K3 V4 -> V4+ | K4 V4 -> V4+ | K5 V4 -> V4+ | All-5 sum V4 -> V4+ (gain) |")
    w("|---|---|---|---|---|---|---|")
    for rho in ["0.02", "0.05", "0.1"]:
        t = A5["new_layer_detect_" + d]["rho_" + rho]
        cells = [f(t[k]["v4"]) + " -> " + f(t[k]["v4_plus"]) + " (" + f(t[k]["gain_x"]) + "x)" for k in ["K1", "K2", "K3", "K4", "K5"]]
        w("| " + rho + " | " + " | ".join(cells) + " | " + f(t["all5_sum_v4"]) + " -> " + f(t["all5_sum_v4_plus"]) + " (" + f(t["all5_gain_x"]) + "x) |")
    w("")
st = A5["stress_rho0p30_v4_block_at_rho0p05_value"]
w("Stress, every layer joined at rho 0.30 (V4 block at its rho 0.05 mid value): " + "; ".join(k + " " + f(v) for k, v in st.items) + " [MODELED].")
w("")
ko = A5["knockout_all5_sum_rho0p05_mid"]
full = A5["new_layer_detect_0.5"]["rho_0.05"]["all5_sum_v4_plus"]
w("Knock-out (drop one new layer, all-5 sum at rho 0.05 mid; full V4-plus " + f(full) + "): " + "; ".join(k + " " + f(v) + " (+" + f(v - full) + ")" for k, v in sorted(ko.items, key=lambda z: -z[1])) + " [MODELED]. Largest loss = most load-bearing new layer.")
w("")
w("Reading: K2 split-step dwell moves for the first time (V4 never touched it): the multi-parameter observer/logs, adaptive N-up/M-down checks and short rotations are the only layers aimed at slow allowed-looking steps. K4 side channel gets the biggest jump because four new layers act on it physically. K5 gains least: only site and people layers touch the non-gap ambush share.")
w("")
w("## 2. Each Dec 11 addition, quantified")
w("")
w("### 2.1 Da Vinci double-helix egg-pod shaft and inner non-crossing paths")
s1 = A1["seam_length_m"]
w("- Moving seam per room: sliding 3 m cube " + f(s1["sliding_cube_ASSUMED_3m_room"]) + " m [DERIVED, ASSUMED room] vs one 1 m circular dock port " + f(s1["egg_single_circular_port"]) + " m; ratio " + f(s1["ratio_DERIVED"]) + "x = " + f(s1["leak_advantage_same_seal_quality_dB_DERIVED"]) + " dB less leakage at equal seal quality [DERIVED].")
for fr, row in A1["single_slot_SE_dB_MODELED_rule_20log_lambda_over_2L"].items:
    w("- Single-gap shielding at " + fr.replace("_Hz", " Hz") + " [MODELED, 20 log(lambda/2L)]: " + "; ".join(k + " " + f(v) + " dB" for k, v in row.items) + ". A gap at or above half a wavelength shields nothing (0 dB).")
cm = A1["contact_model_MODELED"]["sliding_cube_3x3x3_one_hole_24_moves_per_day_365_days"]
w("- Who-meets-whom over 365 days, 24 moves a day [MODELED, seed 41]: sliding 3x3x3 cube puts " + str(cm["distinct_pod_pairs_ever_adjacent"]) + " of " + str(cm["of_possible_pairs"]) + " pod pairs next to each other with " + str(cm["moving_seam_contact_events"]) + " moving-seam contacts; double helix: 0 pairs, 0 crossings (by construction).")
e = A1["dock_guess_entropy_bits_DERIVED"]
w("- Dock-guess entropy [DERIVED]: chaos-keyed dwell " + ", ".join(k.replace("_pods", " pods ") + f(v["chaos_keyed_dwell_uniform_over_pods"]) + " bits" for k, v in e.items) + "; full keyed permutation per cycle " + ", ".join(k.replace("_pods", " pods ") + f(v["chaos_keyed_full_permutation_per_cycle"]) + " bits" for k, v in e.items) + "; fixed order 0 bits.")
w("- Inside the hardware, in-path vs out-path trace coupling proxy 1/(1+(D/H)^2) [MODELED]: " + "; ".join(k.replace("D_over_H_", "D/H ") + " " + f(v) + " dB" for k, v in A1["inout_trace_crosstalk_dB_MODELED_proxy_1_over_1_plus_DH2"].items) + ". Shared run (D/H 1) to separated helix lanes (D/H 10): " + f(A1["inout_isolation_gain_shared_run_DH1_to_helix_lanes_DH10_dB_DERIVED"]) + " dB better isolation [DERIVED].")
w("")
w("### 2.2 Sealed egg chambers, layered shields, chaos-keyed noise, gravity")
for fr, row in A2["material_absorption_MODELED"].items:
    w("- Absorption at " + fr.replace("_Hz", " Hz") + " [MODELED; copper sigma 5.96e7 S/m PUBLISHED, mu-metal and steel ASSUMED]: mu-metal 1 mm " + f(row["mu_metal_absorption_dB"]) + " dB, copper 3 mm " + f(row["copper_absorption_dB"]) + " dB, steel 10 mm " + f(row["steel_absorption_dB"]) + " dB, sum " + f(row["sum_absorption_dB"]) + " dB.")
for k, v in A2["low_freq_magnetic_sphere_MODELED"].items:
    w("- Low-frequency magnetic, sphere " + k.replace("room_radius_", "radius ") + " [MODELED]: mu-metal S " + f(v["mu_metal_shell_S"]) + ", steel S " + f(v["steel_shell_S"]) + ", two shells " + f(v["two_shell_S"]) + " = " + f(v["two_shell_dB"]) + " dB.")
w("- Concrete 300 mm mass-law transmission loss [MODELED]: " + "; ".join(k.replace("_Hz", " Hz") + " " + f(v) + " dB" for k, v in A2["concrete_300mm_mass_law_TL_dB_MODELED"].items) + ".")
w("- Floating mounts [MODELED]: " + "; ".join(k + " " + f(v["dB"]) + " dB" for k, v in A2["floating_mount_transmissibility_MODELED"].items) + ".")
rm = A2["room_modes_below_200Hz_MODELED"]
w("- Room modes below 200 Hz, 3 m cube [MODELED]: " + str(rm["cube_3m_modes"]) + " modes on " + str(rm["cube_distinct_frequencies"]) + " distinct frequencies (mean degeneracy " + f(rm["cube_mean_degeneracy"]) + "). A perfect sphere is worse (2l+1-fold degeneracy plus centre focusing); an asymmetric egg/ovoid breaks degeneracy. Mode count is set by volume (Weyl), not shape.")
w("- Noise injection, time an outside sensor needs to reach the same detection [DERIVED]: " + "; ".join(k.replace("inject_", "+").replace("_over_floor", " over floor") + ": matched filter x" + f(v["matched_filter_time_multiplier_DERIVED"]) + ", energy detector x" + f(v["energy_detector_time_multiplier_DERIVED"]) for k, v in A2["noise_injection_MODELED"].items) + ".")
g = A2["gravity_MODELED"]
w("- Gravity, 2000 kg pod [ASSUMED] moving 30 m -> 50 m below a gravimeter [DERIVED, G CODATA 2018 PUBLISHED]: uncountered " + f(g["uncountered_delta_g_m_s2"]) + " m/s2; counterbalanced helix (one pod down while one comes up) peak " + f(g["counterbalanced_helix_peak_delta_g_m_s2"]) + " m/s2 (" + f(g["counterbalance_gain_DERIVED"]) + "x lower), start vs end exactly " + f(g["counterbalanced_start_vs_end_delta_g"]) + ". Field threshold [ASSUMED] 1e-08, lab superconducting [ASSUMED] 1e-11 m/s2.")
w("")
w("### 2.3 Inside runtime defenses")
w("Check schedules vs an attacker who learns the last 2 gaps (same mean check rate) [MODELED, seed 4141]; overall evasion = share of chances the attacker fires and no check lands in the window:")
w("")
w("| Schedule | min gap / mean | evasion w 0.3 | evasion w 0.5 | evasion w 0.8 |")
w("|---|---|---|---|---|")
for k, v in A3["check_schedule_vs_learning_attacker_MODELED"].items:
    w("| " + k + " | " + f(v["w_0.3"]["min_gap_over_mean"]) + " | " + f(v["w_0.3"]["overall_evasion"]) + " | " + f(v["w_0.5"]["overall_evasion"]) + " | " + f(v["w_0.8"]["overall_evasion"]) + " |")
w("")
w("Staircase over a 5-attempt campaign, base catch 0.3 [ASSUMED] doubling per level [MODELED]: " + "; ".join(k.replace("_", " ") + " miss " + f(v) for k, v in A3["staircase_campaign_miss_MODELED_base_catch_0p3_ASSUMED"].items) + ". (N-up = anomalies before the check rate steps up; M-down = clean windows before it steps down.)")
w("")
lf = A3["lfi_dither_MODELED"]
w("Piezo micro-dither vs laser fault injection, 2 um target [ASSUMED], 0.01 stray-shot detection [ASSUMED] [MODELED]: " + "; ".join(k + " hit " + f(v["p_hit_per_shot"]) + ", wins before caught " + f(v["p_success_before_detection"]) for k, v in lf.items if k.startswith("spot1") or k.startswith("spot5")) + ".")
w("Dither peak acceleration [DERIVED]: " + "; ".join(k + " " + f(v["peak_accel_m_s2"]) + " m/s2 (" + f(v["in_g_DERIVED_g9p80665"]) + " g)" for k, v in A3["dither_peak_acceleration_DERIVED"].items) + ".")
w("")
rp = A3["reverse_prism_trigger_MODELED"]
w("Reverse-prism 9-into-1 tamper trigger, total false-alarm 1e-9 per sample, funnel throughput 0.81 [ASSUMED] [MODELED]: " + "; ".join(k.replace("snr_", "SNR ") + ": 9 detectors Pd " + f(v["nine_separate_detectors_pd_total_pfa_1e-9"]) + ", ideal funnel " + f(v["funnel_ideal_same_detector_pd"]) + ", etendue-matched funnel " + f(v["funnel_etendue_matched_9x_area_noise_x3_pd"]) for k, v in rp.items if k.startswith("snr")) + ". Channel power 18 vs 2 mW (9x) [ASSUMED 2 mW per channel].")
w("")
kx = A3["key_exposure_expected_usable_days_per_year_DERIVED"]
w("Keys: expected usable days of a stolen signing key per year [DERIVED]: " + "; ".join(k.replace("p_compromise_", "p ") + " -> " + ", ".join(r.replace("rotate_", "rotate ") + " " + f(x) for r, x in v.items) for k, v in kx.items) + ". Zeroize in 1e-6 to 1e-4 s vs 1e-3 s extraction [ASSUMED]: extraction chance after breach = 1 - tamper detect (" + ", ".join(k + " " + f(v) for k, v in A3["key_extraction_prob_after_breach_DERIVED"].items if k.startswith("tz1e-05")) + "). Measured boot: persistence 1 -> 0.01 [ASSUMED bypass] (100x).")
w("")
w("### 2.4 Operations and insider threat")
for k, v in A4["insider_collusion_prob_1yr_MODELED_assumed_r0p02_E10_corruptible0p1"].items:
    w("- " + k.replace("p_corrupt_", "p corrupt ") + " [ASSUMED]: 1-year collusion chance resident team of 12 " + f(v["resident"]) + ", 1-week rotation random repeats " + f(v["rotation_random_repeat"]) + ", zero-repeat " + f(v["rotation_zero_repeat"]) + " (resident / zero-repeat " + f(v["resident"] / v["rotation_zero_repeat"]) + "x) [MODELED, seed 7, 4000 trials].")
w("- Screening miss per threat [MODELED, detect probabilities ASSUMED]:")
for k, v in A4["screening_miss_MODELED_detect_probs_ASSUMED"].items:
    w("  - " + k + ": " + "; ".join(a + " " + f(b) for a, b in v.items))
w("")
w("### 2.5 Crossed with public breakthroughs")
for k, v in A6["power_rail_signature_attenuation_041_MODELED"].items:
    w("- 041 store as power-rail signature filter, BCAP3000 3000 F, ESR 0.29 mOhm DC / 0.24 mOhm 1 kHz [PUBLISHED Maxwell datasheet], line " + k.replace("Rs_", "").replace("ohm", " ohm") + " [ASSUMED]: " + "; ".join(a.replace("_Hz_dB", " Hz ") + f(b) + " dB" for a, b in v.items if a.endswith("Hz_dB")) + ".")
for k, v in A6["one_way_optical_gate_stack_DERIVED"].items:
    if isinstance(v, dict):
        w("- 063 + 044 gate stack " + k + ": reverse extinction " + f(v["reverse_extinction_dB"]) + " dB, forward loss " + f(v["forward_loss_dB"]) + " dB, forward kept " + f(v["forward_kept"]) + " [DERIVED from 55 dB tandem and 30 dB / 1.3 dB per stage PUBLISHED listings]; plus 063 dark trap 84.9485 dB at 5 bounces [MODELED public].")
for k, v in A6["dual_triad_verifier_availability_DERIVED_independent_units_ASSUMED"].items:
    w("- 062 3+3 dual triad on the Syldrun verifier, " + k.replace("unit_avail_", "unit availability ") + " [ASSUMED], shown as unavailability: single " + f(1 - v["single"]) + ", 2-of-3 triad " + f(1 - v["triad_2of3"]) + ", dual triad " + f(1 - v["dual_triad_3plus3"]) + " [DERIVED, independent units; common-mode failure not modeled].")
w("- 050 earth-shelter PUE best / mid / worst 1.04355 / 1.10043 / 1.23726 and 041 battery Joule heat 0.025447 to 0.144654 of battery alone [MODELED public] carry over as the site's thermal and power envelope; 048 shell carried as a coverage flag only (no new number).")
w("")
w("## 3. Vaulted 056 heat-spreading seed (private)")
lay = B["layout_peak_and_std_K_per_W_each_k1000_t1mm_R10mm_N21_MODELED"]
w("21 sources (Fibonacci count) x 1 W each [ASSUMED] on a 10 mm radius, 1 mm thick disk with a cooled rim, k 1000 W/m/K [PUBLISHED mid BA-K], exact disk Green's function, 0.25 mm source radius [ASSUMED]. Peak rise per source-watt (K) and spread (std):")
w("")
w("| Layout | peak K | std K |")
w("|---|---|---|")
for k in ["square_grid", "random_seed56", "logistic_chaos_positions", "vogel_golden_c0p85"]:
    w("| " + k + " | " + f(lay[k][0]) + " | " + f(lay[k][1]) + " |")
w("| golden-angle tuned, plain grid search 60 (c " + f(lay["vogel_golden_grid_search_60"]["c"]) + ") | " + f(lay["vogel_golden_grid_search_60"]["peak"]) + " | - |")
w("| golden-angle tuned, logistic-chaos search 60 + refine (c " + f(lay["vogel_golden_chaos_search_60_plus_refine"]["c"]) + ") | " + f(lay["vogel_golden_chaos_search_60_plus_refine"]["peak"]) + " | - |")
w("")
w("Golden tuned vs square grid: " + f(B["golden_tuned_vs_grid_peak_ratio_DERIVED"]) + "x lower peak [DERIVED]. Copper grid -> BAs 1300 golden tuned: " + f(B["combined_gain_copper_grid_to_BAs1300_golden_DERIVED"]) + "x lower peak [DERIVED] (material ratio 1300/401 x geometry).")
for k, v in B["material_x_geometry_peak_K_per_W_MODELED"].items:
    w("- " + k + ": grid " + f(v["grid"]) + " K, golden tuned " + f(v["golden_tuned"]) + " K")
w("- Double-helix counterflow coolant, wall-temperature spread as a share of the single-pass coolant rise [MODELED, equal film coefficients ASSUMED]: " + "; ".join(k.replace("imbalance_", "flow imbalance ") + " -> " + f(v["double_helix_counterflow_nonuniformity"]) for k, v in B["coolant_nonuniformity_fraction_of_total_rise_MODELED"].items) + " (single pass 1).")
for k, v in B["teg_vs_carnot_DERIVED"].items:
    w("- Converter " + k + ": Carnot " + f(v["carnot"]) + ", TEG " + f(v["teg"]) + " (prior BA-TEG " + f(v["prior_BA_TEG"]) + "), " + f(v["share_of_carnot"]) + " of Carnot [DERIVED].")
w("- 041 peak-shaving: the store lets the converter be sized to average heat, not peak (same rule that took public Vision supply rating 617.158 -> 271.972 mW [MODELED public]).")
w("")
w("## 4. Small-unit energy-only (generic sealed heat source; no nuclear, blast or element-change figures)")
for k, v in C["conversion_limits_DERIVED"].items:
    if k.startswith("Th"):
        w("- " + k.replace("Th_", "Hot side ") + " to 300 K: Carnot " + f(v["carnot"]) + "; TEG ZT 1 / 1.5 / 2: " + f(v["teg_ZT1"]) + " / " + f(v["teg_ZT1.5"]) + " / " + f(v["teg_ZT2"]) + " [DERIVED].")
w("- TPV record bar: 0.411 +/- 0.01 at 2400 C emitter, 2.39 W/cm2 [PUBLISHED LaPotin et al., Nature 2022 / arXiv 2108.09613].")
for k, v in C["optical_through_wall_049_MODELED"].items:
    if k.endswith("P100W") or k.endswith("P10W"):
        w("- 049 optical through-wall link (no wire penetration) " + k + ": electric in " + f(v["electric_in_W"]) + " W, converter " + f(v["converter_cm2"]) + " cm2 at 21 W/cm2 [PUBLISHED bar], converter heat " + f(v["converter_heat_W"]) + " W [DERIVED].")
for k, v in C["double_helix_hx_Cr1_DERIVED"].items:
    w("- Double-helix counterflow HX " + k + ": length x" + f(v["length_ratio"]) + ", effectiveness straight " + f(v["straight_counterflow_eff"]) + " -> helix counterflow " + f(v["helix_counterflow_eff"]) + " (parallel-flow cap " + f(v["helix_parallel_eff"]) + ") [DERIVED, same UA per length ASSUMED].")
w("- Golden-angle staged add-on placement (fins, units, ports added one at a time) [DERIVED]: worst gap / ideal gap " + "; ".join(k + " " + f(v["max_gap_over_ideal"]) for k, v in C["golden_angle_staged_placement_DERIVED"].items) + "; always exactly 2 or 3 gap sizes (three-gap theorem), so every build stage stays balanced.")
w("- Containment barriers all failing, beta-factor common cause [DERIVED, probabilities ASSUMED]: " + "; ".join(k + " " + f(v) for k, v in C["containment_barrier_all_fail_beta_factor_DERIVED_probs_ASSUMED"].items) + ".")
w("- " + C["suppressed_pairs"] + ".")
w("")
w("## 5. All-against-all matrix")
w("" + str(D["items"]) + " private/sealed items x " + str(D["mechanisms"]) + " mechanisms = " + str(D["items"] * D["mechanisms"]) + " pairs: quantified in this run " + str(D["counts"]["quantified"]) + ", applicable but not yet quantified " + str(D["counts"]["applicable_unquantified"]) + ", suppressed for safety " + str(D["counts"]["suppressed_safety"]) + " (capability pairs of ELEM-TRAP, ALCHEMY, NUC-43). Per-cell flags are in the JSON (D_matrix.cells).")
w("")
w("## 6. Honest physics and math limits")
w("- No gravity shield exists. Shell theorem: total site mass is always visible from outside; the counterbalanced helix only keeps redistribution flat, and still leaves a mid-transit peak.")
w("- Shields are seam-limited, not metal-limited: metal absorption runs to thousands of dB at 1 MHz and up, but any gap at or above half a wavelength gives 0 dB. Big rooms are hard to shield magnetically (S scales with t/R).")
w("- Noise injection only multiplies the outside listener's integration time; it never makes detection impossible, and a changing noise level is itself a signal (keep it always-on and constant outside).")
w("- A golden-ratio (Sturmian) schedule is fully learnable: evasion stays 1. A chaos schedule with a minimum gap gives a free window below that gap. Memoryless (Poisson-like) timing from a keyed generator is the floor; the logistic map in floating point is not a cryptographic generator, so the key generator should be a CSPRNG with chaos used only for shaping.")
w("- Reverse-prism funnels conserve etendue: funnelling 9 faces into one detector either costs detector area (noise) or light. They win on power and on bright tamper events, not on dim ones.")
w("- The 041 store cannot push a power-rail signature below its ESR divider floor at any frequency above about 1 Hz.")
w("- Spreading gain is capped by conductivity ratio times geometry; conversion is capped by Carnot (TEG at ZT 1.5 reaches " + f(B["teg_vs_carnot_DERIVED"]["Th500_ZT1.5"]["share_of_carnot"]) + " of Carnot at 500 K).")
w("- Optical gate extinction adds in dB only while leak paths are independent; scattering, back-reflection and housing leaks set a practical floor that this run does not model, so 145 to 235 dB stack figures are arithmetic, not achievable isolation.")
w("- A helix raises heat-exchanger effectiveness only through length; parallel flow can never pass 0.5 at equal capacity rates; pumping power is not modeled.")
w("- The copula treats V4 as one block; joint behaviour between specific old and new layers is approximated by the shared rho (stress row at 0.30 bounds it).")
w("")
w("## 7. Leftovers to watch (exact gaps)")
m5 = A5["new_layer_detect_0.5"]["rho_0.05"]
order = sorted(["K1", "K2", "K3", "K4", "K5"], key=lambda k: -m5[k]["v4_plus"])
w("1. K2 split-step dwell is still the weakest class after V4-plus (mid, rho 0.05): " + f(m5["K2"]["v4_plus"]) + ", vs next " + order[1] + " " + f(m5[order[1]]["v4_plus"]) + "; gap " + f(m5["K2"]["v4_plus"] - m5[order[1]]["v4_plus"]) + ".")
w("2. K5 gains least (" + f(m5["K5"]["gain_x"]) + "x): non-gap ambush share; only site and people layers touch it.")
cs = A3["check_schedule_vs_learning_attacker_MODELED"]
w("3. Chaos-keyed exponential timing " + f(cs["logistic_chaos_keyed_exponential"]["w_0.5"]["overall_evasion"]) + " vs Poisson " + f(cs["poisson"]["w_0.5"]["overall_evasion"]) + " evasion at w 0.5 (gap " + f(cs["logistic_chaos_keyed_exponential"]["w_0.5"]["overall_evasion"] - cs["poisson"]["w_0.5"]["overall_evasion"]) + "); uniform chaos " + f(cs["logistic_chaos_keyed"]["w_0.5"]["overall_evasion"]) + " because its min gap is " + f(cs["logistic_chaos_keyed"]["w_0.5"]["min_gap_over_mean"]) + " of the mean.")
sc = A3["staircase_campaign_miss_MODELED_base_catch_0p3_ASSUMED"]
w("4. Staircase: 1-up / 2-down miss " + f(sc["1_up_2_down"]) + " vs the 2-up / 1-down " + f(sc["2_up_1_down"]) + " vs fixed rate " + f(sc["fixed_rate"]) + "; step-up on the first anomaly and step down slowly is " + f(sc["2_up_1_down"] / sc["1_up_2_down"]) + "x better than 2-up / 1-down.")
w("5. Etendue-matched reverse-prism funnel at SNR 6: Pd " + f(rp["snr_6"]["funnel_etendue_matched_9x_area_noise_x3_pd"]) + " vs 9 separate detectors " + f(rp["snr_6"]["nine_separate_detectors_pd_total_pfa_1e-9"]) + "; at SNR 20: " + f(rp["snr_20"]["funnel_etendue_matched_9x_area_noise_x3_pd"]) + " vs " + f(rp["snr_20"]["nine_separate_detectors_pd_total_pfa_1e-9"]) + ". Hybrid idea: funnel for bright-event wake-up, separate faces for dim sensing.")
ins = A4["insider_collusion_prob_1yr_MODELED_assumed_r0p02_E10_corruptible0p1"]["p_corrupt_0.02"]
w("6. Zero-repeat vs random-repeat rotation at p 0.02: " + f(ins["rotation_zero_repeat"]) + " vs " + f(ins["rotation_random_repeat"]) + " (gap " + f(ins["rotation_zero_repeat"] - ins["rotation_random_repeat"]) + ", inside Monte Carlo noise at 4000 trials): with a 300-person pool repeats are rare, so zero-repeat matters only for small pools or cycle-backs.")
mg = A2["low_freq_magnetic_sphere_MODELED"]
w("7. Magnetic shield: 2 m room " + f(mg["room_radius_2m"]["two_shell_dB"]) + " dB vs 1 m pod " + f(mg["room_radius_1m"]["two_shell_dB"]) + " dB (gap " + f(mg["room_radius_1m"]["two_shell_dB"] - mg["room_radius_2m"]["two_shell_dB"]) + " dB); small inner pods or active field cancellation needed for deep magnetic quiet.")
w("8. Gravity: counterbalanced mid-transit peak " + f(g["counterbalanced_helix_peak_delta_g_m_s2"]) + " m/s2 is " + f(g["counterbalanced_helix_peak_delta_g_m_s2"] / 1e-11) + "x the assumed lab threshold 1e-11; slower transit, more pods in phase, or ballast moving opposite in the same shaft could close it.")
pr = A6["power_rail_signature_attenuation_041_MODELED"]["Rs_0.01ohm"]
w("9. 041 ESR floor at 10 mOhm line: " + f(pr["esr_floor_dB_1kHz_DERIVED"]) + " dB; reaching more needs an added series inductor/filter stage or a constant-power shunt load.")
ly = B["layout_peak_and_std_K_per_W_each_k1000_t1mm_R10mm_N21_MODELED"]
w("10. 056 golden optimum sits at c " + f(ly["vogel_golden_chaos_search_60_plus_refine"]["c"]) + " near the cooled rim (search edge 0.98): chaos search " + f(ly["vogel_golden_chaos_search_60_plus_refine"]["peak"]) + " vs grid search " + f(ly["vogel_golden_grid_search_60"]["peak"]) + " (gap " + f(ly["vogel_golden_grid_search_60"]["peak"] - ly["vogel_golden_chaos_search_60_plus_refine"]["peak"]) + " K/W); the real rim clearance and bond line will set the true optimum.")
w("11. Counterflow imbalance: 0.05 flow mismatch leaves " + f(B["coolant_nonuniformity_fraction_of_total_rise_MODELED"]["imbalance_0.05"]["double_helix_counterflow_nonuniformity"]) + " of the rise as spread; flow balancing (valves or matched helix lengths) is the lever.")
w("12. Screening: memory card is the weakest threat class even with the full stack (rho 0.05): miss " + f(A4["screening_miss_MODELED_detect_probs_ASSUMED"]["rho0.05|mmwave+thz_backscatter+magnetometer+dielectric+gown_weight_uv"]["memory_card"]) + "; an outbound data-media check (exit X-ray or weight delta) is the gap filler.")
dz = A3["dither_peak_acceleration_DERIVED"]["f1000_amp25um"]
w("13. Dither at 1 kHz, 25 um: " + f(dz["peak_accel_m_s2"]) + " m/s2 (" + f(dz["in_g_DERIVED_g9p80665"]) + " g) - needs bond-wire and solder fatigue checks; low-frequency large-amplitude or tilt-only dither may give the same LFI miss at far lower stress.")
w("14. 99 applicable-but-unquantified matrix pairs (e.g. 048 shell on egg chamber, 044 gate on L1-L10 data paths, size-band filters on 056 converter) are the next run's list.")
w("")
w("## 8. Not done")
w("- No red-team, bench or prototype measurement; all detect probabilities and weights are [ASSUMED].")
w("- No claim work (per the Dec 10 rule); no file outside this folder changed; nothing sent.")
open("PRIVATE-OVERHAUL-REPORT.md", "w").write("\n".join(L) + "\n")
print("lines", len(L))
