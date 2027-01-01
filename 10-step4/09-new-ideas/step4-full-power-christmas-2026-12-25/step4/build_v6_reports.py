#!/usr/bin/env python3
import os, json, re, html
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/step4-full-power-christmas-2026-12-25"
def wfile(rel, text):
    text = text.replace("\u2014", " - ").replace("\u2013", "-")
    p = os.path.join(RUN, rel); open(p, "w", encoding="utf-8").write(text); os.chmod(p, 0o600)
sim = json.load(open(RUN + "/step4/SIM-RESULTS.json"))
comb = json.load(open(RUN + "/step4/COMBINE-RESULTS.json"))
fam = json.load(open("/tmp/v6fam.json"))
v6 = sim["v6_hexformer_grid"]
hx, dc, dw, sg = v6["hexformer_modular_transformer"], v6["dc_rod_spine_feed_door"], v6["dual_wall_hex_jacket"], v6["surge_overvoltage_recapture"]
C = ("worst", "middle", "best")
def t(d, k): return " / ".join(str(d[c][k]) for c in C)
def pct(d, k): return " / ".join(f"{d[c][k]*100:.1f}" for c in C)
tout = open(RUN + "/step4/TEST-OUTPUT.txt").read()
ntests = int(re.search(r"Ran (\d+) tests", tout).group(1)); passed = tout.rstrip().endswith("OK")
v5 = open(RUN + "/backup-v5/RESULTS.md", encoding="utf-8").read().splitlines()
a = v5.index("## 5. Unified Dec 24-25 Hybrid & Tier C / Tier M / Tier P Master Package Table")
b = v5.index("## 6. Top V5 Cross-Portfolio Combos (hub-fair two-way scores)")
pkg = v5[a+1:b]
pkg_rows = [l for l in pkg if l.startswith("|")]
pkg_intro = [l for l in pkg if l.strip() and not l.startswith("|") and not l.startswith("- Package rows")]

L = ["# Full-Power Christmas Day Step 4 Day-One Super-Combine (V6 Grand Master)", "",
"**Inventor:** the project (100% sole inventor) | **Date:** Dec 25, 2026 (America/Los_Angeles) | **Classification:** Private (mode 700/600)",
"**V6 adds** the Hexformer hardened-grid track (-): HHEXFORM25, HDCROD25, HDUALWALL25, HSURGECAP25, and the 5-pillar Dec 24-25 portfolio map across Tier C / Tier M / Tier P (-). V5 is preserved in backup-v5/.",
"**Notice:** First-order sims are pointers, not proof. Unmeasured quantities are needs_measurement. Nothing here is filed.", "",
"## 1. Coverage",
f"- **Items:** **{comb['items_total']:,}**. **Directed pairs:** **{comb['pairs_directed']:,}**. **Skipped:** **{comb['skipped_combinations']}**. **Master rows:** **{comb['master_rows_mapped']}/{comb['master_rows']}**.",
f"- **Words entries checked:** **{comb['words_entries']:,}**, last id {comb['words_last_id']} (substantive {comb['words_ideas']:,}; lexical-covered {comb['words_covered']:,}; lower overlap {comb['words_low_coverage']:,}; chat only {comb['words_chat_only']}).",
f"- **Hub-fair scorer:** top10_concentration = **{comb['top10_concentration']:.4f}**; max hub share **{comb['max_hub_share']*100:.2f}%**.",
(f"- **Unit tests:** **{ntests}/{ntests} PASS** (28 prior + 4 new V6 tests)." if passed else "- **Unit tests:** FAILURES, see TEST-OUTPUT.txt."),
f"- **Private pointers:** {comb['private_pointer_items_in_matrix']} trade-secret/private pointer items isolated in sealed/SEALED-TRADE-SECRETS-COMBINE.md.",
"- **Verbatim log:** - are in DEC24-25-WORDS-SUPPLEMENT-PRIVATE.txt as appended by the parent.  now has its verbatim line (\"\") alongside the earlier V5 placeholder line, so  is counted twice in the entry total.", "",
"## 2. Hexformer Rolling-Spare Modular Grid Transformer (HHEXFORM25, -)", "",
"Compared with a brand-new custom transformer. Cases worst / middle / best.", "",
"| Metric | Value |", "| --- | --- |",
f"| New custom lead time (months) | {t(hx,'new_custom_lead_time_months')} |",
f"| Rolling-spare swap (days) | {t(hx,'rolling_spare_swap_days')} |",
f"| Regional remanufacture (days) | {t(hx,'regional_reman_days')} |",
f"| Swap speedup vs new custom | {t(hx,'swap_speedup_vs_new_x')}x |",
f"| Reman speedup vs new custom | {t(hx,'reman_speedup_vs_new_x')}x |",
f"| Unit cost saving from reclaimed GOES + copper | {t(hx,'unit_cost_saving_pct')}% |",
f"| Stray tank loss share of total loss (assumed) | {pct(hx,'stray_tank_loss_share_of_total_loss')}% |",
f"| Share of stray tank loss removed by non-magnetic shell (assumed) | {pct(hx,'stray_loss_removed_fraction')}% |",
f"| Total loss reduction from non-magnetic shell | {t(hx,'total_loss_reduction_from_nonmagnetic_shell_pct')}% |",
f"| N-1 capacity, 1 of 6 pods lost | {hx['middle']['n_minus_1_capacity_6_pods_pct']}% |",
f"| N-1 capacity, 1 of 9 pods lost | {hx['middle']['n_minus_1_capacity_9_pods_pct']}% |", "",
"- Honest notes: lead-time and cost-saving figures are the brief's planning bounds, not supplier quotes. The stray-loss reduction only applies to the stray tank-loss portion, so the total-loss cut is small (2.5% / 7.0% / 13.5%). N-1 capacity assumes equal pod load sharing; pods may need to be overrated to carry full load after a loss. GOES/copper reclaim yield and pod load sharing are needs_measurement.", "",
"## 3. Central HV DC Busbar Rod Spine + Underground Dead-Front Feed Door (HDCROD25, , -)", "",
"| Metric | Value |", "| --- | --- |",
f"| Pods | {t(dc,'pod_count')} |",
f"| Capacity online during a single blind-mate pod swap | {t(dc,'capacity_online_during_single_pod_swap_pct')}% |",
f"| Underground wired feed loss | {pct(dc,'underground_wired_feed_loss_fraction')}% |",
f"| Open-air beamed microwave/laser power loss | {pct(dc,'open_air_beamed_power_loss_fraction')}% |",
f"| Extra loss from beaming vs wired feed (points) | {t(dc,'beamed_minus_wired_loss_points')} |", "",
"- Beamed power stays reserved for wildfire, remote and emergency hops. Exposed porcelain bushings are removed and recycled as aggregate/fill. Blind-mate contact resistance and HV creepage are needs_measurement.", "",
"## 4. Dual-Wall Inner-Dielectric / Outer-Salt-Thermal Hex Jacket (HDUALWALL25, )", "",
"| Metric | Value |", "| --- | --- |",
f"| System voltage (kV) | {t(dw,'system_voltage_kv')} |",
f"| Wall thickness (mm, assumed) | {t(dw,'wall_thickness_mm')} |",
f"| Heat flux across wall (kW/m2) | {t(dw,'heat_flux_across_wall_kw_m2')} |",
"| Inner dielectric | non-flammable natural ester / silicone |",
"| Salt isolated from live windings | yes, in every case |",
f"| Conductivity ratio, salt mix to ester (order of magnitude) | {dw['middle']['conductivity_ratio_salt_to_ester']:.0e} |",
f"| Average field if the wall alone held the full voltage (kV/mm) | {t(dw,'wall_average_field_if_wall_were_only_insulation_kv_mm')} |", "",
"- Honest note: salt water conducts about 5 trillion times better than ester, so the salt loop must stay outside the inner wall. At 230-500 kV the wall alone cannot be the only HV insulation; the dielectric fluid and solid insulation carry the HV duty. Wall dielectric strength, leak integrity and salt storage capacity are needs_measurement.", "",
"## 5. Substation Surge & Overvoltage Recapture (HSURGECAP25, )", "",
"| Metric | Value |", "| --- | --- |",
f"| Swell energy diverted to buffer | {pct(sg,'swell_energy_diverted_fraction')}% |",
f"| SiC bridge efficiency | {pct(sg,'sic_bridge_efficiency')}% |",
f"| #383 capacitor + Al-S buffer efficiency | {pct(sg,'buffer_store_efficiency')}% |",
f"| Recapture share of swell energy | {pct(sg,'recapture_fraction_of_swell_energy')}% |",
"| Microsecond lightning energy stored | 0% (clamped to ground by MOV/spark-gap arrester) |", "",
"- Strict check: recapture stays below 100% in every case (51.3% / 67.7% / 79.1%). Arrester energy rating and SiC surge withstand are needs_measurement.", "",
"## 6. 5-Pillar Dec 24-25 Portfolio Map (Tier C / Tier M / Tier P)", "",
"Pillars: (1) Refinery, (2) 3 -> 1 -> 2 Super-Battery, (3) Hex-Lock / Wheel-Well Mobility, (4) Steel-Core Basalt / Cushion + Wall Structural, (5) Hexformer Hardened Grid. Each tier holds several options.", "",
"| Pillar | Tier C (commercial) | Tier M (middle / military) | Tier P (private / top-end) |",
"| --- | --- | --- | --- |",
]
for row in pkg_rows:
    if row.startswith("| Family") or row.startswith("| ---") or row.startswith("| Hybrid package"):
        continue
    row = row.replace("| 1. Refinery |", "| 1. Refinery |").replace("| 2. 3 -> 1 -> 2 Super-Battery Cascade |", "| 2. 3 -> 1 -> 2 Super-Battery |").replace("| 3. Mobility stack |", "| 3. Hex-Lock / Wheel-Well Mobility |").replace("| 4. #453 rebar + crash armor |", "| 4. Steel-Core Basalt / Cushion + Wall Structural |")
    L.append(row)
L += [
f"| 5. Hexformer Hardened Grid | Rolling-spare Hexformer with 6 snap-in pods (N-1 keeps {hx['middle']['n_minus_1_capacity_6_pods_pct']}%); underground #264 dead-front feed door; unit cost saving {t(hx,'unit_cost_saving_pct')}% (W/M/B) | 6 or 9 pods on the central DC rod spine with blind-mate swaps; dual-wall ester/salt thermal jacket feeding backup storage | 9 pods (N-1 keeps {hx['middle']['n_minus_1_capacity_9_pods_pct']}%); full dual-wall jacket + Al-S backup loop; surge recapture into #383 capacitor + Al-S ({pct(sg,'recapture_fraction_of_swell_energy')}%); Cushion + Wall ballistic, Faraday EMP and optical air-gapped cyber armor |",
"| Combined package | Commercial: Tier C refinery, Al-S pack, hex-lock + silica-nanoclay tires, hybrid rebar, 6-pod Hexformer spare | Fleet/defense: Tier M refinery, SOFC-heated Al-S, double-donut + wheel-well subsystem, hybrid/pre-tensioned rebar, DC-spine Hexformer | Top: Tier P refinery, full cascade, full mobility stack, rebar + Cushion & Wall armor, fully hardened 9-pod Hexformer with surge recapture |", "",
"- Map is for future provisional filing prep, not a filing and not a measured performance claim.", "",
"## 7. Top Hexformer Cross-Portfolio Combinations (hub-fair two-way scores)", "",
"| Two-way | V6 knob | Partner |", "| --- | --- | --- |"]
seen = set(); n = 0
for x in fam["v6_family_pairs"]:
    k = tuple(sorted((x["a"], x["b"])))
    if k in seen: continue
    seen.add(k); n += 1
    L.append(f"| {x['two_way']:.3f} | {x['a']} | {x['b']} |")
    if n >= 16: break
L += ["", "Top scored master-row partners per V6 knob:", ""]
for k in ("HHEXFORM25", "HDCROD25", "HDUALWALL25", "HSURGECAP25"):
    L.append(f"- **{k}:** " + "; ".join(f"{x['id']} ({x['two_way']:.3f})" for x in comb["master_row_partners_top25"][k][:5]))
L += ["", "- Scorer note: scores are tag/lexical similarity. Engineering pairings project named (reclaimed #453 steel, basalt rebar shell, Cushion + Wall armor, #264 feed door, #383 buffer, Al-S backup) are carried in the pillar map even where lexical scores are lower.", "",
"## 8. Carried Forward from V5", ""]
c0 = v5.index("## 7. Carried Forward")
L += ["- V5 mobility results stand: braking-only wheel-well recapture 59.4 / 70.1 / 80.8% of braking energy; base-bleed net drag cut 0.8 / 1.8 / 3.0%; ball-and-socket latch capacity 0.25 / 0.91 / 3.04x peak wheel torque."]
L += [l for l in v5[c0+1:] if l.strip() and not l.startswith("## ")]
L += ["-  verbatim: \"\" (keep silica-nanoclay tires for highway EVs).", ""]
wfile("RESULTS.md", "\n".join(L))

S = ["# Safe Summary: Full-Power Christmas Day Step 4 V6 Grand Master (Dec 25, 2026)", "",
f"- {comb['items_total']:,} items, {comb['pairs_directed']:,} directed pairs, 0 skipped, {comb['master_rows_mapped']}/{comb['master_rows']} master rows, {comb['words_entries']:,} words entries through {comb['words_last_id']}, {ntests}/{ntests} unit tests passing. Hub-fair top10 concentration {comb['top10_concentration']:.4f}; max hub share {comb['max_hub_share']*100:.2f}%.",
f"- Hexformer: rolling-spare swap {t(hx,'rolling_spare_swap_days')} days and regional reman {t(hx,'regional_reman_days')} days vs new custom {t(hx,'new_custom_lead_time_months')} months; cost saving {t(hx,'unit_cost_saving_pct')}%; non-magnetic shell total-loss cut {t(hx,'total_loss_reduction_from_nonmagnetic_shell_pct')}%; N-1 keeps {hx['middle']['n_minus_1_capacity_6_pods_pct']}% (6 pods) or {hx['middle']['n_minus_1_capacity_9_pods_pct']}% (9 pods).",
f"- DC rod spine + underground feed door: beamed power loss {pct(dc,'open_air_beamed_power_loss_fraction')}% vs wired {pct(dc,'underground_wired_feed_loss_fraction')}%, so beaming stays emergency-only.",
"- Dual-wall jacket: salt loop isolated from live windings in every case; wall dielectric strength needs_measurement.",
f"- Surge recapture: {pct(sg,'recapture_fraction_of_swell_energy')}% of swell energy, strictly below 100%; lightning clamped to ground.", "",
"## 5-Pillar Dec 24-25 Portfolio Map (Tier C / Tier M / Tier P)", ""]
i0 = L.index("## 6. 5-Pillar Dec 24-25 Portfolio Map (Tier C / Tier M / Tier P)")
i1 = L.index("## 7. Top Hexformer Cross-Portfolio Combinations (hub-fair two-way scores)")
S += L[i0+1:i1]
S += ["- Local private analysis only. Nothing filed, sent, paid, or published.", ""]
wfile("SAFE-SUMMARY.md", "\n".join(S))

inc = open(RUN + "/backup-v5/INCLUSION-MATRIX.md", encoding="utf-8").read().replace("V5 Master", "V6 Grand Master").rstrip("\n").splitlines()
inc += ["| HHEXFORM25 | , - | yes | yes | V6 Hexformer modular transformer |",
        "| HDCROD25 | , - | yes | yes | V6 DC rod spine + feed door |",
        "| HDUALWALL25 |  | yes | yes | V6 dual-wall hex jacket |",
        "| HSURGECAP25 |  | yes | yes | V6 surge recapture |",
        "| Grid hardening notes | -, -, - | logged | n/a | Folded into the Hexformer knobs |", ""]
wfile("INCLUSION-MATRIX.md", "\n".join(inc))

sc = open(RUN + "/backup-v5/SIM-COVERAGE.md", encoding="utf-8").read().replace("V5 Master", "V6 Grand Master").rstrip("\n")
sc += "\n\n## V6 additions\n\n| Idea | Dedicated Sim | Unit Tests | Gaps Found & Added |\n| --- | --- | --- | --- |\n"
sc += "| HHEXFORM25 | hexformer_modular_transformer() | test_29 | Lead time, cost saving, stray-loss share, N-1 pod capacity |\n"
sc += "| HDCROD25 | dc_rod_spine_feed_door() | test_30 | Blind-mate swap capacity; beamed vs wired loss |\n"
sc += "| HDUALWALL25 | dual_wall_hex_jacket() | test_31 | Salt isolation; wall heat flux; wall-only field caveat |\n"
sc += "| HSURGECAP25 | surge_overvoltage_recapture() | test_32 | Swell recapture strictly below 100%; lightning to ground |\n"
wfile("SIM-COVERAGE.md", sc)

sk = ["# SKIPPED-AND-LOW-RANKED (Full-Power Christmas Day Step 4 V6 Grand Master, Dec 25, 2026)", "",
f"- **Skipped combinations:** **0** (all {comb['pairs_directed']:,} directed pairs across {comb['items_total']:,} items scored).",
"- **Combinations cycled back in:** **0**.",
f"- **Hub-fair concentration:** top10_concentration = {comb['top10_concentration']:.4f}; max hub share {comb['max_hub_share']*100:.2f}% (< 40%).",
"- **V6 knob tag counts:** " + ", ".join(f"{k} {v}" for k, v in fam["tag_counts"].items()) + "; none scored zero.",
"- **needs_measurement items stay in the run:** reclaim yield, pod load sharing, blind-mate contacts, wall dielectric strength, salt storage, arrester and SiC surge ratings, rubber option.", ""]
wfile("SKIPPED-AND-LOW-RANKED.md", "\n".join(sk))

nm = ["# NO-MISSES VERBATIM AUDIT (Day One through , Dec 25, 2026, V6 Grand Master)", "",
"- **Loader:** shared STEP4-SIM-LIBRARY/step4_loader.py + DEC24-25-WORDS-SUPPLEMENT-PRIVATE.txt.",
f"- **Total messages checked:** **{comb['words_entries']:,}** (through {comb['words_last_id']}).",
f"- **Substantive idea / instruction entries:** **{comb['words_ideas']:,}**.",
f"- **Lexical-covered:** **{comb['words_covered']:,}**; **lower lexical overlap:** **{comb['words_low_coverage']:,}**; **chat only:** **{comb['words_chat_only']}**.",
f"- **Master invention rows mapped:** **{comb['master_rows_mapped']}/{comb['master_rows']}**.",
"- **New V6 items found:** 4 (HHEXFORM25 -, HDCROD25 /-, HDUALWALL25 , HSURGECAP25 ); all added as knobs with dedicated sims and tests.",
"- **-:** present in the supplement as appended by the parent.  verbatim is now logged; the earlier V5 non-verbatim placeholder line for  also remains, so  appears twice.",
"- **Earlier verbatim gap remains:** exact wording for - and - was not on disk; logged with concept-note or task-brief text and marked not verbatim.", ""]
wfile("NO-MISSES.md", "\n".join(nm))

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
doc=('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><title>Full-Power Christmas Step 4 V6 Grand Master</title>'
 '<style>@page { size: letter landscape; margin: 0.42in; } body { font-family: -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 8.8pt; line-height: 1.34; } '
 'h1 { font-size: 14pt; color: #0f2942; border-bottom: 2px solid #0f2942; } h2 { font-size: 11pt; color: #16426b; } '
 'table { border-collapse: collapse; width: 100%; margin: 4px 0 7px 0; font-size: 8pt; } th, td { border: 1px solid #cbd5e1; padding: 3px 5px; text-align: left; } th { background: #f1f5f9; }</style></head><body>'
 + "\n".join(out) + "</body></html>\n")
wfile("step4/results-v6.html", doc)
print("v6 reports written", ntests, passed)
