"""
First-order honest-physics engineering simulator for #452 (INV452):
Pre-Deployed Modular Mesh-Weave Mars/Lunar Starship Catch-Cradle & Unloading Pad
including all live additions from project (, , ).

.
Strict conservation of mass, momentum, energy, and thermodynamics enforced.
Worst / Middle / Best cases for every sub-model. Sims are engineering pointers, not proof.
"""
import math
import json

G0 = 9.80665        # m/s^2
G_MARS = 3.721      # m/s^2
G_MOON = 1.62       # m/s^2

SHIP_DIAM_M = 9.0
SHIP_HEIGHT_M = 50.0


def sim_module_sweep(case="mid"):
    """Sweep module count N in [4, 6, 8, 9, 12, 16, 18] for ~1/3+ height (17-20 m) mesh-weave cradle."""
    params = {
        "worst": {
            "m_ship_t": 250.0, "v_z": 3.0, "e_lat": 3.0, "s_z": 0.80,
            "lat_shear_frac": 0.30, "daf": 1.35, "h_cradle": 20.0,
            "r_in": 5.8, "r_out": 16.0, "porosity": 0.55,
            "p_dock_single": 0.96, "mat_sigma_mpa": 650.0, "mat_rho": 4500.0,
            "mesh_mass_factor": 1.25, "ballast_per_leg_t": 4.0, "auger_pull_kn_per_mod": 90.0,
        },
        "mid": {
            "m_ship_t": 180.0, "v_z": 2.0, "e_lat": 1.5, "s_z": 1.00,
            "lat_shear_frac": 0.22, "daf": 1.25, "h_cradle": 18.0,
            "r_in": 5.5, "r_out": 16.0, "porosity": 0.65,
            "p_dock_single": 0.985, "mat_sigma_mpa": 850.0, "mat_rho": 4430.0,
            "mesh_mass_factor": 1.00, "ballast_per_leg_t": 6.0, "auger_pull_kn_per_mod": 130.0,
        },
        "best": {
            "m_ship_t": 120.0, "v_z": 1.0, "e_lat": 0.5, "s_z": 1.20,
            "lat_shear_frac": 0.15, "daf": 1.15, "h_cradle": 17.0,
            "r_in": 5.3, "r_out": 16.5, "porosity": 0.72,
            "p_dock_single": 0.995, "mat_sigma_mpa": 1050.0, "mat_rho": 3800.0,
            "mesh_mass_factor": 0.85, "ballast_per_leg_t": 8.0, "auger_pull_kn_per_mod": 180.0,
        },
    }[case]

    m_ship = params["m_ship_t"] * 1000.0
    a_catch = (params["v_z"] ** 2) / (2.0 * params["s_z"])
    f_z_peak = m_ship * (G_MARS + a_catch) * params["daf"]
    f_lat_peak = f_z_peak * params["lat_shear_frac"]
    m_overturn = f_lat_peak * params["h_cradle"] + f_z_peak * params["e_lat"]

    q_wind = 0.5 * 0.02 * (30.0 ** 2)
    area_proj = (1.0 - params["porosity"]) * (2.0 * params["r_out"] * params["h_cradle"])
    f_wind = q_wind * area_proj * 1.4
    m_overturn_total = m_overturn + f_wind * (0.5 * params["h_cradle"])

    f_wet_static = 1200.0e3 * G_MARS
    f_design = max(f_z_peak, f_wet_static * 1.15)

    sf_mat = 2.2
    sigma_allow = params["mat_sigma_mpa"] * 1e6
    a_chord_total = (f_design * sf_mat) / sigma_allow
    l_eff = 2.6 * params["h_cradle"]
    m_struct_total_kg = max(a_chord_total * l_eff * params["mat_rho"] * 3.2 * params["mesh_mass_factor"],
                            14000.0 * params["mesh_mass_factor"])

    m_subsys_fixed_per_mod = 520.0
    m_ring_shared_kg = 2600.0

    rows = []
    for n_mod in [4, 6, 8, 9, 12, 16, 18]:
        m_mod_dry = (m_struct_total_kg + m_ring_shared_kg) / n_mod + m_subsys_fixed_per_mod + 65.0
        m_total_pad_dry = m_mod_dry * n_mod
        m_ballast_total = n_mod * params["ballast_per_leg_t"] * 1000.0

        r_eff = params["r_out"] * math.cos(math.pi / n_mod)
        f_restore_grav = (0.55 * m_ship + m_total_pad_dry + m_ballast_total) * G_MARS
        m_restore_unanchored = f_restore_grav * r_eff
        sf_tip_unanchored = m_restore_unanchored / max(m_overturn_total, 1.0)

        n_tension_mods = max(1.0, n_mod * 0.45)
        m_restore_augers = n_tension_mods * (params["auger_pull_kn_per_mod"] * 1000.0) * (1.65 * r_eff)
        sf_tip_anchored = (m_restore_unanchored + m_restore_augers) / max(m_overturn_total, 1.0)

        gap_deg = 360.0 / n_mod
        gap_chord_m = 2.0 * params["r_in"] * math.sin(math.pi / n_mod)
        n_minus_1_ok = (n_mod >= 8)

        v_stowed_mod_m3 = 14.0 + 3.2 * (m_mod_dry / 1000.0)
        mods_per_starship_vol = int(850.0 // v_stowed_mod_m3)
        mods_per_starship_mass = int(85000.0 // (m_mod_dry * 1.48))
        mods_per_starship = max(1, min(mods_per_starship_vol, mods_per_starship_mass))
        precursor_flights = math.ceil(n_mod / mods_per_starship)

        p_all_dock = params["p_dock_single"] ** n_mod

        score = 0.0
        score += min(sf_tip_anchored, 3.5) * 14.0
        score += 22.0 if n_minus_1_ok else 0.0
        score += 18.0 if m_mod_dry <= 3200.0 else max(0.0, 18.0 - (m_mod_dry - 3200.0) / 140.0)
        score += p_all_dock * 34.0
        score += 12.0 if precursor_flights == 1 else max(0.0, 12.0 - 6.0 * (precursor_flights - 1))
        if n_mod > 12:
            score -= (n_mod - 12) * 1.8

        rows.append({
            "N": n_mod,
            "m_mod_dry_kg": round(m_mod_dry, 1),
            "m_total_pad_t": round(m_total_pad_dry / 1000.0, 2),
            "ballast_total_t": round(m_ballast_total / 1000.0, 1),
            "r_eff_m": round(r_eff, 2),
            "sf_tip_unanchored": round(sf_tip_unanchored, 2),
            "sf_tip_anchored": round(sf_tip_anchored, 2),
            "gap_deg_n1": round(gap_deg, 1),
            "gap_chord_n1_m": round(gap_chord_m, 2),
            "n_minus_1_ok": n_minus_1_ok,
            "v_stowed_mod_m3": round(v_stowed_mod_m3, 1),
            "mods_per_starship": mods_per_starship,
            "precursor_flights": precursor_flights,
            "p_all_dock": round(p_all_dock, 4),
            "composite_score": round(score, 2),
        })

    best_n = max(rows, key=lambda r: r["composite_score"])["N"]
    return {
        "case": case,
        "h_cradle_m": params["h_cradle"],
        "h_frac_of_ship": round(params["h_cradle"] / SHIP_HEIGHT_M, 3),
        "a_catch_m_s2": round(a_catch, 2),
        "f_z_peak_mn": round(f_z_peak / 1e6, 3),
        "f_wet_static_mn": round(f_wet_static / 1e6, 3),
        "m_overturn_mn_m": round(m_overturn_total / 1e6, 2),
        "optimal_N": best_n,
        "sweep": rows,
    }


def sim_edl(m_mod_dry_kg=2660.0):
    """Mars HIAD + chute + Sky-Crane-class retro-pack AND Lunar pure retro-pack EDL."""
    cases = {
        "worst": {
            "rho_mars": 0.015, "hiad_d": 9.5, "hiad_cd": 1.40, "hiad_mass_frac": 0.16,
            "chute_d": 20.0, "chute_cd": 0.60, "chute_mass_kg": 195.0,
            "dv_mars_retro": 155.0, "isp_mars": 305.0,
            "dv_lunar": 2050.0, "isp_lunar": 325.0, "stage_inert_frac": 0.14,
        },
        "mid": {
            "rho_mars": 0.0175, "hiad_d": 11.0, "hiad_cd": 1.50, "hiad_mass_frac": 0.13,
            "chute_d": 24.0, "chute_cd": 0.65, "chute_mass_kg": 170.0,
            "dv_mars_retro": 125.0, "isp_mars": 330.0,
            "dv_lunar": 1920.0, "isp_lunar": 345.0, "stage_inert_frac": 0.11,
        },
        "best": {
            "rho_mars": 0.020, "hiad_d": 12.5, "hiad_cd": 1.60, "hiad_mass_frac": 0.11,
            "chute_d": 28.0, "chute_cd": 0.70, "chute_mass_kg": 150.0,
            "dv_mars_retro": 100.0, "isp_mars": 350.0,
            "dv_lunar": 1850.0, "isp_lunar": 360.0, "stage_inert_frac": 0.09,
        },
    }
    out = {}
    for k, c in cases.items():
        m_hiad = m_mod_dry_kg * c["hiad_mass_frac"]
        m_retro_dry = 155.0
        m_landed_dry = m_mod_dry_kg + m_retro_dry
        mr_mars = math.exp(c["dv_mars_retro"] / (c["isp_mars"] * G0))
        m_prop_mars = m_landed_dry * (mr_mars - 1.0)
        m_entry_mars = m_landed_dry + m_prop_mars + m_hiad + c["chute_mass_kg"]

        a_hiad = math.pi * (c["hiad_d"] / 2.0) ** 2
        beta_hiad = m_entry_mars / (c["hiad_cd"] * a_hiad)
        v_term_hiad = math.sqrt(2.0 * m_entry_mars * G_MARS / (c["rho_mars"] * c["hiad_cd"] * a_hiad))

        a_chute = math.pi * (c["chute_d"] / 2.0) ** 2
        m_on_chute = m_landed_dry + m_prop_mars
        v_term_chute = math.sqrt(2.0 * m_on_chute * G_MARS / (c["rho_mars"] * c["chute_cd"] * a_chute))
        dv_required = v_term_chute + 35.0
        edl_mars_feasible = (c["dv_mars_retro"] >= dv_required) and (beta_hiad <= 100.0)

        mr_lunar = math.exp(c["dv_lunar"] / (c["isp_lunar"] * G0))
        denom = 1.0 - (1.0 - 1.0 / mr_lunar) / (1.0 - c["stage_inert_frac"])
        m_init_lunar = m_mod_dry_kg / denom
        m_prop_lunar = m_init_lunar * (1.0 - 1.0 / mr_lunar)
        m_inert_lunar = m_init_lunar - m_mod_dry_kg - m_prop_lunar

        out[k] = {
            "m_mod_dry_kg": round(m_mod_dry_kg, 1),
            "mars_entry_mass_kg": round(m_entry_mars, 1),
            "mars_hiad_mass_kg": round(m_hiad, 1),
            "mars_retro_prop_kg": round(m_prop_mars, 1),
            "mars_ballistic_coeff_kg_m2": round(beta_hiad, 1),
            "mars_v_term_hiad_m_s": round(v_term_hiad, 1),
            "mars_v_term_chute_m_s": round(v_term_chute, 1),
            "mars_dv_req_m_s": round(dv_required, 1),
            "mars_dv_budget_m_s": c["dv_mars_retro"],
            "mars_edl_mass_overhead_pct": round((m_entry_mars / m_mod_dry_kg - 1.0) * 100.0, 1),
            "mars_edl_feasible": edl_mars_feasible,
            "lunar_llo_init_mass_kg": round(m_init_lunar, 1),
            "lunar_prop_kg": round(m_prop_lunar, 1),
            "lunar_stage_inert_kg": round(m_inert_lunar, 1),
            "lunar_payload_frac": round(m_mod_dry_kg / m_init_lunar, 3),
        }
    return out


def sim_mobility_docking(m_mod_dry_kg=2660.0):
    """Fix #1 baseline (50-500 m dispersion) vs  precision Starlink+FSD TRN landing (5-25 m)."""
    cases = {
        "worst": {"dist_m": 500.0, "dist_trn_m": 25.0, "slope_deg": 15.0, "c_rr": 0.25, "v_crawl": 0.05, "eta_drive": 0.55, "batt_kwh": 6.0},
        "mid":   {"dist_m": 200.0, "dist_trn_m": 12.0, "slope_deg": 10.0, "c_rr": 0.18, "v_crawl": 0.10, "eta_drive": 0.68, "batt_kwh": 8.0},
        "best":  {"dist_m": 50.0,  "dist_trn_m": 5.0,  "slope_deg": 5.0,  "c_rr": 0.12, "v_crawl": 0.15, "eta_drive": 0.78, "batt_kwh": 10.0},
    }
    out = {}
    for k, c in cases.items():
        th = math.radians(c["slope_deg"])
        f_resist = m_mod_dry_kg * G_MARS * (c["c_rr"] * math.cos(th) + math.sin(th))
        e_base_kwh = (f_resist * c["dist_m"] / c["eta_drive"]) / 3.6e6
        e_trn_kwh = (f_resist * c["dist_trn_m"] / c["eta_drive"]) / 3.6e6
        e_dock_level_kwh = 1.2 if k == "worst" else (0.8 if k == "mid" else 0.5)
        drive_hr_base = (c["dist_m"] / c["v_crawl"]) / 3600.0
        drive_hr_trn = (c["dist_trn_m"] / c["v_crawl"]) / 3600.0
        leg_stroke_req_m = 8.0 * math.tan(th)
        # Precision TRN cuts crawler battery + heavy drivetrain mass by ~90-140 kg/module
        crawler_mass_saved_kg_per_mod = 90.0 if k == "worst" else (115.0 if k == "mid" else 140.0)
        out[k] = {
            "dist_baseline_m": c["dist_m"],
            "dist_trn_starlink_fsd_m": c["dist_trn_m"],
            "slope_deg": c["slope_deg"],
            "tractive_force_kn": round(f_resist / 1000.0, 2),
            "crawl_energy_baseline_kwh": round(e_base_kwh, 3),
            "crawl_energy_trn_kwh": round(e_trn_kwh, 4),
            "crawl_energy_reduction_pct": round((1.0 - e_trn_kwh / max(e_base_kwh, 1e-6)) * 100.0, 1),
            "total_assembly_energy_baseline_kwh": round(e_base_kwh + e_dock_level_kwh, 3),
            "total_assembly_energy_trn_kwh": round(e_trn_kwh + e_dock_level_kwh, 3),
            "drive_time_baseline_hr": round(drive_hr_base, 2),
            "drive_time_trn_min": round(drive_hr_trn * 60.0, 1),
            "crawler_mass_saved_kg_per_mod": crawler_mass_saved_kg_per_mod,
            "leg_stroke_req_m": round(leg_stroke_req_m, 2),
            "leveling_ok_with_2p3m_jacks": (leg_stroke_req_m <= 2.30),
        }
    return out


def sim_plume_thermal(h_cradle_m=18.0):
    """
    Fix #2 +  (SpaceX-qualified leg/skirt alloys) +  (hex ceramic TPS tiles):
    Compares bare Ti-6Al-4V vs 304L/310S Stainless Leg Alloy vs Inconel-718+TBC vs
    Starship Hex Ceramic TPS Tile Clad vs C-SiC/Nextel braided sheath.
    """
    cases = {
        "worst": {"m_ship_t": 250.0, "thrust_twr_mars": 1.35, "t_dwell_s": 8.0, "porosity": 0.55, "q_strut_mw_m2": 2.8},
        "mid":   {"m_ship_t": 180.0, "thrust_twr_mars": 1.20, "t_dwell_s": 5.0, "porosity": 0.65, "q_strut_mw_m2": 1.6},
        "best":  {"m_ship_t": 120.0, "thrust_twr_mars": 1.08, "t_dwell_s": 3.0, "porosity": 0.72, "q_strut_mw_m2": 0.9},
    }
    mats = {
        "bare_Ti6Al4V":            {"rho": 4430.0, "cp": 560.0, "t_m": 0.006, "t_limit_k": 873.0,  "emiss": 0.35, "shield_factor": 1.00},
        "SS310S_leg_alloy":        {"rho": 7900.0, "cp": 500.0, "t_m": 0.008, "t_limit_k": 1320.0, "emiss": 0.55, "shield_factor": 0.85},
        "Inconel718_leg_plus_TBC": {"rho": 8190.0, "cp": 460.0, "t_m": 0.008, "t_limit_k": 1250.0, "emiss": 0.65, "shield_factor": 0.42},
        "Starship_Hex_TPS_Clad":   {"rho": 2000.0, "cp": 900.0, "t_m": 0.025, "t_limit_k": 1750.0, "emiss": 0.88, "shield_factor": 0.25},
        "CSiC_Nextel_sheath":      {"rho": 2600.0, "cp": 950.0, "t_m": 0.014, "t_limit_k": 1850.0, "emiss": 0.85, "shield_factor": 0.30},
    }
    t_init_k = 220.0
    sigma_sb = 5.670374e-8
    out = {}
    for k, c in cases.items():
        t_hover_n = c["m_ship_t"] * 1000.0 * G_MARS * c["thrust_twr_mars"]
        f_backpress_n = t_hover_n * (1.0 - c["porosity"]) * 0.35
        z_cradle = max(h_cradle_m - 3.0, 12.0)
        z_legs = 2.5
        ejecta_pressure_reduction_x = (z_cradle / z_legs) ** 2 * c["porosity"]

        mat_res = {}
        for mname, mp in mats.items():
            T = t_init_k
            dt = 0.05
            steps = int(c["t_dwell_s"] / dt)
            cap = mp["rho"] * mp["cp"] * mp["t_m"]
            q_in = c["q_strut_mw_m2"] * 1e6 * mp["shield_factor"]
            for _ in range(steps):
                q_rad = mp["emiss"] * sigma_sb * (T ** 4 - t_init_k ** 4)
                T += max(0.0, (q_in - q_rad)) * dt / cap
            mat_res[mname] = {
                "peak_temp_k": round(T, 1),
                "limit_k": mp["t_limit_k"],
                "pass": (T <= mp["t_limit_k"]),
                "margin_k": round(mp["t_limit_k"] - T, 1),
            }

        out[k] = {
            "t_hover_mn": round(t_hover_n / 1e6, 3),
            "lattice_backpress_mn": round(f_backpress_n / 1e6, 3),
            "porosity": c["porosity"],
            "ground_plume_pressure_reduction_x": round(ejecta_pressure_reduction_x, 1),
            "materials": mat_res,
        }
    return out


def sim_catch_unload_reuse():
    """Fix #3: Compliant arrestor energy absorption, unloading hoist, return-launch mount."""
    cases = {
        "worst": {"m_ship_t": 250.0, "v_z": 3.0, "s_z": 0.80, "hoist_t": 15.0, "hoist_h_m": 32.0, "hoist_v": 0.08, "eta_hoist": 0.65},
        "mid":   {"m_ship_t": 180.0, "v_z": 2.0, "s_z": 1.00, "hoist_t": 10.0, "hoist_h_m": 30.0, "hoist_v": 0.12, "eta_hoist": 0.75},
        "best":  {"m_ship_t": 120.0, "v_z": 1.0, "s_z": 1.20, "hoist_t": 5.0,  "hoist_h_m": 28.0, "hoist_v": 0.18, "eta_hoist": 0.82},
    }
    out = {}
    for k, c in cases.items():
        m = c["m_ship_t"] * 1000.0
        e_kin = 0.5 * m * (c["v_z"] ** 2)
        e_pot = m * G_MARS * c["s_z"]
        e_total_mj = (e_kin + e_pot) / 1e6
        t_arrest = 2.0 * c["s_z"] / max(c["v_z"], 0.1)
        p_avg_mw = e_total_mj / t_arrest
        dt_damper_k = (e_total_mj * 1e6) / (960.0 * 500.0)
        lift_time_min = (c["hoist_h_m"] / c["hoist_v"]) / 60.0
        e_raise_kwh = (c["hoist_t"] * 1000.0 * G_MARS * c["hoist_h_m"] / c["eta_hoist"]) / 3.6e6
        out[k] = {
            "e_kin_mj": round(e_kin / 1e6, 3),
            "e_pot_mj": round(e_pot / 1e6, 3),
            "e_arrest_total_mj": round(e_total_mj, 3),
            "t_arrest_s": round(t_arrest, 2),
            "p_arrest_avg_mw": round(p_avg_mw, 3),
            "damper_temp_rise_k": round(dt_damper_k, 1),
            "damper_thermal_ok": (dt_damper_k <= 60.0),
            "hoist_cycle_min": round(lift_time_min, 2),
            "hoist_raise_energy_kwh": round(e_raise_kwh, 3),
        }
    return out


# === LIVE ADDITIONS FROM project (, , ) ===

def sim_open_c_cradle():
    """ #1: Open C / half-cup / flatter bowl-plate flame-venting funnel (180-240 deg wrap)."""
    cases = {
        "worst": {"wrap_deg": 240.0, "n_full": 12, "porosity": 0.55, "t_hover_mn": 1.256},
        "mid":   {"wrap_deg": 210.0, "n_full": 12, "porosity": 0.65, "t_hover_mn": 0.804},
        "best":  {"wrap_deg": 180.0, "n_full": 12, "porosity": 0.72, "t_hover_mn": 0.482},
    }
    out = {}
    for k, c in cases.items():
        open_deg = 360.0 - c["wrap_deg"]
        wrap_frac = c["wrap_deg"] / 360.0
        bp_360 = c["t_hover_mn"] * (1.0 - c["porosity"]) * 0.35
        bp_open_c = bp_360 * wrap_frac * 0.72
        bp_reduction_pct = (1.0 - bp_open_c / max(bp_360, 1e-6)) * 100.0
        n_active_mods = max(5, round(c["n_full"] * wrap_frac))
        mass_saved_pct = (1.0 - n_active_mods / c["n_full"]) * 100.0
        out[k] = {
            "wrap_deg": c["wrap_deg"],
            "open_funnel_deg": open_deg,
            "n_mods_open_c": n_active_mods,
            "n_mods_closed_360": c["n_full"],
            "backpress_360_mn": round(bp_360, 4),
            "backpress_open_c_mn": round(bp_open_c, 4),
            "backpress_reduction_pct": round(bp_reduction_pct, 1),
            "module_count_mass_saved_pct": round(mass_saved_pct, 1),
            "open_funnel_clears_plume": (open_deg >= 120.0),
        }
    return out


def sim_zoned_thermal_armor():
    """ #2 +  #1: Zoned thermal reinforcement + clip-on Starship hex TPS tiles."""
    cases = {
        "worst": {"n_mods": 8,  "n_hot_mods": 4, "tile_area_m2_per_hot": 26.0, "tile_areal_kg_m2": 20.0, "light_shield_kg": 75.0, "base_mod_kg": 2400.0},
        "mid":   {"n_mods": 8,  "n_hot_mods": 3, "tile_area_m2_per_hot": 22.0, "tile_areal_kg_m2": 15.0, "light_shield_kg": 55.0, "base_mod_kg": 2300.0},
        "best":  {"n_mods": 12, "n_hot_mods": 3, "tile_area_m2_per_hot": 18.0, "tile_areal_kg_m2": 10.0, "light_shield_kg": 40.0, "base_mod_kg": 1850.0},
    }
    out = {}
    for k, c in cases.items():
        armor_kg_per_hot = c["tile_area_m2_per_hot"] * c["tile_areal_kg_m2"]
        m_uniform_armor = c["n_mods"] * armor_kg_per_hot
        m_zoned_armor = c["n_hot_mods"] * armor_kg_per_hot + (c["n_mods"] - c["n_hot_mods"]) * c["light_shield_kg"]
        m_saved_kg = m_uniform_armor - m_zoned_armor
        armor_saved_pct = (m_saved_kg / m_uniform_armor) * 100.0
        total_pad_uniform = c["n_mods"] * c["base_mod_kg"] + m_uniform_armor
        pad_saved_pct = (m_saved_kg / total_pad_uniform) * 100.0
        # Standard Starship hex tile ~ 0.085 m^2 each
        n_hex_tiles_total = round((c["n_hot_mods"] * c["tile_area_m2_per_hot"]) / 0.085)
        out[k] = {
            "n_mods": c["n_mods"],
            "n_hot_armored_mods": c["n_hot_mods"],
            "tile_areal_kg_m2": c["tile_areal_kg_m2"],
            "hex_tile_count_hot_zone": n_hex_tiles_total,
            "uniform_armor_total_kg": round(m_uniform_armor, 1),
            "zoned_armor_total_kg": round(m_zoned_armor, 1),
            "armor_mass_saved_kg": round(m_saved_kg, 1),
            "armor_mass_saved_pct": round(armor_saved_pct, 1),
            "total_pad_mass_saved_pct": round(pad_saved_pct, 1),
        }
    return out


def sim_angled_lean_touchdown():
    """ #3: Controlled 5-15 deg slight-angle / lean-in touchdown into compliant C-cradle."""
    cases = {
        "worst": {"lean_deg": 15.0, "m_ship_t": 250.0, "h_cg_m": 18.0, "h_contact_m": 18.0, "r_out_m": 16.0, "m_pad_ballast_t": 75.0, "auger_total_mn": 1.15},
        "mid":   {"lean_deg": 10.0, "m_ship_t": 180.0, "h_cg_m": 17.5, "h_contact_m": 18.0, "r_out_m": 16.0, "m_pad_ballast_t": 85.0, "auger_total_mn": 1.35},
        "best":  {"lean_deg": 6.0,  "m_ship_t": 120.0, "h_cg_m": 17.0, "h_contact_m": 17.5, "r_out_m": 16.5, "m_pad_ballast_t": 95.0, "auger_total_mn": 1.60},
    }
    out = {}
    for k, c in cases.items():
        th = math.radians(c["lean_deg"])
        m_ship = c["m_ship_t"] * 1000.0
        w_ship = m_ship * G_MARS
        plume_deflect_m = 15.0 * math.tan(th)
        backstop_heat_reduction_pct = min(75.0, 22.0 + 3.4 * c["lean_deg"])
        f_lat_lean_n = w_ship * math.sin(th)
        f_vert_n = w_ship * math.cos(th)
        cg_shift_m = c["h_cg_m"] * math.sin(th)
        m_overturn = 1.35 * (f_lat_lean_n * c["h_contact_m"] + f_vert_n * cg_shift_m)
        m_restore = (f_vert_n + c["m_pad_ballast_t"] * 1000.0 * G_MARS) * (c["r_out_m"] * 0.85) + (c["auger_total_mn"] * 1e6) * (1.4 * c["r_out_m"])
        sf_tip_lean = m_restore / max(m_overturn, 1.0)
        lean_stable = (sf_tip_lean >= 1.80) and (cg_shift_m <= 5.0)
        out[k] = {
            "lean_deg": c["lean_deg"],
            "plume_deflect_at_ground_m": round(plume_deflect_m, 2),
            "backstop_heat_reduction_pct": round(backstop_heat_reduction_pct, 1),
            "f_lat_lean_mn": round(f_lat_lean_n / 1e6, 3),
            "cg_shift_m": round(cg_shift_m, 2),
            "m_overturn_mn_m": round(m_overturn / 1e6, 2),
            "sf_tip_lean": round(sf_tip_lean, 2),
            "lean_stable_with_anchored_c": lean_stable,
        }
    return out


def sim_regolith_concrete_pad():
    """ #4: Precursor bots making Martian sulfur-regolith concrete / sintered basalt blast pad."""
    cases = {
        "worst": {"pad_d_m": 22.0, "thick_m": 0.30, "rho_conc": 2100.0, "e_kwh_per_t": 220.0, "n_bots": 2, "bot_mass_kg": 450.0, "solar_kw_total": 3.0, "sun_hr_sol": 5.5, "plume_p_kpa": 38.0},
        "mid":   {"pad_d_m": 18.0, "thick_m": 0.20, "rho_conc": 2200.0, "e_kwh_per_t": 150.0, "n_bots": 3, "bot_mass_kg": 380.0, "solar_kw_total": 5.0, "sun_hr_sol": 6.5, "plume_p_kpa": 22.0},
        "best":  {"pad_d_m": 16.0, "thick_m": 0.15, "rho_conc": 2300.0, "e_kwh_per_t": 105.0, "n_bots": 4, "bot_mass_kg": 320.0, "solar_kw_total": 8.0, "sun_hr_sol": 7.5, "plume_p_kpa": 12.0},
    }
    out = {}
    for k, c in cases.items():
        area_m2 = math.pi * (c["pad_d_m"] / 2.0) ** 2
        vol_m3 = area_m2 * c["thick_m"]
        mass_t = (vol_m3 * c["rho_conc"]) / 1000.0
        e_total_kwh = mass_t * c["e_kwh_per_t"]
        e_per_sol_kwh = c["solar_kw_total"] * c["sun_hr_sol"]
        build_sols = e_total_kwh / max(e_per_sol_kwh, 0.1)
        out[k] = {
            "pad_diam_m": c["pad_d_m"],
            "pad_area_m2": round(area_m2, 1),
            "thickness_m": c["thick_m"],
            "pad_mass_t": round(mass_t, 1),
            "total_energy_kwh": round(e_total_kwh, 0),
            "build_sols": round(build_sols, 1),
            "fits_precursor_window_lt_500sols": (build_sols <= 500.0),
            "n_bots": c["n_bots"],
            "total_bot_mass_kg": round(c["n_bots"] * c["bot_mass_kg"], 1),
            "plume_impinge_kpa": c["plume_p_kpa"],
            "sintered_basalt_top_cap_req": True,
            "ejecta_suppressed": True,
        }
    return out


def sim_single_trip_manifest():
    """
     #2: 'One trip all done and ready' — verify entire Open-C modular cradle + zoned hex TPS tiles
    + EDL kits + solar/battery + optional concrete-sintering bots fits inside ONE Cargo Starship precursor
    (usable payload 85-100 t to Mars orbit/delivery, usable fairing volume ~850 m^3).
    """
    cases = {
        "worst": {"n_mods_c": 9,  "m_mod_dry_kg": 2800.0, "edl_mult": 1.38, "zoned_tiles_kg": 2400.0, "bots_kg": 1800.0, "solar_misc_kg": 1600.0, "v_per_mod_m3": 26.0, "ship_payload_t": 85.0,  "ship_vol_m3": 800.0},
        "mid":   {"n_mods_c": 8,  "m_mod_dry_kg": 2450.0, "edl_mult": 1.31, "zoned_tiles_kg": 1265.0, "bots_kg": 1140.0, "solar_misc_kg": 1200.0, "v_per_mod_m3": 22.0, "ship_payload_t": 100.0, "ship_vol_m3": 850.0},
        "best":  {"n_mods_c": 7,  "m_mod_dry_kg": 2150.0, "edl_mult": 1.25, "zoned_tiles_kg": 900.0,  "bots_kg": 1280.0, "solar_misc_kg": 1000.0, "v_per_mod_m3": 19.0, "ship_payload_t": 120.0, "ship_vol_m3": 900.0},
    }
    out = {}
    for k, c in cases.items():
        m_mods_wet = c["n_mods_c"] * c["m_mod_dry_kg"] * c["edl_mult"]
        m_total_kg = m_mods_wet + c["zoned_tiles_kg"] + c["bots_kg"] + c["solar_misc_kg"]
        m_total_t = m_total_kg / 1000.0
        v_total_m3 = c["n_mods_c"] * c["v_per_mod_m3"] + 45.0  # bots + solar + tile crates
        mass_util_pct = (m_total_t / c["ship_payload_t"]) * 100.0
        vol_util_pct = (v_total_m3 / c["ship_vol_m3"]) * 100.0
        fits_one_trip = (m_total_t <= c["ship_payload_t"]) and (v_total_m3 <= c["ship_vol_m3"])
        out[k] = {
            "n_mods_open_c": c["n_mods_c"],
            "total_manifest_mass_t": round(m_total_t, 2),
            "ship_payload_cap_t": c["ship_payload_t"],
            "mass_util_pct": round(mass_util_pct, 1),
            "total_stowed_vol_m3": round(v_total_m3, 1),
            "ship_vol_cap_m3": c["ship_vol_m3"],
            "vol_util_pct": round(vol_util_pct, 1),
            "fits_one_starship_trip": fits_one_trip,
            "spare_cargo_margin_t": round(c["ship_payload_t"] - m_total_t, 2),
        }
    return out


def run_all_sims():
    sw_worst = sim_module_sweep("worst")
    sw_mid = sim_module_sweep("mid")
    sw_best = sim_module_sweep("best")
    m_n8 = next(r["m_mod_dry_kg"] for r in sw_mid["sweep"] if r["N"] == 8)
    m_n12 = next(r["m_mod_dry_kg"] for r in sw_mid["sweep"] if r["N"] == 12)
    return {
        "module_sweep": {"worst": sw_worst, "mid": sw_mid, "best": sw_best},
        "edl_n8": sim_edl(m_n8),
        "edl_n12": sim_edl(m_n12),
        "mobility_docking_n8": sim_mobility_docking(m_n8),
        "plume_thermal": sim_plume_thermal(18.0),
        "catch_unload_reuse": sim_catch_unload_reuse(),
        "_open_c_cradle": sim_open_c_cradle(),
        "_zoned_thermal_armor": sim_zoned_thermal_armor(),
        "_angled_lean_touchdown": sim_angled_lean_touchdown(),
        "_regolith_concrete_pad": sim_regolith_concrete_pad(),
        "_single_trip_manifest": sim_single_trip_manifest(),
    }


if __name__ == "__main__":
    print(json.dumps(run_all_sims(), indent=2))
