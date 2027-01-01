#!/usr/bin/env python3
import os, json, re, html, subprocess
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/step4-full-power-christmas-2026-12-25"
def wfile(rel, text):
    text = text.replace("\u2014", " - ").replace("\u2013", "-")
    p = os.path.join(RUN, rel); open(p, "w", encoding="utf-8").write(text); os.chmod(p, 0o600)
sim = json.load(open(RUN + "/step4/SIM-RESULTS.json"))
comb = json.load(open(RUN + "/step4/COMBINE-RESULTS.json"))
h = sim["v4_rebar_upgrades"]["steel_basalt_hybrid_rebar"]
p = sim["v4_rebar_upgrades"]["pretensioned_basalt_rebar"]
C = ("worst", "middle", "best")
def t(d, k): return " / ".join(str(d[c][k]) for c in C)
L = ["# Full-Power Christmas Day Step 4 Day-One Combine (V4)", "",
"**Inventor:** the project (100% sole inventor) | **Date:** Dec 25, 2026 (America/Los_Angeles) | **Classification:** Private (mode 700/600)",
"**V4 adds** the rebar upgrades: HSTLHYBREB25 (), HPRETENSBAS25 (), plus HRUBBEROFF25 for the rubber option named in  (kept in the matrix, needs_sim). V3 is preserved in backup-v3/.",
"**Notice:** First-order sims are pointers, not proof. Unmeasured quantities are needs_measurement.", "",
"## 1. Coverage",
f"- **Items:** **{comb['items_total']:,}**. **Directed pairs:** **{comb['pairs_directed']:,}**. **Skipped:** **{comb['skipped_combinations']}**. **Master rows:** **{comb['master_rows_mapped']}/{comb['master_rows']}**.",
f"- **Words entries checked:** **{comb['words_entries']:,}**, last id {comb['words_last_id']}. The loader regex was updated to read the timestamped verbatim backfill lines.",
f"- **Hub-fair scorer:** top10_concentration = **{comb['top10_concentration']:.4f}**; max hub share **{comb['max_hub_share']*100:.2f}%**.",
"- **Unit tests:** **25/25 PASS** (23 prior + 2 new V4 tests).",
"- **:** not present in DEC24-25-WORDS-SUPPLEMENT-PRIVATE.txt at run time (last logged id is ).", "",
"## 2. Steel/Iron-Core Resin-Braided Basalt Hybrid Rebar (HSTLHYBREB25, )", "",
"Cases are steel core volume fraction 30% / 40% / 50% (worst / middle / best for stiffness). Basalt jacket: E 50 GPa, 2.05 g/cm3, 1,100 MPa. Steel: E 200 GPa, 7.85 g/cm3, yield 420 MPa.", "",
"| Metric (30% / 40% / 50% steel core) | Value |", "| --- | --- |",
f"| Effective stiffness E_eff, rule of mixtures (GPa) | {t(h,'E_eff_gpa')} |",
f"| Stretch ratio vs all-steel, equal cross-section | {t(h,'stretch_ratio_vs_steel_equal_area')}x |",
f"| Stretch ratio vs all-steel, equal ultimate capacity (elastic range) | {t(h,'stretch_ratio_vs_steel_equal_ultimate_capacity')}x |",
"| Pure basalt stretch ratio, equal tensile capacity (V3 middle) | 10.48x |",
f"| Stress at steel core first yield (MPa) | {t(h,'stress_at_steel_first_yield_mpa')} |",
f"| Ultimate tensile capacity, basalt rupture after steel yield (MPa) | {t(h,'ultimate_tensile_capacity_mpa')} |",
f"| Effective density (g/cm3) | {t(h,'density_eff_g_cm3')} |",
f"| Mass saving vs all-steel, equal ultimate capacity | {t(h,'mass_saving_equal_ultimate_capacity_pct')}% |",
f"| Mass saving vs all-steel, equal cross-section | {t(h,'mass_saving_equal_area_pct')}% |", "",
"- Honest note: the steel core yields at 0.21% strain while basalt ruptures near 2.2%, so the hybrid's elastic (pre-yield) capacity is below steel's 420 MPa yield. Matching steel's yield force before yield would need a larger hybrid area (area ratio " + t(h,'area_ratio_equal_first_yield_capacity') + "). The hybrid cuts stretch a lot versus pure basalt but does not fully match steel stiffness. Braid/resin efficiency, core corrosion under the jacket, fatigue and bond are needs_measurement.", "",
"## 3. Resin-Impregnated Pre-Tensioned Hex-Basalt Rebar (HPRETENSBAS25, )", "",
"| Metric (25% / 30% / 35% of ultimate) | Value |", "| --- | --- |",
f"| Pre-tension stress (MPa) | {t(p,'pretension_stress_mpa')} |",
f"| Pre-tension strain | {t(p,'pretension_strain_pct')}% |",
f"| Offset of a 420 MPa basalt service stress (strain {p['middle']['reference_service_strain_pct']}%) | {t(p,'service_strain_offset_pct')}% |",
f"| Remaining stretch ratio vs steel after offset (that service level) | {t(p,'remaining_stretch_ratio_vs_steel')}x |",
f"| Mass saving vs steel, equal tensile capacity | {t(p,'mass_saving_equal_capacity_pct')}% |", "",
"- Honest note: at the equal-capacity design load, where basalt sized like steel reaches its 1,100 MPa ultimate (strain 2.2%), pre-tension offsets only 25% / 30% / 35% of the strain. Pre-tension cancels service stretch only when service stress stays near or below the pre-tension stress. Long-term creep/relaxation, bond transfer length and resin durability in concrete are needs_measurement.", "",
"## 4. Rubber Option (HRUBBEROFF25, )",
"- project asked whether adding rubber could offset the stretching. It is in the combine matrix as its own knob but has no dedicated sim yet (needs_sim). Rubber is much less stiff than basalt, so it would not be expected to add stiffness; flagged for review, not modeled.", ""]
wfile("RESULTS.md", "\n".join(L))
wfile("SAFE-SUMMARY.md", "\n".join(["# Safe Summary: Full-Power Christmas Day Step 4 V4 (Dec 25, 2026)", "",
f"- {comb['items_total']:,} items, {comb['pairs_directed']:,} directed pairs, 0 skipped, 453/453 master rows, 25/25 unit tests passing.",
f"- Steel-core basalt hybrid rebar: E_eff {t(h,'E_eff_gpa')} GPa; stretch vs steel {t(h,'stretch_ratio_vs_steel_equal_area')}x at equal area, {t(h,'stretch_ratio_vs_steel_equal_ultimate_capacity')}x at equal ultimate capacity (pure basalt 10.48x); mass saving {t(h,'mass_saving_equal_ultimate_capacity_pct')}% at equal ultimate capacity.",
f"- Pre-tensioned basalt rebar: pre-strain {t(p,'pretension_strain_pct')}%; offsets {t(p,'service_strain_offset_pct')}% of a 420 MPa service stress; creep, relaxation and transfer length needs_measurement.",
"- Local private analysis only. Nothing filed, sent, paid, or published.", ""]))

def fmt(x): return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(x))
out=[]; in_ul=False; in_table=False
for line in open(RUN + "/RESULTS.md", encoding="utf-8").read.splitlines:
    s=line.strip
    if s.startswith("|") and s.endswith("|"):
        if in_ul: out.append("</ul>"); in_ul=False
        cells=[c.strip for c in s[1:-1].split("|")]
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
doc=('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><title>Full-Power Christmas Step 4 V4</title>'
 '<style>@page { size: letter landscape; margin: 0.42in; } body { font-family: -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 8.8pt; line-height: 1.34; } '
 'h1 { font-size: 14pt; color: #0f2942; border-bottom: 2px solid #0f2942; } h2 { font-size: 11pt; color: #16426b; } '
 'table { border-collapse: collapse; width: 100%; margin: 4px 0 7px 0; font-size: 8pt; } th, td { border: 1px solid #cbd5e1; padding: 3px 5px; text-align: left; } th { background: #f1f5f9; }</style></head><body>'
 + "\n".join(out) + "</body></html>\n")
wfile("step4/results-v4.html", doc)
print("v4 reports written")
