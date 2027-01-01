#!/usr/bin/env python3
import os, json, re, html, shutil
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/step4-full-power-christmas-2026-12-25"
def wfile(rel, text):
    text = text.replace("\u2014", " - ").replace("\u2013", "-")
    p = os.path.join(RUN, rel); open(p, "w", encoding="utf-8").write(text); os.chmod(p, 0o600)
sim = json.load(open(RUN + "/step4/SIM-RESULTS.json"))
comb = json.load(open(RUN + "/step4/COMBINE-RESULTS.json"))
fam = json.load(open("/tmp/v5fam.json"))
h = sim["v4_rebar_upgrades"]["steel_basalt_hybrid_rebar"]
p = sim["v4_rebar_upgrades"]["pretensioned_basalt_rebar"]
w = sim["v5_mobility_stack"]["wheel_well_subsystem"]
b = sim["v5_mobility_stack"]["ball_socket_drive_joint"]
d = sim["v5_mobility_stack"]["base_bleed_rear_wake"]
cush = sim["v3_new_items"]["cushion_wall_panel"]
uns = sim["unsprung_mass_comparison"]
casc = sim["super_battery_3_1_2_cascade"]
v2 = sim["v2_economics"]
C = ("worst", "middle", "best")
def t(dd, k): return " / ".join(str(dd[c][k]) for c in C)
def pct(dd, k): return " / ".join(f"{dd[c][k]*100:.1f}" for c in C)
def net(tier, scen): return " / ".join(str(v2[f"{tier}_{c}_{scen}"]["margins_m_yr"]["net_full_with_ag_and_siox"]) for c in C)
def netf(tier, scen): return " / ".join(str(v2[f"{tier}_{c}_{scen}"]["margins_m_yr"]["net_floor_ex_ag_ex_siox"]) for c in C)
tout = open(RUN + "/step4/TEST-OUTPUT.txt").read()
m = re.search(r"Ran (\d+) tests", tout); ntests = int(m.group(1)); passed = "OK" in tout.splitlines()[-1] or tout.rstrip().endswith("OK")
casc_keys = [k for k in casc["middle"].keys()]
casc_ed = " / ".join(str(casc[c]["combined_3_1_2_system"]["effective_system_wh_kg"]) for c in C)

L = ["# Full-Power Christmas Day Step 4 Day-One Super-Combine (V5 Master)", "",
"**Inventor:** the project (100% sole inventor) | **Date:** Dec 25, 2026 (America/Los_Angeles) | **Classification:** Private (mode 700/600)",
"**V5 adds** the Dec 25 mobility additions: HWELLSUB25 (), HBALLJNT25 (, ), HBASEBLEED25 (), and the unified Dec 24-25 hybrid and Tier C / Tier M / Tier P master package map (). V4 is preserved in backup-v4/.",
"**Notice:** First-order sims are pointers, not proof. Unmeasured quantities are needs_measurement. Nothing here is filed.", "",
"## 1. Coverage",
f"- **Items:** **{comb['items_total']:,}**. **Directed pairs:** **{comb['pairs_directed']:,}**. **Skipped:** **{comb['skipped_combinations']}**. **Master rows:** **{comb['master_rows_mapped']}/{comb['master_rows']}**.",
f"- **Words entries checked:** **{comb['words_entries']:,}**, last id {comb['words_last_id']} (substantive {comb['words_ideas']:,}; lexical-covered {comb['words_covered']:,}; lower overlap {comb['words_low_coverage']:,}; chat only {comb['words_chat_only']}).",
f"- **Hub-fair scorer:** top10_concentration = **{comb['top10_concentration']:.4f}**; max hub share **{comb['max_hub_share']*100:.2f}%**.",
f"- **Unit tests:** **{ntests}/{ntests} PASS** (25 prior + 3 new V5 tests)." if passed else f"- **Unit tests:** FAILURES, see TEST-OUTPUT.txt.",
f"- **Private pointers:** {comb['private_pointer_items_in_matrix']} trade-secret/private pointer items isolated in sealed/SEALED-TRADE-SECRETS-COMBINE.md.",
"- **Verbatim log:** , ,  were already logged verbatim.  appended verbatim from the owner message relayed with this request.  verbatim text was not on disk; it is logged as a marked non-verbatim concept note from the task brief.", "",
"## 2. Modular Wheel-Well Subsystem (HWELLSUB25, )", "",
"Model vehicle 1,800 kg. Recapture counted only while braking; delivered through the #264 cable/mini routing to the battery. Cases worst / middle / best.", "",
"| Metric | Value |", "| --- | --- |",
f"| Speed (km/h) | {t(w,'speed_kmh')} |",
f"| Kinetic energy (kJ) | {t(w,'kinetic_energy_kj')} |",
f"| Braking energy (kJ) | {t(w,'braking_energy_kj')} |",
f"| Regen to battery (kJ) | {t(w,'regen_to_battery_kj')} |",
f"| Waste-heat recovery from remaining brake heat (kJ) | {t(w,'waste_heat_teg_kj')} |",
f"| Delivered via #264 routing (kJ) | {t(w,'delivered_via_264_cable_kj')} |",
f"| Recapture as share of braking energy | {pct(w,'recapture_fraction_of_braking_energy')}% |",
f"| Recapture as share of kinetic energy | {pct(w,'recapture_fraction_of_kinetic_energy')}% |",
"| Cruise net recapture | 0 or less (generator drag is at least the power made) |", "",
"- Strict check: recapture stays below 100% of braking energy in every case (59.4% / 70.1% / 80.8%). No cruise harvesting is counted. #272 expandable foam expansion and fire rating, and cooling-channel airflow and fan drag, are needs_measurement. Efficiencies are model assumptions.", "",
"## 3. Ball-and-Socket / Spherical CV Drive Joint (HBALLJNT25, , )", "",
"| Metric | Value |", "| --- | --- |",
f"| Articulation envelope (deg) | {t(b,'articulation_envelope_deg')} |",
f"| Latch count x diameter (mm) | " + " / ".join(f"{b[c]['latch_count']} x {b[c]['latch_diameter_mm']:.0f}" for c in C) + " |",
f"| Latch torque capacity (Nm) | {t(b,'latch_torque_capacity_nm')} |",
f"| Capacity / peak wheel torque (3,105 Nm) | {t(b,'latch_capacity_over_peak_torque')}x |", "",
"- Honest note: with the assumed small latches, the worst and middle cases carry only 0.25x and 0.91x of peak wheel torque; only the best case (6 latches x 10 mm) clears it at 3.04x. Latch size must be set by torque testing (needs_measurement). Optional magnetic regen/direct-drive gain is needs_measurement.", "",
"| Platform | Traction choice | Note |", "| --- | --- | --- |",
]
for s_ in b["platform_traction_split"]:
    L.append(f"| {s_['platform']} | {s_['traction']} | {s_['typical_rolling_resistance']}; {s_['status']} |")
L += ["",
"## 4. Rear-Wake Base-Bleed Cooling Exhaust (HBASEBLEED25, )", "",
"| Metric | Value |", "| --- | --- |",
f"| Base drag share of total drag | {pct(d,'base_drag_share_of_total_drag')}% |",
f"| Fraction of base drag removed | {pct(d,'fraction_of_base_drag_removed')}% |",
f"| Gross total drag cut | {t(d,'gross_total_drag_cut_pct')}% |",
f"| Duct and exit penalty | {t(d,'duct_and_exit_penalty_pct')}% |",
f"| Net total drag cut | {t(d,'net_total_drag_cut_pct')}% |", "",
"- Honest bound: gross 1.0% / 2.0% / 3.3%, net 0.8% / 1.8% / 3.0% after a small duct penalty. Exact CFD and the cooling flow actually available are needs_measurement.", "",
"## 5. Unified Dec 24-25 Hybrid & Tier C / Tier M / Tier P Master Package Table", "",
"Four families from Dec 24-25: (1) Waste-to-Mobility Refinery, (2) 3 -> 1 -> 2 Super-Battery Cascade, (3) Hex-Lock / Double-Donut / Modular Wheel-Well / Silica-Nanoclay Tire Mobility Stack, (4) #453 Steel-Core Basalt Hybrid Rebar + Cushion & Wall Crash Armor. Each tier holds several options.", "",
"| Family | Tier C (commercial) | Tier M (middle / military) | Tier P (private / top-end) |",
"| --- | --- | --- | --- |",
f"| 1. Refinery | Standalone commercial plant; co-located with #451/#453; H2 heat offset + Cl2 credit. Co-located + credits net after capex {net('Tier_C','colocated_credits')} $M/yr (W/M/B) | Higher-margin middle plant with SiOx/aerogel value. Co-located + credits net {net('Tier_M','colocated_credits')} $M/yr; floor ex-SiOx/aerogel {netf('Tier_M','colocated_credits')} | Top-end plant, commodity ethylene unit removed. Co-located + credits net {net('Tier_P','colocated_credits')} $M/yr; floor {netf('Tier_P','colocated_credits')} |",
f"| 2. 3 -> 1 -> 2 Super-Battery Cascade | Stage 1 Al-S rechargeable pack for cars; cascade system energy density {casc_ed} Wh/kg (W/M/B) | Stage 1 + Stage 3 SOFC waste-heat jacket for fleet/depot duty; depot Megapacks | Full 3 -> 1 -> 2: SOFC heat + Al-S + depot-swappable Al-Air cassettes for heavy trucks, ships, aircraft |",
f"| 3. Mobility stack | Hex-lock hub + silica-nanoclay tires + quick-click wheel-well; unsprung saving {t(uns,'saved_kg_4wheels')} kg per 4 wheels | Adds inboard double-donut per-wheel drive, ball-and-socket joint with latches, wheel-well cooling channels + #264 cable routing, braking-only recapture | Full stack: double-donut + ball-and-socket joint with optional magnetic direct drive, #272 expandable safety foams, rear-wake base-bleed exhaust; tracks option for off-road/heavy craft, ball wheels for slow robots |",
f"| 4. #453 rebar + crash armor | Steel-core basalt hybrid rebar (E_eff {t(h,'E_eff_gpa')} GPa) for code-friendly stiffness in 45Q carbonated concrete | Hybrid rebar + resin pre-tensioned basalt option (pre-strain {t(p,'pretension_strain_pct')}%) | Hybrid rebar + pre-tensioned basalt + Cushion & Wall crash panels (areal-density saving {t(cush,'areal_density_saving_pct')}%) for vehicle armor |",
"| Hybrid package | Commercial EV + building package: Tier C refinery feedstocks, Al-S pack, hex-lock + silica-nanoclay tires, hybrid rebar | Fleet/defense package: Tier M refinery, SOFC-heated Al-S, double-donut + wheel-well subsystem, hybrid/pre-tensioned rebar | Top package: Tier P refinery, full cascade, full mobility stack with base bleed and foams, rebar + Cushion & Wall armor |", "",
"- Package rows are an organizing map for future provisional filing prep, not a filing and not a measured performance claim.", "",
"## 6. Top V5 Cross-Portfolio Combos (hub-fair two-way scores)", "",
"| Two-way | V5 knob | Partner |", "| --- | --- | --- |"]
seen=set()
for x in fam["v5_family_pairs"]:
    key=(x["a"],x["b"])
    if key in seen or (x["b"],x["a"]) in seen: continue
    seen.add(key)
    L.append(f"| {x['two_way']:.3f} | {x['a']} | {x['b']} |")
    if len(seen) >= 14: break
L += ["", "Top scored master-row partners per V5 knob:", ""]
for a in ("HWELLSUB25","HBALLJNT25","HBASEBLEED25"):
    L.append(f"- **{a}:** " + "; ".join(f"{x['id']} ({x['two_way']:.3f})" for x in comb["master_row_partners_top25"][a][:5]))
L += ["", "- Scorer note: scores are tag/lexical similarity, so broad energy and retrofit rows rank high. The engineering pairings project named (#264 cable, #272 foams, hex-lock, double-donut, tires, base bleed) are carried in the package table above even where their lexical score is lower.", "",
"## 7. Carried Forward", "",
f"- V4 rebar: hybrid E_eff {t(h,'E_eff_gpa')} GPa; pre-tension offsets {t(p,'service_strain_offset_pct')}% of a 420 MPa service stress.",
"- HRUBBEROFF25 ( rubber option) remains in the matrix, needs_sim.",
"-  (\"\") is logged; no specific fix was named in it, so no new knob was created from it.", ""]
wfile("RESULTS.md", "\n".join(L))

S = ["# Safe Summary: Full-Power Christmas Day Step 4 V5 Master (Dec 25, 2026)", "",
f"- {comb['items_total']:,} items, {comb['pairs_directed']:,} directed pairs, 0 skipped, {comb['master_rows_mapped']}/{comb['master_rows']} master rows, {ntests}/{ntests} unit tests passing. Hub-fair top10 concentration {comb['top10_concentration']:.4f}; max hub share {comb['max_hub_share']*100:.2f}%.",
f"- Wheel-well subsystem: braking-only recapture {pct(w,'recapture_fraction_of_braking_energy')}% of braking energy (W/M/B), strictly below 100%; cruise net 0 or less.",
f"- Ball-and-socket joint: latch capacity {t(b,'latch_capacity_over_peak_torque')}x peak wheel torque; platform split tires / ball wheels / tracks.",
f"- Base-bleed rear exhaust: net drag cut {t(d,'net_total_drag_cut_pct')}% (gross {t(d,'gross_total_drag_cut_pct')}%); CFD needs_measurement.", "",
"## Unified Dec 24-25 Hybrid & Tier C / Tier M / Tier P Master Package Table", ""]
i0 = L.index("## 5. Unified Dec 24-25 Hybrid & Tier C / Tier M / Tier P Master Package Table")
i1 = L.index("## 6. Top V5 Cross-Portfolio Combos (hub-fair two-way scores)")
S += L[i0+2:i1]
S += ["- Local private analysis only. Nothing filed, sent, paid, or published.", ""]
wfile("SAFE-SUMMARY.md", "\n".join(S))

wfile("SIM-COVERAGE.md", "\n".join([
"# SIM-COVERAGE (Full-Power Christmas Day Step 4 V5 Master, Dec 25, 2026)", "",
"| Idea / Group | Dedicated Sim Function | Unit Tests | Gaps Found & Added |", "| --- | --- | --- | --- |",
"| H312CASC25, HALSCL25, HALAIRSW25 | super_battery_cascade() | test_02, test_06..test_10, test_12 | Thermal jacket, Cl2 loop, H2 recapture, honest Al-Air RT |",
"| HNETMARG25, HW2MREF24, HW2MBATT24, HW2MCONC24, HW2MTIRE24 | run_tier(), run_tier_v2() | test_01..test_05, test_13..test_18 | Full opex/capex, H2/Cl2 credits, co-location, Tier P ethylene removal |",
"| HHEXLOCK25, HDBLDONUT25, HW2MHUB24 | mechanical_hex_vs_spline() | test_11 | Hex vs spline stress, unsprung mass |",
"| HBASALTREB25, HF453BAS25, HCUSHWALL25, HVERTINT25 | basalt_hex_rebar(), furnace_453_basalt_melt(), cushion_wall_panel(), vertical_integration_feedstocks() | test_19..test_23 | Stiffness caveat, melt energy, areal density, feedstock routes |",
"| HSTLHYBREB25, HPRETENSBAS25 | steel_basalt_hybrid_rebar(), pretensioned_basalt_rebar() | test_24, test_25 | Rule of mixtures, pre-tension offset |",
"| HWELLSUB25 | wheel_well_subsystem() | test_26 | Braking-only recapture strictly below 100%; cruise net <= 0 |",
"| HBALLJNT25 | ball_socket_drive_joint() | test_27 | Latch capacity vs peak torque; platform traction split |",
"| HBASEBLEED25 | base_bleed_rear_wake() | test_28 | Base-bleed drag-cut bound with duct penalty |",
"| HRUBBEROFF25 | none yet | none | needs_sim |",
"| INV001-INV453 + private pointers (90) | run_full_power_combine.py (step4_scorer.hub_fair_scores) | full matrix, 0 skipped | Sealed cross-match table |", ""]))

wfile("INCLUSION-MATRIX.md", "\n".join([
"# INCLUSION MATRIX (Full-Power Christmas Day Step 4 V5 Master, Dec 25, 2026)", "",
"| Item | Source | In matrix | Dedicated sim | Notes |", "| --- | --- | --- | --- | --- |",
"| H312CASC25, HALSCL25, HALAIRSW25 | - | yes | yes | 3 -> 1 -> 2 cascade |",
"| HNETMARG25, HW2MREF24, HW2MBATT24, HW2MCONC24, HW2MTIRE24 | - | yes | yes | Refinery tiers |",
"| HHEXLOCK25, HDBLDONUT25, HW2MHUB24 | ,  | yes | yes | Mobility stack |",
"| HBASALTREB25, HF453BAS25, HCUSHWALL25, HVERTINT25 | - | yes | yes | V3 |",
"| HSTLHYBREB25, HPRETENSBAS25 | - | yes | yes | V4 |",
"| HRUBBEROFF25 |  | yes | no (needs_sim) | Rubber option |",
"| HWELLSUB25 |  | yes | yes | V5 wheel-well subsystem |",
"| HBALLJNT25 | ,  | yes | yes | V5 ball-and-socket joint |",
"| HBASEBLEED25 |  | yes | yes | V5 base-bleed exhaust |",
"|  honest-note fix |  | logged | n/a | No specific fix named |",
"| Master rows INV001-INV453 | master list | yes | n/a | 453/453 mapped |",
"| Private/trade-secret pointers | vault | yes (pointers) | n/a | 90, sealed only |", ""]))

wfile("SKIPPED-AND-LOW-RANKED.md", "\n".join([
"# SKIPPED-AND-LOW-RANKED (Full-Power Christmas Day Step 4 V5 Master, Dec 25, 2026)", "",
f"- **Skipped combinations:** **0** (all {comb['pairs_directed']:,} directed pairs across {comb['items_total']:,} items scored).",
"- **Combinations cycled back in:** **0**.",
f"- **Hub-fair concentration:** top10_concentration = {comb['top10_concentration']:.4f}; max hub share {comb['max_hub_share']*100:.2f}% (< 40%).",
f"- **V5 knob tag counts:** HWELLSUB25 {fam['tag_counts']['HWELLSUB25']}, HBALLJNT25 {fam['tag_counts']['HBALLJNT25']}, HBASEBLEED25 {fam['tag_counts']['HBASEBLEED25']}; none scored zero.",
"- **Low-ranked note:** lexical scores rank broad energy/retrofit rows above some engineering pairings project named; those pairings are kept in the package table. No item was dropped.",
"- **needs_measurement items stay in the run:** foam expansion, cooling airflow, latch fatigue, magnetic drive gain, base-bleed CFD, rubber option.", ""]))

wfile("NO-MISSES.md", "\n".join([
"# NO-MISSES VERBATIM AUDIT (Day One through , Dec 25, 2026, V5 Master)", "",
"- **Loader:** shared STEP4-SIM-LIBRARY/step4_loader.py + DEC24-25-WORDS-SUPPLEMENT-PRIVATE.txt.",
f"- **Total messages checked:** **{comb['words_entries']:,}** (through {comb['words_last_id']}).",
f"- **Substantive idea / instruction entries:** **{comb['words_ideas']:,}**.",
f"- **Lexical-covered:** **{comb['words_covered']:,}**; **lower lexical overlap:** **{comb['words_low_coverage']:,}**; **chat only:** **{comb['words_chat_only']}**.",
f"- **Master invention rows mapped:** **{comb['master_rows_mapped']}/{comb['master_rows']}**.",
"- **New V5 items found:** 3 (HWELLSUB25 , HBALLJNT25 /, HBASEBLEED25 ); all added as knobs with dedicated sims and tests.",
"- **-:** logged verbatim before this run. **:** appended verbatim from the owner message relayed with the V5 request.",
"- **Verbatim gaps:**  verbatim text not on disk (logged as marked concept note). Earlier gap remains: exact wording for - and - was not on disk; logged with concept-note or task-brief text and marked not verbatim.", ""]))

def fmt(x): return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(x))
out=[]; in_ul=False; in_table=False
for line in open(RUN + "/RESULTS.md", encoding="utf-8").read().splitlines():
    s=line.strip()
    if s.startswith("|") and s.endswith("|"):
        if in_ul: out.append("</ul>"); in_ul=False
        cells=[c.strip() for c in s[1:-1].split("|")]
        if all(set(c)<=set("-: ") for c in cells): continue
        if not in_table:
            out.append("<table><thead><tr>"+"".join(f"<th>{fmt(c)}</th>" for c in cells)+"</tr></thead><tbody>"); in_table=True
        else: out.append("<tr>"+"".join(f"<td>{fmt(c)}</td>" for c in cells)+"</tr>")
        continue
    if in_table: out.append("</tbody></table>"); in_table=False
    if s.startswith("# "): out.append(f"<h1>{fmt(s[2:])}</h1>")
    elif s.startswith("## "): out.append(f"<h2>{fmt(s[3:])}</h2>")
    elif s.startswith("- "):
        if not in_ul: out.append("<ul>"); in_ul=True
        out.append(f"<li>{fmt(s[2:])}</li>")
    elif s=="":
        if in_ul: out.append("</ul>"); in_ul=False
    else:
        if in_ul: out.append("</ul>"); in_ul=False
        out.append(f"<p>{fmt(s)}</p>")
if in_table: out.append("</tbody></table>")
if in_ul: out.append("</ul>")
doc=('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><title>Full-Power Christmas Step 4 V5 Master</title>'
 '<style>@page { size: letter landscape; margin: 0.42in; } body { font-family: -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 8.8pt; line-height: 1.34; } '
 'h1 { font-size: 14pt; color: #0f2942; border-bottom: 2px solid #0f2942; } h2 { font-size: 11pt; color: #16426b; } '
 'table { border-collapse: collapse; width: 100%; margin: 4px 0 7px 0; font-size: 8pt; } th, td { border: 1px solid #cbd5e1; padding: 3px 5px; text-align: left; } th { background: #f1f5f9; }</style></head><body>'
 + "\n".join(out) + "</body></html>\n")
wfile("step4/results-v5.html", doc)
print("v5 reports written", ntests, passed)
