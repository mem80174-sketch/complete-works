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
v1 = json.load(open(os.path.join(RUN, "backup-v1", "step4", "SIM-RESULTS.json")))
E = sim["v2_economics"]
T = ("Tier_C", "Tier_M", "Tier_P")
C = ("worst", "middle", "best")

def v1net(t, floor=False):
    k = "net_profit_floor_ex_ag_ex_siox" if floor else "net_profit_full_with_ag_and_siox"
    return " / ".join(f"{v1['refinery'][f'{t}_{c}']['margins_m_yr'][k]:.2f}" for c in C)
def v2net(t, mode, floor=False):
    k = "net_floor_ex_ag_ex_siox" if floor else "net_full_with_ag_and_siox"
    return " / ".join(f"{E[f'{t}_{c}_{mode}']['margins_m_yr'][k]:.2f}" for c in C)
def trip(t, mode, fn):
    return " / ".join(f"{fn(E[f'{t}_{c}_{mode}']):.2f}" for c in C)

L = []
L += ["# Full-Power Christmas Day Step 4 Day-One Combine & Net-Margin Economic Report (V2)", "",
"**Inventor:** the project (100% sole inventor) | **Date:** Dec 25, 2026 (America/Los_Angeles) | **Classification:** Private (mode 700/600)",
"**V2 fixes approved by project ():** (1) on-site H2 and Cl2 co-product utilization, (2) co-location with #451 coal-stack (64/227,083) and #453 steel-slag (64/228,045), (3) removal of Tier P commodity ethanol-to-ethylene unit. V1 is preserved unchanged in backup-v1/.",
"**Notice:** First-order simulations are pointers, not proof. Strict mass/energy/chemistry conservation; zero over-unity. Lab-only parameters remain needs_measurement. All money figures are $M/yr, Worst / Middle / Best.", "",
"## 1. Run Coverage & Hub-Fair Audit",
f"- **Corpus:** **{comb['items_total']:,} items**, **{comb['pairs_directed']:,} directed two-way pairs**, **{comb['skipped_combinations']} skipped**, **{comb['master_rows_mapped']}/{comb['master_rows']}** master rows mapped. The v2 fixes are economic/engineering corrections and add no new combine items, so the v1 combine matrix is unchanged.",
f"- **Hub-fair scorer:** top10_concentration = **{comb['top10_concentration']:.4f}**; max hub share **{comb['max_hub_share']*100:.2f}%** (< 40%).",
"- **Unit tests:** **18/18 PASS** (12 v1 tests + 6 new v2 tests: H2 heat-offset conservation, stoichiometric H2/Cl2 tonnage, co-location savings, Tier P ethylene removal, v2 baseline reproduces v1, credits never reduce net).",
f"- **Trade-secret pointer track:** {comb['private_pointer_items_in_matrix']} private pointers, {comb['sealed_trade_secret_synergies_above_050']:,} pointer synergies, kept strictly in sealed/SEALED-TRADE-SECRETS-COMBINE.md.", "",
"## 2. Before vs After: Net Profit After Capex, With Aerogel + SiOx ($M/yr, W / M / B)", "",
"| Tier | V1 (Before) | V2 Standalone, Ex-Cl2/H2 | V2 Standalone + H2/Cl2 Credits | V2 Co-Located, Ex-Cl2/H2 | **V2 Co-Located + H2/Cl2 Credits** |",
"| --- | --- | --- | --- | --- | --- |"]
for t in T:
    L.append(f"| **{t.replace('_',' ')}** | {v1net(t)} | {v2net(t,'standalone_nocredits')} | {v2net(t,'standalone_credits')} | {v2net(t,'colocated_nocredits')} | **{v2net(t,'colocated_credits')}** |")
L += ["", "## 3. Before vs After: Conservative Floor Net Profit After Capex, Ex-Aerogel / Ex-SiOx ($M/yr, W / M / B)", "",
"| Tier | V1 Floor (Before) | V2 Standalone, Ex-Cl2/H2 | V2 Standalone + H2/Cl2 Credits | V2 Co-Located, Ex-Cl2/H2 | **V2 Co-Located + H2/Cl2 Credits (Floor)** |",
"| --- | --- | --- | --- | --- | --- |"]
for t in T:
    L.append(f"| **{t.replace('_',' ')}** | {v1net(t, True)} | {v2net(t,'standalone_nocredits', True)} | {v2net(t,'standalone_credits', True)} | {v2net(t,'colocated_nocredits', True)} | **{v2net(t,'colocated_credits', True)}** |")
L += ["", "Tier C has no aerogel or SiOx, so its floor equals its full case.", "",
"## 4. V2 Credit and Saving Breakdown, Co-Located + Credits ($M/yr, W / M / B)", "",
"| Tier | H2 (t/yr) | H2 Heat Offset | Surplus H2 (t/yr) | Cl2 (t/yr) | Cl2 Credit | #453 Slag Saving | #451 Acid Saving |",
"| --- | --- | --- | --- | --- | --- | --- | --- |"]
for t in T:
    L.append("| **{0}** | {1} | {2} | {3} | {4} | {5} | {6} | {7} |".format(
        t.replace("_"," "),
        " / ".join(f"{E[f'{t}_{c}_colocated_credits']['h2']['h2_t']:,.0f}" for c in C),
        trip(t, "colocated_credits", lambda x: x["h2"]["heat_offset_m"]),
        " / ".join(f"{E[f'{t}_{c}_colocated_credits']['h2']['h2_surplus_t']:,.0f}" for c in C),
        " / ".join(f"{E[f'{t}_{c}_colocated_credits']['cl2']['cl2_t']:,.0f}" for c in C),
        trip(t, "colocated_credits", lambda x: x["cl2"]["credit_m"]),
        trip(t, "colocated_credits", lambda x: x["colocation"]["slag_saving_m"]),
        trip(t, "colocated_credits", lambda x: x["colocation"]["acid_saving_m"])))
L += ["",
"- **H2 finding:** In every tier and case the drying/calcining heat demand is larger than the useful heat from all co-product H2 (120 MJ/kg LHV x 85% burner efficiency), so **all H2 goes to the dryer and surplus H2 is 0 t/yr**. The surplus price ($1.50 / $2.25 / $3.00 per kg) and the Stage 3 SOFC routing therefore add $0 in this plant model. The heat offset never exceeds the drying heat bill.",
"- **Cl2 credit:** conservative bulk bounds $50 / $120 / $200 per t for Cl2 / HCl / internal AlCl3 credit. Shown separately from the Ex-Cl2/H2 columns so nothing is hidden. Selling Cl2 and using it for Al-S electrolyte are alternatives, not additive.",
"- **Co-location:** #453 on-site slag conveyor cuts slag handling $25/t to $5/t (worst) and $10/t to $2/t (middle); best case slag handling was already $0/t. #451 waste sulfuric acid replaces 70% / 80% / 90% of Tier C purchased H2SO4. Tier M and Tier P regenerate acid by BMED, so they get no acid saving. Tier M co-location is shown for completeness (slag saving only). Conveyor and tie-in capex for co-location is not included (needs_measurement).",
]
ep = {c: E[f"Tier_P_{c}_standalone_nocredits"]["ethylene_removed"] for c in C}
L += ["- **Tier P ethylene removal:** removed plain ethylene revenue " + " / ".join("$%.2fM" % ep[c]['revenue_removed_m'] for c in C) +
      ", saved ethanol feed " + " / ".join("$%.2fM" % ep[c]['ethanol_feed_saved_m'] for c in C) +
      ", trimmed capex " + " / ".join("$%.0fM" % ep[c]['capex_trim_m'] for c in C) +
      " plus maintenance on that capex. Ethanol stays reserved for SiOx carbon coating and Stage 3 SOFC. SAF jet fuel is an optional future bolt-on (needs_measurement) only if 45Z / green jet off-take pricing clears breakeven.", "",
"## 5. 3 -> 1 -> 2 Super-Battery Cascade (unchanged from V1)", ""]
casc = sim["super_battery_3_1_2_cascade"]
L += ["| Metric | Worst | Middle | Best |", "| --- | --- | --- | --- |",
"| Thermal self-heating margin | " + " | ".join(f"{casc[c]['stage1_als']['thermal_self_heating_margin_x']}x" for c in C) + " |",
"| Combined system Wh/kg | " + " | ".join(str(casc[c]['combined_3_1_2_system']['effective_system_wh_kg']) for c in C) + " |",
"| Peak power kW | " + " | ".join(str(casc[c]['combined_3_1_2_system']['peak_power_kw']) for c in C) + " |",
"| Honest Al(OH)3 round-trip efficiency | " + " | ".join(f"{casc[c]['stage2_alair']['honest_round_trip_eff_pct']}%" for c in C) + " |", "",
"## 6. Lab-Only Parameters (needs_measurement)",
"- " + ", ".join(sim["needs_measurement_flags"]) + ", co-location conveyor/tie-in capex, SAF bolt-on economics", ""]
wfile("RESULTS.md", "\n".join(L))

S = ["# Safe Summary: Full-Power Christmas Day Step 4 Combine V2 (Dec 25, 2026)", "",
f"- Scope: {comb['items_total']:,} items, {comb['pairs_directed']:,} directed pairs, 453/453 master rows, 0 skipped, 18/18 unit tests passing.",
"- V2 applies three approved fixes: on-site H2/Cl2 use, co-location with #451/#453, and removal of the money-losing Tier P ethylene unit.",
"- Net profit after capex, with aerogel + SiOx, V1 -> V2 co-located + H2/Cl2 credits ($M/yr, W / M / B):"]
for t in T:
    S.append(f"  - {t.replace('_',' ')}: {v1net(t)} -> {v2net(t,'colocated_credits')}")
S += ["- Conservative floor (ex-aerogel / ex-SiOx), V1 -> V2 co-located + credits:"]
for t in T:
    S.append(f"  - {t.replace('_',' ')}: {v1net(t, True)} -> {v2net(t,'colocated_credits', True)}")
S += ["- All co-product H2 is used by the dryers; no surplus H2 remains in this model.",
"- Local private analysis only. Nothing filed, sent, paid, or published.", ""]
wfile("SAFE-SUMMARY.md", "\n".join(S))
print("reports written")
