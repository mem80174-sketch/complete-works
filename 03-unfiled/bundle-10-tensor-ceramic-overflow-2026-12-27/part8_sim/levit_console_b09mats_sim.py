#!/usr/bin/env python3
"""First-order physics / thermal / power model for MYSTERIUM-BUNDLE-10 Standalone Part VIII:
3-tier cable-free levitating gaming/compute console + 6-DOF MagLev dock, plus cross-application of
the Bundle 09 (64/235,176) materials family and non-solid substances to compute/chip/thermal/console hardware.

ALL RESULTS ARE FIRST-ORDER PHYSICS / SOFTWARE MODELS. Nothing here is bench-, hardware-, wind-,
or flight-tested. Inputs are stated engineering assumptions (listed in ASSUMPTIONS) and published
typical material constants; outputs are pointers for design, not measured performance.
Strictly civilian framing. ASCII only.
"""
import json, math, os
os.umask(0o077)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "LEVIT-B09MATS-SIM-RESULTS.json")

G = 9.80665
MU0 = 4e-7 * math.pi
SIGMA = 5.670374419e-8

ASSUMPTIONS = {
    "halbach_peak_surface_field_B0_T": 0.45,
    "halbach_wavelength_lambda_mm": 200.0,
    "halbach_ring_mean_area_cm2": 360.0,
    "repulsion_geometry_factor": 0.5,
    "stabilization_coils": 8,
    "coil_turns": 150,
    "coil_mean_turn_length_m": 0.10,
    "coil_resistance_ohm": 1.2,
    "driver_quiescent_W_per_axis": 0.6,
    "control_axes": 6,
    "sensor_and_controller_W": 1.5,
    "rms_disturbance_force_fraction_of_weight": {"best": 0.05, "middle": 0.10, "worst": 0.18},
    "pyrolytic_graphite_note": "optional passive diamagnetic trim/damping assist; modeled only as a 15% reduction of RMS active correction force (assumption)",
    "wpt_coil_radius_mm": 75.0,
    "wpt_unloaded_Q": 150.0,
    "wpt_power_electronics_efficiency": 0.90,
    "console_envelope_mm": [300.0, 250.0, 60.0],
    "ambient_C": 25.0,
    "natural_convection_h_W_m2K": 7.0,
    "underside_gap_convection_factor_on_desk": 0.25,
    "surface_emissivity": {"polymer_or_painted_metal": 0.85, "LaCe_ceramic_shell": 0.90},
}

# ---------------- 1. MagLev lift, hover power, soft-land ----------------
def halbach_B(z_mm):
    a = ASSUMPTIONS
    return a["halbach_peak_surface_field_B0_T"] * math.exp(-2 * math.pi * z_mm / a["halbach_wavelength_lambda_mm"])

def lift_capacity_N(z_mm):
    a = ASSUMPTIONS
    B = halbach_B(z_mm)
    area = a["halbach_ring_mean_area_cm2"] * 1e-4
    return a["repulsion_geometry_factor"] * B * B / (2 * MU0) * area

def coil_force_per_amp(z_mm):
    a = ASSUMPTIONS
    return a["coil_turns"] * a["coil_mean_turn_length_m"] * halbach_B(z_mm)

def hover(mass_kg, gap_mm, case, pyrolytic=False):
    a = ASSUMPTIONS
    W = mass_kg * G
    frac = a["rms_disturbance_force_fraction_of_weight"][case] * (0.85 if pyrolytic else 1.0)
    f_rms_total = frac * W
    n = a["stabilization_coils"]
    f_per_coil = f_rms_total / math.sqrt(n)  # RMS split across coils
    kfa = coil_force_per_amp(gap_mm)
    i_rms = f_per_coil / kfa
    p_cu = n * i_rms * i_rms * a["coil_resistance_ohm"]
    p_drv = a["driver_quiescent_W_per_axis"] * a["control_axes"] + a["sensor_and_controller_W"]
    cap = lift_capacity_N(gap_mm)
    return {
        "mass_kg": mass_kg, "gap_mm": gap_mm, "case": case, "pyrolytic_graphite_assist": pyrolytic,
        "weight_N": round(W, 2),
        "passive_lift_capacity_N": round(cap, 1),
        "passive_lift_margin_x": round(cap / W, 2),
        "rms_correction_force_N": round(f_rms_total, 2),
        "coil_force_per_amp_N_per_A": round(kfa, 2),
        "rms_coil_current_A": round(i_rms, 3),
        "coil_copper_loss_W": round(p_cu, 3),
        "driver_sensor_controller_W": round(p_drv, 2),
        "total_hover_control_power_W": round(p_cu + p_drv, 2),
    }

def soft_land(mass_kg, gap_mm, hover_power_W, descent_s=1.5, margin=3.0, v_bus=24.0):
    """Power loss: capacitor bank keeps 6-DOF control alive for a controlled descent onto compliant pads."""
    e_ctrl = hover_power_W * descent_s
    e_pot = mass_kg * G * gap_mm / 1000.0  # recovered gravitational PE during descent (not relied on)
    e_need = e_ctrl * margin
    # supercapacitor bank sized to deliver e_need while discharging from V to V/2 (75% of stored usable)
    c_farad = 2 * e_need / (0.75 * v_bus * v_bus)
    v_touch = math.sqrt(2 * G * gap_mm / 1000.0)  # free-fall speed if uncontrolled from gap
    return {
        "mass_kg": mass_kg, "gap_mm": gap_mm,
        "controlled_descent_time_s": descent_s,
        "control_energy_during_descent_J": round(e_ctrl, 2),
        "design_energy_with_3x_margin_J": round(e_need, 2),
        "supercap_bank_F_at_24V": round(c_farad, 3),
        "gravitational_PE_over_gap_J": round(e_pot, 3),
        "uncontrolled_free_fall_touch_speed_m_s": round(v_touch, 3),
        "controlled_descent_touch_speed_m_s": round(2 * (gap_mm / 1000.0) / descent_s, 3),
    }

# ---------------- 2. Resonant inductive wireless power ----------------
def wpt_coupling_k(gap_mm):
    r = ASSUMPTIONS["wpt_coil_radius_mm"]
    # coaxial loop coupling approximation k = 1 / (1 + 2^(2/3) * (d/r)^2)^1.5
    return 1.0 / (1.0 + 2 ** (2.0 / 3.0) * (gap_mm / r) ** 2) ** 1.5

def wpt(gap_mm, p_load_W, lateral_offset_mm=0.0):
    a = ASSUMPTIONS
    k = wpt_coupling_k(gap_mm)
    if lateral_offset_mm:
        k *= math.exp(-0.5 * (lateral_offset_mm / a["wpt_coil_radius_mm"]) ** 2)
    Q = a["wpt_unloaded_Q"]
    fom = k * k * Q * Q
    eta_link = fom / (1 + math.sqrt(1 + fom)) ** 2
    eta = eta_link * a["wpt_power_electronics_efficiency"]
    return {
        "gap_mm": gap_mm, "lateral_offset_mm": lateral_offset_mm, "load_W": p_load_W,
        "coupling_k": round(k, 4),
        "link_efficiency_pct": round(100 * eta_link, 2),
        "dc_to_dc_efficiency_pct": round(100 * eta, 2),
        "dock_input_W": round(p_load_W / eta, 1),
        "link_loss_W": round(p_load_W / eta - p_load_W, 1),
    }

# ---------------- 3. Cable-free display / I/O link ----------------
def display_bw_gbps(w, h, fps, bits=24, compression=1.0):
    return w * h * fps * bits / compression / 1e9

LINKS = {
    "60GHz_mmWave_802.11ad_class": {"phy_gbps": 4.6, "one_way_latency_ms": 0.50},
    "60GHz_mmWave_802.11ay_class": {"phy_gbps": 20.0, "one_way_latency_ms": 0.30},
    "free_space_optical_short_reach": {"phy_gbps": 25.0, "one_way_latency_ms": 0.05},
    "dual_mmWave_plus_FSO": {"phy_gbps": 45.0, "one_way_latency_ms": 0.05},
}
DISPLAY_MODES = {
    "1080p60_uncompressed": display_bw_gbps(1920, 1080, 60),
    "4K60_uncompressed": display_bw_gbps(3840, 2160, 60),
    "4K120_uncompressed": display_bw_gbps(3840, 2160, 120),
    "4K120_DSC_3to1": display_bw_gbps(3840, 2160, 120, compression=3.0),
    "8K60_DSC_3to1": display_bw_gbps(7680, 4320, 60, compression=3.0),
}

def link_table():
    rows = []
    for ln, p in LINKS.items():
        usable = 0.70 * p["phy_gbps"]  # MAC/coding overhead assumption
        for dm, bw in DISPLAY_MODES.items():
            rows.append({
                "link": ln, "display_mode": dm,
                "required_gbps": round(bw, 2),
                "usable_link_gbps": round(usable, 2),
                "fits": bw <= usable,
                "one_way_latency_ms": p["one_way_latency_ms"],
            })
    return rows

# ---------------- 4. 360-degree cooling ----------------
def surfaces():
    L, Wd, Ht = [x / 1000.0 for x in ASSUMPTIONS["console_envelope_mm"]]
    top = L * Wd
    bottom = L * Wd
    sides = 2 * (L * Ht) + 2 * (Wd * Ht)
    return top, bottom, sides

def h_rad(eps, ts_C, ta_C):
    ts, ta = ts_C + 273.15, ta_C + 273.15
    return eps * SIGMA * (ts + ta) * (ts * ts + ta * ta)

def cooling(power_W, emissivity, desk=True):
    a = ASSUMPTIONS
    ta = a["ambient_C"]
    top, bottom, sides = surfaces()
    hc = a["natural_convection_h_W_m2K"]
    # iterate surface temperature (uniform-surface approximation)
    ts = ta + 20
    for _ in range(60):
        hr = h_rad(emissivity, ts, ta)
        if desk:
            # desk: bottom faces a warm desk, gap convection reduced; top + sides fully open
            ua = (hc + hr) * (top + sides) + (hc * a["underside_gap_convection_factor_on_desk"] + 0.5 * hr) * bottom
        else:
            ua = (hc + hr) * (top + bottom + sides)
        ts = ta + power_W / ua
    return {"surface_temp_C": ts, "UA_W_per_K": ua}

def cooling_gain(power_W, emissivity):
    d = cooling(power_W, emissivity, desk=True)
    f = cooling(power_W, emissivity, desk=False)
    rise_d = d["surface_temp_C"] - ASSUMPTIONS["ambient_C"]
    rise_f = f["surface_temp_C"] - ASSUMPTIONS["ambient_C"]
    return {
        "dissipation_W": power_W,
        "emissivity": emissivity,
        "desk_surface_rise_K": round(rise_d, 2),
        "floating_surface_rise_K": round(rise_f, 2),
        "rise_reduction_pct": round(100 * (1 - rise_f / rise_d), 2),
        "UA_gain_pct": round(100 * (f["UA_W_per_K"] / d["UA_W_per_K"] - 1), 2),
        "desk_UA_W_per_K": round(d["UA_W_per_K"], 3),
        "floating_UA_W_per_K": round(f["UA_W_per_K"], 3),
    }

# ---------------- 5. Bundle 09 materials cross-application ----------------
# Typical published constants (order-of-magnitude engineering values, not measured on the panels)
MATS = {
    "ABS_PC_polymer_shell": {"rho": 1150, "k": 0.20, "note": "baseline consumer console shell"},
    "aluminum_chassis": {"rho": 2700, "k": 180.0, "note": "baseline metal chassis / spreader"},
    "B09_TierC_slag_basalt_LaCe_Al2O3_SiC": {"rho": 2750, "k": 12.0, "note": "1-3 wt% La2O3/CeO2 doped Al2O3/SiC matrix, multi-axis braided slag-basalt core, Ar+/He+ ion-peened 98.5-99.4% TD skins"},
    "B09_TierM_woven_high_silica_SiC_mesh": {"rho": 2300, "k": 25.0, "note": "woven high-silica (96-99% SiO2) and SiC plain/twill mesh, graded SiC-Al2O3 CTE layer, braided slag-basalt backing"},
    "B09_TierMplus_encapsulated_light_W": {"rho": 3900, "k": 45.0, "note": "5-15 vol% dispersed W/WC in La/Ce Al2O3/SiC + SiO2/SiC sub-mesh, hermetic ion-peened shell"},
    "B09_TierP_graded_Z_layered_shield": {"rho": 6500, "k": 40.0, "note": "L1 H-rich + 20-90% B-10 + ~2.0 wt% piano-key Gd2O3; L2 La/Ce SiC/Al2O3; L3 W/WB4; L4 ion-peened skin"},
}
SHELL_T_MM = 2.0

def shell_mass_kg(mat):
    top, bottom, sides = surfaces()
    area = top + bottom + sides
    return area * SHELL_T_MM / 1000.0 * MATS[mat]["rho"]

def spreader_dt(power_W, mat, spread_len_mm=60.0, width_mm=60.0, t_mm=4.0):
    """1D lateral conduction drop from a heat source to shell edge."""
    k = MATS[mat]["k"]
    area = width_mm / 1000.0 * t_mm / 1000.0
    return power_W * (spread_len_mm / 1000.0) / (k * area)

# Non-solid substances (project: "mats" includes all substances)
SUBSTANCES = {
    "still_air_inside_chassis": {"h_eff": 8.0},
    "sealed_inert_gas_N2_or_Ar_forced_internal_loop": {"h_eff": 35.0},
    "sealed_helium_internal_loop": {"h_eff": 60.0},
    "single_phase_dielectric_liquid_loop": {"h_eff": 800.0},
    "two_phase_dielectric_boiling": {"h_eff": 3000.0},
}

def internal_resistance(h_eff, source_area_cm2=400.0):
    return 1.0 / (h_eff * source_area_cm2 * 1e-4)

def pcm_buffer(power_burst_W, duration_s, latent_kJ_kg=180.0, pcm_mass_g=150.0):
    e = power_burst_W * duration_s
    cap = latent_kJ_kg * 1000 * pcm_mass_g / 1000.0
    return {
        "burst_W": power_burst_W, "duration_s": duration_s,
        "burst_energy_J": round(e, 1),
        "pcm_capacity_J": round(cap, 1),
        "pcm_mass_g": pcm_mass_g,
        "burst_absorbed_pct": round(100 * min(1.0, cap / e), 1),
        "hold_time_at_burst_s": round(cap / power_burst_W, 1),
    }

# Bundle 09 Tier P published first-order benchmark (from 64/235,176 summary), reused as a pointer only
B09_TIERP = {
    "areal_density_g_cm2": 20.0,
    "mixed_field_attenuation_vs_reference": "3.41x to 4.34x (Bundle 09 first-order benchmark)",
    "mass_saving_vs_lead_pct": "52.5 to 60.3 (Bundle 09 first-order benchmark)",
    "pinhole_streaming_cut": "11.14% to 0.85% via 98.5-99.4% TD ion-peened skin (Bundle 09)",
}

def shield_mass_for_area(area_cm2, areal=20.0, coverage=1.0):
    return area_cm2 * areal * coverage / 1000.0

def main():
    res = {"label": "FIRST-ORDER PHYSICS / SOFTWARE MODEL ONLY - NOT BENCH OR HARDWARE TESTED",
           "assumptions": ASSUMPTIONS}

    # hover grid
    masses = [2.5, 4.0, 6.0]
    gaps = [15.0, 25.0, 35.0]
    grid = []
    for m in masses:
        for gp in gaps:
            for case in ["best", "middle", "worst"]:
                grid.append(hover(m, gp, case))
    res["hover_grid"] = grid
    res["hover_pyrolytic_middle"] = [hover(m, gp, "middle", True) for m in masses for gp in gaps]
    res["lift_capacity_by_gap"] = {str(gp): round(lift_capacity_N(gp), 1) for gp in [15, 20, 25, 30, 35]}
    hp = [r["total_hover_control_power_W"] for r in grid]
    res["hover_power_range_W"] = [min(hp), max(hp)]
    res["min_passive_lift_margin_x"] = min(r["passive_lift_margin_x"] for r in grid)

    worst_hover = max(grid, key=lambda r: r["total_hover_control_power_W"])
    res["soft_land"] = [soft_land(m, gp, hover(m, gp, "worst")["total_hover_control_power_W"]) for m in masses for gp in [15.0, 35.0]]
    res["soft_land_worst_hover_case"] = worst_hover

    # WPT
    w = []
    for gp in gaps:
        for p in [150, 250, 350]:
            w.append(wpt(gp, p))
    for off in [5.0, 10.0]:
        w.append(wpt(25.0, 250, off))
    res["wireless_power"] = w
    effs = [r["dc_to_dc_efficiency_pct"] for r in w if r["lateral_offset_mm"] == 0]
    res["wpt_aligned_dc_dc_eff_range_pct"] = [min(effs), max(effs)]

    res["display_modes_gbps"] = {k: round(v, 2) for k, v in DISPLAY_MODES.items()}
    res["cable_free_links"] = link_table()

    # cooling
    eps_poly = ASSUMPTIONS["surface_emissivity"]["polymer_or_painted_metal"]
    eps_cer = ASSUMPTIONS["surface_emissivity"]["LaCe_ceramic_shell"]
    res["cooling_360"] = [cooling_gain(p, eps_poly) for p in [150, 250, 350]]
    res["cooling_360_ceramic_shell"] = [cooling_gain(p, eps_cer) for p in [150, 250, 350]]

    # materials
    mats = []
    base_mass = shell_mass_kg("ABS_PC_polymer_shell")
    for mname in MATS:
        row = {"material": mname, "shell_2mm_mass_kg": round(shell_mass_kg(mname), 3),
               "mass_vs_polymer_shell_x": round(shell_mass_kg(mname) / base_mass, 2),
               "k_W_mK": MATS[mname]["k"], "note": MATS[mname]["note"]}
        for p in [50, 150]:
            row[f"spreader_dT_K_at_{p}W"] = round(spreader_dt(p, mname), 2)
        mats.append(row)
    res["shell_materials_2mm"] = mats

    # internal heat path: junction-to-shell rise for 150 W chip through substance
    subst = []
    for s, v in SUBSTANCES.items():
        r_int = internal_resistance(v["h_eff"])
        subst.append({"substance": s, "h_eff_W_m2K": v["h_eff"],
                      "junction_to_shell_rise_K_at_150W": round(150 * r_int, 2)})
    res["non_solid_substances_internal_path"] = subst
    res["pcm_buffers"] = [pcm_buffer(250, 60), pcm_buffer(350, 60), pcm_buffer(150, 120, pcm_mass_g=100.0)]

    # radiation shield mass: console footprint + sides partial coverage
    top, bottom, sides = surfaces()
    area_cm2 = (top + bottom + sides) * 1e4
    res["tierP_shield"] = {
        "console_outer_area_cm2": round(area_cm2, 1),
        "full_coverage_20g_cm2_mass_kg": round(shield_mass_for_area(area_cm2), 2),
        "compute_core_vault_area_cm2_assumption": 600.0,
        "compute_core_vault_mass_kg": round(shield_mass_for_area(600.0), 2),
        "bundle09_benchmark": B09_TIERP,
    }

    thru = []
    for mname in MATS:
        k = MATS[mname]["k"]
        for p in [150, 350]:
            thru.append({"material": mname, "power_W": p, "shell_t_mm": SHELL_T_MM,
                         "through_thickness_dT_K_over_full_shell_area": round(p * (SHELL_T_MM / 1000.0) / (k * 0.216), 3)})
    res["shell_through_thickness"] = thru

    # levitated mass check: console mass budget including shell deltas
    res["levitated_mass_budget"] = []
    for tier, base, shell in [("Tier C", 2.5, "B09_TierC_slag_basalt_LaCe_Al2O3_SiC"),
                              ("Tier M", 3.6, "B09_TierM_woven_high_silica_SiC_mesh"),
                              ("Tier P", 4.2, "B09_TierMplus_encapsulated_light_W")]:
        delta = shell_mass_kg(shell) - base_mass
        res["levitated_mass_budget"].append({
            "tier": tier, "baseline_console_kg": base, "shell": shell,
            "shell_mass_delta_vs_polymer_kg": round(delta, 3),
            "console_with_B09_shell_kg": round(base + delta, 3),
            "within_2p5_to_6kg": 2.5 <= base + delta <= 6.0,
        })

    # Step 4 combination matrix (levitating console x Bundle 09 materials x non-solid substances x tiers)
    combos = []
    tier_opts = {
        "Tier C": [("C1", "slag-basalt + La/Ce ceramic shell, still-air + 360 convection"),
                   ("C2", "slag-basalt + La/Ce shell, sealed inert N2 internal loop"),
                   ("C3", "thin La/Ce ceramic skin over aluminum spreader, paraffin-class PCM burst buffer")],
        "Tier M": [("M1", "woven high-silica/SiC mesh frame + La/Ce shell, dielectric liquid loop"),
                   ("M2", "woven SiC/silica frame, helium internal loop + PCM buffer"),
                   ("M3", "woven SiC/silica EMI/structural frame, two-phase dielectric spreader")],
        "Tier P": [("P1", "encapsulated light-W hybrid shell, dielectric immersion"),
                   ("P2", "graded-Z layered shield compute-core vault, inert gas loop"),
                   ("P3", "graded-Z vault + two-phase dielectric + PCM, pyrolytic graphite damping")],
    }
    for tier, opts in tier_opts.items():
        for oid, desc in opts:
            combos.append({"tier": tier, "option": oid, "combination": "cable-free 6-DOF levitating console + dock + " + desc})
    res["step4_tier_combinations"] = combos

    with open(OUT, "w") as f:
        json.dump(res, f, indent=1)
    os.chmod(OUT, 0o600)

    print(res["label"])
    print("lift capacity by gap N:", res["lift_capacity_by_gap"])
    print("hover power range W:", res["hover_power_range_W"], "min passive margin x:", res["min_passive_lift_margin_x"])
    for r in grid:
        if r["case"] == "middle":
            print(" hover", r)
    print("soft-land:")
    for r in res["soft_land"]:
        print("  ", r)
    print("WPT aligned eff range:", res["wpt_aligned_dc_dc_eff_range_pct"])
    for r in w:
        print("  ", r)
    print("display modes:", res["display_modes_gbps"])
    for r in res["cable_free_links"]:
        if r["display_mode"] in ("4K60_uncompressed", "4K120_DSC_3to1", "4K120_uncompressed"):
            print("  ", r)
    for r in res["cooling_360"] + res["cooling_360_ceramic_shell"]:
        print("  cool", r)
    for r in mats:
        print("  mat", r)
    for r in subst:
        print("  subst", r)
    for r in res["pcm_buffers"]:
        print("  pcm", r)
    print("shield", res["tierP_shield"])
    for r in res["levitated_mass_budget"]:
        print("  mass", r)

if __name__ == "__main__":
    main()
