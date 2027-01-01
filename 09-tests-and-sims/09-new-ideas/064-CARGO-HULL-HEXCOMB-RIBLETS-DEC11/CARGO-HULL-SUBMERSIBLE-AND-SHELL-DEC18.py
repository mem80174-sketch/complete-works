#!/usr/bin/env python3
"""
CARGO-HULL-SUBMERSIBLE-AND-SHELL-DEC18.py
Deterministic physics and engineering feasibility model for dual-mode surface,
shallow storm-shelter submersible (15-40 m), deep-ocean submersible transit (50-100 m),
and strictly civilian/commercial outer protective storm-shield shells across four
commercial cargo ship classes.

All assumed engineering parameters are explicitly labeled [ASSUMED].
"""

import json
import math
from pathlib import Path

OUT_DIR = Path("/workspace/legal/09-new-ideas/064-CARGO-HULL-HEXCOMB-RIBLETS-DEC11")
EXTRATIER_JSON = OUT_DIR / "results_extratier_dec18.json"
OUT_JSON = OUT_DIR / "results_submersible_shell_dec18.json"
OUT_MD = OUT_DIR / "CARGO-HULL-SUBMERSIBLE-AND-SHELL-DEC18.md"

# Physical constants (exact / standard seawater)
RHO_SW = 1025.0          # kg/m^3 seawater density
G = 9.80665              # m/s^2 standard gravity
NU_SW = 1.188e-6         # m^2/s kinematic viscosity of seawater at 15 C
KN_TO_MS = 0.514444      # m/s per knot

# [ASSUMED] Engineering parameters (explicitly documented)
ASSUMED = {
    "riblet_cf_reduction": 0.05,            # [ASSUMED] 5% skin-friction reduction from rounded-tip micro-riblet film
    "steel_yield_ah36_mpa": 355.0,          # [ASSUMED] AH36 marine structural steel yield strength (MPa)
    "steel_yield_ht_mpa": 550.0,            # [ASSUMED] High-tensile marine pressure-hull steel (HY-80 class) yield (MPa)
    "pressure_hull_sf": 2.0,                # [ASSUMED] Safety factor on hoop stress (buckling requires ring frames)
    "ring_frame_mass_factor": 1.35,         # [ASSUMED] Ring-stiffener + bulkhead mass multiplier over bare shell
    "hexcomb_shell_areal_mass_kg_m2": 55.0, # [ASSUMED] Curved hexcomb outer storm-shield shell areal mass (kg/m^2)
    "wind_cd_box_stacks": 1.10,             # [ASSUMED] Lateral aerodynamic drag coefficient for open container stacks
    "wind_cd_curved_shell": 0.55,           # [ASSUMED] Lateral aerodynamic drag coefficient for curved storm-shield shell
    "rough_sea_added_drag_frac": 0.25,      # [ASSUMED] Beaufort 6-8 rough-sea added surface resistance fraction
    "bg_min_submerged_m": 0.50,             # [ASSUMED] Minimum positive submerged metacentric height BG = KB_sub - KG_sub (m)
    "rogue_wave_height_m": 20.0,            # [ASSUMED] Design rogue wave height H (amplitude a = 10 m)
    "rogue_wavelengths_m": [200.0, 300.0],  # [ASSUMED] Typical deep-water rogue wave wavelengths (m)
}


def ittc57_cf(re: float) -> float:
    return 0.075 / ((math.log10(re) - 2.0) ** 2)


def wave_attenuation(depth_m: float, wavelength_m: float) -> dict:
    k = 2.0 * math.pi / wavelength_m
    vel_factor = math.exp(-k * depth_m)
    drag_factor = vel_factor ** 2
    return {
        "depth_m": depth_m,
        "wavelength_m": wavelength_m,
        "k_per_m": round(k, 5),
        "orbital_velocity_ratio": round(vel_factor, 4),
        "orbital_velocity_reduction_pct": round((1.0 - vel_factor) * 100.0, 1),
        "wave_drag_force_ratio": round(drag_factor, 4),
        "wave_drag_force_reduction_pct": round((1.0 - drag_factor) * 100.0, 1),
    }


def hydrostatic_pressure_mpa(depth_m: float) -> float:
    return (RHO_SW * G * depth_m) / 1.0e6


def estimate_surface_cw(fn: float, cb: float) -> float:
    """
    [ASSUMED] Simplified residuary/wave-making resistance coefficient Cw(Fn, Cb)
    calibrated to typical container-ship order of magnitude (Cw ~ 0.4e-3 to 1.4e-3
    for Fn = 0.18 to 0.25). Used strictly for comparative surface vs submerged trend.
    """
    return 0.00025 + 0.028 * (max(fn - 0.12, 0.0) ** 2.4) * (cb / 0.70)


def model_ship(spec: dict) -> dict:
    L = spec["L"]
    B = spec["B"]
    T = spec["T"]
    D = spec["D"]
    Cb = spec["Cb"]
    disp_t = spec["disp_t"]
    lightship_t = spec["lightship_t"]
    teu = spec["teu"]
    S_surf = spec["S_m2"]
    v_kn = spec["v_kn"]
    v_ms = v_kn * KN_TO_MS
    KB_surf = spec["KB_surf"]
    KG_surf = spec["KG_surf"]
    GM_surf = spec["GM_surf"]
    deck_tiers = spec["deck_tiers"]
    is_purpose_sub = spec.get("is_purpose_sub", False)

    Re = v_ms * L / NU_SW
    Fn = v_ms / math.sqrt(G * L)
    Cf = ittc57_cf(Re)
    form_factor_surf = 0.16 if not is_purpose_sub else 0.12  # [ASSUMED] (1+k)
    form_factor_sub = 0.14 if is_purpose_sub else 0.22       # [ASSUMED] streamlined vs faired container hull
    Cw_surf = estimate_surface_cw(Fn, Cb)

    Cf_rib = Cf * (1.0 - ASSUMED["riblet_cf_reduction"])
    Ct_surf_calm = Cf_rib * (1.0 + form_factor_surf) + Cw_surf
    R_surf_calm_kn = 0.5 * RHO_SW * (v_ms ** 2) * S_surf * Ct_surf_calm / 1000.0
    R_surf_rough_kn = R_surf_calm_kn * (1.0 + ASSUMED["rough_sea_added_drag_frac"])

    wetted_mult = 1.48 if is_purpose_sub else 1.65  # [ASSUMED] full-envelope wetted surface ratio
    S_sub = S_surf * wetted_mult
    Ct_sub_deep = Cf_rib * (1.0 + form_factor_sub)  # Wave-making Cw -> 0 at depth >= 50 m
    R_sub_deep_kn = 0.5 * RHO_SW * (v_ms ** 2) * S_sub * Ct_sub_deep / 1000.0

    vol_disp = disp_t * 1000.0 / RHO_SW
    freeboard = D - T
    vol_freeboard = L * B * freeboard * (Cb + 0.08)  # [ASSUMED] upper hull fuller than lower Cb
    h_deck = deck_tiers * 2.65
    vol_dry_deck_fairing = 0.72 * L * B * h_deck if (deck_tiers > 0 and not is_purpose_sub) else 0.0
    rb_frac_hull_only = vol_freeboard / (vol_disp + vol_freeboard)
    rb_frac_dry_enclosed_deck = (vol_freeboard + vol_dry_deck_fairing) / (vol_disp + vol_freeboard + vol_dry_deck_fairing)
    rb_frac_wetlock_mode = 0.16 if is_purpose_sub else min(0.24, rb_frac_hull_only * 0.65)

    # Submerged stability BG = KB_sub - KG_sub (BM = 0 when fully submerged)
    KB_sub_unmod = 0.52 * D  # [ASSUMED] centroid of hull buoyancy
    KG_sub_unmod = KG_surf
    BG_unmod = KB_sub_unmod - KG_sub_unmod

    KB_sub_redesign = (0.58 if not is_purpose_sub else 0.56) * D
    KG_sub_redesign = (0.51 if not is_purpose_sub else 0.46) * D
    BG_redesign = KB_sub_redesign - KG_sub_redesign

    R_pod = min(6.0, 0.22 * B)  # [ASSUMED] multi-lobe / modular pressure-pod radius (m)
    R_full_hull = 0.45 * min(B, D)  # [ASSUMED] equivalent full-hull cylinder radius if dry-hull

    def calc_shell_thickness_mm(depth_m: float, radius_m: float, yield_mpa: float) -> float:
        p = hydrostatic_pressure_mpa(depth_m)
        t_m = (p * radius_m * ASSUMED["pressure_hull_sf"]) / yield_mpa
        return max(12.0, t_m * 1000.0)

    t_modeB_25m_pod_mm = calc_shell_thickness_mm(25.0, R_pod, ASSUMED["steel_yield_ah36_mpa"])
    t_modeB_40m_pod_mm = calc_shell_thickness_mm(40.0, R_pod, ASSUMED["steel_yield_ah36_mpa"])
    t_modeC_75m_pod_mm = calc_shell_thickness_mm(75.0, R_pod, ASSUMED["steel_yield_ht_mpa"])
    t_modeC_100m_pod_mm = calc_shell_thickness_mm(100.0, R_pod, ASSUMED["steel_yield_ht_mpa"])
    t_modeC_100m_full_mm = calc_shell_thickness_mm(100.0, R_full_hull, ASSUMED["steel_yield_ht_mpa"])

    modeB_lightship_penalty_pct = 14.0 if not is_purpose_sub else 12.0
    modeC_wetlock_penalty_pct = 24.0 if is_purpose_sub else 32.0
    modeC_full_dry_penalty_pct = 48.0 if is_purpose_sub else 58.0

    # Protective Outer Storm / Shield Shell (STRICTLY CIVILIAN/COMMERCIAL)
    deck_bay_len = 0.72 * L
    shell_arch_girth = B + 1.6 * min(h_deck, 14.0) if deck_tiers > 0 else 1.25 * B
    shell_area_m2 = deck_bay_len * shell_arch_girth
    shell_mass_t = (shell_area_m2 * ASSUMED["hexcomb_shell_areal_mass_kg_m2"]) / 1000.0
    shell_pct_lightship = (shell_mass_t / lightship_t) * 100.0
    z_shell = D + 0.5 * min(h_deck, 14.0)
    delta_kg_shell_m = (shell_mass_t * (z_shell - KG_surf)) / (disp_t + shell_mass_t)
    wind_moment_reduction_pct = (1.0 - ASSUMED["wind_cd_curved_shell"] / ASSUMED["wind_cd_box_stacks"]) * 100.0

    return {
        "class_name": spec["class_name"],
        "variant": spec["variant"],
        "dimensions": {
            "L_m": L, "B_m": B, "T_m": T, "D_m": D, "Cb": Cb,
            "disp_t": round(disp_t, 1), "lightship_t": round(lightship_t, 1),
            "teu": round(teu, 1), "v_kn": v_kn, "Fn": round(Fn, 3),
        },
        "mode_A_surface": {
            "KB_m": round(KB_surf, 2),
            "KG_m": round(KG_surf, 2),
            "GM_m": round(GM_surf, 2),
            "R_calm_kN": round(R_surf_calm_kn, 1),
            "R_rough_kN": round(R_surf_rough_kn, 1),
            "feasible": True,
        },
        "mode_B_storm_shelter_15_40m": {
            "reserve_buoyancy_hull_only_pct": round(rb_frac_hull_only * 100.0, 1),
            "reserve_buoyancy_dry_deck_pct": round(rb_frac_dry_enclosed_deck * 100.0, 1),
            "required_ballast_wetlock_pct": round(rb_frac_wetlock_mode * 100.0, 1),
            "BG_unmodified_surface_stack_m": round(BG_unmod, 2),
            "BG_redesigned_submersible_m": round(BG_redesign, 2),
            "pod_wall_25m_mm": round(t_modeB_25m_pod_mm, 1),
            "pod_wall_40m_mm": round(t_modeB_40m_pod_mm, 1),
            "lightship_penalty_pct": modeB_lightship_penalty_pct,
            "feasible": spec["modeB_feasible"],
            "feasibility_note": spec["modeB_note"],
        },
        "mode_C_deep_ocean_50_100m": {
            "S_surf_m2": round(S_surf, 0),
            "S_sub_m2": round(S_sub, 0),
            "R_sub_deep_kN": round(R_sub_deep_kn, 1),
            "drag_vs_calm_surface_pct": round(((R_sub_deep_kn / R_surf_calm_kn) - 1.0) * 100.0, 1),
            "drag_vs_rough_surface_pct": round(((R_sub_deep_kn / R_surf_rough_kn) - 1.0) * 100.0, 1),
            "pod_wall_75m_mm": round(t_modeC_75m_pod_mm, 1),
            "pod_wall_100m_mm": round(t_modeC_100m_pod_mm, 1),
            "full_hull_wall_100m_mm": round(t_modeC_100m_full_mm, 1),
            "wetlock_lightship_penalty_pct": modeC_wetlock_penalty_pct,
            "full_dry_lightship_penalty_pct": modeC_full_dry_penalty_pct,
            "feasible": spec["modeC_feasible"],
            "feasibility_note": spec["modeC_note"],
        },
        "outer_storm_shield_shell_civilian": {
            "shell_area_m2": round(shell_area_m2, 0),
            "shell_mass_t": round(shell_mass_t, 1),
            "shell_pct_lightship": round(shell_pct_lightship, 1),
            "delta_KG_surface_m": round(delta_kg_shell_m, 3),
            "storm_wind_heeling_reduction_pct": round(wind_moment_reduction_pct, 1),
            "recommended_shell_type": spec["shell_type"],
            "shell_note": spec["shell_note"],
        },
    }


def main():
    with open(EXTRATIER_JSON, "r", encoding="utf-8") as f:
        ex = json.load(f)

    by_key = {}
    for s in ex["ships"]:
        for d in s["designs"]:
            by_key[(s["ship"], d["key"])] = (d["hull"], d["rows"][0])

    specs = [
        {
            "class_name": "Class 1: Coastal Feeder (100-135 m)",
            "variant": "Stretched 101 m",
            **by_key[("100 m coastal feeder", "smallest")][0],
            "KB_surf": by_key[("100 m coastal feeder", "smallest")][1]["KB"],
            "KG_surf": by_key[("100 m coastal feeder", "smallest")][1]["KG"],
            "GM_surf": by_key[("100 m coastal feeder", "smallest")][1]["GM"],
            "hold_tiers": by_key[("100 m coastal feeder", "smallest")][1]["hold_tiers"],
            "deck_tiers": by_key[("100 m coastal feeder", "smallest")][1]["deck_tiers"],
            "v_kn": 14.0,
            "modeB_feasible": "Conditional (semi-submersible / shallow 5-15 m storm trim only)",
            "modeB_note": "Narrow 16 m beam and shallow coastal routes limit full submergence; semi-submersible deck-awash storm trim (5-15 m) is feasible only if deck stacks are enclosed or removed and keel ballast added.",
            "modeC_feasible": "No (not practical)",
            "modeC_note": "Coastal feeder routes are mostly <50 m deep, service speed (14 kn) has low wave-making drag, and deep pressure-hull weight destroys payload.",
            "shell_type": "Light retractable curved hexcomb bow/deck storm-shield fairing (optional)",
            "shell_note": "Only light retractable deck-spray / bow storm-shield fairing recommended due to tight 16 m beam GM margin.",
        },
        {
            "class_name": "Class 1: Coastal Feeder (100-135 m)",
            "variant": "Enlarged 135 m",
            **by_key[("100 m coastal feeder", "best")][0],
            "KB_surf": by_key[("100 m coastal feeder", "best")][1]["KB"],
            "KG_surf": by_key[("100 m coastal feeder", "best")][1]["KG"],
            "GM_surf": by_key[("100 m coastal feeder", "best")][1]["GM"],
            "hold_tiers": by_key[("100 m coastal feeder", "best")][1]["hold_tiers"],
            "deck_tiers": by_key[("100 m coastal feeder", "best")][1]["deck_tiers"],
            "v_kn": 15.0,
            "modeB_feasible": "Yes (15-25 m storm-shelter submergence with enclosed/wet-lock cargo)",
            "modeB_note": "Wider 23 m beam and 12.6 m depth allow shallow 15-25 m storm-shelter dive in open-shelf waters when cargo is hold-centric or wet-locked with upper buoyancy wings.",
            "modeC_feasible": "No (coastal routes too shallow)",
            "modeC_note": "Shelf/coastal ports lack 50-100 m transit depth and 15 kn Froude number does not recover the increased wetted-surface friction.",
            "shell_type": "Retractable curved hexcomb outer storm-shield shell",
            "shell_note": "Strong fit: 23 m beam easily absorbs small KG shift from the curved hexcomb deck shell while cutting storm wind-heeling by ~50%.",
        },
        {
            "class_name": "Class 2: Panamax Container Ship (200-266 m)",
            "variant": "Stretched 204 m",
            **by_key[("200 m Panamax-class cargo ship", "smallest")][0],
            "KB_surf": by_key[("200 m Panamax-class cargo ship", "smallest")][1]["KB"],
            "KG_surf": by_key[("200 m Panamax-class cargo ship", "smallest")][1]["KG"],
            "GM_surf": by_key[("200 m Panamax-class cargo ship", "smallest")][1]["GM"],
            "hold_tiers": by_key[("200 m Panamax-class cargo ship", "smallest")][1]["hold_tiers"],
            "deck_tiers": by_key[("200 m Panamax-class cargo ship", "smallest")][1]["deck_tiers"],
            "v_kn": 19.0,
            "modeB_feasible": "Yes (15-40 m storm-shelter submergence)",
            "modeB_note": "32.2 m beam and 17 m depth support full 15-40 m storm-shelter dive beneath rogue waves when equipped with sealed/wet-lock cargo bays, keel ballast, and upper buoyancy tanks (BG > 1.1 m).",
            "modeC_feasible": "Conditional (50-75 m deep transit variant possible, lower payload)",
            "modeC_note": "Eliminating rough-sea wave drag makes 50-75 m transit hydrodynamically competitive in heavy ocean lanes, but Panamax beam cap (32.2 m) limits internal pressure-pod volume.",
            "shell_type": "Retractable curved hexcomb outer storm-shield shell + optional full fairing",
            "shell_note": "High value: cuts storm wind-heeling ~50% and protects deck stacks from green-water slam; retractable panels preserve port crane access.",
        },
        {
            "class_name": "Class 2: Panamax Container Ship (200-266 m)",
            "variant": "Enlarged 266 m",
            **by_key[("200 m Panamax-class cargo ship", "best")][0],
            "KB_surf": by_key[("200 m Panamax-class cargo ship", "best")][1]["KB"],
            "KG_surf": by_key[("200 m Panamax-class cargo ship", "best")][1]["KG"],
            "GM_surf": by_key[("200 m Panamax-class cargo ship", "best")][1]["GM"],
            "hold_tiers": by_key[("200 m Panamax-class cargo ship", "best")][1]["hold_tiers"],
            "deck_tiers": by_key[("200 m Panamax-class cargo ship", "best")][1]["deck_tiers"],
            "v_kn": 19.5,
            "modeB_feasible": "Yes (15-40 m storm-shelter submergence)",
            "modeB_note": "19.64 m hull depth gives strong BG (+1.37 m) in redesigned submersible trim; requires enclosed/wet-lock cargo bay and keel ballast.",
            "modeC_feasible": "Conditional (50-75 m deep transit variant)",
            "modeC_note": "Hydrodynamically viable in rough seas with wet-lock cargo pods, though canal-width beam cap favors storm-shelter dual-mode over full-time submarine operation.",
            "shell_type": "Retractable curved hexcomb outer storm-shield shell",
            "shell_note": "Very high value on 266 m Panamax because surface GM is tight (1.27 m) and cutting storm wind-heeling moment by ~50% improves storm margin.",
        },
        {
            "class_name": "Class 3: Ocean Container Ship (300-366 m)",
            "variant": "Stretched 303 m",
            **by_key[("300 m ocean container ship", "lengthened")][0],
            "KB_surf": by_key[("300 m ocean container ship", "lengthened")][1]["KB"],
            "KG_surf": by_key[("300 m ocean container ship", "lengthened")][1]["KG"],
            "GM_surf": by_key[("300 m ocean container ship", "lengthened")][1]["GM"],
            "hold_tiers": by_key[("300 m ocean container ship", "lengthened")][1]["hold_tiers"],
            "deck_tiers": by_key[("300 m ocean container ship", "lengthened")][1]["deck_tiers"],
            "v_kn": 21.0,
            "modeB_feasible": "Yes (15-40 m storm-shelter submergence)",
            "modeB_note": "43 m beam and 24.5 m depth provide generous internal ballast and upper buoyancy volume (BG +1.72 m redesigned) for 25-40 m storm-shelter submergence.",
            "modeC_feasible": "Yes (50-80 m deep-ocean transit variant with wet-lock cargo pods)",
            "modeC_note": "At 21 kn in rough ocean lanes, eliminating surface wave-making and sea-state drag offsets much of the extra wetted surface; requires wet-lock pressure-compensated cargo bays + full outer fairing.",
            "shell_type": "Retractable curved hexcomb storm-shield shell (surface) OR full hydrodynamic outer shell (dual-mode)",
            "shell_note": "Both shell types work well: shell mass is 4.3% of lightship and surface KG rise is +0.088 m.",
        },
        {
            "class_name": "Class 3: Ocean Container Ship (300-366 m)",
            "variant": "Enlarged 366 m",
            **by_key[("300 m ocean container ship", "best")][0],
            "KB_surf": by_key[("300 m ocean container ship", "best")][1]["KB"],
            "KG_surf": by_key[("300 m ocean container ship", "best")][1]["KG"],
            "GM_surf": by_key[("300 m ocean container ship", "best")][1]["GM"],
            "hold_tiers": by_key[("300 m ocean container ship", "best")][1]["hold_tiers"],
            "deck_tiers": by_key[("300 m ocean container ship", "best")][1]["deck_tiers"],
            "v_kn": 22.0,
            "modeB_feasible": "Yes (15-40 m storm-shelter submergence)",
            "modeB_note": "49 m beam and 27.8 m depth easily accommodate dive ballast tanks and upper buoyancy wings (BG +1.95 m redesigned) for 25-40 m storm-shelter diving.",
            "modeC_feasible": "Yes (50-100 m deep-ocean transit variant with wet-lock cargo pods)",
            "modeC_note": "At 22 kn in North Pacific / North Atlantic seas, submerged drag is close to rough-sea surface drag with zero slamming or container loss; wet-lock pressure-compensated pods avoid prohibitive dry-hull wall thickness.",
            "shell_type": "Full streamlined outer hydrodynamic shield shell (dual-mode) OR retractable deck storm-shield shell (surface)",
            "shell_note": "Shell mass is 4.1% of lightship with modest KG impact (+0.093 m) and ~50% storm wind-heeling reduction.",
        },
        {
            "class_name": "Class 4: Ultra-Large Deep-Ocean Submersible Cargo Vessel (350-450 m)",
            "variant": "Purpose-Built 400 m Offshore-Barge Submersible",
            "L": 400.0,
            "B": 48.0,
            "T": 17.5,
            "D": 26.0,
            "Cb": 0.78,
            "disp_t": 268000.0,
            "lightship_t": 54000.0,
            "teu": 16000.0,
            "S_m2": 26500.0,
            "KB_surf": 9.40,
            "KG_surf": 11.96,
            "GM_surf": 4.80,
            "hold_tiers": 9,
            "deck_tiers": 0,
            "v_kn": 20.0,
            "is_purpose_sub": True,
            "modeB_feasible": "Yes (native 15-40 m storm-shelter and transition depth)",
            "modeB_note": "Zero exposed deck stacks and native low-CG internal holds give BG = +2.60 m; dives seamlessly beneath rogue waves and tsunamis.",
            "modeC_feasible": "Yes (primary design mode: 50-100 m deep-ocean transit)",
            "modeC_note": "Purpose-built teardrop/ovoid hull with riblet outer shell and wet-lock pressure-compensated cargo bays; achieves lower drag than rough-sea surface transit and surfaces offshore to offload onto barges/feeders.",
            "shell_type": "Full streamlined outer hydrodynamic shield shell (permanent integrated)",
            "shell_note": "Continuous curved hexcomb/composite outer hydrodynamic fairing shields internal pressure lobes from wave slam, floating debris, and sea ice while carrying the rounded-tip riblet film.",
        },
    ]

    pressures = {
        f"{d}m": round(hydrostatic_pressure_mpa(d), 4)
        for d in [15, 25, 40, 50, 75, 100]
    }
    wave_table = []
    for wl in ASSUMED["rogue_wavelengths_m"]:
        for d in [15, 25, 40, 60]:
            wave_table.append(wave_attenuation(d, wl))

    results = [model_ship(s) for s in specs]

    payload = {
        "meta": {
            "study": "Dual-Mode Surface, Submersible Storm-Shelter, Deep-Ocean Transit, and Commercial Storm-Shield Shell Feasibility Model (Dec 18, 2026)",
            "deterministic": True,
            "civilian_commercial_only": True,
            "source_surface_baselines": str(EXTRATIER_JSON),
        },
        "constants": {
            "rho_sw_kg_m3": RHO_SW,
            "g_m_s2": G,
            "nu_sw_m2_s": NU_SW,
        },
        "assumed_parameters": ASSUMED,
        "hydrostatic_pressures_mpa": pressures,
        "rogue_wave_20m_attenuation": wave_table,
        "vessels": results,
    }

    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    bt = chr(96)
    lines = []
    lines.append("# Cargo Hull Dual-Mode Surface, Submersible, and Commercial Storm-Shield Shell Feasibility Report (Dec 18, 2026)")
    lines.append("")
    lines.append("**Scope:** Strictly civilian/commercial marine cargo transport (wave-slam, storm, rogue-wave, floating-debris, and sea-ice protection). Zero military stealth, radar/IR evasion, weapons, or ITAR features.")
    lines.append("")
    lines.append(f"**Model Honesty Notice:** All assumed engineering parameters are labeled {bt}[ASSUMED]{bt}. Surface hull baselines for Classes 1-3 are taken directly from {bt}results_extratier_dec18.json{bt}; Class 4 (400 m purpose-built offshore-barge submersible) uses explicitly labeled {bt}[ASSUMED]{bt} parametric geometry.")
    lines.append("")
    lines.append("## 1. Hydrostatic Pressure and 20 m Rogue-Wave Attenuation")
    lines.append("")
    lines.append("| Submergence Depth (m) | Hydrostatic Pressure (MPa) | Bar | 200 m Wave Orbital Vel. Reduction | 200 m Wave Drag Reduction | 300 m Wave Orbital Vel. Reduction | 300 m Wave Drag Reduction |")
    lines.append("|---:|---:|---:|---:|---:|---:|---:|")
    w_map = {(w["wavelength_m"], w["depth_m"]): w for w in wave_table}
    for d in [15, 25, 40, 60]:
        p = hydrostatic_pressure_mpa(d)
        w200 = w_map[(200.0, d)]
        w300 = w_map[(300.0, d)]
        lines.append(
            f"| {d} | {p:.3f} | {p*10:.2f} | {w200['orbital_velocity_reduction_pct']}% | {w200['wave_drag_force_reduction_pct']}% | {w300['orbital_velocity_reduction_pct']}% | {w300['wave_drag_force_reduction_pct']}% |"
        )
    lines.append("")
    lines.append("Additional deep-transit pressures: 50 m = 0.503 MPa (5.03 bar), 75 m = 0.754 MPa (7.54 bar), 100 m = 1.005 MPa (10.05 bar).")
    lines.append("")
    lines.append("## 2. Critical Submerged Stability Physics (BG > 0 Rule)")
    lines.append("")
    lines.append(f"- On the surface, a container ship stays upright because waterplane inertia ({bt}BM = I_wp / V{bt}) adds to {bt}KB{bt} so {bt}GM = KB + BM - KG > 0{bt} even when {bt}KG > KB{bt}.")
    lines.append(f"- **When fully submerged, the waterplane vanishes ({bt}BM = 0{bt}), so stability depends solely on {bt}BG = KB_sub - KG_sub > 0{bt}.**")
    lines.append(f"- An unmodified surface container ship with tall open-deck container stacks has {bt}KG > KB{bt} (resulting in negative {bt}BG{bt} from {bt}-2.2 m{bt} to {bt}-9.6 m{bt}) and would capsize if submerged as-is.")
    lines.append(f"- **Required engineering solution for submersible-capable classes:** (1) place heavy cargo and fixed/liquid keel ballast low in the double bottom, (2) keep upper dry buoyancy tanks/wings near the deck edge so {bt}KB_sub{bt} rises above {bt}KG_sub{bt} ({bt}BG >= +0.5 m{bt} to {bt}+2.6 m{bt}), and (3) use enclosed pressure-compensated wet-lock cargo bays (or hold-only cargo) rather than trying to submerge huge dry air-filled deck boxes.")
    lines.append("")
    lines.append("## 3. Ship-Class Feasibility Matrix (Modes A, B, C, and Outer Storm-Shield Shell)")
    lines.append("")
    lines.append("| Ship Class & Variant | Mode A: Surface | Mode B: Storm-Shelter (15-40 m) | Mode C: Deep-Ocean Transit (50-100 m) | Recommended Commercial Storm-Shield Shell |")
    lines.append("|---|---|---|---|---|")
    for r in results:
        lines.append(
            f"| {r['class_name']} - {r['variant']} | Yes (GM {r['mode_A_surface']['GM_m']} m) | {r['mode_B_storm_shelter_15_40m']['feasible']} | {r['mode_C_deep_ocean_50_100m']['feasible']} | {r['outer_storm_shield_shell_civilian']['recommended_shell_type']} |"
        )
    lines.append("")
    lines.append("## 4. Detailed Engineering Metrics by Vessel")
    lines.append("")
    lines.append("| Vessel | Unmod BG (m) | Redesigned BG (m) | Wet-Lock Ballast Frac | Dry-Deck Reserve Buoyancy | 25m/40m Pod Wall (mm) | 100m Pod / Full-Hull Wall (mm) | Deep Sub Drag vs Calm / Rough Surf | Shell Mass (t, % Lightship) | Shell dKG (m) |")
    lines.append("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for r in results:
        mb = r["mode_B_storm_shelter_15_40m"]
        mc = r["mode_C_deep_ocean_50_100m"]
        sh = r["outer_storm_shield_shell_civilian"]
        lines.append(
            f"| {r['variant']} | {mb['BG_unmodified_surface_stack_m']} | +{mb['BG_redesigned_submersible_m']} | {mb['required_ballast_wetlock_pct']}% | {mb['reserve_buoyancy_dry_deck_pct']}% | {mb['pod_wall_25m_mm']} / {mb['pod_wall_40m_mm']} | {mc['pod_wall_100m_mm']} / {mc['full_hull_wall_100m_mm']} | {mc['drag_vs_calm_surface_pct']:+.1f}% / {mc['drag_vs_rough_surface_pct']:+.1f}% | {sh['shell_mass_t']} t ({sh['shell_pct_lightship']}%) | {sh['delta_KG_surface_m']:+.3f} |"
        )
    lines.append("")
    lines.append("## 5. Key Takeaways and Design Tradeoffs")
    lines.append("")
    lines.append("1. **Every ship class keeps Mode A (Surface Mode)** with the stretched/enlarged hexcomb-riblet hull, retractable waterline collar, and active extra-tier stability/ballast/air-draft control.")
    lines.append("2. **Mode B (Shallow Storm-Shelter Submergence, 15-40 m)** is feasible on the **Enlarged Coastal Feeder (135 m, 15-25 m depth)**, **both Panamax variants (204 m and 266 m)**, **both Ocean Container Ship variants (303 m and 366 m)**, and the **Class 4 Ultra-Large Submersible (400 m)**. The narrow **Stretched 101 m Coastal Feeder** is limited to semi-submersible / deck-awash storm trim (5-15 m) unless rebuilt wider. Submerging 25-40 m eliminates free-surface wave slamming and cuts 200 m rogue-wave drag forces by 79%-92%.")
    lines.append("3. **Mode C (Deep-Ocean Submersible Transit, 50-100 m)** is practical on **Class 4 (400 m Purpose-Built Offshore-Barge Submersible)** and **Class 3 Ocean Container Ship submersible variants (303-366 m)** using pressure-compensated wet-lock cargo bays + multi-lobe pressure pods (avoiding prohibitive 50+ mm full-hull dry pressure plates). Panamax submersible variants (204-266 m) are conditional at 50-75 m; Coastal Feeders are NOT practical for 50-100 m deep transit due to shallow coastal waters and slow speeds.")
    lines.append(f"4. **Outer Commercial Storm-Shield Shell:** A retractable/folding curved hexcomb storm-shield shell adds 4.1%-5.4% to lightship mass on Panamax and Ocean hulls, 8.5%-9.9% on Coastal Feeders, and 1.8% on the 400 m purpose-built submersible ({bt}dKG{bt} <= +0.10 m across all hulls) while cutting lateral storm wind-heeling moment by ~50% {bt}[ASSUMED Cd 1.10 -> 0.55]{bt} and deflecting green-water wave slam, floating debris, and sea ice. Full streamlined hydrodynamic outer shells belong on dual-mode Ocean submersible variants and Class 4 Ultra-Large Deep-Ocean Submersible vessels.")
    lines.append("")

    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("WROTE:", OUT_MD)
    for r in results:
        mb = r["mode_B_storm_shelter_15_40m"]
        mc = r["mode_C_deep_ocean_50_100m"]
        sh = r["outer_storm_shield_shell_civilian"]
        print(f"- {r['variant']}: ModeB={mb['feasible']} (BG +{mb['BG_redesigned_submersible_m']}m, unmod {mb['BG_unmodified_surface_stack_m']}m, wetlock_ballast={mb['required_ballast_wetlock_pct']}%, dry_deck_RB={mb['reserve_buoyancy_dry_deck_pct']}%) | ModeC={mc['feasible']} (drag vs calm/rough {mc['drag_vs_calm_surface_pct']:+.1f}%/{mc['drag_vs_rough_surface_pct']:+.1f}%, 100m pod/full={mc['pod_wall_100m_mm']}/{mc['full_hull_wall_100m_mm']}mm) | Shell={sh['shell_mass_t']}t ({sh['shell_pct_lightship']}% LS, dKG {sh['delta_KG_surface_m']:+.3f}m)")


if __name__ == "__main__":
    main()
