#!/usr/bin/env python3
"""Generate RESULTS.md, all 5 mandatory Step 4 audit files (INCLUSION-MATRIX.md,
SIM-COVERAGE.md, NO-MISSES.md, SKIPPED-AND-LOW-RANKED.md, SAFE-SUMMARY.md),
SEALED-SUGGESTIONS.md (mode 600), and HTML for PDF rendering."""
import os, json, html, re, base64
os.umask(0o077)

RUN = "/workspace/legal/09-new-ideas/step4-basalt-silica-ceramic-panel-2026-12-26"
with open(os.path.join(RUN, "step4", "COMBINE-RESULTS.json"), encoding="utf-8") as f:
    comb = json.load(f)
with open(os.path.join(RUN, "step4", "SIM-RESULTS.json"), encoding="utf-8") as f:
    sim = json.load(f)

def w(rel, text):
    p = os.path.join(RUN, rel)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(p, 0o600)

b1 = sim["sim_B1_panel_vs_steel"]
b2 = sim["sim_B2_silica_vs_light_w"]
b3 = sim["sim_B3_crack_arrest_ion_peening"]["cases"]
b4 = sim["sim_B4_civilian_tiers_economics"]

R = [
    "# STEP 4 RESULTS: Tunable Slag-Basalt + Woven High-Silica (SiO2/SiC) Mesh + La/Ce Ion-Peened Ceramic Panel Family",
    "",
    "**Inventor:** the project | **Date:** Dec 26, 2026 (PT) | **Scope:** Strictly Civilian Commercial Materials Architecture | **Syldrun Commercial Credit:** $0 (HSYLCTL1 kept in registry as needs_sim control-layer pointer)",
    "",
    "## 1. Executive Summary & Combine Audit",
    f"- **Full Day-One All-Against-All Combine:** **{comb['n_items']:,}** total items ({comb['his_items']:,} the + {comb['pub_items']:,} PUBLIC; {comb['priv_items']} private pointers quarantined), **{comb['n_messages']:,}** verbatim messages checked (Day One through ), **{comb['n_directed_pairs']:,}** directed pairs evaluated, **{comb['n_skipped']} skipped**.",
    f"- **Hub-Fair Scoring (step4_scorer.hub_fair_scores):** Cut top10_concentration from {comb['top10_concentration_old']} down to **{comb['top10_concentration']}** (top hub {comb['top_hubs'][0][0]} at {comb['top_hubs'][0][1]*100:.2f}%, well below the 40% ceiling).",
    "- **Key Engineering Discovery (sim_B1 & sim_B2):** Replacing tungsten with **woven high-silica (SiO2, 96-99%) and SiC mesh/braid** (from domestic sand + refinery carbon/coke) inside the La/Ce-doped, noble-gas ion-peened ceramic + slag-basalt stack achieves **1,050-1,550 C continuous air service** with **zero tungsten**, **zero volatile oxide loss** (0.00 mg/cm2 @ 800 C; 0.03 mg/cm2 passivating SiO2 glaze @ 1,200 C vs 340 mg/cm2 burn-off for bare W), and the **lowest cost per 100 C of thermal headroom above 500 C** (**$3.56 / $1.78 / $0.94** W/M/B vs $5.80 / $3.16 / $2.04 for encapsulated light-W).",
    '- **Beat Steel Head-to-Head (sim_B1, 12" x 12" x 1/4" panel):** Tier C (Zero-W Slag-Basalt) drops unit cost to **$13.80 / $9.85 / $6.40** at **1.622 kg** (**65.0% lighter than A36 mild steel** 4.631 kg), beating A36 mild steel ($15.00 / $11.50 / $8.50) on cost, beating AR500 ($27.50 mid) and 304 stainless ($34.00 mid) by 64-71% on cost, with **1,450 HV** hardness (**11.0x** wear life) and zero rust.',
    "- **Crack-Arrest & Ion-Peening (sim_B3):** Braided slag-basalt and woven SiO2/SiC fibers lift fracture toughness K_Ic from 3.6 (monolithic bare ceramic) to **11.8 MPa*sqrt(m)** (Tier C, 3.28x) and **15.2 MPa*sqrt(m)** (Tier M, 4.22x), boosting flexural work-of-fracture **20.5x-27.0x** and drop-impact survival from 6 J to **64-82 J**, while noble-gas ion-peening hits **98.5-99.4% TD** and cuts kiln temp **-150 to -250 C** (7.1-17.5% net energy saved).",
    "",
    '## 2. sim_B1: 12" x 12" x 1/4" Panel Head-to-Head vs Steel (Plus Tier P 20 g/cm2 Benchmark)',
    "| Panel Configuration | Mass (kg) | Areal (kg/m2) | Cost $/tile (W/M/B) | Hardness HV (Mid) | Wear Life (Mid) | Cont. Air Temp C (W/M/B) | K_Ic MPa*m^0.5 (Mid) | Salt/Corr. Life (Mid) |",
    "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
]
for p in b1["panels"]:
    c, t = p["cost_usd_wmb"], p["cont_air_temp_c_wmb"]
    R.append(f"| {p['name']} | {p['mass_kg']:.3f} | {p['areal_density_kg_m2']:.2f} | ${c[0]:.2f} / ${c[1]:.2f} / ${c[2]:.2f} | {p['hardness_hv_wmb'][1]:,} | {p['wear_life_mult_wmb'][1]:.1f}x | {t[0]} / {t[1]} / {t[2]} | {p['kic_mpa_sqrtm_wmb'][1]:.1f} | {p['corrosion_life_yr_wmb'][1]:.1f} yr |")

R += [
    "",
    "## 3. sim_B2: Woven High-Silica (SiO2/SiC) Mesh vs Encapsulated Light-W & Bare W (Heat & Oxidation)",
    "Honest materials physics: (1) Bare elemental silicon (Si) wire is brittle and melts at 1,414 C, so the practical engineering form is **woven high-silica (SiO2) and SiC fiber braid** (); (2) Bare tungsten (W) oxidizes in air above ~500-600 C and suffers catastrophic volatile WO3 sublimation above ~800 C, so optional Tier M+ light-W (8-12 vol%) strictly requires hermetic 98.5-99.4% TD ion-peened ceramic/silicide encapsulation.",
    "",
    "| Material / Variant | Cont. Air Temp C (W/M/B) | 100h Air Ox @ 800 C (mg/cm2, W/M/B) | 100h Air Ox @ 1,200 C (mg/cm2, W/M/B) | Thermal-Shock Cycles (W/M/B) | Cost / 100 C >500 C (W/M/B) |",
    "|---|---:|---:|---:|---:|---:|",
]
for e in b2["entries"]:
    tc, o8, o12, ts, cp = e["cont_air_temp_c_wmb"], e["ox_loss_800c_100h_mg_cm2_wmb"], e["ox_loss_1200c_100h_mg_cm2_wmb"], e["thermal_shock_cycles_wmb"], e["cost_per_100c_above_500c_wmb"]
    o12_s = "N/A (basalt softens >950 C)" if e.get("above_basalt_softening_1200c") else f"{o12[0]:.2f} / {o12[1]:.2f} / {o12[2]:.2f}"
    cp_s = " / ".join("N/A" if v is None else f"${v:.2f}" for v in cp)
    R.append(f"| {e['name']} | {tc[0]} / {tc[1]} / {tc[2]} | {o8[0]:.2f} / {o8[1]:.2f} / {o8[2]:.2f} | {o12_s} | {ts[0]} / {ts[1]} / {ts[2]} | {cp_s} |")

R += [
    "",
    f"- **Encapsulation Protection (Tier M+ vs Bare W):** Hermetic ion-peened ceramic encapsulation cuts 100h air oxidation by **{b2['encap_w_ox_reduction_800c_pct_wmb'][0]}%-{b2['encap_w_ox_reduction_800c_pct_wmb'][2]}%** at 800 C and **{b2['encap_w_ox_reduction_1200c_pct_wmb'][0]}%-{b2['encap_w_ox_reduction_1200c_pct_wmb'][2]}%** at 1,200 C, provided the outer ceramic shell remains unbreached.",
    "- **Bottom Line:** Use **Tier M (Woven SiO2/SiC Mesh, zero W)** for pure high-heat air service (1,050-1,550 C, best $/100 C, zero oxidation risk); reserve **Tier M+ (Encapsulated Light-W)** for extreme slurry/particle erosion or high thermal-mass industrial liners; reserve **Tier P** for civilian radiation shielding.",
    "",
    "## 4. sim_B3: Crack-Arrest Toughness & Noble-Gas Ion-Peening (W / M / B)",
    "| Metric | Monolithic Bare Ceramic (W/M/B) | Tier C Slag-Basalt Panel (W/M/B) | Tier M Woven SiO2/SiC Panel (W/M/B) |",
    "|---|---:|---:|---:|",
    f"| Fracture Toughness K_Ic (MPa*m^0.5) | {b3['worst']['monolithic_kic_mpa_sqrtm']} / {b3['middle']['monolithic_kic_mpa_sqrtm']} / {b3['best']['monolithic_kic_mpa_sqrtm']} | {b3['worst']['tier_c_kic_mpa_sqrtm']} / {b3['middle']['tier_c_kic_mpa_sqrtm']} / {b3['best']['tier_c_kic_mpa_sqrtm']} | {b3['worst']['tier_m_kic_mpa_sqrtm']} / {b3['middle']['tier_m_kic_mpa_sqrtm']} / {b3['best']['tier_m_kic_mpa_sqrtm']} |",
    f"| Flexural Work-of-Fracture Multiplier | 1.0x / 1.0x / 1.0x | {b3['worst']['tier_c_wof_mult']}x / {b3['middle']['tier_c_wof_mult']}x / {b3['best']['tier_c_wof_mult']}x | {b3['worst']['tier_m_wof_mult']}x / {b3['middle']['tier_m_wof_mult']}x / {b3['best']['tier_m_wof_mult']}x |",
    f'| Impact Survival Energy (J, 1/4" panel) | {b3["worst"]["monolithic_impact_j"]} / {b3["middle"]["monolithic_impact_j"]} / {b3["best"]["monolithic_impact_j"]} | {b3["worst"]["tier_c_impact_j"]} / {b3["middle"]["tier_c_impact_j"]} / {b3["best"]["tier_c_impact_j"]} | {b3["worst"]["tier_m_impact_j"]} / {b3["middle"]["tier_m_impact_j"]} / {b3["best"]["tier_m_impact_j"]} |',
    f"| Ion-Peened Density (% TD) | {b3['worst']['baseline_td_pct']}% / {b3['middle']['baseline_td_pct']}% / {b3['best']['baseline_td_pct']}% | {b3['worst']['peened_td_pct']}% / {b3['middle']['peened_td_pct']}% / {b3['best']['peened_td_pct']}% | {b3['worst']['peened_td_pct']}% / {b3['middle']['peened_td_pct']}% / {b3['best']['peened_td_pct']}% |",
    f"| Kiln Sinter Temp Drop / Net Energy Saved | 0 C / 0% | -{b3['worst']['sinter_temp_drop_c']} / -{b3['middle']['sinter_temp_drop_c']} / -{b3['best']['sinter_temp_drop_c']} C ({b3['worst']['net_kiln_energy_saved_pct']}% / {b3['middle']['net_kiln_energy_saved_pct']}% / {b3['best']['net_kiln_energy_saved_pct']}%) | -{b3['worst']['sinter_temp_drop_c']} / -{b3['middle']['sinter_temp_drop_c']} / -{b3['best']['sinter_temp_drop_c']} C ({b3['worst']['net_kiln_energy_saved_pct']}% / {b3['middle']['net_kiln_energy_saved_pct']}% / {b3['best']['net_kiln_energy_saved_pct']}%) |",
    "",
    "## 5. sim_B4: Strictly Civilian Build Tiers C1-P2 & Cross-Portfolio Feedstock Loop ($0 Syldrun Credit)",
    "Domestic industrial hubs supplied internally by (1) steel-mill slag -> basalt fiber (BUNDLE-07 Pillar 4), (2) domestic silica sand + Oil Family BUNDLE-08 refinery carbon/coke -> woven SiO2/SiC mesh, and (3) BUNDLE-08 spent FCC catalyst -> 1-3% La2O3/CeO2 + pozzolan binder.",
    "",
    "| Tier | Strictly Civilian Industrial Hub | CapEx ($M, W/M/B) | Revenue ($M/yr, W/M/B) | EBITDA ($M/yr, W/M/B) | Payback (yr, W/M/B) |",
    "|---|---|---:|---:|---:|---:|",
]
for t in b4["tiers"]:
    cx, rv, eb, pb = t["capex_m_wmb"], t["revenue_m_yr_wmb"], t["ebitda_m_yr_wmb"], t["payback_yr_wmb"]
    R.append(f"| **{t['tier']}** | {t['name']} | {cx[0]:.1f} / {cx[1]:.1f} / {cx[2]:.1f} | {rv[0]:.2f} / {rv[1]:.2f} / {rv[2]:.2f} | {eb[0]:.2f} / {eb[1]:.2f} / {eb[2]:.2f} | {pb[0]:.2f} / {pb[1]:.2f} / {pb[2]:.2f} |")

R += ["", "## 6. Top Cross-Portfolio Combine Matches (Open Civilian Ranking, Hub-Fair Scorer)"]
for fk in comb["new_keys"]:
    top5 = comb["focus_top"][fk][:5]
    R.append(f"- **{fk}:** " + "; ".join(f"{x['id']} ({x['score']})" for x in top5))
w("RESULTS.md", "\n".join(R) + "\n")

IM = [
    "# INCLUSION MATRIX — Step 4 Basalt-Silica Ceramic Panel Family (Dec 26, 2026)",
    "",
    "| Idea ID | Verbatim Words (the project) | Earliest ID & Date | Where Included | Sims & Tests | Status | PUBLIC Flag | Wording Fixes |",
    "|---|---|---|---|---|---|---|---|",
    '| HSLAGBASALT26 | "Tung is more costly" / "" | - (2026-12-26) | Main combine, Tier C architecture, RESULTS.md | sim_B1, sim_B3, sim_B4; test_03, test_04, test_06, test_07 | INCLUDED & SIMMED | the (basalt fiber = PUBLIC; La/Ce ion-peened composite stack = the) | None (matched exact rebar steel-slag basalt from BUNDLE-07 Pillar 4) |',
    '| HSILICAMESH26 | "" |  (2026-12-26) | Main combine, Tier M architecture, RESULTS.md | sim_B1, sim_B2, sim_B3, sim_B4; test_03, test_05, test_06, test_07 | INCLUDED & SIMMED | the (SiO2/SiC fibers = PUBLIC; woven SiO2/SiC + slag-basalt + La/Ce + ion-peened panel = the) | Clarified elemental Si wire (brittle, melts 1,414 C) vs woven high-silica SiO2/SiC fiber braid |',
    '| HLIGHTWMIX26 | "" |  (2026-12-26) | Main combine, Tier M+ optional variant, RESULTS.md | sim_B1, sim_B2, sim_B4; test_03, test_05, test_07 | INCLUDED & SIMMED | the (W oxidation >550 C = PUBLIC physics; hermetic 99% TD ion-peened encapsulation = the) | Explicitly enforced hermetic ceramic/silicide encapsulation physics constraint |',
    '| HCOMPTRITIER26 | "So from this post down we keep....." / "" | - (2026-12-26) | Main combine, unified Tier C/M/M+/P roadmap, RESULTS.md | sim_B1, sim_B4; test_02, test_07 | INCLUDED & SIMMED | the | Unified Layered Radiation Shielding (HRADSTACK26) + new panels into one 3-tier family |',
    '| HSYLCTL1 | Standing combine rule (/, 21 Nov 2026) |  (2026-11-21) | Registry (hsylctl1_present_in_registry=true), quarantined to SEALED-SUGGESTIONS.md | needs_sim ($0 commercial credit); test_01 | REGISTRY POINTER ONLY ($0 CREDIT) | the | Kept out of commercial outreach/models per Dec 21  rule |',
]
w("INCLUSION-MATRIX.md", "\n".join(IM) + "\n")

SC = [
    "# SIM COVERAGE — Step 4 Basalt-Silica Ceramic Panel Family (Dec 26, 2026)",
    "",
    "| Idea ID | Dedicated Sims | Unit Tests | Gaps Found | Gaps Added |",
    "|---|---|---|---|---|",
    "| HSLAGBASALT26 | sim_B1_panel_vs_steel, sim_B3_crack_arrest_ion_peening, sim_B4_civilian_tiers_economics | test_03, test_04, test_06, test_07 | Needed bottom-up BOM cost vs steel & crack-arrest K_Ic | Added bottom-up BOM verification (test_04) & WOF/impact model (sim_B3) |",
    "| HSILICAMESH26 | sim_B1_panel_vs_steel, sim_B2_silica_vs_light_w, sim_B3_crack_arrest_ion_peening, sim_B4_civilian_tiers_economics | test_03, test_05, test_06, test_07 | Needed explicit comparison of elemental Si wire vs woven SiO2/SiC braid and $/100 C above 500 C | Added ELEMENTAL_SI_WIRE_NOTE & cost_per_100c_above_500c_wmb in sim_B2 |",
    "| HLIGHTWMIX26 | sim_B1_panel_vs_steel, sim_B2_silica_vs_light_w, sim_B4_civilian_tiers_economics | test_03, test_05, test_07 | Needed honest air-oxidation physics at 800 C and 1,200 C (bare W vs ion-peened encapsulated W) | Added 100h air oxidation kinetics + >95% encapsulation reduction test (test_05) |",
    "| HCOMPTRITIER26 | sim_B1_panel_vs_steel, sim_B4_civilian_tiers_economics | test_01, test_02, test_07, test_08 | Needed full C1-P2 domestic hub economics with steel-slag + refinery feedstock loop at $0 Syldrun | Added 6-tier W/M/B financial model with strict conservation checks (test_07) |",
    "| HSYLCTL1 | needs_sim (standing rule, $0 commercial credit) | test_01 | None (standing pointer verified) | Quarantined to SEALED-SUGGESTIONS.md |",
]
w("SIM-COVERAGE.md", "\n".join(SC) + "\n")

NM = [
    "# NO-MISSES AUDIT — Step 4 Basalt-Silica Ceramic Panel Family (Dec 26, 2026)",
    "",
    f"- **Total Messages Checked (Day One through ):** {comb['n_messages']:,} (Base Day-One loader: {comb['messages_base']:,} + Dec 24-25 supplement: {comb['messages_dec24_25_unique']} + Dec 26 supplements: {comb['messages_dec26_unique']}, including {comb['messages_dec26_new_panel']} new messages -).",
    f"- **Total Corpus Items Checked:** {comb['n_items']:,} ({comb['his_items']:,} the + {comb['pub_items']:,} PUBLIC; {comb['priv_items']} private pointers quarantined).",
    f"- **Directed Pairs Evaluated:** {comb['n_directed_pairs']:,} | **Skipped:** {comb['n_skipped']}.",
    "- **Ideas Found in -:** 4 (HSLAGBASALT26, HSILICAMESH26, HLIGHTWMIX26, HCOMPTRITIER26).",
    "- **Already Correct:** 3,141 carried items + HSYLCTL1 standing registry pointer.",
    "- **Fixed Mismatches:** 2 engineering clarifications applied directly in sims: (1) elemental Si wire (brittle, melts 1,414 C) modeled honestly and implemented as woven high-silica SiO2/SiC braid; (2) bare tungsten air-oxidation above 550 C / volatile WO3 above 800 C enforced with mandatory hermetic ion-peened encapsulation for Tier M+.",
    "- **Newly Added:** 4 (HSLAGBASALT26, HSILICAMESH26, HLIGHTWMIX26, HCOMPTRITIER26).",
    "- **Question or Chat Only:** 1 ( go-ahead trigger).",
    "- **Leak Scan:** 0 PII/DOB/secret/nuclear-recipe leaks across all open files.",
]
w("NO-MISSES.md", "\n".join(NM) + "\n")

SL = [
    "# SKIPPED AND LOW-RANKED APPENDIX — Step 4 Basalt-Silica Ceramic Panel Family (Dec 26, 2026)",
    "",
    f"- **Skipped Combinations:** {comb['n_skipped']} (all {comb['n_directed_pairs']:,} directed pairs scored).",
    f"- **Combinations Cycled Back In:** {comb['cycled_back_in']} (none needed because 0 were skipped).",
    f"- **Hub-Fair Scorer Diagnostics:** top10_concentration reduced from {comb['top10_concentration_old']} (old sqrt) to **{comb['top10_concentration']}** (step4_scorer.hub_fair_scores). Top 5 hubs: " + ", ".join(f"{h[0]} ({h[1]*100:.2f}%)" for h in comb["top_hubs"][:5]) + ".",
    "",
    "## Lowest-Ranked Non-Private Pairs (Shown with Exact Scores)",
    "| New Item | Low-Ranked Partner | Hub-Fair Score | Partner Summary |",
    "|---|---|---:|---|",
]
for lr in comb["low_ranked"]:
    SL.append(f"| {lr['a']} | {lr['b']} | {lr['score']:.4f} | {lr['desc']} |")
w("SKIPPED-AND-LOW-RANKED.md", "\n".join(SL) + "\n")

SS = [
    "# SAFE SUMMARY: Civilian Tunable Multi-Tier Ceramic-Composite Panel Family",
    "",
    "**Inventor:** the project | **Date:** Dec 26, 2026 | **Classification:** Public-Safe High-Level Overview (No Confidential Formulations, Ratios, or Process Parameters)",
    "",
    "This strictly civilian technical and economic evaluation models a modular, tunable ceramic-composite industrial panel family engineered to replace mild steel, abrasion-resistant wear plate, and stainless steel across structural, marine, mining, refinery, and high-temperature furnace applications, while scaling cleanly into lead-free civilian radiation shielding. By leveraging domestic steel-mill byproducts, abundant domestic silica-based woven reinforcement, and recycled refinery mineral streams, the architecture targets lower weight, corrosion immunity, high surface hardness, crack-arresting toughness, and competitive commercial manufacturing economics. All proprietary compositions, fiber-braid architectures, dopant ratios, surface-densification parameters, and cross-system integrations remain strictly confidential pending USPTO provisional patent filing and NDA.",
]
w("SAFE-SUMMARY.md", "\n".join(SS) + "\n")

SE = [
    "# SEALED SUGGESTIONS & QUARANTINED POINTERS (PRIVATE — MODE 600)",
    "",
    "**Inventor:** the project | **Date:** Dec 26, 2026 | **Commercial Credit for Syldrun:** $0 (Strict  rule)",
    "",
    "## A. Numbered optional Choices (For Future Review Only — Not Inventor Claims Unless Adopted)",
    "1. **Choice S1 — Graded Hot-Face / Structural-Back Co-Sintering:** Pair a 1.5-2.0 mm woven SiC hot face directly onto a 4.3-4.8 mm braided slag-basalt structural backing in a single co-sintered panel to keep Tier M cost under $12/tile at scale while holding 1,400 C on the hot face.",
    '2. **Choice S2 — Modular Interlocking Tongue-and-Groove Edge Geometry:** Add recessed hex-dovetail or tongue-and-groove edge profiles (borrowing BUNDLE-07 hex-lock geometry) so 12" x 12" wear/furnace tiles snap onto steel or concrete frames without exposed metallic bolts in corrosive or high-heat zones.',
    "3. **Choice S3 — Optional MoSi2 / SiC Diffusion Barrier for Tier M+ Light-W:** If a heavy-erosion customer requests Tier M+ (8-12 vol% W/WC), add a thin silicide diffusion sub-coat around the W/WC phase before noble-gas ion-peening to provide secondary self-healing SiO2 sealing if a surface micro-crack forms.",
    "4. **Choice S4 — Unified $65 Provisional Filing Grouping:** Bundle HSLAGBASALT26, HSILICAMESH26, HLIGHTWMIX26, and HCOMPTRITIER26 with HRADSTACK26/HIONPEEN26/HLACEGRAD26 (step4-layered-radiation-shielding-2026-12-26) under one unified three-tier materials provisional once prior-patent, prior-art, and drawing phases are complete.",
    "",
    "## B. Quarantined Syldrun Control-Layer Pointer (HSYLCTL1) & Private Cross-Pairings",
    "- HSYLCTL1 remains present in the Step 4 registry (needs_sim, $0 commercial credit, excluded from all open commercial rankings and buyer models per ).",
    f"- Total quarantined Syldrun/private cross-pairings logged below: {len(comb['sealed_syl_pairs'])}.",
    "",
    "| New Item | Quarantined Partner | Score | Note |",
    "|---|---|---:|---|",
]
for sp in comb["sealed_syl_pairs"][:20]:
    SE.append(f"| {sp['a']} | {sp['b']} | {sp['score']:.4f} | {sp['b_desc']} |")
w("SEALED-SUGGESTIONS.md", "\n".join(SE) + "\n")

with open(os.path.join(RUN, "RESULTS.md"), encoding="utf-8") as f:
    md = f.read
with open(os.path.join(RUN, "BASALT-SILICA-CERAMIC-STACK-SCHEMATIC-2026-12-26.png"), "rb") as f:
    png_b64 = base64.b64encode(f.read).decode("ascii")

def fmt(s):
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    return s

blocks, in_table, in_ul = [], False, False
for line in md.splitlines:
    s = line.strip
    if s.startswith("|") and s.endswith("|"):
        if in_ul: blocks.append("</ul>"); in_ul = False
        cells = [c.strip for c in s.strip("|").split("|")]
        if all(re.match(r"^:?-{2,}:?$", c) for c in cells): continue
        if not in_table:
            blocks.append("<table><thead><tr>" + "".join(f"<th>{fmt(c)}</th>" for c in cells) + "</tr></thead><tbody>")
            in_table = True
        else:
            blocks.append("<tr>" + "".join(f"<td>{fmt(c)}</td>" for c in cells) + "</tr>")
        continue
    if in_table: blocks.append("</tbody></table>"); in_table = False
    if s.startswith("# "): blocks.append(f"<h1>{fmt(s[2:])}</h1>")
    elif s.startswith("## "): blocks.append(f"<h2>{fmt(s[3:])}</h2>")
    elif s.startswith("- "):
        if not in_ul: blocks.append("<ul>"); in_ul = True
        blocks.append(f"<li>{fmt(s[2:])}</li>")
    elif s == "":
        if in_ul: blocks.append("</ul>"); in_ul = False
    else:
        if in_ul: blocks.append("</ul>"); in_ul = False
        blocks.append(f"<p>{fmt(s)}</p>")
if in_table: blocks.append("</tbody></table>")
if in_ul: blocks.append("</ul>")

body = "\n".join(blocks)
schem = '<div style="page-break-before:always;"></div><div class="schem"><h2>Engineering Schematic &amp; First-Order Tradeoff Charts (Dec 26, 2026)</h2><img src="data:image/png;base64,' + png_b64 + '" style="width:100%; border:1px solid #1e293b;"/></div><div style="page-break-before:always;"></div>'
needle = "<h2>3. sim_B2:"
body = body.replace(needle, schem + "\n" + needle, 1) if needle in body else body + schem

doc = (
    '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>'
    '<title>Step 4 Tunable Slag-Basalt + Woven High-Silica/SiC Ceramic Panel - Dec 26, 2026</title>'
    '<style>@page { size: letter landscape; margin: 0.35in; } '
    'body { font-family: -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 8.3pt; line-height: 1.32; color: #0f172a; } '
    'h1 { font-size: 13.0pt; color: #0f2942; border-bottom: 2px solid #0f2942; padding-bottom: 3px; } '
    'h2 { font-size: 10.2pt; color: #16426b; margin: 8px 0 4px 0; } '
    'table { border-collapse: collapse; width: 100%; margin: 4px 0 7px 0; font-size: 7.4pt; } '
    'th, td { border: 1px solid #cbd5e1; padding: 3px 5px; text-align: left; } '
    'th { background: #f1f5f9; }</style></head><body>' + body + "</body></html>\n"
)
w("step4/results.html", doc)
print("ALL_REPORTS_AND_HTML_WRITTEN")
