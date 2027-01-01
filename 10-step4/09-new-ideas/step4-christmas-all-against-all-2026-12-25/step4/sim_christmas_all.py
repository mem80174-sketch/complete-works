#!/usr/bin/env python3
"""First-order mechanical, stoichiometry, energy and economics simulation for
the project Christmas Day All-Against-All Step 4 Combine (Dec 25, 2026).
Private. Sims are pointers, not proof. Strict mass/energy conservation; no over-unity.
All unmeasured quantities remain explicitly flagged needs_measurement."""
import os, json, math
os.umask(0o077)

RUN = "/workspace/legal/09-new-ideas/step4-christmas-all-against-all-2026-12-25"
OUT = os.path.join(RUN, "step4", "SIM-RESULTS.json")

# Molar masses (g/mol, IUPAC conventional)
MW = dict(CO2=44.009, SiO2=60.083, NaOH=39.997, Na2CO3=105.988, H2O=18.015,
          Na2SO4=142.04, H2SO4=98.072, CaSO4_2H2O=172.17, CaCO3=100.086,
          CaO=56.077, Fe=55.845, FeSO4=151.908, H2=2.016, EtOH=46.068,
          C2H4=28.053, NaCl=58.44, Cl2=70.90, Si=28.085, Mg=24.305, MgO=40.304)

CO2_CAPTURED_T = 100_000.0
CO2_PURITY = 0.99
PRICE_KWH = dict(worst=0.06, middle=0.035, best=0.015)

# Case assumptions + verified Dec 2026 U.S. bulk market prices
CASE = {
  "worst": dict(
      co2_slip=0.05, silica_yield=0.90, batt_recovery=0.90, naoh_makeup=0.15,
      bmed_kwh_per_kg_naoh=4.72, eth_conv=0.90, eth_sel=0.90, leach_eff=0.50,
      p_silica=1075.0, p_soda=222.0, p_aerogel_kg=20.0, q45=0.0,
      p_feso4=245.0, p_caco3=180.0, p_ethylene=600.0,
      slag_feo=0.15, ash_fe2o3=0.04,
      mu=1.3, dyn=2.0, tau_allow_mpa=80.0, p_bear_allow_mpa=180.0,
      hex_load_share=0.75, kt_sharp=3.2, kt_fillet=1.35,
      hub_motor_unsprung_kg=25.0, inboard_outboard_delta_kg=5.0,
  ),
  "middle": dict(
      co2_slip=0.02, silica_yield=0.95, batt_recovery=0.95, naoh_makeup=0.08,
      bmed_kwh_per_kg_naoh=2.5, eth_conv=0.98, eth_sel=0.96, leach_eff=0.70,
      p_silica=1341.0, p_soda=236.0, p_aerogel_kg=40.0, q45=17.0,
      p_feso4=255.0, p_caco3=315.0, p_ethylene=667.0,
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
  "Tier_C": dict(bmed=False, battery_grade=False, siox=False, metals=False, ethylene_share=0.0),
  "Tier_M": dict(bmed=True,  battery_grade=True,  siox=True,  metals=False, ethylene_share=0.0),
  "Tier_P": dict(bmed=True,  battery_grade=True,  siox=True,  metals=True,  ethylene_share=0.10),
}

SHORT_TON_T = 0.90718474
NAOH_PER_CL2 = (2 * MW["NaOH"]) / MW["Cl2"]
MG_PER_SIO2 = 2 * MW["Mg"] / MW["SiO2"]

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
    # Exact sodium balance: BMED closes only the gypsum/Na2SO4 loop; sodium exported in Na2CO3 requires chlor-alkali makeup
    naoh_exported_as_soda = sil_tire["naoh"] + sil_an["naoh"] + sil_ag["naoh"] + soda["naoh"]
    naoh_makeup = (naoh_exported_as_soda + gyp["naoh"] * c["naoh_makeup"]) if f["bmed"] else naoh_used
    acid_for_feso4 = regen["h2so4"] if f["bmed"] else gyp["na2so4"] * MW["H2SO4"] / MW["Na2SO4"]
    fes = feso4_from_acid(acid_for_feso4)
    feso4 = fes["feso4"] * bg
    fe_needed = fes["fe"]
    slag_for_fe = fe_needed / (c["slag_feo"] * MW["Fe"] / (MW["Fe"] + 15.999)) / c["leach_eff"]
    ash_feed = slag_for_fe if f["metals"] else 0.0
    ash_fe = ash_feed * c["ash_fe2o3"] * 2 * MW["Fe"] / (2 * MW["Fe"] + 47.997) * c["leach_eff"]
    eth_avail = ethanol_available()
    eth = ethylene(eth_avail * f["ethylene_share"], c["eth_conv"], c["eth_sel"])
    kwh_ca = chloralkali_kwh_per_kg_naoh(case)
    e_bmed = regen["naoh"] * c["bmed_kwh_per_kg_naoh"]
    e_ca = naoh_makeup * kwh_ca
    e_total = e_bmed + e_ca
    co2_locked_mineral = gyp["co2_locked"] + slag["co2_locked"]
    caco3_total = gyp["caco3"] + slag["caco3"]

    # Economics with verified Dec 2026 U.S. prices added (FeSO4, CaCO3, ethylene)
    rev_silica = sil_tire["precip_silica"] * c["p_silica"]
    rev_soda = soda_total * c["p_soda"]
    rev_aerogel = aerogel * 1000.0 * c["p_aerogel_kg"]
    rev_feso4 = feso4 * c["p_feso4"]
    rev_caco3 = caco3_total * c["p_caco3"]
    rev_ethylene = eth["ethylene"] * c["p_ethylene"]
    credit_45q = co2_locked_mineral * c["q45"]
    elec_cost = e_total * 1000.0 * PRICE_KWH[case]

    gross_dec24_basis = rev_silica + rev_soda + rev_aerogel + credit_45q
    added_dec25_priced = rev_feso4 + rev_caco3 + rev_ethylene
    gross_total = gross_dec24_basis + added_dec25_priced
    after_elec = gross_total - elec_cost
    gross_ex_aerogel = gross_total - rev_aerogel
    after_elec_ex_aerogel = after_elec - rev_aerogel

    return dict(
        tier=tier, case=case, co2_pure_used_t=pure, co2_allocation_t=co2,
        products_t=dict(
            precipitated_silica_tire=sil_tire["precip_silica"],
            precipitated_silica_anode_precursor=anode_silica,
            si_equivalent_upper_bound=anode_silica * MW["Si"] / MW["SiO2"] if f["siox"] else 0.0,
            silica_aerogel_as_silica=aerogel,
            soda_ash_total=soda_total,
            caco3_mineralized=caco3_total,
            feso4_anhydrous=feso4,
            bio_ethylene=eth["ethylene"],
            na2so4_byproduct=0.0 if f["bmed"] else na2so4,
        ),
        inputs_t=dict(
            silica_sand=sil_tire["silica_sand"] + sil_an["silica_sand"] + sil_ag["silica_sand"],
            gypsum_dihydrate=gyp["gypsum"],
            naoh_consumed_gross=naoh_used,
            naoh_makeup_or_purchased=naoh_makeup,
            nacl_for_chloralkali=naoh_makeup * MW["NaCl"] / MW["NaOH"],
            sulfuric_acid_purchased=0.0 if f["bmed"] else acid_for_feso4,
            slag_feed_scenario=slag_for_fe,
            ash_feed_scenario=ash_feed,
            mg_upper_bound_for_siox=anode_silica * MG_PER_SIO2 if f["siox"] else 0.0,
        ),
        bmed_t=regen,
        energy=dict(
            bmed_mwh_yr=e_bmed, chloralkali_mwh_yr=e_ca, total_counted_mwh_yr=e_total,
            chloralkali_kwh_per_kg_naoh=kwh_ca,
            excluded_needs_measurement=[
                "silicate_dissolution_heat", "silica_and_aerogel_drying_heat",
                "battery_grade_99_9_purification", "siox_magnesiothermic_reduction_and_mg_production",
                "ethanol_dehydration_heat_300_400C", "zld_evaporation_tier_p",
                "grinding_pumping_filtration", "labor_and_plant_capex", "feedstock_purchase_costs"
            ],
        ),
        co2_balance_t=dict(
            pure_co2_used=pure,
            locked_in_mineral_caco3=co2_locked_mineral,
            stored_in_soda_ash_products=pure - co2_locked_mineral,
        ),
        economics_usd_per_yr=dict(
            silica_tire=rev_silica, soda_ash=rev_soda, aerogel_powder_basis=rev_aerogel,
            feso4_dec26_price=rev_feso4, caco3_dec26_price=rev_caco3, bio_ethylene_dec26_price=rev_ethylene,
            credit_45q=credit_45q, electricity_cost=elec_cost,
            gross_dec24_basis=gross_dec24_basis,
            added_from_dec26_prices=added_dec25_priced,
            gross_priced_revenue_plus_45q=gross_total,
            partial_after_electricity=after_elec,
            gross_excluding_aerogel=gross_ex_aerogel,
            partial_after_electricity_excluding_aerogel=after_elec_ex_aerogel,
            anode_reference_benchmark_only="EV artificial graphite ~$4,559/t (Dec 2026); SiOx anode NOT added to gross revenue without measured reduction/coating cost",
            unmeasured_cost_flags=["feedstock_purchase_costs", "heat_and_drying", "99.9%_purification", "SiOx_reduction", "ZLD_evaporation", "labor", "capex"],
        ),
    )

# ---------------- Limestone + Molasses + Aerogel Construction-Insulation Option ----------------
def limestone_molasses_aerogel_option():
    """Honest first-order cost-dilution bounds for limestone + molasses + silica aerogel
    insulating plaster / fireproof concrete (, ). Thermal conductivity and
    binder ratio remain explicitly needs_measurement."""
    # Pure silica aerogel bulk density ~120 kg/m3; limestone/CaCO3 mortar matrix ~1600 kg/m3
    out = {}
    for case, vol_frac, ag_price, caco3_price, mol_wt_frac in [
        ("worst",  0.30, 60.0, 451.0, 0.08),
        ("middle", 0.20, 40.0, 315.0, 0.05),
        ("best",   0.10, 20.0, 180.0, 0.02),
    ]:
        ag_kg_m3 = 120.0 * vol_frac
        caco3_kg_m3 = 1600.0 * (1.0 - vol_frac) * 0.60  # 60% CaCO3 mineral filler in dry matrix
        mol_kg_m3 = ag_kg_m3 * mol_wt_frac
        pure_ag_cost_m3 = 120.0 * ag_price
        blend_mat_cost_m3 = ag_kg_m3 * ag_price + (caco3_kg_m3 / 1000.0) * caco3_price + (mol_kg_m3 / 1000.0) * 200.0
        out[case] = dict(
            aerogel_vol_fraction=vol_frac,
            aerogel_kg_per_m3=round(ag_kg_m3, 2),
            caco3_kg_per_m3=round(caco3_kg_m3, 1),
            molasses_kg_per_m3=round(mol_kg_m3, 2),
            pure_aerogel_material_usd_per_m3=round(pure_ag_cost_m3, 1),
            blend_material_usd_per_m3=round(blend_mat_cost_m3, 1),
            cost_reduction_vs_pure_aerogel_pct=round((1.0 - blend_mat_cost_m3 / pure_ag_cost_m3) * 100.0, 1),
            thermal_conductivity_W_per_mK="needs_measurement",
            optimal_molasses_binder_ratio="needs_measurement",
            compressive_strength_mpa="needs_measurement",
        )
    return out

# ---------------- Filleted Hex-Lock Polygon Drive vs 30-Tooth Spline + Double-Donut Unsprung Mass ----------------
LB = 0.45359237
G = 9.80665
SPLINE_LOAD_SHARE = 0.75

def tire_radius_m(width_mm, aspect, rim_in):
    return (rim_in * 25.4 + 2 * width_mm * aspect / 100.0) / 2000.0

VEHICLES = {
    "Cybercab_front_GAWR": dict(wheel_load_nominal_kg=910 / 2, wheel_load_extreme_kg=910.0, r=tire_radius_m(215, 60, 18)),
    "Cybercab_rear_GAWR":  dict(wheel_load_nominal_kg=850 / 2, wheel_load_extreme_kg=850.0, r=tire_radius_m(225, 60, 21)),
    "Cybercab_curb_3113lb": dict(wheel_load_nominal_kg=3113 * LB / 4, wheel_load_extreme_kg=3113 * LB * 0.5, r=tire_radius_m(225, 60, 21)),
    "EV_4500lb": dict(wheel_load_nominal_kg=4500 * LB / 4, wheel_load_extreme_kg=4500 * LB * 0.5, r=tire_radius_m(225, 60, 21)),
}

def spline30_stress(T_nm, pitch_d_mm, tau_allow_mpa):
    N = 30
    face_mm = max(30.0, 0.65 * pitch_d_mm)
    rp = pitch_d_mm / 2000.0
    Ft = T_nm / rp
    thick = math.pi * (pitch_d_mm / N) / 2.0 / 1000.0
    area = SPLINE_LOAD_SHARE * N * (face_mm / 1000.0) * thick
    tau_tooth = Ft / area / 1e6
    root_d = (pitch_d_mm - 1.25 * pitch_d_mm / N) / 1000.0
    tau_root = 16.0 * T_nm / (math.pi * root_d ** 3) / 1e6
    return dict(pitch_d_mm=pitch_d_mm, face_mm=face_mm, tau_tooth_mpa=tau_tooth, tau_root_mpa=tau_root,
                sf_tooth=tau_allow_mpa / tau_tooth, sf_root=tau_allow_mpa / tau_root,
                sf_min=min(tau_allow_mpa / tau_tooth, tau_allow_mpa / tau_root))

def min_spline30_for_sf(T_nm, tau_allow_mpa, target_sf=2.0):
    for d in range(30, 220):
        st = spline30_stress(T_nm, float(d), tau_allow_mpa)
        if st["sf_min"] >= target_sf:
            return st
    return None

def hex_polygon_stress(T_nm, across_flats_mm, c):
    """Filleted 6-sided Hex/Polygon hub (DIN 32711 style, corner fillet r_f = 0.12*S).
    1) Solid hex shaft Saint-Venant torsion (Roark Table 10.1): tau_shaft = T / (0.217 * S^3)
    2) Flank bearing pressure across 6 flats: engagement length L = max(30, 0.70*S),
       effective radial flank engagement e_eff = 0.070 * S (after 0.12*S corner fillet),
       mean torque radius r_m = 0.52 * S, load share eta = c['hex_load_share'].
    3) Female socket corner peak stress comparison: sharp corner Kt vs filleted DIN polygon Kt."""
    S_m = across_flats_mm / 1000.0
    L_m = max(0.030, 0.70 * S_m)
    tau_shaft = T_nm / (0.217 * S_m ** 3) / 1e6
    e_eff = 0.070 * S_m
    r_m = 0.52 * S_m
    F_flat = T_nm / (6.0 * c["hex_load_share"] * r_m)
    p_bear = F_flat / (L_m * e_eff) / 1e6
    sf_shaft = c["tau_allow_mpa"] / tau_shaft
    sf_bear = c["p_bear_allow_mpa"] / p_bear
    # Female socket nominal shear wall (outer dia ~ 1.65*S) with Kt sharp vs filleted
    tau_nom_socket = tau_shaft * 0.45
    tau_peak_sharp = tau_nom_socket * c["kt_sharp"]
    tau_peak_fillet = tau_nom_socket * c["kt_fillet"]
    sf_socket_fillet = c["tau_allow_mpa"] / tau_peak_fillet
    sf_socket_sharp = c["tau_allow_mpa"] / tau_peak_sharp
    return dict(
        across_flats_mm=across_flats_mm,
        circum_dia_mm=round(across_flats_mm * 2.0 / math.sqrt(3.0), 2),
        engagement_len_mm=round(L_m * 1000.0, 1),
        fillet_radius_mm=round(0.12 * across_flats_mm, 2),
        tau_shaft_mpa=round(tau_shaft, 2),
        p_bearing_mpa=round(p_bear, 2),
        sf_shaft=round(sf_shaft, 3),
        sf_bearing=round(sf_bear, 3),
        sf_socket_fillet=round(sf_socket_fillet, 3),
        sf_socket_sharp=round(sf_socket_sharp, 3),
        sf_min_filleted=round(min(sf_shaft, sf_bear, sf_socket_fillet), 3),
        kt_sharp=c["kt_sharp"],
        kt_fillet=c["kt_fillet"],
        kt_advantage_ratio=round(c["kt_sharp"] / c["kt_fillet"], 2),
    )

def min_hex_for_sf(T_nm, c, target_sf=2.0):
    for S in range(25, 220):
        st = hex_polygon_stress(T_nm, float(S), c)
        if st["sf_min_filleted"] >= target_sf:
            return st
    return None

def mechanical_compare():
    hub_out = {}
    for case, c in CASE.items():
        hub_out[case] = {}
        for vn, v in VEHICLES.items():
            hub_out[case][vn] = {}
            for ln in ("nominal", "extreme"):
                Nload = v[f"wheel_load_{ln}_kg"] * G
                T = c["mu"] * Nload * v["r"] * c["dyn"]
                sp = min_spline30_for_sf(T, c["tau_allow_mpa"], 2.0)
                hx = min_hex_for_sf(T, c, 2.0)
                hub_out[case][vn][ln] = dict(
                    wheel_load_n=round(Nload, 1),
                    design_torque_nm=round(T, 1),
                    spline30_min_pitch_d_mm=sp["pitch_d_mm"],
                    spline30_face_mm=round(sp["face_mm"], 1),
                    hex_min_across_flats_mm=hx["across_flats_mm"],
                    hex_circum_dia_mm=hx["circum_dia_mm"],
                    hex_engagement_mm=hx["engagement_len_mm"],
                    hex_fillet_r_mm=hx["fillet_radius_mm"],
                    hex_sf_shaft=hx["sf_shaft"],
                    hex_sf_bearing=hx["sf_bearing"],
                    hex_sf_socket_fillet=hx["sf_socket_fillet"],
                    hex_sf_socket_sharp_at_same_size=hx["sf_socket_sharp"],
                    kt_advantage_ratio=hx["kt_advantage_ratio"],
                )
        # Explicit reference torque bands requested (Cybercab nominal 2,300 & 3,300 Nm, extreme 10,453 Nm)
        hub_out[case]["reference_torques"] = {}
        for label, T_ref in [("nominal_2300Nm", 2300.0), ("nominal_3300Nm", 3300.0), ("extreme_10453Nm", 10453.0)]:
            sp = min_spline30_for_sf(T_ref, c["tau_allow_mpa"], 2.0)
            hx = min_hex_for_sf(T_ref, c, 2.0)
            hub_out[case]["reference_torques"][label] = dict(
                torque_nm=T_ref,
                spline30_min_pitch_d_mm=sp["pitch_d_mm"],
                hex_min_across_flats_mm=hx["across_flats_mm"],
                hex_circum_dia_mm=hx["circum_dia_mm"],
                hex_sf_shaft=hx["sf_shaft"],
                hex_sf_bearing=hx["sf_bearing"],
                hex_sf_socket_fillet=hx["sf_socket_fillet"],
                hex_sf_socket_sharp_at_same_size=hx["sf_socket_sharp"],
                kt_advantage_ratio=hx["kt_advantage_ratio"],
            )

    unsprung = {}
    for case, c in CASE.items():
        saved_wheel = c["hub_motor_unsprung_kg"] - c["inboard_outboard_delta_kg"]
        unsprung[case] = dict(
            in_wheel_hub_motor_unsprung_kg_per_wheel=c["hub_motor_unsprung_kg"],
            inboard_double_donut_unsprung_delta_kg_per_wheel=c["inboard_outboard_delta_kg"],
            unsprung_mass_saved_kg_per_wheel=round(saved_wheel, 2),
            unsprung_mass_saved_kg_4wheels=round(saved_wheel * 4.0, 1),
            inboard_pod_sprung_mass_note="Double-donut coaxial motor + planetary housing mounted sprung on chassis/subframe",
            fatigue_life_cycles="needs_measurement",
            planetary_gear_nvh_db="needs_measurement",
            quick_click_cycle_time_s="needs_measurement",
        )
    return hub_out, unsprung

def main():
    refinery_res = {}
    for tier in ("Tier_C", "Tier_M", "Tier_P"):
        for case in ("worst", "middle", "best"):
            refinery_res[f"{tier}_{case}"] = run_tier(tier, case)
    hub_res, unsprung_res = mechanical_compare()
    lma_res = limestone_molasses_aerogel_option()
    payload = dict(
        run="step4-christmas-all-against-all-2026-12-25",
        co2_captured_t_yr=CO2_CAPTURED_T,
        co2_purity=CO2_PURITY,
        verified_dec26_prices_usd_per_t=dict(
            FeSO4="245-265 (U.S. bulk)",
            CaCO3="180-451 (U.S. precipitated/grade range)",
            Ethylene="600-733 (U.S. Dec 2026 spot 27-33 c/lb)",
            Anode_benchmark_only="~4,559 (EV artificial graphite; SiOx unpriced)",
        ),
        refinery=refinery_res,
        limestone_molasses_aerogel=lma_res,
        hex_vs_spline=hub_res,
        unsprung_mass_comparison=unsprung_res,
        needs_measurement_flags=[
            "fatigue_life_cycles", "planetary_gear_nvh_db", "quick_click_cycle_time_s",
            "limestone_molasses_aerogel_thermal_conductivity", "limestone_molasses_binder_ratio",
            "siox_cycle_life_and_reduction_energy", "refinery_heat_drying_purification_capex_labor"
        ],
    )
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)
    print("Wrote", OUT)

if __name__ == "__main__":
    main()
