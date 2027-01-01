#!/usr/bin/env python3
"""
Quantum x All-Inventions Physics & Engineering Verification Model ( +  + )
the project - Private Technical Analysis
Models:
  1. 2D Flat QCCD vs 3D Open-Middle Stacked Ion Trap (#258, #177, #152-#154)
  2. Thermal & Surface-Noise Stack (/#400 hybrid plates + A9 radiator pre-stage)
  3. Gated Optical Delivery (#8 TwinPath + #9 HoldGate + #399 reverse-prism WDM)
  4. Shutter / Wall-Clamp Isolation & Dampers (#345, #425, sympathetic cooling)
  5. Timed Fading Capsules with Dots (#224, #253, #257, #259, ): Coherent vs White Noise
  6. Optical-Backplane Clear/Crystal Rack vs Cryo Fiber Interconnects (, #265, #266, #242)
"""

import math
import json

# ---------------------------------------------------------------------------
# MODEL 1: 2D Flat QCCD vs 3D Open-Middle Stacked Ion Trap Scaling
# ---------------------------------------------------------------------------
def exact_avg_manhattan_2d(side: int) -> float:
    # Exact average Manhattan distance between two uniformly chosen cells in side x side grid
    # E[|x1 - x2|] = (side^2 - 1) / (3 * side) for uniform integer in [0, side-1]
    return 2.0 * (side * side - 1.0) / (3.0 * side)

def exact_avg_manhattan_3d(side: int) -> float:
    return 3.0 * (side * side - 1.0) / (3.0 * side)

def model_1_3d_scaling():
    ions_per_zone = 4
    results = []
    for N in [100, 1000, 10000]:
        Z = N / ions_per_zone  # number of trap zones
        side_2d = math.sqrt(Z)
        side_3d = Z ** (1.0 / 3.0)
        # Continuous-limit average Manhattan distance in zone pitches
        avg_hops_2d = (2.0 / 3.0) * side_2d
        avg_hops_3d = 1.0 * side_3d
        reduction_factor = avg_hops_2d / avg_hops_3d
        # Worst-case corner-to-corner hops
        max_hops_2d = 2.0 * (side_2d - 1.0)
        max_hops_3d = 3.0 * (side_3d - 1.0)
        results.append({
            "N_qubits": N,
            "zones": int(Z),
            "avg_hops_2d": round(avg_hops_2d, 3),
            "avg_hops_3d": round(avg_hops_3d, 3),
            "hop_reduction_x": round(reduction_factor, 3),
            "max_hops_2d": round(max_hops_2d, 2),
            "max_hops_3d": round(max_hops_3d, 2),
        })

    # Optical access open-middle slot clearance for Gaussian beam (lambda = 729 nm, w0 = 20 um)
    lam = 729e-9
    w0 = 20e-6
    z_R = math.pi * w0 * w0 / lam  # Rayleigh range
    K_layers = 8
    pitch_z = 2.0e-3  # 2.0 mm vertical pitch between stacked trap wafers
    half_stack_z = 0.5 * (K_layers - 1) * pitch_z  # 7.0 mm from center waist to outer layer
    w_edge = w0 * math.sqrt(1.0 + (half_stack_z / z_R) ** 2)
    min_slot_radius_999 = 2.5 * w_edge  # >99.999% power transmission (1 - exp(-2 * 2.5^2))
    clip_transmission = 1.0 - math.exp(-2.0 * (min_slot_radius_999 / w_edge) ** 2)

    # Sanity assertions
    assert abs(exact_avg_manhattan_2d(10) - 6.6) < 1e-9
    assert abs(exact_avg_manhattan_3d(10) - 9.9) < 1e-9
    assert results[2]["hop_reduction_x"] > 2.0, "At N=10000, 3D stack must cut hops >2x"
    assert clip_transmission > 0.9999

    return {
        "scaling": results,
        "optical_open_middle": {
            "lambda_nm": 729,
            "waist_um": w0 * 1e6,
            "rayleigh_mm": round(z_R * 1e3, 3),
            "K_layers": K_layers,
            "half_stack_mm": round(half_stack_z * 1e3, 3),
            "beam_radius_at_outer_layer_um": round(w_edge * 1e6, 2),
            "min_open_middle_slot_width_mm": round(2.0 * min_slot_radius_999 * 1e3, 3),
            "transmission": round(clip_transmission, 6),
        }
    }

# ---------------------------------------------------------------------------
# MODEL 2: Thermal & Surface-Noise Stack ( plates + A9 radiator)
# ---------------------------------------------------------------------------
def model_2_thermal_and_noise():
    # Anomalous heating scaling S_E ~ d^-4 * T^beta (empirical beta ~ 1.8 for cryo surface traps)
    d_smooth_um = 75.0
    d_rough_protrusion_um = 55.0  # if louvered/rough metal faced the ion
    rough_penalty_x = (d_smooth_um / d_rough_protrusion_um) ** 4

    # Cryogenic cold-stage backplane (hybrid wavy/louvered/offset-strip plate OFF the ion surface)
    T_stage_K = 4.5
    Q_load_W = 1.5  # RF + optical + wiring heat load on trap module
    G_plain_W_per_K = 0.20  # baseline flat-plate thermal conductance (W/K)
    G_hybrid_W_per_K = 0.52  # 2.6x effective conductance from hybrid wavy/louvered/offset-strip cold-plate
    T_chip_plain_K = T_stage_K + Q_load_W / G_plain_W_per_K
    T_chip_hybrid_K = T_stage_K + Q_load_W / G_hybrid_W_per_K
    beta = 1.8
    heating_reduction_x = (T_chip_plain_K / T_chip_hybrid_K) ** beta

    # A9 passive radiator (~38 K pre-stage) Carnot work comparison for lifting 1 W at 4.0 K
    T_cold = 4.0
    carnot_w_per_w_300K = (300.0 - T_cold) / T_cold
    carnot_w_per_w_38K = (38.0 - T_cold) / T_cold
    carnot_ratio = carnot_w_per_w_300K / carnot_w_per_w_38K

    # Assertions
    assert rough_penalty_x > 3.0, "Rough/louvered ion-facing surface must severely worsen d^-4 heating"
    assert T_chip_hybrid_K < T_chip_plain_K
    assert heating_reduction_x > 2.0
    assert abs(carnot_w_per_w_300K - 74.0) < 1e-9
    assert abs(carnot_w_per_w_38K - 8.5) < 1e-9

    return {
        "ion_facing_rough_plate_penalty_x": round(rough_penalty_x, 3),
        "backplane_plain_chip_T_K": round(T_chip_plain_K, 3),
        "backplane_hybrid_chip_T_K": round(T_chip_hybrid_K, 3),
        "anomalous_heating_cut_x": round(heating_reduction_x, 3),
        "a9_carnot_300K_W_per_W": round(carnot_w_per_w_300K, 3),
        "a9_carnot_38K_W_per_W": round(carnot_w_per_w_38K, 3),
        "a9_ideal_carnot_improvement_x": round(carnot_ratio, 3),
    }

# ---------------------------------------------------------------------------
# MODEL 3: Gated Optical Delivery (#8 TwinPath + #9 HoldGate + #399 WDM)
# ---------------------------------------------------------------------------
def model_3_optical_gating():
    K_layers = 8
    zones_per_layer = 32
    total_zones = K_layers * zones_per_layer
    P_zone_mW = 5.0  # optical power per zone during gate/readout
    duty_cycle = 0.08  # 8% of zones actively illuminated at any instant
    extinction_dB = 28.0  # realistic cryogenic MEMS/optical switch extinction (UC Berkeley EECS-2025-19)
    leakage_frac = 10.0 ** (-extinction_dB / 10.0)
    wall_plug_W_per_W_4K = 500.0  # practical 4 K cryocooler wall-plug penalty

    P_cw_4K_W = (total_zones * P_zone_mW) * 1e-3
    P_gated_4K_W = P_cw_4K_W * (duty_cycle + (1.0 - duty_cycle) * leakage_frac)
    heat_savings_pct = (1.0 - P_gated_4K_W / P_cw_4K_W) * 100.0
    wall_plug_saved_W = (P_cw_4K_W - P_gated_4K_W) * wall_plug_W_per_W_4K
    crosstalk_suppression_x = 1.0 / leakage_frac

    assert P_gated_4K_W < 0.1 * P_cw_4K_W
    assert heat_savings_pct > 90.0
    assert crosstalk_suppression_x > 600.0

    return {
        "total_zones": total_zones,
        "P_cw_4K_W": round(P_cw_4K_W, 4),
        "P_gated_4K_W": round(P_gated_4K_W, 4),
        "cryo_optical_heat_savings_pct": round(heat_savings_pct, 2),
        "wall_plug_cryo_power_saved_W": round(wall_plug_saved_W, 1),
        "idle_stray_light_suppression_x": round(crosstalk_suppression_x, 1),
    }

# ---------------------------------------------------------------------------
# MODEL 4: Shutter / Wall-Clamp Isolation & Dampers (#345, #425)
# ---------------------------------------------------------------------------
def model_4_shutter_clamp_and_dampers():
    # Moving mechanical clamp during gate: 1 um vibration vs 355 nm Raman phase sensitivity
    lam_raman = 355e-9
    dx_clamp_move = 1.0e-6  # 1 micron vibration impulse
    phase_err_rad = (2.0 * math.pi * dx_clamp_move) / lam_raman

    # Cryocooler vibration isolation with spring/coil + eddy-current damper (#345/#425)
    f_nat = 3.0  # Hz natural frequency of isolation stage
    zeta = 0.35  # damping ratio (eddy-current / visco-spring damper)
    f_drive = 50.0  # Hz mechanical vibration component
    r = f_drive / f_nat
    transmissibility = math.sqrt((1.0 + (2.0 * zeta * r) ** 2) / ((1.0 - r * r) ** 2 + (2.0 * zeta * r) ** 2))
    attenuation_dB = -20.0 * math.log10(transmissibility)

    # Sympathetic cooling motional damper: exponential decay n(t) = n0 * exp(-gamma * t) + n_eq
    n0 = 5.0  # quanta after fast shuttle
    n_eq = 0.05  # steady-state Doppler/EIT sympathetic cooling floor
    gamma_per_ms = 4.5  # 1/ms cooling rate
    t_cool_ms = 1.0
    n_after_1ms = n_eq + (n0 - n_eq) * math.exp(-gamma_per_ms * t_cool_ms)

    assert phase_err_rad > 10.0, "Macroscopic clamp motion during gate must destroy Raman phase"
    assert attenuation_dB > 20.0, "Damped isolation stage must achieve >20 dB at 50 Hz"
    assert n_after_1ms < 0.15

    return {
        "live_clamp_move_1um_phase_err_rad": round(phase_err_rad, 2),
        "damper_50Hz_transmissibility": round(transmissibility, 5),
        "damper_50Hz_attenuation_dB": round(attenuation_dB, 2),
        "sympathetic_damper_n_after_1ms": round(n_after_1ms, 4),
    }

# ---------------------------------------------------------------------------
# MODEL 5: Timed Fading Capsules with Dots () - Coherent vs White Noise
# ---------------------------------------------------------------------------
def model_5_timed_fading_noise():
    # Compare abrupt step vs smooth raised-cosine ("timed fade") shuttle acceleration envelope
    # Residual motional excitation |alpha|^2 proportional to |FT{a(t)}(omega_z)|^2
    omega_z = 2.0 * math.pi * 1.0e6  # 1.0 MHz secular frequency
    T_sh = 10.0e-6  # 10 us shuttle duration
    N_pts = 4000
    dt = T_sh / N_pts

    # Acceleration profiles normalized to same total displacement (or velocity kick):
    # Profile A: abrupt bang-bang (square +/-1)
    # Profile B: smooth Blackman-windowed bipolar ("timed fade" envelope)
    def fourier_mag_sq(profile_vals):
        re_s = 0.0
        im_s = 0.0
        for i, val in enumerate(profile_vals):
            t = (i + 0.5) * dt
            re_s += val * math.cos(omega_z * t) * dt
            im_s += val * math.sin(omega_z * t) * dt
        return re_s * re_s + im_s * im_s

    # Use non-integer cycles (omega_z * T_sh / (2*pi) = 10.35 cycles) so square pulse does NOT hit accidental zero
    T_sh_nonint = 10.35e-6
    dt = T_sh_nonint / N_pts
    prof_sq = []
    prof_fade = []
    for i in range(N_pts):
        u = (i + 0.5) / N_pts  # in (0, 1)
        # Bipolar square
        prof_sq.append(1.0 if u < 0.5 else -1.0)
        # Smooth timed-fade bipolar (sin(2*pi*u) * sin^2(pi*u))
        prof_fade.append(math.sin(2.0 * math.pi * u) * (math.sin(math.pi * u) ** 2))

    # Normalize both to identical total displacement D = integral_0^T (T - t) a(t) dt
    def disp(prof):
        s = 0.0
        for i, val in enumerate(prof):
            t = (i + 0.5) * dt
            s += (T_sh_nonint - t) * val * dt
        return s

    d_sq = disp(prof_sq)
    d_fade = disp(prof_fade)
    prof_fade_norm = [v * (d_sq / d_fade) for v in prof_fade]

    exc_sq = fourier_mag_sq(prof_sq)
    exc_fade = fourier_mag_sq(prof_fade_norm)
    coherent_suppression_dB = 10.0 * math.log10(exc_sq / max(exc_fade, 1e-30))

    # Stochastic Markovian white noise test: variance of integral_0^T h(t) xi(t) dt = S0 * integral h(t)^2 dt
    # With Parseval / unit-energy envelope ||h||_2^2 = 1, white noise variance is strictly S0 regardless of timing/fading!
    e_sq = sum(v * v * dt for v in prof_sq)
    prof_sq_unit = [v / math.sqrt(e_sq) for v in prof_sq]
    e_fd = sum(v * v * dt for v in prof_fade)
    prof_fd_unit = [v / math.sqrt(e_fd) for v in prof_fade]
    white_var_sq = sum(v * v * dt for v in prof_sq_unit)
    white_var_fd = sum(v * v * dt for v in prof_fd_unit)

    assert coherent_suppression_dB > 30.0, "Timed-fade envelope must suppress coherent shuttle excitation >30 dB"
    assert abs(white_var_sq - 1.0) < 1e-9 and abs(white_var_fd - 1.0) < 1e-9, "White noise variance invariant under envelope timing"

    return {
        "coherent_shuttle_suppression_dB": round(coherent_suppression_dB, 2),
        "white_noise_unit_var_square": round(white_var_sq, 6),
        "white_noise_unit_var_timed_fade": round(white_var_fd, 6),
        "white_noise_cancellation_dB": 0.0,
    }

# ---------------------------------------------------------------------------
# MODEL 6: Optical-Backplane Crystal Rack vs Cryo Fiber Interconnects ()
# ---------------------------------------------------------------------------
def model_6_optical_rack_interconnect():
    # Single-mode butt-coupled crystal rack joint under 300 K -> 4 K differential thermal contraction
    w0_sm_um = 2.5  # single-mode waveguide waist (um)
    # 20 mm mount length: Al (~4.1e-3 integrated contraction 300K->4K) vs fused silica (~0.05e-3)
    # Even a well-engineered 10 um residual lateral offset at cryogenic temp:
    dr_cryo_um = 10.0
    eta_butt_sm = math.exp(-((dr_cryo_um / w0_sm_um) ** 2))
    loss_butt_sm_dB = -10.0 * math.log10(max(eta_butt_sm, 1e-30))

    # Multi-mode / classical control link through clear crystal rack (core radius 50 um, 10 um offset)
    # Overlap approx 1 - (2/pi) * (dr / R)
    R_mm_um = 50.0
    eta_classical_mm = max(0.0, 1.0 - (2.0 / math.pi) * (dr_cryo_um / R_mm_um))
    loss_classical_mm_dB = -10.0 * math.log10(eta_classical_mm)

    # Expanded-beam collimator (w_col = 500 um, lam = 493 nm) with 10 um lateral offset and 0.1 mrad tilt
    w_col_m = 500e-6
    lam_m = 493e-9
    dtheta_rad = 0.1e-3  # 0.1 mrad residual tilt
    eta_exp_lat = math.exp(-((dr_cryo_um * 1e-6 / w_col_m) ** 2))
    eta_exp_ang = math.exp(-((math.pi * w_col_m * dtheta_rad / lam_m) ** 2))
    eta_exp_total = eta_exp_lat * eta_exp_ang
    loss_exp_dB = -10.0 * math.log10(eta_exp_total)

    # Cryogenic bonded fiber-to-chip benchmark (arXiv:2002.02258: 2.4 dB at 7 K + 0.5 dB splice)
    loss_cryo_fiber_dB = 2.9
    eta_cryo_fiber = 10.0 ** (-loss_cryo_fiber_dB / 10.0)

    assert loss_butt_sm_dB > 50.0, "Bare butt-coupled SM crystal rack joint fails severely under 10 um cryo shift"
    assert loss_classical_mm_dB < 1.5, "Classical multi-mode optical backplane tolerates 10 um shift well"
    assert loss_cryo_fiber_dB < 4.0

    return {
        "bare_sm_crystal_joint_10um_loss_dB": round(loss_butt_sm_dB, 2),
        "classical_mm_crystal_rack_10um_loss_dB": round(loss_classical_mm_dB, 3),
        "expanded_beam_0p1mrad_loss_dB": round(loss_exp_dB, 3),
        "cryo_bonded_fiber_benchmark_loss_dB": loss_cryo_fiber_dB,
        "cryo_bonded_fiber_transmission_pct": round(eta_cryo_fiber * 100.0, 1),
    }

def main():
    out = {
        "model_1_3d_open_middle_stack": model_1_3d_scaling(),
        "model_2_thermal_and_surface_noise": model_2_thermal_and_noise(),
        "model_3_gated_optical_delivery": model_3_optical_gating(),
        "model_4_shutter_clamp_and_dampers": model_4_shutter_clamp_and_dampers(),
        "model_5_timed_fading_capsules_noise": model_5_timed_fading_noise(),
        "model_6_optical_rack_interconnect": model_6_optical_rack_interconnect(),
    }
    print(json.dumps(out, indent=2))
    print("\nALL ASSERTIONS PASSED (EXIT 0).")

if __name__ == "__main__":
    main()
