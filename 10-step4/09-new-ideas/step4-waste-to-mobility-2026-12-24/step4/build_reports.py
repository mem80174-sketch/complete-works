#!/usr/bin/env python3
"""Build Step 4 Waste-to-Mobility reports and PDF (Dec 24, 2026). Private."""
import os, json, subprocess, html
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/step4-waste-to-mobility-2026-12-24"
S = json.load(open(RUN + "/step4/SIM-RESULTS.json"))
C = json.load(open(RUN + "/step4/COMBINE-RESULTS.json"))
TESTS = open(RUN + "/step4/TEST-OUTPUT.txt").read
test_line = [l for l in TESTS.splitlines if l.startswith("Ran ")][0]
test_ok = "OK" in TESTS.splitlines[-1] or "\nOK" in TESTS

def t(x): return f"{x:,.0f}"
def m(x): return f"{x/1e6:,.1f}"

tiers = ["Tier C", "Tier M", "Tier P"]
cases = ["worst", "middle", "best"]

def row(tier, case):
    return S["results"][f"{tier}|{case}"]

L = []
A = L.append
A("# Step 4 Results - U.S. Waste-to-Mobility Closed-Loop System (Dec 24, 2026)")
A("")
A("- **Inventor:** the project (sole inventor; review is not a co-inventor). Private, unfiled. Nothing filed, sent, paid or published.")
A("- **Request:**  \"Step4 please\", on the combine requested for in  \"\" and  \"Not the mats list ofc\".")
A("- **Scope:** messages - (Dec 24, 2026, 10:56-). The plentiful-materials list itself is context only (); the materials selected from it are in scope.")
A("- **Method:** first-order stoichiometry and mass balance, published electricity bounds, labelled scenario assumptions. Sims are pointers, not proof. No over-unity.")
A(f"- **Unit tests:** {test_line}, {'ALL PASS' if test_ok else 'FAILURES'}.")
A(f"- **Combine:** {C['items_total']:,} items, {C['pairs_directed']:,} directed pairs, 0 skipped; {C['master_rows_mapped']} of {C['master_rows']} master rows mapped.")
A(f"- **Hub-fair scorer:** top10_concentration {C['top10_concentration']} (old scorer {C['top10_concentration_old']}); max hub {C['top_hubs'][0][0]} at {C['max_hub_share']*100:.2f}% of top-10 lists (none above 40%).")
A("")
A("## 1. Reference plant and assumptions")
A("")
A("- Reference: 100,000 t/yr captured ethanol-plant CO2 at ~99% purity, so 99,000 t/yr pure CO2 before handling slip.")
A("- Electricity price: worst $0.06/kWh, middle $0.035/kWh, best $0.015/kWh (curtailed surplus solar/wind, as briefed).")
A("- CO2 split across routes is a modelling scenario, NOT a project pick: " + "; ".join(f"{k}: " + ", ".join(f"{a} {b:.0%}" for a, b in v.items) for k, v in S["allocation_scenario"].items) + ".")
A("- Tier C: no BMED (buys sulfuric acid; sells or stores Na2SO4). Tier M and Tier P: BMED regenerates H2SO4 + NaOH from the gypsum-route Na2SO4, plus 99.9%+ battery-grade purification (recovery assumption 90/95/98%).")
A("- Chlor-alkali for NaOH from salt: EPA ENERGY STAR chlor-alkali guide, membrane cells 2,000-2,400 kWh per short ton Cl2 plus ~190 kWh/t auxiliaries, converted to per kg NaOH (1.128 kg NaOH per kg Cl2).")
A("- BMED: " + S["case_notes"]["bmed_kwh_per_kg_naoh"] + ".")
A("- 45Q: " + S["case_notes"]["q45"] + ".")
A("- Prices: " + S["case_notes"]["p_silica"] + ". " + S["case_notes"]["p_soda"] + ". " + S["case_notes"]["p_aerogel_kg"] + ".")
A("")
A("## 2. Chemistry correction found by the mass balance")
A("")
A("BMED regenerates NaOH only from Na2SO4. In this system Na2SO4 comes from the gypsum route (Na2CO3 + CaSO4 -> CaCO3 + Na2SO4). The silica route (SiO2 + 2NaOH -> Na2SiO3 + H2O, then Na2SiO3 + CO2 -> SiO2 + Na2CO3) and the soda-ash route (2NaOH + CO2 -> Na2CO3 + H2O) export their sodium as soda-ash product. That NaOH is not returned by BMED and must be replaced, here by on-site chlor-alkali from salt (co-products Cl2 and H2). Causticizing soda ash with lime would recover NaOH but consumes the soda-ash product. Consequence: with BMED, Tier M/P site electricity is higher than Tier C in this model, because BMED adds load while most NaOH still has to be made fresh. BMED's value is avoiding purchased sulfuric acid and closing the sulfate loop, not eliminating chlor-alkali.")
A("")
A("## 3. Worst / Middle / Best mass, energy and gross value (100,000 t/yr CO2 reference)")
A("")
A("All masses in metric tons per year. \"Partial contribution\" = priced revenue + 45Q - electricity only. It is NOT a margin: feedstock purchases, heat, drying, purification, labor and capex are not deducted, and FeSO4, CaCO3, bio-ethylene, SiOx and Na2SO4 are not priced (prices not verified).")
A("")
A("| Tier / case | Pure CO2 used | Tire silica | Anode silica precursor | Aerogel (as silica) | Soda ash total | CaCO3 mineralized | FeSO4 anhydrous | Bio-ethylene | NaOH makeup/purchase | Electricity MWh/yr | Gross priced + 45Q ($M/yr) | Partial after electricity ($M/yr) | Partial excl. aerogel ($M/yr) |")
A("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for tier in tiers:
    for case in cases:
        v = row(tier, case); p = v["products_t"]; e = v["economics_usd_per_yr"]
        A(f"| {tier} / {case} | {t(v['co2_pure_used_t'])} | {t(p['precipitated_silica_tire'])} | {t(p['precipitated_silica_anode_precursor'])} | {t(p['silica_aerogel_sheets_as_silica'])} | {t(p['soda_ash_total'])} | {t(p['caco3_mineralized'])} | {t(p['feso4_anhydrous'])} | {t(p['bio_ethylene'])} | {t(v['inputs_t']['naoh_makeup_or_purchased'])} | {t(v['energy']['total_electric_mwh'])} | {m(e['gross_priced_revenue_plus_45q'])} | {m(e['partial_contribution_after_electricity'])} | {m(e['partial_after_electricity_excluding_aerogel'])} |")
A("")
A("Electricity counted: chlor-alkali + BMED only. Excluded and needs_measurement: " + ", ".join(row("Tier M", "middle")["energy"]["excluded_needs_measurement"]) + ".")
A("")
A("### Regeneration loop and co-products")
A("")
A("| Tier / case | Na2SO4 to BMED | NaOH regenerated | H2SO4 regenerated | NaOH exported as soda ash | Salt for chlor-alkali | Cl2 co-product | H2 from iron dissolution |")
A("|---|---|---|---|---|---|---|---|")
for tier in tiers:
    for case in cases:
        v = row(tier, case); r = v["regen_t"]; i = v["inputs_t"]
        A(f"| {tier} / {case} | {t(r['na2so4_to_bmed'])} | {t(r['naoh_regenerated'])} | {t(r['h2so4_regenerated'])} | {t(r['naoh_exported_as_soda_ash_product'])} | {t(i['nacl_for_chloralkali'])} | {t(i['cl2_coproduct_chloralkali'])} | {t(v['products_t']['h2_from_iron_dissolution'])} |")
A("")
A("FeSO4 assumes all acid from the gypsum-route sulfate (regenerated in M/P, purchased in C) goes to Fe + H2SO4 -> FeSO4 + H2. Iron feed needed is about " + t(row('Tier M','middle')['inputs_t']['iron_feed_needed']) + " t/yr (Tier M middle). If the iron comes from slag at 15-25% FeO and 50-85% leach recovery (assumptions), slag throughput is " + t(row('Tier M','worst')['inputs_t']['slag_feed_scenario_for_iron']) + " / " + t(row('Tier M','middle')['inputs_t']['slag_feed_scenario_for_iron']) + " / " + t(row('Tier M','best')['inputs_t']['slag_feed_scenario_for_iron']) + " t/yr; scrap iron would need far less feed. Site assays needs_measurement.")
A("")
A("### CO2 fate")
A("")
A("| Tier / case | Locked in mineral CaCO3 (45Q mineralization candidate) | Stored as carbonate in soda ash (sold product, not permanent storage) |")
A("|---|---|---|")
for tier in tiers:
    for case in cases:
        b = row(tier, case)["co2_balance_t"]
        A(f"| {tier} / {case} | {t(b['locked_in_mineral_caco3'])} | {t(b['stored_as_carbonate_in_soda_ash_products'])} |")
A("")
A("Limestone is already CaCO3, so it does not lock additional CO2 unless it is first calcined, which releases CO2. Mineralization needs alkaline calcium/magnesium (gypsum + alkali, slag free lime, ash).")
A("")
A("### Pillar notes")
A("")
A("- **Pillar 1 batteries:** anode precursor is reported as precipitated silica. Full reduction to Si gives at most 0.467 kg Si per kg SiO2 (Si equivalent upper bound " + t(row('Tier M','middle')['products_t']['si_equivalent_upper_bound_if_fully_reduced']) + " t/yr, Tier M middle). Magnesiothermic reduction needs up to " + f"{s_mg:.3f}" % if False else "")
L[-1] = "- **Pillar 1 batteries:** anode precursor is reported as precipitated silica. Full reduction to Si gives at most 0.467 kg Si per kg SiO2 (Si equivalent upper bound " + t(row('Tier M','middle')['products_t']['si_equivalent_upper_bound_if_fully_reduced']) + " t/yr, Tier M middle); magnesiothermic route needs up to " + t(row('Tier M','middle')['inputs_t']['mg_for_siox_upper_bound']) + " t/yr Mg. SiOx composition, reduction energy, ethanol carbon-coating yield and anode cycle life are needs_measurement. Battery-grade soda ash and FeSO4 prices are not on record."
A("- **Pillar 2 tires:** bentonite nanoclay permeation cut 30-50% is the range in the private note; liner thickness or weight reduction is needs_measurement; no MPGe credit taken. Corn starch, sulfur, kaolin and leftover #451 ash loadings per tire are needs_measurement. Silica aerogel is brittle and crushes under tread load; the Roman-concrete idea maps to rigid precipitated-silica particles bonded in rubber, which is public tire practice; flexible polymer aerogel stays an inner liner/damping option.")
eth = S["results"]["Tier P|middle"]
A("- **Pillar 3 ethylene:** theoretical 0.609 kg ethylene per kg pure ethanol. Real yield used: worst 0.493, middle 0.573, best 0.597 kg/kg. Ethanol co-produced with 100,000 t fermentation CO2 is about " + t(eth["inputs_t"]["ethanol_coproduced_estimate"]) + " t/yr; Tier P diverts a scenario 10% (" + t(eth["inputs_t"]["ethanol_to_ethylene_feed"]) + " t/yr), an assumption.")
A("")
A("## 4. Tier comparison and bottlenecks")
A("")
A("- **Tier C (commercial):** tire silica, soda ash, FeSO4, carbonated blocks. Lowest complexity; buys acid and all NaOH; Na2SO4 is a byproduct. Bottleneck: soda-ash price is low (~$222-244/t), so tire silica carries most priced revenue.")
A("- **Tier M:** adds battery-grade purification, BMED, SiOx/ethanol-C anode precursor, aerogel, Quick-Click line. Bottlenecks: 99.9%+ purity capex (needs_measurement); BMED electricity sensitivity (1.5 to 4.72 kWh/kg NaOH); NaOH replacement for sodium exported as soda ash; large Cl2 co-product handling; aerogel revenue dominates gross value only if the $20-60/kg powder price applies to qualified battery sheets and the market absorbs ~5,000-6,500 t/yr (both needs_measurement).")
A("- **Tier P:** adds slag-route mineralization, ash/slag metals, bio-ethylene, zero-liquid-discharge. Bottlenecks: ZLD evaporation energy (needs_measurement), waste assays, ethylene heat demand, plus all Tier M bottlenecks.")
A("- Quick-Click hub fatigue and safety certification is a bottleneck for Tier M/P (section 5).")
A("")
A("## 5. Quick-Click splined hub structural torque and safety-factor check")
A("")
A("project has not specified spline geometry, material or lock design, so this checks reference envelopes and reports the demand. It is not a certification.")
A("")
A("- Loads: Cybercab certification label (reported Dec 24, 2026): GVWR 1,692 kg (3,730 lb), front GAWR 910 kg, rear GAWR 850 kg, front 215/60R18, rear 225/60R21. Curb 3,113 lb from the earlier Cybercab run. 4,500 lb EV as briefed.")
A(f"- Tire radii (unloaded): front {S['tire_radii_m']['front_215_60R18']:.4f} m, rear {S['tire_radii_m']['rear_225_60R21']:.4f} m.")
A("- Design torque = mu x wheel load x radius x dynamic factor. Worst mu 1.3, dynamic 2.0, allowable shear 80 MPa; middle 1.1 / 1.5 / 120 MPa; best 1.0 / 1.5 / 180 MPa. Nominal load = half the axle rating (or weight/4); extreme = full axle rating on one wheel (upper bound).")
A("- Reference splines (assumed): small 24 teeth, 40 mm pitch diameter, 30 mm face; large 30 teeth, 60 mm pitch diameter, 40 mm face; 75% tooth load share.")
A("")
A("| Case | Vehicle / axle | Load case | Wheel load kg | Design torque Nm | Solid shaft min dia mm | Small ref root SF | Large ref root SF | Large ref tooth SF | Min pitch dia for SF 1.5 / 2.0 mm | Detent axial demand, 10 deg helix kN |")
A("|---|---|---|---|---|---|---|---|---|---|---|")
for case in cases:
    for vn, r in S["hub"][case].items:
        for ln in ("nominal", "extreme"):
            x = r[ln]
            A(f"| {case} | {vn} | {ln} | {x['wheel_load_kg']:.0f} | {x['design_torque_nm']:.0f} | {x['solid_shaft_min_diameter_mm']:.1f} | {x['splines']['ref_small']['sf_root']:.2f} | {x['splines']['ref_large']['sf_root']:.2f} | {x['splines']['ref_large']['sf_tooth']:.2f} | {x['min_spline_for_sf']['sf_1.5']['pitch_d_mm']:.1f} / {x['min_spline_for_sf']['sf_2.0']['pitch_d_mm']:.1f} | {x['dual_detent']['helix_10deg']['axial_demand_kn']:.1f} |")
A("")
A("Reading:")
A("- The 40 mm reference spline fails root torsion in every case (SF below 1).")
A("- The 60 mm reference spline reaches root-torsion SF 1.0 at nominal load in the middle and best cases, but stays below SF 1.0 in every worst case and in every extreme-load case except the best case; it reaches SF 1.5 on root torsion only at nominal load in the middle and best cases.")
A("- For SF 2.0 on both tooth shear and root torsion, a 30-tooth spline needs about 52-64 mm pitch diameter in the best/middle nominal cases, and about 80-115 mm in the worst or extreme cases.")
A("- Dual detent: axial unseating demand exists only if the lock has a helix or taper. At an assumed 30 mm collar radius and 10 degree helix, demand is about 12-61 kN. If one detent fails, the remaining detent must carry the full demand; with SF 2 it needs twice the demand. Detent capacity, fatigue life, reverse-torque and pothole shock behavior, and click cycle time are needs_measurement.")
A("")
A("## 6. Step 4 two-way combinations (functional, physics-checked)")
A("")
A("The hub-fair tag scorer ranks by shared wording, so its top lists mix unrelated rows (for example ocean-wave and steam-riser rows). Combinations below are chosen by physical function; the hub-fair two-way score is shown for reference.")
A("")
fs = C["filed_family_scores"]
A("| # | Combination (master row / filing) | Hub-fair two-way | Physics reading |")
A("|---|---|---|---|")
A(f"| 1 | Battery-precursor refinery () + #453 tiered steel-plant stack/slag/dust refinery (filed 64/228,045) | {fs['INV453']['HW2MBATT24']} | #453 recovers iron from slag, baghouse dust and scrap; that iron feeds Fe + H2SO4 -> FeSO4 + H2 for the LFP precursor. Iron feed ~{t(row('Tier M','middle')['inputs_t']['iron_feed_needed'])} t/yr in Tier M middle. Slag iron grade and leach recovery needs_measurement. |")
A(f"| 2 | Mineral refinery (-) + #451 closed-loop coal-stack and sub-furnace refinery (filed 64/227,083) | {fs['INV451']['HW2MREF24']} | #451 makes on-site dilute waste sulfuric acid from captured SO2 and keeps ash non-glassy and sifted; that acid and ash feed the leach / pH-swing module, and leftover ash aluminosilicates feed tire sidewalls (). Acid quantity from #451 not on record; needs_measurement. |")
A(f"| 3 | Battery-precursor refinery () + #269 batteries, every type (filed PPA-17, 64/206,028) | {fs['INV269']['HW2MBATT24']} | Domestic SiOx/C, FeSO4 and Na2CO3 precursors feed the honeycomb pack and cell monitoring. Precursor purity and cell performance needs_measurement. |")
A(f"| 4 | Silica aerogel cell fire armor () + #272 foams of every kind, aerogel-like, fire suppression around packs (filed PPA-17, 64/206,028) | {fs['INV272']['HW2MBATT24']} | Same function: thermal barrier between cells. Aerogel sheet output ~{t(row('Tier M','middle')['products_t']['silica_aerogel_sheets_as_silica'])} t/yr in the Tier M middle scenario; fire performance needs_measurement. |")
A(f"| 5 | Waste-to-battery ( \"\") + #305 spider family garbage-feedstock loop (the; master row says nothing filed) + #319 new fuel / best fuel-power combos | {fs['INV305']['HW2MBATT24']} / {fs['INV319']['HW2MBATT24']} | Same waste-to-product pattern named. Kept as the link; no filed number for #305 on the master row. |")
A(f"| 6 | Quick-Click hub () + #352 Splitbay independent drive shaft per tire; + today's Cybercab cupped quick-release wheel-well fairings (HCCWHEEL24, -) | {fs['INV352']['HW2MHUB24']} / {fs['HCCWHEEL24']['HW2MHUB24']} | Per-tire drive shafts and quick-release wheel-well doors fit a click-in wheel module. Low tag score because wording differs; functional link. Hub sizing in section 5. |")
A(f"| 7 | Carbonated concrete () + #453 slag-to-cement via stack-CO2 mineralization (filed 64/228,045) + #406 faster concrete curing | {fs['INV453']['HW2MCONC24']} / {fs['INV406']['HW2MCONC24']} | Slag free lime mineralizes CO2 directly (CaO + CO2 -> CaCO3) without sulfate. |")
A("")
A("Internal pairs among today's knobs (hub-fair two-way): " + ", ".join(f"{k} {v}" for k, v in C["internal_pairs"].items) + ".")
A("")
A("")
A("## 7. Honest verdict")
A("")
A("- The chemistry closes on mass, but the closed loop is partial: BMED closes the gypsum/sulfate loop only. Sodium sold as soda ash must be replaced by chlor-alkali from salt.")
A("- Counted electricity for the reference plant is large (about 76,000-584,000 MWh/yr depending on tier and case) and excludes heat, drying, purification, reduction and ZLD.")
A("- Partial contribution after electricity is positive in every case, but it is not a margin. Aerogel dominates the Tier M/P gross figure on an unverified powder price.")
A("- 45Q is not automatic: worst case takes $0; current base rate for equipment placed in service after July 4, 2025 is $17/t before the prevailing-wage multiplier.")
A("- Quick-Click hub: feasible in principle, but the reference small spline is undersized; real geometry, fatigue and detent capacity are needs_measurement.")
A("- Next steps before any filing: prior-patent search and prior-art search (the \"real priors\"), then drawings, then claims. Nothing is filed without the OK.")
open(RUN + "/RESULTS.md", "w").write("\n".join(L) + "\n")
print("results written", len(L))
