#!/usr/bin/env python3
"""Deterministic public-safe physics study: fail-independent hybrid rocket feed,
post-unload deployable solar-arm battery recharger in LEO, diamond vs compound-eye
micro-lenslet optics + CVD diamond spreader, optical-diode limits, 3-stage build chain.

project concept  (Dec 11, 2026). Paper model only. Writes
results/sim_hybrid_rocket_solar_diamond.json and
HYBRID-ROCKET-SOLAR-DIAMOND-RECHARGER-REPORT.md next to this script's parent folder.
No randomness, no timestamps, no network. Standard library only.
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
G0 = 9.80665

def tag(v, t):
    return {"value": v, "tag": t}

# ----------------------------------------------------------------------------
# PART 1 - decoupled (fail-independent) hybrid rocket / engine feed
# ----------------------------------------------------------------------------
def part1():
    isp_chem = 360.0          # [ASSUMED] LOX/CH4 upper-stage vacuum Isp, s
    mr = 3.6                  # [ASSUMED] O/F mass ratio
    rho_ox, rho_f = 1141.0, 422.6   # [PUBLISHED] LOX and liquid methane density, kg/m3
    dp_pump = 8.0e6           # [ASSUMED] pump pressure rise, Pa (about 80 bar)
    eta_pump, eta_motor = 0.60, 0.88   # [ASSUMED]
    sp_motor = 3.0e3          # [ASSUMED] motor + inverter specific power, W/kg
    m_pumps = 0.25            # [ASSUMED] kg per kN for two electric pumps
    sp_batt = 250.0           # [ASSUMED] Wh/kg battery
    prop = 6000.0             # [ASSUMED] propellant load, kg
    dry_base = 1800.0         # [ASSUMED] baseline coupled electric-pump stage dry mass, kg
    payload_before, payload_after = 2500.0, 0.0   # [ASSUMED]
    ullage_p = 0.4e6          # [ASSUMED] pump-fed tank pressure, Pa
    pf_p = 2.5e6              # [ASSUMED] pressure-fed tank pressure, Pa
    sigma, rho_al = 300.0e6, 2700.0   # [ASSUMED] allowable stress, [PUBLISHED] Al density
    min_gauge = 0.002         # [ASSUMED] m
    gg_fixed, gg_per_kn = 15.0, 0.40   # [ASSUMED] gas-generator fallback mass
    check_valve_mass = 6.0    # [ASSUMED] isolation check valves + cross-plumbing, kg
    pf_pressurant = 40.0      # [ASSUMED] pressurant bottles + regulators for pressure-fed fallback, kg
    ep_power = 10.0e3         # [ASSUMED] Hall backup input power, W
    ep_kg_per_kw = 4.0        # [ASSUMED] thruster + PPU
    xenon = 150.0             # [ASSUMED] backup xenon load, kg
    xenon_tank_frac = 0.10    # [ASSUMED]
    thrusts = [25e3, 50e3, 100e3]

    # tank geometry
    m_ox = prop * mr / (mr + 1.0); m_fu = prop - m_ox
    vols = [m_ox / rho_ox * 1.05, m_fu / rho_f * 1.05]
    tanks = []
    for V in vols:
        r = (3.0 * V / (4.0 * math.pi)) ** (1.0 / 3.0)
        A = 4.0 * math.pi * r * r
        t_u = max(min_gauge, ullage_p * r / (2.0 * sigma))
        t_p = max(min_gauge, pf_p * r / (2.0 * sigma))
        tanks.append({"volume_m3": V, "radius_m": r, "area_m2": A,
                      "t_pumpfed_m": t_u, "t_pressfed_m": t_p,
                      "mass_pumpfed_kg": rho_al * A * t_u, "mass_pressfed_kg": rho_al * A * t_p})
    tank_pumpfed = sum(t["mass_pumpfed_kg"] for t in tanks)
    tank_pressfed = sum(t["mass_pressfed_kg"] for t in tanks)
    tank_penalty_pf = tank_pressfed - tank_pumpfed

    rows = []
    for F in thrusts:
        md = F / (isp_chem * G0)
        mo = md * mr / (mr + 1.0); mf = md - mo
        Q = mo / rho_ox + mf / rho_f
        P_hyd = Q * dp_pump
        P_elec = P_hyd / (eta_pump * eta_motor)
        burn_s = prop / md
        E_pump_kwh = P_elec * burn_s / 3.6e6
        m_motor = P_elec / sp_motor
        m_pump = m_pumps * F / 1e3
        m_batt_pump = E_pump_kwh * 1000.0 / sp_batt
        elec_loop = m_motor + m_pump + m_batt_pump
        add_pf = tank_penalty_pf + pf_pressurant + check_valve_mass  # fallback path adds tank penalty
        # dual-loop: baseline already has one electric loop; fallback pressure-fed adds tank penalty, pressurant, check valves
        gg_mass = gg_fixed + gg_per_kn * F / 1e3
        add_gg = gg_mass + check_valve_mass
        m_ep = ep_power / 1e3 * ep_kg_per_kw + xenon * xenon_tank_frac
        add_gg_ep = add_gg + m_ep
        ve = isp_chem * G0
        def dv(dry, pay):
            return ve * math.log((dry + prop + pay) / (dry + pay))
        def tw(dry, pay):
            return F / ((dry + prop + pay) * G0)
        base_dry = dry_base
        d_pf = base_dry + add_pf
        d_gg = base_dry + add_gg
        d_ggep = base_dry + add_gg_ep
        rows.append({
            "thrust_N": F, "mdot_kg_s": md, "volume_flow_m3_s": Q,
            "pump_hydraulic_W": P_hyd, "pump_electric_W": P_elec,
            "full_load_burn_s": burn_s, "pump_energy_full_load_kWh": E_pump_kwh,
            "electric_loop_mass_kg": {"motor_inverter": m_motor, "pumps": m_pump, "pump_battery": m_batt_pump, "total": elec_loop},
            "fallback_added_mass_kg": {
                "pressure_fed": {"tank_penalty": tank_penalty_pf, "pressurant": pf_pressurant, "check_valves": check_valve_mass, "total": add_pf},
                "gas_generator": {"gg_turbopump": gg_mass, "check_valves": check_valve_mass, "total": add_gg},
                "gas_generator_plus_hall_backup": {"gg_path": add_gg, "hall_thruster_ppu_tank": m_ep, "xenon": xenon, "total": add_gg_ep + xenon},
            },
            "dry_mass_kg": {"single_string": base_dry, "dual_pressure_fed": d_pf, "dual_gas_generator": d_gg,
                            "dual_gg_plus_hall": d_ggep + xenon},
            "delta_v_before_unload_m_s": {"single_string": dv(base_dry, payload_before), "dual_pressure_fed": dv(d_pf, payload_before),
                                         "dual_gas_generator": dv(d_gg, payload_before), "dual_gg_plus_hall": dv(d_ggep + xenon, payload_before)},
            "delta_v_after_unload_m_s": {"single_string": dv(base_dry, payload_after), "dual_pressure_fed": dv(d_pf, payload_after),
                                        "dual_gas_generator": dv(d_gg, payload_after), "dual_gg_plus_hall": dv(d_ggep + xenon, payload_after)},
            "liftoff_T_W_before_unload": {"single_string": tw(base_dry, payload_before), "dual_pressure_fed": tw(d_pf, payload_before),
                                          "dual_gas_generator": tw(d_gg, payload_before), "dual_gg_plus_hall": tw(d_ggep + xenon, payload_before)},
        })
        r0 = rows[-1]
        for k in ("dual_pressure_fed", "dual_gas_generator", "dual_gg_plus_hall"):
            r0.setdefault("delta_v_loss_before_unload_m_s", {})[k] = r0["delta_v_before_unload_m_s"]["single_string"] - r0["delta_v_before_unload_m_s"][k]
            r0.setdefault("delta_v_loss_after_unload_m_s", {})[k] = r0["delta_v_after_unload_m_s"]["single_string"] - r0["delta_v_after_unload_m_s"][k]

    # reliability
    q = {  # [ASSUMED] per-mission failure probabilities
        "electric_motor_inverter_controller": 0.008,
        "pump_power_bus_battery": 0.006,
        "electric_pumps": 0.004,
        "electric_path_valves": 0.003,
        "electric_path_check_valve_closed": 0.001,
        "pressurant_regulator_valves": 0.005,
        "pressure_fed_path_check_valve_closed": 0.001,
        "gas_generator_turbine": 0.006,
        "gg_path_valves": 0.003,
        "gg_path_check_valve_closed": 0.001,
        "shared_chamber_injector_nozzle": 0.002,
        "shared_tanks_manifold": 0.001,
        "hall_thruster_ppu_xenon": 0.020,
    }
    qE = 1.0 - (1 - q["electric_motor_inverter_controller"]) * (1 - q["pump_power_bus_battery"]) * (1 - q["electric_pumps"]) * (1 - q["electric_path_valves"]) * (1 - q["electric_path_check_valve_closed"])
    qP = 1.0 - (1 - q["pressurant_regulator_valves"]) * (1 - q["pressure_fed_path_check_valve_closed"])
    qG = 1.0 - (1 - q["gas_generator_turbine"]) * (1 - q["gg_path_valves"]) * (1 - q["gg_path_check_valve_closed"])
    q_shared = 1.0 - (1 - q["shared_chamber_injector_nozzle"]) * (1 - q["shared_tanks_manifold"])
    qS = qE  # single-string coupled electric pump feed
    qEP = q["hall_thruster_ppu_xenon"]
    betas = [0.0, 0.01, 0.05, 0.10, 0.20]
    rel = []
    for b in betas:
        def dual_q(qa, qb):
            # beta-factor model with geometric-mean common-cause term
            return (1 - b) * qa * (1 - b) * qb + b * math.sqrt(qa * qb)
        Qpf = dual_q(qE, qP)
        Qgg = dual_q(qE, qG)
        ht_single = 1 - (1 - qS) * (1 - q_shared)
        ht_pf = 1 - (1 - Qpf) * (1 - q_shared)
        ht_gg = 1 - (1 - Qgg) * (1 - q_shared)
        any_single = ht_single * qEP
        any_gg = ht_gg * qEP
        rel.append({
            "beta": b,
            "feed_failure_single_string": qS,
            "feed_failure_dual_pressure_fed": Qpf,
            "feed_failure_dual_gas_generator": Qgg,
            "high_thrust_failure_single_string": ht_single,
            "high_thrust_failure_dual_pressure_fed": ht_pf,
            "high_thrust_failure_dual_gas_generator": ht_gg,
            "high_thrust_reliability_single_string": 1 - ht_single,
            "high_thrust_reliability_dual_pressure_fed": 1 - ht_pf,
            "high_thrust_reliability_dual_gas_generator": 1 - ht_gg,
            "feed_failure_ratio_single_over_dual_gg": qS / Qgg,
            "any_propulsion_failure_single_string_plus_hall": ht_single * qEP,
            "any_propulsion_failure_dual_gg_plus_hall": ht_gg * qEP,
            "shared_floor_high_thrust_failure": q_shared,
        })
    # beta where dual GG feed failure equals single string (crossover), solve linearly-ish by scan
    def qgg_b(b):
        return (1 - b) ** 2 * qE * qG + b * math.sqrt(qE * qG)
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if qgg_b(mid) < qS: lo = mid
        else: hi = mid
    beta_cross = 0.5 * (lo + hi)
    # beta where dual high-thrust failure equals single-string high-thrust failure
    def htgg_b(b):
        return 1 - (1 - qgg_b(b)) * (1 - q_shared)
    qgg_beta1 = qgg_b(1.0)
    htgg_beta1 = htgg_b(1.0)
    ht_single = 1 - (1 - qS) * (1 - q_shared)
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if htgg_b(mid) < ht_single: lo = mid
        else: hi = mid
    beta_cross_ht = 0.5 * (lo + hi)
    return {
        "inputs": {
            "isp_chem_s": tag(isp_chem, "ASSUMED"), "mixture_ratio": tag(mr, "ASSUMED"),
            "rho_lox_kg_m3": tag(rho_ox, "PUBLISHED"), "rho_lch4_kg_m3": tag(rho_f, "PUBLISHED"),
            "pump_pressure_rise_Pa": tag(dp_pump, "ASSUMED"), "eta_pump": tag(eta_pump, "ASSUMED"),
            "eta_motor_inverter": tag(eta_motor, "ASSUMED"), "motor_specific_W_kg": tag(sp_motor, "ASSUMED"),
            "propellant_kg": tag(prop, "ASSUMED"), "baseline_dry_kg": tag(dry_base, "ASSUMED"),
            "payload_before_unload_kg": tag(payload_before, "ASSUMED"),
            "tank_ullage_pumpfed_Pa": tag(ullage_p, "ASSUMED"), "tank_pressure_pressfed_Pa": tag(pf_p, "ASSUMED"),
            "tank_allowable_stress_Pa": tag(sigma, "ASSUMED"), "min_gauge_m": tag(min_gauge, "ASSUMED"),
            "battery_Wh_kg": tag(sp_batt, "ASSUMED"),
            "hall_backup_power_W": tag(ep_power, "ASSUMED"), "xenon_kg": tag(xenon, "ASSUMED"),
        },
        "tanks": tanks, "tank_mass_pumpfed_kg": tank_pumpfed, "tank_mass_pressfed_kg": tank_pressfed,
        "tank_penalty_pressure_fed_kg": tank_penalty_pf,
        "thrust_rows": rows,
        "failure_probabilities_assumed": q,
        "path_failure": {"electric_path_qE": qE, "pressure_fed_path_qP": qP, "gas_generator_path_qG": qG,
                         "shared_chamber_tanks_q": q_shared, "hall_backup_qEP": qEP},
        "reliability_vs_beta": rel,
        "beta_crossover_dual_gg_feed_equals_single": beta_cross,
        "beta_crossover_dual_gg_high_thrust_equals_single": beta_cross_ht,
        "dual_gg_feed_failure_at_beta_1": qgg_beta1,
        "dual_gg_high_thrust_failure_at_beta_1": htgg_beta1,
        "single_high_thrust_failure": ht_single,
    }

# ----------------------------------------------------------------------------
# PART 2 - post-unload deployable solar-arm battery recharger in LEO
# ----------------------------------------------------------------------------
def part2(p1):
    alt = 400e3
    mu = 3.986004418e14; Re = 6378137.0
    T_kep = 2 * math.pi * math.sqrt((Re + alt) ** 3 / mu) / 60.0
    T_orb = 92.5      # [PUBLISHED-brief] min
    t_sun = 57.0      # min
    t_ecl = 35.5      # min
    S = 1361.0        # [PUBLISHED] AM0 W/m2
    eta_cell = 0.32   # [PUBLISHED] 1-sun multi-junction
    packing = 0.85    # [ASSUMED]
    mppt = 0.95       # [ASSUMED]
    eta_chg = 0.90    # [ASSUMED] charge efficiency
    areas = [10.0, 30.0, 100.0]
    batts = [50.0, 200.0, 500.0]   # kWh
    sp_batt = 250.0
    sp_array = [100.0, 150.0]      # [PUBLISHED] ROSA-class W/kg range
    arm_fixed, arm_per_m2 = 3.0, 0.42   # [ASSUMED] deploy arm + bay door mechanism kg
    sun_h = t_sun / 60.0
    arrays = []
    for A in areas:
        P_bol = S * A * eta_cell * packing
        P_bus = P_bol * mppt
        E_store = P_bus * sun_h * eta_chg   # Wh per sunlit pass
        P_bol_kW = P_bol / 1000.0
        mass_arr = {str(int(s)): P_bol / s for s in sp_array}
        m_arm = arm_fixed + arm_per_m2 * A
        arrays.append({"area_m2": A, "bol_array_power_W": P_bol, "bus_power_W": P_bus,
                       "stored_Wh_per_sunlit_pass": E_store,
                       "array_mass_kg": mass_arr, "arm_mechanism_mass_kg": m_arm,
                       "array_plus_arm_kg": {k: v + m_arm for k, v in mass_arr.items()},
                       "specific_power_with_arm_W_kg": {k: P_bol / (v + m_arm) for k, v in mass_arr.items()}})
    grid = []
    for a in arrays:
        for B in batts:
            E_b = B * 1000.0
            n_orb = E_b / a["stored_Wh_per_sunlit_pass"]
            hrs = n_orb * T_orb / 60.0
            sun_hrs = n_orb * sun_h
            grid.append({"area_m2": a["area_m2"], "battery_kWh": B, "battery_mass_kg": E_b / sp_batt,
                         "orbits_to_full": n_orb, "hours_to_full": hrs, "sunlit_hours_to_full": sun_hrs,
                         "days_to_full": hrs / 24.0})

    # extra delta-v per recharge cycle, post-unload tug
    # tug mass after unload = dual GG dry + arms/array/battery + xenon already in dry
    r50 = [r for r in p1["thrust_rows"] if r["thrust_N"] == 50e3][0]
    dry_gg = r50["dry_mass_kg"]["dual_gas_generator"]
    isp_chem = 360.0
    eta_pump, eta_motor = 0.60, 0.88
    P_elec = r50["pump_electric_W"]; md = r50["mdot_kg_s"]
    pump_J_per_kg = P_elec / md
    rem_props = [500.0, 1500.0, 3000.0]   # [ASSUMED] chemical propellant remaining after unload
    chem = []
    ep = []
    eta_ppu, eta_thr = 0.92, 0.55          # [ASSUMED]
    isps_ep = [1500.0, 2000.0, 3000.0]
    for a in arrays:
        for B in batts:
            m_sys = a["array_plus_arm_kg"]["100"] + B * 1000.0 / sp_batt   # heavier array end 100 W/kg
            E_J = B * 3.6e6
            prop_pumpable = E_J / pump_J_per_kg
            for rp in rem_props:
                used = min(rp, prop_pumpable)
                m0 = dry_gg + m_sys + rp
                dv = isp_chem * G0 * math.log(m0 / (m0 - used))
                chem.append({"area_m2": a["area_m2"], "battery_kWh": B, "remaining_propellant_kg": rp,
                             "propellant_pumpable_by_battery_kg": prop_pumpable,
                             "propellant_used_kg": used, "limited_by": "battery" if prop_pumpable < rp else "propellant",
                             "tug_mass_kg": m0, "extra_dv_m_s": dv,
                             "pump_energy_for_remaining_kWh": rp * pump_J_per_kg / 3.6e6})
            for isp in isps_ep:
                ve = isp * G0
                E_jet = E_J * eta_ppu * eta_thr
                mp = 2.0 * E_jet / ve ** 2
                m0 = dry_gg + m_sys + 150.0   # xenon load carried
                dv = ve * math.log(m0 / (m0 - mp))
                F = 2.0 * ep_thrust_power(B, a) * eta_ppu * eta_thr / ve
                ep.append({"area_m2": a["area_m2"], "battery_kWh": B, "isp_s": isp,
                           "jet_energy_J": E_jet, "xenon_used_kg": mp, "tug_mass_kg": m0,
                           "extra_dv_m_s": dv, "thrust_N_if_battery_feeds_thruster_at_array_power": F,
                           "burn_time_h_at_array_power": E_J / ep_thrust_power(B, a) / 3600.0,
                           "xenon_margin_kg": 150.0 - mp})
    return {
        "orbit": {"altitude_km": tag(400, "ASSUMED"), "kepler_period_min": tag(T_kep, "DERIVED"),
                  "stated_period_min": tag(T_orb, "PUBLISHED"), "stated_minus_kepler_min": T_orb - T_kep,
                  "sunlit_min": tag(t_sun, "PUBLISHED"), "eclipse_min": tag(t_ecl, "PUBLISHED"),
                  "sunlit_plus_eclipse_min": t_sun + t_ecl, "AM0_W_m2": tag(S, "PUBLISHED")},
        "inputs": {"cell_eff_1sun": tag(eta_cell, "PUBLISHED"), "packing": tag(packing, "ASSUMED"),
                   "mppt": tag(mppt, "ASSUMED"), "charge_eff": tag(eta_chg, "ASSUMED"),
                   "battery_Wh_kg": tag(sp_batt, "ASSUMED"), "array_W_kg": tag(sp_array, "PUBLISHED"),
                   "arm_fixed_kg": tag(arm_fixed, "ASSUMED"), "arm_per_m2_kg": tag(arm_per_m2, "ASSUMED"),
                   "eta_ppu": tag(eta_ppu, "ASSUMED"), "eta_hall": tag(eta_thr, "ASSUMED"),
                   "pump_J_per_kg_propellant": tag(pump_J_per_kg, "DERIVED"), "tug_dry_dual_gg_kg": dry_gg},
        "arrays": arrays, "recharge_grid": grid,
        "chemical_relight_dv": chem, "hall_dv": ep,
    }

def ep_thrust_power(B, a):
    return a["bus_power_W"]

# ----------------------------------------------------------------------------
# PART 3 - diamond lenses vs compound-eye micro-lenslets + CVD diamond spreader; optical diodes
# ----------------------------------------------------------------------------
def planck_fraction_above(lam_m, T):
    # fraction of blackbody exitance at wavelengths > lam, series expansion of integral
    c2 = 1.438776877e-2
    x = c2 / (lam_m * T)
    s = 0.0
    for n in range(1, 2000):
        s += math.exp(-n * x) / n * (x ** 3 + 3 * x ** 2 / n + 6 * x / n ** 2 + 6 / n ** 3)
    return 1.0 - 15.0 / math.pi ** 4 * s

def part3():
    S = 1361.0
    th_s = 0.267   # deg [PUBLISHED]
    n_d = 2.417    # [PUBLISHED] diamond
    n_fs = 1.4585  # [PUBLISHED] fused silica near 589 nm
    n_si = 1.41    # [PUBLISHED] optical silicone approx
    rho_d = 3515.0 # [PUBLISHED]
    Cs = [1, 5, 10, 25, 50, 100]
    R1 = ((n_d - 1) / (n_d + 1)) ** 2
    T2_bare = (1 - R1) ** 2
    Rfs = ((n_fs - 1) / (n_fs + 1)) ** 2
    sin_s = math.sin(math.radians(th_s))
    conc = []
    for C in Cs:
        row = {"C": C}
        for name, n in (("diamond", n_d), ("fused_silica", n_fs), ("silicone", n_si)):
            cmax = n * n / sin_s ** 2
            arg = n / math.sqrt(C)
            th_acc = 90.0 if arg >= 1.0 else math.degrees(math.asin(arg))
            row[name] = {"C_max_3D": cmax, "acceptance_half_angle_deg": th_acc,
                         "tracking_margin_deg": th_acc - th_s,
                         "C_over_Cmax": C / cmax}
        # 2-D line concentrator acceptance for comparison
        arg2 = n_fs / C
        row["fused_silica_2D"] = {"C_max_2D": n_fs / sin_s, "acceptance_half_angle_deg": 90.0 if arg2 >= 1 else math.degrees(math.asin(arg2)),
                                  }
        row["fused_silica_2D"]["tracking_margin_deg"] = row["fused_silica_2D"]["acceptance_half_angle_deg"] - th_s
        conc.append(row)

    # lens mass
    t_diamond_lens = [0.003, 0.005, 0.010]   # [ASSUMED] mean solid lens thickness
    diamond_lens_kg_m2 = {str(t): rho_d * t for t in t_diamond_lens}
    lenslet_kg_m2 = 0.6       # [ASSUMED] within brief "< 1 kg/m2"
    fresnel_T = 0.88         # [ASSUMED] Fresnel groove + draft transmission
    ar_surface_residual = 0.005   # [ASSUMED] broadband AR residual per surface

    # efficiency vs C
    eta = {1: 0.32, 5: 0.36, 10: 0.38, 25: 0.40, 50: 0.41, 100: 0.42}   # [ASSUMED] inside published 38-42% concentrated band
    cell_kg_m2_cell = 0.85     # [ASSUMED] multi-junction cell + interconnect per m2 of cell
    substrate_kg_m2 = 0.50    # [ASSUMED] panel substrate / wiring per m2 of aperture for flat 1-sun
    spreaders_mm = [0.2, 0.3, 0.5]
    k = {"CVD_diamond": 2000.0, "copper": 400.0, "aluminium": 205.0, "fused_silica": 1.38}   # [PUBLISHED] W/m-K
    cell_side = 0.003         # [ASSUMED] small cell side, m
    a_cell = cell_side / math.sqrt(math.pi)   # equal-area radius
    optics_T_lenslet = fresnel_T * (1 - ar_surface_residual) ** 2
    optics_T_diamond_bare = T2_bare
    optics_T_diamond_ar = (1 - ar_surface_residual) ** 2

    optics_rows = []
    for C in Cs:
        for tmm in spreaders_mm:
            t = tmm / 1000.0
            b = a_cell * math.sqrt(C)   # spreader tile radius per cell = aperture share radius
            temps = {}
            for mat, kk in k.items():
                # lateral spreading, edge-sink tile: dT per W
                if C > 1:
                    R_lat = math.log(b / a_cell) / (2 * math.pi * kk * t)
                else:
                    R_lat = 0.0
                R_thru = t / (kk * math.pi * a_cell ** 2)
                temps[mat] = {"R_lateral_K_W": R_lat, "R_through_K_W": R_thru}
            Topt = optics_T_lenslet
            P_opt_cell = S * C * Topt * math.pi * a_cell ** 2   # optical power on one cell
            Q_heat = P_opt_cell * (1 - eta[C])
            for mat in temps:
                temps[mat]["heat_W_per_cell"] = Q_heat
                temps[mat]["dT_lateral_K"] = Q_heat * temps[mat]["R_lateral_K_W"]
                temps[mat]["dT_through_K"] = Q_heat * temps[mat]["R_through_K_W"]
            row = {"C": C, "spreader_mm": tmm, "cell_area_fraction": 1.0 / C, "cell_area_saved_fraction": 1 - 1.0 / C,
                   "tile_radius_over_cell_radius": math.sqrt(C), "cell_eta": eta[C], "temps": temps}
            for mat in temps:
                row["temps"][mat]["dT_lateral_minus_diamond_K"] = temps[mat]["dT_lateral_K"] - temps["CVD_diamond"]["dT_lateral_K"]
            # mass per m2 aperture
            m_cell = cell_kg_m2_cell / C
            m_spr = rho_d * t / C
            m_opt = lenslet_kg_m2
            m_total = m_opt + m_cell + m_spr + (substrate_kg_m2 if C == 1 else substrate_kg_m2 / C)
            P_ap = S * Topt * eta[C]
            m_d_lens = {str(tt): rho_d * tt + m_cell + m_spr + (substrate_kg_m2 if C == 1 else substrate_kg_m2 / C) for tt in t_diamond_lens}
            row["mass_kg_m2"] = {"lenslet_array": m_opt, "cells": m_cell, "diamond_spreader": m_spr,
                                 "substrate": substrate_kg_m2 if C == 1 else substrate_kg_m2 / C,
                                 "compound_eye_total": m_total,
                                 "solid_diamond_lens_total": m_d_lens}
            row["power_W_m2"] = {"compound_eye": P_ap,
                                 "solid_diamond_bare": S * optics_T_diamond_bare * eta[C],
                                 "solid_diamond_AR": S * optics_T_diamond_ar * eta[C]}
            row["W_per_kg"] = {"compound_eye": P_ap / m_total,
                               "solid_diamond_bare_5mm": S * optics_T_diamond_bare * eta[C] / m_d_lens["0.005"],
                               "solid_diamond_AR_5mm": S * optics_T_diamond_ar * eta[C] / m_d_lens["0.005"]}
            optics_rows.append(row)

    # flat 1-sun reference W/kg: no lenslet, cell covers aperture, no spreader needed beyond substrate
    m_flat = cell_kg_m2_cell + substrate_kg_m2
    P_flat = S * eta[1]
    flat_ref = {"mass_kg_m2": m_flat, "power_W_m2": P_flat, "W_per_kg": P_flat / m_flat}
    # diamond lens mass vs lenslet ratio
    mass_ratio = {str(t): rho_d * t / lenslet_kg_m2 for t in t_diamond_lens}

    # optical diode limits
    T_sun = 5772.0   # [PUBLISHED] solar effective temperature
    f_above_1800 = planck_fraction_above(1.8e-6, T_sun)
    f_above_1100 = planck_fraction_above(1.1e-6, T_sun)
    # etendue / reciprocity: isotropic radiance cannot be raised by a passive linear device
    diode = {
        "second_law_note": "A passive linear reciprocal optic cannot raise radiance above the source value or move heat from the colder cell to a hotter reservoir; an ideal one-way element on isotropic thermal light would allow that, so it cannot.",
        "etendue_note": "Concentration limit C_max = n^2 / sin^2(theta_s) (3-D); a passive diode does not change etendue.",
        "C_max_3D_silicone": n_si ** 2 / sin_s ** 2,
        "C_max_3D_fused_silica": n_fs ** 2 / sin_s ** 2,
        "C_max_3D_diamond": n_d ** 2 / sin_s ** 2,
        "solar_fraction_blackbody_above_1800nm": f_above_1800,
        "solar_fraction_blackbody_above_1100nm": f_above_1100,
    }
    # Faraday isolator mass estimate
    faraday = {
        "band": "narrow, set by rotator dispersion and polarizer",
        "magnet_note": "needs permanent magnets or coils around the rotator; mass scales with aperture",
        "use": "one known beam, one direction, one band; not a broadband solar collector gain",
    }
    # where directional/spectral trapping wins
    R_bare_cell = 0.30        # [ASSUMED] bare multi-junction front reflectance, broadband average
    R_ar_cell = 0.03          # [ASSUMED] broadband AR residual on cell
    cold_mirror_reject = 0.90 # [ASSUMED] share of > 1800 nm rejected by cold mirror
    alpha_ir = 0.90           # [ASSUMED] absorptance of cell stack for rejected-band IR if not rejected
    trap_gain = 0.02          # [ASSUMED] cavity light trapping raises usable absorbed fraction by 2% relative-to-absolute
    recycle_gain = 0.005      # [ASSUMED] photon recycling absolute efficiency gain on high-quality MJ cell
    a0 = 1 - R_bare_cell
    a_ar = 1 - R_ar_cell
    # absorbed usable: AR helps; cold mirror removes IR heat but not usable power (usable band < 1800 nm)
    usable0 = a0
    usable_ar = a_ar
    usable_trap = min(1.0, a_ar * (1 + trap_gain))
    eps_ir = 0.85             # [ASSUMED] IR emittance of array back side
    sigma_sb = 5.670374419e-8
    T_rad = 330.0             # [ASSUMED] operating radiator/back temperature K
    rad_W_m2 = eps_ir * sigma_sb * T_rad ** 4
    rad_kg_m2 = 3.0           # [ASSUMED] radiator areal mass incl. structure
    trap_rows = []
    for C in [1, 10, 50, 100]:
        Pin = S * C
        heat_bare = Pin * a0 * (1 - eta[C]) + Pin * f_above_1800 * alpha_ir * (1 - a0) * 0  # keep simple below
        # absorbed total = usable-band absorbed + IR absorbed
        abs_usable_bare = Pin * (1 - f_above_1800) * (1 - R_bare_cell)
        abs_ir_bare = Pin * f_above_1800 * alpha_ir
        abs_usable_ar = Pin * (1 - f_above_1800) * (1 - R_ar_cell)
        abs_ir_ar = Pin * f_above_1800 * alpha_ir
        abs_ir_cm = abs_ir_ar * (1 - cold_mirror_reject)
        abs_usable_trap = min(Pin * (1 - f_above_1800), abs_usable_ar * (1 + trap_gain))
        elec_bare = abs_usable_bare * eta[C]
        elec_ar = abs_usable_ar * eta[C]
        elec_trap = abs_usable_trap * eta[C] * (1 + recycle_gain)
        heat = lambda absu, absi, el: absu + absi - el
        h0 = heat(abs_usable_bare, abs_ir_bare, elec_bare)
        h1 = heat(abs_usable_ar, abs_ir_ar, elec_ar)
        h2 = heat(abs_usable_ar, abs_ir_cm, elec_ar)
        h3 = heat(abs_usable_trap, abs_ir_cm, elec_trap)
        trap_rows.append({
            "C": C, "incident_W_m2": Pin,
            "usable_absorbed_fraction_bare": (1 - f_above_1800) * (1 - R_bare_cell),
            "usable_absorbed_fraction_AR": (1 - f_above_1800) * (1 - R_ar_cell),
            "usable_absorbed_fraction_AR_trap": min(1 - f_above_1800, (1 - f_above_1800) * (1 - R_ar_cell) * (1 + trap_gain)),
            "electric_W_m2": {"bare": elec_bare, "AR": elec_ar, "AR_coldmirror_trap_recycle": elec_trap},
            "heat_W_m2": {"bare": h0, "AR": h1, "AR_coldmirror": h2, "AR_coldmirror_trap_recycle": h3},
            "heat_cut_vs_bare_fraction": (h0 - h3) / h0,
            "heat_cut_coldmirror_vs_AR_fraction": (h1 - h2) / h1,
            "radiator_mass_saved_coldmirror_vs_AR_kg_per_m2": (h1 - h2) / rad_W_m2 * rad_kg_m2,
            "energy_balance_residual_W_m2": {"bare": Pin - h0 - elec_bare - (Pin - abs_usable_bare - abs_ir_bare),
                                             "stack": Pin - h3 - elec_trap - (Pin - abs_usable_trap - abs_ir_cm)},
            "radiator_area_m2_per_m2_aperture": {"bare": h0 / rad_W_m2, "stack": h3 / rad_W_m2},
            "radiator_mass_kg_per_m2_aperture": {"bare": h0 / rad_W_m2 * rad_kg_m2, "stack": h3 / rad_W_m2 * rad_kg_m2},
            "radiator_mass_saved_kg_per_m2": (h0 - h3) / rad_W_m2 * rad_kg_m2,
            "electric_gain_vs_bare_fraction": (elec_trap - elec_bare) / elec_bare,
        })
    return {
        "inputs": {"solar_half_angle_deg": tag(th_s, "PUBLISHED"), "n_diamond": tag(n_d, "PUBLISHED"),
                   "n_fused_silica": tag(n_fs, "PUBLISHED"), "n_silicone": tag(n_si, "PUBLISHED"),
                   "rho_diamond": tag(rho_d, "PUBLISHED"), "k_W_mK": tag(k, "PUBLISHED"),
                   "lenslet_kg_m2": tag(lenslet_kg_m2, "ASSUMED"), "fresnel_T": tag(fresnel_T, "ASSUMED"),
                   "cell_side_m": tag(cell_side, "ASSUMED"), "cell_eta_by_C": tag(eta, "ASSUMED")},
        "diamond_fresnel": {"R_per_surface": R1, "two_surface_bare_transmission": T2_bare,
                            "two_surface_bare_loss": 1 - T2_bare,
                            "fused_silica_R_per_surface": Rfs,
                            "fused_silica_two_surface_bare_loss": 1 - (1 - Rfs) ** 2},
        "concentration": conc,
        "diamond_lens_mass_kg_m2": diamond_lens_kg_m2,
        "diamond_lens_over_lenslet_mass_ratio": mass_ratio,
        "flat_1sun_reference": flat_ref,
        "optics_rows": optics_rows,
        "optical_diode": diode, "faraday": faraday,
        "trapping_rows": trap_rows,
        "trapping_inputs": {"R_bare_cell": tag(R_bare_cell, "ASSUMED"), "R_ar_cell": tag(R_ar_cell, "ASSUMED"),
                            "cold_mirror_reject": tag(cold_mirror_reject, "ASSUMED"), "alpha_ir": tag(alpha_ir, "ASSUMED"),
                            "trap_gain": tag(trap_gain, "ASSUMED"), "recycle_gain": tag(recycle_gain, "ASSUMED"),
                            "radiator_T_K": tag(T_rad, "ASSUMED"), "radiator_W_m2": tag(rad_W_m2, "DERIVED"),
                            "radiator_kg_m2": tag(rad_kg_m2, "ASSUMED"), "T_sun_K": tag(T_sun, "PUBLISHED")},
    }

def build_chain():
    return [
        {"stage": 1, "name": "Today's hardware",
         "items": ["LOX/CH4 upper-stage engine with one electric pump loop or one turbine loop",
                   "fixed body-mounted solar panels", "flat 1-sun multi-junction cells",
                   "standard check valves and battery"]},
        {"stage": 2, "name": "Compound-eye optics + CVD diamond spreader",
         "items": ["fused-silica or silicone Fresnel micro-lenslet array under 1 kg/m2",
                   "small multi-junction cells at moderate concentration",
                   "0.2-0.5 mm CVD diamond heat spreader under each cell tile",
                   "broadband AR coat, cold-mirror IR rejection above 1800 nm, cavity light trapping"]},
        {"stage": 3, "name": "Full fail-independent hybrid tug with post-unload solar arms",
         "items": ["electric pump loop and separate pressure-fed or gas-generator fallback, isolated by check valves, no shared shaft",
                   "optional independent Hall thruster backup with its own xenon",
                   "deployable arms that extend from the empty bay after payload unload and unfold solar arrays",
                   "battery recharge in sunlight, then chemical relight or electric-thruster burn"]},
    ]

def fmt(x):
    if isinstance(x, bool):
        return str(x)
    if isinstance(x, int):
        return str(x)
    if isinstance(x, float):
        return format(x, ".6g")
    return str(x)

def report(R):
    L = []
    A = L.append
    p1, p2, p3 = R["part1"], R["part2"], R["part3"]
    A("# Hybrid Rocket Feed, Post-Unload Solar-Arm Recharger, Diamond / Compound-Eye Optics (public study)")
    A("")
    A("Run: Fri Dec 11, 2026, evening PT (America/Los_Angeles). . Public-safe paper model only. Nothing was built, bench-tested, filed, sent or posted. No claim work and no claim text.")
    A("")
    A("Every number below is a paper model with picked inputs and needs bench, hot-fire or flight testing. Tags: [PUBLISHED] outside source or standard value, [DERIVED] closed-form physics, [MODELED] this sim, [ASSUMED] input picked here. Figures are shown to 6 significant digits; results/sim_hybrid_rocket_solar_diamond.json holds full double-precision values. Sim: sims/sim_hybrid_rocket_solar_diamond.py.")
    A("")
    A("the concept tested (, Dec 11, 2026): an electric drive that is more powerful and feeds or assists the chemical engine, but the two are not connected, so if one fails the other still works (hybrid, fail-independent). After unloading in space, arms come out and unfold solar panels to recharge the battery while up there. Diamond convex/concave compound lenses or eyes to try to absorb more, faster, and maybe diodes too.")
    A("")
    A("## 1. Decoupled (fail-independent) hybrid rocket / engine feed")
    A("")
    A("Architecture modeled: a high-power electric pump loop feeds the LOX/CH4 engine with no hard mechanical shaft to a turbine. A second, separate path (pressure-fed, or a gas-generator turbopump on its own shaft) is isolated by check valves so either path can feed the injector alone. An optional Hall thruster with its own xenon is a third, independent low-thrust backup. Honest shared points that neither feed path removes: the combustion chamber, injector, nozzle, and the propellant tanks and manifold.")
    A("")
    i1 = p1["inputs"]
    A("Inputs: Isp " + fmt(i1["isp_chem_s"]["value"]) + " s [ASSUMED], O/F " + fmt(i1["mixture_ratio"]["value"]) + " [ASSUMED], pump rise " + fmt(i1["pump_pressure_rise_Pa"]["value"]) + " Pa [ASSUMED], pump efficiency " + fmt(i1["eta_pump"]["value"]) + " and motor+inverter " + fmt(i1["eta_motor_inverter"]["value"]) + " [ASSUMED], propellant " + fmt(i1["propellant_kg"]["value"]) + " kg and baseline dry " + fmt(i1["baseline_dry_kg"]["value"]) + " kg [ASSUMED], payload before unload " + fmt(i1["payload_before_unload_kg"]["value"]) + " kg [ASSUMED].")
    A("")
    A("Tank masses (spherical equivalent, aluminium): pump-fed " + fmt(p1["tank_mass_pumpfed_kg"]) + " kg, pressure-fed " + fmt(p1["tank_mass_pressfed_kg"]) + " kg, pressure-fed penalty " + fmt(p1["tank_penalty_pressure_fed_kg"]) + " kg [MODELED].")
    A("")
    A("| Thrust, kN | mdot, kg/s | Pump electric power, W | Full-load burn, s | Pump energy, kWh | Electric loop mass, kg | Added mass pressure-fed fallback, kg | Added mass GG fallback, kg | Added GG + Hall + xenon, kg |")
    A("|---|---|---|---|---|---|---|---|---|")
    for r in p1["thrust_rows"]:
        fa = r["fallback_added_mass_kg"]
        A("| " + fmt(r["thrust_N"] / 1000) + " | " + fmt(r["mdot_kg_s"]) + " | " + fmt(r["pump_electric_W"]) + " | " + fmt(r["full_load_burn_s"]) + " | " + fmt(r["pump_energy_full_load_kWh"]) + " | " + fmt(r["electric_loop_mass_kg"]["total"]) + " | " + fmt(fa["pressure_fed"]["total"]) + " | " + fmt(fa["gas_generator"]["total"]) + " | " + fmt(fa["gas_generator_plus_hall_backup"]["total"]) + " |")
    A("")
    A("Delta-v (Isp 360 s) and liftoff thrust-to-weight, before unload with payload, and delta-v after unload [MODELED]:")
    A("")
    A("| Thrust, kN | dv single, m/s | dv dual PF, m/s | dv dual GG, m/s | dv dual GG+Hall, m/s | dv loss PF, m/s | dv loss GG, m/s | dv loss GG+Hall, m/s | dv after unload single, m/s | dv after unload GG, m/s | T/W single | T/W GG |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in p1["thrust_rows"]:
        b = r["delta_v_before_unload_m_s"]; lo = r["delta_v_loss_before_unload_m_s"]; af = r["delta_v_after_unload_m_s"]; tw = r["liftoff_T_W_before_unload"]
        A("| " + fmt(r["thrust_N"] / 1000) + " | " + fmt(b["single_string"]) + " | " + fmt(b["dual_pressure_fed"]) + " | " + fmt(b["dual_gas_generator"]) + " | " + fmt(b["dual_gg_plus_hall"]) + " | " + fmt(lo["dual_pressure_fed"]) + " | " + fmt(lo["dual_gas_generator"]) + " | " + fmt(lo["dual_gg_plus_hall"]) + " | " + fmt(af["single_string"]) + " | " + fmt(af["dual_gas_generator"]) + " | " + fmt(tw["single_string"]) + " | " + fmt(tw["dual_gas_generator"]) + " |")
    A("")
    pf = p1["path_failure"]
    A("Path failure probabilities built from [ASSUMED] per-mission component values: electric path qE " + fmt(pf["electric_path_qE"]) + ", pressure-fed path qP " + fmt(pf["pressure_fed_path_qP"]) + ", gas-generator path qG " + fmt(pf["gas_generator_path_qG"]) + ", shared chamber+tanks " + fmt(pf["shared_chamber_tanks_q"]) + ", Hall backup " + fmt(pf["hall_backup_qEP"]) + " [DERIVED from ASSUMED]. Dual-path failure uses a beta-factor common-cause model: Q = (1-beta)^2 qA qB + beta sqrt(qA qB).")
    A("")
    A("| beta | feed fail single | feed fail dual PF | feed fail dual GG | high-thrust fail single | high-thrust fail dual PF | high-thrust fail dual GG | single/dual GG feed-fail ratio | any-propulsion fail single+Hall | any-propulsion fail dual GG+Hall |")
    A("|---|---|---|---|---|---|---|---|---|---|")
    for r in p1["reliability_vs_beta"]:
        A("| " + fmt(r["beta"]) + " | " + fmt(r["feed_failure_single_string"]) + " | " + fmt(r["feed_failure_dual_pressure_fed"]) + " | " + fmt(r["feed_failure_dual_gas_generator"]) + " | " + fmt(r["high_thrust_failure_single_string"]) + " | " + fmt(r["high_thrust_failure_dual_pressure_fed"]) + " | " + fmt(r["high_thrust_failure_dual_gas_generator"]) + " | " + fmt(r["feed_failure_ratio_single_over_dual_gg"]) + " | " + fmt(r["any_propulsion_failure_single_string_plus_hall"]) + " | " + fmt(r["any_propulsion_failure_dual_gg_plus_hall"]) + " |")
    A("")
    A("Common-cause check: at beta 1 (every failure of the weaker path is common-cause) the dual gas-generator feed failure is " + fmt(p1["dual_gg_feed_failure_at_beta_1"]) + " against single-string feed failure " + fmt(pf["electric_path_qE"]) + "; high thrust including shared parts " + fmt(p1["dual_gg_high_thrust_failure_at_beta_1"]) + " against " + fmt(p1["single_high_thrust_failure"]) + " [MODELED]. Because the model uses beta times the geometric mean sqrt(qA qB), and the fallback path is more reliable than the electric path, the dual feed stays below the single string even at beta 1 under this model. A harsher model (beta times the larger q) would be less favorable and is listed in leftovers. The shared chamber, injector and tanks set a floor of " + fmt(pf["shared_chamber_tanks_q"]) + " on high-thrust failure that feed redundancy cannot remove [DERIVED].")
    A("")
    A("## 2. Post-unload deployable solar-arm battery recharger in LEO")
    A("")
    o = p2["orbit"]
    A("Orbit: 400 km, stated period " + fmt(o["stated_period_min"]["value"]) + " min, sunlit " + fmt(o["sunlit_min"]["value"]) + " min, eclipse " + fmt(o["eclipse_min"]["value"]) + " min, AM0 " + fmt(o["AM0_W_m2"]["value"]) + " W/m2 [PUBLISHED]. Kepler period computed here " + fmt(o["kepler_period_min"]["value"]) + " min [DERIVED]; stated minus computed " + fmt(o["stated_minus_kepler_min"]) + " min. Sunlit + eclipse " + fmt(o["sunlit_plus_eclipse_min"]) + " min.")
    A("")
    A("| Array, m2 | BOL array power, W | Bus power, W | Stored per sunlit pass, Wh | Array mass 100 W/kg, kg | Array mass 150 W/kg, kg | Arm + mechanism, kg | Array+arm 100 W/kg, kg | Specific power with arm (100 W/kg array), W/kg |")
    A("|---|---|---|---|---|---|---|---|---|")
    for a in p2["arrays"]:
        A("| " + fmt(a["area_m2"]) + " | " + fmt(a["bol_array_power_W"]) + " | " + fmt(a["bus_power_W"]) + " | " + fmt(a["stored_Wh_per_sunlit_pass"]) + " | " + fmt(a["array_mass_kg"]["100"]) + " | " + fmt(a["array_mass_kg"]["150"]) + " | " + fmt(a["arm_mechanism_mass_kg"]) + " | " + fmt(a["array_plus_arm_kg"]["100"]) + " | " + fmt(a["specific_power_with_arm_W_kg"]["100"]) + " |")
    A("")
    A("Recharge from empty to full, 90% charge efficiency, no hotel load subtracted [MODELED]:")
    A("")
    A("| Array, m2 | Battery, kWh | Battery mass, kg | Orbits to full | Hours to full | Sunlit hours | Days to full |")
    A("|---|---|---|---|---|---|---|")
    for g in p2["recharge_grid"]:
        A("| " + fmt(g["area_m2"]) + " | " + fmt(g["battery_kWh"]) + " | " + fmt(g["battery_mass_kg"]) + " | " + fmt(g["orbits_to_full"]) + " | " + fmt(g["hours_to_full"]) + " | " + fmt(g["sunlit_hours_to_full"]) + " | " + fmt(g["days_to_full"]) + " |")
    A("")
    i2 = p2["inputs"]
    A("Extra delta-v per full recharge cycle. Read the chemical column carefully: the delta-v comes from burning the remaining chemical propellant; the recharged battery only supplies the pump power to feed it. Sunlight does not add chemical delta-v, and a heavier battery lowers it. Chemical relight: the battery drives the 50 kN electric pump loop, which needs " + fmt(i2["pump_J_per_kg_propellant"]["value"]) + " J per kg of propellant [DERIVED]; tug dry mass (dual GG) " + fmt(i2["tug_dry_dual_gg_kg"]) + " kg plus array, arm and battery at the 100 W/kg array mass. Hall/ion: jet energy = battery energy x PPU " + fmt(i2["eta_ppu"]["value"]) + " x thruster " + fmt(i2["eta_hall"]["value"]) + " [ASSUMED].")
    A("")
    A("| Array, m2 | Battery, kWh | Remaining propellant, kg | Propellant pumpable, kg | Propellant used, kg | Limited by | Tug mass, kg | Chemical extra dv, m/s |")
    A("|---|---|---|---|---|---|---|---|")
    for c in p2["chemical_relight_dv"]:
        A("| " + fmt(c["area_m2"]) + " | " + fmt(c["battery_kWh"]) + " | " + fmt(c["remaining_propellant_kg"]) + " | " + fmt(c["propellant_pumpable_by_battery_kg"]) + " | " + fmt(c["propellant_used_kg"]) + " | " + c["limited_by"] + " | " + fmt(c["tug_mass_kg"]) + " | " + fmt(c["extra_dv_m_s"]) + " |")
    A("")
    A("| Array, m2 | Battery, kWh | Hall Isp, s | Xenon used, kg | Tug mass incl. 150 kg xenon, kg | Hall extra dv, m/s | Thrust at array power, N | Burn time at array power, h | Xenon margin, kg |")
    A("|---|---|---|---|---|---|---|---|---|")
    for e in p2["hall_dv"]:
        A("| " + fmt(e["area_m2"]) + " | " + fmt(e["battery_kWh"]) + " | " + fmt(e["isp_s"]) + " | " + fmt(e["xenon_used_kg"]) + " | " + fmt(e["tug_mass_kg"]) + " | " + fmt(e["extra_dv_m_s"]) + " | " + fmt(e["thrust_N_if_battery_feeds_thruster_at_array_power"]) + " | " + fmt(e["burn_time_h_at_array_power"]) + " | " + fmt(e["xenon_margin_kg"]) + " |")
    A("")
    A("## 3. Diamond convex/concave compound lenses (compound eyes) and optical diodes")
    A("")
    d = p3["diamond_fresnel"]
    A("Bare diamond (n " + fmt(p3["inputs"]["n_diamond"]["value"]) + " [PUBLISHED]) normal-incidence reflection per surface " + fmt(d["R_per_surface"]) + " [DERIVED]; two-surface bare transmission " + fmt(d["two_surface_bare_transmission"]) + ", loss " + fmt(d["two_surface_bare_loss"]) + " [DERIVED]. Bare fused silica per-surface reflection " + fmt(d["fused_silica_R_per_surface"]) + ", two-surface loss " + fmt(d["fused_silica_two_surface_bare_loss"]) + " [DERIVED]. Both need AR coats.")
    A("")
    A("Concentration, acceptance and tracking. 3-D acceptance half-angle = asin(min(1, n / sqrt(C))); tracking margin = acceptance - solar half-angle " + fmt(p3["inputs"]["solar_half_angle_deg"]["value"]) + " deg [DERIVED]. A negative margin means the design concentration is above the thermodynamic maximum for that exit index, so that C cannot be reached in that medium.")
    A("")
    A("| C | Diamond C max 3-D | Diamond acceptance, deg | Silica acceptance, deg | Silica tracking margin, deg | Silicone acceptance, deg | Silicone tracking margin, deg | Silica 2-D acceptance, deg |")
    A("|---|---|---|---|---|---|---|---|")
    for c in p3["concentration"]:
        A("| " + fmt(c["C"]) + " | " + fmt(c["diamond"]["C_max_3D"]) + " | " + fmt(c["diamond"]["acceptance_half_angle_deg"]) + " | " + fmt(c["fused_silica"]["acceptance_half_angle_deg"]) + " | " + fmt(c["fused_silica"]["tracking_margin_deg"]) + " | " + fmt(c["silicone"]["acceptance_half_angle_deg"]) + " | " + fmt(c["silicone"]["tracking_margin_deg"]) + " | " + fmt(c["fused_silica_2D"]["acceptance_half_angle_deg"]) + " |")
    A("")
    c0 = p3["concentration"][0]
    A("3-D maxima: silicone " + fmt(p3["optical_diode"]["C_max_3D_silicone"]) + ", fused silica " + fmt(p3["optical_diode"]["C_max_3D_fused_silica"]) + ", diamond " + fmt(p3["optical_diode"]["C_max_3D_diamond"]) + " [DERIVED].")
    A("")
    A("Solid diamond lens mass per m2 of aperture: " + ", ".join(k + " m: " + fmt(v) + " kg/m2" for k, v in p3["diamond_lens_mass_kg_m2"].items()) + " [DERIVED]; ratio to a " + fmt(p3["inputs"]["lenslet_kg_m2"]["value"]) + " kg/m2 lenslet array: " + ", ".join(k + " m: " + fmt(v) for k, v in p3["diamond_lens_over_lenslet_mass_ratio"].items()) + " [DERIVED]. Flat 1-sun reference: " + fmt(p3["flat_1sun_reference"]["mass_kg_m2"]) + " kg/m2, " + fmt(p3["flat_1sun_reference"]["power_W_m2"]) + " W/m2, " + fmt(p3["flat_1sun_reference"]["W_per_kg"]) + " W/kg [MODELED].")
    A("")
    A("Cell area, spreader temperature rise and W/kg. Small cell side " + fmt(p3["inputs"]["cell_side_m"]["value"]) + " m [ASSUMED]. Lateral rise assumes each cell sits on a spreader tile whose radius is sqrt(C) times the cell radius, edge held at the sink temperature [ASSUMED geometry]. Through-thickness rise is conduction across the spreader under the cell.")
    A("")
    A("| C | Spreader, mm | Cell area fraction | Cell area saved | dT lateral diamond, K | dT lateral copper, K | dT lateral aluminium, K | dT lateral silica, K | dT through diamond, K | Compound-eye mass, kg/m2 | Compound-eye W/kg | Solid diamond bare 5 mm W/kg |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in p3["optics_rows"]:
        t = r["temps"]
        A("| " + fmt(r["C"]) + " | " + fmt(r["spreader_mm"]) + " | " + fmt(r["cell_area_fraction"]) + " | " + fmt(r["cell_area_saved_fraction"]) + " | " + fmt(t["CVD_diamond"]["dT_lateral_K"]) + " | " + fmt(t["copper"]["dT_lateral_K"]) + " | " + fmt(t["aluminium"]["dT_lateral_K"]) + " | " + fmt(t["fused_silica"]["dT_lateral_K"]) + " | " + fmt(t["CVD_diamond"]["dT_through_K"]) + " | " + fmt(r["mass_kg_m2"]["compound_eye_total"]) + " | " + fmt(r["W_per_kg"]["compound_eye"]) + " | " + fmt(r["W_per_kg"]["solid_diamond_bare_5mm"]) + " |")
    A("")
    A("### 3.1 Optical diodes: honest physics")
    A("")
    od = p3["optical_diode"]
    A("- " + od["second_law_note"])
    A("- " + od["etendue_note"])
    A("- Faraday isolators: " + p3["faraday"]["magnet_note"] + "; " + p3["faraday"]["band"] + "; " + p3["faraday"]["use"] + ".")
    A("- Blackbody (5772 K) share of solar exitance above 1800 nm: " + fmt(od["solar_fraction_blackbody_above_1800nm"]) + "; above 1100 nm: " + fmt(od["solar_fraction_blackbody_above_1100nm"]) + " [DERIVED, blackbody approximation of AM0].")
    A("")
    A("Where directional/spectral control does win: broadband AR + cold-mirror IR rejection (> 1800 nm) + cavity light trapping + photon recycling [MODELED on ASSUMED inputs].")
    A("")
    A("| C | Electric bare, W/m2 | Electric AR, W/m2 | Electric full stack, W/m2 | Electric gain vs bare | Heat bare, W/m2 | Heat AR only, W/m2 | Heat AR + cold mirror, W/m2 | Heat full stack, W/m2 | Heat change full stack vs bare | Heat cut cold mirror vs AR only | Radiator mass saved full stack vs bare, kg/m2 | Radiator mass saved cold mirror vs AR only, kg/m2 |")
    A("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in p3["trapping_rows"]:
        A("| " + fmt(r["C"]) + " | " + fmt(r["electric_W_m2"]["bare"]) + " | " + fmt(r["electric_W_m2"]["AR"]) + " | " + fmt(r["electric_W_m2"]["AR_coldmirror_trap_recycle"]) + " | " + fmt(r["electric_gain_vs_bare_fraction"]) + " | " + fmt(r["heat_W_m2"]["bare"]) + " | " + fmt(r["heat_W_m2"]["AR"]) + " | " + fmt(r["heat_W_m2"]["AR_coldmirror"]) + " | " + fmt(r["heat_W_m2"]["AR_coldmirror_trap_recycle"]) + " | " + fmt(r["heat_cut_vs_bare_fraction"]) + " | " + fmt(r["heat_cut_coldmirror_vs_AR_fraction"]) + " | " + fmt(r["radiator_mass_saved_kg_per_m2"]) + " | " + fmt(r["radiator_mass_saved_coldmirror_vs_AR_kg_per_m2"]) + " |")
    A("")
    A("Radiator rejects " + fmt(p3["trapping_inputs"]["radiator_W_m2"]["value"]) + " W/m2 at " + fmt(p3["trapping_inputs"]["radiator_T_K"]["value"]) + " K [DERIVED]. At C = 1 the cell is not on a separate radiator, so the radiator-mass column is meaningful mainly for concentrated tiles.")
    A("")
    A("## 4. Three-stage build chain")
    A("")
    for s in R["build_chain"]:
        A(str(s["stage"]) + ". " + s["name"] + ": " + "; ".join(s["items"]) + ".")
    A("")
    A("## 5. Combination summary (description only, no claims)")
    A("")
    A("The pieces that are individually public: electric pump-fed rocket engines, pressure-fed and gas-generator fallback feeds, check valves, Hall thrusters, deployable roll-out solar arrays, Fresnel lenslet concentrators, multi-junction cells, CVD diamond heat spreaders, AR coats and cold mirrors. What this study models as the combination is the arrangement: (a) an electric pump feed and a separate chemical or pressure fallback that share no shaft and no single power bus, isolated by check valves, so one feed can fail and the engine still runs; (b) solar arms stowed in the payload bay that deploy only after the payload is unloaded, recharging the same battery that drives the electric pump loop and the Hall backup; (c) compound-eye micro-lenslets on small cells with a thin CVD diamond spreader, plus spectral trapping (AR, cold mirror, cavity), on those deployed arms. A prior-art search on this arrangement has not been run in this study.")
    A("")
    A("## 6. Leftovers to watch (near-misses and honest limits, exact gaps)")
    A("")
    for s in R["leftovers"]:
        A("- " + s)
    A("")
    A("## Files")
    A("")
    A("- sims/sim_hybrid_rocket_solar_diamond.py")
    A("- results/sim_hybrid_rocket_solar_diamond.json")
    A("- CHECKSUMS.txt, VERIFY-2RUN.txt")
    A("")
    return "\n".join(L)

def leftovers(p1, p2, p3):
    out = []
    o = p2["orbit"]
    out.append("Orbit period: stated 92.5 min vs Kepler 400 km " + fmt(o["kepler_period_min"]["value"]) + " min, gap " + fmt(o["stated_minus_kepler_min"]) + " min [DERIVED]. Sunlit 57 + eclipse 35.5 = " + fmt(o["sunlit_plus_eclipse_min"]) + " min, which matches the stated 92.5 min exactly.")
    pf = p1["path_failure"]
    harsh = 1.0 * max(pf["electric_path_qE"], pf["gas_generator_path_qG"])
    out.append("Common-cause beta: under beta x geometric mean, dual GG feed failure at beta 1 is " + fmt(p1["dual_gg_feed_failure_at_beta_1"]) + " vs single " + fmt(pf["electric_path_qE"]) + ", gap " + fmt(pf["electric_path_qE"] - p1["dual_gg_feed_failure_at_beta_1"]) + ". Under the harsher beta x max(qA, qB), common cause alone at beta 1 is " + fmt(harsh) + ", equal to the single string, so the redundancy gain depends on how common cause is modeled. Shared chamber/tanks floor " + fmt(pf["shared_chamber_tanks_q"]) + " remains whatever the feed redundancy.")
    # pressure-fed dv penalty vs GG
    for r in p1["thrust_rows"]:
        lo = r["delta_v_loss_before_unload_m_s"]
        out.append("Thrust " + fmt(r["thrust_N"]/1000) + " kN: delta-v cost of redundancy before unload, pressure-fed fallback " + fmt(lo["dual_pressure_fed"]) + " m/s vs gas-generator fallback " + fmt(lo["dual_gas_generator"]) + " m/s vs GG + Hall + xenon " + fmt(lo["dual_gg_plus_hall"]) + " m/s [MODELED].")
    # recharge longest
    g = max(p2["recharge_grid"], key=lambda x: x["hours_to_full"])
    gs = min(p2["recharge_grid"], key=lambda x: x["hours_to_full"])
    out.append("Slowest recharge: " + fmt(g["area_m2"]) + " m2 array with " + fmt(g["battery_kWh"]) + " kWh battery takes " + fmt(g["orbits_to_full"]) + " orbits, " + fmt(g["hours_to_full"]) + " h (" + fmt(g["days_to_full"]) + " days). Fastest: " + fmt(gs["area_m2"]) + " m2 with " + fmt(gs["battery_kWh"]) + " kWh takes " + fmt(gs["orbits_to_full"]) + " orbits, " + fmt(gs["hours_to_full"]) + " h.")
    lim_b = [c for c in p2["chemical_relight_dv"] if c["limited_by"] == "battery"]
    out.append("Chemical relight limited by battery energy rather than remaining propellant in " + str(len(lim_b)) + " of " + str(len(p2["chemical_relight_dv"])) + " cases; in the rest the battery can pump more propellant than remains, so remaining propellant sets the chemical delta-v.")
    negx = [e for e in p2["hall_dv"] if e["xenon_margin_kg"] < 0]
    out.append("Hall xenon: " + str(len(negx)) + " of " + str(len(p2["hall_dv"])) + " cases use more xenon per full battery than the 150 kg backup load" + ("" if not negx else "; worst margin " + fmt(min(e["xenon_margin_kg"] for e in negx)) + " kg") + ".")
    # acceptance margins below 1 deg
    tight = []
    for c in p3["concentration"]:
        m = c["fused_silica"]["tracking_margin_deg"]
        if m < 1.0:
            tight.append("C " + fmt(c["C"]) + " silica margin " + fmt(m) + " deg")
    out.append("Tracking: fused-silica 3-D acceptance margin under 1 deg at " + ("; ".join(tight) if tight else "no tested C") + ". High concentration needs fine sun tracking.")
    d = p3["diamond_fresnel"]
    two = []
    for c in p3["concentration"]:
        m2 = c["fused_silica_2D"]["tracking_margin_deg"]
        if m2 < 1.0:
            two.append("C " + fmt(c["C"]) + " margin " + fmt(m2) + " deg")
    out.append("Tracking, 2-D line-focus silica acceptance margin under 1 deg: " + ("; ".join(two) if two else "none") + ". A 2-D trough needs tighter tracking than a 3-D lens at the same C.")
    out.append("Bare diamond two-surface loss " + fmt(d["two_surface_bare_loss"]) + " vs bare fused silica " + fmt(d["fused_silica_two_surface_bare_loss"]) + ", gap " + fmt(d["two_surface_bare_loss"] - d["fused_silica_two_surface_bare_loss"]) + " [DERIVED]; diamond's higher index costs more reflection unless AR coated.")
    # W/kg: best compound eye vs flat
    best = max(p3["optics_rows"], key=lambda r: r["W_per_kg"]["compound_eye"])
    flat = p3["flat_1sun_reference"]["W_per_kg"]
    worse = [r for r in p3["optics_rows"] if r["W_per_kg"]["compound_eye"] < flat]
    out.append("W/kg: flat 1-sun reference " + fmt(flat) + " W/kg; best compound-eye row C " + fmt(best["C"]) + ", spreader " + fmt(best["spreader_mm"]) + " mm, " + fmt(best["W_per_kg"]["compound_eye"]) + " W/kg. Compound-eye rows below the flat reference: " + str(len(worse)) + " of " + str(len(p3["optics_rows"])) + ". Concentrator optics add mass per aperture, so the gain is cell-area and cost, not automatically W/kg.")
    # diamond vs copper lateral difference at highest C
    rr = [r for r in p3["optics_rows"] if r["C"] == 100 and r["spreader_mm"] == 0.2][0]
    out.append("Spreader at C 100, 0.2 mm: lateral rise diamond " + fmt(rr["temps"]["CVD_diamond"]["dT_lateral_K"]) + " K, copper " + fmt(rr["temps"]["copper"]["dT_lateral_K"]) + " K, aluminium " + fmt(rr["temps"]["aluminium"]["dT_lateral_K"]) + " K; copper minus diamond " + fmt(rr["temps"]["copper"]["dT_lateral_minus_diamond_K"]) + " K [MODELED].")
    t1 = p3["trapping_rows"][0]
    out.append("Spectral stack heat: full stack vs bare cell heat change " + fmt(t1["heat_cut_vs_bare_fraction"]) + " at C 1 (negative means more heat), because AR raises absorbed light from " + fmt(1 - 0.30) + " to " + fmt(1 - 0.03) + " and part of the extra becomes heat. Cold mirror vs AR only cuts heat by " + fmt(t1["heat_cut_coldmirror_vs_AR_fraction"]) + " at C 1 and saves " + fmt(t1["radiator_mass_saved_coldmirror_vs_AR_kg_per_m2"]) + " kg/m2 radiator; the cold-mirror benefit is real but smaller than the AR absorption increase.")
    out.append("Optical diode: no passive gain on isotropic light; the measured-style gain modeled is spectral: full stack electric gain vs bare cell " + fmt(t1["electric_gain_vs_bare_fraction"]) + " at C 1, mostly from AR lowering reflection from 0.30 to 0.03 [ASSUMED inputs].")
    return out

def main():
    p1 = part1()
    p2 = part2(p1)
    p3 = part3()
    R = {"study": "HYBRID-ROCKET-SOLAR-DIAMOND-RECHARGER-DEC11", "concept": "",
         "part1": p1, "part2": p2, "part3": p3, "build_chain": build_chain()}
    R["leftovers"] = leftovers(p1, p2, p3)
    os.makedirs(os.path.join(ROOT, "results"), exist_ok=True)
    with open(os.path.join(ROOT, "results", "sim_hybrid_rocket_solar_diamond.json"), "w", encoding="utf8") as f:
        json.dump(R, f, indent=1, sort_keys=True)
        f.write("\n")
    with open(os.path.join(ROOT, "HYBRID-ROCKET-SOLAR-DIAMOND-RECHARGER-REPORT.md"), "w", encoding="utf8") as f:
        f.write(report(R))

if __name__ == "__main__":
    main()
