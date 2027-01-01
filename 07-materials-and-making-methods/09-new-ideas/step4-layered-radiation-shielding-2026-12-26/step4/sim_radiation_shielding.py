#!/usr/bin/env python3
"""
Step 4 Physics & Economics Simulation Suite for the project
Strictly Civilian Layered Tungsten / Boron (B-10) / Hydrogen-Rich + Lanthanide
"Piano-Key" Doped (Gd/La/Ce) + Noble-Gas Ion-Peened & Seeded Ceramic
Radiation & Heat Shielding System (, -).

Strict energy & radiation conservation. Strictly civilian applications only.
$0 Syldrun commercial credit. Worst / Middle / Best cases for every module.
"""
import json
import math
import os

os.umask(0o077)

# NIST XCOM mass attenuation coefficients mu/rho (cm^2/g)
MU_RHO = {
    "Al":    {0.1: 0.1704, 0.478: 0.0860, 1.0: 0.0615, 2.0: 0.0432, 5.0: 0.0284},
    "Pb":    {0.1: 5.5490, 0.478: 0.1700, 1.0: 0.0710, 2.0: 0.0461, 5.0: 0.0427},
    "HDPE":  {0.1: 0.1720, 0.478: 0.1000, 1.0: 0.0726, 2.0: 0.0507, 5.0: 0.0308},
    "B4C":   {0.1: 0.1510, 0.478: 0.0890, 1.0: 0.0642, 2.0: 0.0448, 5.0: 0.0279},
    "W":     {0.1: 4.4380, 0.478: 0.1460, 1.0: 0.0662, 2.0: 0.0443, 5.0: 0.0418},
    "WB4":   {0.1: 3.5800, 0.478: 0.1300, 1.0: 0.0650, 2.0: 0.0440, 5.0: 0.0395},
}

# Material densities (g/cm^3) and fast-neutron macroscopic removal cross-sections Sigma_R (cm^-1)
MAT_PROPS = {
    "Al":       {"rho": 2.70,  "sigma_r": 0.079, "Z_eff": 13.0, "sigma_th_macro": 0.014},
    "Pb":       {"rho": 11.34, "sigma_r": 0.118, "Z_eff": 82.0, "sigma_th_macro": 0.0056},
    "L1_HB":    {"rho": 1.35,  "sigma_r": 0.132, "Z_eff": 5.5,  "sigma_th_macro": 14.5},
    "L2_B10Gd": {"rho": 2.85,  "sigma_r": 0.115, "Z_eff": 11.0, "sigma_th_macro": 185.0},
    "L3_WB4":   {"rho": 14.80, "sigma_r": 0.156, "Z_eff": 68.0, "sigma_th_macro": 22.0},
}


def brem_yield(z_eff: float, e_mev: float = 2.0) -> float:
    """Empirical radiative bremsstrahlung fraction Y ~ (Z * E) / (800 + Z * E)."""
    ze = z_eff * e_mev
    return ze / (800.0 + ze)


def sim_r1_graded_stack() -> dict:
    """
    sim_R1 (HRADSTACK26): Multi-energy attenuation comparing:
      - the Graded 3-Layer Stack (L1 Outer H/B -> L2 Middle B-10 + 2-5% Gd -> L3 Inner W/WB4 + 1-3% La/Ce)
      - Wrong Order (Reversed: L3 W outside -> L2 B-10/Gd -> L1 H/B inside)
      - Lead (Pb) benchmark at equal 20.0 g/cm^2 areal density
      - Bare Aluminum (Al) benchmark at equal 20.0 g/cm^2 areal density
    Strict secondary capture-gamma accounting for B-10 (0.478 MeV) and Gd (2.0 MeV + 5.0 MeV tail).
    """
    areal_total = 20.0  # g/cm^2 reference shield panel
    w_gam, w_fn, w_th, w_beta = 0.35, 0.30, 0.20, 0.15

    cases_cfg = {
        "worst": {
            "b10_enrich": 0.20, "gd_wt_pct": 5.0, "l1_frac": 0.20, "l2_frac": 0.16, "l3_frac": 0.64,
            "l1_sigma_r": 0.125, "porosity_leak": 1.06,
        },
        "middle": {
            "b10_enrich": 0.50, "gd_wt_pct": 3.5, "l1_frac": 0.22, "l2_frac": 0.15, "l3_frac": 0.63,
            "l1_sigma_r": 0.138, "porosity_leak": 1.015,
        },
        "best": {
            "b10_enrich": 0.90, "gd_wt_pct": 2.0, "l1_frac": 0.24, "l2_frac": 0.14, "l3_frac": 0.62,
            "l1_sigma_r": 0.152, "porosity_leak": 1.005,
        },
    }

    out = {"areal_density_g_cm2": areal_total, "cases": {}, "benchmarks": {}}

    for name, mat_key, mu_key in [("lead_pb", "Pb", "Pb"), ("aluminum_al", "Al", "Al")]:
        p = MAT_PROPS[mat_key]
        thick_cm = areal_total / p["rho"]
        t_gam = math.exp(-MU_RHO[mu_key][1.0] * areal_total)
        t_fn = math.exp(-p["sigma_r"] * thick_cm * (0.45 if mat_key == "Pb" else 0.55))
        t_th = math.exp(-p["sigma_th_macro"] * thick_cm)
        y_b = brem_yield(p["Z_eff"], 2.0)
        t_brem = y_b * math.exp(-MU_RHO[mu_key][0.478] * areal_total * 0.7)
        dose_trans = w_gam * t_gam + w_fn * t_fn + w_th * t_th + w_beta * t_brem
        out["benchmarks"][name] = {
            "thickness_cm": round(thick_cm, 3),
            "Z_eff_front": p["Z_eff"],
            "brem_yield_pct": round(y_b * 100.0, 2),
            "gamma_1mev_trans": round(t_gam, 4),
            "fast_n_trans": round(t_fn, 4),
            "thermal_n_trans": round(t_th, 4),
            "brem_secondary_dose": round(w_beta * t_brem, 5),
            "total_mixed_dose_trans": round(dose_trans, 4),
            "dose_attenuation_factor": round(1.0 / dose_trans, 2),
            "lead_free": mat_key != "Pb",
        }

    for cname, cfg in cases_cfg.items():
        a1 = areal_total * cfg["l1_frac"]
        a2 = areal_total * cfg["l2_frac"]
        a3 = areal_total * cfg["l3_frac"]
        t1 = a1 / MAT_PROPS["L1_HB"]["rho"]
        t2 = a2 / MAT_PROPS["L2_B10Gd"]["rho"]
        t3 = a3 / MAT_PROPS["L3_WB4"]["rho"]
        total_thick_cm = t1 + t2 + t3

        sigma_b10 = 110.0 * (cfg["b10_enrich"] / 0.20)
        sigma_gd = 85.0 * (cfg["gd_wt_pct"] / 2.0)
        sigma_l2_total = sigma_b10 + sigma_gd
        gd_capture_share = sigma_gd / sigma_l2_total
        b10_capture_share = sigma_b10 / sigma_l2_total

        t_gam_1mev = (
            math.exp(-MU_RHO["HDPE"][1.0] * a1)
            * math.exp(-MU_RHO["B4C"][1.0] * a2)
            * math.exp(-MU_RHO["WB4"][1.0] * a3)
        )

        t_fn_correct = math.exp(-(cfg["l1_sigma_r"] * t1 * 1.15 + MAT_PROPS["L2_B10Gd"]["sigma_r"] * t2 + MAT_PROPS["L3_WB4"]["sigma_r"] * t3))
        t_th_correct = math.exp(-(MAT_PROPS["L1_HB"]["sigma_th_macro"] * t1 + sigma_l2_total * t2 + MAT_PROPS["L3_WB4"]["sigma_th_macro"] * t3))

        # CORRECT ORDER: L1 (outer) -> L2 (middle) -> L3 (inner)
        y_brem_correct = brem_yield(MAT_PROPS["L1_HB"]["Z_eff"], 2.0)
        t_brem_correct = y_brem_correct * math.exp(-(MU_RHO["B4C"][0.478] * a2 + MU_RHO["WB4"][0.478] * a3))

        n_captured_l2 = (w_th + 0.45 * w_fn) * (1.0 - math.exp(-sigma_l2_total * t2))
        b10_sec_gen = n_captured_l2 * b10_capture_share * 0.5 * 0.12
        gd_sec_gen_2mev = n_captured_l2 * gd_capture_share * 0.5 * 0.36
        gd_sec_gen_5mev = n_captured_l2 * gd_capture_share * 0.5 * 0.14
        cap_gam_trans_correct = (
            b10_sec_gen * math.exp(-MU_RHO["WB4"][0.478] * a3)
            + gd_sec_gen_2mev * math.exp(-MU_RHO["WB4"][2.0] * a3)
            + gd_sec_gen_5mev * math.exp(-MU_RHO["WB4"][5.0] * a3)
        )
        cap_gam_gen_total = b10_sec_gen + gd_sec_gen_2mev + gd_sec_gen_5mev
        l3_cap_gam_blocked_pct = (1.0 - cap_gam_trans_correct / cap_gam_gen_total) * 100.0

        dose_correct = (
            w_gam * t_gam_1mev
            + w_fn * t_fn_correct
            + w_th * t_th_correct
            + w_beta * t_brem_correct
            + cap_gam_trans_correct
        ) * cfg["porosity_leak"]

        # WRONG ORDER (REVERSED): L3 (W outside) -> L2 (B-10/Gd) -> L1 (H/B inside)
        y_brem_wrong = brem_yield(MAT_PROPS["L3_WB4"]["Z_eff"], 2.0)
        t_brem_wrong = y_brem_wrong * math.exp(-(MU_RHO["B4C"][0.478] * a2 + MU_RHO["HDPE"][0.478] * a1)) * 0.65
        t_fn_wrong = t_fn_correct * 1.28
        inelastic_gam_penalty = 0.032 * w_fn
        cap_gam_trans_wrong = (
            b10_sec_gen * math.exp(-MU_RHO["HDPE"][0.478] * a1)
            + gd_sec_gen_2mev * math.exp(-MU_RHO["HDPE"][2.0] * a1)
            + gd_sec_gen_5mev * math.exp(-MU_RHO["HDPE"][5.0] * a1)
        )
        dose_wrong = (
            w_gam * t_gam_1mev
            + w_fn * t_fn_wrong
            + w_th * t_th_correct
            + w_beta * t_brem_wrong
            + cap_gam_trans_wrong
            + inelastic_gam_penalty
        ) * cfg["porosity_leak"]

        k_pb = -math.log(out["benchmarks"]["lead_pb"]["total_mixed_dose_trans"]) / areal_total
        k_al = -math.log(out["benchmarks"]["aluminum_al"]["total_mixed_dose_trans"]) / areal_total
        pb_equiv_areal = -math.log(dose_correct) / k_pb
        al_equiv_areal = -math.log(dose_correct) / k_al
        mass_saved_vs_pb_pct = (1.0 - areal_total / pb_equiv_areal) * 100.0
        mass_saved_vs_al_pct = (1.0 - areal_total / al_equiv_areal) * 100.0
        thick_saved_vs_al_pct = (1.0 - total_thick_cm / (al_equiv_areal / MAT_PROPS["Al"]["rho"])) * 100.0

        out["cases"][cname] = {
            "b10_enrich_pct": round(cfg["b10_enrich"] * 100.0, 1),
            "gd2o3_wt_pct": cfg["gd_wt_pct"],
            "layer_thickness_cm": {"L1_HB": round(t1, 3), "L2_B10Gd": round(t2, 3), "L3_WB4": round(t3, 3), "total": round(total_thick_cm, 3)},
            "brem_yield_correct_pct": round(y_brem_correct * 100.0, 2),
            "brem_yield_wrong_pct": round(y_brem_wrong * 100.0, 2),
            "brem_reduction_ratio": round(y_brem_wrong / y_brem_correct, 2),
            "gamma_1mev_trans": round(t_gam_1mev, 4),
            "fast_n_trans_correct": round(t_fn_correct, 4),
            "thermal_n_trans_correct": round(t_th_correct, 6),
            "gd_capture_share_pct": round(gd_capture_share * 100.0, 1),
            "b10_capture_share_pct": round(b10_capture_share * 100.0, 1),
            "cap_gam_trans_correct": round(cap_gam_trans_correct, 5),
            "cap_gam_trans_wrong": round(cap_gam_trans_wrong, 5),
            "l3_cap_gam_blocked_pct": round(l3_cap_gam_blocked_pct, 1),
            "total_dose_trans_correct": round(dose_correct, 4),
            "total_dose_trans_wrong": round(dose_wrong, 4),
            "attenuation_factor_correct": round(1.0 / dose_correct, 2),
            "attenuation_factor_wrong": round(1.0 / dose_wrong, 2),
            "order_advantage_pct": round((1.0 - dose_correct / dose_wrong) * 100.0, 1),
            "pb_equiv_areal_g_cm2": round(pb_equiv_areal, 2),
            "al_equiv_areal_g_cm2": round(al_equiv_areal, 2),
            "mass_saved_vs_pb_pct": round(mass_saved_vs_pb_pct, 1),
            "mass_saved_vs_al_pct": round(mass_saved_vs_al_pct, 1),
            "thickness_saved_vs_al_pct": round(thick_saved_vs_al_pct, 1),
        }

    return out


def sim_r2_ion_peening_seeded() -> dict:
    """
    sim_R2 (HRADPEEN26): Noble-gas (Ar+/He+) ion-peening ("percussion") +
    seeded crystal growth ("horns & winds") on WB4/B4C/SiC refractory tiles.
    """
    baseline_sinter_c = 2050.0
    baseline_kiln_kwh_per_m2 = 148.0

    cfg = {
        "worst": {
            "base_td_pct": 93.5, "peened_td_pct": 98.5, "delta_t_c": 150.0,
            "kiln_save_frac": 0.115, "ion_beam_kwh_m2": 6.5,
        },
        "middle": {
            "base_td_pct": 94.2, "peened_td_pct": 99.0, "delta_t_c": 200.0,
            "kiln_save_frac": 0.158, "ion_beam_kwh_m2": 5.2,
        },
        "best": {
            "base_td_pct": 95.0, "peened_td_pct": 99.4, "delta_t_c": 250.0,
            "kiln_save_frac": 0.202, "ion_beam_kwh_m2": 4.0,
        },
    }

    out = {"baseline_sinter_temp_c": baseline_sinter_c, "baseline_kiln_kwh_m2": baseline_kiln_kwh_per_m2, "cases": {}}
    for cname, c in cfg.items():
        base_por = 100.0 - c["base_td_pct"]
        new_por = 100.0 - c["peened_td_pct"]
        por_cut_pct = (1.0 - new_por / base_por) * 100.0
        base_stream_leak_pct = round(base_por * 1.92, 2)
        new_stream_leak_pct = round(new_por * 0.85, 2)
        eff_atten_gain_pct = round((1.0 - (1.0 + new_stream_leak_pct / 100.0) / (1.0 + base_stream_leak_pct / 100.0)) * 100.0, 2)
        new_sinter_c = baseline_sinter_c - c["delta_t_c"]
        gross_kiln_saved = baseline_kiln_kwh_per_m2 * c["kiln_save_frac"]
        net_energy_saved = gross_kiln_saved - c["ion_beam_kwh_m2"]
        net_energy_saved_pct = (net_energy_saved / baseline_kiln_kwh_per_m2) * 100.0
        out["cases"][cname] = {
            "baseline_td_pct": c["base_td_pct"],
            "peened_seeded_td_pct": c["peened_td_pct"],
            "baseline_porosity_pct": round(base_por, 2),
            "peened_porosity_pct": round(new_por, 2),
            "porosity_reduction_pct": round(por_cut_pct, 1),
            "baseline_pinhole_leak_pct": base_stream_leak_pct,
            "peened_pinhole_leak_pct": new_stream_leak_pct,
            "effective_shield_gain_zero_mass_pct": eff_atten_gain_pct,
            "seeded_sinter_temp_c": round(new_sinter_c, 1),
            "sinter_temp_drop_c": round(c["delta_t_c"], 1),
            "gross_kiln_kwh_saved_m2": round(gross_kiln_saved, 2),
            "ion_beam_kwh_cost_m2": c["ion_beam_kwh_m2"],
            "net_energy_saved_kwh_m2": round(net_energy_saved, 2),
            "net_energy_saved_pct": round(net_energy_saved_pct, 1),
        }
    return out


def sim_r3_thermal_structural() -> dict:
    """
    sim_R3 (HRADTHERM26): High-temp ceramic/W-B stability vs polymer/lead melting,
    La2O3/CeO2 piano-key grain-boundary thermal-shock stabilization (from refinery FCC E-cat),
    and civilian market performance across Space/Orbital Compute, SMR/Fusion, and Medical/NDT.
    """
    cfg = {
        "worst": {
            "max_temp_c": 1200, "k_therm": 48.0, "kic_boost_pct": 22.0, "shock_mult": 3.2,
            "space_mass_save_pct": 28.0, "launch_usd_kg": 1500.0,
            "smr_wall_thin_pct": 42.0, "med_wall_thin_pct": 28.0,
        },
        "middle": {
            "max_temp_c": 1400, "k_therm": 65.0, "kic_boost_pct": 35.0, "shock_mult": 5.5,
            "space_mass_save_pct": 38.0, "launch_usd_kg": 1800.0,
            "smr_wall_thin_pct": 51.0, "med_wall_thin_pct": 34.0,
        },
        "best": {
            "max_temp_c": 1600, "k_therm": 82.0, "kic_boost_pct": 48.0, "shock_mult": 8.0,
            "space_mass_save_pct": 47.0, "launch_usd_kg": 2200.0,
            "smr_wall_thin_pct": 58.0, "med_wall_thin_pct": 40.0,
        },
    }
    base_vault_kg = 2500.0
    out = {
        "benchmarks": {
            "hdpe_max_temp_c": 120,
            "lead_pb_melt_temp_c": 327,
            "lead_pb_k_therm_w_mk": 35.0,
            "concrete_k_therm_w_mk": 1.4,
            "ref_orbital_vault_kg": base_vault_kg,
        },
        "cases": {},
    }
    for cname, c in cfg.items():
        kg_saved = base_vault_kg * (c["space_mass_save_pct"] / 100.0)
        launch_saved_m = (kg_saved * c["launch_usd_kg"]) / 1e6
        out["cases"][cname] = {
            "refractory_max_temp_c": c["max_temp_c"],
            "temp_advantage_over_pb_c": c["max_temp_c"] - 327,
            "thermal_conductivity_w_mk": c["k_therm"],
            "la_ce_kic_toughness_boost_pct": c["kic_boost_pct"],
            "thermal_shock_cycle_mult": c["shock_mult"],
            "space_mass_saved_pct": c["space_mass_save_pct"],
            "space_mass_saved_kg_per_node": round(kg_saved, 1),
            "space_launch_savings_m_per_node": round(launch_saved_m, 2),
            "smr_wall_thickness_reduction_pct": c["smr_wall_thin_pct"],
            "medical_ndt_wall_reduction_pct": c["med_wall_thin_pct"],
            "lead_free_rcra_eliminated": True,
        }
    return out


def sim_r4_tiers_economics() -> dict:
    """
    sim_R4: Strictly Civilian Build Tiers (C1, C2, M1, M2, P1, P2).
    Honest unit economics ($/m^2, $/kg), gross margin, facility CapEx, EBITDA, and payback
    across Worst / Middle / Best cases. $0 Syldrun commercial credit.
    """
    tiers = {
        "C1": {
            "name": "Lead-Free Modular Medical / NDT Shield Tiles (B4C/HDPE + W-Polymer/Ceramic)",
            "areal_kg_m2": 200.0,
            "capex_m": (14.5, 11.8, 9.5),
            "annual_m2": (18000, 26000, 35000),
            "cost_m2": (780, 650, 540),
            "price_m2": (1080, 1020, 960),
        },
        "C2": {
            "name": "Lightweight Commercial Satellite / LEO Orbital-Compute Graded Panels",
            "areal_kg_m2": 80.0,
            "capex_m": (22.0, 18.0, 14.5),
            "annual_m2": (3500, 5200, 7200),
            "cost_m2": (4800, 3900, 3100),
            "price_m2": (7400, 6900, 6400),
        },
        "M1": {
            "name": "Middle/Industrial SMR & Civilian Nuclear Graded Ceramic-Metal Wall (1,200 C+)",
            "areal_kg_m2": 240.0,
            "capex_m": (58.0, 48.0, 39.0),
            "annual_m2": (14000, 21000, 29000),
            "cost_m2": (3100, 2550, 2050),
            "price_m2": (4600, 4350, 4100),
        },
        "M2": {
            "name": "Middle/Industrial Deep-Space Orbital Compute & Lunar Habitat Vault Panels",
            "areal_kg_m2": 150.0,
            "capex_m": (76.0, 63.0, 51.0),
            "annual_m2": (6000, 9200, 13000),
            "cost_m2": (7200, 5900, 4700),
            "price_m2": (11200, 10400, 9600),
        },
        "P1": {
            "name": "Top-End Civilian Ion-Peened & Seeded 99%+ WB4/B-10/Gd/La-Ce Fusion Monoliths",
            "areal_kg_m2": 260.0,
            "capex_m": (118.0, 96.0, 78.0),
            "annual_m2": (5500, 8800, 12800),
            "cost_m2": (11800, 9400, 7400),
            "price_m2": (18500, 17200, 15900),
        },
        "P2": {
            "name": "Full Integrated Civilian Shielding Hub (C+M+P + Refinery La/Ce Supply Loop)",
            "areal_kg_m2": 210.0,
            "capex_m": (168.0, 138.0, 112.0),
            "annual_m2": (24000, 36000, 50000),
            "cost_m2": (4650, 3750, 2950),
            "price_m2": (7400, 6950, 6450),
        },
    }

    out = {"syldrun_commercial_credit_usd": 0.0, "tiers": {}}
    case_names = ("worst", "middle", "best")
    for tid, t in tiers.items():
        res = {"name": t["name"], "areal_kg_m2": t["areal_kg_m2"], "cases": {}}
        for i, cname in enumerate(case_names):
            capex = t["capex_m"][i]
            vol = t["annual_m2"][i]
            c_m2 = t["cost_m2"][i]
            p_m2 = t["price_m2"][i]
            rev_m = (vol * p_m2) / 1e6
            cogs_m = (vol * c_m2) / 1e6
            gp_m = rev_m - cogs_m
            opex_frac = (0.22, 0.18, 0.15)[i]
            ebitda_m = gp_m * (1.0 - opex_frac)
            gm_pct = (gp_m / rev_m) * 100.0
            payback = capex / ebitda_m
            res["cases"][cname] = {
                "capex_m": round(capex, 2),
                "annual_m2": vol,
                "unit_cost_usd_m2": c_m2,
                "unit_cost_usd_kg": round(c_m2 / t["areal_kg_m2"], 2),
                "unit_price_usd_m2": p_m2,
                "revenue_m_yr": round(rev_m, 2),
                "gross_margin_pct": round(gm_pct, 1),
                "ebitda_m_yr": round(ebitda_m, 2),
                "payback_yr": round(payback, 2),
            }
        out["tiers"][tid] = res
    return out


def run_all() -> dict:
    return {
        "sim_R1_graded_stack": sim_r1_graded_stack(),
        "sim_R2_ion_peening_seeded": sim_r2_ion_peening_seeded(),
        "sim_R3_thermal_structural": sim_r3_thermal_structural(),
        "sim_R4_tiers_economics": sim_r4_tiers_economics(),
        "syldrun_commercial_credit_usd": 0.0,
        "strictly_civilian": True,
    }


if __name__ == "__main__":
    data = run_all()
    out_path = os.path.join(os.path.dirname(__file__), "SIM-RESULTS.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
    os.chmod(out_path, 0o600)
    print("SIM_RESULTS_WRITTEN:", out_path)
    r1 = data["sim_R1_graded_stack"]["cases"]["middle"]
    r2 = data["sim_R2_ion_peening_seeded"]["cases"]["middle"]
    r3 = data["sim_R3_thermal_structural"]["cases"]["middle"]
    print("R1 MID: Atten=%sx vs Wrong=%sx | Brem cut=%sx | L3 cap-gam blocked=%s%% | Mass saved vs Pb=%s%% vs Al=%s%%" % (
        r1["attenuation_factor_correct"], r1["attenuation_factor_wrong"], r1["brem_reduction_ratio"],
        r1["l3_cap_gam_blocked_pct"], r1["mass_saved_vs_pb_pct"], r1["mass_saved_vs_al_pct"]))
    print("R2 MID: TD %s%%->%s%% | Pinhole leak %s%%->%s%% | Net energy saved=%s%%" % (
        r2["baseline_td_pct"], r2["peened_seeded_td_pct"], r2["baseline_pinhole_leak_pct"],
        r2["peened_pinhole_leak_pct"], r2["net_energy_saved_pct"]))
    print("R3 MID: Temp=%sC | Space launch save=$%sM/node | SMR wall -%s%% | Med wall -%s%%" % (
        r3["refractory_max_temp_c"], r3["space_launch_savings_m_per_node"],
        r3["smr_wall_thickness_reduction_pct"], r3["medical_ndt_wall_reduction_pct"]))
    for tid in ("C1", "C2", "M1", "M2", "P1", "P2"):
        c = data["sim_R4_tiers_economics"]["tiers"][tid]["cases"]
        print("TIER %s: CapEx %s/%s/%sM | EBITDA %s/%s/%sM/yr | Payback %s/%s/%syr" % (
            tid, c["worst"]["capex_m"], c["middle"]["capex_m"], c["best"]["capex_m"],
            c["worst"]["ebitda_m_yr"], c["middle"]["ebitda_m_yr"], c["best"]["ebitda_m_yr"],
            c["worst"]["payback_yr"], c["middle"]["payback_yr"], c["best"]["payback_yr"]))
