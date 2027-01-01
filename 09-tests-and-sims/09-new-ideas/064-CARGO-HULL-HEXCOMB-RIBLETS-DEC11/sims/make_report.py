#!/usr/bin/env python3
"""Builds 064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md from results/sim_064_cargo_hull.json. Deterministic."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
d = json.load(open(os.path.join(ROOT, "results", "sim_064_cargo_hull.json")))

def g(x):
    if isinstance(x, bool):
        return "yes" if x else "no"
    if x is None:
        return "-"
    if isinstance(x, float):
        return "%.6g" % x
    return str(x)

def pct(x):
    return "-" if x is None else "%.6g" % (100.0 * x)

L = []
A = L.append
A("# 064 Cargo Hull: Internal Hexcomb Sandwich, Sleek Slightly Rounded Bow, Rounded-Tip Micro-Riblets (public study)")
A("")
A("Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public-safe paper model only. Nothing was built, tank-tested, filed, sent or posted. No claim work and no claim text.")
A("")
A("Every number below is a paper model with picked inputs and needs tank, bench or structural testing. Tags: [PUBLISHED] outside source or standard formula, [DERIVED] closed-form physics, [MODELED] this sim, [ASSUMED] input picked here. Figures are shown to 6 significant digits; results/sim_064_cargo_hull.json holds the full double-precision values. Sim: sims/sim_064_cargo_hull.py. Re-run with sims/run_all.sh.")
A("")
A("the direction tested (Dec 11, 2026):")
A("1. The big win is the cargo one: scale the internal hexcomb core up to cargo hulls ().")
A("2. Add micro-riblets and go toward a sleek, sharp yet slightly rounded bow (, ).")
A("3. Do the new riblets for the other families too ().")
A("")
A("## 0. Ships and reference resistance")
A("")
A("Holtrop-Mennen 1982 statistical resistance [PUBLISHED method], ITTC-1957 friction line [PUBLISHED], Mumford wetted surface [PUBLISHED]. Service speeds [ASSUMED]. Lightship [ASSUMED].")
A("")
A("| Ship | L, m | B, m | T, m | Cb | Displacement, t | Wetted surface, m2 | TPC, t/cm | Service speed, kt | Reference entrance half-angle, deg | Lightship, t |")
A("|---|---|---|---|---|---|---|---|---|---|---|")
for s in d["ships"]:
    A("| " + s["name"] + " | " + " | ".join(g(s[k]) for k in ("L", "B", "T", "Cb", "disp_t", "S_m2", "TPC_t_per_cm", "Vs_kt", "iE_ref", "lightship_t")) + " |")
A("")
A("| Ship | V, kt | Fn | Re | Holtrop estimated entrance angle, deg | Rf, N | Ra, N | Rw, N | Rt, N | Skin-friction share of Rt | Wave share | Fuel, t/day |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in d["reference_resistance"]:
    A("| " + r["ship"] + " | " + " | ".join(g(r[k]) for k in ("V_kt", "Fn", "Re", "iE_estimated_deg", "Rf_N", "Ra_N", "Rw_N", "Rt_N", "skin_friction_share", "wave_share", "fuel_t_per_day")) + " |")
A("")
A("Fuel per day uses SFOC 0.170 kg/kWh and propulsive efficiency 0.70 [ASSUMED]. Reynolds numbers run from about 5.19e+08 to 2.59e+09 over the sweep [DERIVED], matching the 5e8 to 3e9 range in the task.")
A("")

# ---------------- Section 1 ----------------
S1 = d["section1_structure"]
I1 = S1["inputs"]
A("## 1. Internal hexcomb sandwich hull vs modern stiffened steel hull and thick unstiffened plate")
A("")
A("Stiffened baseline [ASSUMED typical cargo practice]: shell plate plus longitudinal stiffeners plus transverse web frames. Steel hexcomb core: foil " + g(I1["core_wall_mm"]) + " mm, cell " + g(I1["core_cell_mm"]) + " mm, relative density " + g(I1["rel_density_steel_hexcomb"]) + " [DERIVED]. Aluminium honeycomb relative density " + g(I1["rel_density_aluminium_honeycomb"]) + " [ASSUMED]. SPS-type elastomer core " + g(I1["pu_density"]) + " kg/m3 [ASSUMED]. Weld allowance " + g(I1["weld_allowance"]) + ", detail allowance " + g(I1["detail_allowance"]) + ", kept transverse-frame share " + g(I1["frame_share_kept"]) + ", sandwich share of shell, deck and inner-bottom area " + g(I1["sandwich_area_fraction"]) + " [ASSUMED].")
A("")
A("Comparison rule: the sandwich replaces the longitudinals and spans between transverse frames, so its bending stiffness D is compared with the stiffened panel stiffness in the longitudinal direction D_long. Axial (hull-girder) area counts faces, core steel and the kept share of transverse frames.")
A("")
A("| Ship | Plate mean, mm | Smeared steel, mm | Stiffened mass, kg/m2 | D_long, N m | D_trans, N m | Unstiffened plate, mm | Unstiffened mass, kg/m2 | Sandwich area, m2 | Hull structural steel, t |")
A("|---|---|---|---|---|---|---|---|---|---|")
for s in S1["ships"]:
    st = s["stiffened"]
    A("| " + s["ship"] + " | " + g(st["t_plate_mean_mm"]) + " | " + g(st["smeared_thickness_mm"]) + " | " + g(st["mass_total_kg_m2"]) + " | " + g(st["D_long_N_m"]) + " | " + g(st["D_trans_N_m"]) + " | " + g(s["unstiffened"]["t_mm"]) + " | " + g(s["unstiffened"]["mass_kg_m2"]) + " | " + g(s["A_sandwich_m2"]) + " | " + g(s["hull_structural_steel_t"]) + " |")
A("")
A("### 1.1 Steel hexcomb sweep (all faces and cores)")
A("")
A("| Ship | Face, mm | Core, mm | Mass, kg/m2 | D, N m | D / stiffened D_long | D / unstiffened plate | Axial steel incl. kept frames, mm | Axial / stiffened smeared | Mass / stiffened | Matches local bending | Matches axial area |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in S1["panel_rows"]:
    if r["core"] != "steel hexcomb":
        continue
    A("| " + r["ship"] + " | " + " | ".join(g(r[k]) for k in ("face_mm", "core_mm", "mass_kg_m2", "D_N_m", "D_over_stiffened_long", "D_over_unstiffened_plate", "axial_with_kept_frames_mm", "axial_over_stiffened_smeared", "mass_over_stiffened", "matches_local_bending", "matches_axial_area")) + " |")
A("")
A("### 1.2 Ship-level result by core type")
A("")
A("Net saving = stiffened mass - sandwich mass - kept frames - detail allowance, over the sandwich area. Hull-girder basis also adds back the axial steel shortfall (kept frames counted as axial material). Full-girder sensitivity restores the whole smeared axial steel and does not credit kept frames twice. Positive = saved; negative = heavier.")
A("")
A("| Ship | Core | Basis | Face, mm | Core, mm | Panel mass, kg/m2 | Panel net saving, kg/m2 | Net ship saving, local bending basis, t | Net ship saving, hull-girder basis, t | Full-girder sensitivity, t | Hull-girder basis, % of hull steel | Extra TEU at 14 t, hull-girder basis | Draft change at equal payload, cm |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for s in S1["ships"]:
    for kind, c in s["cases"].items:
        for lab in ("lightest_matching_local_bending", "lightest_matching_local_bending_and_axial_area"):
            v = c[lab]
            if v is None:
                A("| " + s["ship"] + " | " + kind + " | " + lab.replace("_", " ") + " | none in 4-8 mm / 60-120 mm sweep | - | - | - | - | - | - | - | - | - |")
                continue
            A("| " + s["ship"] + " | " + kind + " | " + lab.replace("_", " ") + " | " + g(v["panel"]["face_mm"]) + " | " + g(v["panel"]["core_mm"]) + " | " + g(v["panel"]["mass_kg_m2"]) + " | " + g(v["panel_net_saving_kg_m2"]) + " | " + g(v["net_saved_local_bending_basis_t"]) + " | " + g(v["net_saved_hull_girder_basis_t"]) + " | " + g(v["net_saved_full_girder_sensitivity_t"]) + " | " + g(v["net_saved_hull_girder_basis_pct_of_hull_steel"]) + " | " + g(v["extra_TEU_hull_girder_basis"]) + " | " + g(v["draft_change_equal_payload_hull_girder_basis_cm"]) + " |")
A("")
A("### 1.3 Against the thick unstiffened plate (prior-study style baseline)")
A("")
A("| Ship | Face, mm | Core, mm | Sandwich mass, kg/m2 | Unstiffened mass, kg/m2 | D ratio | Mass saved, kg/m2 | Mass saved, % | Saved over sandwich area, t | Stiffened hull mass, kg/m2 |")
A("|---|---|---|---|---|---|---|---|---|---|")
for s in S1["ships"]:
    u = s["vs_thick_unstiffened"]
    A("| " + s["ship"] + " | " + " | ".join(g(u[k]) for k in ("face_mm", "core_mm", "sandwich_mass_kg_m2", "unstiffened_mass_kg_m2", "D_ratio", "mass_saved_kg_m2", "mass_saved_pct", "mass_saved_over_sandwich_area_t", "stiffened_mass_kg_m2")) + " |")
A("")
A("### 1.4 Buckling and local limits, steel hexcomb")
A("")
A("| Ship | Face, mm | Core, mm | Face wrinkling stress, Pa | Intracell buckling stress, elastic, Pa | Panel buckling with core shear, elastic, Pa | Stiffened plate buckling between longitudinals, Pa |")
A("|---|---|---|---|---|---|---|")
for r in S1["panel_rows"]:
    if r["core"] != "steel hexcomb" or r["face_mm"] not in (4.0, 8.0) or r["core_mm"] not in (60.0, 120.0):
        continue
    stp = [x for x in S1["ships"] if x["ship"] == r["ship"]][0]["stiffened"]["plate_buckling_elastic_Pa"]
    A("| " + r["ship"] + " | " + g(r["face_mm"]) + " | " + g(r["core_mm"]) + " | " + g(r["face_wrinkling_stress_Pa"]) + " | " + g(r["intracell_buckling_stress_Pa"]) + " | " + g(r["panel_buckling_stress_with_shear_Pa"]) + " | " + g(stp) + " |")
A("")
for s in S1["ships"]:
    A("- " + s["ship"] + ": steel hexcomb core depth needed at 8 mm faces to match stiffened D_long: " + g(s["steel_hexcomb_core_needed_at_8mm_faces_mm"]) + " mm [DERIVED]. Closest sweep member: " + g(s["closest_steel_hexcomb_in_sweep"]["face_mm"]) + " mm faces, " + g(s["closest_steel_hexcomb_in_sweep"]["core_mm"]) + " mm core, D / D_long " + g(s["closest_steel_hexcomb_in_sweep"]["D_over_stiffened_long"]) + " [MODELED].")
A("")
A("Honest reading [MODELED]:")
A("- Against the thick unstiffened plate the sandwich saves a large share of panel mass, as in the prior 064 run. Real cargo hulls are not built as thick unstiffened plate; they are stiffened, and the stiffeners already give the panel its bending stiffness at low mass.")
A("- Against the modern stiffened hull, the steel hexcomb saves panel mass on the 100 m feeder only on the local-bending basis, and that saving disappears once the axial steel removed with the longitudinals is restored. On the 200 m and 300 m ships the steel hexcomb within 4-8 mm faces and 60-120 mm core is heavier or does not reach the stiffened stiffness.")
A("- The SPS-type elastomer core is heavier than the stiffened panel on every ship in this model because the core itself weighs about 1100 kg/m3. Its value in practice is fatigue, impact and repair of decks, not hull weight.")
A("- The aluminium honeycomb core gives the best panel mass, but aluminium faces or cores on a steel hull raise galvanic corrosion and joint issues, and the axial steel area is lower, so the hull-girder basis is still negative.")
A("- Where the hexcomb can still help on cargo ships: decks, hatch covers, accommodation decks, bulkheads and other parts governed by local bending rather than hull-girder area, plus noise and vibration damping. That is a smaller but real target and is a leftover to watch.")
A("")
A("Tradeoffs to carry:")
for i, t in enumerate(S1["tradeoffs"], 1):
    A(str(i) + ". " + t)
A("")

# ---------------- Section 2 ----------------
S2 = d["section2_bow"]
B2 = S2["inputs"]
A("## 2. Sleek, knife-sharp yet slightly rounded bow")
A("")
A("Calm-water wave resistance: Holtrop-Mennen with the entrance half-angle set to the swept value [PUBLISHED method, angle used as input]. Michell thin-ship integral on a parabolic wedge waterplane is shown as a cross-check [PUBLISHED method]; it overpredicts for full hulls and shows interference humps, so it is not used for the absolute level. Added resistance in head seas: ITTC STAWAVE-1 [PUBLISHED] scaled by sin(half-angle) / sin(reference half-angle) [ASSUMED bluntness factor], plus a stem-nose drag term [ASSUMED factors]. Peak period " + g(B2["Tp_s"]) + " s [ASSUMED]. Stem plate " + g(B2["stem_plate_t_m"]) + " m, span " + g(B2["stem_span_m"]) + " m [ASSUMED]. A bow whose entrance length exceeds half the ship length is lengthened to fit, which adds friction [ASSUMED rule].")
A("")
A("### 2.1 Calm-water resistance by bow half-angle")
A("")
A("| Ship | V, kt | Half-angle, deg | Reference angle | Fn | Rw Holtrop, N | Rt calm, N | Michell Rw cross-check, N | Added length, m | Forebody volume change vs reference, m3 | Same in TEU boxes |")
A("|---|---|---|---|---|---|---|---|---|---|---|")
for c in S2["calm"]:
    A("| " + c["ship"] + " | " + g(c["V_kt"]) + " | " + g(c["half_angle_deg"]) + " | " + g(c["is_reference_angle"]) + " | " + " | ".join(g(c[k]) for k in ("Fn", "Rw_N", "Rt_calm_N", "michell_Rw_N", "added_length_m", "forebody_volume_change_vs_reference_m3", "forebody_volume_change_in_TEU_boxes")) + " |")
A("")
A("### 2.2 Nose radius at each ship's reference angle: drag cost, stem stress, contact")
A("")
A("| Ship | V, kt | Hs, m | r_bow, m | Nose drag, N | Nose drag share of calm Rt, % | Rt in waves, N | Peak pressure, Pa | Stem edge stress, Pa | Edge stress / razor | Debris contact pressure, Pa | Contact / razor | Edge SF vs yield | Buckling SF |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in S2["radius_table"]:
    A("| " + r["ship"] + " | " + " | ".join(g(r[k]) for k in ("V_kt", "Hs_m", "r_bow_m", "R_nose_N", "nose_drag_share_of_calm_pct", "Rt_in_waves_N", "p_peak_Pa", "stem_edge_stress_Pa", "edge_stress_vs_razor", "debris_contact_pressure_Pa", "contact_vs_razor", "stem_edge_SF_vs_yield", "buckling_SF")) + " |")
A("")
A("### 2.3 Lowest resistance in waves among sleek, slightly rounded bows (half-angle <= 18 deg, r_bow 0.05 to 0.30 m), ignoring cargo volume")
A("")
A("| Ship | V, kt | Hs, m | Half-angle, deg | r_bow, m | Rt in waves, N | Reference Rt in waves, N | Change vs reference, % | Calm change, % | Added length, m | Forebody volume change, m3 | Edge stress drop vs razor, % | Contact pressure drop vs razor, % | Edge SF | Buckling SF |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in S2["sweet_spot"]:
    A("| " + r["ship"] + " | " + " | ".join(g(r[k]) for k in ("V_kt", "Hs_m", "half_angle_deg", "r_bow_m", "Rt_in_waves_N", "reference_Rt_in_waves_N", "change_vs_reference_pct", "calm_change_vs_reference_pct", "added_length_m", "forebody_volume_change_m3", "edge_stress_drop_vs_razor_pct", "contact_pressure_drop_vs_razor_pct", "stem_edge_SF_vs_yield", "buckling_SF")) + " |")
A("")
A("### 2.4 Volume-feasible choice (no added length, forebody volume loss <= 5% of displacement volume, half-angle no blunter than the reference angle)")
A("")
A("| Ship | V, kt | Hs, m | Found | Half-angle, deg | r_bow, m | Rt in waves, N | Reference Rt in waves, N | Change vs reference, % | Calm change, % | Forebody volume change, m3 | Same in TEU boxes |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in S2["volume_feasible_choice"]:
    A("| " + r["ship"] + " | " + g(r["V_kt"]) + " | " + g(r["Hs_m"]) + " | " + g(r["found"]) + " | " + " | ".join(g(r.get(k)) for k in ("half_angle_deg", "r_bow_m", "Rt_in_waves_N", "reference_Rt_in_waves_N", "change_vs_reference_pct", "calm_change_vs_reference_pct", "forebody_volume_change_m3", "forebody_volume_change_in_TEU_boxes")) + " |")
A("")
rt = S2["radius_table"]
def rget(ship, vk, hs, rr):
    return [x for x in rt if x["ship"] == ship and x["V_kt"] == vk and x["Hs_m"] == hs and x["r_bow_m"] == rr][0]
a1 = rget("100 m coastal feeder", 16.0, 2.0, 0.05)
a2 = rget("100 m coastal feeder", 16.0, 2.0, 0.15)
a3 = rget("100 m coastal feeder", 16.0, 2.0, 0.30)
a0 = rget("100 m coastal feeder", 16.0, 2.0, 0.005)
a6 = rget("100 m coastal feeder", 16.0, 2.0, 0.60)
A("Reading [MODELED]:")
A("- Sharpness in plan (small half-angle) lowers wave resistance and added resistance in head seas, but a very fine bow loses forebody volume or needs a longer hull. The 8 deg bow needs " + g([c for c in S2['calm'] if c['ship']=='200 m Panamax-class cargo ship' and c['half_angle_deg']==8.0][0]['added_length_m']) + " m extra length on the 200 m ship and loses " + g(-[c for c in S2['calm'] if c['ship']=='200 m Panamax-class cargo ship' and c['half_angle_deg']==8.0][0]['forebody_volume_change_vs_reference_m3']) + " m3 of forebody volume [MODELED].")
A("- Slight rounding of the stem nose: on the 100 m feeder at 16 kt, Hs 2 m, the stem edge stress relative to the razor nose (0.005 m) is " + g(a1["edge_stress_vs_razor"]) + " at r 0.05 m, " + g(a2["edge_stress_vs_razor"]) + " at r 0.15 m and " + g(a3["edge_stress_vs_razor"]) + " at r 0.30 m; debris contact pressure ratio " + g(a1["contact_vs_razor"]) + ", " + g(a2["contact_vs_razor"]) + ", " + g(a3["contact_vs_razor"]) + ". The gain from rounding is largest between 0.005 m and 0.05 m and flattens after about 0.15 to 0.30 m, while nose drag keeps rising with radius (share of calm Rt " + g(a1["nose_drag_share_of_calm_pct"]) + "%, " + g(a2["nose_drag_share_of_calm_pct"]) + "%, " + g(a3["nose_drag_share_of_calm_pct"]) + "%, and " + g(a6["nose_drag_share_of_calm_pct"]) + "% at 0.60 m).")
A("- Sweet spot for rounding: r_bow about 0.05 to 0.15 m removes most of the razor-edge stress and contact damage while adding little nose drag. The razor nose has the lowest drag but the highest edge stress (razor edge stress " + g(a0["stem_edge_stress_Pa"]) + " Pa vs " + g(a1["stem_edge_stress_Pa"]) + " Pa at 0.05 m).")
A("- Stem plate buckling safety factors stay high in this model (lowest in table " + g(min(x["buckling_SF"] for x in rt)) + "), so the stem limit here is local edge stress and contact damage, not plate buckling. The slamming pressure model is a stagnation estimate and does not include flare slamming or whipping.")
A("- Contact pressures from the elastic Hertz estimate exceed steel yield, so they are a comparative index of damage risk, not a true elastic stress.")
A("- For the 300 m container ship the reference angle is already 12 deg, so making it finer mainly costs length; the gain there comes from rounding the nose less than the assumed 0.60 m reference and from head-sea behaviour.")
A("")

# ---------------- Section 3 ----------------
S3 = d["section3_riblets"]
A("## 3. Streamwise micro-riblets with sharp-yet-slightly-rounded tips")
A("")
A("Spacing s+ = 15 at the wall [PUBLISHED optimum near 15 to 17]. Peak sharp-riblet skin-friction reduction " + g(S3["inputs"]["peak_sharp_reduction"]) + " [PUBLISHED upper end, about 8%]. Tip rounding: effective protrusion height falls by about the tip radius, retention = 1 - (r_tip/s) / (h/s), h/s = " + g(S3["inputs"]["height_over_spacing"]) + " [MODELED scaling after Bechert and Garcia-Mayoral protrusion-height ideas; the sources were not opened in this run].")
A("")
A("| Hull | V, kt | Re | u_tau, m/s | s at s+ 10, um | s at s+ 15, um | s at s+ 20, um | r_tip/s | r_tip, um | Retention | Skin-friction reduction | Skin-friction share of Rt | Total resistance reduction | 100 um biofilm / riblet height | Tip bending stress / razor |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in S3["rows"]:
    A("| " + r["hull"] + " | " + g(r["V_kt"]) + " | " + g(r["Re"]) + " | " + g(r["u_tau_m_s"]) + " | " + g(r["spacing_s10_um"]) + " | " + g(r["spacing_s15_um"]) + " | " + g(r["spacing_s20_um"]) + " | " + g(r["r_tip_over_s"]) + " | " + g(r["r_tip_um"]) + " | " + g(r["retention"]) + " | " + g(r["skin_friction_reduction"]) + " | " + g(r.get("skin_friction_share_of_total")) + " | " + g(r["total_resistance_reduction"]) + " | " + g(r["biofilm_100um_over_height"]) + " | " + g(r["tip_bending_stress_ratio_vs_razor"]) + " |")
A("")
A("Reading [MODELED]:")
A("- Optimum spacing is tens of micrometres on cargo hulls, smaller at higher speed. Rounded tips keep most of the benefit at small rounding: retention 0.96 at r_tip/s 0.02 and 0.90 at 0.05, falling to 0.60 at 0.20.")
A("- Total ship resistance reduction is the skin-friction reduction times the skin-friction share of total resistance, so it is smaller on ships and speeds where wave resistance is large.")
A("- Durability: tip bending stress ratio versus a razor tip (taken as r_tip/s 0.005) falls as the tip is rounded [MODELED section-modulus estimate]. Rounded tips also resist chipping and handling damage.")
A("- Biofouling reality: a 100 um biofilm is thicker than the riblet height on most cargo cases above, so fouling buries the riblets unless they are made in a foul-release silicone or fluoropolymer film and groomed on a schedule. Hull roughness of 150 um (ITTC standard) is already larger than the riblet height, so riblets only help on a smooth, clean, newly coated hull.")
A("")

# ---------------- Section 4 ----------------
S4 = d["section4_combined"]
A("## 4. Combined cargo-hull stack")
A("")
A("Stack: sleek slightly rounded bow (volume-feasible choice at service speed) + rounded-tip micro-riblet foul-release film (r_tip/s 0.05) + retractable waterline collar (stowed penalty " + g(S4["inputs"]["stowed_collar_penalty"]) + " of total resistance [ASSUMED]) + MHD/piezo fouling sensor (saving " + g(S4["inputs"]["fouling_sensor_saving"]) + " [ASSUMED], from earlier cleaning) + internal hexcomb only where it saves mass. " + g(S4["inputs"]["days_per_year"]) + " steaming days per year, fuel " + g(S4["inputs"]["fuel_price_usd_per_t"]) + " USD/t [ASSUMED], CO2 factor " + g(S4["inputs"]["co2_factor"]) + " [PUBLISHED].")
A("")
A("| Ship | Service, kt | Reference fuel, t/yr | Bow angle, deg | Bow r, m | Bow saving, Hs 2 m head sea | Bow saving, calm | Riblet s15, um | Riblet total reduction | Stowed collar penalty | Sensor saving | Combined resistance saving | Fuel saved, t/yr | Fuel cost saved, USD/yr | CO2 cut, t/yr |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in S4["rows"]:
    A("| " + r["ship"] + " | " + " | ".join(g(r[k]) for k in ("service_speed_kt", "fuel_t_per_year_reference", "bow_half_angle_deg", "bow_r_m", "bow_saving_in_Hs2_head_sea", "bow_saving_calm", "riblet_spacing_s15_um", "riblet_total_resistance_reduction", "stowed_collar_penalty_assumed", "fouling_sensor_saving_assumed", "combined_resistance_saving", "fuel_saved_t_per_year", "fuel_cost_saved_usd_per_year", "co2_cut_t_per_year")) + " |")
A("")
A("| Ship | Structure panel | Panel net saving, kg/m2 | Net ship saving, hull-girder basis, t | Extra payload, t | Extra TEU | Extra cargo revenue, USD/yr | Bow forebody volume change, m3 |")
A("|---|---|---|---|---|---|---|---|")
for r in S4["rows"]:
    p = r["structure_panel"]
    A("| " + r["ship"] + " | " + (g(p["face_mm"]) + " mm faces, " + g(p["core_mm"]) + " mm core" if p else "-") + " | " + g(r["structure_panel_net_saving_kg_m2"]) + " | " + g(r["structure_net_saved_hull_girder_basis_t"]) + " | " + g(r["extra_payload_t"]) + " | " + g(r["extra_TEU_at_14t"]) + " | " + g(r["extra_cargo_revenue_usd_per_year"]) + " | " + g(r["bow_forebody_volume_change_m3"]) + " |")
A("")
A("The combined saving uses the head-sea (Hs 2 m) bow saving; in calm water the bow saving is smaller, so the calm-water combined saving is lower. Fuel saving is proportional to resistance saving at constant speed [ASSUMED].")
A("")
A("Retractable waterline collar, scaled geometrically from the prior 10 m craft run [MODELED scaling, hypothesis only]:")
A("")
A("| Ship | Area ratio vs 10 m craft | Roll energy per cycle, J | Heave energy per cycle, J |")
A("|---|---|---|---|")
for r in S4["collar_scaled"]["rows"]:
    A("| " + r["ship"] + " | " + g(r["area_ratio_vs_10m_craft"]) + " | " + g(r["roll_energy_per_cycle_scaled_J"]) + " | " + g(r["heave_energy_per_cycle_scaled_J"]) + " |")
A("")
m = S4["mhd_sensor_prior"]
A("MHD fouling sensor carried from the prior run: " + g(m["B_T"]) + " T, open-circuit " + g(m["V_oc_V"]) + " V at " + g(m["jet_m_s"]) + " m/s, light biofilm " + g(m["light_biofilm_loaded_change_dB"]) + " dB, scaled " + g(m["scaled_loaded_change_dB"]) + " dB on the loaded reading [MODELED, prior run]. On a cargo ship the same electrode pair can be placed in a hull-flush sampling channel or sea chest to track slime growth on the riblet film.")
A("")
A("### 4.1 Build chain")
A("")
A("| Stage | What is built | Equipment | Main modeled gain | Limit |")
A("|---|---|---|---|---|")
A("| C0 today, retrofit | Foul-release film with rounded-tip micro-riblets (r_tip/s 0.02 to 0.05) on a clean hull; hull-flush MHD/piezo fouling sensor | Dry-dock coating, adhesive film, standard sensors | Riblet total resistance cut of a few percent, sensor times cleaning | Fouling and roughness bury riblets; film life |")
A("| C1 retrofit | Bolt-on or welded bow section with sleek waterline and stem nose rounded to 0.05 to 0.15 m | Normal shipyard steel work | Head-sea resistance cut on blunt-bowed ships | Bow volume and length limits; class approval |")
A("| C2 new build | Retractable waterline hexcomb/baffled collar for heavy-sea roll, heave and slap damping | Hydraulic or electric retraction | Stability and slap damping in heavy seas | Stowed drag; deployed drag when running |")
A("| C3 new build | Steel hexcomb sandwich in decks, hatch covers, bulkheads and secondary structure | Laser-welded sandwich panel lines | Local stiffness per mass | Hull-girder area; inspection; sealed-cell corrosion |")
A("| C4 later | Integrated sandwich hull with internal hexcomb where hull-girder checks allow, with the own work units and construction when built | Future yard capability | Only if hull-girder area is kept | Not supported for full hull by this model against stiffened steel |")
A("")
A("Note on the 300 m row: the 8 mm / 120 mm steel hexcomb panel is lighter per square metre than the stiffened panel (net " + g([x for x in S4["rows"] if x["ship"].startswith("300")][0]["structure_panel_net_saving_kg_m2"]) + " kg/m2) but reaches only D / D_long " + g(S1["ships"][2]["closest_steel_hexcomb_in_sweep"]["D_over_stiffened_long"]) + ", so it is not an equal-stiffness replacement and no ship-level saving is credited.")
A("")
A("the standing rule is kept: a version that works today with normal equipment (C0 to C2) and a version using the inventions for when they are built (C3 to C4).")
A("")

# ---------------- Section 5 ----------------
S5 = d["section5_cross_family"]
A("## 5. Cross-family sleek sharp-yet-slightly-rounded micro-riblets sweep ()")
A("")
A("Pipe and duct friction: Haaland smooth-pipe Darcy factor [PUBLISHED]; flat hull: ITTC Cf [PUBLISHED]. Pipe u_tau = U sqrt(f/8) [DERIVED].")
A("")
A("| Family | Case | Regime | Re | Friction coeff | u_tau, m/s | s at s+ 15, um | r_tip/s | r_tip, um | Friction reduction | Head-loss or drag cut, % | Flow gain at equal head, % |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|")
for c in S5["turbulent"]:
    for t in c["tips"]:
        cut = t.get("head_loss_cut_pct", t.get("fan_or_drag_power_cut_pct"))
        A("| " + c["family"] + " | " + c["case"] + " | " + c["regime"] + " | " + g(c["Re"]) + " | " + g(c["friction_coeff"]) + " | " + g(c["u_tau_m_s"]) + " | " + g(c["spacing_s15_um"]) + " | " + g(t["r_tip_over_s"]) + " | " + g(t["r_tip_um"]) + " | " + g(t["friction_reduction"]) + " | " + g(cut) + " | " + g(t.get("flow_gain_equal_head_pct")) + " |")
A("")
A("| Family | Case | Smooth head loss, Pa | Head loss with riblets, r_tip/s 0.05, Pa |")
A("|---|---|---|---|")
for c in S5["turbulent"]:
    t0 = c["tips"][0]
    if "head_loss_Pa_smooth" in t0:
        A("| " + c["family"] + " | " + c["case"] + " | " + g(t0["head_loss_Pa_smooth"]) + " | " + g(c["tips"][2]["head_loss_Pa_riblets"]) + " |")
A("")
A("### 5.1 Laminar microchannels (048/050)")
A("")
A("| Dh, mm | U, m/s | Re | Regime | f smooth (64/Re) | Grooved wetted perimeter ratio | Laminar friction increase, full groove, % |")
A("|---|---|---|---|---|---|---|")
for r in S5["laminar_microchannels"]:
    A("| " + " | ".join(g(r[k]) for k in ("Dh_mm", "U_m_s", "Re", "regime", "f_smooth", "grooved_wetted_perimeter_ratio", "laminar_friction_increase_pct_full_groove")) + " |")
A("")
A("Riblets reduce turbulent drag by lifting streamwise vortices off the wall. In laminar flow there are no such vortices, so grooves only add wetted area; the " + g(S5["laminar_microchannels"][0]["laminar_friction_increase_pct_full_groove"]) + "% figure is a perimeter-ratio upper estimate for fully grooved walls [MODELED].")
A("")
A("### 5.2 Heat-transfer walls: riblets vs concave dimples")
A("")
A("| Riblet skin-friction reduction | Nu/Nu0 | f/f0 | TPF |")
A("|---|---|---|---|")
for r in S5["heat_transfer"]["rows"]:
    A("| " + " | ".join(g(r[k]) for k in ("skin_friction_reduction", "Nu_over_Nu0", "f_over_f0", "TPF")) + " |")
A("")
A("Riblet heat-transfer estimate assumes the heat-transfer drop is half the friction drop [ASSUMED, Reynolds-analogy style]. Riblet TPF stays below 1, while concave dimples reached TPF " + g(S5["heat_transfer"]["dimple_TPF_published_point"][0]) + " to " + g(S5["heat_transfer"]["dimple_TPF_published_point"][1]) + " in the earlier hotspot/dimple run [DERIVED there]. So riblets belong on transport walls, dimples on heat-transfer walls.")
A("")
ik = S5["intake_064"]
A("### 5.3 064 internal seawater intake at " + g(ik["V_jet_m_s"]) + " m/s")
A("")
A("- Spacing s+ 15: " + g(ik["spacing_s15_um"]) + " um; tip radius at r_tip/s 0.05: " + g(ik["tip_radius_0p05_um"]) + " um [DERIVED]. This is very small: it needs micro-machining or a fine film, and it is easily buried by scale or biofilm or worn by sand.")
A("- Dynamic pressure " + g(ik["dynamic_pressure_Pa"]) + " Pa, local static pressure estimate " + g(ik["local_static_pressure_abs_Pa"]) + " Pa absolute, cavitation number " + g(ik["cavitation_number"]) + ", in the groove valley " + g(ik["cavitation_number_valley"]) + " [MODELED, 100 m gauge head carried from prior run, inlet losses ignored]. Low cavitation numbers mean cavitation erosion risk on riblet tips; rounded tips reduce local low-pressure peaks.")
A("- Wall shear " + g(ik["wall_shear_Pa"]) + " Pa [DERIVED].")
A("")
A("### 5.4 Where each wall texture belongs")
A("")
A("| Texture | Where |")
A("|---|---|")
for p in S5["placement"]:
    A("| " + p["wall"] + " | " + p["where"] + " |")
A("")

# ---------------- leftovers ----------------
A("## 6. Leftovers to watch")
A("")
s100 = S1["ships"][0]
A("1. Steel hexcomb on the 100 m feeder saves " + g(s100["cases"]["steel hexcomb"]["lightest_matching_local_bending"]["net_saved_local_bending_basis_t"]) + " t on the local-bending basis but " + g(s100["cases"]["steel hexcomb"]["lightest_matching_local_bending"]["net_saved_hull_girder_basis_t"]) + " t on the hull-girder basis; the gap is the axial steel that must be restored.")
s300 = S1["ships"][2]
A("2. 300 m ship: best sweep member reaches only D / D_long " + g(S1["ships"][2]["closest_steel_hexcomb_in_sweep"]["D_over_stiffened_long"]) + "; core needed at 8 mm faces " + g(s300["steel_hexcomb_core_needed_at_8mm_faces_mm"]) + " mm, outside the 120 mm sweep limit.")
A("3. Michell thin-ship cross-check overpredicts wave resistance and is non-monotonic with angle at some speeds; Holtrop angle scaling is used for the level.")
A("4. Added-resistance bluntness factor, nose-drag factors, edge-stress factor and slamming coefficient are assumed; towing-tank or CFD checks needed.")
v8 = [c for c in S2['calm'] if c['ship']=='100 m coastal feeder' and c['half_angle_deg']==8.0][0]
A("5. 8 deg bow on the 100 m feeder loses " + g(-v8["forebody_volume_change_vs_reference_m3"]) + " m3 forebody volume (" + g(-v8["forebody_volume_change_in_TEU_boxes"]) + " TEU boxes) and adds " + g(v8["added_length_m"]) + " m length.")
A("6. Riblet retention model is a linear protrusion-height scaling; measured tip-rounding curves may differ.")
A("7. Fouling sensor saving 1% and stowed collar penalty 0.2% are assumed.")
A("8. Collar roll and heave energies are geometric scalings from the 10 m craft, not ship motion calculations.")
A("9. Intake cavitation estimate ignores inlet losses and the Venturi pressure recovery.")
A("11. Stem nose drag term gives " + g(a6["nose_drag_share_of_calm_pct"]) + "% of calm Rt for a 0.60 m nose on the 100 m feeder at 16 kt; this assumed term likely overstates blunt-stem drag, and part of the modeled bow saving versus the 0.60 m reference nose comes from it.")
A("10. Sandwich area fraction 0.50, kept frame share 0.35 and allowances are assumed; a yard weight estimate would replace them.")
A("")
A("Deterministic script (fixed constants, no randomness). sims/run_all.sh runs the sim and builds this report; sims/verify_twice.sh runs the full set twice and compares SHA-256 of the results file and this report. Verified hashes are in CHECKSUMS.txt and VERIFY-2RUN.txt. Hygiene scan (dashes, verdict words, private terms) is in sims/hygiene_check.py.")
A("")
txt = "\n".join(L)
open(os.path.join(ROOT, "064-CARGO-HULL-HEXCOMB-RIBLETS-REPORT.md"), "w").write(txt)
print("wrote report", len(txt))
