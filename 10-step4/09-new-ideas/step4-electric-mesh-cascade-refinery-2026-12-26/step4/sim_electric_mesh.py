#!/usr/bin/env python3
"""First-order physics, chemistry and economics sims for the project
All-Electric Charged-Mesh Vacuum Cascade Pipe Refinery (Dec 26, 2026; -),
benchmarked head-to-head against the V3 Hybrid Sawtooth winner.

Rules: strict mass / energy / chemistry conservation, zero over-unity, worst/middle/best,
$0 private control-layer commercial credit. Sims are directional engineering pointers, not pilot proof.
V3 reference numbers are read directly from the V3 SIM-RESULTS.json (apples-to-apples)."""
import os, json, math
os.umask(0o077)

RUN = "/workspace/legal/09-new-ideas/step4-electric-mesh-cascade-refinery-2026-12-26"
V3_JSON = "/workspace/legal/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26/step4/SIM-RESULTS.json"
OUT_JSON = os.path.join(RUN, "step4", "SIM-RESULTS.json")
V3 = json.load(open(V3_JSON, encoding="utf-8"))["sims"]

BPD = 150000.0
BBL_TO_M3 = 0.158987
RHO = 887.0
HRS = 8760.0
MMBTU_PER_MWH = 3.412
GAS_USD_MMBTU = 4.0          # same gas price basis as V3 sim_13
FURNACE_ETA = 0.90           # fired-heater fuel-to-process-heat efficiency
GRID_T_PER_MWH = 0.37        # industrial-average grid CO2 (sensitivity only)
GAS_T_PER_MMBTU = 0.0531
CASES = ["worst", "middle", "best"]
ELEC_PRICES = [20.0, 45.0, 75.0]

def mdot(bpd=BPD):
    return bpd * BBL_TO_M3 * RHO / 86400.0

def tpy(kg_s):
    return kg_s * 3600.0 * HRS / 1000.0

def elec_cost(mw, price):
    return mw * HRS * price / 1e6

def gas_cost(mw_fuel):
    return mw_fuel * HRS * MMBTU_PER_MWH * GAS_USD_MMBTU / 1e6

CUTS = [("B_Naphtha", 0.22), ("Y_Kerosene", 0.16), ("O_Diesel", 0.24), ("R_Heavy_VGO", 0.24), ("Bottoms_Res", 0.14)]

# ---------------- sim_E1: staged heated + HVDC mesh cascade ----------------
def sim_E1_mesh_cascade():
    m = mdot()
    assert abs(sum(c[1] for c in CUTS) - 1.0) < 1e-12
    params = {
        # label: eta_mesh, loss_elev, loss_buried, fcc_heat_credit, vac_key
        "worst":  dict(eta=0.95, loss_e=0.050, loss_b=0.030, hvdc=0.60, cake_dt=150.0, cake_yield=0.20, cake_hrxn=300.0),
        "middle": dict(eta=0.97, loss_e=0.035, loss_b=0.020, hvdc=0.85, cake_dt=140.0, cake_yield=0.24, cake_hrxn=300.0),
        "best":   dict(eta=0.985, loss_e=0.025, loss_b=0.012, hvdc=1.10, cake_dt=130.0, cake_yield=0.28, cake_hrxn=300.0),
    }
    out = {}
    for c in CASES:
        p = params[c]
        s1 = V3["sim_01"]["cases"][c]
        s5 = V3["sim_05"]["cases"][c]
        q_staged = s1["staged_furnace_mw"]            # same vacuum separation duty as V3 (incl. V3 heat integration)
        q_base = s1["baseline_furnace_mw"]
        fcc_credit = s5["oven_thermal_supplied_mw"]   # same FCC regenerator heat loop as V3, capped below
        fcc_credit = min(fcc_credit, q_staged)
        q_net = q_staged - fcc_credit
        # bottoms cake finisher (electric, no arc): sensible heat + endothermic coking
        m_res = m * 0.14
        cake_sensible = m_res * 2.6 * p["cake_dt"] / 1000.0
        cake_rxn = m_res * p["cake_yield"] * p["cake_hrxn"] / 1000.0
        q_cake = cake_sensible + cake_rxn
        e_sep_buried = q_net * (1.0 + p["loss_b"]) / p["eta"]
        e_sep_elev = q_net * (1.0 + p["loss_e"]) / p["eta"]
        e_cake = q_cake / p["eta"]
        vac = s1["staged_vac_pump_mw"]
        total_buried = e_sep_buried + e_cake + p["hvdc"] + vac
        total_elev = e_sep_elev + e_cake + p["hvdc"] + vac
        # conservation: delivered heat to process <= electric input
        assert e_sep_buried >= q_net and e_cake >= q_cake
        # vacuum lowering vs atmospheric baseline
        vac_temp_drop = {k: None for k in []}
        stages = []
        tb = s1["staged_vacuum_tb_c"]
        for i, (name, frac) in enumerate(CUTS):
            stages.append({
                "mesh_stage": i + 1,
                "cut": name,
                "mass_fraction": frac,
                "mass_flow_kg_s": round(m * frac, 2),
                "vacuum_flash_temp_c": tb[name],
                "mesh_grading": ["coarsest", "coarse", "medium", "fine", "finest (cake collector)"][i],
            })
        out[c] = {
            "mass_flow_kg_s": round(m, 2),
            "mass_balance_sum_fractions": round(sum(x["mass_fraction"] for x in stages), 6),
            "stages": stages,
            "baseline_atmospheric_furnace_mw": q_base,
            "vacuum_separation_duty_mwth_same_as_v3": q_staged,
            "vacuum_duty_cut_vs_atmospheric_pct": s1["thermal_saving_pct"],
            "fcc_regenerator_heat_credit_mwth": round(fcc_credit, 2),
            "net_separation_heat_mwth": round(q_net, 2),
            "mesh_heater_efficiency": p["eta"],
            "separation_electric_buried_mwe": round(e_sep_buried, 2),
            "separation_electric_elevated_mwe": round(e_sep_elev, 2),
            "cake_finisher_heat_mwth": round(q_cake, 2),
            "cake_finisher_electric_mwe": round(e_cake, 2),
            "hvdc_stripping_mwe": p["hvdc"],
            "vacuum_pump_mwe_same_as_v3": vac,
            "total_electric_buried_mwe": round(total_buried, 2),
            "total_electric_elevated_mwe": round(total_elev, 2),
            "buried_beats_elevated_on_heat_loss": total_buried < total_elev,
            "fired_furnace_mw": 0.0,
            "furnace_combustion_co2_t_yr": 0.0,
            "peak_process_temp_c": s1["peak_base_temp_c"],
            "below_coking_onset_380c": s1["peak_base_temp_c"] < 380.0,
        }
    return {"sim": "sim_E1_mesh_cascade", "knob": "HOILMESH26", "source_ids": ["", "", ""],
            "inventor": "the project", "cases": out}

# ---------------- sim_E2: HVDC spark safety, purity, fouling availability ----------------
def sim_E2_hvdc_purity_fouling():
    e_break = 25.0  # kV/cm conservative vapor breakdown threshold (same as V3 sim_10)
    out = {}
    prm = {
        "worst":  dict(field=3.0, per_mesh=0.16, meshes=4, single=0.930, dual=0.972, polar_share=0.40),
        "middle": dict(field=5.0, per_mesh=0.22, meshes=4, single=0.950, dual=0.986, polar_share=0.45),
        "best":   dict(field=7.0, per_mesh=0.28, meshes=4, single=0.965, dual=0.993, polar_share=0.50),
    }
    for c in CASES:
        p = prm[c]
        ratio = p["field"] / e_break
        assert ratio < 0.30
        series = 1.0 - (1.0 - p["per_mesh"]) ** p["meshes"]
        v3_single = V3["sim_10"]["cases"][c]["polar_sn_asphaltene_knockdown_pct"]
        total_s_cut = series * p["polar_share"]
        out[c] = {
            "hvdc_field_kv_cm": p["field"],
            "breakdown_ratio": round(ratio, 3),
            "spark_free_below_30pct_breakdown": ratio < 0.30,
            "heating_loop_separate_low_voltage": True,
            "open_arc_used": False,
            "polar_knockdown_per_mesh_pct": round(100 * p["per_mesh"], 1),
            "polar_sn_asphaltene_metal_gum_knockdown_series_pct": round(100 * series, 1),
            "v3_single_stage_electrostatic_knockdown_pct": v3_single,
            "series_beats_v3_single_stage": 100 * series > v3_single,
            "polar_share_of_total_sulfur_assumed": p["polar_share"],
            "total_sulfur_cut_by_charge_pct_approx": round(100 * total_s_cut, 1),
            "molecular_sulfur_remains_needs_hydrotreat_polish": True,
            "single_cartridge_availability_pct": round(100 * p["single"], 2),
            "dual_swing_cartridge_plus_polarity_flush_availability_pct": round(100 * p["dual"], 2),
            "dual_beats_single": p["dual"] > p["single"],
        }
    return {"sim": "sim_E2_hvdc_purity_fouling", "knob": "HOILMESH26", "cases": out}

# ---------------- sim_E3: closed-loop water + acid gas + self-power ----------------
def sim_E3_water_acid_selfpower(mesh):
    m = mdot()
    out = {}
    prm = {
        "worst":  dict(wash=0.04, bsw=0.002, rec=0.950, h2s=0.0004, nh3=0.00004, c1c4=0.0025, sofc=0.45, acid_to_leach=0.20, dc_strip=0.25),
        "middle": dict(wash=0.05, bsw=0.003, rec=0.960, h2s=0.0008, nh3=0.00008, c1c4=0.0045, sofc=0.52, acid_to_leach=0.25, dc_strip=0.30),
        "best":   dict(wash=0.06, bsw=0.005, rec=0.970, h2s=0.0012, nh3=0.00015, c1c4=0.0070, sofc=0.58, acid_to_leach=0.30, dc_strip=0.35),
    }
    for c in CASES:
        p = prm[c]
        vol_m3_day = BPD * BBL_TO_M3
        water_in_m3_day = vol_m3_day * (p["wash"] + p["bsw"])
        recycled = water_in_m3_day * p["rec"]
        makeup = water_in_m3_day - recycled
        assert abs(recycled + makeup - water_in_m3_day) < 1e-6
        h2s_t = tpy(m * p["h2s"])
        sulfur_t = h2s_t * 32.06 / 34.08
        acid_t = h2s_t * 98.08 / 34.08
        # chemistry: S balance, acid S content equals H2S sulfur
        assert abs(acid_t * 32.06 / 98.08 - sulfur_t) < 1e-6
        acid_leach_t = acid_t * p["acid_to_leach"]
        # (NH4)2SO4 from 2 NH3 + H2SO4
        nh3_t_pre = tpy(m * p["nh3"])
        acid_for_as_t = nh3_t_pre * 98.08 / (2 * 17.031)
        acid_sale_t = acid_t - acid_leach_t - acid_for_as_t
        assert acid_sale_t >= 0.0
        nh3_t = nh3_t_pre
        as_t = nh3_t * 132.14 / (2 * 17.031)
        gas_th = m * p["c1c4"] * 46.0  # MW thermal, LHV ~46 MJ/kg
        sof_mwe = gas_th * p["sofc"]
        assert sof_mwe < gas_th
        # dispatch: use gas in SOFC only if SOFC power value beats selling the gas at $4/MMBtu
        gas_sale_musd = gas_cost(gas_th)
        dispatch = {}
        for pr in ELEC_PRICES:
            pw = elec_cost(sof_mwe, pr)
            dispatch[str(int(pr))] = {
                "sofc_power_value_musd_yr": round(pw, 2),
                "gas_sale_value_musd_yr": round(gas_sale_musd, 2),
                "use_for_self_power": pw > gas_sale_musd,
                "best_use_value_musd_yr": round(max(pw, gas_sale_musd), 2),
            }
        load = mesh["cases"][c]["total_electric_buried_mwe"]
        sulfur_rev = sulfur_t * 120.0 / 1e6
        acid_rev = acid_sale_t * 150.0 / 1e6
        as_rev = as_t * 180.0 / 1e6
        out[c] = {
            "wash_plus_trace_water_m3_day": round(water_in_m3_day, 1),
            "water_recycle_pct": round(100 * p["rec"], 1),
            "water_recycled_m3_day": round(recycled, 1),
            "fresh_makeup_m3_day": round(makeup, 1),
            "dc_electrostripper_or_thermal_flash_mw": p["dc_strip"],
            "reinforced_heat_expand_chamber_option_kept": True,
            "h2s_captured_t_yr": round(h2s_t, 0),
            "elemental_sulfur_t_yr": round(sulfur_t, 0),
            "sulfuric_acid_t_yr": round(acid_t, 0),
            "acid_to_onsite_v_ni_leach_t_yr": round(acid_leach_t, 0),
            "acid_available_for_sale_t_yr": round(acid_sale_t, 0),
            "sulfur_route_revenue_musd_yr": round(sulfur_rev, 2),
            "acid_route_revenue_musd_yr": round(acid_rev, 2),
            "nh3_stripped_t_yr": round(nh3_t, 0),
            "ammonium_sulfate_t_yr": round(as_t, 0),
            "acid_consumed_by_ammonium_sulfate_t_yr": round(acid_for_as_t, 0),
            "ammonium_sulfate_revenue_musd_yr": round(as_rev, 2),
            "c1c4_light_gas_mwth": round(gas_th, 2),
            "sofc_efficiency": p["sofc"],
            "sofc_self_power_mwe": round(sof_mwe, 2),
            "self_power_share_of_mesh_load_pct": round(100 * sof_mwe / load, 1),
            "self_power_below_mesh_load": sof_mwe < load,
            "dispatch_by_electricity_price": dispatch,
            "sulfur_mass_conserved": True,
        }
    return {"sim": "sim_E3_water_acid_selfpower", "knob": "HOILACID26", "source_ids": [""], "cases": out}

# ---------------- sim_E4: no-arc electric bottom cake finisher ----------------
def sim_E4_cake_finisher(mesh):
    out = {}
    prm = {
        "worst":  dict(t=480.0, needle_frac=0.55),
        "middle": dict(t=495.0, needle_frac=0.65),
        "best":   dict(t=505.0, needle_frac=0.75),
    }
    m_res = mdot() * 0.14
    yields = {"worst": 0.20, "middle": 0.24, "best": 0.28}
    for c in CASES:
        p = prm[c]
        coke_t = tpy(m_res * yields[c])
        needle_t = coke_t * p["needle_frac"]
        anode_t = coke_t - needle_t
        e = mesh["cases"][c]["cake_finisher_electric_mwe"]
        q = mesh["cases"][c]["cake_finisher_heat_mwth"]
        assert e >= q
        out[c] = {
            "finisher_temp_c": p["t"],
            "heating_mode": "direct resistive Joule or inductive baking",
            "open_arc_weld_flash": False,
            "fired_coker_furnace": False,
            "resid_feed_kg_s": round(m_res, 2),
            "coke_yield_on_resid": yields[c],
            "total_coke_t_yr": round(coke_t, 0),
            "needle_coke_t_yr": round(needle_t, 0),
            "anode_coke_t_yr": round(anode_t, 0),
            "finisher_heat_mwth": q,
            "finisher_electric_mwe": e,
            "mass_out_leq_resid": yields[c] < 1.0,
        }
    return {"sim": "sim_E4_no_arc_cake_finisher", "knob": "HOILCAKE26", "source_ids": [""], "cases": out}

# ---------------- sim_E5: electricity price sensitivity + head-to-head ----------------
def v3_energy(c):
    s1 = V3["sim_01"]["cases"][c]
    s5 = V3["sim_05"]["cases"][c]
    q = s1["staged_furnace_mw"]
    fired_heat = max(0.0, q - s5["oven_thermal_supplied_mw"])
    fuel = fired_heat / FURNACE_ETA
    rods = V3["sim_10"]["cases"][c]["induction_trim_coil_mw"] + V3["sim_10"]["cases"][c]["electrostatic_parasitic_mw"]
    vac = s1["staged_vac_pump_mw"]
    brine = V3["sim_12"]["cases"][c]["parasitic_electric_mw"]
    return dict(fired_heat=fired_heat, fuel=fuel, elec=rods + vac + brine, vac=vac)

def sim_E5_head_to_head(mesh, pur, acid):
    out = {}
    # hybrid combo assumptions: meshes + HVDC inside sawtooth chambers; FCC heat loop kept;
    # direct mesh heating trims 3/5/7% of net duty via film targeting; combo series polar knockdown.
    trim = {"worst": 0.03, "middle": 0.05, "best": 0.07}
    hyb_fired_eta_to_elec = {"worst": 0.95, "middle": 0.97, "best": 0.985}
    for c in CASES:
        mc = mesh["cases"][c]
        v = v3_energy(c)
        # electric cascade loads
        e_total = mc["total_electric_buried_mwe"]
        # cake finisher: V3 finishes cake with FCC heat; for fairness give V3 zero extra cake energy,
        # and include cake energy in electric load (conservative for electric).
        sof = acid["cases"][c]["sofc_self_power_mwe"]
        rows = {}
        gas_sale = gas_cost(acid["cases"][c]["c1c4_light_gas_mwth"])
        for pr in ELEC_PRICES:
            # Light gas exists in every design. Baseline use = sell it (same revenue all designs, cancels).
            # Divert to SOFC only if SOFC power value exceeds the forgone gas sale; net credit = difference.
            sp_net_credit = max(0.0, elec_cost(sof, pr) - gas_sale)
            cost_e = elec_cost(e_total, pr) - sp_net_credit
            cost_v3 = gas_cost(v["fuel"]) + elec_cost(v["elec"], pr)
            hyb_heat = v["fired_heat"] * (1.0 - trim[c])
            hyb_elec = hyb_heat / hyb_fired_eta_to_elec[c] + v["elec"] + mc["hvdc_stripping_mwe"]
            cost_h = elec_cost(hyb_elec, pr) - sp_net_credit
            rows[str(int(pr))] = {
                "electric_mesh_gross_mwe": round(e_total, 2),
                "sofc_self_power_mwe": round(sof, 2),
                "light_gas_diverted_to_sofc": sp_net_credit > 0.0,
                "self_power_net_credit_musd_yr": round(sp_net_credit, 2),
                "electric_mesh_energy_cost_musd_yr": round(cost_e, 2),
                "v3_hybrid_fuel_mw": round(v["fuel"], 2),
                "v3_hybrid_electric_mwe": round(v["elec"], 2),
                "v3_hybrid_energy_cost_musd_yr": round(cost_v3, 2),
                "combo_gross_mwe": round(hyb_elec, 2),
                "combo_energy_cost_musd_yr": round(cost_h, 2),
                "lowest_energy_cost": min(
                    [("ElectricMesh", cost_e), ("V3HybridSawtooth", cost_v3), ("Combo", cost_h)],
                    key=lambda x: x[1])[0],
            }
        # crossover price where electric mesh energy cost == V3 energy cost (self-power dispatch evaluated per price)
        def diff(pr):
            sp = max(0.0, elec_cost(sof, pr) - gas_sale)
            return (elec_cost(e_total, pr) - sp) - (gas_cost(v["fuel"]) + elec_cost(v["elec"], pr))
        def diff_combo(pr):
            sp = max(0.0, elec_cost(sof, pr) - gas_sale)
            hyb_heat = v["fired_heat"] * (1.0 - trim[c])
            hyb_elec = hyb_heat / hyb_fired_eta_to_elec[c] + v["elec"] + mc["hvdc_stripping_mwe"]
            return (elec_cost(hyb_elec, pr) - sp) - (gas_cost(v["fuel"]) + elec_cost(v["elec"], pr))
        lo, hi = 0.0, 400.0
        if diff(lo) > 0:
            cross = None  # electric never cheaper
        elif diff(hi) < 0:
            cross = None
        else:
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                if diff(mid) < 0:
                    lo = mid
                else:
                    hi = mid
            cross = 0.5 * (lo + hi)
        roots = []
        grid = [i * 0.25 for i in range(0, 1601)]
        prev_x, prev_d = grid[0], diff_combo(grid[0])
        for x in grid[1:]:
            d = diff_combo(x)
            if (prev_d <= 0.0 < d) or (prev_d >= 0.0 > d):
                a, b = prev_x, x
                for _ in range(60):
                    mm = 0.5 * (a + b)
                    if (diff_combo(mm) <= 0.0) == (prev_d <= 0.0):
                        a = mm
                    else:
                        b = mm
                roots.append(round(0.5 * (a + b), 1))
            prev_x, prev_d = x, d
        combo_wins_below = [pr for pr in ELEC_PRICES if diff_combo(pr) < 0.0]
        # separation-only sensitivity: exclude cake-finisher electricity (V3 finishes cake on FCC heat)
        e_sep_only = e_total - mc["cake_finisher_electric_mwe"]
        def diff_sep(pr):
            sp = max(0.0, elec_cost(sof, pr) - gas_sale)
            return (elec_cost(e_sep_only, pr) - sp) - (gas_cost(v["fuel"]) + elec_cost(v["elec"], pr))
        cross_sep = None
        if diff_sep(0.0) <= 0.0 < diff_sep(400.0):
            a, b = 0.0, 400.0
            for _ in range(80):
                mm = 0.5 * (a + b)
                if diff_sep(mm) < 0:
                    a = mm
                else:
                    b = mm
            cross_sep = round(0.5 * (a + b), 1)
        # CO2: heater combustion only + grid upstream for purchased electricity
        co2_v3_furnace = v["fuel"] * HRS * MMBTU_PER_MWH * GAS_T_PER_MMBTU
        out[c] = {
            "by_price": rows,
            "crossover_price_usd_mwh_electric_vs_v3": None if cross is None else round(cross, 1),
            "combo_vs_v3_crossover_prices_usd_mwh": roots,
            "combo_lower_energy_cost_than_v3_at_prices": combo_wins_below,
            "separation_only_electric_mwe_excl_cake": round(e_sep_only, 2),
            "crossover_price_usd_mwh_electric_vs_v3_separation_only": cross_sep,
            "v3_fired_heater_combustion_co2_t_yr": round(co2_v3_furnace, 0),
            "electric_mesh_heater_combustion_co2_t_yr": 0.0,
            "electric_mesh_grid_upstream_co2_t_yr_at_avg_grid": round(e_total * HRS * GRID_T_PER_MWH, 0),
            "polar_knockdown_electric_series_pct": pur["cases"][c]["polar_sn_asphaltene_metal_gum_knockdown_series_pct"],
            "polar_knockdown_v3_pct": pur["cases"][c]["v3_single_stage_electrostatic_knockdown_pct"],
        }
    return {"sim": "sim_E5_head_to_head", "knob": "HOILHYBE26", "source_ids": ["", ""],
            "gas_price_usd_mmbtu": GAS_USD_MMBTU, "furnace_efficiency": FURNACE_ETA, "cases": out}

# ---------------- sim_E6: tiers ----------------
V3_TIERS = [
    ("C1", "Electric mesh slip-stream pod 10k bpd (buried or elevated trunk)", 10000.0),
    ("C2", "C1 + brine pre-stripper + DC sour-water stripper + H2S-to-acid skid", 10000.0),
    ("M1", "Full 150k bpd charged-mesh vacuum cascade pipe + no-arc cake finisher", 150000.0),
    ("M2", "M1 + brine pre-stripper + closed-loop water/acid-gas + C1-C4 SOFC self-power", 150000.0),
    ("P1a", "M2 + needle-coke stop-point from electric cake finisher", 150000.0),
    ("P1b", "P1a + electric graphitization + pitch carbon fiber", 150000.0),
    ("P2", "P1b + dual-door V/Ni/La/Ce recovery (acid leach) + byproducts hub", 150000.0),
]

def v3_tier_lookup():
    d = {}
    for t in V3["sim_09"]["tiers"].values():
        for o in t["options"]:
            d[o["id"]] = o
    return d

def sim_E6_tiers(h2h, pur, acid):
    v3t = v3_tier_lookup()
    # capex deltas vs V3 (remove fired heater, add HV power supply, meshes, cartridges, buried civil)
    capex_mult = {"worst": 1.06, "middle": 1.02, "best": 0.97}
    # extra non-energy value vs V3: cleaner cuts (hydrotreater), acid/sulfur, fertilizer; minus mesh maintenance
    out = {}
    for pr in ELEC_PRICES:
        tiers = {}
        for c_i, c in enumerate(CASES):
            h = h2h["cases"][c]["by_price"][str(int(pr))]
            extra = {
                "worst": 0.6 * (pur["cases"][c]["polar_sn_asphaltene_metal_gum_knockdown_series_pct"] - pur["cases"][c]["v3_single_stage_electrostatic_knockdown_pct"]) / 10.0,
                "middle": 0.8 * (pur["cases"][c]["polar_sn_asphaltene_metal_gum_knockdown_series_pct"] - pur["cases"][c]["v3_single_stage_electrostatic_knockdown_pct"]) / 10.0,
                "best": 1.0 * (pur["cases"][c]["polar_sn_asphaltene_metal_gum_knockdown_series_pct"] - pur["cases"][c]["v3_single_stage_electrostatic_knockdown_pct"]) / 10.0,
            }[c]
            ac = acid["cases"][c]
            byp = max(ac["sulfur_route_revenue_musd_yr"], ac["acid_route_revenue_musd_yr"]) + ac["ammonium_sulfate_revenue_musd_yr"]
            maint = {"worst": 1.6, "middle": 1.2, "best": 0.9}[c]
            for tid, name, bpd in V3_TIERS:
                sc = bpd / 150000.0
                base = v3t[tid]
                cap = base["capex_wmb_musd"][c] * capex_mult[c]
                energy_delta = (h["v3_hybrid_energy_cost_musd_yr"] - h["electric_mesh_energy_cost_musd_yr"]) * sc
                eb = base["ebitda_wmb_musd_yr"][c] + energy_delta + (extra + byp - maint) * sc
                tiers.setdefault(tid, {"id": tid, "name": name, "capex": {}, "ebitda": {}, "payback": {}, "v3_capex": {}, "v3_ebitda": {}, "v3_payback": {}})
                tiers[tid]["capex"][c] = round(cap, 2)
                tiers[tid]["ebitda"][c] = round(eb, 2)
                tiers[tid]["payback"][c] = round(cap / eb, 2) if eb > 0 else None
                tiers[tid]["v3_capex"][c] = base["capex_wmb_musd"][c]
                tiers[tid]["v3_ebitda"][c] = base["ebitda_wmb_musd_yr"][c]
                tiers[tid]["v3_payback"][c] = base["payback_yr"][c]
        out[str(int(pr))] = tiers
    return {"sim": "sim_E6_tiers", "private_control_layer_credit_usd": 0.0, "by_price": out}

def run_all():
    mesh = sim_E1_mesh_cascade()
    pur = sim_E2_hvdc_purity_fouling()
    acid = sim_E3_water_acid_selfpower(mesh)
    cake = sim_E4_cake_finisher(mesh)
    h2h = sim_E5_head_to_head(mesh, pur, acid)
    tiers = sim_E6_tiers(h2h, pur, acid)
    res = {"run_date": "2026-12-26", "inventor": "the project", "private_control_layer_in_commercial_models": False,
           "sims": {"sim_E1": mesh, "sim_E2": pur, "sim_E3": acid, "sim_E4": cake, "sim_E5": h2h, "sim_E6": tiers}}
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    os.chmod(OUT_JSON, 0o600)
    return res

if __name__ == "__main__":
    r = run_all()
    s = r["sims"]
    for c in CASES:
        m = s["sim_E1"]["cases"][c]
        print(c, "E_buried", m["total_electric_buried_mwe"], "E_elev", m["total_electric_elevated_mwe"], "net_sep", m["net_separation_heat_mwth"], "cake", m["cake_finisher_electric_mwe"], "fcc", m["fcc_regenerator_heat_credit_mwth"])
        print("  E2", json.dumps(s["sim_E2"]["cases"][c]))
        a = s["sim_E3"]["cases"][c]
        print("  E3", {k: a[k] for k in a if k != "dispatch_by_electricity_price"}, json.dumps(a["dispatch_by_electricity_price"]))
        print("  E4", json.dumps(s["sim_E4"]["cases"][c]))
        print("  E5", json.dumps(s["sim_E5"]["cases"][c]))
    for pr, t in s["sim_E6"]["by_price"].items():
        for tid, o in t.items():
            print(pr, tid, o["capex"], o["ebitda"], o["payback"], "V3", o["v3_ebitda"], o["v3_payback"])
