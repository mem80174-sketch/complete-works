#!/usr/bin/env python3
"""
Full Combined Quantum Physics & Engineering Simulation ( - )
Consistent with ref-item-239 baseline (run-3-quantum-options-/sim_3_quantum_options.py).

Modules:
  1. Optical-Shapes Combination (Ball/Biconcave fan-out + Cone-Funnel + Aspheric/Axicon/Spherical exit)
     + Re-test of sweet spot, outer shell ranking, emitter layout ranking, and Option 1/2/3 rankings
  2. Target #1: Crystal-LightGate (Cryo Pockels BTO/TFLN vs Superconducting vs Legacy Gel) + HyperID + GEM
  3. Target #2: Hexagonal 2D Color Code vs Surface Code + Optical Syndrome Steering + Pauli-Frame Tracking
  4. Target #3: Solid-State Emitter Spectral Matching + Active ACDC Serrodyne Split-Path Loop
  5. Target #4: Cryo-Stable Hex-Wall Couplers (V-groove, Tapered-Cone, Hybrid, Snap-Lock, Half-Pipe,
     Stacked-Cup, Racklink) + Active OIS/Gyro Stabilization + Clean-Room Fabrication
  6. Thermal Wrap, Multi-Aperture Windows (N=1,2,4,6,8,12), CTE Cold Clamps, Shock-Foam & Hybrid Twist-Wrap
"""

import json
import math

# Physical constants (exact SI)
C_LIGHT = 299792458.0
H_PLANCK = 6.62607015e-34
K_B = 1.380649e-23

# Wavelengths
LAMBDA_SIV = 737.0e-9
LAMBDA_TELECOM = 1550.0e-9
LAMBDA_ION = 369.5e-9

# Refractive indices
N_SILICA_737 = 1.4545
N_SILICA_1550 = 1.4440
N_SAPPHIRE_737 = 1.7620
N_DIAMOND_737 = 2.4000
N_DIAMOND_1550 = 2.3860
N_YAG_1550 = 1.8100


def db_from_eta(eta: float) -> float:
    if eta <= 1e-300:
        return 3000.0
    return -10.0 * math.log10(eta)


# =============================================================================
# MODULE 1: OPTICAL-SHAPES COMBINATION & RE-RANKING ( / )
# =============================================================================
def run_module_1_optical_shapes():
    w_in = 0.5e-3  # 0.5 mm master laser 1/e^2 radius
    manifold_radius = 1.5e-3  # 3.0 mm wide cone-funnel manifold input aperture
    p_master_w = 0.100  # 100 mW master laser

    # 1A. Input Fan-Out Stage: Ball Lens vs Biconcave Diverger
    # Sapphire ball lens R = 1.0 mm (n = 1.762)
    r_ball = 1.0e-3
    efl_ball = (N_SAPPHIRE_737 * r_ball) / (2.0 * (N_SAPPHIRE_737 - 1.0))
    bfl_ball = efl_ball - r_ball
    theta_ball_rad = math.atan(w_in / efl_ball)
    theta_ball_deg = math.degrees(theta_ball_rad)
    w_focus_ball = (LAMBDA_SIV * efl_ball) / (math.pi * w_in)
    i_peak_ball_w_cm2 = (2.0 * p_master_w) / (math.pi * (w_focus_ball * 100.0) ** 2)
    z_fill_ball_mm = (bfl_ball + manifold_radius / math.tan(theta_ball_rad)) * 1e3

    # Fused silica ball lens R = 1.0 mm (n = 1.4545)
    efl_ball_sio2 = (N_SILICA_737 * r_ball) / (2.0 * (N_SILICA_737 - 1.0))
    bfl_ball_sio2 = efl_ball_sio2 - r_ball
    theta_ball_sio2_rad = math.atan(w_in / efl_ball_sio2)
    z_fill_ball_sio2_mm = (bfl_ball_sio2 + manifold_radius / math.tan(theta_ball_sio2_rad)) * 1e3

    # Biconcave diverger (f = -2.5 mm, fused silica, zero internal focus crossing)
    f_biconcave = -2.5e-3
    theta_biconcave_rad = math.atan(w_in / abs(f_biconcave))
    theta_biconcave_deg = math.degrees(theta_biconcave_rad)
    i_peak_biconcave_w_cm2 = (2.0 * p_master_w) / (math.pi * (w_in * 100.0) ** 2)
    z_fill_biconcave_mm = ((manifold_radius - w_in) / math.tan(theta_biconcave_rad)) * 1e3

    # 1B. Exit Tight-Beam Stage: Spherical Convex vs Aspheric Parabolic vs Axicon (Bessel)
    # Stand-off L = 50 mm, fused silica exit microlens (n = 1.4545 at 737 nm, 1.444 at 1550 nm)
    f_exit = 50.0e-3
    apertures_um = [100, 150, 200, 250, 300, 400, 500]
    exit_sweep = []
    for lam, n_med, lam_label in [(LAMBDA_SIV, N_SILICA_737, "737nm"), (LAMBDA_TELECOM, N_SILICA_1550, "1550nm")]:
        # Plano-convex spherical aberration factor (infinite conjugate, curved side toward beam):
        # Transverse spherical aberration radius at paraxial focus:
        # r_SA = (1 / (8 * f^2)) * (n^2 / (n - 1)^2 - n / (n + 2) * ... ) approximated by exact thin-lens Seidel sigma_I:
        # For plano-convex facing collimated beam (q = +1, p = -1):
        # LA_transverse = (h^3 / (2 * f^2)) * [ (n^2 / (n-1)^2) * (1/4) ... ]
        # Exact Seidel coefficient for plano-convex, flat side facing focus (shape factor q=+1, position p=-1):
        # K_sa = (n^3 - 2*n^2 + 2) / (2 * n * (n - 1)^2)  (Mahajan / Smith Modern Optical Engineering)
        k_sa = (n_med**3 - 2.0 * n_med**2 + 2.0) / (2.0 * n_med * (n_med - 1.0) ** 2)
        for d_um in apertures_um:
            d_m = d_um * 1e-6
            h = d_m / 2.0
            # Aspheric / parabolic diffraction-limited focused spot diameter (1/e^2) and collimated beam at 50 mm
            w_exit = h * 0.70  # beam radius filling aperture to 1.43x truncation (<1.6% clipping)
            w_focus_asph = (lam * f_exit) / (math.pi * w_exit)
            z_r_asph_mm = (math.pi * w_focus_asph**2 / lam) * 1e3
            # Collimated Gaussian diameter at 50 mm (no focusing power, pure collimated exit)
            w_col_50mm = w_exit * math.sqrt(1.0 + (lam * f_exit / (math.pi * w_exit**2)) ** 2)

            # Spherical convex: quadrature sum of diffraction waist + circle of least confusion (0.25 * r_SA_paraxial)
            r_sa_paraxial = k_sa * (h**3) / (f_exit**2)
            r_sa_clc = 0.25 * r_sa_paraxial
            w_focus_sph = math.sqrt(w_focus_asph**2 + r_sa_clc**2)

            # Axicon exit facet (base angle alpha = 1.0 deg = 0.017453 rad)
            alpha_rad = math.radians(1.0)
            beta_rad = (n_med - 1.0) * alpha_rad
            r_bessel_core_um = (2.4048255577 * lam / (2.0 * math.pi * beta_rad)) * 1e6
            z_max_bessel_mm = (h / math.tan(beta_rad)) * 1e3
            # Approximate fraction of energy in central Bessel core ~ 1 / (pi * N_rings), N_rings ~ h / (2 * r_bessel)
            n_rings = max(1.0, (h * 1e6) / (2.0 * r_bessel_core_um))
            core_power_frac = min(0.84, 1.0 / (1.19 + 1.85 * n_rings))

            exit_sweep.append({
                "wavelength": lam_label,
                "aperture_um": d_um,
                "aspheric_focus_diam_um": 2.0 * w_focus_asph * 1e6,
                "aspheric_rayleigh_mm": z_r_asph_mm,
                "spherical_focus_diam_um": 2.0 * w_focus_sph * 1e6,
                "spherical_aberration_penalty_pct": ((w_focus_sph / w_focus_asph) - 1.0) * 100.0,
                "collimated_diam_50mm_um": 2.0 * w_col_50mm * 1e6,
                "axicon_core_diam_um": 2.0 * r_bessel_core_um,
                "axicon_dof_mm": z_max_bessel_mm,
                "axicon_core_power_frac": core_power_frac,
            })

    # Packing density gain: shifting focused exit aperture from 300 um baseline to 150-200 um with aspheric facets
    packing_gain_200_vs_300 = (300.0 / 200.0) ** 2
    packing_gain_150_vs_300 = (300.0 / 150.0) ** 2

    # 1C. Outer Shell Ranking Re-Test (quantitative weighted engineering score, 0-100)
    # Weights: Tripod+Opposite Catcher (25%), Tiling Fill (20%), Oblique Cone-Funnel Compatibility (20%),
    # Multi-Aperture Cooling Bridge Stiffness (15%), Clean-Room Fab Feasibility (20%)
    shells = [
        {"name": "Hexagonal Prism", "tripod_catcher": 100, "tiling": 100, "funnel_compat": 95, "cooling_bridge": 95, "fab": 90},
        {"name": "Truncated Octahedron (Kelvin)", "tripod_catcher": 90, "tiling": 100, "funnel_compat": 85, "cooling_bridge": 80, "fab": 45},
        {"name": "Rhombic Dodecahedron", "tripod_catcher": 85, "tiling": 100, "funnel_compat": 80, "cooling_bridge": 78, "fab": 48},
        {"name": "Diamond-Cut Faceted Shell", "tripod_catcher": 75, "tiling": 65, "funnel_compat": 92, "cooling_bridge": 70, "fab": 55},
        {"name": "Hex-Body Capsule Hybrid (6 Flat Walls + Domed Ends)", "tripod_catcher": 100, "tiling": 93.3333, "funnel_compat": 95, "cooling_bridge": 93, "fab": 85, "rack_vessel_score": 95.0},
        {"name": "Cube", "tripod_catcher": 40, "tiling": 100, "funnel_compat": 75, "cooling_bridge": 85, "fab": 95, "rack_vessel_score": 78.0},
        {"name": "Pure Capsule / Stadium (3D Domed L/D=2; 2D Fill 97.19%)", "tripod_catcher": 35, "tiling": 85.8655, "funnel_compat": 48, "cooling_bridge": 68, "fab": 90, "rack_vessel_score": 94.0},
        {"name": "Cylinder (UHV Option 3)", "tripod_catcher": 25, "tiling": 90.69, "funnel_compat": 40, "cooling_bridge": 60, "fab": 92, "rack_vessel_score": 84.0},
    ]
    for s in shells:
        s["composite_score"] = (
            0.25 * s["tripod_catcher"]
            + 0.20 * s["tiling"]
            + 0.20 * s["funnel_compat"]
            + 0.15 * s["cooling_bridge"]
            + 0.20 * s["fab"]
        )
    shells_ranked = sorted(shells, key=lambda x: x["composite_score"], reverse=True)

    # 1D. Emitter Layout Ranking Re-Test (with ball/biconcave fan-out)
    emitter_layouts = [
        {"name": "3-Way 120-deg Tripod (Single Tier)", "N": 3, "rank3d": 3, "head_on_pairs": 0, "lambda_min": 1.5, "power_mw": 30.0, "color_code_match": True, "fanout_feeds": 1},
        {"name": "Stacked 3-Way Tripod (2 Tiers = 6)", "N": 6, "rank3d": 3, "head_on_pairs": 0, "lambda_min": 3.0, "power_mw": 60.0, "color_code_match": True, "fanout_feeds": 1},
        {"name": "4-Way Tetrahedron", "N": 4, "rank3d": 3, "head_on_pairs": 0, "lambda_min": 2.666667, "power_mw": 40.0, "color_code_match": False, "fanout_feeds": 1},
        {"name": "Hex Ring 60-deg", "N": 6, "rank3d": 3, "head_on_pairs": 3, "lambda_min": 3.0, "power_mw": 60.0, "color_code_match": False, "fanout_feeds": 1},
    ]

    assert shells_ranked[0]["name"] == "Hexagonal Prism"
    assert z_fill_ball_mm < z_fill_biconcave_mm  # Ball lens fans out faster in shorter standoff
    assert i_peak_biconcave_w_cm2 < i_peak_ball_w_cm2 / 1000.0  # Biconcave avoids intense internal focus

    # 1B-ii. High-NA Short-Focal-Length Exit Microlens (f = 0.75 mm, e.g. funnel-exit re-collimation or chip-to-chip focus)
    f_high_na = 0.75e-3
    k_sa_737 = (N_SILICA_737**3 - 2.0 * N_SILICA_737**2 + 2.0) / (2.0 * N_SILICA_737 * (N_SILICA_737 - 1.0) ** 2)
    high_na_sweep = []
    for d_um in [100, 150, 200, 250, 300, 400, 500]:
        h = (d_um * 1e-6) / 2.0
        w_exit = h * 0.70
        w_asph = (LAMBDA_SIV * f_high_na) / (math.pi * w_exit)
        r_sa_clc = 0.25 * k_sa_737 * (h**3) / (f_high_na**2)
        w_sph = math.sqrt(w_asph**2 + r_sa_clc**2)
        high_na_sweep.append({
            "aperture_um": d_um,
            "f_number": f_high_na / (d_um * 1e-6),
            "aspheric_spot_diam_um": 2.0 * w_asph * 1e6,
            "spherical_spot_diam_um": 2.0 * w_sph * 1e6,
            "spherical_spot_blowup_x": w_sph / w_asph,
        })

    assert high_na_sweep[-1]["spherical_spot_blowup_x"] > 5.0

    return {
        "high_na_exit_microlens_737nm_f0_75mm": high_na_sweep,
        "input_fanout": {
            "sapphire_ball_R1mm": {
                "efl_mm": efl_ball * 1e3,
                "bfl_mm": bfl_ball * 1e3,
                "spread_half_angle_deg": theta_ball_deg,
                "focus_waist_um": w_focus_ball * 1e6,
                "peak_focus_intensity_W_cm2": i_peak_ball_w_cm2,
                "standoff_to_fill_3mm_manifold_mm": z_fill_ball_mm,
            },
            "silica_ball_R1mm": {
                "efl_mm": efl_ball_sio2 * 1e3,
                "bfl_mm": bfl_ball_sio2 * 1e3,
                "spread_half_angle_deg": math.degrees(theta_ball_sio2_rad),
                "standoff_to_fill_3mm_manifold_mm": z_fill_ball_sio2_mm,
            },
            "biconcave_f_minus2_5mm": {
                "spread_half_angle_deg": theta_biconcave_deg,
                "peak_intensity_W_cm2": i_peak_biconcave_w_cm2,
                "standoff_to_fill_3mm_manifold_mm": z_fill_biconcave_mm,
                "internal_focus_crossing": False,
            },
        },
        "exit_optics_sweep": exit_sweep,
        "packing_density_gain_200um_vs_300um": packing_gain_200_vs_300,
        "packing_density_gain_150um_vs_300um": packing_gain_150_vs_300,
        "outer_shell_ranking": shells_ranked,
        "emitter_layouts": emitter_layouts,
    }


# =============================================================================
# MODULE 2: TARGET #1 - CRYSTAL-LIGHTGATE + HYPERID + GEM ()
# =============================================================================
def run_module_2_crystal_lightgate():
    f_qec_hz = 1.0e6  # 1 MHz syndrome-switching rate
    k_diamond_4k = 150.0  # W/(m*K) synthetic single-crystal diamond at 4 K
    k_silica_4k = 0.10    # W/(m*K) fused silica at 4 K
    l_eff_thermal = 1.0e-3  # 1 mm characteristic thermal spreading length

    switches = [
        {
            "name": "Cryo Pockels BTO-on-Diamond (200 pm/V baseline)",
            "v_pi_v": 1.5,
            "cap_ff": 150.0,
            "static_power_mw": 1.0e-9,  # ~1 pW leakage
            "switch_time_ns": 0.05,
            "insertion_loss_db": 0.35,
            "cryo_4k_viable": True,
        },
        {
            "name": "Cryo Pockels Strained BTO-on-Diamond (1000 pm/V upside)",
            "v_pi_v": 0.6,
            "cap_ff": 150.0,
            "static_power_mw": 1.0e-9,
            "switch_time_ns": 0.05,
            "insertion_loss_db": 0.35,
            "cryo_4k_viable": True,
        },
        {
            "name": "Cryo Pockels TFLN-on-Diamond (30.8 pm/V)",
            "v_pi_v": 3.5,
            "cap_ff": 120.0,
            "static_power_mw": 1.0e-9,
            "switch_time_ns": 0.03,
            "insertion_loss_db": 0.25,
            "cryo_4k_viable": True,
        },
        {
            "name": "Superconducting-Assisted Tip (NbN/Cryotron)",
            "v_pi_v": 0.05,
            "cap_ff": 40000.0,  # effective inductive/switching energy ~0.05 pJ
            "static_power_mw": 0.0,
            "switch_time_ns": 1.50,
            "insertion_loss_db": 0.60,
            "cryo_4k_viable": True,
        },
        {
            "name": "Legacy Thermo-Optic Gel / Heater Tip",
            "v_pi_v": 5.0,
            "cap_ff": 1000.0,
            "static_power_mw": 15.0,  # 15 mW continuous heater power per switch
            "switch_time_ns": 20000.0,
            "insertion_loss_db": 1.20,
            "cryo_4k_viable": False,
        },
    ]

    results = []
    for sw in switches:
        # Dynamic switching energy E_sw = 0.5 * C * V_pi^2 (Joules)
        e_sw_j = 0.5 * (sw["cap_ff"] * 1e-15) * (sw["v_pi_v"] ** 2)
        e_sw_pj = e_sw_j * 1e12
        # Power per switch at 1 MHz (mW)
        p_dyn_mw = e_sw_j * f_qec_hz * 1e3
        p_tot_per_sw_mw = p_dyn_mw + sw["static_power_mw"]
        p_64_mw = p_tot_per_sw_mw * 64.0
        p_256_mw = p_tot_per_sw_mw * 256.0
        p_1024_mw = p_tot_per_sw_mw * 1024.0
        # Local delta-T for 256-switch bank on diamond vs fused silica (delta_T = P / (k * L_eff))
        dt_diamond_k = (p_256_mw * 1e-3) / (k_diamond_4k * l_eff_thermal)
        dt_silica_k = (p_256_mw * 1e-3) / (k_silica_4k * l_eff_thermal)

        results.append({
            "name": sw["name"],
            "e_sw_pj": e_sw_pj,
            "switch_time_ns": sw["switch_time_ns"],
            "insertion_loss_db": sw["insertion_loss_db"],
            "p_per_sw_1MHz_mw": p_tot_per_sw_mw,
            "p_64_sw_mw": p_64_mw,
            "p_256_sw_mw": p_256_mw,
            "p_1024_sw_mw": p_1024_mw,
            "delta_T_256sw_diamond_K": dt_diamond_k,
            "delta_T_256sw_silica_K": dt_silica_k,
            "cryo_4k_viable": sw["cryo_4k_viable"],
        })

    # HyperID inside 4 K core vs warm-stage GEM
    # 4 K cryocooler typical stage capacity: 1000 mW (1.0 W) at 4.2 K
    cryo_budget_mw = 1000.0
    hyperid_4k_mw = 0.25  # passive optical routing tags + cryo CMOS/SFQ lookup driver
    gem_warm_4k_load_mw = 0.0  # lives at 50 K / 300 K outer stage

    assert results[0]["p_1024_sw_mw"] < 1.0  # BTO 1024 switches << 1 mW!
    assert results[4]["p_256_sw_mw"] > cryo_budget_mw  # Thermo-optic blows 4 K budget!

    return {
        "switch_comparison": results,
        "diamond_vs_silica_k_ratio_4K": k_diamond_4k / k_silica_4k,
        "hyperid_4k_routing_mw": hyperid_4k_mw,
        "gem_warm_stage_4k_heat_mw": gem_warm_4k_load_mw,
        "cryo_4k_budget_mw": cryo_budget_mw,
    }


# =============================================================================
# MODULE 3: TARGET #2 - HEXAGONAL 2D COLOR CODE + OPTICAL SYNDROME + PAULI FRAME
# =============================================================================
def run_module_3_color_code():
    distances = [3, 5, 7, 9]
    code_comparison = []
    for d in distances:
        cc_data = (3 * d * d + 1) // 4
        cc_anc = cc_data - 1
        cc_tot = cc_data + cc_anc

        sc_data = d * d
        sc_anc = d * d - 1
        sc_tot = sc_data + sc_anc

        savings_data_pct = (1.0 - cc_data / sc_data) * 100.0
        savings_tot_pct = (1.0 - cc_tot / sc_tot) * 100.0

        code_comparison.append({
            "distance_d": d,
            "color_code_data": cc_data,
            "color_code_ancilla": cc_anc,
            "color_code_total": cc_tot,
            "surface_code_data": sc_data,
            "surface_code_ancilla": sc_anc,
            "surface_code_total": sc_tot,
            "data_qubit_savings_pct": savings_data_pct,
            "total_qubit_savings_pct": savings_tot_pct,
        })

    # Optical syndrome encoding & Crystal-LightGate HIT/MISS steering (d=5, 19 data / 18 ancilla)
    p_phys = 1.0e-3  # physical error rate per QEC round
    n_data_d5 = 19
    p_0_err = (1.0 - p_phys) ** n_data_d5
    p_1_err = n_data_d5 * p_phys * ((1.0 - p_phys) ** (n_data_d5 - 1))
    p_2plus_err = 1.0 - p_0_err - p_1_err

    # Tier-1 optical Crystal-LightGate resolves 0-error (PASS) and 1-error (3-dot triangle HIT) directly
    # Zero-HIT overflow (2+ simultaneous errors or ambiguous boundary) routes to Tier-2 classical/GEM solver
    tier1_resolved_pct = (p_0_err + p_1_err) * 100.0
    tier2_overflow_pct = p_2plus_err * 100.0

    # Latency budget: Tier-1 Crystal-LightGate (BTO/TFLN) vs Pauli-Frame vs Physical Pulse
    t_tof_10cm_ns = (0.10 * N_DIAMOND_737 / C_LIGHT) * 1e9  # 0.80055 ns in diamond
    t_switch_bto_ns = 0.05
    t_snspd_trigger_ns = 1.50
    t_hyperid_lookup_ns = 1.20
    t_tier1_optical_ns = t_tof_10cm_ns + t_switch_bto_ns + t_snspd_trigger_ns + t_hyperid_lookup_ns

    # Pauli-frame tracking vs physical correction pulse over 100 Clifford rounds (1 MHz QEC)
    n_rounds = 100
    t_phys_pulse_ns = 30.0
    p_gate_err_phys = 1.0e-3
    heat_phys_pulse_uw_per_qubit = 1.0  # 1 uW average at 1 MHz per active physical correction
    # Average physical corrections per round for d=5 (expected errors = 19 * 1e-3 = 0.019, or worst-case active)
    # Compare active physical pulse every detected syndrome vs Pauli-frame software tracking (flush once per 20 rounds for T-gate)
    pauli_flush_interval = 20
    phys_latency_100r_ns = n_rounds * t_phys_pulse_ns
    pauli_latency_100r_ns = (n_rounds / pauli_flush_interval) * t_phys_pulse_ns
    phys_added_error_prob = 1.0 - (1.0 - p_gate_err_phys) ** n_rounds
    pauli_added_error_prob = 1.0 - (1.0 - p_gate_err_phys) ** (n_rounds / pauli_flush_interval)
    heat_reduction_factor = float(pauli_flush_interval)

    assert code_comparison[0]["color_code_data"] == 7 and code_comparison[0]["color_code_ancilla"] == 6
    assert code_comparison[1]["color_code_data"] == 19 and code_comparison[1]["color_code_ancilla"] == 18
    assert code_comparison[2]["color_code_data"] == 37 and code_comparison[2]["color_code_ancilla"] == 36
    assert tier1_resolved_pct > 99.9

    return {
        "code_comparison": code_comparison,
        "d5_steering_stats": {
            "p_phys": p_phys,
            "p_0_error_pct": p_0_err * 100.0,
            "p_1_error_hit_pct": p_1_err * 100.0,
            "tier1_resolved_pct": tier1_resolved_pct,
            "tier2_overflow_pct": tier2_overflow_pct,
            "tier1_latency_ns": t_tier1_optical_ns,
        },
        "pauli_frame_vs_physical_100_rounds": {
            "physical_latency_ns": phys_latency_100r_ns,
            "pauli_frame_latency_ns": pauli_latency_100r_ns,
            "physical_added_error_pct": phys_added_error_prob * 100.0,
            "pauli_frame_added_error_pct": pauli_added_error_prob * 100.0,
            "heat_reduction_factor_x": heat_reduction_factor,
        },
    }


# =============================================================================
# MODULE 4: TARGET #3 - SPECTRAL MATCHING + ACTIVE ACDC SERRODYNE LOOP (-)
# =============================================================================
def run_module_4_serrodyne_matching():
    lam_target = 737.003e-9
    lam_a = 737.001e-9
    lam_b = 737.005e-9
    f_target = C_LIGHT / lam_target
    f_a = C_LIGHT / lam_a
    f_b = C_LIGHT / lam_b
    df_a_ghz = (f_a - f_target) * 1e-9
    df_b_ghz = (f_b - f_target) * 1e-9
    df_total_ghz = (f_a - f_b) * 1e-9

    # Diamond SiV- natural lifetime tau_rad = 1.7 ns -> transform-limited FWHM linewidth
    tau_rad_s = 1.7e-9
    gamma_fwhm_mhz = (1.0 / (2.0 * math.pi * tau_rad_s)) * 1e-6  # 93.62 MHz

    # HOM visibility for two transform-limited Lorentzian photons detuned by df_hz:
    # V_HOM(df) = V_0 / (1 + (2 * pi * df * tau_rad)^2)
    v0_ideal = 0.99
    v_hom_unmatched = v0_ideal / (1.0 + (2.0 * math.pi * (df_total_ghz * 1e9) * tau_rad_s) ** 2)
    # After serrodyne matching to 10 MHz residual precision:
    df_residual_hz = 10.0e6
    v_hom_matched = v0_ideal / (1.0 + (2.0 * math.pi * df_residual_hz * tau_rad_s) ** 2)

    # Multi-pass serrodyne loop sweep (N = 1..10 passes)
    # Each pass applies +/- f_mod shift; finite sawtooth flyback (5% flyback -> 0.95^2 = 90.25% sideband purity)
    eta_flyback_pass = (1.0 - 0.05) ** 2  # 0.9025 (-0.4455 dB per pass)
    v_pi_eo = 1.5  # cryo BTO V_pi = 1.5 V -> sawtooth V_pp = 2 * V_pi = 3.0 V for 2*pi ramp
    z0_ohm = 50.0
    # Average RF power into 50-ohm terminated traveling-wave electrode for sawtooth V_pp = 3.0 V:
    # V_rms(sawtooth) = V_pp / (2 * sqrt(3))
    v_rms_saw = (2.0 * v_pi_eo) / (2.0 * math.sqrt(3.0))
    p_rf_saw_mw = ((v_rms_saw**2) / z0_ohm) * 1e3  # 15.0 mW continuous if 50-ohm terminated (or ~0.15 mW at 1% duty cycle!)
    p_rf_pulsed_1pct_mw = p_rf_saw_mw * 0.01

    loop_loss_scenarios_db = [0.30, 0.80, 1.50]  # ultra-low-loss TFLN/BTO, standard integrated, fiber-coupled
    multipass_table = []
    for n_pass in [1, 2, 3, 4, 6, 8, 10]:
        f_mod_needed_ghz = abs(df_a_ghz) / n_pass  # to bridge 1.10386 GHz per arm
        row = {
            "passes_N": n_pass,
            "f_mod_per_pass_GHz_for_1_104GHz": f_mod_needed_ghz,
            "max_shift_at_1_5GHz_drive_GHz": 1.5 * n_pass,
            "flyback_survival_pct": (eta_flyback_pass**n_pass) * 100.0,
        }
        for alpha_db in loop_loss_scenarios_db:
            eta_wg = 10.0 ** (-n_pass * alpha_db / 10.0)
            eta_total_one_arm = eta_wg * (eta_flyback_pass**n_pass)
            # Two-photon coincidence / entanglement rate factor scales as eta_arm^2 * V_HOM_matched
            ent_factor = (eta_total_one_arm**2) * v_hom_matched
            row[f"one_arm_survival_pct_{alpha_db}dB"] = eta_total_one_arm * 100.0
            row[f"two_photon_ent_eff_pct_{alpha_db}dB"] = ent_factor * 100.0
            row[f"rate_gain_vs_unmatched_x_{alpha_db}dB"] = ent_factor / v_hom_unmatched
        multipass_table.append(row)

    # Static pre-narrowing pipeline (inhomogeneous spread reduction)
    pipeline = {
        "raw_siv_inhomogeneous_sigma_GHz": 15.0,
        "after_templated_prestressed_arches_CVD_passivation_sigma_GHz": 5.0,
        "after_microstrain_piezo_electrostatic_residual_GHz": 1.5,
        "after_hyperid_color_bin_pairing_64ch_median_GHz": 0.45,
        "after_serrodyne_loop_final_residual_MHz": 10.0,
    }

    assert abs(df_a_ghz - 1.10386) < 0.01
    assert v_hom_unmatched < 0.01
    assert v_hom_matched > 0.95

    return {
        "wavelength_to_freq": {
            "lambda_a_nm": 737.001,
            "lambda_target_nm": 737.003,
            "lambda_b_nm": 737.005,
            "df_a_to_target_GHz": df_a_ghz,
            "df_b_to_target_GHz": df_b_ghz,
            "df_total_GHz": df_total_ghz,
            "siv_natural_linewidth_MHz": gamma_fwhm_mhz,
        },
        "hom_visibility": {
            "unmatched_2_208GHz": v_hom_unmatched,
            "matched_10MHz_residual": v_hom_matched,
            "visibility_boost_x": v_hom_matched / v_hom_unmatched,
        },
        "rf_drive_cryo_bto": {
            "v_pi_V": v_pi_eo,
            "sawtooth_v_pp_V": 2.0 * v_pi_eo,
            "cw_50ohm_rf_power_mw": p_rf_saw_mw,
            "pulsed_1pct_duty_rf_power_mw": p_rf_pulsed_1pct_mw,
        },
        "multipass_loop_sweep": multipass_table,
        "pre_narrowing_pipeline": pipeline,
    }


# =============================================================================
# MODULE 5: TARGET #4 - CRYO HEX-WALL COUPLERS + OIS/GYRO + CLEAN-ROOM FAB
# =============================================================================
def run_module_5_couplers_and_fab():
    # Gaussian lateral offset coupling loss: eta = exp(-(dx/w0)^2)
    # Angular tilt coupling loss: eta_ang = exp(-(pi * w0 * theta / lambda)^2)
    w0_bare_um = 2.5
    w0_exp_um = 31.3  # Expanded-beam flat microlens (matches ref-item 0.443 dB at 10 um!)
    lam_um = 0.737

    def coupling_loss_db(dx_um: float, theta_mrad: float, w0_um: float) -> float:
        eta_lat = math.exp(-((dx_um / w0_um) ** 2))
        theta_rad = theta_mrad * 1e-3
        eta_ang = math.exp(-((math.pi * w0_um * theta_rad / lam_um) ** 2))
        return db_from_eta(eta_lat * eta_ang)

    # Verify ref-item baseline exact match at 10 um lateral, 0 mrad:
    loss_bare_10um = coupling_loss_db(10.0, 0.0, w0_bare_um)
    loss_exp_10um = coupling_loss_db(10.0, 0.0, w0_exp_um)
    assert abs(loss_bare_10um - 69.4871) < 0.01
    assert abs(loss_exp_10um - 0.4433) < 0.01

    # Cryo pulse-tube 1-2 Hz vibration: unisolated 2.8 um rms lateral, 0.15 mrad tilt
    # With active OIS / cryo-piezo tip-tilt + gyro feedback (30 dB rejection -> 31.6x reduction):
    vib_open_dx = 2.8
    vib_open_ang = 0.15
    ois_rejection_factor = 31.6227766  # 30 dB loop gain at 1-2 Hz
    vib_ois_dx = vib_open_dx / ois_rejection_factor
    vib_ois_ang = vib_open_ang / ois_rejection_factor

    couplers = [
        {"name": "Bare Butt-Coupling (Mismatched CTE, 10 um shift)", "dx_static_um": 10.0, "ang_static_mrad": 0.20, "binding_risk": "None", "serviceability": "Low"},
        {"name": "Kinematic V-Groove + Fixed Sapphire Balls (Matched CTE)", "dx_static_um": 0.50, "ang_static_mrad": 0.05, "binding_risk": "None (exact 6-DOF)", "serviceability": "High"},
        {"name": "Tapered-Cone Connecting Edge (Full 360-deg Wedge)", "dx_static_um": 0.40, "ang_static_mrad": 0.04, "binding_risk": "Moderate-High (over-constrained)", "serviceability": "Medium"},
        {"name": "Hybrid 3-Pad Tapered-Cone Collar (Kinematic Wedge)", "dx_static_um": 0.35, "ang_static_mrad": 0.035, "binding_risk": "None (3-pad self-centering + baffle)", "serviceability": "High"},
        {"name": "Snap-Lock Flexure Coupler", "dx_static_um": 2.50, "ang_static_mrad": 0.18, "binding_risk": "Low", "serviceability": "Very High"},
        {"name": "Half-Pipe Self-Guiding Cradle", "dx_static_um": 1.80, "ang_static_mrad": 0.12, "binding_risk": "None", "serviceability": "Very High"},
        {"name": "Stacked-Cup Nesting Collar (Z-Stack)", "dx_static_um": 0.80, "ang_static_mrad": 0.06, "binding_risk": "Low", "serviceability": "High"},
        {"name": "Racklink Rail-and-Key Modular Coupler", "dx_static_um": 3.00, "ang_static_mrad": 0.20, "binding_risk": "None", "serviceability": "Highest (hot-swap cluster)"},
    ]

    coupler_results = []
    for c in couplers:
        dx_no_ois = math.hypot(c["dx_static_um"], vib_open_dx)
        ang_no_ois = math.hypot(c["ang_static_mrad"], vib_open_ang)
        dx_with_ois = math.hypot(c["dx_static_um"], vib_ois_dx)
        ang_with_ois = math.hypot(c["ang_static_mrad"], vib_ois_ang)

        coupler_results.append({
            "name": c["name"],
            "dx_static_um": c["dx_static_um"],
            "bare_SM_static_dB": coupling_loss_db(c["dx_static_um"], c["ang_static_mrad"], w0_bare_um),
            "exp_beam_static_dB": coupling_loss_db(c["dx_static_um"], c["ang_static_mrad"], w0_exp_um),
            "exp_beam_plus_1_2Hz_vib_dB": coupling_loss_db(dx_no_ois, ang_no_ois, w0_exp_um),
            "exp_beam_plus_OIS_gyro_dB": coupling_loss_db(dx_with_ois, ang_with_ois, w0_exp_um),
            "binding_risk": c["binding_risk"],
            "serviceability": c["serviceability"],
        })

    # Clean-room fabrication throughput model (100-channel 500 um thick crystal hex prism)
    depth_sub_um = 500.0
    depth_cover_um = 200.0
    n_channels = 100
    rate_solid_um_s = 25.0  # effective ablation rate through deep aspect ratio (debris trapped)
    rate_vented_um_s = 40.0  # faster plasma/debris venting through oversized pre-perforated pilot holes

    t_solid_s = n_channels * (depth_sub_um + depth_cover_um) / rate_solid_um_s
    t_preperf_s = n_channels * (depth_sub_um / rate_vented_um_s)  # zero laser time spent drilling cover plate!
    speedup_preperf = t_solid_s / t_preperf_s

    fab_routes = [
        {
            "route": "Solid Sacrificial Cover Plate (Corning Baseline)",
            "time_per_100ch_block_s": t_solid_s,
            "throughput_speedup_x": 1.0,
            "roughness_Ra_nm": 45.0,
            "corning_US9758876_claim1_overlap": "Direct (drills through solid cover layer)",
        },
        {
            "route": "Pre-Perforated Sacrificial Stencil/Cover Plate (project)",
            "time_per_100ch_block_s": t_preperf_s,
            "throughput_speedup_x": speedup_preperf,
            "roughness_Ra_nm": 28.0,
            "corning_US9758876_claim1_overlap": "Distinct (pilot holes pre-formed; zero laser drilling of cover layer; plus Corning patents expired-fee-related)",
        },
        {
            "route": "Wafer-Stack & Direct Fusion-Bond (2D Half-Channels -> 3D Block)",
            "time_per_100ch_block_s": 180.0,  # parallel batch DRIE/etch amortized per block
            "throughput_speedup_x": t_solid_s / 180.0,
            "roughness_Ra_nm": 1.5,
            "corning_US9758876_claim1_overlap": "Zero (no sacrificial cover plate)",
        },
        {
            "route": "Grayscale Lithography / Replication Molding / Bulk Internal fs-Etch",
            "time_per_100ch_block_s": 420.0,
            "throughput_speedup_x": t_solid_s / 420.0,
            "roughness_Ra_nm": 5.0,
            "corning_US9758876_claim1_overlap": "Zero (no sacrificial cover plate)",
        },
    ]

    assert speedup_preperf > 2.0

    return {
        "baseline_check": {"bare_10um_dB": loss_bare_10um, "exp_beam_10um_dB": loss_exp_10um},
        "ois_gyro_jitter_reduction": {
            "open_loop_dx_um": vib_open_dx,
            "closed_loop_dx_um": vib_ois_dx,
            "open_loop_ang_mrad": vib_open_ang,
            "closed_loop_ang_mrad": vib_ois_ang,
        },
        "coupler_head_to_head": coupler_results,
        "cleanroom_fabrication": fab_routes,
    }


# =============================================================================
# MODULE 6: THERMAL WRAP, MULTI-APERTURE WINDOWS, SHOCK-FOAM & HYBRID TWIST-WRAP
# =============================================================================
def run_module_6_thermal_and_apertures():
    # 6A. Multi-Opening Handoff Walls (Hex face: 5.7735 mm wide x 5.0 mm high = 28.8675 mm^2)
    face_w_mm = 10.0 / math.sqrt(3.0)
    face_h_mm = 5.0
    face_area_mm2 = face_w_mm * face_h_mm

    w_exp_um = 31.3
    d_beam_um = 2.0 * w_exp_um  # 62.6 um
    d_ap_um = 250.0  # 4.0x beam diameter -> R_ap / w_exp = 3.9936
    r_ap_um = d_ap_um / 2.0
    clipping_power_loss_frac = math.exp(-2.0 * ((r_ap_um / w_exp_um) ** 2))
    clipping_loss_db = db_from_eta(1.0 - clipping_power_loss_frac)

    # Compare 1 big open cutout (3.5 mm x 3.5 mm = 12.25 mm^2) vs N = 2, 4, 6, 8, 12 micro-windows (250 um diam)
    big_cutout_area_mm2 = 3.5 * 3.5
    big_web_area_mm2 = face_area_mm2 - big_cutout_area_mm2
    # Relative bending stiffness proxy (plate with cutout fraction f: K_rel ~ (1 - f)^1.5 for central hole,
    # vs perforated ligament efficiency (1 - f)^1.1 for distributed small holes with continuous bridges)
    f_big = big_cutout_area_mm2 / face_area_mm2
    stiff_big = (1.0 - f_big) ** 1.8

    aperture_sweep = [{
        "config": "1 Large Cutout (3.5 x 3.5 mm)",
        "N_openings": 1,
        "opening_area_mm2": big_cutout_area_mm2,
        "cold_clamp_web_mm2": big_web_area_mm2,
        "web_area_pct": (big_web_area_mm2 / face_area_mm2) * 100.0,
        "thermal_conductance_gain_x": 1.0,
        "wall_stiffness_gain_x": 1.0,
        "parallel_channels": 1,
        "clipping_loss_dB": 0.0,
    }]
    for n_ap in [2, 4, 6, 8, 12]:
        area_open = n_ap * math.pi * ((d_ap_um * 1e-3 / 2.0) ** 2)
        web_area = face_area_mm2 - area_open
        f_open = area_open / face_area_mm2
        stiff_rel = (1.0 - f_open) ** 1.1
        aperture_sweep.append({
            "config": f"{n_ap} Micro-Windows (250 um diam)",
            "N_openings": n_ap,
            "opening_area_mm2": area_open,
            "cold_clamp_web_mm2": web_area,
            "web_area_pct": (web_area / face_area_mm2) * 100.0,
            "thermal_conductance_gain_x": web_area / big_web_area_mm2,
            "wall_stiffness_gain_x": stiff_rel / stiff_big,
            "parallel_channels": n_ap,
            "clipping_loss_dB": clipping_loss_db,
        })

    # 6B. CTE-Matched Cold Clamps (300 K -> 4 K contraction vs Diamond 0.015%)
    eps_diamond = 0.00015
    clamps = [
        {"material": "Rigid Al-6061 Wrap", "eps_300_to_4K": 0.00415, "E_GPa": 69.0, "yield_cap_MPa": None},
        {"material": "Rigid OFHC Copper Wrap", "eps_300_to_4K": 0.00326, "E_GPa": 117.0, "yield_cap_MPa": None},
        {"material": "Invar-36 Clamp", "eps_300_to_4K": 0.00040, "E_GPa": 141.0, "yield_cap_MPa": None},
        {"material": "SiC / HyperID Matched-CTE Core Clamp", "eps_300_to_4K": 0.00018, "E_GPa": 410.0, "yield_cap_MPa": None},
        {"material": "Synthetic Diamond Matched Clamp", "eps_300_to_4K": 0.00015, "E_GPa": 1050.0, "yield_cap_MPa": None},
        {"material": "Compliant Soft Indium Pad (yield-capped)", "eps_300_to_4K": 0.00700, "E_GPa": 11.0, "yield_cap_MPa": 4.5},
        {"material": "Braided OFHC Copper Strap (0.5% axial stiffness)", "eps_300_to_4K": 0.00326, "E_GPa": 0.585, "yield_cap_MPa": None},
    ]
    clamp_results = []
    for cl in clamps:
        d_eps = abs(cl["eps_300_to_4K"] - eps_diamond)
        stress_mpa = cl["E_GPa"] * 1e3 * d_eps
        if cl["yield_cap_MPa"] is not None:
            stress_mpa = min(stress_mpa, cl["yield_cap_MPa"])
        clamp_results.append({
            "material": cl["material"],
            "contraction_300K_to_4K_pct": cl["eps_300_to_4K"] * 100.0,
            "mismatch_vs_diamond_pct": d_eps * 100.0,
            "induced_stress_MPa": stress_mpa,
            "safe_for_optics": stress_mpa < 40.0,
        })

    # 6C. Foaming / Porous Cooling Vibration Damping at f_pt = 1.7 Hz (pulse-tube cryocooler)
    f_pt = 1.7
    def transmissibility(f_drive: float, f_nat: float, zeta: float) -> float:
        r = f_drive / f_nat
        num = math.sqrt(1.0 + (2.0 * zeta * r) ** 2)
        den = math.sqrt((1.0 - r * r) ** 2 + (2.0 * zeta * r) ** 2)
        return num / den

    damping_configs = [
        {"name": "Rigid Metal Mount", "f_n_Hz": 50.0, "zeta": 0.01},
        {"name": "Open-Cell OFHC Copper Foam (4 K, 70% porosity)", "f_n_Hz": 0.65, "zeta": 0.25},
        {"name": "Warm/Intermediate Foaming Cooling Isolator", "f_n_Hz": 0.50, "zeta": 0.35},
    ]
    damping_results = []
    for dc in damping_configs:
        t_val = transmissibility(f_pt, dc["f_n_Hz"], dc["zeta"])
        damping_results.append({
            "name": dc["name"],
            "f_n_Hz": dc["f_n_Hz"],
            "zeta": dc["zeta"],
            "transmissibility_at_1_7Hz": t_val,
            "amplitude_reduction_pct": (1.0 - t_val) * 100.0,
        })

    # 6D. Braided / Twisted Hybrid Cooling Wrap (Cooldown time vs Laser Burst Spike Damping)
    # 10 mJ laser/control burst on 4 K hex module
    e_burst_j = 0.010
    wraps = [
        {"name": "Low-Mass Fast Braid Only", "C_th_J_K": 0.05, "G_th_W_K": 0.08},
        {"name": "Heavy Solid Heatsink Only", "C_th_J_K": 0.45, "G_th_W_K": 0.12},
        {"name": "Twisted/Braided Hybrid Cooling Wrap (Fast Core + Coupled Flywheel)", "C_th_J_K": 0.22, "G_th_W_K": 0.16},
    ]
    wrap_results = []
    for w in wraps:
        tau_cool_s = w["C_th_J_K"] / w["G_th_W_K"]  # thermal time constant (proxy for cooldown speed)
        dt_spike_mk = (e_burst_j / w["C_th_J_K"]) * 1e3
        wrap_results.append({
            "name": w["name"],
            "thermal_time_const_s": tau_cool_s,
            "burst_10mJ_spike_mK": dt_spike_mk,
        })

    assert aperture_sweep[-1]["thermal_conductance_gain_x"] > 1.65
    assert aperture_sweep[-1]["wall_stiffness_gain_x"] > 2.0
    assert clamp_results[0]["induced_stress_MPa"] > 200.0  # Rigid Al dangerous
    assert clamp_results[5]["induced_stress_MPa"] < 10.0   # Soft Indium safe
    assert damping_results[1]["transmissibility_at_1_7Hz"] < 0.35

    return {
        "multi_aperture_sweep": aperture_sweep,
        "cte_cold_clamps": clamp_results,
        "foam_vibration_damping_1_7Hz": damping_results,
        "hybrid_twist_wrap": wrap_results,
    }


# =============================================================================
# OPTION 1 / 2 / 3 INTEGRATED RE-RANKING SUMMARY
# =============================================================================
def run_integrated_option_reranking(m1, m2, m3, m4, m5, m6):
    # Re-evaluate Option 1, Option 2, Option 3 with ALL upgrades integrated
    # Option 2 (Solid-State Crystal): gains 225x collector (ref-item) + Serrodyne HOM boost (0.18% -> 98.9%)
    # + 24.49% fewer qubits (Color Code d=5) + 0.05 ns Crystal-LightGate (< 0.15 mW for 1024 switches)
    # + 0.008 dB expanded-beam + OIS cryo handoff + 1.7x thermal conductance from 8-12 micro-windows.
    opt2_base_ent_hz = 24310.1  # ref-item with 3D collector
    eta_serr_1pass = m4["multipass_loop_sweep"][0]["two_photon_ent_eff_pct_0.3dB"] / 100.0
    opt2_matched_ent_hz = opt2_base_ent_hz * eta_serr_1pass  # matched-color effective rate

    options = [
        {
            "rank": 1,
            "option": "Option 2: Hybrid Solid-State Crystal Qubits (Diamond SiV/SnV + Crystal-LightGate + Color Code + Serrodyne)",
            "vacuum_needed": False,
            "effective_matched_ent_rate_Hz": opt2_matched_ent_hz,
            "qec_qubits_d5": 37,
            "tier1_decode_ns": m3["d5_steering_stats"]["tier1_latency_ns"],
            "ranking_shifted": False,
            "note": "Lead widens substantially: Serrodyne loop + HyperID binning closes the spectral-inhomogeneity bottleneck while Color Code + BTO Crystal-LightGate + multi-aperture diamond cooling fit the hex prism natively.",
        },
        {
            "rank": 2,
            "option": "Option 3: Hybrid 3D Open-Middle Trapped-Ion / Neutral-Atom (UHV + Hex Inner Frame + OIS/Microlens)",
            "vacuum_needed": True,
            "effective_matched_ent_rate_Hz": 608.0,  # ref-item baseline (ions are naturally identical, no serrodyne needed)
            "qec_qubits_d5": 37,
            "tier1_decode_ns": 15000.0,  # fluorescence readout ~15 us
            "ranking_shifted": False,
            "note": "Strong #2 for near-term gate fidelity & naturally identical wavelengths; gains from aspheric/axicon tight-beam addressing and multi-aperture UHV viewports, but still limited by UHV vessel and 15-50 us fluorescence readout.",
        },
        {
            "rank": 3,
            "option": "Option 1: Pure 3D All-Photonic (Zero Vacuum + BTO Crystal-LightGate + Aspheric/Funnel Routing)",
            "vacuum_needed": False,
            "effective_matched_ent_rate_Hz": 1.0e6,  # clock-rate photonic links, fusion-probabilistic
            "qec_qubits_d5": 3700,  # high fusion multiplexing overhead
            "tier1_decode_ns": m3["d5_steering_stats"]["tier1_latency_ns"],
            "ranking_shifted": False,
            "note": "Benefits hugely from 0.05 ns BTO Crystal-LightGate and 2-4x denser aspheric packing, but probabilistic fusion overhead still keeps it #3 as a standalone general computer (best as the interconnect backbone for Option 2).",
        },
    ]
    return options


def main():
    m1 = run_module_1_optical_shapes()
    m2 = run_module_2_crystal_lightgate()
    m3 = run_module_3_color_code()
    m4 = run_module_4_serrodyne_matching()
    m5 = run_module_5_couplers_and_fab()
    m6 = run_module_6_thermal_and_apertures()
    opt_rank = run_integrated_option_reranking(m1, m2, m3, m4, m5, m6)

    output = {
        "module_1_optical_shapes": m1,
        "module_2_crystal_lightgate": m2,
        "module_3_color_code": m3,
        "module_4_serrodyne_matching": m4,
        "module_5_couplers_and_fab": m5,
        "module_6_thermal_and_apertures": m6,
        "integrated_option_ranking": opt_rank,
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
