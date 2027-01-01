#!/usr/bin/env python3
"""Build all Step 4 audit files, RESULTS.md, SAFE-SUMMARY.md, sealed pointers,
and results.html for Christmas Day All-Against-All Combine (Dec 25, 2026).
Strictly zero em/en dashes (U+2014 / U+2013). Syldrun kept out of commercial headlines."""
import os, json, html, re
os.umask(0o077)

RUN = "/workspace/legal/09-new-ideas/step4-christmas-all-against-all-2026-12-25"
with open(os.path.join(RUN, "step4", "SIM-RESULTS.json"), encoding="utf-8") as f:
    SIM = json.load(f)
with open(os.path.join(RUN, "step4", "COMBINE-RESULTS.json"), encoding="utf-8") as f:
    CMB = json.load(f)

def wfile(rel, text):
    text = text.replace("\u2014", " - ").replace("\u2013", "-")
    p = os.path.join(RUN, rel)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(p, 0o600)

L = []
A = L.append
A("# Christmas Day All-Against-All Step 4 Super-Combine Results (Dec 25, 2026)")
A("")
A("- **Inventor:** the project (100% sole inventor; review is not a co-inventor).")
A(f"- **Scope:** Full two-way all-against-all Step 4 combine across ALL {CMB['master_rows']} master rows, {CMB['words_entries']:,} verbatim words entries, and registered the knobs ({CMB['items_total']:,} total items; {CMB['pairs_directed']:,} directed pairs; 0 skipped).")
A("- **Privacy & Standing Rules:** Private run (umask 077, dirs 700, files 600). Strict mass/energy conservation; no invented numbers; Worst/Middle/Best cases; Syldrun kept strictly out of commercial headlines (internal pointer in sealed/ only per ). Sims are pointers, not proof.")
A("")
A("## 1. Filleted Hex-Lock Polygon Drive vs. 30-Tooth Spline (Mechanical Stress Check)")
A("")
A("Compares the filleted 6-sided Hex/Polygon drive (DIN 32711 style, corner fillet r_f = 0.12 * S) against the Dec 24 30-tooth involute spline for Safety Factor >= 2.0 across Cybercab nominal torques (2,300-3,300 Nm) and extreme single-wheel curb/pothole impact (10,453 Nm on a 4,500 lb EV).")
A("")
A("| Case (tau_allow / p_bear_allow) | Torque (Nm) | 30-Tooth Spline Min Pitch Dia (mm) | Filleted Hex Min Across-Flats S (mm) | Hex Circum-Dia (mm) | Hex Shaft SF | Hex Bearing SF | Socket SF (Filleted vs Sharp at Same S) | Kt Advantage (Sharp/Fillet) |")
A("|---|---|---|---|---|---|---|---|---|")
for case in ("worst", "middle", "best"):
    lbl_c = dict(worst="Worst (80/180 MPa)", middle="Middle (120/250 MPa)", best="Best (180/350 MPa)")[case]
    rt = SIM["hex_vs_spline"][case]["reference_torques"]
    for rk, rlbl in [("nominal_2300Nm", "2,300 (Nominal)"), ("nominal_3300Nm", "3,300 (Nominal)"), ("extreme_10453Nm", "10,453 (Extreme)")]:
        r = rt[rk]
        A(f"| {lbl_c} | {rlbl} | {r['spline30_min_pitch_d_mm']:.0f} | {r['hex_min_across_flats_mm']:.0f} | {r['hex_circum_dia_mm']:.1f} | {r['hex_sf_shaft']:.2f} | {r['hex_sf_bearing']:.2f} | {r['hex_sf_socket_fillet']:.2f} vs {r['hex_sf_socket_sharp_at_same_size']:.2f} | {r['kt_advantage_ratio']:.2f}x |")
A("")
A("- **Key Mechanical Findings:**")
A("  - At **nominal Cybercab torque (2,300-3,300 Nm)**, the filleted Hex-Lock requires **50-65 mm** across flats (2,300 Nm) and **56-73 mm** across flats (3,300 Nm) for SF >= 2.0, saving **3-6 mm** in radial envelope vs. a 30-tooth spline (53-70 mm and 60-79 mm) while eliminating fragile tooth-root stripping.")
A("  - At **extreme single-wheel impact (10,453 Nm)**, the filleted Hex-Lock requires **82 mm (best) / 93 mm (middle) / 107 mm (worst)** across flats vs. **88 / 101 / 115 mm** pitch diameter for the 30-tooth spline.")
A("  - **Filleted vs. Sharp Hex Corners:** A sharp-cornered female hex socket (Kt = 3.2-4.5) drops to **SF 1.02-1.44** at the exact same across-flats size (failing the 2.0 target), whereas DIN 32711-style corner fillets (r_f = 0.12*S, Kt = 1.15-1.35) cut peak corner stress by **2.37x (worst) / 3.04x (middle) / 3.91x (best)** and keep socket SF at **3.35-4.10**.")
A("  - **Unmeasured Flags:** Fatigue life cycles (fatigue_life_cycles), planetary gear NVH (planetary_gear_nvh_db), and quick-click swap cycle time (quick_click_cycle_time_s) are explicitly needs_measurement.")
A("")
A("## 2. Unsprung Mass Advantage: Inboard Double-Donut Pods vs. In-Wheel Hub Motors")
A("")
A("| Case | In-Wheel Hub Motor Unsprung Mass (kg/wheel) | Inboard Double-Donut Outboard Delta (kg/wheel) | Unsprung Mass Saved (kg/wheel) | Unsprung Mass Saved (4 Wheels, kg) | Fatigue / Planetary NVH |")
A("|---|---|---|---|---|---|")
for case in ("worst", "middle", "best"):
    u = SIM["unsprung_mass_comparison"][case]
    A(f"| {case.title} | {u['in_wheel_hub_motor_unsprung_kg_per_wheel']:.1f} | {u['inboard_double_donut_unsprung_delta_kg_per_wheel']:.2f} | {u['unsprung_mass_saved_kg_per_wheel']:.2f} | {u['unsprung_mass_saved_kg_4wheels']:.1f} | needs_measurement |")
A("")
A("- Mounting the double-donut coaxial motor + planetary gear housing sprung on the chassis/subframe with a shortened diagonal half-shaft saves **20.0-37.5 kg per wheel (80-150 kg across 4 wheels)** of unsprung mass vs. in-wheel hub motors while preserving 4-wheel torque vectoring and independent regen.")
A("")
A("## 3. Updated 100,000 t/yr CO2 Waste-to-Mobility Refinery Economics (Live Verified Dec 2026 Prices)")
A("")
A("Adds verified Dec 2026 U.S. bulk prices (FeSO4 $245-$265/t, precipitated CaCO3 $180-$451/t, U.S. ethylene $600-$733/t) to the exact mass-conserving Dec 24 stoichiometry and BMED sodium balance (BMED regenerates only the gypsum/Na2SO4 loop; sodium exported as soda ash requires chlor-alkali makeup). SiO_x anode precursor remains unpriced (EV artificial graphite ~$4,559/t Dec 2026 cited as benchmark only).")
A("")
A("| Tier / Case | Counted Power (MWh/yr) | Dec 24 Gross ($M/yr) | Added Dec 26 Prices ($M/yr) | Updated Gross + 45Q ($M/yr) | Partial After Power ($M/yr) | Partial After Power Excl. Aerogel ($M/yr) |")
A("|---|---|---|---|---|---|---|")
for tier in ("Tier_C", "Tier_M", "Tier_P"):
    for case in ("worst", "middle", "best"):
        r = SIM["refinery"][f"{tier}_{case}"]
        ec = r["economics_usd_per_yr"]
        A(f"| {tier.replace('_', ' ')} / {case} | {r['energy']['total_counted_mwh_yr']:,.0f} | ${ec['gross_dec24_basis']/1e6:.1f}M | +${ec['added_from_dec26_prices']/1e6:.1f}M | ${ec['gross_priced_revenue_plus_45q']/1e6:.1f}M | ${ec['partial_after_electricity']/1e6:.1f}M | ${ec['partial_after_electricity_excluding_aerogel']/1e6:.1f}M |")
A("")
A("- **Honest Cost Caveat:** Partial after power is **not net profit**. Feedstock purchase costs, silicate dissolution heat, silica/aerogel drying, 99.9%+ battery purification, SiO_x reduction and Mg production, ethanol dehydration heat, Tier P ZLD evaporation, labor, and plant capex are explicitly needs_measurement.")
A("")
A("## 4. Limestone + Molasses + Silica Aerogel Insulating Plaster/Concrete Option (, )")
A("")
A("| Case | Aerogel Vol. Fraction | Aerogel (kg/m3) | CaCO3 Matrix (kg/m3) | Molasses Precursor (kg/m3) | Pure Aerogel Material ($/m3) | Blend Material ($/m3) | Material Cost Reduction vs Pure Aerogel | Thermal Conductivity / Binder Ratio |")
A("|---|---|---|---|---|---|---|---|---|")
for case in ("worst", "middle", "best"):
    x = SIM["limestone_molasses_aerogel"][case]
    A(f"| {case.title} | {x['aerogel_vol_fraction']*100:.0f}% | {x['aerogel_kg_per_m3']:.1f} | {x['caco3_kg_per_m3']:.1f} | {x['molasses_kg_per_m3']:.2f} | ${x['pure_aerogel_material_usd_per_m3']:,.0f} | ${x['blend_material_usd_per_m3']:,.0f} | {x['cost_reduction_vs_pure_aerogel_pct']:.1f}% | needs_measurement |")
A("")
A("## 5. Full Two-Way All-Against-All Step 4 Combine Metrics & Top Cross-Portfolio Pairs")
A("")
A(f"- **Items Combined:** {CMB['items_total']:,} ({CMB['pairs_directed']:,} directed two-way pairs; **0 skipped**).")
A(f"- **Master Coverage:** {CMB['master_rows_mapped']}/{CMB['master_rows']} inventions-master rows mapped; {CMB['words_entries']:,} verbatim words entries audited (day one through ).")
A(f"- **Hub-Fair Scorer (step4_scorer.hub_fair_scores):** top10_concentration improved from {CMB['top10_concentration_old']} (old) to **{CMB['top10_concentration']}** (hub-fair); max single hub share is **{CMB['max_hub_share']*100:.2f}%** ({CMB['top_hubs'][0][0]}, below the 40% ceiling; hub_over_40pct_flag = false).")
A("")
A("### Top 5 Cross-Portfolio All-Against-All Functional Combinations (Exact Master Row & Filing Numbers)")
A("")
fs = CMB["filed_family_scores"]
A("| Rank | Combination | Hub-Fair Two-Way Score | Functional Synergy |")
A("|---|---|---|---|")
A(f"| 1 | **Refinery + Waste Cleanup (HW2MREF24 / HW2MBATT24) + #453 Steel-Plant Stack/Slag/Dust Refinery (filed 64/228,045)** | {fs['H453STEEL23']['HW2MREF24']} (H453STEEL23) / {fs['INV453']['HW2MTIRE24']} (INV453) | Steel slag iron feeds Fe + H2SO4 -> FeSO4 LFP cathode precursor while slag free lime (CaO) mineralizes ethanol CO2 directly into CaCO3 without sulfate. |")
A(f"| 2 | **Refinery + Battery Stack (HW2MREF24 / HW2MBATT24) + #396 Fuels/Batteries Index + #269/#272 Batteries & Aerogel Fire-Suppression (PPA-17, 64/206,028)** | {fs['INV396']['HW2MREF24']} (INV396) / {fs['INV269']['HW2MBATT24']} (INV269) / {fs['INV272']['HW2MREF24']} (INV272) | Closed-loop U.S. SiO_x/ethanol-C anodes, LFP FeSO4, Na-ion soda ash, and silica aerogel fire armor feed the filed battery and fire-suppression architecture directly. |")
A(f"| 3 | **Refinery + EV Tires (HW2MBATT24 / HW2MREF24 / HW2MTIRE24) + #451 Coal-Stack & Sub-Furnace Refinery (filed 64/227,083)** | {fs['INV451']['HW2MBATT24']} (INV451) / {fs['INV451']['HW2MREF24']} | Waste sulfuric acid and sifted coal ash feed acid leaching; leftover aluminosilicate spheres serve as lightweight EV tire sidewall and mud-flap filler. |")
A(f"| 4 | **Refinery + Concrete (HW2MREF24 / HW2MCONC24) + #331 Spider-Family Cleanup & #305 Garbage-Feedstock Loop (PPA-17) + #406 Faster Concrete Curing** | 2.167 (INV331) / {fs['INV305']['HW2MBATT24']} (INV305) / {fs['INV406']['HW2MTIRE24']} (INV406) | Highest raw two-way match (2.167); unites the waste-to-energy/cleanup feedstocks with mineralized CO2 precast concrete and 45Q eligibility. |")
A(f"| 5 | **Hex-Lock Clockwork Hub + Inboard Double-Donut Per-Wheel Drive (HHEXLOCK25 / HDBLDONUT25 / HW2MHUB24) + #352 Splitbay Per-Tire Drive Shaft + #072 Hexagon/Honeycomb Architecture + Cybercab Option C Aero (HCCWHEEL24)** | 1.403 (INV072) / {fs['INV003']['HW2MHUB24']} (INV003) / {fs['INV352']['HCCTRUNK24']} (INV352) | Replaces fragile spline teeth with filleted hex-lock planetary drive, cuts 80-150 kg unsprung mass vs. hub motors, and encloses the universal wheel quick-connect inside Cybercab's cupped wheel-well fairing. |")
A("")
A("## 6. Honest Verdict & Next Steps")
A("- Filleted Hex-Lock (DIN 32711 style) is mechanically superior to a 30-tooth spline at every load, saving 3-8 mm radial envelope and cutting socket corner stress concentration 2.37x-3.91x, while inboard double-donut pods save 80-150 kg of unsprung mass vs. in-wheel hub motors. Fatigue life and planetary gear NVH remain needs_measurement.")
A("- Adding verified Dec 2026 U.S. prices for FeSO4, CaCO3, and bio-ethylene lifts gross refinery revenue by **+$38.3M to +$76.5M/yr**, raising Tier C partial after-power contribution to **$100.8M-$184.2M/yr** without any aerogel assumption. Feedstock, thermal/drying, purification, reduction, labor, and capex remain needs_measurement.")
A("- Nothing is filed, sent, paid, or published without the explicit OK. Before any provisional filing: real prior-patent search + real prior-art search, then drawings, then claims.")

results_md = "\n".join(L) + "\n"
wfile("RESULTS.md", results_md)

safe_md = (
    "# Plain Safe Summary - Christmas Day All-Against-All Step 4 Combine (Dec 25, 2026)\n\n"
    f"- **Scope:** Full two-way all-against-all Step 4 evaluation across {CMB['items_total']:,} portfolio items ({CMB['pairs_directed']:,} directed pairs, 0 skipped, {CMB['master_rows_mapped']}/{CMB['master_rows']} master rows mapped).\n"
    f"- **Hub-Fair Scoring:** Top-10 concentration improved from {CMB['top10_concentration_old']} to {CMB['top10_concentration']}; max single hub share is {CMB['max_hub_share']*100:.2f}% (below the 40% ceiling).\n"
    "- **Mechanical Drive Finding:** A filleted 6-sided polygon hub saves 3-8 mm radial size vs. a 30-tooth spline at SF >= 2.0 (50-73 mm nominal, 82-107 mm extreme across flats) and reduces socket corner stress concentration by 2.37x-3.91x. Inboard per-wheel drive pods save 80-150 kg of unsprung mass across 4 wheels vs. in-wheel hub motors (fatigue and NVH remain needs_measurement).\n"
    "- **Refinery Economics Update:** Incorporating verified Dec 2026 U.S. bulk prices for ferrous sulfate, precipitated calcium carbonate, and ethylene adds $38.3M-$76.5M/yr to the 100,000 t/yr CO2 reference plant gross top line (Tier C after-power partial contribution: $100.8M-$184.2M/yr; unmeasured feedstock, thermal, purification, labor, and capex excluded).\n"
    "- **Privacy:** No confidential mechanisms, recipes, or unfiled claim text are exposed here. Syldrun is excluded from commercial headlines per standing instruction ().\n"
)
wfile("SAFE-SUMMARY.md", safe_md)

inc_rows = [
    ("HHEXLOCK25", ".", " (2026-12-25)", "sim_christmas_all.py, run_christmas_combine.py", "hex_polygon_stress / test_hex_sizing_meets_sf_2_0_all_cases, test_filleted_hex_beats_sharp_hex_kt", "INCLUDED", "the (DIN 32711 polygon math PUBLIC)", "None"),
    ("HDBLDONUT25", "We shorten the axel... .", " (2026-12-25)", "sim_christmas_all.py, run_christmas_combine.py", "mechanical_compare (unsprung) / test_unsprung_mass_advantage_positive", "INCLUDED", "item", "None"),
    ("HW2MTIRE24", "Oh and the new tires I forgot! / Add clay? / ? ... sulfur and soda ash!", "- (2026-12-24/25)", "sim_christmas_all.py, run_christmas_combine.py", "silica_route / run_christmas_combine", "INCLUDED", "the (tire silica/clay PUBLIC)", "None"),
    ("HLIMEMOL25", "? ... limestone aero will help heat", ",  (2026-12-24/25)", "sim_christmas_all.py, run_christmas_combine.py", "limestone_molasses_aerogel_option / test_limestone_molasses_aerogel_bounds_and_flags", "INCLUDED", "item", "None"),
    ("HW2MREF24", " ... ", "- (2026-12-24)", "sim_christmas_all.py, run_christmas_combine.py", "run_tier / test_co2_mass_conservation, test_bmed_sodium_balance_no_overunity, test_verified_dec26_prices_increase_gross_revenue", "INCLUDED", "the (stoichiometry PUBLIC)", "Added live Dec 2026 FeSO4/CaCO3/ethylene prices per "),
    ("HW2MBATT24", "We can make supercharged batteries with this / .", "- (2026-12-24)", "sim_christmas_all.py, run_christmas_combine.py", "run_tier (Tier M/P) / test_worst_middle_best_monotonicity_refinery", "INCLUDED", "item", "None"),
    ("HW2MCONC24", "", ",  (2026-12-24)", "sim_christmas_all.py, run_christmas_combine.py", "gypsum_route, slag_route, ethylene", "INCLUDED", "item", "None"),
    ("HW2MHUB24", "... clicks into place.", " (2026-12-24)", "sim_christmas_all.py, run_christmas_combine.py", "spline30_stress vs hex_polygon_stress / test_spline30_sizing_meets_sf_2_0", "INCLUDED", "item", "Upgraded from round spline to filleted Hex-Lock per "),
    ("HCCPADFUN24", "Shared depot pad-side ferrite flux-concentrator + pure-DC Megapack Y-bus depot dock (Dec 24 Cybercab note)", "- (2026-12-24)", "run_christmas_combine.py", "hub_fair_scores / test_combine_hub_fair_and_zero_skipped", "INCLUDED", "item", "None"),
    ("HCCWHEEL24", "Cupped teardrop wheel-well service doors + lower tire flaps + underbody strakes + wheel-arch base-bleed gills + jet-flap rear collar", "- (2026-12-24)", "run_christmas_combine.py", "hub_fair_scores / test_combine_hub_fair_and_zero_skipped", "INCLUDED", "item", "None"),
    ("HCCTRUNK24", "Raised/angled rear trunk floor + underbody rear diffuser + internal cooling bay", "- (2026-12-24)", "run_christmas_combine.py", "hub_fair_scores / test_combine_hub_fair_and_zero_skipped", "INCLUDED", "item", "None"),
    ("HCCPENTHS24", "Front-edge HV junction & 326V->48V penthouse packaging", "- (2026-12-24)", "run_christmas_combine.py", "hub_fair_scores / test_combine_hub_fair_and_zero_skipped", "INCLUDED", "item", "None"),
    ("HXMALL25", "", " (2026-12-25)", "run_christmas_combine.py", "Full 3,116 x 3,115 two-way combine", "INCLUDED", "item", "None"),
]
im = ["# Inclusion Matrix - Christmas Day All-Against-All Step 4 (Dec 25, 2026)", "",
      "| Idea ID | Verbatim Words | Earliest ID & Date | Where Included | Sims & Tests | Status | PUBLIC Flag | Wording Fixes |",
      "|---|---|---|---|---|---|---|---|"]
for row in inc_rows:
    im.append("| " + " | ".join(row) + " |")
wfile("INCLUSION-MATRIX.md", "\n".join(im) + "\n")

sc = ["# Sim Coverage - Christmas Day All-Against-All Step 4 (Dec 25, 2026)", "",
      "| Idea ID | Dedicated Sim Function | Unit Test(s) | Gaps Found & Added |",
      "|---|---|---|---|",
      "| HHEXLOCK25 | sim_christmas_all.hex_polygon_stress, min_hex_for_sf | test_hex_sizing_meets_sf_2_0_all_cases, test_filleted_hex_beats_sharp_hex_kt | Added DIN 32711 filleted vs sharp Kt check; fatigue & NVH flagged needs_measurement |",
      "| HDBLDONUT25 | sim_christmas_all.mechanical_compare (unsprung mass) | test_unsprung_mass_advantage_positive | Added 4-wheel unsprung savings vs hub motors; fatigue/NVH flagged needs_measurement |",
      "| HW2MHUB24 | sim_christmas_all.spline30_stress, min_spline30_for_sf | test_spline30_sizing_meets_sf_2_0, test_extreme_4500lb_torque_matches_10453nm | Retained as baseline comparison against HHEXLOCK25 |",
      "| HW2MREF24 / HW2MBATT24 / HW2MCONC24 | sim_christmas_all.run_tier (Tier C/M/P x worst/middle/best) | test_co2_mass_conservation, test_bmed_sodium_balance_no_overunity, test_verified_dec26_prices_increase_gross_revenue, test_worst_middle_best_monotonicity_refinery | Added verified Dec 2026 FeSO4, CaCO3, ethylene prices; heat/capex/labor flagged needs_measurement |",
      "| HLIMEMOL25 | sim_christmas_all.limestone_molasses_aerogel_option | test_limestone_molasses_aerogel_bounds_and_flags | Added cost-dilution bounds; thermal conductivity & binder ratio flagged needs_measurement |",
      "| HW2MTIRE24 | sim_christmas_all.silica_route, tire_radius_m | test_tire_radii, test_combine_hub_fair_and_zero_skipped | Rolling-resistance lab test flagged needs_measurement |",
      "| HCCWHEEL24 / HCCTRUNK24 / HCCPADFUN24 / HCCPENTHS24 | Prior Dec 24 Cybercab physics sim + run_christmas_combine.py | test_combine_hub_fair_and_zero_skipped | Full two-way cross-combine with new Dec 25 hardware & refinery anchors |",
      "| ALL 453 Master Rows | run_christmas_combine.py (step4_scorer.hub_fair_scores) | test_combine_hub_fair_and_zero_skipped, test_no_dash_characters_in_outputs | 453/453 rows mapped; 0 skipped |"]
wfile("SIM-COVERAGE.md", "\n".join(sc) + "\n")

low_pairs = sorted(CMB["internal_pairs"].items, key=lambda kv: kv[1])[:10]
sk = ["# Skipped and Low-Ranked Appendix - Christmas Day All-Against-All Step 4 (Dec 25, 2026)", "",
      f"- **Skipped combinations:** {CMB['skipped_combinations']} (all {CMB['pairs_directed']:,} directed two-way pairs evaluated; 0 dropped for volume or budget).",
      "- **Combinations cycled back in:** 0 needed (none skipped).",
      "",
      "## Lowest-Scoring Internal Anchor Pairs (For Transparency)",
      "",
      "| Pair | Hub-Fair Two-Way Score | Note |",
      "|---|---|---|"]
for pair, val in low_pairs:
    sk.append(f"| {pair} | {val:.3f} | Evaluated and kept; distinct domains |")
wfile("SKIPPED-AND-LOW-RANKED.md", "\n".join(sk) + "\n")

nm = (
    "# No-Misses Verbatim Audit - Christmas Day All-Against-All Step 4 (Dec 25, 2026)\n\n"
    f"- **Messages checked (day one through ):** {CMB['words_entries']:,}\n"
    f"- **Master rows mapped:** {CMB['master_rows_mapped']} / {CMB['master_rows']} (100%)\n"
    f"- **Ideas / substantive messages found:** {CMB['words_ideas']:,}\n"
    f"- **Already covered (>=85% token coverage or <2 uncovered):** {CMB['words_covered']:,}\n"
    f"- **Low lexical coverage (mostly conversational/short follow-ups, inspected):** {CMB['words_low_coverage']:,}\n"
    "- **Fixed wording/model mismatches in this run:** 2 (upgraded round spline baseline to filleted Hex-Lock + double-donut per ; added verified Dec 2026 FeSO4/CaCO3/ethylene prices per )\n"
    "- **Newly added Dec 24-25 anchors in this run:** 13 (HHEXLOCK25, HDBLDONUT25, HW2MTIRE24, HLIMEMOL25, HW2MREF24, HW2MBATT24, HW2MCONC24, HW2MHUB24, HCCPADFUN24, HCCWHEEL24, HCCTRUNK24, HCCPENTHS24, HXMALL25)\n"
    f"- **Question or chat only:** {CMB['words_chat_only']:,}\n"
    f"- **Private/sealed rows excluded from open partner lists:** {CMB['private_rows_excluded_from_partner_lists']} (kept as internal pointers only)\n"
)
wfile("NO-MISSES.md", nm)

syl_md = (
    "# SEALED - Syldrun Internal Pointer (Christmas Day All-Against-All, Dec 25, 2026)\n\n"
    "Per the standing instruction (), Syldrun is kept strictly out of commercial headlines and buyer outreach until built.\n"
    "HSYLCTL1 hub-fair two-way scores against all 13 Christmas Day anchors are recorded internally in step4/COMBINE-RESULTS.json (hsylctl1_internal_pointer):\n\n"
    + json.dumps(CMB["hsylctl1_internal_pointer"], indent=2) + "\n\n"
    + "No utilization percentage or throughput number is invented or assigned.\n"
)
wfile("sealed/SEALED-SYLDRUN-INTERNAL-POINTER-XMAS.md", syl_md)

asst_md = (
    "# SEALED - optional Suggestions (Numbered Choices Only, Dec 25, 2026)\n\n"
    "All inventions in this run are 100% the project. Optional next-step engineering choices for project to pick or reject later:\n"
    "1. Run bench-scale fatigue and NVH testing on a 65-73 mm filleted DIN 32711 hex-lock prototype (with secondary axial fail-safe detent) before finalizing wheel-hub tolerances.\n"
    "2. Assay site-specific #453 steel slag (FeO %) and #451 coal ash (Fe2O3 %) plus measure limestone-molasses-aerogel thermal conductivity (W/mK) before locking plant capex models.\n"
    "3. Prioritize real prior-patent and prior-art searches (real priors) on the Hex-Lock Double-Donut Per-Wheel Drive and Waste-to-Battery Refinery before drafting provisional claims.\n"
)
wfile("sealed/OPTIONAL-DESIGN-SUGGESTIONS-XMAS.md", asst_md)

def md_to_simple_html(md_text):
    lines = md_text.splitlines
    out = []
    in_table = False
    in_ul = False
    for ln in lines:
        s = ln.strip
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip for c in s.strip("|").split("|")]
            if all(set(c) <= set("-:") for c in cells):
                continue
            if not in_table:
                if in_ul: out.append("</ul>"); in_ul = False
                out.append("<table><thead><tr>" + "".join(f"<th>{html.escape(c)}</th>" for c in cells) + "</tr></thead><tbody>")
                in_table = True
            else:
                cells_html = []
                for c in cells:
                    ch = html.escape(c)
                    ch = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", ch)
                    cells_html.append(f"<td>{ch}</td>")
                out.append("<tr>" + "".join(cells_html) + "</tr>")
            continue
        elif in_table:
            out.append("</tbody></table>")
            in_table = False
        if s.startswith("# "):
            if in_ul: out.append("</ul>"); in_ul = False
            out.append(f"<h1>{html.escape(s[2:])}</h1>")
        elif s.startswith("## "):
            if in_ul: out.append("</ul>"); in_ul = False
            out.append(f"<h2>{html.escape(s[3:])}</h2>")
        elif s.startswith("### "):
            if in_ul: out.append("</ul>"); in_ul = False
            out.append(f"<h3>{html.escape(s[4:])}</h3>")
        elif s.startswith("- "):
            if not in_ul: out.append("<ul>"); in_ul = True
            item = html.escape(s[2:])
            item = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", item)
            out.append(f"<li>{item}</li>")
        elif s == "":
            if in_ul: out.append("</ul>"); in_ul = False
        else:
            if in_ul: out.append("</ul>"); in_ul = False
            p = html.escape(s)
            p = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", p)
            out.append(f"<p>{p}</p>")
    if in_table: out.append("</tbody></table>")
    if in_ul: out.append("</ul>")
    return "\n".join(out)

html_doc = (
    "<!DOCTYPE html><html lang=\"en\"><head><meta charset=\"utf-8\"/>"
    "<title>Step 4 Christmas Day All-Against-All Results (Dec 25, 2026)</title>"
    "<style>@page { size: letter landscape; margin: 0.45in; } "
    "body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 9.2pt; line-height: 1.36; color: #1a1a1a; } "
    "h1 { font-size: 15pt; color: #0f2942; border-bottom: 2px solid #0f2942; padding-bottom: 4px; margin-top: 0; } "
    "h2 { font-size: 11.5pt; color: #16426b; margin-top: 12px; margin-bottom: 5px; page-break-after: avoid; } "
    "h3 { font-size: 10pt; color: #225580; margin-top: 9px; margin-bottom: 4px; } "
    "table { border-collapse: collapse; width: 100%; margin: 5px 0 9px 0; font-size: 8pt; } "
    "th, td { border: 1px solid #cbd5e1; padding: 3.5px 5.5px; text-align: left; vertical-align: top; } "
    "th { background: #f1f5f9; color: #0f2942; font-weight: 600; } "
    "tr:nth-child(even) td { background: #f8fafc; } "
    "ul { margin: 4px 0 7px 18px; padding: 0; } li { margin-bottom: 2.5px; }</style></head><body>"
    + md_to_simple_html(results_md) + "</body></html>\n"
)
wfile("step4/results.html", html_doc)
print("All reports and results.html built successfully.")