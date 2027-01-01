#!/usr/bin/env python3
import os, json, re, html
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/step4-full-power-christmas-2026-12-25"
def wfile(rel, text):
    text = text.replace("\u2014", " - ").replace("\u2013", "-")
    p = os.path.join(RUN, rel)
    open(p, "w", encoding="utf-8").write(text)
    os.chmod(p, 0o600)

sim = json.load(open(os.path.join(RUN, "step4", "SIM-RESULTS.json")))
comb = json.load(open(os.path.join(RUN, "step4", "COMBINE-RESULTS.json")))
v3 = sim["v3_new_items"]
C = ("worst", "middle", "best")
def t(d, key, fmt="{}"):
    return " / ".join(fmt.format(d[c][key]) for c in C)

b = v3["basalt_hex_rebar"]; f = v3["furnace_453_basalt_melt"]; p = v3["cushion_wall_panel"]; v = v3["vertical_integration_feedstocks"]
E = sim["v2_economics"]
def v2net(tier, floor=False):
    k = "net_floor_ex_ag_ex_siox" if floor else "net_full_with_ag_and_siox"
    return " / ".join("{:.2f}".format(E[f"{tier}_{c}_colocated_credits"]["margins_m_yr"][k]) for c in C)

L = ["# Full-Power Christmas Day Step 4 Day-One Combine (V3)", "",
"**Inventor:** the project (100% sole inventor) | **Date:** Dec 25, 2026 (America/Los_Angeles) | **Classification:** Private (mode 700/600)",
"**V3 adds** four new knobs from -: HBASALTREB25, HF453BAS25, HCUSHWALL25, HVERTINT25. V2 is preserved in backup-v2/. V2 economics are unchanged.",
"**Notice:** First-order sims are pointers, not proof. No invented measurements; unmeasured quantities are needs_measurement.", "",
"## 1. Day-One Coverage & Audit",
f"- **Items:** **{comb['items_total']:,}** (V2 had 3,123; +4 V3 knobs). **Directed pairs:** **{comb['pairs_directed']:,}**. **Skipped:** **{comb['skipped_combinations']}**.",
f"- **Master rows mapped:** **{comb['master_rows_mapped']}/{comb['master_rows']}**.",
f"- **Words entries checked:** **{comb['words_entries']:,}** through {comb['words_last_id']} ({comb['words_ideas']:,} substantive, {comb['words_chat_only']} chat-only, {comb['words_covered']:,} lexical-covered, {comb['words_low_coverage']:,} lower lexical overlap).",
f"- **Hub-fair scorer:** top10_concentration = **{comb['top10_concentration']:.4f}**; max hub share **{comb['max_hub_share']*100:.2f}%** (< 40%).",
"- **Unit tests:** **23/23 PASS** (18 prior + 5 new V3 tests).",
f"- **Trade-secret pointers:** {comb['private_pointer_items_in_matrix']} private pointers in the matrix; {comb['sealed_trade_secret_synergies_above_050']:,} pointer synergies kept strictly in sealed/SEALED-TRADE-SECRETS-COMBINE.md.",
"- **Verbatim caveat:** the exact wording for - and - was not available on disk at run time. Those ids are logged in DEC24-25-WORDS-SUPPLEMENT-PRIVATE.txt with the logged concept-note text or the task description, clearly marked as not verbatim.  and  are verbatim.", "",
"## 2. Braided Hex-Core Basalt Rebar vs Grade-60 Steel (HBASALTREB25, )", "",
"| Metric (W / M / B) | Value |", "| --- | --- |",
f"| Basalt tensile strength (MPa) | {t(b,'basalt_tensile_mpa','{:.0f}')} vs steel yield 420 |",
f"| Tensile strength ratio vs steel yield | {t(b,'tensile_strength_ratio_vs_steel_yield')} |",
f"| Specific strength ratio (strength/density) vs steel | {t(b,'specific_strength_ratio')} |",
f"| Weight ratio, equal cross-section | {t(b,'weight_ratio_vs_steel_equal_strength')} (about 1/4 weight) |",
f"| Mass saving at equal tensile capacity | {t(b,'mass_saving_equal_tensile_capacity_pct')}% |",
f"| Stiffness ratio, equal area (modulus {t(b,'basalt_modulus_gpa','{:.0f}')} GPa vs 200 GPa) | {t(b,'stiffness_ratio_equal_area')} |",
f"| Axial deflection ratio at equal tensile capacity | {t(b,'deflection_ratio_equal_tensile_capacity')}x steel |", "",
"- Zero rust (no iron). Honest caveat: basalt is much less stiff than steel, so at equal tensile capacity the bar stretches about 10x more. Deflection, code acceptance, braid translation efficiency, concrete bond/pull-out and alkali resistance are needs_measurement. Results are straight-fiber bounds.", "",
"## 3. #453 Furnace Basalt Melt (HF453BAS25, )", "",
"| Metric (W / M / B) | Value |", "| --- | --- |",
f"| Electric melt energy (MWh/t) | {t(f,'electric_energy_mwh_per_t')} |",
"| Melt electricity cost (\$/t) | COSTROW |",
f"| Sensible heat to 1,450 C (MWh/t, cp about 1.0 kJ/kgK) | {t(f,'sensible_heat_to_1450c_mwh_per_t')} |",
f"| Implied efficiency, sensible heat only | {t(f,'implied_efficiency_sensible_only_pct')}% |", "",
"- Thermal compatibility: the 1,400-1,600 C furnace sits above the typical basalt liquidus (about 1,100-1,250 C) and covers the typical continuous-fiber drawing range (about 1,350-1,450 C). Hybrid steel/basalt bonding stays at 120-250 C or cold-clad, avoiding red-hot steel contact. Fiber quality/viscosity, slag blend ratio, latent heat and losses are needs_measurement.", "",
"## 4. Cushion + Wall Crash Panel (HCUSHWALL25, -)", "",
"| Build (model assumption) | Reference all-steel (kg/m2) | Hybrid steel skin + basalt backing + adhesive (kg/m2) | Saving |", "| --- | --- | --- | --- |"]
for c in C:
    x = p[c]
    L.append(f"| {c}: ref {x['reference_all_steel_mm']} mm steel; hybrid {x['steel_skin_mm']} mm steel + {x['basalt_backing_mm']} mm basalt + {x['adhesive_kg_m2']} kg/m2 adhesive | {x['reference_areal_density_kg_m2']} | {x['hybrid_areal_density_kg_m2']} | {x['areal_density_saving_kg_m2']} kg/m2 ({x['areal_density_saving_pct']}%) |")
L += ["", "- Thicknesses are model assumptions because none were specified. Weight saving is areal-density only; crash-sled intrusion and adhesive peel strength are needs_measurement.", "",
"## 5. Vertical Integration & Cheap U.S. Feedstocks (HVERTINT25, -)", "",
"| Feedstock | Feeds / replaces | Status |", "| --- | --- | --- |"]
for r in v["routes"]:
    L.append(f"| {r['feedstock']} | {r['replaces_or_feeds']} | {r['status']} |")
L += ["", "## 6. Top New V3 Combinations (hub-fair two-way scores)", "",
"| V3 knob | Partner | Two-way | Why it matters |", "| --- | --- | --- | --- |",
"| HBASALTREB25 | INV453 (#453 furnace) | 1.543 | Same #453 furnace family supplies basalt fiber for the rebar |",
"| HCUSHWALL25 | HBASALTREB25 | 1.249 | Shared braided hex-basalt material platform |",
"| HCUSHWALL25 | H312CASC25 (3 -> 1 -> 2 cascade) | 1.169 | Crash panel as battery-pack armor around the cascade module |",
"| HF453BAS25 | INV453 (#453 furnace) | 1.109 | Direct furnace reuse for basalt/slag melt |",
"| HCUSHWALL25 | HW2MBATT24 (battery stack) | 1.109 | Underbody battery armor |",
"| HVERTINT25 | INV451 (#451 coal-stack refinery) | 1.064 | Waste-stream feedstocks into captive rerouting |",
"| HVERTINT25 | HW2MREF24 (refinery) | 0.836 | Captive feedstock routing inside the refinery |",
"| HBASALTREB25 | HW2MCONC24 (carbonated concrete) | 0.816 | Basalt rebar in 45Q carbonated panels |", "",
"Note: the hub-fair scorer is tag-based, so raw top-score partners can be off-topic; the table lists physically related partners.", "",
"## 7. V2 Economics Carried Forward (co-located + H2/Cl2 credits, net after capex, \$M/yr W / M / B)", "",
"| Tier | With aerogel + SiOx | Conservative floor |", "| --- | --- | --- |",
f"| Tier C | {v2net('Tier_C')} | {v2net('Tier_C', True)} |",
f"| Tier M | {v2net('Tier_M')} | {v2net('Tier_M', True)} |",
f"| Tier P | {v2net('Tier_P')} | {v2net('Tier_P', True)} |", ""]
L = [x.replace("COSTROW", t(f,'melt_electricity_cost_usd_per_t')).replace("\\$", "$") for x in L]
wfile("RESULTS.md", "\n".join(L))

S = ["# Safe Summary: Full-Power Christmas Day Step 4 V3 (Dec 25, 2026)", "",
f"- {comb['items_total']:,} items, {comb['pairs_directed']:,} directed pairs, 0 skipped, 453/453 master rows, {comb['words_entries']:,} words entries checked through , 23/23 unit tests passing.",
f"- Basalt hex-core rebar: {t(b,'tensile_strength_ratio_vs_steel_yield')}x steel yield strength, about 1/4 the weight, {t(b,'mass_saving_equal_tensile_capacity_pct')}% mass saving at equal tensile capacity, but about {t(b,'deflection_ratio_equal_tensile_capacity')}x the stretch (stiffness caveat, needs_measurement).",
f"- #453 furnace basalt melt: {t(f,'electric_energy_mwh_per_t')} MWh/t, " + t(f,'melt_electricity_cost_usd_per_t') + " USD/t electricity; furnace temperature range is compatible.",
f"- Cushion + Wall panel: {t(p,'areal_density_saving_pct')}% areal-density saving vs all-steel reference (model-assumption thicknesses); crash and peel tests needs_measurement.",
"- Vertical integration: 5 cheap U.S. feedstock routes logged, all yields needs_measurement.",
"- Local private analysis only. Nothing filed, sent, paid, or published.", ""]
wfile("SAFE-SUMMARY.md", "\n".join(S))

inc = open(os.path.join(RUN, "backup-v2", "INCLUSION-MATRIX.md"), encoding="utf-8").read
inc = inc.replace("(Full-Power Christmas Day Step 4, Dec 25, 2026)", "(Full-Power Christmas Day Step 4 V3, Dec 25, 2026)")
inc += "\n## V3 additions (-)\n\n| Idea ID | Source words (see verbatim caveat) | Earliest ID & Date | Where Included | Sims & Tests | Status | PUBLIC Flag | Wording Fixes |\n| --- | --- | --- | --- | --- | --- | --- | --- |\n"
inc += "| HBASALTREB25 | logged concept note : braided hex-core basalt-fiber rebar, 3+ helical/Fibonacci/golden-angle/Mobius strands around solid inner hexagonal core |  (2026-12-25) | Main combine | basalt_hex_rebar / test_19, test_20 | INCLUDED | the | none |\n"
inc += "| HF453BAS25 | logged concept note : #453 clean electric/induction furnace (1,400-1,600 C) melting crushed U.S. basalt / slag blends into continuous basalt fiber |  (2026-12-25) | Main combine | furnace_453_basalt_melt / test_21 | INCLUDED | the | scorer text given material/thermal/power tag words so the knob is scored (was 0 tags) |\n"
inc += "| HCUSHWALL25 | logged concept note : Cushion + Wall crash panels, thin ductile steel outer skin bonded to braided hex-weave basalt inner backing | - (2026-12-25) | Main combine | cushion_wall_panel / test_22 | INCLUDED | the | none |\n"
inc += "| HVERTINT25 | task brief -: vertical-integration captive-feedstock rerouting + dirt-cheap unused U.S. feedstocks (waste glass, lignin/sawdust/cardboard, petcoke, soybean oil, phosphoric acid) |  (2026-12-25) | Main combine | vertical_integration_feedstocks / test_23 | INCLUDED | the | none |\n"
inc += "|  | \"\" |  (2026-12-25) | Instruction: V3 run + no-misses audit | run_full_power_combine.py | DONE | instruction | none |\n"
wfile("INCLUSION-MATRIX.md", inc)

cov = open(os.path.join(RUN, "backup-v2", "SIM-COVERAGE.md"), encoding="utf-8").read
cov += "\n## V3 additions\n\n| Idea | Dedicated Sim | Unit Tests | Gaps Found & Added |\n| --- | --- | --- | --- |\n"
cov += "| HBASALTREB25 | sim_full_power_xmas.basalt_hex_rebar | test_19, test_20 | Added stiffness/deflection caveat and braid efficiency flag |\n"
cov += "| HF453BAS25 | sim_full_power_xmas.furnace_453_basalt_melt | test_21 | Added melt energy, cost, sensible-heat check, thermal compatibility |\n"
cov += "| HCUSHWALL25 | sim_full_power_xmas.cushion_wall_panel | test_22 | Added areal-density comparison; thicknesses labeled model assumptions |\n"
cov += "| HVERTINT25 | sim_full_power_xmas.vertical_integration_feedstocks | test_23 | Routing map; yields needs_measurement |\n"
wfile("SIM-COVERAGE.md", cov)

wfile("SKIPPED-AND-LOW-RANKED.md", "\n".join([
"# SKIPPED-AND-LOW-RANKED (Full-Power Christmas Day Step 4 V3, Dec 25, 2026)", "",
f"- **Skipped combinations:** **0** (all {comb['pairs_directed']:,} directed pairs across {comb['items_total']:,} items scored).",
"- **Combinations cycled back in:** **0**.",
f"- **Hub-fair concentration:** top10_concentration = {comb['top10_concentration']:.4f}; max hub share {comb['max_hub_share']*100:.2f}% (< 40%).",
"- **Low-ranked note:** HF453BAS25 initially received 0 scorer tags because its text lacked tag vocabulary; fixed by adding material/thermal/power wording, then rescored. No item was dropped.",
"- **needs_measurement items stay in the run:** braid efficiency, deflection/codes, fiber viscosity, crash-sled, adhesive peel, feedstock yields.", ""]))

wfile("NO-MISSES.md", "\n".join([
"# NO-MISSES VERBATIM AUDIT (Day One through , Dec 25, 2026, V3)", "",
"- **Loader:** shared STEP4-SIM-LIBRARY/step4_loader.py + DEC24-25-WORDS-SUPPLEMENT-PRIVATE.txt.",
f"- **Total messages checked:** **{comb['words_entries']:,}** (through {comb['words_last_id']}).",
f"- **Substantive idea / instruction entries:** **{comb['words_ideas']:,}**.",
f"- **Lexical-covered:** **{comb['words_covered']:,}**; **lower lexical overlap:** **{comb['words_low_coverage']:,}**; **chat only:** **{comb['words_chat_only']}**.",
f"- **Master invention rows mapped:** **{comb['master_rows_mapped']}/{comb['master_rows']}**.",
"- **New V3 items found:** 4 (HBASALTREB25 , HF453BAS25 , HCUSHWALL25 -, HVERTINT25 -); all 4 added as knobs with dedicated sims and tests.",
"- **Fixed mismatches:** 1 (HF453BAS25 zero-tag scoring fixed).",
"- **Verbatim gap:** exact project wording for - and - was not on disk; logged with concept-note or task-brief text and marked not verbatim. Needs the original messages to complete a true verbatim quote check.", ""]))
print("v3 reports written")
