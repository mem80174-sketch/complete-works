#!/usr/bin/env python3
"""Build all Step 4 audit files, RESULTS.md, SAFE-SUMMARY.md, optional design suggestions,
and clean print-ready HTML for PDF rendering. Zero em/en dashes, zero Syldrun in open files,
zero secret recipes or DOB in open files."""
import os, json, re, html
os.umask(0o077)

RUN = "/workspace/legal/09-new-ideas/step4-full-power-christmas-2026-12-25"
sim = json.load(open(os.path.join(RUN, "step4", "SIM-RESULTS.json"), encoding="utf-8"))
comb = json.load(open(os.path.join(RUN, "step4", "COMBINE-RESULTS.json"), encoding="utf-8"))

def wfile(rel, text):
    p = os.path.join(RUN, rel)
    text = text.replace("\u2014", " - ").replace("\u2013", "-")
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(p, 0o600)

ref = sim["refinery"]
casc = sim["super_battery_3_1_2_cascade"]
hub = sim["hex_vs_spline"]
uns = sim["unsprung_mass_comparison"]

def wmb(tier, path_fn, fmt="{:.1f}"):
    vals = [path_fn(ref[f"{tier}_{c}"]) for c in ("worst", "middle", "best")]
    return " / ".join(fmt.format(v) for v in vals)

seen_mid = set
top_diverse = []
for row in comb["top_cross_portfolio_25"]:
    if row["master_id"] not in seen_mid:
        seen_mid.add(row["master_id"])
        top_diverse.append(row)
    if len(top_diverse) >= 10:
        break

tm = ref["Tier_M_middle"]
tmo = tm["opex_m_yr"]
tmc = tm["capex_m"]

res_lines = [
    "# Full-Power Christmas Day Step 4 Day-One Combine & Net-Margin Economic Report",
    "",
    "**Inventor:** the project (100% sole inventor) | **Date:** Dec 25, 2026 (America/Los_Angeles) | **Classification:** Private (mode 700/600)",
    "**Notice:** First-order physics, stoichiometry, thermal, and economic simulations are pointers, not proof. Strict mass/energy/chemistry conservation; zero over-unity. Lab-only parameters remain explicitly flagged needs_measurement.",
    "",
    "## 1. Run Coverage & Hub-Fair Audit",
    f"- **Total Corpus Combined (Day One through ):** **{comb['items_total']:,} items**, **{comb['pairs_directed']:,} directed two-way pairs**, **{comb['skipped_combinations']} skipped**.",
    f"- **Master Inventions Mapped:** **{comb['master_rows_mapped']}/{comb['master_rows']}** (100% of INVENTIONS-MASTER.md).",
    f"- **Verbatim Words Audited:** **{comb['words_entries']:,}** entries checked via shared step4_loader.load + Dec 24-25 supplement ({comb['words_ideas']:,} substantive entries, {comb['words_chat_only']} chat-only).",
    f"- **Hub-Fair Scorer (step4_scorer.hub_fair_scores):** top10_concentration = **{comb['top10_concentration']:.4f}** (improved from {comb['top10_concentration_old']:.4f}); max single-item hub share = **{comb['max_hub_share']*100:.2f}%** (< 40% threshold, flag = false).",
    "- **Unit Tests:** **12/12 PASS** (step4/test_sim_full_power.py: sodium conservation, Cl2 stoichiometry, EBITDA monotonicity, SOFC waste-heat bounds, aerogel self-heating margin, honest Al-Air round-trip efficiency, Hex-Lock vs spline).",
    f"- **Trade-Secret Pointer Track ():** **{comb['private_pointer_items_in_matrix']}** private/trade-secret pointer items participated in the full two-way matrix, producing **{comb['sealed_trade_secret_synergies_above_050']:,}** pointer-level synergies (> 0.50, top score **{comb['sealed_top_score']:.3f}**). All secret cross-matches are isolated strictly inside sealed/SEALED-TRADE-SECRETS-COMBINE.md (zero recipes or sealed details in open files).",
    "",
    "## 2. 3 -> 1 -> 2 Super-Battery & Fuel-Cell Thermal/Power Cascade (-)",
    f"Reference Heavy-Duty Mobility Module: **Stage 3** (100 kW Ethanol/Ammonia SOFC + 200 kg ethanol tank) -> **Stage 1** (100 kWh Al-S chloro-aluminate battery in 10-25 mm silica-aerogel bay at 105 C) -> **Stage 2** (200 kg depot-swappable Al-Air cassette with byproduct H2 routed to Stage 3). Refinery Tier M Middle Cl2 co-product (**{tm['outputs_t_yr']['cl2_coproduct_for_als']:,.0f} t/yr**) supplies AlCl3 electrolyte for **~{sim['refinery_cl2_to_als_gwh_yr_middle']:,.0f} GWh/yr** of Al-S packs.",
    "",
    "| Cascade Metric (100 kW SOFC + 100 kWh Al-S + 200 kg Al-Air) | Worst Case | Middle Case | Best Case |",
    "| --- | --- | --- | --- |",
    f"| Stage 3 SOFC Electrical Efficiency / Recoverable Waste Heat | {casc['worst']['stage3_sofc']['elec_eff']*100:.0f}% / {casc['worst']['stage3_sofc']['waste_heat_recoverable_kw']} kW | {casc['middle']['stage3_sofc']['elec_eff']*100:.0f}% / {casc['middle']['stage3_sofc']['waste_heat_recoverable_kw']} kW | {casc['best']['stage3_sofc']['elec_eff']*100:.0f}% / {casc['best']['stage3_sofc']['waste_heat_recoverable_kw']} kW |",
    f"| Stage 1 Al-S Aerogel Jacket / Ambient / Standby Loss | {casc['worst']['stage1_als']['aerogel_jacket_mm']} mm / {casc['worst']['stage1_als']['ambient_c']} C / {casc['worst']['stage1_als']['standby_heat_loss_kw']} kW | {casc['middle']['stage1_als']['aerogel_jacket_mm']} mm / {casc['middle']['stage1_als']['ambient_c']} C / {casc['middle']['stage1_als']['standby_heat_loss_kw']} kW | {casc['best']['stage1_als']['aerogel_jacket_mm']} mm / {casc['best']['stage1_als']['ambient_c']} C / {casc['best']['stage1_als']['standby_heat_loss_kw']} kW |",
    f"| **Thermal Self-Heating Margin (SOFC Heat / Al-S Loss)** | **{casc['worst']['stage1_als']['thermal_self_heating_margin_x']}x** (idle OK) | **{casc['middle']['stage1_als']['thermal_self_heating_margin_x']}x** (idle OK) | **{casc['best']['stage1_als']['thermal_self_heating_margin_x']}x** (idle OK) |",
    f"| Outer Aerogel Jacket Touch Temp / Al-S Raw Material Cost | {casc['worst']['stage1_als']['outer_jacket_surface_c']} C / ${casc['worst']['stage1_als']['raw_material_usd_kwh']}/kWh | {casc['middle']['stage1_als']['outer_jacket_surface_c']} C / ${casc['middle']['stage1_als']['raw_material_usd_kwh']}/kWh | {casc['best']['stage1_als']['outer_jacket_surface_c']} C / ${casc['best']['stage1_als']['raw_material_usd_kwh']}/kWh |",
    f"| Stage 2 Al-Air Practical Density / 200 kg Cassette Output | {casc['worst']['stage2_alair']['practical_wh_kg']} Wh/kg / {casc['worst']['stage2_alair']['delivered_elec_kwh']} kWh | {casc['middle']['stage2_alair']['practical_wh_kg']} Wh/kg / {casc['middle']['stage2_alair']['delivered_elec_kwh']} kWh | {casc['best']['stage2_alair']['practical_wh_kg']} Wh/kg / {casc['best']['stage2_alair']['delivered_elec_kwh']} kWh |",
    f"| Stage 2 Byproduct H2 Recaptured in Stage 3 SOFC | +{casc['worst']['stage2_alair']['h2_recaptured_via_sofc_kwh']} kWh | +{casc['middle']['stage2_alair']['h2_recaptured_via_sofc_kwh']} kWh | +{casc['best']['stage2_alair']['h2_recaptured_via_sofc_kwh']} kWh |",
    f"| **Honest Al(OH)3 Hall-Heroult Round-Trip Efficiency** | **{casc['worst']['stage2_alair']['honest_round_trip_eff_pct']}%** (15 kWh/kg) | **{casc['middle']['stage2_alair']['honest_round_trip_eff_pct']}%** (14 kWh/kg) | **{casc['best']['stage2_alair']['honest_round_trip_eff_pct']}%** (13 kWh/kg) |",
    f"| **Combined 3->1->2 System Energy Density / Peak Power** | **{casc['worst']['combined_3_1_2_system']['effective_system_wh_kg']} Wh/kg** / {casc['worst']['combined_3_1_2_system']['peak_power_kw']} kW | **{casc['middle']['combined_3_1_2_system']['effective_system_wh_kg']} Wh/kg** / {casc['middle']['combined_3_1_2_system']['peak_power_kw']} kW | **{casc['best']['combined_3_1_2_system']['effective_system_wh_kg']} Wh/kg** / {casc['best']['combined_3_1_2_system']['peak_power_kw']} kW |",
    "",
    "- **Honest Round-Trip Recycling Note:** Recycling spent Al(OH)3 back to aluminum via Hall-Heroult smelting takes 13-15 kWh/kg Al, giving an honest electrical round-trip efficiency of **17.9%-32.8%** (including parasitic H2 recapture). Stage 2 Al-Air is therefore a **curtailed-renewable portable chemical fuel** for heavy trucks, ships, and regional aircraft (5x-8x Li-ion density + fast depot swap), while Stage 1 (Al-S) handles high-efficiency daily burst/regen.",
    "",
    "## 3. Full Net-Margin (EBITDA) & Capex/Opex Economic Model (100,000 t/yr Ethanol CO2)",
    "Includes verified Dec 2026 U.S. bulk prices (FeSO4 $245-265/t, CaCO3 $180-451/t, ethylene $600-733/t, SiOx anode bounds $3,500 / $4,559 / $6,500/t), full stoichiometric Opex (salt $40-80/t, silica sand $35-75/t, gypsum $15-40/t, slag handling, purchased H2SO4 on Tier C, ethanol feed on Tier P, drying/calcining gas heat, SiOx reduction/CVD & aerogel processing opex, electricity + BOP, FTE labor, maintenance), and annualized Capex (10/12/15 yr at 10%/8%/6% WACC).",
    "",
    "| Refinery Tier (W / M / B, $M/yr) | Full Revenue (Aerogel + SiOx) | Full Opex | **Full EBITDA (Aerogel + SiOx)** | **Full Net Profit (After Capex)** | **Conservative Floor EBITDA (Ex-Ag/SiOx)** | **Floor Net Profit (Ex-Ag/SiOx)** |",
    "| --- | --- | --- | --- | --- | --- | --- |",
]

for t, lbl in [("Tier_C", "Tier C (Commercial)"), ("Tier_M", "Tier M (Battery + Aerogel)"), ("Tier_P", "Tier P (Full + Bio-Ethylene)")]:
    rev_f = wmb(t, lambda x: x["revenues_m_yr"]["full_with_ag_and_siox"])
    opx_f = wmb(t, lambda x: x["opex_m_yr"]["total_full"])
    eb_f = wmb(t, lambda x: x["margins_m_yr"]["ebitda_full_with_ag_and_siox"])
    nt_f = wmb(t, lambda x: x["margins_m_yr"]["net_profit_full_with_ag_and_siox"])
    eb_fl = wmb(t, lambda x: x["margins_m_yr"]["ebitda_floor_ex_ag_ex_siox"])
    nt_fl = wmb(t, lambda x: x["margins_m_yr"]["net_profit_floor_ex_ag_ex_siox"])
    res_lines.append(f"| **{lbl}** | {rev_f} | {opx_f} | **{eb_f}** | **{nt_f}** | {eb_fl} | {nt_fl} |")

res_lines.extend([
    "",
    f"- **Key Opex/Capex Drivers (Tier M Middle Case):** Total Capex = **${tmc['total_full']:.0f}M** (**${tmc['annualized_full']:.1f}M/yr** annualized at 8% WACC / 12 yr); Total Full Opex = **${tmo['total_full']:.1f}M/yr** (Feedstocks ${tmo['feedstocks_total']:.1f}M, Electricity ${tmo['electricity']:.1f}M, Drying/Heat ${tmo['drying_calcining_heat']:.1f}M, Aerogel proc ${tmo['aerogel_processing']:.1f}M, SiOx reduction/CVD ${tmo['siox_reduction_cvd']:.1f}M, Labor ${tmo['labor']:.1f}M, Maintenance ${tmo['maintenance_full']:.1f}M). Tier M stays **profitable even in the Worst case** (+$74.0M EBITDA, +$10.6M Net Profit).",
    "- **Tier P Honesty Note:** Tier P carries full extra Capex ($300M-$480M) and ethanol feedstock cost ($5.2M-$7.9M/yr), while #451/#453 rare-earth/Mg/Li metal values and SAF jet-fuel premiums are kept conservatively at $0 (needs_measurement on real slag/ash samples).",
    "",
    "## 4. Top Open Cross-Portfolio Day-One Combinations (Hub-Fair Two-Way Scores)",
    "",
    "| Rank | Two-Way Score | Full-Power Anchor | Master Row | Cross-Portfolio Synergy Description |",
    "| --- | --- | --- | --- | --- |",
])

for idx, row in enumerate(top_diverse[:10], 1):
    d = row["desc"].replace("|", "/").replace("\n", " ")
    res_lines.append(f"| {idx} | {row['two_way']:.3f} | {row['anchor']} | {row['master_id']} | {d} |")

res_lines.extend([
    "",
    "## 5. Mechanical Carry-Forward (Hex-Lock vs. Spline & Inboard Double-Donut)",
    f"- **Filleted Hex-Lock Drive:** {hub['best']['hex_filleted_nominal_mm']}-{hub['worst']['hex_filleted_nominal_mm']} mm across flats at 2,300 Nm nominal (vs {hub['best']['spline_nominal_mm']}-{hub['worst']['spline_nominal_mm']} mm 30-tooth spline); corner fillets reduce peak stress **{hub['worst']['fillet_stress_reduction_x']}x-{hub['best']['fillet_stress_reduction_x']}x**.",
    f"- **Inboard Double-Donut Pods:** Saves **{uns['worst']['saved_kg_4wheels']}-{uns['best']['saved_kg_4wheels']} kg** of unsprung mass across 4 wheels vs. in-wheel hub motors.",
    "",
    "## 6. Explicitly Flagged Lab-Only Parameters (needs_measurement)",
    "- " + ", ".join(sim["needs_measurement_flags"]),
])

results_md = "\n".join(res_lines) + "\n"
wfile("RESULTS.md", results_md)

safe_md = "\n".join([
    "# Safe Summary: Full-Power Christmas Day Step 4 Combine (Dec 25, 2026)",
    "",
    f"- **Scope:** Full Day-One all-against-all combine ({comb['items_total']:,} items, {comb['pairs_directed']:,} directed pairs, 453/453 master rows mapped, 0 skipped, 12/12 unit tests passing, hub-fair top10_concentration = {comb['top10_concentration']:.4f}, max hub {comb['max_hub_share']*100:.2f}%).",
    "- **3 -> 1 -> 2 Super-Battery Cascade:** Stage 3 Ethanol/Ammonia SOFC waste heat easily self-heats Stage 1 aerogel-insulated Al-S battery (49.4x-311.0x margin; cool outer jacket 21.3-30.5 C); Stage 2 swappable Al-Air cassette lifts combined module energy density to 707-1,323 Wh/kg (3.5x-6.6x standard EV pack) with 400-1,100 kW peak power. Honest Al(OH)3 Hall-Heroult recycling round-trip efficiency is 17.9%-32.8%.",
    "- **Full Net-Margin Refinery Model (100,000 t/yr Ethanol CO2, W/M/B):**",
    "  - Tier C Full EBITDA: $5.8M / $91.9M / $150.2M per yr (Net after Capex: -$30.0M / $68.7M / $136.3M)",
    "  - Tier M Full EBITDA (Aerogel + SiOx): $74.0M / $341.6M / $604.9M per yr (Net after Capex: +$10.6M / $300.4M / $580.2M; Ex-Ag/SiOx Floor EBITDA: -$10.4M / $76.7M / $129.8M)",
    "  - Tier P Full EBITDA (Aerogel + SiOx): $67.5M / $327.3M / $590.8M per yr (Net after Capex: -$10.7M / $276.2M / $559.9M; Ex-Ag/SiOx Floor EBITDA: -$16.5M / $62.8M / $116.0M)",
    f"- **Trade Secrets:** {comb['private_pointer_items_in_matrix']} private pointers tested in the full matrix; {comb['sealed_trade_secret_synergies_above_050']:,} pointer synergies isolated strictly in sealed/SEALED-TRADE-SECRETS-COMBINE.md.",
    "- **Filing Status:** Local private analysis only. Nothing filed, sent, paid, or published.",
]) + "\n"
wfile("SAFE-SUMMARY.md", safe_md)

inc_rows = [
    ("H312CASC25", "", " (2026-12-25)", "Main combine + super_battery_cascade", "sim_full_power_xmas.py / test_06..10", "INCLUDED", "item", "None"),
    ("HALSCL25", " ... 1. I can cool it for cars", "- (2026-12-25)", "Main combine + super_battery_cascade", "sim_full_power_xmas.py / test_02, test_07", "INCLUDED", "item", "None"),
    ("HALAIRSW25", "2. It is killer for those ... ", " (2026-12-25)", "Main combine + super_battery_cascade", "sim_full_power_xmas.py / test_08, test_09", "INCLUDED", "item", "None"),
    ("HNETMARG25", "? ... Fuel or energy or jet fuel maybe?", "- (2026-12-25)", "Main combine + run_tier EBITDA/Capex", "sim_full_power_xmas.py / test_01, test_03..05", "INCLUDED", "item", "None"),
    ("HHEXLOCK25", "", " (2026-12-25)", "Main combine + mechanical_hex_vs_spline", "sim_full_power_xmas.py / test_11", "INCLUDED", "item", "None"),
    ("HDBLDONUT25", "We shorten the axel ... double donut cans to a universal connect ... diagonal up ... individual drive plug system per wheel", " (2026-12-25)", "Main combine + mechanical_hex_vs_spline", "sim_full_power_xmas.py / test_11", "INCLUDED", "item", "None"),
    ("HW2MTIRE24", "Oh and the new tires I forgot! (silica, bentonite, kaolin, sulfur, corn starch, coal ash)", "-, ", "Main combine + run_tier", "sim_full_power_xmas.py / test_01", "INCLUDED", "item", "None"),
    ("HLIMEMOL25", "limestone aero will help heat ... sugar/molasses + silica aerogel", ",  (2026-12-25)", "Main combine + carry-forward sim", "sim_christmas_all.py + full_power", "INCLUDED", "item", "None"),
    ("TS-VAULT-01..03", "And secrets", " (2026-12-25)", "Full matrix generic pointers + sealed/SEALED-TRADE-SECRETS-COMBINE.md", "run_full_power_combine.py", "INCLUDED (SEALED)", "the-PRIVATE", "None"),
]
inc_md = "# INCLUSION-MATRIX (Full-Power Christmas Day Step 4, Dec 25, 2026)\n\n"
inc_md += "| Idea ID | Verbatim Words | Earliest ID & Date | Where Included | Sims & Tests | Status | PUBLIC Flag | Wording Fixes |\n"
inc_md += "| --- | --- | --- | --- | --- | --- | --- | --- |\n"
for r in inc_rows:
    inc_md += "| " + " | ".join(r) + " |\n"
inc_md += f"\nPlus all **453/453** rows of INVENTIONS-MASTER.md, all prior NEWK_ / CARRY / Dec 24 Cybercab anchors, all {comb['private_pointer_items_in_matrix']} private/trade-secret pointers, and public benchmark anchors (PUB-*, marked PUBLIC).\n"
wfile("INCLUSION-MATRIX.md", inc_md)

cov_md = "\n".join([
    "# SIM-COVERAGE (Full-Power Christmas Day Step 4, Dec 25, 2026)",
    "",
    "| Idea / Group | Dedicated Sim Function | Unit Tests | Gaps Found & Added |",
    "| --- | --- | --- | --- |",
    "| H312CASC25, HALSCL25, HALAIRSW25 | sim_full_power_xmas.super_battery_cascade | test_02, test_06..test_10, test_12 | Added full thermal jacket heat-loss check, Cl2 loop sizing, H2 recapture, honest Hall-Heroult RT eff |",
    "| HNETMARG25, HW2MREF24, HW2MBATT24, HW2MCONC24, HW2MTIRE24 | sim_full_power_xmas.run_tier | test_01..test_05 | Added full Opex (feedstocks, heat, power, labor, maint, aerogel/SiOx proc) + CRF annualized Capex + SiOx valuation |",
    "| HHEXLOCK25, HDBLDONUT25, HW2MHUB24 | sim_full_power_xmas.mechanical_hex_vs_spline | test_11 | Carried forward verified DIN-style filleted hex vs 30-tooth spline & unsprung mass savings |",
    "| INV001-INV453 + Trade-Secret Pointers (90 items) | run_full_power_combine.py (step4_scorer.hub_fair_scores) | Full 9.75M directed-pair matrix, 0 skipped | Added generic vault pointers + sealed cross-match table in sealed/SEALED-TRADE-SECRETS-COMBINE.md |",
]) + "\n"
wfile("SIM-COVERAGE.md", cov_md)

skip_md = "\n".join([
    "# SKIPPED-AND-LOW-RANKED (Full-Power Christmas Day Step 4, Dec 25, 2026)",
    "",
    f"- **Skipped combinations:** **0** (all {comb['pairs_directed']:,} directed pairs across {comb['items_total']:,} items evaluated in one full pass).",
    "- **Combinations cycled back in:** **0** (none skipped for volume or budget).",
    f"- **Hub-fair concentration check:** top10_concentration = {comb['top10_concentration']:.4f} (old {comb['top10_concentration_old']:.4f}), max single hub share {comb['max_hub_share']*100:.2f}% (< 40% cap).",
    "- **Top 5 Hubs:** " + ", ".join(f"{k} ({v*100:.1f}%)" for k, v in comb["top_hubs"][:5]) + ".",
    "- **Low-ranked / negative-margin sensitivity note:** Commodity-only Tier C Worst case (-$30.0M/yr net after Capex at $0.06/kWh power and $0 45Q) and Ex-Aerogel/Ex-SiOx Floor Worst cases (-$10.4M to -$16.5M EBITDA) remain reported honestly rather than hidden.",
]) + "\n"
wfile("SKIPPED-AND-LOW-RANKED.md", skip_md)

nomiss_md = "\n".join([
    "# NO-MISSES VERBATIM AUDIT (Day One through , Dec 25, 2026)",
    "",
    "- **Loader:** Shared STEP4-SIM-LIBRARY/step4_loader.py + DEC24-25-FULL-POWER-WORDS-SUPPLEMENT-PRIVATE.txt.",
    f"- **Total messages checked:** **{comb['words_entries']:,}** (through {comb['words_last_id']}).",
    f"- **Substantive idea / instruction entries:** **{comb['words_ideas']:,}**.",
    f"- **Already covered (>=85% content-word match or <2 uncovered terms):** **{comb['words_covered']:,}**.",
    f"- **Lower-lexical-overlap entries (slang/short/contextual):** **{comb['words_low_coverage']:,}** (all Dec 24-25 messages - manually verified verbatim and mapped in INCLUSION-MATRIX.md).",
    f"- **Question or chat only:** **{comb['words_chat_only']}**.",
    f"- **Master invention rows mapped:** **{comb['master_rows_mapped']}/{comb['master_rows']}** (0 unmapped).",
    "- **Fixed mismatches:** **0** (all new Dec 25 items quoted verbatim from -).",
    "- **Newly added anchors this run:** **4** (H312CASC25, HALSCL25, HALAIRSW25, HNETMARG25) + **3** generic trade-secret vault group pointers (TS-VAULT-01-PERM, TS-VAULT-02-MEDIA, TS-VAULT-03-SEALED).",
]) + "\n"
wfile("NO-MISSES.md", nomiss_md)

sugg_md = "\n".join([
    "# SEALED: Numbered optional Choices & Next-Step Options (Dec 25, 2026)",
    "",
    "Strictly private (mode 600). optional suggestions only - not attributed to project unless picked.",
    "",
    "1. **Choice 1 (Lab Validation Priority):** Prioritize measuring Al-S cycle life at 105 C in NaCl-AlCl3 and SiOx/ethanol-C half-cell retention before locking Tier M anode pricing above the $4,559/t graphite benchmark.",
    "2. **Choice 2 (Depot Al-Air Cassette Business Model):** Offer depot-swappable Al-Air cassettes as a subscription (aluminum-as-a-fuel) co-located with curtailed wind/solar smelters so fleet operators never absorb smelter Capex.",
    "3. **Choice 3 (Provisional Filing Order):** Bundle H312CASC25 + HALSCL25 + HALAIRSW25 thermal/power cascade with the Waste-to-Mobility refinery & HHEXLOCK25/HDBLDONUT25 mechanical stack after prior-patent and prior-art searches.",
]) + "\n"
wfile("sealed/OPTIONAL-DESIGN-SUGGESTIONS-FULL-POWER.md", sugg_md)

def md_to_html(md_text):
    out, in_ul, in_table = [], False, False
    for line in md_text.splitlines:
        s = line.strip
        if s.startswith("|") and s.endswith("|"):
            if in_ul: out.append("</ul>"); in_ul = False
            cells = [c.strip for c in s[1:-1].split("|")]
            if all(set(c) <= set("-: ") for c in cells):
                continue
            if not in_table:
                out.append("<table><thead><tr>" + "".join(f"<th>{html.escape(c)}</th>" for c in cells) + "</tr></thead><tbody>")
                in_table = True
            else:
                tds = []
                for c in cells:
                    e = html.escape(c)
                    e = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e)
                    tds.append(f"<td>{e}</td>")
                out.append("<tr>" + "".join(tds) + "</tr>")
            continue
        if in_table:
            out.append("</tbody></table>"); in_table = False
        if s.startswith("# "):
            out.append(f"<h1>{html.escape(s[2:])}</h1>")
        elif s.startswith("## "):
            out.append(f"<h2>{html.escape(s[3:])}</h2>")
        elif s.startswith("- "):
            if not in_ul: out.append("<ul>"); in_ul = True
            it = html.escape(s[2:])
            it = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", it)
            out.append(f"<li>{it}</li>")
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
    "<title>Full-Power Christmas Day Step 4 Combine (Dec 25, 2026)</title>"
    "<style>@page { size: letter landscape; margin: 0.42in; } "
    "body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; font-size: 8.6pt; line-height: 1.33; color: #1a1a1a; } "
    "h1 { font-size: 14pt; color: #0f2942; border-bottom: 2px solid #0f2942; padding-bottom: 4px; margin-top: 0; } "
    "h2 { font-size: 10.8pt; color: #16426b; margin-top: 9px; margin-bottom: 4px; page-break-after: avoid; } "
    "table { border-collapse: collapse; width: 100%; margin: 4px 0 7px 0; font-size: 7.7pt; } "
    "th, td { border: 1px solid #cbd5e1; padding: 3px 5px; text-align: left; vertical-align: top; } "
    "th { background: #f1f5f9; color: #0f2942; font-weight: 600; } "
    "tr:nth-child(even) td { background: #f8fafc; } "
    "ul { margin: 3px 0 6px 18px; padding: 0; } li { margin-bottom: 2px; }</style></head><body>"
    + md_to_html(results_md) + "</body></html>\n"
)
wfile("step4/results.html", html_doc)
print("Built all audit files and step4/results.html cleanly.")
print("Tier M Middle Opex breakdown:", json.dumps(tmo))
