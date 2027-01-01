"""v2 physics/chemistry/economics sim for Master Row #451 (the project), v2 upgrades adopted .
Reuses v1 plant parameters exactly (run_coal_step4.py) so v1 and v2 are directly comparable.
First-order pointers, not proof. Conservation enforced; no over-unity; Syldrun excluded ()."""
import json, os

HRS = 8760.0
CASES = {
 "worst": dict(cf=0.55, eta_th=0.33, coal_hhv=23.0, ash_frac=0.10, fly_frac=0.75, s_frac=0.015, so2_cap=0.80,
   reo_ppm=300.0, reo_yield=0.55, reo_mixed_price=35.0, fe_frac=0.05, fe_price=90.0,
   c_divert=0.015, c_yield=0.35, c_price=1200.0, geo_share=0.65, geo_price=85.0, co2_min_per_t=0.04,
   flue_dt=60.0, whr_eta=0.08, id_dp=1.5, ash_avoid=25.0, so2_avoid=35.0,
   pond_ppm=300.0, pond_yield=0.60, pond_fj_kwh_t=900.0,
   capex_full=145.0, capex_ash=65.0, opex_full=19.5, opex_ash=11.5,
   # v2 additions (conservative)
   ga_ppm=20.0, ga_yield=0.40, ga_price=250.0,
   ge_ppm=3.0, ge_yield=0.35, ge_price=900.0,
   li_ppm=60.0, li_yield=0.30, lce_price=10.0,
   al_frac=0.18, al_yield=0.15, al_price=350.0,
   sep_recovery=0.80, sep_price=75.0, polish_opex_kg=8.0, polish_kwh_kg=3.0,
   recycle=0.95, zld_gj_t=2.6, zld_kwh_t=25.0, zld_salt_frac=0.03, salt_price=60.0,
   co2_regen_gj_t=3.0, co2_flue_frac=0.12, co2_capture_eff=0.90, co2_comp_mwh_t=0.11, co2_45q=60.0,
   co2_capex_per_tpy=200.0, co2_opex_t=20.0,
   gypsum_price=8.0, limestone_price=25.0, gypsum_opex_t=6.0,
   nh4_price=150.0, nh3_price=600.0),
 "mid": dict(cf=0.65, eta_th=0.35, coal_hhv=24.5, ash_frac=0.11, fly_frac=0.75, s_frac=0.020, so2_cap=0.90,
   reo_ppm=450.0, reo_yield=0.72, reo_mixed_price=65.0, fe_frac=0.07, fe_price=120.0,
   c_divert=0.025, c_yield=0.42, c_price=1800.0, geo_share=0.65, geo_price=135.0, co2_min_per_t=0.07,
   flue_dt=70.0, whr_eta=0.11, id_dp=1.1, ash_avoid=38.0, so2_avoid=50.0,
   pond_ppm=450.0, pond_yield=0.75, pond_fj_kwh_t=720.0,
   capex_full=115.0, capex_ash=50.0, opex_full=23.0, opex_ash=13.0,
   ga_ppm=30.0, ga_yield=0.55, ga_price=350.0,
   ge_ppm=6.0, ge_yield=0.50, ge_price=1300.0,
   li_ppm=100.0, li_yield=0.45, lce_price=14.0,
   al_frac=0.22, al_yield=0.25, al_price=400.0,
   sep_recovery=0.86, sep_price=95.0, polish_opex_kg=6.0, polish_kwh_kg=2.0,
   recycle=0.97, zld_gj_t=2.5, zld_kwh_t=20.0, zld_salt_frac=0.04, salt_price=80.0,
   co2_regen_gj_t=2.6, co2_flue_frac=0.13, co2_capture_eff=0.90, co2_comp_mwh_t=0.10, co2_45q=72.5,
   co2_capex_per_tpy=150.0, co2_opex_t=15.0,
   gypsum_price=15.0, limestone_price=20.0, gypsum_opex_t=5.0,
   nh4_price=200.0, nh3_price=500.0),
 "best": dict(cf=0.75, eta_th=0.37, coal_hhv=26.0, ash_frac=0.12, fly_frac=0.75, s_frac=0.025, so2_cap=0.96,
   reo_ppm=650.0, reo_yield=0.85, reo_mixed_price=105.0, fe_frac=0.09, fe_price=150.0,
   c_divert=0.035, c_yield=0.50, c_price=2600.0, geo_share=0.65, geo_price=195.0, co2_min_per_t=0.11,
   flue_dt=80.0, whr_eta=0.14, id_dp=0.8, ash_avoid=55.0, so2_avoid=65.0,
   pond_ppm=650.0, pond_yield=0.86, pond_fj_kwh_t=550.0,
   capex_full=90.0, capex_ash=38.0, opex_full=29.5, opex_ash=15.0,
   ga_ppm=45.0, ga_yield=0.70, ga_price=450.0,
   ge_ppm=10.0, ge_yield=0.65, ge_price=1800.0,
   li_ppm=150.0, li_yield=0.60, lce_price=20.0,
   al_frac=0.26, al_yield=0.35, al_price=450.0,
   sep_recovery=0.92, sep_price=110.0, polish_opex_kg=4.0, polish_kwh_kg=1.5,
   recycle=0.99, zld_gj_t=2.4, zld_kwh_t=15.0, zld_salt_frac=0.05, salt_price=100.0,
   co2_regen_gj_t=2.3, co2_flue_frac=0.14, co2_capture_eff=0.90, co2_comp_mwh_t=0.09, co2_45q=85.0,
   co2_capex_per_tpy=110.0, co2_opex_t=12.0,
   gypsum_price=22.0, limestone_price=15.0, gypsum_opex_t=4.0,
   nh4_price=250.0, nh3_price=400.0),
}
ORDER = ["worst", "mid", "best"]
ACID_PER_T_ASH = 0.18          # v1: 180 kg H2SO4-eq per t ash
WASH_WATER_T_PER_T = 2.5       # v1 bin slurry water
ACID_PER_T_AL2O3 = 3 * 98.08 / 101.96 * 1.2   # stoichiometric + 20% excess
LCE_PER_LI = 5.323
DAMPER_CAPEX_M = {"worst": 0.40, "mid": 0.30, "best": 0.25}
DAMPER_OPEX_M = 0.02
SCALE_EXP = 0.80               # v1 industrial scale exponent
POD_SCALE_EXP = 0.70           # small containerized pod
POD_CONTAINER_FACTOR = 1.15

def r2(x, n=2): return round(float(x), n)

def simulate(case, mw=500.0, carbon_line=True, pond_tpy=0.0, slip=1.0, pod=False,
             zld=True, co2=True, polish=True, extra_minerals=True, gypsum=True):
    c = CASES[case]
    s = mw / 500.0                      # plant scale (generation, flue gas)
    ss = s * slip                       # processed slip-stream scale
    cf = c["cf"]
    op_h = HRS * cf
    mwh_e = mw * cf * HRS
    coal_tpy = (mwh_e * 3.6) / c["eta_th"] / c["coal_hhv"]
    ash_fresh = coal_tpy * c["ash_frac"] * slip
    pond = pond_tpy
    ash = ash_fresh + pond
    fly = ash_fresh * c["fly_frac"]; bottom = ash_fresh - fly

    # ---------- SO2 / acid ----------
    so2_gen = coal_tpy * c["s_frac"] * (64.06 / 32.06)
    so2_cap = so2_gen * c["so2_cap"] * slip          # slip-stream captures its share only
    acid_prod = so2_cap * (98.08 / 64.06)
    acid_primary = ash * ACID_PER_T_ASH
    al_t_target = ash * c["al_frac"] * c["al_yield"] if extra_minerals else 0.0
    acid_after_primary = max(0.0, acid_prod - acid_primary)
    al_t = min(al_t_target, acid_after_primary / ACID_PER_T_AL2O3)   # alumina limited by available on-site acid
    acid_alumina = al_t * ACID_PER_T_AL2O3
    acid_leach = acid_primary + acid_alumina
    acid_short = max(0.0, acid_leach - acid_prod)
    acid_surplus = max(0.0, acid_prod - acid_leach)
    purchased_acid_cost = acid_short * 150.0 / 1e6

    # ---------- critical minerals ----------
    reo_mixed = ash_fresh * c["reo_ppm"] * 1e-6 * 1000 * c["reo_yield"] + pond * c["pond_ppm"] * 1e-6 * 1000 * c["pond_yield"]
    if polish:
        reo_sep = reo_mixed * c["sep_recovery"]; reo_rev = reo_sep * c["sep_price"] / 1e6
    else:
        reo_sep = 0.0; reo_rev = reo_mixed * c["reo_mixed_price"] / 1e6
    ga_kg = ash * c["ga_ppm"] * 1e-6 * 1000 * c["ga_yield"] if extra_minerals else 0.0
    ge_kg = ash * c["ge_ppm"] * 1e-6 * 1000 * c["ge_yield"] if extra_minerals else 0.0
    li_kg = ash * c["li_ppm"] * 1e-6 * 1000 * c["li_yield"] if extra_minerals else 0.0
    lce_t = li_kg * LCE_PER_LI / 1000
    ga_rev = ga_kg * c["ga_price"] / 1e6
    ge_rev = ge_kg * c["ge_price"] / 1e6
    li_rev = lce_t * 1000 * c["lce_price"] / 1e6
    al_rev = al_t * c["al_price"] / 1e6
    # scandium is inside the REE+Y+Sc basket already counted in REO (subset, not added)
    sc_subset_kg = ash * 25e-6 * 1000 * c["reo_yield"]

    # surplus acid -> FGD gypsum (default) ; ammonium sulfate as alternate (not additive)
    if gypsum:
        gypsum_t = acid_surplus * (172.17 / 98.08)
        limestone_t = acid_surplus * (100.09 / 98.08) * 1.05
        gypsum_rev = gypsum_t * c["gypsum_price"] / 1e6
        gypsum_cost = (limestone_t * c["limestone_price"] + gypsum_t * c["gypsum_opex_t"]) / 1e6
        nh4_t = acid_surplus * (132.14 / 98.08); nh3_t = acid_surplus * (34.06 / 98.08)
        nh4_net = (nh4_t * c["nh4_price"] - nh3_t * c["nh3_price"]) / 1e6
    else:
        gypsum_t = limestone_t = gypsum_rev = gypsum_cost = nh4_t = nh3_t = nh4_net = 0.0

    fe_t = ash * c["fe_frac"]; fe_rev = fe_t * c["fe_price"] / 1e6
    c_prod = coal_tpy * slip * c["c_divert"] * c["c_yield"] if carbon_line else 0.0
    c_rev = c_prod * c["c_price"] / 1e6

    # geopolymer from remaining solids (mass conserved)
    solids_out_extra = al_t + (ga_kg + ge_kg + li_kg) / 1000 + reo_mixed / 1000
    clean_ash = ash * (1 - c["fe_frac"] - 0.02) - solids_out_extra
    geo_t = clean_ash / c["geo_share"]
    geo_rev = geo_t * c["geo_price"] / 1e6
    geo_blocks_m = geo_t * 50 / 1e6

    # mineralization (storage destination, subset of captured CO2 when capture is on)
    plant_co2 = coal_tpy * 2.45 * slip
    co2_min_potential = ash * c["co2_min_per_t"]

    # ---------- heat budget (MW_th, operating-average) ----------
    coal_kg_s = coal_tpy * 1000 / (op_h * 3600) * slip
    flue_kg_s = coal_kg_s * 11.2
    flue_heat = flue_kg_s * 1.08 * c["flue_dt"] / 1000
    ash_kg_s = ash * 1000 / (op_h * 3600)
    bin_heat = ash_kg_s * (0.85 + 2.5 * 4.184) * 65 * 1.15 / 1000 + ash_kg_s * 1.2 * 45 / 1000

    id_fan = (flue_kg_s / 0.85) * c["id_dp"] * 1000 / (0.72 * 1e6)
    wash_t = ash * WASH_WATER_T_PER_T
    evap_t = wash_t * (1 - c["recycle"]) if zld else 0.0
    zld_heat = evap_t * c["zld_gj_t"] / (op_h * 3.6)
    zld_e = evap_t * c["zld_kwh_t"] / op_h / 1000
    zld_salt_t = evap_t * c["zld_salt_frac"] if zld else 0.0
    zld_salt_rev = zld_salt_t * c["salt_price"] / 1e6
    polish_e = (reo_mixed * c["polish_kwh_kg"] / op_h / 1000) if polish else 0.0
    gypsum_e = gypsum_t * 15.0 / op_h / 1000
    pond_fj_e = pond * c["pond_fj_kwh_t"] / op_h / 1000

    # WHR sized to cover ID fan + new auxiliaries with 15% margin (estimate incl. CO2 compression)
    co2_e_est = 0.0
    if co2:
        rem_est = max(0.0, flue_heat - bin_heat - zld_heat)
        co2_e_est = rem_est * op_h * 3.6 / c["co2_regen_gj_t"] * c["co2_comp_mwh_t"] / op_h
    # WHR is sized to cover the ID fan + new auxiliaries with a 15% margin (not the whole surplus),
    # so ZLD and CO2 capture get the remaining heat. CO2 compression is iterated below.
    surplus_after_bin = max(0.0, flue_heat - bin_heat)
    whr_heat_need = 1.15 * (id_fan + zld_e + polish_e + gypsum_e) / c["whr_eta"]
    whr_heat = min(surplus_after_bin, whr_heat_need)
    whr_e = whr_heat * c["whr_eta"]
    after_whr = surplus_after_bin - whr_heat
    zld_heat_used = min(after_whr, zld_heat)
    remaining = after_whr - zld_heat_used

    # CO2 capture on remaining heat only
    if co2 and remaining > 0:
        regen_limited_t = remaining * op_h * 3.6 / c["co2_regen_gj_t"]
        flue_limited_t = plant_co2 * c["co2_flue_frac"] * c["co2_capture_eff"]
        co2_cap_t = min(regen_limited_t, flue_limited_t)
        co2_heat = co2_cap_t * c["co2_regen_gj_t"] / (op_h * 3.6)
    else:
        co2_cap_t = 0.0; co2_heat = 0.0
    co2_e = co2_cap_t * c["co2_comp_mwh_t"] / op_h
    # If adding CO2 compression makes net auxiliary power negative, move heat from CO2 regeneration to WHR.
    base_aux = id_fan + zld_e + polish_e + gypsum_e
    for _ in range(50):
        if whr_e + 1e-12 >= base_aux + co2_e or co2_heat <= 0:
            break
        # partial shift: solve whr_e + eta*x = base_aux + co2_e*(1 - x/co2_heat) for x
        deficit_e = (base_aux + co2_e) - whr_e
        slope = c["whr_eta"] + co2_e / co2_heat
        shift = min(co2_heat, deficit_e / slope)
        co2_heat -= shift; whr_heat += shift; whr_e = whr_heat * c["whr_eta"]
        co2_cap_t = co2_heat * op_h * 3.6 / c["co2_regen_gj_t"]
        co2_e = co2_cap_t * c["co2_comp_mwh_t"] / op_h
    # Keep net auxiliary power strictly positive: hold a margin of max(0.05 MW_e, 5% of aux load),
    # moving CO2 regeneration heat to #379 WHR if needed. Any heat left after that also goes to WHR.
    aux_total = base_aux + co2_e
    margin_e = max(0.05 * ss, 0.05 * aux_total)
    for _ in range(50):
        if whr_e + 1e-12 >= aux_total + margin_e or co2_heat <= 0:
            break
        deficit_e = (aux_total + margin_e) - whr_e
        slope = c["whr_eta"] + (co2_e / co2_heat if co2_heat > 0 else 0.0)
        shift = min(co2_heat, deficit_e / slope)
        co2_heat -= shift; whr_heat += shift; whr_e = whr_heat * c["whr_eta"]
        co2_cap_t = co2_heat * op_h * 3.6 / c["co2_regen_gj_t"]
        co2_e = co2_cap_t * c["co2_comp_mwh_t"] / op_h
        aux_total = base_aux + co2_e
    unallocated = max(0.0, flue_heat - (bin_heat + whr_heat + zld_heat_used + co2_heat))
    whr_heat += unallocated; whr_e = whr_heat * c["whr_eta"]; unallocated = 0.0
    aux_total = base_aux + co2_e
    net_aux = whr_e - aux_total
    heat_sum = bin_heat + whr_heat + zld_heat_used + co2_heat
    co2_min_stored = min(co2_min_potential, co2_cap_t) if co2 else co2_min_potential
    co2_removed_t = co2_cap_t if co2 else co2_min_potential

    # ---------- economics ----------
    avoided = (ash * c["ash_avoid"] + so2_cap * c["so2_avoid"]) / 1e6
    gross = avoided + reo_rev + fe_rev + c_rev + geo_rev + ga_rev + ge_rev + li_rev + al_rev + gypsum_rev + zld_salt_rev
    if pod:
        scale_cost = (ss ** POD_SCALE_EXP) * POD_CONTAINER_FACTOR
    else:
        scale_cost = s ** SCALE_EXP
    base_capex = (c["capex_full"] if carbon_line else c["capex_ash"]) * scale_cost + (12.0 * (pond / 100000.0) ** SCALE_EXP if pond else 0.0)
    base_opex = (c["opex_full"] if carbon_line else c["opex_ash"]) * ss + pond * 35.0 / 1e6
    polish_capex = (4.0 * (ss ** 0.7) if polish else 0.0) + (2.0 * (ss ** 0.7) if extra_minerals else 0.0)
    polish_opex = (reo_mixed * c["polish_opex_kg"] / 1e6) if polish else 0.0
    zld_capex = 6.0 * (ss ** 0.7) if zld else 0.0
    zld_opex = evap_t * 8.0 / 1e6
    gypsum_capex = 5.0 * (ss ** 0.7) if gypsum else 0.0
    co2_capex = co2_cap_t * c["co2_capex_per_tpy"] / 1e6
    co2_opex = co2_cap_t * c["co2_opex_t"] / 1e6
    damper_capex = DAMPER_CAPEX_M[case] * (0.5 if pod else s ** 0.5)
    capex = base_capex + polish_capex + zld_capex + gypsum_capex + co2_capex + damper_capex
    opex = base_opex + polish_opex + zld_opex + gypsum_cost + co2_opex + DAMPER_OPEX_M * ss ** 0.5 + purchased_acid_cost
    credit_45q = co2_cap_t * c["co2_45q"] / 1e6
    net_ex = gross - opex
    net_in = net_ex + credit_45q
    pb = lambda net: capex / net if net > 0 else None
    return {
      "case": case, "mw": mw, "slip": slip, "carbon_line": carbon_line, "pond_tpy": pond,
      "coal_tpy": r2(coal_tpy, 0), "ash_fresh_tpy": r2(ash_fresh, 0), "fly_ash_tpy": r2(fly, 0), "bottom_ash_tpy": r2(bottom, 0),
      "ash_processed_tpy": r2(ash, 0),
      "so2_cap_tpy": r2(so2_cap, 0), "acid_produced_tpy": r2(acid_prod, 0),
      "acid_primary_leach_tpy": r2(acid_primary, 0), "acid_alumina_tpy": r2(acid_alumina, 0),
      "acid_leach_total_tpy": r2(acid_leach, 0), "acid_surplus_tpy": r2(acid_surplus, 0), "acid_short_tpy": r2(acid_short, 0),
      "acid_self_sufficiency_x": r2(acid_prod / acid_leach),
      "gypsum_tpy": r2(gypsum_t, 0), "limestone_tpy": r2(limestone_t, 0), "gypsum_rev_m": r2(gypsum_rev), "gypsum_cost_m": r2(gypsum_cost),
      "nh4sulfate_alt_tpy": r2(nh4_t, 0), "nh4_alt_net_m": r2(nh4_net),
      "reo_mixed_kg": r2(reo_mixed, 0), "reo_separated_kg": r2(reo_sep, 0), "reo_rev_m": r2(reo_rev),
      "sc_subset_of_reo_kg": r2(sc_subset_kg, 0),
      "ga_kg": r2(ga_kg, 0), "ga_rev_m": r2(ga_rev), "ge_kg": r2(ge_kg, 0), "ge_rev_m": r2(ge_rev),
      "li_kg": r2(li_kg, 0), "lce_t": r2(lce_t, 1), "li_rev_m": r2(li_rev),
      "al2o3_t": r2(al_t, 0), "al2o3_target_t": r2(al_t_target, 0), "al_rev_m": r2(al_rev),
      "fe_tpy": r2(fe_t, 0), "fe_rev_m": r2(fe_rev), "c_prod_tpy": r2(c_prod, 0), "c_rev_m": r2(c_rev),
      "clean_ash_tpy": r2(clean_ash, 0), "geo_tpy": r2(geo_t, 0), "geo_blocks_m": r2(geo_blocks_m), "geo_rev_m": r2(geo_rev),
      "flue_heat_mw": r2(flue_heat), "bin_heat_mw": r2(bin_heat), "whr_heat_mw": r2(whr_heat), "zld_heat_mw": r2(zld_heat_used),
      "co2_heat_mw": r2(co2_heat), "unallocated_heat_mw": r2(unallocated), "heat_sum_mw": r2(heat_sum),
      "id_fan_mw_e": r2(id_fan), "zld_mw_e": r2(zld_e, 3), "polish_mw_e": r2(polish_e, 3), "gypsum_mw_e": r2(gypsum_e, 3),
      "co2_comp_mw_e": r2(co2_e, 3), "whr_mw_e": r2(whr_e), "aux_total_mw_e": r2(aux_total), "net_aux_mw_e": r2(net_aux),
      "pond_fj_mw_e": r2(pond_fj_e), "net_aux_incl_fj_mw_e": r2(net_aux - pond_fj_e),
      "wash_water_tpy": r2(wash_t, 0), "zld_evap_tpy": r2(evap_t, 0), "water_recycled_tpy": r2(wash_t * c["recycle"] if zld else 0.0, 0),
      "recycle_frac": c["recycle"] if zld else 0.0, "zld_salt_tpy": r2(zld_salt_t, 0), "zld_salt_rev_m": r2(zld_salt_rev),
      "stack_co2_tpy": r2(plant_co2, 0), "co2_captured_tpy": r2(co2_cap_t, 0), "co2_captured_pct_stack": r2(100 * co2_cap_t / plant_co2),
      "co2_regen_gj_t": c["co2_regen_gj_t"], "co2_min_potential_tpy": r2(co2_min_potential, 0), "co2_mineralized_stored_tpy": r2(co2_min_stored, 0),
      "co2_removed_tpy": r2(co2_removed_t, 0),
      "avoided_m": r2(avoided), "gross_val_m": r2(gross), "capex_m": r2(capex), "opex_m": r2(opex),
      "capex_breakdown_m": {"base_v1": r2(base_capex), "polish_and_minerals": r2(polish_capex), "zld": r2(zld_capex), "gypsum": r2(gypsum_capex), "co2_capture": r2(co2_capex), "damper": r2(damper_capex)},
      "credit_45q_m": r2(credit_45q), "net_ex45q_m": r2(net_ex), "net_incl45q_m": r2(net_in),
      "payback_ex45q_yr": (r2(pb(net_ex)) if pb(net_ex) else None), "payback_incl45q_yr": (r2(pb(net_in)) if pb(net_in) else None),
    }

def scenarios():
    out = {}
    out["full_500_v2"] = {k: simulate(k, 500, True) for k in ORDER}
    out["tierC_500_v2"] = {k: simulate(k, 500, False) for k in ORDER}
    out["pod_25_v2"] = {k: simulate(k, 500, True, slip=0.05, pod=True) for k in ORDER}
    out["pond_500_v2"] = {k: simulate(k, 500, True, pond_tpy=100000.0) for k in ORDER}
    out["full_1000_v2"] = {k: simulate(k, 1000, True) for k in ORDER}
    return out

if __name__ == "__main__":
    os.umask(0o077)
    here = os.path.dirname(os.path.abspath(__file__))
    res = scenarios()
    with open(os.path.join(here, "SIM-V2-RESULTS.json"), "w") as f:
        json.dump(res, f, indent=2)
    keys = ["ash_processed_tpy","acid_produced_tpy","acid_leach_total_tpy","acid_surplus_tpy","gypsum_tpy","reo_mixed_kg","reo_separated_kg",
            "ga_kg","ge_kg","li_kg","al2o3_t","geo_blocks_m","flue_heat_mw","bin_heat_mw","whr_heat_mw","zld_heat_mw","co2_heat_mw","unallocated_heat_mw",
            "whr_mw_e","aux_total_mw_e","net_aux_mw_e","co2_captured_tpy","co2_captured_pct_stack","capex_m","opex_m","gross_val_m",
            "net_ex45q_m","net_incl45q_m","payback_ex45q_yr","payback_incl45q_yr"]
    for name, d in res.items():
        print("==", name)
        for k in keys:
            print(f"  {k:24s}", " | ".join(str(d[c][k]) for c in ORDER))
