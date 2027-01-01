#!/usr/bin/env python3
"""First-order stoichiometry, energy and economics sim for the project
U.S. Waste-to-Mobility Closed-Loop System (Dec 24, 2026, -).
Private. Sims are pointers, not proof. Strict mass conservation; no over-unity.
Every scenario split, yield and price not fixed by stoichiometry is a labelled
assumption; unmeasured integrated-prototype quantities stay needs_measurement."""
import os, json
os.umask(0o077)

RUN = "/workspace/legal/09-new-ideas/step4-waste-to-mobility-2026-12-24"
OUT = os.path.join(RUN, "step4", "SIM-RESULTS.json")

# Molar masses (g/mol, IUPAC conventional)
MW = dict(CO2=44.009, SiO2=60.083, NaOH=39.997, Na2CO3=105.988, H2O=18.015,
          Na2SO4=142.04, H2SO4=98.072, CaSO4_2H2O=172.17, CaCO3=100.086,
          CaO=56.077, Fe=55.845, FeSO4=151.908, H2=2.016, EtOH=46.068,
          C2H4=28.053, NaCl=58.44, Cl2=70.90, Si=28.085, Mg=24.305, MgO=40.304)

CO2_CAPTURED_T = 100_000.0     # t/yr captured stream
CO2_PURITY = 0.99             # ~99% pure ethanol fermentation CO2 (note wording)
PRICE_KWH = dict(worst=0.06, middle=0.035, best=0.015)

# Case assumptions (labelled; not measurements)
CASE = {
  "worst":  dict(co2_slip=0.05, silica_yield=0.90, batt_recovery=0.90, naoh_makeup=0.15,
                 bmed_kwh_per_kg_naoh=4.72, eth_conv=0.90, eth_sel=0.90, leach_eff=0.50,
                 p_silica=1075.0, p_soda=222.0, p_aerogel_kg=20.0, q45=0.0,
                 slag_feo=0.15, ash_fe2o3=0.04, mu=1.3, dyn=2.0, tau_allow_mpa=80.0),
  "middle": dict(co2_slip=0.02, silica_yield=0.95, batt_recovery=0.95, naoh_makeup=0.08,
                 bmed_kwh_per_kg_naoh=2.5, eth_conv=0.98, eth_sel=0.96, leach_eff=0.70,
                 p_silica=1341.0, p_soda=236.0, p_aerogel_kg=40.0, q45=17.0,
                 slag_feo=0.20, ash_fe2o3=0.07, mu=1.1, dyn=1.5, tau_allow_mpa=120.0),
  "best":   dict(co2_slip=0.005, silica_yield=0.98, batt_recovery=0.98, naoh_makeup=0.03,
                 bmed_kwh_per_kg_naoh=1.5, eth_conv=0.99, eth_sel=0.99, leach_eff=0.85,
                 p_silica=1433.0, p_soda=244.0, p_aerogel_kg=60.0, q45=85.0,
                 slag_feo=0.25, ash_fe2o3=0.10, mu=1.0, dyn=1.5, tau_allow_mpa=180.0),
}
CASE_NOTES = {
 "co2_slip": "ASSUMPTION: share of pure CO2 lost in handling/absorption (not measured)",
 "silica_yield": "ASSUMPTION: precipitated-silica recovery from dissolved silicate",
 "batt_recovery": "ASSUMPTION: recovery through 99.9%+ battery-grade purification (Tier M/P)",
 "naoh_makeup": "ASSUMPTION: NaOH lost per cycle, replaced by on-site chlor-alkali",
 "bmed_kwh_per_kg_naoh": "worst = 4.72 (two-compartment BMED optimum, Membranes 2025, 15(10), 312); middle = 2.5 (top of the 1.5-2.5 note bound); best = 1.5 (bottom of note bound, optimistic, needs_measurement at plant scale)",
 "eth_conv/eth_sel": "ethanol dehydration conversion x selectivity; published catalyst results span ~90-100% conversion and ~90-99% selectivity (MDPI Materials 2013, 6(1), 101 review)",
 "leach_eff": "ASSUMPTION: share of contained iron dissolved and recovered as FeSO4",
 "p_silica": "USD/t precipitated silica Q3 2026 regional: China 1,075 / USA 1,341 / Japan 1,433 (IMARC via promoteproject price trend)",
 "p_soda": "USD/t soda ash 22-25 Dec 2026: light 222, dense mid 236, dense band high 244 (Beroil pricing intelligence)",
 "p_aerogel_kg": "USD/kg silica aerogel powder wholesale 20-60 (supplier listing); battery-sheet price not on record",
 "q45": "USD/t CO2 45Q: worst 0 (utilization LCA not approved / not qualified); middle 17 (base applicable dollar amount for equipment placed in service after July 4, 2025, before inflation adjustment, IRS Form 8933 instructions 12/2025); best 85 (5x base with prevailing wage and apprenticeship). The 60-85 band in the brief reflects pre-July 2025 utilization rates",
 "slag_feo/ash_fe2o3": "ASSUMPTION ranges for iron content: steel slag FeO ~15-25%, fly ash Fe2O3 ~4-10%; site assay needs_measurement",
}

# Scenario CO2 allocation (modelling choice, NOT a project pick)
ALLOC = {
 "Tier C": dict(tire_silica=0.40, anode_silica=0.00, aerogel=0.00, soda_ash=0.20, mineral_gypsum=0.40, mineral_slag=0.00),
 "Tier M": dict(tire_silica=0.30, anode_silica=0.15, aerogel=0.05, soda_ash=0.15, mineral_gypsum=0.35, mineral_slag=0.00),
 "Tier P": dict(tire_silica=0.25, anode_silica=0.15, aerogel=0.05, soda_ash=0.10, mineral_gypsum=0.25, mineral_slag=0.20),
}
TIER_FLAGS = {
 "Tier C": dict(bmed=False, battery_grade=False, siox=False, ethylene_share=0.0, metals=False),
 "Tier M": dict(bmed=True, battery_grade=True, siox=True, ethylene_share=0.0, metals=False),
 "Tier P": dict(bmed=True, battery_grade=True, siox=True, ethylene_share=0.10, metals=True),
}
ETHANOL_TO_ETHYLENE_NOTE = "Tier P ethylene share 0.10 of co-produced ethanol is a scenario ASSUMPTION"

# chlor-alkali: EPA ENERGY STAR guide: membrane cells 2,000-2,400 kWh per short ton Cl2; auxiliaries ~190 kWh/t Cl2
SHORT_TON_T = 0.90718474
NAOH_PER_CL2 = 2 * MW["NaOH"] / MW["Cl2"]
def chloralkali_kwh_per_kg_naoh(case):
    cell = {"worst": 2400.0, "middle": 2200.0, "best": 2000.0}[case]
    kwh_per_t_cl2 = cell / SHORT_TON_T + 190.0
    return kwh_per_t_cl2 / 1000.0 / NAOH_PER_CL2

# SiO_x reduction: magnesiothermic SiO2 + 2 Mg -> Si + 2 MgO. Mg production energy needs_measurement;
# full reduction to Si is the upper bound on Mg demand (1.731 kg Mg per kg SiO2).
MG_PER_SIO2 = 2 * MW["Mg"] / MW["SiO2"]

def silica_route(co2_t, y):
    """SiO2 + 2NaOH -> Na2SiO3 + H2O; Na2SiO3 + CO2 -> SiO2(ppt) + Na2CO3. Returns tonnes."""
    sio2 = co2_t * MW["SiO2"] / MW["CO2"] * y
    naoh = co2_t * 2 * MW["NaOH"] / MW["CO2"]
    na2co3 = co2_t * MW["Na2CO3"] / MW["CO2"]
    sand = co2_t * MW["SiO2"] / MW["CO2"]
    water = co2_t * MW["H2O"] / MW["CO2"]
    unprecip = sand - sio2
    return dict(precip_silica=sio2, naoh=naoh, soda_ash_coproduct=na2co3, silica_sand=sand,
                water=water, unrecovered_silica_in_liquor=unprecip)

def soda_route(co2_t):
    return dict(soda_ash=co2_t * MW["Na2CO3"] / MW["CO2"], naoh=co2_t * 2 * MW["NaOH"] / MW["CO2"],
                water=co2_t * MW["H2O"] / MW["CO2"])

def gypsum_route(co2_t):
    """2NaOH + CO2 -> Na2CO3 + H2O; Na2CO3 + CaSO4.2H2O -> CaCO3 + Na2SO4 + 2H2O"""
    return dict(caco3=co2_t * MW["CaCO3"] / MW["CO2"], gypsum=co2_t * MW["CaSO4_2H2O"] / MW["CO2"],
                na2so4=co2_t * MW["Na2SO4"] / MW["CO2"], naoh=co2_t * 2 * MW["NaOH"] / MW["CO2"],
                co2_locked=co2_t)

def slag_route(co2_t):
    """CaO (free lime in slag) + CO2 -> CaCO3; no sulfate, no NaOH."""
    return dict(caco3=co2_t * MW["CaCO3"] / MW["CO2"], cao_equiv=co2_t * MW["CaO"] / MW["CO2"], co2_locked=co2_t)

def bmed(na2so4_t):
    """Na2SO4 + 2H2O -> 2NaOH + H2SO4"""
    return dict(naoh=na2so4_t * 2 * MW["NaOH"] / MW["Na2SO4"], h2so4=na2so4_t * MW["H2SO4"] / MW["Na2SO4"],
                water=na2so4_t * 2 * MW["H2O"] / MW["Na2SO4"])

def feso4_from_acid(h2so4_t):
    """Fe + H2SO4 -> FeSO4 + H2"""
    return dict(feso4=h2so4_t * MW["FeSO4"] / MW["H2SO4"], fe=h2so4_t * MW["Fe"] / MW["H2SO4"],
                h2=h2so4_t * MW["H2"] / MW["H2SO4"])

def ethanol_available():
    """C6H12O6 -> 2 C2H5OH + 2 CO2 : CO2/EtOH = 44.009/46.068"""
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
    aerogel = sil_ag["precip_silica"] * bg   # aerogel mass taken as silica mass; shrinkage/yield needs_measurement
    soda_total = soda["soda_ash"] + sil_tire["soda_ash_coproduct"] + sil_an["soda_ash_coproduct"] + sil_ag["soda_ash_coproduct"]
    naoh_used = sil_tire["naoh"] + sil_an["naoh"] + sil_ag["naoh"] + soda["naoh"] + gyp["naoh"]
    na2so4 = gyp["na2so4"]
    regen = bmed(na2so4) if f["bmed"] else dict(naoh=0.0, h2so4=0.0, water=0.0)
    # NaOH / sodium balance (corrected v2):
    # Silica and soda-ash routes export their sodium as Na2CO3 product (sold), so that NaOH is NOT
    # returned by BMED. Only the gypsum route's sodium ends up as Na2SO4, which BMED splits back to NaOH.
    # Makeup NaOH (on-site chlor-alkali) = sodium exported as soda ash + cycle losses on the regenerated part.
    naoh_exported_as_soda = sil_tire["naoh"] + sil_an["naoh"] + sil_ag["naoh"] + soda["naoh"]
    if f["bmed"]:
        naoh_makeup = naoh_exported_as_soda + gyp["naoh"] * c["naoh_makeup"]
    else:
        naoh_makeup = naoh_used
    naoh_purchased_or_made = naoh_makeup
    # acid: regenerated H2SO4 (M/P) or purchased (C) -> FeSO4
    acid_for_feso4 = regen["h2so4"] if f["bmed"] else gyp["na2so4"] * MW["H2SO4"] / MW["Na2SO4"]
    fes = feso4_from_acid(acid_for_feso4)
    feso4 = fes["feso4"] * bg
    # iron feed needed from #453 slag / scrap
    fe_needed = fes["fe"]
    slag_for_fe = fe_needed / (c["slag_feo"] * MW["Fe"] / (MW["Fe"] + 15.999)) / c["leach_eff"]
    # Tier P metals: ash throughput scenario = same mass as slag feed; iron only quantified
    ash_feed = slag_for_fe if f["metals"] else 0.0
    ash_fe = ash_feed * c["ash_fe2o3"] * 2 * MW["Fe"] / (2 * MW["Fe"] + 47.997) * c["leach_eff"]
    # ethylene
    eth_avail = ethanol_available()
    eth = ethylene(eth_avail * f["ethylene_share"], c["eth_conv"], c["eth_sel"])
    # electricity
    kwh_ca = chloralkali_kwh_per_kg_naoh(case)
    e_bmed = regen["naoh"] * 1000.0 * c["bmed_kwh_per_kg_naoh"] / 1000.0  # MWh
    e_ca = naoh_purchased_or_made * 1000.0 * kwh_ca / 1000.0             # MWh
    e_total = e_bmed + e_ca
    # SiOx: Mg demand upper bound (full reduction); Mg energy needs_measurement
    mg_upper = anode_silica * MG_PER_SIO2 if f["siox"] else 0.0
    si_equiv = anode_silica * MW["Si"] / MW["SiO2"] if f["siox"] else 0.0
    # CO2 balance
    co2_locked_mineral = gyp["co2_locked"] + slag["co2_locked"]
    co2_in_carbonate_products = pure - co2_locked_mineral   # ends up as carbonate in soda ash / silica co-product
    # economics (gross, partial)
    rev_silica = sil_tire["precip_silica"] * c["p_silica"]
    rev_soda = soda_total * c["p_soda"]
    rev_aerogel = aerogel * 1000.0 * c["p_aerogel_kg"]
    credit_45q = co2_locked_mineral * c["q45"]
    elec_cost = e_total * 1000.0 * PRICE_KWH[case]
    gross_priced = rev_silica + rev_soda + rev_aerogel + credit_45q
    partial = gross_priced - elec_cost
    return dict(
        tier=tier, case=case, co2_pure_used_t=pure, co2_allocation_t=co2,
        products_t=dict(
            precipitated_silica_tire=sil_tire["precip_silica"],
            precipitated_silica_anode_precursor=anode_silica,
            si_equivalent_upper_bound_if_fully_reduced=si_equiv,
            silica_aerogel_sheets_as_silica=aerogel,
            soda_ash_total=soda_total,
            caco3_mineralized=gyp["caco3"] + slag["caco3"],
            feso4_anhydrous=feso4,
            h2_from_iron_dissolution=fes["h2"],
            bio_ethylene=eth["ethylene"],
            na2so4_byproduct=0.0 if f["bmed"] else na2so4,
        ),
        inputs_t=dict(
            silica_sand=sil_tire["silica_sand"] + sil_an["silica_sand"] + sil_ag["silica_sand"],
            gypsum_dihydrate=gyp["gypsum"],
            naoh_consumed_gross=naoh_used,
            naoh_makeup_or_purchased=naoh_purchased_or_made,
            nacl_for_chloralkali=naoh_purchased_or_made * MW["NaCl"] / MW["NaOH"],
            cl2_coproduct_chloralkali=naoh_purchased_or_made * MW["Cl2"] / (2 * MW["NaOH"]),
            h2_coproduct_chloralkali=naoh_purchased_or_made * MW["H2"] / (2 * MW["NaOH"]),
            sulfuric_acid_purchased=0.0 if f["bmed"] else acid_for_feso4,
            iron_feed_needed=fe_needed,
            slag_feed_scenario_for_iron=slag_for_fe,
            ash_feed_scenario_tier_p=ash_feed,
            iron_from_ash_scenario=ash_fe,
            ethanol_to_ethylene_feed=eth_avail * f["ethylene_share"],
            ethanol_coproduced_estimate=eth_avail,
            mg_for_siox_upper_bound=mg_upper,
        ),
        regen_t=dict(na2so4_to_bmed=na2so4 if f["bmed"] else 0.0, naoh_regenerated=regen["naoh"], h2so4_regenerated=regen["h2so4"],
                     naoh_exported_as_soda_ash_product=naoh_exported_as_soda,
                     naoh_balance_note="BMED regenerates only the gypsum-route NaOH; sodium leaving as soda ash must be replaced (chlor-alkali from salt) unless soda ash is causticized with lime, which consumes the soda ash product"),
        energy=dict(bmed_mwh=e_bmed, chloralkali_mwh=e_ca, total_electric_mwh=e_total,
                    chloralkali_kwh_per_kg_naoh=kwh_ca, bmed_kwh_per_kg_naoh=c["bmed_kwh_per_kg_naoh"],
                    excluded_needs_measurement=["silicate dissolution heat", "silica/aerogel drying (thermal)", "99.9% purification",
                                                "SiOx reduction and Mg production", "ethanol dehydration heat", "ZLD evaporation (Tier P)",
                                                "grinding, pumping, filtration"]),
        co2_balance_t=dict(pure_co2_used=pure, locked_in_mineral_caco3=co2_locked_mineral,
                           stored_as_carbonate_in_soda_ash_products=co2_in_carbonate_products),
        economics_usd_per_yr=dict(silica_tire=rev_silica, soda_ash=rev_soda, aerogel_powder_basis=rev_aerogel,
                                 credit_45q=credit_45q, electricity_cost=elec_cost,
                                 gross_priced_revenue_plus_45q=gross_priced,
                                 partial_contribution_after_electricity=partial,
                                 gross_priced_excluding_aerogel=gross_priced - rev_aerogel,
                                 partial_after_electricity_excluding_aerogel=partial - rev_aerogel,
                                 not_priced=["FeSO4 (price not verified)", "CaCO3 blocks/filler (price not verified)",
                                             "bio-ethylene (price not verified)", "SiOx anode (price not on record)",
                                             "Na2SO4 byproduct in Tier C", "feedstock purchase costs", "heat", "labor", "capex"]),
    )

# ---------------- Quick-Click hub structural check ----------------
LB = 0.45359237
G = 9.80665
def tire_radius_m(width_mm, aspect, rim_in):
    return (rim_in * 25.4 + 2 * width_mm * aspect / 100.0) / 2000.0

VEHICLES = {
 # Cybercab certification label (TeslaNorth, Dec 24 2026): GVWR 1692 kg, front GAWR 910 kg, rear GAWR 850 kg,
 # front 215/60R18, rear 225/60R21. Drive axle not stated on the label.
 "Cybercab_front_GAWR": dict(wheel_load_nominal_kg=910 / 2, wheel_load_extreme_kg=910.0, r=tire_radius_m(215, 60, 18)),
 "Cybercab_rear_GAWR":  dict(wheel_load_nominal_kg=850 / 2, wheel_load_extreme_kg=850.0, r=tire_radius_m(225, 60, 21)),
 "Cybercab_curb_3113lb": dict(wheel_load_nominal_kg=3113 * LB / 4, wheel_load_extreme_kg=3113 * LB * 0.5, r=tire_radius_m(225, 60, 21)),
 # 4,500 lb EV: axle split and tire size not on record; assume 50% of weight on one axle extreme, larger rear radius
 "EV_4500lb": dict(wheel_load_nominal_kg=4500 * LB / 4, wheel_load_extreme_kg=4500 * LB * 0.5, r=tire_radius_m(225, 60, 21)),
}

# Reference spline envelope (ASSUMED geometry; project has not specified dimensions)
SPLINES = [dict(name="ref_small", N=24, pitch_d_mm=40.0, face_mm=30.0),
           dict(name="ref_large", N=30, pitch_d_mm=60.0, face_mm=40.0)]
LOAD_SHARE = 0.75   # ASSUMPTION: share of teeth carrying load

def hub_check():
    import math
    out = {}
    for case, c in CASE.items():
        out[case] = {}
        for vn, v in VEHICLES.items():
            res = {}
            for load_name in ("nominal", "extreme"):
                Nload = v[f"wheel_load_{load_name}_kg"] * G
                T = c["mu"] * Nload * v["r"] * c["dyn"]
                d_shaft = (16 * T / (math.pi * c["tau_allow_mpa"] * 1e6)) ** (1 / 3) * 1000
                spl = {}
                for s in SPLINES:
                    rp = s["pitch_d_mm"] / 2000
                    Ft = T / rp
                    thick = math.pi * (s["pitch_d_mm"] / s["N"]) / 2 / 1000
                    area = LOAD_SHARE * s["N"] * s["face_mm"] / 1000 * thick
                    tau = Ft / area / 1e6
                    # root torsion of shaft under spline, root dia ~ pitch - 1.25 module (approx)
                    root_d = (s["pitch_d_mm"] - 1.25 * s["pitch_d_mm"] / s["N"]) / 1000
                    tau_root = 16 * T / (math.pi * root_d ** 3) / 1e6
                    spl[s["name"]] = dict(tooth_shear_mpa=tau, root_torsion_mpa=tau_root,
                                          sf_tooth=c["tau_allow_mpa"] / tau, sf_root=c["tau_allow_mpa"] / tau_root)
                # dual detent: axial unseating demand only exists if the lock has a helix/taper; demand = (T/r_lock)*tan(helix)
                det = {}
                for helix in (5.0, 10.0, 15.0):
                    r_lock = 0.030  # ASSUMED collar radius 30 mm
                    Fax = T / r_lock * math.tan(math.radians(helix))
                    det[f"helix_{int(helix)}deg"] = dict(axial_demand_kn=Fax / 1000,
                        required_capacity_each_if_one_failed_sf2_kn=2 * Fax / 1000,
                        required_capacity_each_if_shared_sf2_kn=Fax / 1000)
                # minimum reference-proportion spline (30 teeth, face = 2/3 pitch dia) for target SF on tooth shear and root torsion
                sized = {}
                for sf_target in (1.5, 2.0):
                    d = 20.0
                    while d < 400:
                        N = 30; face = (2.0 / 3.0) * d
                        rp = d / 2000
                        Ft = T / rp
                        thick = math.pi * (d / N) / 2 / 1000
                        area = LOAD_SHARE * N * face / 1000 * thick
                        tau = Ft / area / 1e6
                        root_d = (d - 1.25 * d / N) / 1000
                        tau_root = 16 * T / (math.pi * root_d ** 3) / 1e6
                        if c["tau_allow_mpa"] / tau >= sf_target and c["tau_allow_mpa"] / tau_root >= sf_target:
                            break
                        d += 0.5
                    sized["sf_" + str(sf_target)] = dict(pitch_d_mm=d, face_mm=(2.0 / 3.0) * d, teeth=30)
                res[load_name] = dict(wheel_load_kg=v[f"wheel_load_{load_name}_kg"], design_torque_nm=T,
                                      solid_shaft_min_diameter_mm=d_shaft, splines=spl, dual_detent=det,
                                      min_spline_for_sf=sized)
            out[case][vn] = res
    return out

def main():
    res = dict(reference=dict(co2_captured_t=CO2_CAPTURED_T, purity=CO2_PURITY, price_kwh=PRICE_KWH),
               case_assumptions=CASE, case_notes=CASE_NOTES, allocation_scenario=ALLOC, tier_flags=TIER_FLAGS,
               ethylene_note=ETHANOL_TO_ETHYLENE_NOTE, results={}, hub=hub_check(),
               tire_radii_m=dict(front_215_60R18=tire_radius_m(215, 60, 18), rear_225_60R21=tire_radius_m(225, 60, 21)),
               liner=dict(permeation_reduction_range=[0.30, 0.50], note="bentonite nanoclay 30-50% permeation cut is the range stated in the private note; liner thickness/weight reduction is needs_measurement; no vehicle MPGe credit taken"),
               quick_click_cycle_time="needs_measurement", siox_cycle_life="needs_measurement")
    for tier in ALLOC:
        for case in CASE:
            res["results"][f"{tier}|{case}"] = run_tier(tier, case)
    json.dump(res, open(OUT, "w"), indent=2)
    for k, v in res["results"].items():
        p = v["products_t"]; e = v["energy"]; ec = v["economics_usd_per_yr"]
        print(k, "CO2used %.0f" % v["co2_pure_used_t"],
              " ".join(f"{a}={b:.0f}" for a, b in p.items()),
              "MWh=%.0f" % e["total_electric_mwh"], "gross$=%.3g" % ec["gross_priced_revenue_plus_45q"],
              "partial$=%.3g" % ec["partial_contribution_after_electricity"])
    for case in CASE:
        for vn, r in res["hub"][case].items():
            x = r["extreme"]; n = r["nominal"]
            print(case, vn, "Tnom=%.0f Text=%.0f dshaft_ext=%.1f" % (n["design_torque_nm"], x["design_torque_nm"], x["solid_shaft_min_diameter_mm"]),
                  " ".join(f"{s}:tooth={d['tooth_shear_mpa']:.0f}MPa sf={d['sf_tooth']:.2f} root={d['root_torsion_mpa']:.0f} sf={d['sf_root']:.2f}" for s, d in x["splines"].items()),
                  "det10=%.1fkN" % x["dual_detent"]["helix_10deg"]["axial_demand_kn"])
    print("radii", res["tire_radii_m"])

if __name__ == "__main__":
    main()
