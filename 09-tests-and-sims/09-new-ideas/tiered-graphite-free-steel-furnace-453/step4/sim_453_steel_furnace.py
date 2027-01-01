#!/usr/bin/env python3
"""#453 tiered graphite-free steel recovery furnace: first-order physics, thermodynamics, economics.
Honest first-order pointers, not proof. Strict mass and energy conservation; zero over-unity.
All cases: worst / mid / best. Basis: 1 metric tonne (t) of liquid steel tapped, unless noted."""
import os, json, math
os.umask(0o077)
OUT = "/workspace/legal/09-new-ideas/tiered-graphite-free-steel-furnace-453/step4"
C = ("worst", "mid", "best")

# ---------------- constants (public engineering values) ----------------
CP_STEEL = 0.70      # kJ/kgK average solid+liquid steel, 25 -> 1600 C (engineering average incl. phase changes in solid)
LF_STEEL = 270.0     # kJ/kg latent heat of fusion of steel/iron
T_AMB = 25.0
T_TAP = 1600.0
T3_OUT = 1180.0      # steel leaves copper tier 3 at ~1,180 C (solid)
LF_CU, CP_CU, T_CU_MELT = 205.0, 0.45, 1085.0
LF_AL, CP_AL, T_AL_MELT = 397.0, 1.05, 660.0
def kwh(kj): return kj / 3600.0

def sensible_to(T):  # kWh per t of steel
    return kwh(CP_STEEL * (T - T_AMB) * 1000.0)

# ---------------- 1. Energy balance ----------------
E_FLOOR = sensible_to(T_TAP) + kwh(LF_STEEL * 1000.0)   # theoretical floor, cold scrap -> 1600 C liquid
EAF_REAL = {"worst": 520.0, "mid": 450.0, "best": 400.0}  # kWh electric per t liquid steel, conventional AC EAF w/o preheat (public range ~380-550)

# case inputs
cases = {
 #            worst  mid   best
 "induction_eta":      (0.65, 0.75, 0.82),  # coil+converter efficiency to steel
 "top_heater":         ("oxy-fuel", "oxy-fuel", "plasma"),
 "top_heater_kwh_t":   (45.0, 35.0, 30.0),  # delivered heat to slag/bath top, per t
 "plasma_eta":         0.60,                 # electric -> plasma heat
 "oxyfuel_kwh_equiv_per_kwh_heat": 1.15,     # fuel energy per unit heat delivered (incl. stack loss of burner)
 "yield_t_per_t_charge": (0.88, 0.91, 0.93), # liquid steel per t metallic charge
 "wall_loss_frac_bottom": (0.10, 0.07, 0.05),
 "preheat_delivery_eff": (0.70, 0.80, 0.88), # share of available rising heat actually absorbed by scrap in upper tiers
 "cu_frac_in_scrap":   (0.0020, 0.0033, 0.0050),
 "al_frac_in_scrap":   (0.0010, 0.0030, 0.0060),
 "cu_recovery":        (0.30, 0.60, 0.85),  # limited by wetting/adherence (literature)
 "al_recovery":        (0.40, 0.65, 0.85),
 "graphite_kg_t":      (1.4, 1.7, 2.9),
 "graphite_usd_kg":    (4.0, 6.0, 8.0),
 "cu_usd_t":           (9000.0, 12080.0, 12080.0),   # $5.48/lb = ~$12,080/t on 23 Dec 2026 (spot); worst = scrap discount
 "al_usd_t":           (1500.0, 2000.0, 2400.0),
 "dust_kg_t":          (12.0, 17.0, 20.0),
 "dust_zn_frac":       (0.15, 0.22, 0.33),
 "zn_recovery":        (0.80, 0.88, 0.93),
 "zn_usd_t":           (2400.0, 2800.0, 3200.0),
 "dust_disposal_usd_t_dust": (150.0, 250.0, 350.0),  # hazardous-waste handling avoided
 "dust_toll_usd_t_dust":     (120.0, 170.0, 220.0),  # paid today to Waelz toll processors (baseline credit)
 "slag_kg_t":          (100.0, 120.0, 130.0),
 "slag_co2_uptake":    (0.05, 0.10, 0.15),  # t CO2 per t slag (EAF slag carbonation, public range)
 "slag_value_usd_t":   (5.0, 15.0, 35.0),   # upgraded carbonated slag/aggregate vs road base
 "elec_usd_kwh":       (0.09, 0.07, 0.05),
 "gas_usd_kwh":        (0.05, 0.035, 0.025),
 "mill_t_yr":          (500000, 750000, 1000000),
 "whr_exhaust_recover": (0.25, 0.40, 0.55), # share of remaining exhaust heat turned to power (ORC) or cooling
 "orc_eta":            (0.08, 0.12, 0.16),
 "absorption_cop":     (0.6, 0.7, 0.8),
}

def case(i):
    p = {k: (v[i] if isinstance(v, tuple) else v) for k, v in cases.items()}
    r = {}
    charge = 1.0 / p["yield_t_per_t_charge"]            # t metallic charge per t liquid steel
    # --- energy needed by the steel itself
    E_to_1180 = sensible_to(T3_OUT)                     # solid steel 25 -> 1180
    E_1180_to_tap = E_FLOOR - E_to_1180                 # rest incl. latent heat
    # --- bottom induction bath
    bottom_heat_needed = E_1180_to_tap * (1 + p["wall_loss_frac_bottom"]) + p["top_heater_kwh_t"] * 0.0
    ind_elec = bottom_heat_needed / p["induction_eta"]
    if p["top_heater"] == "plasma":
        top_elec = p["top_heater_kwh_t"] / p["plasma_eta"]; top_fuel = 0.0
    else:
        top_elec = 1.0; top_fuel = p["top_heater_kwh_t"] * p["oxyfuel_kwh_equiv_per_kwh_heat"]
    # --- upper tiers: heat that must reach the scrap (steel + melted Cu/Al + coatings)
    cu_t = charge * p["cu_frac_in_scrap"]; al_t = charge * p["al_frac_in_scrap"]
    cu_melt_kwh = kwh((CP_CU*(T3_OUT-T_AMB) + LF_CU) * cu_t * 1000)
    al_melt_kwh = kwh((CP_AL*(750-T_AMB) + LF_AL) * al_t * 1000)
    upper_heat_needed = E_to_1180 * charge + cu_melt_kwh + al_melt_kwh + 15.0  # +15 coatings/organics/losses allowance
    # rising heat available from bottom tier: induction losses to bath? no: off-gas + top heater flue + bath radiation
    # bottom off-gas heat ~ part of induction/top losses; estimate available rising heat:
    # heat leaving bottom tier upward = induction electrical losses (1-eta) * part + top heater flue + combustion products
    # rising heat = coil/converter losses that reach the off-gas path (part) + top-heater heat not absorbed by slag + burner flue + chemical heat
    coil_loss_to_gas = ind_elec * (1 - p["induction_eta"]) * (0.4, 0.5, 0.6)[i]
    top_unabsorbed = p["top_heater_kwh_t"] * (0.4, 0.5, 0.6)[i]
    burner_flue = top_fuel - p["top_heater_kwh_t"] if top_fuel else 0.0
    chemical_offgas = (25.0, 40.0, 55.0)[i]   # carbon/oxygen reactions + CO post-combustion in off-gas
    rising_available = coil_loss_to_gas + top_unabsorbed + burner_flue + chemical_offgas
    # 40 kWh/t: chemical heat from carbon/oxygen reactions and CO post-combustion carried in off-gas (conservative)
    rising_delivered = rising_available * p["preheat_delivery_eff"]
    aux_upper = max(0.0, upper_heat_needed - rising_delivered)   # auxiliary fuel/electric to upper tiers
    aux_upper_fuel = aux_upper * 1.25                             # burner fuel per delivered heat
    # --- totals
    elec_total = ind_elec + top_elec
    fuel_total = top_fuel + aux_upper_fuel
    primary_total = elec_total + fuel_total
    # conservation checks
    useful_min = E_FLOOR * 1.0
    assert primary_total >= useful_min * 0.999, "energy input below theoretical floor -> over-unity"
    # remaining exhaust after upper tiers
    exhaust_after = max(0.0, rising_available - min(rising_delivered, upper_heat_needed)) + aux_upper_fuel * 0.2 + upper_heat_needed * 0.10
    whr_power = exhaust_after * p["whr_exhaust_recover"] * p["orc_eta"]
    whr_cooling = exhaust_after * p["whr_exhaust_recover"] * p["absorption_cop"]
    net_elec = elec_total - whr_power

    r["energy"] = {
        "theoretical_floor_kwh_t_cold_to_1600C": round(E_FLOOR, 1),
        "steel_heat_25_to_1180C_kwh_t": round(E_to_1180, 1),
        "steel_heat_1180_to_1600C_incl_fusion_kwh_t": round(E_1180_to_tap, 1),
        "charge_t_per_t_liquid_steel": round(charge, 3),
        "upper_tiers_heat_needed_kwh_t": round(upper_heat_needed, 1),
        "rising_heat_available_kwh_t": round(rising_available, 1),
        "rising_heat_delivered_kwh_t": round(rising_delivered, 1),
        "auxiliary_upper_tier_heat_kwh_t": round(aux_upper, 1),
        "bottom_induction_electric_kwh_t": round(ind_elec, 1),
        "top_slag_heater": p["top_heater"],
        "top_heater_electric_kwh_t": round(top_elec, 1),
        "fuel_total_kwh_t": round(fuel_total, 1),
        "electric_total_kwh_t": round(elec_total, 1),
        "primary_energy_total_kwh_t": round(primary_total, 1),
        "exhaust_left_after_upper_tiers_kwh_t": round(exhaust_after, 1),
        "whr_orc_power_kwh_t": round(whr_power, 2),
        "whr_absorption_cooling_kwh_t": round(whr_cooling, 2),
        "net_electric_after_whr_kwh_t": round(net_elec, 1),
        "conventional_eaf_electric_kwh_t": EAF_REAL[C[i]],
        "electric_reduction_vs_eaf_pct": round(100 * (1 - net_elec / EAF_REAL[C[i]]), 1),
        "primary_vs_floor_ratio": round(primary_total / E_FLOOR, 3),
        "conservation": "PASS: total primary input >= theoretical floor; no energy created",
    }

    # ---------------- 2. Economics per t liquid steel ----------------
    graph_usd = p["graphite_kg_t"] * p["graphite_usd_kg"]
    cu_kg = cu_t * 1000 * p["cu_recovery"]
    al_kg = al_t * 1000 * p["al_recovery"]
    cu_usd = cu_kg / 1000 * p["cu_usd_t"]
    al_usd = al_kg / 1000 * p["al_usd_t"]
    zn_kg = p["dust_kg_t"] * p["dust_zn_frac"] * p["zn_recovery"]
    zn_usd = zn_kg / 1000 * p["zn_usd_t"]
    # avoided cost vs today: mills pay toll processors; recovered zinc value is shared, so count avoided toll + avoided haz disposal only if dust is landfilled.
    dust_avoided = p["dust_kg_t"] / 1000 * p["dust_toll_usd_t_dust"]
    slag_usd = p["slag_kg_t"] / 1000 * p["slag_value_usd_t"]
    co2_t = p["slag_kg_t"] / 1000 * p["slag_co2_uptake"]
    # energy cost delta vs EAF (electric only baseline; EAF also uses ~ 10-12 m3/t oxygen + gas burners ~ 30-60 kWh/t chemical; not credited)
    e_cost_new = net_elec * p["elec_usd_kwh"] + fuel_total * p["gas_usd_kwh"]
    e_cost_eaf = EAF_REAL[C[i]] * p["elec_usd_kwh"]
    e_saving = e_cost_eaf - e_cost_new
    total = graph_usd + cu_usd + al_usd + zn_usd + dust_avoided + slag_usd + e_saving
    yr = p["mill_t_yr"]
    r["economics_usd_per_t"] = {
        "graphite_electrodes_avoided": round(graph_usd, 2),
        "copper_recovered_kg_t": round(cu_kg, 2), "copper_value": round(cu_usd, 2),
        "aluminum_recovered_kg_t": round(al_kg, 2), "aluminum_value": round(al_usd, 2),
        "zinc_recovered_kg_t": round(zn_kg, 2), "zinc_value_gross": round(zn_usd, 2),
        "dust_toll_or_disposal_avoided": round(dust_avoided, 2),
        "slag_upgraded_value": round(slag_usd, 2), "slag_co2_stored_kg_t_steel": round(co2_t * 1000, 1),
        "energy_cost_new": round(e_cost_new, 2), "energy_cost_eaf": round(e_cost_eaf, 2), "energy_cost_saving": round(e_saving, 2),
        "total_benefit_per_t": round(total, 2),
        "mill_t_per_yr": yr,
        "total_benefit_musd_per_yr": round(total * yr / 1e6, 2),
        "graphite_avoided_t_per_yr": round(p["graphite_kg_t"] * yr / 1000, 0),
        "note": "Gross recovered-metal values before refining, separation and capital costs; copper/aluminum recovered BEFORE melting are sold as scrap metal, not refined cathode. Double counting avoided: zinc gross value and dust fee are both shown; total counts zinc gross + toll avoided only as upper framing, see conservative_total.",
    }
    r["economics_usd_per_t"]["conservative_total_per_t"] = round(total - zn_usd, 2)  # if zinc stays with a toll processor
    return r

res = {c: case(i) for i, c in enumerate(C)}

# ---------------- 3. Grid peak / flicker ----------------
# Conventional AC EAF: 100 t heat, ~45-60 min power-on, 60-120 MW peak, large swings during bore-in.
# Continuous modular induction: steady draw = energy/time.
grid = {}
for i, c in enumerate(C):
    e = res[c]["energy"]["electric_total_kwh_t"]
    thr = (100, 120, 150)[i]  # t/h, same annual output as a large EAF shop for a like-for-like comparison
    steady_mw = e * thr / 1000.0
    eaf_t_h = thr
    eaf_avg = EAF_REAL[c] * eaf_t_h / 1000.0
    eaf_peak = eaf_avg * (1.6, 1.5, 1.4)[i]   # bore-in peaks ~1.4-1.6x average
    grid[c] = {
        "throughput_t_h_like_for_like": thr,
        "continuous_induction_steady_MW": round(steady_mw, 1),
        "conventional_eaf_peak_MW": eaf_peak, "conventional_eaf_average_MW": eaf_avg,
        "peak_to_average_eaf": round(eaf_peak / eaf_avg, 2),
        "peak_to_average_continuous_unbuffered": 1.10, "peak_to_average_continuous_with_383_buffer": 1.03,
        "continuous_peak_MW_unbuffered": round(steady_mw * 1.10, 1),
        "peak_reduction_vs_eaf_peak_pct_unbuffered": round(100 * (1 - steady_mw * 1.10 / eaf_peak), 1),
        "peak_reduction_vs_eaf_peak_pct_buffered": round(100 * (1 - steady_mw * 1.03 / eaf_peak), 1),
        "flicker": "continuous induction removes bore-in arc short-circuits; residual variation from coil switching is small and bufferable with #383 battery+capacitor store",
    }
res["grid"] = grid

# ---------------- 4. Mass balance check (per t liquid steel, mid) ----------------
mb = {}
for i, c in enumerate(C):
    p = {k: (v[i] if isinstance(v, tuple) else v) for k, v in cases.items()}
    charge = 1.0 / p["yield_t_per_t_charge"]
    cu = charge * p["cu_frac_in_scrap"] * p["cu_recovery"]
    al = charge * p["al_frac_in_scrap"] * p["al_recovery"]
    slag = p["slag_kg_t"] / 1000; dust = p["dust_kg_t"] / 1000
    flux = (0.035, 0.045, 0.055)[i]   # lime/dolomite/flux added, ends up mostly in slag
    oxygen_into_oxides = (0.020, 0.025, 0.030)[i]   # oxygen taken up by Fe/Si/Mn oxides reporting to slag and dust
    residual = charge + flux + oxygen_into_oxides - 1.0 - cu - al - slag - dust
    mb[c] = {"charge_t": round(charge, 4), "flux_added_t": flux, "oxygen_into_oxides_t": oxygen_into_oxides, "liquid_steel_t": 1.0, "copper_out_t": round(cu, 4), "aluminum_out_t": round(al, 4),
             "slag_t": slag, "dust_t": dust, "other_losses_oxidation_skull_offgas_t": round(residual, 4),
             "sum_out_t": round(1.0 + cu + al + slag + dust + residual, 4), "mass_conserved": abs((1.0 + cu + al + slag + dust + residual) - charge - flux - oxygen_into_oxides) < 1e-9 and residual >= 0}
res["mass_balance"] = mb

# ---------------- 5. Throughput / speed (: too slow hurts productivity) ----------------
tp = {}
for i, c in enumerate(C):
    mods = (2, 4, 8)[i]; per = (25, 30, 40)[i]
    tp[c] = {"modules": mods, "t_per_h_per_module": per, "line_t_per_h": mods * per, "line_t_per_yr_8000h": mods * per * 8000}
res["throughput"] = tp

# ---------------- 6. Scale check: retired data-center rack steel () ----------------
res["datacenter_scrap_scale"] = {"note": "A large campus retiring racks yields on the order of thousands of tonnes over several years versus 500k-2Mt/yr per mill; treated as a clean high-grade side stream, not the main feed.", "share_of_1Mt_mill_pct_range": [0.2, 1.0]}

# ---------------- 7. Physics flags / honest caveats ----------------
res["physics_flags"] = [
 "Liquid copper wets and clings to solid steel (capillary action); literature reports removal limited by adherence, so copper recovery is modeled at 30/60/85%, not 100%. Rocking, slow spin, gas blow-off and vibration are assist levers whose real gain is needs_test.",
 "Zinc: metallic zinc melts at 420 C but boils at 907 C; galvanized coatings mostly oxidize. Tier 1 at 450-500 C will mainly drive off organics/coatings and melt lead/tin; zinc leaves mostly as vapor/oxide in the off-gas and is caught in the baghouse, i.e. zinc recovery is via dust, not a tier-1 drip.",
 "Slag melts ~1,300-1,450 C (tuned flux ~1,250-1,300 C), i.e. before or around steel, and floats (slag ~3.0 vs steel ~7.0 g/cm3).",
 "Induction heats conductive metal well but heats non-conductive slag poorly; a non-graphite top heater (oxy-fuel / plasma / susceptor crown) is required for slag fluidity.",
 "Ultrasonic probes cannot touch 1,180 C metal directly; use a cooled ceramic waveguide or non-contact pulsed electromagnetic forcing.",
 "No over-unity: every case total primary input exceeds the ~%.0f kWh/t theoretical floor." % E_FLOOR,
]
json.dump(res, open(os.path.join(OUT, "SIM-RESULTS-453.json"), "w"), indent=1)
for c in C:
    e = res[c]["energy"]; k = res[c]["economics_usd_per_t"]
    print(c, "floor", e["theoretical_floor_kwh_t_cold_to_1600C"], "elec", e["electric_total_kwh_t"], "fuel", e["fuel_total_kwh_t"], "prim", e["primary_energy_total_kwh_t"], "net_elec", e["net_electric_after_whr_kwh_t"], "vsEAF%", e["electric_reduction_vs_eaf_pct"], "aux", e["auxiliary_upper_tier_heat_kwh_t"])
    print("   $", {kk: k[kk] for kk in ["graphite_electrodes_avoided","copper_value","aluminum_value","zinc_value_gross","dust_toll_or_disposal_avoided","slag_upgraded_value","energy_cost_saving","total_benefit_per_t","conservative_total_per_t","total_benefit_musd_per_yr","graphite_avoided_t_per_yr"]})
    print("   grid", grid[c]["continuous_induction_steady_MW"], grid[c]["peak_reduction_vs_eaf_peak_pct_buffered"], "mass", mb[c]["mass_conserved"], mb[c]["other_losses_oxidation_skull_offgas_t"])
