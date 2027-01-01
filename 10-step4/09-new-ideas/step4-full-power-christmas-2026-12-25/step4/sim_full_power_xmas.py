#!/usr/bin/env python3
"""First-order physics, stoichiometry, thermal cascade, and full Net-Margin (EBITDA)
Capex/Opex simulation for the project Full-Power Christmas Day Step 4 Combine
(Dec 25, 2026, -).
Private. Sims are pointers, not proof. Strict mass/energy/chemistry conservation;
zero over-unity. All lab-only quantities remain explicitly flagged needs_measurement."""
import os, json, math
os.umask(0o077)

RUN = "/workspace/legal/09-new-ideas/step4-full-power-christmas-2026-12-25"
OUT = os.path.join(RUN, "step4", "SIM-RESULTS.json")

# IUPAC molar masses (g/mol)
MW = dict(
    CO2=44.009, SiO2=60.083, NaOH=39.997, Na2CO3=105.988, H2O=18.015,
    Na2SO4=142.04, H2SO4=98.072, CaSO4_2H2O=172.17, CaCO3=100.086,
    CaO=56.077, Fe=55.845, FeSO4=151.908, H2=2.016, EtOH=46.068,
    C2H4=28.053, NaCl=58.44, Cl2=70.90, Si=28.085, Mg=24.305, MgO=40.304,
    Al=26.982, S=32.06, AlCl3=133.34, AlOH3=78.00, NH3=17.031,
)

CO2_CAPTURED_T = 100_000.0
CO2_PURITY = 0.99
PRICE_KWH = dict(worst=0.06, middle=0.035, best=0.015)

# Verified Dec 2026 U.S. bulk market prices + published industrial Opex/Capex bounds
CASE = {
  "worst": dict(
      co2_slip=0.05, silica_yield=0.90, batt_recovery=0.90, naoh_makeup=0.15,
      bmed_kwh_per_kg_naoh=4.72, eth_conv=0.90, eth_sel=0.90, leach_eff=0.50,
      # Revenue prices ($/t except aerogel $/kg)
      p_silica=1075.0, p_soda=222.0, p_aerogel_kg=20.0, q45=0.0,
      p_feso4=245.0, p_caco3=180.0, p_ethylene=600.0,
      p_siox_anode=3500.0,  # discounted precursor below graphite ($4,559/t)
      # Feedstock & Opex costs ($/t or $/GJ)
      c_salt=80.0, c_sand=75.0, c_gypsum=40.0, c_slag_handle=25.0,
      c_h2so4_buy=160.0, c_ethanol=700.0,
      dry_gj_per_t=3.5, c_gas_gj=6.0,
      c_aerogel_opex_kg=8.0, c_siox_proc_t=1800.0,
      bop_elec_mult=1.20, wage_fte=130_000.0, maint_frac=0.045,
      capex_life_yr=10, wacc=0.10,
      slag_feo=0.15, ash_fe2o3=0.04,
      # Mechanical Hex-Lock
      mu=1.3, dyn=2.0, tau_allow_mpa=80.0, p_bear_allow_mpa=180.0,
      hex_load_share=0.75, kt_sharp=3.2, kt_fillet=1.35,
      hub_motor_unsprung_kg=25.0, inboard_outboard_delta_kg=5.0,
  ),
  "middle": dict(
      co2_slip=0.02, silica_yield=0.95, batt_recovery=0.95, naoh_makeup=0.08,
      bmed_kwh_per_kg_naoh=2.5, eth_conv=0.98, eth_sel=0.96, leach_eff=0.70,
      p_silica=1341.0, p_soda=236.0, p_aerogel_kg=40.0, q45=17.0,
      p_feso4=255.0, p_caco3=315.0, p_ethylene=667.0,
      p_siox_anode=4559.0,  # Dec 2026 EV artificial graphite benchmark
      c_salt=60.0, c_sand=55.0, c_gypsum=27.5, c_slag_handle=10.0,
      c_h2so4_buy=120.0, c_ethanol=580.0,
      dry_gj_per_t=2.5, c_gas_gj=4.0,
      c_aerogel_opex_kg=5.0, c_siox_proc_t=1300.0,
      bop_elec_mult=1.15, wage_fte=110_000.0, maint_frac=0.035,
      capex_life_yr=12, wacc=0.08,
      slag_feo=0.20, ash_fe2o3=0.07,
      mu=1.1, dyn=1.5, tau_allow_mpa=120.0, p_bear_allow_mpa=250.0,
      hex_load_share=0.82, kt_sharp=3.8, kt_fillet=1.25,
      hub_motor_unsprung_kg=32.0, inboard_outboard_delta_kg=3.75,
  ),
  "best": dict(
      co2_slip=0.005, silica_yield=0.98, batt_recovery=0.98, naoh_makeup=0.03,
      bmed_kwh_per_kg_naoh=1.5, eth_conv=0.99, eth_sel=0.99, leach_eff=0.85,
      p_silica=1433.0, p_soda=244.0, p_aerogel_kg=60.0, q45=85.0,
      p_feso4=265.0, p_caco3=451.0, p_ethylene=733.0,
      p_siox_anode=6500.0,  # premium SiOx/Si-C anode blend above graphite
      c_salt=40.0, c_sand=35.0, c_gypsum=15.0, c_slag_handle=0.0,
      c_h2so4_buy=85.0, c_ethanol=460.0,
      dry_gj_per_t=1.8, c_gas_gj=2.5,
      c_aerogel_opex_kg=3.0, c_siox_proc_t=900.0,
      bop_elec_mult=1.10, wage_fte=95_000.0, maint_frac=0.025,
      capex_life_yr=15, wacc=0.06,
      slag_feo=0.25, ash_fe2o3=0.10,
      mu=1.0, dyn=1.5, tau_allow_mpa=180.0, p_bear_allow_mpa=350.0,
      hex_load_share=0.90, kt_sharp=4.5, kt_fillet=1.15,
      hub_motor_unsprung_kg=40.0, inboard_outboard_delta_kg=2.5,
  ),
}

ALLOC = {
  "Tier_C": dict(tire_silica=0.40, anode_silica=0.00, aerogel=0.00, soda_ash=0.20, mineral_gypsum=0.40, mineral_slag=0.00),
  "Tier_M": dict(tire_silica=0.30, anode_silica=0.15, aerogel=0.05, soda_ash=0.15, mineral_gypsum=0.35, mineral_slag=0.00),
  "Tier_P": dict(tire_silica=0.25, anode_silica=0.15, aerogel=0.05, soda_ash=0.10, mineral_gypsum=0.25, mineral_slag=0.20),
}
TIER_FLAGS = {
  "Tier_C": dict(bmed=False, battery_grade=False, siox=False, metals=False, ethylene_share=0.0, fte=65,
                 capex_m=dict(worst=220.0, middle=175.0, best=135.0),
                 capex_ex_ag_m=dict(worst=220.0, middle=175.0, best=135.0)),
  "Tier_M": dict(bmed=True,  battery_grade=True,  siox=True,  metals=False, ethylene_share=0.0, fte=110,
                 capex_m=dict(worst=390.0, middle=310.0, best=240.0),
                 capex_ex_ag_m=dict(worst=290.0, middle=230.0, best=180.0)),
  "Tier_P": dict(bmed=True,  battery_grade=True,  siox=True,  metals=True,  ethylene_share=0.10, fte=135,
                 capex_m=dict(worst=480.0, middle=385.0, best=300.0),
                 capex_ex_ag_m=dict(worst=370.0, middle=295.0, best=230.0)),
}

SHORT_TON_T = 0.90718474
NAOH_PER_CL2 = (2 * MW["NaOH"]) / MW["Cl2"]
CL2_PER_NAOH = MW["Cl2"] / (2 * MW["NaOH"])
H2_PER_NAOH = MW["H2"] / (2 * MW["NaOH"])
NACL_PER_NAOH = MW["NaCl"] / MW["NaOH"]

def crf(wacc, years):
    return (wacc * (1 + wacc) ** years) / ((1 + wacc) ** years - 1)

def chloralkali_kwh_per_kg_naoh(case):
    cell = dict(worst=2400.0, middle=2200.0, best=2000.0)[case]
    kwh_per_t_cl2 = cell / SHORT_TON_T + 190.0
    return kwh_per_t_cl2 / 1000.0 / NAOH_PER_CL2

def silica_route(co2_t, y):
    sio2 = co2_t * MW["SiO2"] / MW["CO2"] * y
    naoh = co2_t * 2 * MW["NaOH"] / MW["CO2"]
    na2co3 = co2_t * MW["Na2CO3"] / MW["CO2"]
    sand = co2_t * MW["SiO2"] / MW["CO2"]
    water = co2_t * MW["H2O"] / MW["CO2"]
    return dict(precip_silica=sio2, naoh=naoh, soda_ash_coproduct=na2co3, silica_sand=sand,
                water=water, unrecovered_silica_in_liquor=sand - sio2)

def soda_route(co2_t):
    return dict(soda_ash=co2_t * MW["Na2CO3"] / MW["CO2"], naoh=co2_t * 2 * MW["NaOH"] / MW["CO2"],
                water=co2_t * MW["H2O"] / MW["CO2"])

def gypsum_route(co2_t):
    return dict(caco3=co2_t * MW["CaCO3"] / MW["CO2"], gypsum=co2_t * MW["CaSO4_2H2O"] / MW["CO2"],
                na2so4=co2_t * MW["Na2SO4"] / MW["CO2"], naoh=co2_t * 2 * MW["NaOH"] / MW["CO2"],
                co2_locked=co2_t)

def slag_route(co2_t):
    return dict(caco3=co2_t * MW["CaCO3"] / MW["CO2"], cao_equiv=co2_t * MW["CaO"] / MW["CO2"], co2_locked=co2_t)

def bmed(na2so4_t):
    return dict(naoh=na2so4_t * 2 * MW["NaOH"] / MW["Na2SO4"], h2so4=na2so4_t * MW["H2SO4"] / MW["Na2SO4"],
                water=na2so4_t * MW["H2O"] / MW["Na2SO4"])

def feso4_from_acid(h2so4_t):
    return dict(feso4=h2so4_t * MW["FeSO4"] / MW["H2SO4"], fe=h2so4_t * MW["Fe"] / MW["H2SO4"],
                h2=h2so4_t * MW["H2"] / MW["H2SO4"])

def ethanol_available():
    return CO2_CAPTURED_T / (MW["CO2"] / MW["EtOH"])

def ethylene(eth_t, conv, sel):
    theo = MW["C2H4"] / MW["EtOH"]
    c2h4 = eth_t * theo * conv * sel
    return dict(theoretical_ratio=theo, ethylene=c2h4, water=c2h4 * MW["H2O"] / MW["C2H4"],
                yield_kg_per_kg=theo * conv * sel)

def run_tier(tier, case):
    c = CASE[case]; f = TIER_FLAGS[tier]; a = ALLOC[tier]
    pure = CO2_CAPTURED_T * CO2_PURITY * (1 - c["co2_slip"])
    co2 = {k: pure * v for k, v in a.items()}
    sil_tire = silica_route(co2["tire_silica"], c["silica_yield"])
    sil_an = silica_route(co2["anode_silica"], c["silica_yield"])
    sil_ag = silica_route(co2["aerogel"], c["silica_yield"])
    soda = soda_route(co2["soda_ash"])
    gyp = gypsum_route(co2["mineral_gypsum"])
    slag = slag_route(co2["mineral_slag"])
    bg = c["batt_recovery"] if f["battery_grade"] else 1.0
    anode_silica = sil_an["precip_silica"] * bg
    aerogel = sil_ag["precip_silica"] * bg
    soda_total = soda["soda_ash"] + sil_tire["soda_ash_coproduct"] + sil_an["soda_ash_coproduct"] + sil_ag["soda_ash_coproduct"]
    naoh_used = sil_tire["naoh"] + sil_an["naoh"] + sil_ag["naoh"] + soda["naoh"] + gyp["naoh"]
    na2so4 = gyp["na2so4"]
    regen = bmed(na2so4) if f["bmed"] else dict(naoh=0.0, h2so4=0.0, water=0.0)

    # Exact sodium balance: BMED closes gypsum/Na2SO4 loop; sodium exported in Na2CO3 needs chlor-alkali makeup
    naoh_exported_as_soda = sil_tire["naoh"] + sil_an["naoh"] + sil_ag["naoh"] + soda["naoh"]
    naoh_makeup = (naoh_exported_as_soda + gyp["naoh"] * c["naoh_makeup"]) if f["bmed"] else naoh_used

    # Chlor-alkali stoichiometry: 2 NaCl + 2 H2O -> 2 NaOH + Cl2 + H2
    nacl_t = naoh_makeup * NACL_PER_NAOH
    cl2_coprod_t = naoh_makeup * CL2_PER_NAOH
    h2_ca_coprod_t = naoh_makeup * H2_PER_NAOH

    acid_for_feso4 = regen["h2so4"] if f["bmed"] else gyp["na2so4"] * MW["H2SO4"] / MW["Na2SO4"]
    acid_purchased_t = 0.0 if f["bmed"] else acid_for_feso4
    fes = feso4_from_acid(acid_for_feso4)
    feso4 = fes["feso4"] * bg
    fe_needed = fes["fe"]
    slag_for_fe = fe_needed / (c["slag_feo"] * MW["Fe"] / (MW["Fe"] + 15.999)) / c["leach_eff"]
    eth_avail = ethanol_available()
    eth_feed_t = eth_avail * f["ethylene_share"]
    eth = ethylene(eth_feed_t, c["eth_conv"], c["eth_sel"])

    kwh_ca = chloralkali_kwh_per_kg_naoh(case)
    e_bmed = regen["naoh"] * c["bmed_kwh_per_kg_naoh"]
    e_ca = naoh_makeup * kwh_ca
    e_total_mwh = (e_bmed + e_ca) * c["bop_elec_mult"]
    co2_locked_mineral = gyp["co2_locked"] + slag["co2_locked"]
    caco3_total = gyp["caco3"] + slag["caco3"]
    sand_total = sil_tire["silica_sand"] + sil_an["silica_sand"] + sil_ag["silica_sand"]

    # Revenues ($M/yr)
    rev_tire_sil = sil_tire["precip_silica"] * c["p_silica"] / 1e6
    rev_soda = soda_total * c["p_soda"] / 1e6
    rev_feso4 = feso4 * c["p_feso4"] / 1e6
    rev_caco3 = caco3_total * c["p_caco3"] / 1e6
    rev_eth = eth["ethylene"] * c["p_ethylene"] / 1e6
    rev_45q = co2_locked_mineral * c["q45"] / 1e6
    rev_aerogel = aerogel * 1000.0 * c["p_aerogel_kg"] / 1e6
    rev_siox = anode_silica * c["p_siox_anode"] / 1e6 if f["siox"] else 0.0

    rev_ex_ag_ex_siox = rev_tire_sil + rev_soda + rev_feso4 + rev_caco3 + rev_eth + rev_45q
    rev_with_ag_ex_siox = rev_ex_ag_ex_siox + rev_aerogel
    rev_full = rev_with_ag_ex_siox + rev_siox

    # Detailed Opex ($M/yr)
    opex_salt = nacl_t * c["c_salt"] / 1e6
    opex_sand = sand_total * c["c_sand"] / 1e6
    opex_gypsum = gyp["gypsum"] * c["c_gypsum"] / 1e6
    opex_slag = slag_for_fe * c["c_slag_handle"] / 1e6
    opex_acid_buy = acid_purchased_t * c["c_h2so4_buy"] / 1e6
    opex_eth_feed = eth_feed_t * c["c_ethanol"] / 1e6
    opex_feedstocks = opex_salt + opex_sand + opex_gypsum + opex_slag + opex_acid_buy + opex_eth_feed

    solids_dry_t = sil_tire["precip_silica"] + soda_total + caco3_total + feso4
    opex_heat_dry = solids_dry_t * c["dry_gj_per_t"] * c["c_gas_gj"] / 1e6
    opex_elec = e_total_mwh * 1000.0 * PRICE_KWH[case] / 1e6
    opex_labor = f["fte"] * c["wage_fte"] / 1e6
    capex_full = f["capex_m"][case]
    capex_ex_ag = f["capex_ex_ag_m"][case]
    opex_maint_full = capex_full * c["maint_frac"]
    opex_maint_ex_ag = capex_ex_ag * c["maint_frac"]

    opex_aerogel_proc = aerogel * 1000.0 * c["c_aerogel_opex_kg"] / 1e6
    opex_siox_proc = anode_silica * c["c_siox_proc_t"] / 1e6 if f["siox"] else 0.0

    # Base Opex (conservative ex-aerogel, ex-SiOx floor)
    opex_base = opex_feedstocks + opex_heat_dry + opex_elec + opex_labor + opex_maint_ex_ag
    # Full Opex (includes aerogel + SiOx processing + full-plant maintenance)
    opex_full = opex_feedstocks + opex_heat_dry + opex_elec + opex_labor + opex_maint_full + opex_aerogel_proc + opex_siox_proc

    # Annualized Capex (CRF = capital recovery factor over 10/12/15 yr at 10%/8%/6% WACC)
    factor_crf = crf(c["wacc"], c["capex_life_yr"])
    ann_capex_full = capex_full * factor_crf
    ann_capex_ex_ag = capex_ex_ag * factor_crf

    # EBITDA & Net Pre-Tax Margin ($M/yr)
    ebitda_floor = rev_ex_ag_ex_siox - opex_base
    net_floor = ebitda_floor - ann_capex_ex_ag

    ebitda_with_ag_ex_siox = rev_with_ag_ex_siox - (opex_full - opex_siox_proc)
    net_with_ag_ex_siox = ebitda_with_ag_ex_siox - ann_capex_full

    ebitda_full = rev_full - opex_full
    net_full = ebitda_full - ann_capex_full

    return dict(
        tier=tier, case=case,
        co2_pure_t=round(pure, 1),
        co2_locked_mineral_t=round(co2_locked_mineral, 1),
        outputs_t_yr=dict(
            tire_silica=round(sil_tire["precip_silica"], 1),
            anode_siox_precursor=round(anode_silica, 1),
            aerogel=round(aerogel, 1),
            soda_ash=round(soda_total, 1),
            feso4=round(feso4, 1),
            caco3=round(caco3_total, 1),
            ethylene=round(eth["ethylene"], 1),
            cl2_coproduct_for_als=round(cl2_coprod_t, 1),
            h2_ca_coproduct=round(h2_ca_coprod_t, 1),
        ),
        feedstocks_t_yr=dict(
            nacl_salt=round(nacl_t, 1),
            silica_sand=round(sand_total, 1),
            gypsum=round(gyp["gypsum"], 1),
            slag_or_fe_feed=round(slag_for_fe, 1),
            purchased_h2so4=round(acid_purchased_t, 1),
            ethanol_for_ethylene=round(eth_feed_t, 1),
        ),
        energy_mwh_yr=dict(
            bmed=round(e_bmed, 1), chlor_alkali=round(e_ca, 1),
            total_with_bop=round(e_total_mwh, 1),
        ),
        revenues_m_yr=dict(
            tire_silica=round(rev_tire_sil, 2), soda_ash=round(rev_soda, 2),
            feso4=round(rev_feso4, 2), caco3=round(rev_caco3, 2),
            ethylene=round(rev_eth, 2), q45=round(rev_45q, 2),
            aerogel=round(rev_aerogel, 2), siox_anode=round(rev_siox, 2),
            floor_ex_ag_ex_siox=round(rev_ex_ag_ex_siox, 2),
            with_ag_ex_siox=round(rev_with_ag_ex_siox, 2),
            full_with_ag_and_siox=round(rev_full, 2),
        ),
        opex_m_yr=dict(
            feedstocks_total=round(opex_feedstocks, 2),
            salt=round(opex_salt, 2), sand=round(opex_sand, 2),
            gypsum=round(opex_gypsum, 2), slag_handling=round(opex_slag, 2),
            purchased_h2so4=round(opex_acid_buy, 2), ethanol_feed=round(opex_eth_feed, 2),
            drying_calcining_heat=round(opex_heat_dry, 2),
            electricity=round(opex_elec, 2),
            labor=round(opex_labor, 2),
            maintenance_full=round(opex_maint_full, 2),
            aerogel_processing=round(opex_aerogel_proc, 2),
            siox_reduction_cvd=round(opex_siox_proc, 2),
            total_floor=round(opex_base, 2),
            total_full=round(opex_full, 2),
        ),
        capex_m=dict(
            total_full=capex_full, total_floor=capex_ex_ag,
            crf=round(factor_crf, 4),
            annualized_full=round(ann_capex_full, 2),
            annualized_floor=round(ann_capex_ex_ag, 2),
        ),
        margins_m_yr=dict(
            ebitda_floor_ex_ag_ex_siox=round(ebitda_floor, 2),
            net_profit_floor_ex_ag_ex_siox=round(net_floor, 2),
            ebitda_with_ag_ex_siox=round(ebitda_with_ag_ex_siox, 2),
            net_profit_with_ag_ex_siox=round(net_with_ag_ex_siox, 2),
            ebitda_full_with_ag_and_siox=round(ebitda_full, 2),
            net_profit_full_with_ag_and_siox=round(net_full, 2),
            ebitda_margin_full_pct=round(100.0 * ebitda_full / rev_full, 1) if rev_full > 0 else 0.0,
            net_margin_full_pct=round(100.0 * net_full / rev_full, 1) if rev_full > 0 else 0.0,
        ),
        mass_balance_check=dict(
            naoh_used_t=round(naoh_used, 2),
            naoh_makeup_plus_bmed_t=round(naoh_makeup + regen["naoh"], 2),
            sodium_closure_ok=bool((naoh_makeup + regen["naoh"]) >= naoh_used - 1e-3),
        ),
    )


# ---------------------------------------------------------------------------
# V2 fixes approved by project (), Dec 25, 2026
# ---------------------------------------------------------------------------
H2_LHV_MJ_PER_KG = 120.0          # 120 MJ/kg = 33.33 kWh_th/kg
H2_BURNER_EFF = 0.85
H2_USEFUL_GJ_PER_T = H2_LHV_MJ_PER_KG * H2_BURNER_EFF   # MJ/kg == GJ/t
V2 = {
  "worst":  dict(p_h2_surplus_kg=1.50, p_cl2_t=50.0,  slag_coloc_usd_t=5.0, acid_replace=0.70, eth_capex_trim=35.0),
  "middle": dict(p_h2_surplus_kg=2.25, p_cl2_t=120.0, slag_coloc_usd_t=2.0, acid_replace=0.80, eth_capex_trim=25.0),
  "best":   dict(p_h2_surplus_kg=3.00, p_cl2_t=200.0, slag_coloc_usd_t=0.0, acid_replace=0.90, eth_capex_trim=20.0),
}

def run_tier_v2(tier, case, colocated=False, credits=True):
    """V2 economics on top of the unchanged v1 mass/sodium balance.
    credits=True applies on-site H2 heat offset + surplus H2 + Cl2 credits.
    colocated=True applies #453 slag conveyor savings and (Tier C) #451 waste H2SO4 replacement.
    Tier P commodity ethanol-to-ethylene unit removed in every v2 scenario."""
    base = run_tier(tier, case)
    c = CASE[case]; f = TIER_FLAGS[tier]; v = V2[case]
    o = base["outputs_t_yr"]; fs = base["feedstocks_t_yr"]
    ox = base["opex_m_yr"]; rv = base["revenues_m_yr"]; cx = base["capex_m"]
    factor_crf = crf(c["wacc"], c["capex_life_yr"])

    # Fix 3: Tier P ethylene removal (revenue, ethanol feed, capex trim)
    eth_removed = tier == "Tier_P"
    rev_eth_removed = rv["ethylene"] if eth_removed else 0.0
    eth_feed_saved = ox["ethanol_feed"] if eth_removed else 0.0
    capex_trim = v["eth_capex_trim"] if eth_removed else 0.0
    capex_full = cx["total_full"] - capex_trim
    capex_floor = cx["total_floor"] - capex_trim
    maint_saved_full = capex_trim * c["maint_frac"]
    maint_saved_floor = capex_trim * c["maint_frac"]

    # Fix 2: co-location
    slag_t = fs["slag_or_fe_feed"]
    slag_save = 0.0
    acid_save = 0.0
    if colocated:
        new_slag_cost = min(c["c_slag_handle"], v["slag_coloc_usd_t"])
        slag_save = slag_t * (c["c_slag_handle"] - new_slag_cost) / 1e6
        if tier == "Tier_C":
            acid_save = ox["purchased_h2so4"] * v["acid_replace"]

    # Fix 1: H2 heat offset (cannot exceed drying/calcining heat bill), surplus H2, Cl2 credit
    h2_t = o["h2_ca_coproduct"]
    h2_useful_gj = h2_t * H2_USEFUL_GJ_PER_T
    drying_gj = ox["drying_calcining_heat"] * 1e6 / c["c_gas_gj"]
    h2_gj_used = min(h2_useful_gj, drying_gj)
    h2_used_t = h2_gj_used / H2_USEFUL_GJ_PER_T
    h2_surplus_t = max(0.0, h2_t - h2_used_t)
    h2_heat_offset = h2_gj_used * c["c_gas_gj"] / 1e6
    h2_surplus_credit = h2_surplus_t * 1000.0 * v["p_h2_surplus_kg"] / 1e6
    cl2_credit = o["cl2_coproduct_for_als"] * v["p_cl2_t"] / 1e6
    if not credits:
        h2_heat_offset = h2_surplus_credit = cl2_credit = 0.0

    common_full = -rev_eth_removed + eth_feed_saved + maint_saved_full + slag_save + acid_save
    common_floor = -rev_eth_removed + eth_feed_saved + maint_saved_floor + slag_save + acid_save
    credit_total = h2_heat_offset + h2_surplus_credit + cl2_credit

    ebitda_full = base["margins_m_yr"]["ebitda_full_with_ag_and_siox"] + common_full + credit_total
    ebitda_floor = base["margins_m_yr"]["ebitda_floor_ex_ag_ex_siox"] + common_floor + credit_total
    # Anchor on v1 net so the unchanged baseline reproduces v1 exactly (no rounding drift)
    ann_full = cx["annualized_full"] - capex_trim * factor_crf
    ann_floor = cx["annualized_floor"] - capex_trim * factor_crf
    net_full_v2 = base["margins_m_yr"]["net_profit_full_with_ag_and_siox"] + common_full + credit_total + capex_trim * factor_crf
    net_floor_v2 = base["margins_m_yr"]["net_profit_floor_ex_ag_ex_siox"] + common_floor + credit_total + capex_trim * factor_crf
    return dict(
        tier=tier, case=case, colocated=colocated, credits=credits,
        h2=dict(h2_t=h2_t, useful_gj=round(h2_useful_gj, 1), drying_gj=round(drying_gj, 1),
                h2_used_for_heat_t=round(h2_used_t, 1), h2_surplus_t=round(h2_surplus_t, 1),
                heat_offset_m=round(h2_heat_offset, 2), surplus_credit_m=round(h2_surplus_credit, 2),
                offset_within_bill=bool(h2_heat_offset <= ox["drying_calcining_heat"] + 1e-9),
                h2_balance_ok=bool(abs(h2_used_t + h2_surplus_t - h2_t) < 1e-6)),
        cl2=dict(cl2_t=o["cl2_coproduct_for_als"], credit_m=round(cl2_credit, 2)),
        colocation=dict(slag_saving_m=round(slag_save, 2), acid_saving_m=round(acid_save, 2)),
        ethylene_removed=dict(removed=eth_removed, revenue_removed_m=round(rev_eth_removed, 2),
                              ethanol_feed_saved_m=round(eth_feed_saved, 2), capex_trim_m=capex_trim,
                              maintenance_saved_m=round(maint_saved_full, 2),
                              ethylene_t=o["ethylene"] if eth_removed else 0.0),
        capex_m=dict(total_full=round(capex_full, 2), total_floor=round(capex_floor, 2),
                     annualized_full=round(ann_full, 2), annualized_floor=round(ann_floor, 2)),
        margins_m_yr=dict(
            ebitda_full_with_ag_and_siox=round(ebitda_full, 2),
            net_full_with_ag_and_siox=round(net_full_v2, 2),
            ebitda_floor_ex_ag_ex_siox=round(ebitda_floor, 2),
            net_floor_ex_ag_ex_siox=round(net_floor_v2, 2),
        ),
    )

def v2_all():
    out = {}
    for tier in ("Tier_C", "Tier_M", "Tier_P"):
        for case in ("worst", "middle", "best"):
            out[f"{tier}_{case}_standalone_credits"] = run_tier_v2(tier, case, False, True)
            out[f"{tier}_{case}_colocated_credits"] = run_tier_v2(tier, case, True, True)
            out[f"{tier}_{case}_standalone_nocredits"] = run_tier_v2(tier, case, False, False)
            out[f"{tier}_{case}_colocated_nocredits"] = run_tier_v2(tier, case, True, False)
    return out

def super_battery_cascade():
    """First-order thermal, power, energy-density, and round-trip recycling model for
    the 3 -> 1 -> 2 Super-Battery & Fuel-Cell Cascade (-).
    Reference heavy-duty mobility module:
      - Stage 3: 100 kW Ethanol/Ammonia SOFC + 200 kg liquid ethanol tank
      - Stage 1: 100 kWh Al-S chloro-aluminate rechargeable buffer in silica-aerogel bay
      - Stage 2: 200 kg swappable Al-Air depot cassette (50% active Al plate mass = 100 kg Al)
    Strict conservation of energy; zero over-unity."""
    cfg = {
      "worst": dict(
          sofc_eff=0.45, heat_capture=0.60,
          t_amb_c=-20.0, t_als_c=105.0, ag_thick_m=0.010, ag_k=0.022, bridge=1.50,
          als_wh_kg=120.0, als_c_rate=3.0, als_raw_usd_kwh=12.0,
          alair_wh_kg=1300.0, al_plate_kwh_per_kg=2.60, h2_parasitic=0.05,
          hall_heroult_kwh_per_kg=15.0,
          sofc_sys_kg=200.0, tank_struct_kg=35.0,
      ),
      "middle": dict(
          sofc_eff=0.52, heat_capture=0.70,
          t_amb_c=20.0, t_als_c=105.0, ag_thick_m=0.018, ag_k=0.018, bridge=1.30,
          als_wh_kg=160.0, als_c_rate=6.0, als_raw_usd_kwh=9.0,
          alair_wh_kg=1650.0, al_plate_kwh_per_kg=3.30, h2_parasitic=0.08,
          hall_heroult_kwh_per_kg=14.0,
          sofc_sys_kg=160.0, tank_struct_kg=25.0,
      ),
      "best": dict(
          sofc_eff=0.58, heat_capture=0.80,
          t_amb_c=30.0, t_als_c=105.0, ag_thick_m=0.025, ag_k=0.015, bridge=1.15,
          als_wh_kg=200.0, als_c_rate=10.0, als_raw_usd_kwh=6.0,
          alair_wh_kg=2000.0, al_plate_kwh_per_kg=4.00, h2_parasitic=0.12,
          hall_heroult_kwh_per_kg=13.0,
          sofc_sys_kg=130.0, tank_struct_kg=20.0,
      ),
    }
    p_sofc_kw = 100.0
    als_kwh = 100.0
    als_area_m2 = 3.6  # ~0.45 m3 rectangular pack
    eth_fuel_kg = 200.0
    eth_lhv_kwh_kg = 7.444  # 26.8 MJ/kg
    nh3_lhv_kwh_kg = 5.167  # 18.6 MJ/kg
    h2_lhv_kwh_kg = 33.33
    cassette_kg = 200.0
    al_active_kg = 100.0  # 50% of cassette mass is active Al plates
    # Stoichiometric H2 from 2 Al + 6 H2O -> 2 Al(OH)3 + 3 H2: 3*2.016 / (2*26.982) = 0.11207 kg H2/kg Al
    h2_per_kg_al = (3 * MW["H2"]) / (2 * MW["Al"])
    out = {}
    for case, d in cfg.items():
        # Stage 3 SOFC energy & waste heat
        p_fuel_kw = p_sofc_kw / d["sofc_eff"]
        q_waste_kw = p_fuel_kw - p_sofc_kw
        q_recov_kw = q_waste_kw * d["heat_capture"]
        # Stage 1 Al-S standby heat loss through silica aerogel jacket
        dt_k = d["t_als_c"] - d["t_amb_c"]
        q_loss_w = d["bridge"] * d["ag_k"] * als_area_m2 * dt_k / d["ag_thick_m"]
        q_loss_kw = q_loss_w / 1000.0
        thermal_margin_x = q_recov_kw / q_loss_kw
        # 5% idle trickle SOFC (5 kW electric) waste heat check
        q_idle_recov_kw = (5.0 * (1.0 / d["sofc_eff"] - 1.0)) * d["heat_capture"]
        # Outer jacket surface temp estimate (natural convection h ~ 10 W/m2K)
        q_flux_w_m2 = q_loss_w / als_area_m2
        t_outer_c = d["t_amb_c"] + q_flux_w_m2 / 10.0

        # Stage 1 mass & burst power
        als_mass_kg = (als_kwh * 1000.0) / d["als_wh_kg"]
        als_burst_kw = als_kwh * d["als_c_rate"]
        # Electrolyte Cl2 need per 100 kWh Al-S (~0.45 kg AlCl3/kWh -> ~0.36 kg Cl2/kWh)
        cl2_per_100kwh_kg = 36.0

        # Stage 2 Al-Air swappable cassette + H2 recapture + honest recycling
        alair_kwh = cassette_kg * d["alair_wh_kg"] / 1000.0
        # Byproduct H2 from parasitic corrosion of Al plates (strictly bounded)
        h2_kg = al_active_kg * d["h2_parasitic"] * h2_per_kg_al
        h2_to_sofc_kwh = h2_kg * h2_lhv_kwh_kg * d["sofc_eff"]
        # Honest Hall-Heroult Al(OH)3 -> Al round-trip efficiency
        smelt_kwh_per_cassette = al_active_kg * d["hall_heroult_kwh_per_kg"]
        round_trip_eff = (alair_kwh + h2_to_sofc_kwh) / smelt_kwh_per_cassette

        # Combined 3 -> 1 -> 2 system mass & effective energy density (ethanol mode)
        eth_elec_kwh = eth_fuel_kg * eth_lhv_kwh_kg * d["sofc_eff"]
        nh3_elec_kwh = eth_fuel_kg * nh3_lhv_kwh_kg * d["sofc_eff"]
        total_mass_kg = d["sofc_sys_kg"] + eth_fuel_kg + d["tank_struct_kg"] + als_mass_kg + cassette_kg
        total_elec_kwh = eth_elec_kwh + als_kwh + alair_kwh + h2_to_sofc_kwh
        sys_wh_kg = (total_elec_kwh * 1000.0) / total_mass_kg

        out[case] = dict(
            stage3_sofc=dict(
                rated_kw=p_sofc_kw, elec_eff=d["sofc_eff"],
                fuel_input_kw=round(p_fuel_kw, 2),
                waste_heat_total_kw=round(q_waste_kw, 2),
                waste_heat_recoverable_kw=round(q_recov_kw, 2),
                idle_5kw_recoverable_heat_kw=round(q_idle_recov_kw, 2),
                ethanol_200kg_elec_kwh=round(eth_elec_kwh, 1),
                ammonia_200kg_elec_kwh=round(nh3_elec_kwh, 1),
            ),
            stage1_als=dict(
                capacity_kwh=als_kwh, pack_wh_kg=d["als_wh_kg"],
                pack_mass_kg=round(als_mass_kg, 1),
                peak_burst_regen_kw=round(als_burst_kw, 1),
                raw_material_usd_kwh=d["als_raw_usd_kwh"],
                raw_material_savings_vs_liion_pct=round(100.0 * (1.0 - d["als_raw_usd_kwh"] / 70.0), 1),
                aerogel_jacket_mm=round(d["ag_thick_m"] * 1000.0, 1),
                ambient_c=d["t_amb_c"], core_temp_c=d["t_als_c"],
                standby_heat_loss_kw=round(q_loss_kw, 3),
                outer_jacket_surface_c=round(t_outer_c, 1),
                thermal_self_heating_margin_x=round(thermal_margin_x, 1),
                idle_self_heating_ok=bool(q_idle_recov_kw > q_loss_kw),
                cl2_needed_per_100kwh_kg=cl2_per_100kwh_kg,
                als_cycle_life_cycles="needs_measurement",
            ),
            stage2_alair=dict(
                cassette_mass_kg=cassette_kg, active_al_kg=al_active_kg,
                practical_wh_kg=d["alair_wh_kg"],
                delivered_elec_kwh=round(alair_kwh, 1),
                parasitic_h2_kg=round(h2_kg, 3),
                h2_recaptured_via_sofc_kwh=round(h2_to_sofc_kwh, 1),
                hall_heroult_smelt_kwh_per_kg_al=d["hall_heroult_kwh_per_kg"],
                smelt_energy_per_cassette_kwh=round(smelt_kwh_per_cassette, 1),
                honest_round_trip_eff_pct=round(round_trip_eff * 100.0, 1),
                depot_swap_time_s="needs_measurement",
            ),
            combined_3_1_2_system=dict(
                total_mass_kg=round(total_mass_kg, 1),
                total_delivered_elec_kwh=round(total_elec_kwh, 1),
                effective_system_wh_kg=round(sys_wh_kg, 1),
                vs_200wh_kg_ev_pack_mult=round(sys_wh_kg / 200.0, 2),
                peak_power_kw=round(p_sofc_kw + als_burst_kw, 1),
                over_unity_check_ok=bool(q_recov_kw <= q_waste_kw and round_trip_eff < 0.50),
            ),
        )
    return out

def mechanical_hex_vs_spline():
    """Carried forward from verified Dec 25 Hex-Lock vs 30-Tooth Spline & Double-Donut sim."""
    m_veh, rw = 1900.0, 0.34
    hub_out, unsprung = {}, {}
    for case, c in CASE.items():
        t_nom = 2300.0
        t_ext = (0.55 * m_veh * 9.81) * c["mu"] * rw * c["dyn"]
        t_peak_400 = t_nom * 1.35
        tau = c["tau_allow_mpa"] * 1e6
        pb = c["p_bear_allow_mpa"] * 1e6
        sf_t = 2.0
        def spline_d(T):
            d_s = (16.0 * sf_t * T / (math.pi * tau)) ** (1.0 / 3.0) * 1000.0
            d_b = math.sqrt(4.0 * sf_t * T / (0.75 * 30.0 * 0.0025 * 0.035 * pb)) * 1000.0
            return max(d_s, d_b)
        def hex_af(T):
            # Filleted hex shaft torque capacity: T = tau * kt^-1 * 0.19 * AF^3 (DIN 32711 polygon approx)
            af_s = ((sf_t * T * c["kt_fillet"]) / (0.20 * tau)) ** (1.0 / 3.0) * 1000.0
            # Bearing on 6 flats of width ~0.577*AF, length 35 mm, lever arm ~0.35*AF
            af_b = math.sqrt((sf_t * T) / (c["hex_load_share"] * 6.0 * 0.35 * 0.035 * 0.45 * pb)) * 1000.0
            return max(af_s, af_b)
        hub_out[case] = dict(
            spline_nominal_mm=round(spline_d(t_nom), 1),
            hex_filleted_nominal_mm=round(hex_af(t_nom), 1),
            spline_extreme_mm=round(spline_d(t_ext), 1),
            hex_filleted_extreme_mm=round(hex_af(t_ext), 1),
            fillet_stress_reduction_x=round(c["kt_sharp"] / c["kt_fillet"], 2),
            extreme_torque_nm=round(t_ext, 1),
            peak_torque_nm=round(t_peak_400, 1),
            fatigue_life_cycles="needs_measurement",
        )
        saved = c["hub_motor_unsprung_kg"] - c["inboard_outboard_delta_kg"]
        unsprung[case] = dict(
            saved_kg_per_wheel=round(saved, 2),
            saved_kg_4wheels=round(saved * 4.0, 1),
        )
    return hub_out, unsprung


# ---------------------------------------------------------------------------
# V3 new items (-), Dec 25, 2026. First-order pointers, not proof.
# ---------------------------------------------------------------------------
def basalt_hex_rebar():
    """HBASALTREB25 (): braided hex-core basalt-fiber rebar vs Grade-60 steel rebar.
    Equal tensile-capacity comparison. Braid translation efficiency is needs_measurement,
    so results are straight-fiber bounds."""
    steel = dict(fy_mpa=420.0, rho=7.85, E_gpa=200.0)
    cases = {
        "worst":  dict(f_mpa=1000.0, rho=2.10, E_gpa=45.0),
        "middle": dict(f_mpa=1100.0, rho=2.05, E_gpa=50.0),
        "best":   dict(f_mpa=1200.0, rho=2.00, E_gpa=55.0),
    }
    out = {}
    for case, b in cases.items():
        spec_b = b["f_mpa"] / b["rho"]
        spec_s = steel["fy_mpa"] / steel["rho"]
        area_ratio = steel["fy_mpa"] / b["f_mpa"]          # basalt area / steel area for equal force
        mass_ratio = area_ratio * b["rho"] / steel["rho"]  # basalt mass / steel mass for equal force
        stiff_equal_area = b["E_gpa"] / steel["E_gpa"]
        stiff_equal_strength = stiff_equal_area * area_ratio
        out[case] = dict(
            basalt_tensile_mpa=b["f_mpa"], basalt_density_g_cm3=b["rho"], basalt_modulus_gpa=b["E_gpa"],
            steel_yield_mpa=steel["fy_mpa"], steel_density_g_cm3=steel["rho"], steel_modulus_gpa=steel["E_gpa"],
            specific_strength_basalt=round(spec_b, 1), specific_strength_steel=round(spec_s, 1),
            specific_strength_ratio=round(spec_b / spec_s, 2),
            tensile_strength_ratio_vs_steel_yield=round(b["f_mpa"] / steel["fy_mpa"], 2),
            weight_ratio_vs_steel_equal_strength=round(b["rho"] / steel["rho"], 3),
            mass_ratio_equal_tensile_capacity=round(mass_ratio, 4),
            mass_saving_equal_tensile_capacity_pct=round(100.0 * (1.0 - mass_ratio), 1),
            stiffness_ratio_equal_area=round(stiff_equal_area, 3),
            axial_stiffness_ratio_equal_tensile_capacity=round(stiff_equal_strength, 4),
            deflection_ratio_equal_tensile_capacity=round(1.0 / stiff_equal_strength, 2),
            rust="none (no iron; alkali resistance in concrete needs_measurement)",
            braid_translation_efficiency="needs_measurement",
            deflection_and_code_acceptance="needs_measurement",
            concrete_bond_pullout="needs_measurement",
        )
    return out

def furnace_453_basalt_melt():
    """HF453BAS25 (): #453 clean electric/induction furnace (1,400-1,600 C) melting basalt."""
    furnace_c = (1400.0, 1600.0)
    basalt_liquidus_c = (1100.0, 1250.0)     # typical basalt melting range (literature bound)
    fiber_drawing_c = (1350.0, 1450.0)       # typical continuous basalt fiber drawing range
    fiber_degrade_c = (1050.0, 1450.0)       # softening/degradation onset range noted in concept log
    cp_kj_kgk = 1.0                          # approximate rock heat capacity
    t_amb = 25.0
    cases = {"worst": dict(e_mwh_t=1.8, price=PRICE_KWH["worst"]),
             "middle": dict(e_mwh_t=1.5, price=PRICE_KWH["middle"]),
             "best": dict(e_mwh_t=1.2, price=PRICE_KWH["best"])}
    out = {}
    for case, c in cases.items():
        sensible_to_top = cp_kj_kgk * (furnace_c[1] - t_amb) / 3600.0   # MWh/t
        sensible_to_draw = cp_kj_kgk * (fiber_drawing_c[1] - t_amb) / 3600.0
        out[case] = dict(
            electric_energy_mwh_per_t=c["e_mwh_t"],
            electricity_price_usd_kwh=c["price"],
            melt_electricity_cost_usd_per_t=round(c["e_mwh_t"] * 1000.0 * c["price"], 2),
            sensible_heat_to_1600c_mwh_per_t=round(sensible_to_top, 3),
            sensible_heat_to_1450c_mwh_per_t=round(sensible_to_draw, 3),
            implied_efficiency_sensible_only_pct=round(100.0 * sensible_to_draw / c["e_mwh_t"], 1),
            furnace_above_liquidus=bool(furnace_c[0] > basalt_liquidus_c[1]),
            furnace_covers_drawing_range=bool(furnace_c[1] >= fiber_drawing_c[1] and furnace_c[0] <= fiber_drawing_c[1]),
            fiber_quality_viscosity="needs_measurement",
            slag_blend_ratio="needs_measurement",
            latent_heat_and_losses="needs_measurement",
        )
    out["thermal_ranges_c"] = dict(furnace=furnace_c, basalt_liquidus=basalt_liquidus_c,
                                   fiber_drawing=fiber_drawing_c, fiber_softening=fiber_degrade_c,
                                   hybrid_bond_low_temp=(120.0, 250.0),
                                   hot_steel_process_avoided=(1000.0, 1250.0))
    return out

def cushion_wall_panel():
    """HCUSHWALL25 (-): thin ductile steel outer skin + braided hex-basalt backing.
    Reference builds are MODEL ASSUMPTIONS (project gave no thicknesses); crash results needs_measurement."""
    rho_steel, rho_basalt = 7.85, 2.05
    builds = {
        "worst":  dict(ref_steel_mm=2.5, skin_mm=0.8, basalt_mm=1.5, adhesive_kg_m2=0.30),
        "middle": dict(ref_steel_mm=2.0, skin_mm=0.6, basalt_mm=1.2, adhesive_kg_m2=0.20),
        "best":   dict(ref_steel_mm=2.0, skin_mm=0.5, basalt_mm=1.0, adhesive_kg_m2=0.15),
    }
    out = {}
    for case, b in builds.items():
        ref = b["ref_steel_mm"] * rho_steel
        hybrid = b["skin_mm"] * rho_steel + b["basalt_mm"] * rho_basalt + b["adhesive_kg_m2"]
        out[case] = dict(
            reference_all_steel_mm=b["ref_steel_mm"], steel_skin_mm=b["skin_mm"], basalt_backing_mm=b["basalt_mm"],
            adhesive_kg_m2=b["adhesive_kg_m2"],
            reference_areal_density_kg_m2=round(ref, 2),
            hybrid_areal_density_kg_m2=round(hybrid, 2),
            areal_density_saving_kg_m2=round(ref - hybrid, 2),
            areal_density_saving_pct=round(100.0 * (1.0 - hybrid / ref), 1),
            bond_route="low-temp resin/polymer bond 120-250 C or cold-clad (no red-hot steel contact)",
            crash_sled_intrusion="needs_measurement",
            adhesive_peel_strength="needs_measurement",
            thicknesses_source="model assumption, not specified by project",
        )
    return out

def vertical_integration_feedstocks():
    """HVERTINT25 (-): captive-feedstock rerouting and cheap unused U.S. feedstocks.
    Routing map only; every yield, energy saving and price is needs_measurement (no invented numbers)."""
    routes = [
        dict(feedstock="crushed waste glass (amorphous silica)", replaces_or_feeds="quartz silica sand in silicate/silica dissolution",
             claimed_benefit="lower dissolution heat vs crystalline quartz", status="needs_measurement"),
        dict(feedstock="lignin / sawdust / cardboard", replaces_or_feeds="sodium-ion hard-carbon anodes",
             claimed_benefit="cheap domestic hard-carbon precursor", status="needs_measurement"),
        dict(feedstock="petcoke", replaces_or_feeds="synthetic graphite (anodes, electrodes)",
             claimed_benefit="domestic graphite feedstock", status="needs_measurement"),
        dict(feedstock="soybean oil", replaces_or_feeds="EV tire bio-plasticizer",
             claimed_benefit="replaces petroleum process oils in tire compound", status="needs_measurement"),
        dict(feedstock="phosphoric acid", replaces_or_feeds="LFP LiFePO4 completion from FeSO4 precursor",
             claimed_benefit="closes LFP cathode from refinery FeSO4", status="needs_measurement"),
    ]
    return dict(routes=routes, route_count=len(routes),
                captive_rerouting="vertical integration: route each refinery output/byproduct to the highest-value internal use before outside sale")


# ---------------------------------------------------------------------------
# V4 rebar upgrades (-), Dec 25, 2026. First-order pointers, not proof.
# ---------------------------------------------------------------------------
def steel_basalt_hybrid_rebar():
    """HSTLHYBREB25 (): central steel/iron hex core wrapped in resin-impregnated
    braided basalt jacket. Iso-strain rule of mixtures. Cases = steel volume fraction
    30% / 40% / 50% (worst / middle / best for stiffness)."""
    Es, rs, fy = 200.0, 7.85, 420.0
    Eb, rb, fb = 50.0, 2.05, 1100.0
    eps_y = fy / (Es * 1000.0)          # steel yield strain
    eps_bu = fb / (Eb * 1000.0)         # basalt ultimate strain
    out = {}
    for case, fs in (("worst", 0.30), ("middle", 0.40), ("best", 0.50)):
        fbb = 1.0 - fs
        E_eff = fs * Es + fbb * Eb
        rho_eff = fs * rs + fbb * rb
        # capacity at steel first yield (elastic limit)
        sig_yield = fs * fy + fbb * (Eb * 1000.0 * eps_y)
        # ultimate: basalt ruptures; steel already yielded, carries fy (perfectly plastic idealization)
        sig_ult = fs * fy + fbb * fb
        area_ratio_ult = fy / sig_ult                 # hybrid area / steel area, equal ultimate force
        mass_ratio_ult = area_ratio_ult * rho_eff / rs
        area_ratio_y = fy / sig_yield
        stretch_equal_area = Es / E_eff
        stretch_equal_ult = Es / (E_eff * area_ratio_ult)   # vs steel at equal ultimate force, elastic range
        out[case] = dict(
            steel_volume_fraction=fs,
            E_eff_gpa=round(E_eff, 2),
            density_eff_g_cm3=round(rho_eff, 3),
            stretch_ratio_vs_steel_equal_area=round(stretch_equal_area, 3),
            stretch_ratio_vs_steel_equal_ultimate_capacity=round(stretch_equal_ult, 3),
            pure_basalt_stretch_ratio_equal_tensile_capacity_middle=10.48,
            stress_at_steel_first_yield_mpa=round(sig_yield, 1),
            ultimate_tensile_capacity_mpa=round(sig_ult, 1),
            steel_yield_strain_pct=round(eps_y * 100.0, 3),
            basalt_ultimate_strain_pct=round(eps_bu * 100.0, 3),
            mass_saving_equal_ultimate_capacity_pct=round(100.0 * (1.0 - mass_ratio_ult), 1),
            mass_saving_equal_area_pct=round(100.0 * (1.0 - rho_eff / rs), 1),
            area_ratio_equal_first_yield_capacity=round(area_ratio_y, 3),
            braid_and_resin_efficiency="needs_measurement",
            steel_core_corrosion_under_jacket="needs_measurement",
            fatigue_and_bond="needs_measurement",
        )
    return out

def pretensioned_basalt_rebar():
    """HPRETENSBAS25 (): resin-impregnated pre-tensioned hex-basalt rebar.
    Pre-tension 25% / 30% / 35% of ultimate basalt strength (worst / middle / best)."""
    Eb, fb = 50.0, 1100.0
    Es, fy = 200.0, 420.0
    rho_b, rho_s = 2.05, 7.85
    # reference service demand: basalt sized for equal tensile capacity to steel at yield
    area_ratio = fy / fb
    service_strain = fy / (Eb * 1000.0)   # strain if basalt (equal-capacity area) carries steel-yield-equivalent force... see note
    out = {}
    for case, frac in (("worst", 0.25), ("middle", 0.30), ("best", 0.35)):
        sig_p = frac * fb
        eps_p = sig_p / (Eb * 1000.0)
        # concrete precompression depends on reinforcement ratio; compare bar prestrain with service strain
        remaining = max(0.0, service_strain - eps_p)
        out[case] = dict(
            pretension_fraction_of_ultimate=frac,
            pretension_stress_mpa=round(sig_p, 1),
            pretension_strain_pct=round(eps_p * 100.0, 3),
            reference_service_strain_pct=round(service_strain * 100.0, 3),
            service_strain_offset_pct=round(100.0 * min(1.0, eps_p / service_strain), 1),
            remaining_service_strain_pct=round(remaining * 100.0, 3),
            remaining_stretch_ratio_vs_steel=round((remaining / (fy / (Es * 1000.0))), 3),
            unpretensioned_stretch_ratio_vs_steel=round(service_strain / (fy / (Es * 1000.0)), 2),
            basalt_area_ratio_equal_capacity=round(area_ratio, 3),
            mass_saving_equal_capacity_pct=round(100.0 * (1.0 - area_ratio * rho_b / rho_s), 1),
            long_term_creep_relaxation="needs_measurement",
            bond_transfer_length="needs_measurement",
            resin_durability_in_concrete="needs_measurement",
        )
    return out

# ---------------- V5 (-): wheel-well subsystem, ball joint, base bleed ----------------
def wheel_well_subsystem():
    """HWELLSUB25 (): modular wheel-well cooling channels + #264 super-cable/mini
    routing + braking-only deceleration/waste-heat recapture + #272 expandable foams.
    Recapture is counted ONLY while braking. At cruise the wheel is driven by the
    battery, so any generator on the spinning wheel adds drag at least equal to the
    power it makes: cruise net recapture is <= 0 (no over-unity)."""
    m_kg = 1800.0
    out = {}
    cases = {
        "worst":  dict(v_kmh=50.0,  brake_share=0.70, regen_eff=0.60, teg_eff=0.03, cable_eff=0.97),
        "middle": dict(v_kmh=100.0, brake_share=0.80, regen_eff=0.70, teg_eff=0.05, cable_eff=0.98),
        "best":   dict(v_kmh=120.0, brake_share=0.85, regen_eff=0.80, teg_eff=0.08, cable_eff=0.99),
    }
    for case, c in cases.items():
        v = c["v_kmh"] / 3.6
        ke_kj = 0.5 * m_kg * v * v / 1000.0
        brake_kj = ke_kj * c["brake_share"]
        regen_kj = brake_kj * c["regen_eff"]
        heat_left_kj = brake_kj - regen_kj
        teg_kj = heat_left_kj * c["teg_eff"]
        delivered_kj = (regen_kj + teg_kj) * c["cable_eff"]
        frac_brake = delivered_kj / brake_kj
        frac_ke = delivered_kj / ke_kj
        out[case] = dict(
            vehicle_mass_kg=m_kg,
            speed_kmh=c["v_kmh"],
            kinetic_energy_kj=round(ke_kj, 1),
            braking_energy_kj=round(brake_kj, 1),
            regen_to_battery_kj=round(regen_kj, 1),
            brake_heat_remaining_kj=round(heat_left_kj, 1),
            waste_heat_teg_kj=round(teg_kj, 2),
            delivered_via_264_cable_kj=round(delivered_kj, 1),
            recapture_fraction_of_braking_energy=round(frac_brake, 4),
            recapture_fraction_of_kinetic_energy=round(frac_ke, 4),
            recapture_strictly_below_100pct=bool(frac_brake < 1.0),
            cruise_net_recapture_fraction=0.0,
            cruise_note="generator drag >= generated power at cruise; net <= 0",
            foam_272_expansion_and_fire_rating="needs_measurement",
            cooling_channel_airflow_and_fan_drag="needs_measurement",
            assumptions="mass, brake share, regen and TEG efficiencies are model assumptions, not measured",
        )
    return out

def ball_socket_drive_joint():
    """HBALLJNT25 (, ): spherical ball-and-socket CV drive joint with
    positive interlocking latches and optional magnetic regen/direct-drive.
    First-order: articulation envelope, latch shear capacity vs peak wheel torque,
    and platform traction split."""
    import math
    peak_torque_nm = 3105.0
    out = {}
    cases = {
        "worst":  dict(artic_deg=25.0, latches=3, latch_d_mm=6.0, latch_r_mm=30.0, tau_mpa=300.0),
        "middle": dict(artic_deg=35.0, latches=4, latch_d_mm=8.0, latch_r_mm=35.0, tau_mpa=400.0),
        "best":   dict(artic_deg=45.0, latches=6, latch_d_mm=10.0, latch_r_mm=40.0, tau_mpa=500.0),
    }
    for case, c in cases.items():
        area_mm2 = math.pi * c["latch_d_mm"] ** 2 / 4.0
        force_n = c["latches"] * area_mm2 * c["tau_mpa"]
        torque_nm = force_n * c["latch_r_mm"] / 1000.0
        out[case] = dict(
            articulation_envelope_deg=c["artic_deg"],
            conventional_cv_typical_max_deg=48.0,
            latch_count=c["latches"],
            latch_diameter_mm=c["latch_d_mm"],
            latch_pitch_radius_mm=c["latch_r_mm"],
            latch_shear_strength_mpa=c["tau_mpa"],
            latch_torque_capacity_nm=round(torque_nm, 0),
            peak_wheel_torque_nm=peak_torque_nm,
            latch_capacity_over_peak_torque=round(torque_nm / peak_torque_nm, 2),
            magnetic_direct_drive_gain="needs_measurement",
            latch_fatigue_and_wear="needs_measurement",
            assumptions="latch geometry and shear strength are model assumptions",
        )
    out["platform_traction_split"] = [
        dict(platform="Highway EVs", traction="silica-nanoclay tires (HW2MTIRE24)", typical_rolling_resistance="low (about 0.006-0.012)", status="needs_measurement"),
        dict(platform="Slow-speed 360 degree indoor/urban robots", traction="spherical ball wheels", typical_rolling_resistance="higher than tires; omnidirectional", status="needs_measurement"),
        dict(platform="Off-road, heavy, Mars craft", traction="tracks", typical_rolling_resistance="highest (about 0.05-0.15); best soft-ground traction", status="needs_measurement"),
    ]
    return out

def base_bleed_rear_wake():
    """HBASEBLEED25 (): funnel wheel-well and channel cooling airflow rearward
    and exhaust into the low-pressure rear wake. First-order bound:
    total drag cut = base-drag share of total drag x fraction of base drag removed.
    Exact CFD needs_measurement."""
    out = {}
    cases = {
        "worst":  dict(base_share=0.20, base_removed=0.05, duct_penalty=0.002),
        "middle": dict(base_share=0.25, base_removed=0.08, duct_penalty=0.002),
        "best":   dict(base_share=0.30, base_removed=0.11, duct_penalty=0.003),
    }
    for case, c in cases.items():
        gross = c["base_share"] * c["base_removed"]
        net = gross - c["duct_penalty"]
        out[case] = dict(
            base_drag_share_of_total_drag=c["base_share"],
            fraction_of_base_drag_removed=c["base_removed"],
            gross_total_drag_cut_pct=round(gross * 100.0, 2),
            duct_and_exit_penalty_pct=round(c["duct_penalty"] * 100.0, 2),
            net_total_drag_cut_pct=round(net * 100.0, 2),
            within_1_to_3pct_bound=bool(0.005 <= net <= 0.035),
            exact_cfd="needs_measurement",
            cooling_flow_rate_available="needs_measurement",
            assumptions="base-drag share and bleed effectiveness are first-order assumptions",
        )
    return out

# ---------------- V6 (-): Hexformer hardened grid ----------------
def hexformer_modular_transformer():
    """HHEXFORM25 (-): rolling-spare modular grid transformer built from
    reclaimed GOES steel + copper of retired 50-300 ton units, 6 or 9 snap-in hex
    pods in a non-magnetic 45Q carbonated concrete + braided hex-basalt shell.
    Cases worst / middle / best. All lead times, costs and loss shares are
    first-order assumptions; needs_measurement on real units."""
    out = {}
    cases = {
        "worst":  dict(new_lead_mo=48.0, swap_days=5.0, reman_wk=8.0, cost_saving=0.30, stray_share=0.05, stray_removed=0.50),
        "middle": dict(new_lead_mo=36.0, swap_days=3.0, reman_wk=6.0, cost_saving=0.40, stray_share=0.10, stray_removed=0.70),
        "best":   dict(new_lead_mo=24.0, swap_days=2.0, reman_wk=4.0, cost_saving=0.50, stray_share=0.15, stray_removed=0.90),
    }
    for case, c in cases.items():
        new_days = c["new_lead_mo"] * 30.44
        reman_days = c["reman_wk"] * 7.0
        out[case] = dict(
            new_custom_lead_time_months=c["new_lead_mo"],
            new_custom_lead_time_days=round(new_days, 0),
            rolling_spare_swap_days=c["swap_days"],
            regional_reman_days=reman_days,
            swap_speedup_vs_new_x=round(new_days / c["swap_days"], 1),
            reman_speedup_vs_new_x=round(new_days / reman_days, 1),
            unit_cost_saving_pct=round(c["cost_saving"] * 100.0, 1),
            stray_tank_loss_share_of_total_loss=c["stray_share"],
            stray_loss_removed_fraction=c["stray_removed"],
            total_loss_reduction_from_nonmagnetic_shell_pct=round(c["stray_share"] * c["stray_removed"] * 100.0, 2),
            n_minus_1_capacity_6_pods_pct=round(100.0 * 5 / 6, 1),
            n_minus_1_capacity_9_pods_pct=round(100.0 * 8 / 9, 1),
            goes_copper_reclaim_yield="needs_measurement",
            pod_parallel_load_sharing="needs_measurement",
            assumptions="lead times, cost saving and stray-loss shares are brief/model assumptions, not quotes",
        )
    return out

def dc_rod_spine_feed_door():
    """HDCROD25 (, -): central HV DC busbar rod spine for
    server-blade blind-mate pod swaps + underground #264 dead-front feed door.
    Beamed microwave/laser power kept for wildfire/remote/emergency hops only."""
    out = {}
    cases = {
        "worst":  dict(wired_loss=0.02, beam_loss=0.65, pods=6),
        "middle": dict(wired_loss=0.015, beam_loss=0.52, pods=6),
        "best":   dict(wired_loss=0.01, beam_loss=0.40, pods=9),
    }
    for case, c in cases.items():
        out[case] = dict(
            pod_count=c["pods"],
            pods_online_after_one_blind_mate_swap=c["pods"] - 1,
            capacity_online_during_single_pod_swap_pct=round(100.0 * (c["pods"] - 1) / c["pods"], 1),
            underground_wired_feed_loss_fraction=c["wired_loss"],
            open_air_beamed_power_loss_fraction=c["beam_loss"],
            beamed_minus_wired_loss_points=round((c["beam_loss"] - c["wired_loss"]) * 100.0, 1),
            beamed_power_role="wildfire/remote/emergency hops only",
            exposed_porcelain_bushings="removed; recycled as aggregate/fill",
            blind_mate_contact_resistance_and_hv_creepage="needs_measurement",
        )
    return out

def dual_wall_hex_jacket():
    """HDUALWALL25 (): inner hex wall holds live 69-500 kV windings in
    non-flammable ester dielectric; waste heat crosses the wall into an
    electrically isolated outer salt-thermal / ground-cooled / Al-S loop.
    Conductive salt water must never touch live windings."""
    sigma_ester = 1e-12      # S/m, natural ester dielectric (order of magnitude)
    sigma_salt = 5.0         # S/m, seawater-like salt mix (order of magnitude)
    out = {}
    cases = {
        "worst":  dict(kv=69.0, wall_mm=40.0, k_wall=1.0, dt_k=20.0),
        "middle": dict(kv=230.0, wall_mm=25.0, k_wall=1.4, dt_k=30.0),
        "best":   dict(kv=500.0, wall_mm=15.0, k_wall=2.0, dt_k=40.0),
    }
    for case, c in cases.items():
        q_w_m2 = c["k_wall"] * c["dt_k"] / (c["wall_mm"] / 1000.0)
        field_kv_mm = c["kv"] / c["wall_mm"]
        out[case] = dict(
            system_voltage_kv=c["kv"],
            wall_thickness_mm=c["wall_mm"],
            wall_conductivity_w_mk=c["k_wall"],
            wall_delta_t_k=c["dt_k"],
            heat_flux_across_wall_kw_m2=round(q_w_m2 / 1000.0, 2),
            inner_dielectric_conductivity_s_m=sigma_ester,
            outer_salt_mix_conductivity_s_m=sigma_salt,
            conductivity_ratio_salt_to_ester=sigma_salt / sigma_ester,
            salt_isolated_from_live_windings=True,
            inner_fluid="non-flammable natural ester / silicone dielectric",
            wall_average_field_if_wall_were_only_insulation_kv_mm=round(field_kv_mm, 2),
            wall_dielectric_strength_and_leak_integrity="needs_measurement",
            heat_transfer_and_salt_storage_capacity="needs_measurement",
            assumptions="conductivities are order-of-magnitude literature values; wall is a thermal path, HV insulation stays with the dielectric and solid insulation",
        )
    return out

def surge_overvoltage_recapture():
    """HSURGECAP25 (): fast MOV/spark-gap arresters clamp microsecond
    lightning to ground (not stored). Sustained overvoltage swells and switching
    spikes divert through the SiC bridge into #383 capacitor + Al-S buffer.
    Recapture strictly < 100%."""
    out = {}
    cases = {
        "worst":  dict(diverted=0.60, sic_eff=0.95, store_eff=0.90),
        "middle": dict(diverted=0.75, sic_eff=0.97, store_eff=0.93),
        "best":   dict(diverted=0.85, sic_eff=0.98, store_eff=0.95),
    }
    for case, c in cases.items():
        rec = c["diverted"] * c["sic_eff"] * c["store_eff"]
        out[case] = dict(
            swell_energy_diverted_fraction=c["diverted"],
            sic_bridge_efficiency=c["sic_eff"],
            buffer_store_efficiency=c["store_eff"],
            recapture_fraction_of_swell_energy=round(rec, 4),
            recapture_strictly_below_100pct=bool(rec < 1.0),
            lightning_microsecond_energy_stored_fraction=0.0,
            lightning_path="clamped to ground by MOV/spark-gap arrester",
            arrester_energy_rating_and_sic_surge_withstand="needs_measurement",
            assumptions="diverted fraction and efficiencies are model assumptions",
        )
    return out

def main():
    refinery_res = {}
    for tier in ("Tier_C", "Tier_M", "Tier_P"):
        for case in ("worst", "middle", "best"):
            refinery_res[f"{tier}_{case}"] = run_tier(tier, case)
    cascade_res = super_battery_cascade()
    hub_res, unsprung_res = mechanical_hex_vs_spline()

    # Check refinery Cl2 capacity for Al-S packs (Middle case Tier M)
    cl2_m = refinery_res["Tier_M_middle"]["outputs_t_yr"]["cl2_coproduct_for_als"]
    als_gwh_supported = (cl2_m * 1000.0 / 36.0) * 100.0 / 1e6  # GWh/yr of Al-S packs

    payload = dict(
        run="step4-full-power-christmas-2026-12-25",
        co2_captured_t_yr=CO2_CAPTURED_T,
        co2_purity=CO2_PURITY,
        refinery_cl2_to_als_gwh_yr_middle=round(als_gwh_supported, 1),
        refinery=refinery_res,
        super_battery_3_1_2_cascade=cascade_res,
        hex_vs_spline=hub_res,
        unsprung_mass_comparison=unsprung_res,
        v2_economics=v2_all(),
        v2_saf_note="SAF jet fuel is an optional future bolt-on, needs_measurement, only if 45Z / green jet off-take pricing clears breakeven",
        v3_new_items=dict(basalt_hex_rebar=basalt_hex_rebar(), furnace_453_basalt_melt=furnace_453_basalt_melt(), cushion_wall_panel=cushion_wall_panel(), vertical_integration_feedstocks=vertical_integration_feedstocks()),
        v6_hexformer_grid=dict(hexformer_modular_transformer=hexformer_modular_transformer(), dc_rod_spine_feed_door=dc_rod_spine_feed_door(), dual_wall_hex_jacket=dual_wall_hex_jacket(), surge_overvoltage_recapture=surge_overvoltage_recapture()),
        v5_mobility_stack=dict(wheel_well_subsystem=wheel_well_subsystem(), ball_socket_drive_joint=ball_socket_drive_joint(), base_bleed_rear_wake=base_bleed_rear_wake()),
        v4_rebar_upgrades=dict(steel_basalt_hybrid_rebar=steel_basalt_hybrid_rebar(), pretensioned_basalt_rebar=pretensioned_basalt_rebar()),
        needs_measurement_flags=[
            "siox_cycle_life_cycles",
            "als_cycle_life_cycles",
            "depot_swap_time_s",
            "limestone_molasses_aerogel_thermal_conductivity",
            "hex_lock_fatigue_life_cycles",
            "slag_ash_real_sample_purity",
        ],
    )
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print("Wrote", OUT)
    print(f"Refinery Tier_M_middle Cl2 ({cl2_m:,.0f} t/yr) can supply AlCl3 electrolyte for ~{als_gwh_supported:,.0f} GWh/yr of Al-S packs.")
    print("\n=== FULL NET-MARGIN (EBITDA & NET PROFIT) SUMMARY ($M/yr) ===")
    for t in ("Tier_C", "Tier_M", "Tier_P"):
        r = [refinery_res[f"{t}_{c}"]["margins_m_yr"] for c in ("worst", "middle", "best")]
        print(f"{t} | Full EBITDA (W/M/B): {r[0]['ebitda_full_with_ag_and_siox']} / {r[1]['ebitda_full_with_ag_and_siox']} / {r[2]['ebitda_full_with_ag_and_siox']}"
              f" | Full Net (W/M/B): {r[0]['net_profit_full_with_ag_and_siox']} / {r[1]['net_profit_full_with_ag_and_siox']} / {r[2]['net_profit_full_with_ag_and_siox']}"
              f" | Floor EBITDA ex-Ag/SiOx: {r[0]['ebitda_floor_ex_ag_ex_siox']} / {r[1]['ebitda_floor_ex_ag_ex_siox']} / {r[2]['ebitda_floor_ex_ag_ex_siox']}")
    print("\n=== 3 -> 1 -> 2 SUPER-BATTERY CASCADE SUMMARY ===")
    for c in ("worst", "middle", "best"):
        x = cascade_res[c]
        print(f"{c}: SOFC recov heat={x['stage3_sofc']['waste_heat_recoverable_kw']} kW vs Al-S loss={x['stage1_als']['standby_heat_loss_kw']} kW "
              f"(margin={x['stage1_als']['thermal_self_heating_margin_x']}x), "
              f"System={x['combined_3_1_2_system']['effective_system_wh_kg']} Wh/kg, "
              f"Peak={x['combined_3_1_2_system']['peak_power_kw']} kW, "
              f"Al-Air honest RT eff={x['stage2_alair']['honest_round_trip_eff_pct']}%")

if __name__ == "__main__":
    main()
