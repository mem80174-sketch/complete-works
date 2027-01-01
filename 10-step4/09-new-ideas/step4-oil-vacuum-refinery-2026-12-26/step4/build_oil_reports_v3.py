#!/usr/bin/env python3
import os, json, html, re, base64
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/step4-oil-vacuum-refinery-2026-12-26"
SIMS = json.load(open(os.path.join(RUN, "step4", "SIM-RESULTS.json"), encoding="utf-8"))["sims"]
COMBINE = json.load(open(os.path.join(RUN, "step4", "COMBINE-RESULTS.json"), encoding="utf-8"))
s13 = SIMS["sim_13"]
s9 = SIMS["sim_09"]["tiers"]
D = "$"

def wfile(rel, content):
    p = os.path.join(RUN, rel)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content)
    os.chmod(p, 0o600)

res = open(os.path.join(RUN, "backup-v2", "RESULTS.md"), encoding="utf-8").read
res = res.replace("STEP 4 V2 GRAND MASTER RESULTS", "STEP 4 V3 FINAL RESULTS")
res = res.replace("-", "-")
res = res.replace("V1 is preserved intact in backup-v1/.", "V1 is preserved in backup-v1/. V2 is preserved in backup-v2/.")
res = res.replace("## 1. Day-One Step 4 V2 Combine & Audit Metrics", "## 1. Day-One Step 4 V3 Combine & Audit Metrics")
res = res.replace(
    "3,128 items (2,838 open, 203 public, 87 private pointers isolated in sealed/)",
    f"{COMBINE['catalog_total_items']:,} items ({COMBINE['open_items']:,} open, {COMBINE['public_items']:,} public, {COMBINE['private_pointer_items']:,} private pointers isolated in sealed/)",
)
tot = COMBINE["words_base_count"] + COMBINE["dec24_25_supplement_ids"] + COMBINE["dec26_oil_supplement_ids"]
res = res.replace(
    "7,701 (7,590 base + 82 Dec 24-25 + 29 Dec 26 oil through )",
    f"{tot:,} ({COMBINE['words_base_count']:,} base + {COMBINE['dec24_25_supplement_ids']} Dec 24-25 + {COMBINE['dec26_oil_supplement_ids']} Dec 26 oil through )",
)
res = res.replace(
    "9,781,256 directed (4,890,628 unordered)",
    f"{COMBINE['total_directed_pairs']:,} directed ({COMBINE['total_unordered_pairs']:,} unordered)",
)
res = res.replace(
    "Top-10 concentration reduced 0.3497 -> **0.1436**; max single hub share reduced 0.5972 -> **0.2407**",
    f"Top-10 concentration reduced {COMBINE['top10_concentration_old']} -> **{COMBINE['top10_concentration_hub_fair']}**; max single hub share reduced {COMBINE['max_single_hub_share_old']} -> **{COMBINE['max_single_hub_share_hub_fair']}**",
)
res = res.replace("**15 / 15 passed (100%, zero warnings)**", "**18 / 18 passed (100%)**")
res = res.replace("## 3. V2 Build Tiers Economics", "## 3. V3 Build Tiers Economics")
res = res.replace("## 4. Top Day-One Step 4 V2 Cross-Matches", "## 4. Top Day-One Step 4 V3 Cross-Matches")

rows = []
for tdata in s9.values:
    for opt in tdata["options"]:
        c = opt["capex_wmb_musd"]
        e = opt["ebitda_wmb_musd_yr"]
        p = opt["payback_yr"]
        rows.append(
            "| **{id}** | {name} | {d}{cw:.2f} / {d}{cm:.2f} / {d}{cb:.2f} | {d}{ew:.2f} / {d}{em:.2f} / {d}{eb:.2f} | {pw:.2f} / {pm:.2f} / {pb:.2f} |".format(
                id=opt["id"], name=opt["name"], d=D,
                cw=c["worst"], cm=c["middle"], cb=c["best"],
                ew=e["worst"], em=e["middle"], eb=e["best"],
                pw=p["worst"], pm=p["middle"], pb=p["best"],
            )
        )

out = []
replaced = False
for line in res.splitlines:
    if line.startswith(("| **C1**", "| **C2**", "| **M1**", "| **M2**", "| **P1a**", "| **P1b**", "| **P2**")):
        if not replaced:
            out.extend(rows)
            replaced = True
        continue
    out.append(line)
res = "\n".join(out)

ang = s13["angle_study"]
h = s13["direction_head_to_head"]
cw, cm, cb = s13["cases"]["worst"], s13["cases"]["middle"], s13["cases"]["best"]

def arow(key, bold=False):
    a = ang[key]
    vals = [
        key + " deg",
        f"{a['volume_ratio_vs_flat']:.3f}",
        f"{a['drainage_time_reduction_pct']}%",
        f"{a['dead_puddle_reduction_pct']}%",
        f"{a['liquid_holdup_reduction_pct']}%",
        f"{a['floor_coking_reduction_pct']}%",
        f"{a['pressure_drop_reduction_pct']}%",
        str(a["wedge_countercurrent_efficiency_index"]),
        str(a["angle_balance_score"]),
    ]
    if bold:
        vals = [f"**{v}**" for v in vals]
    return "| " + " | ".join(vals) + " |"

v3 = f"""
## 5. V3 Sloped Tooth Floors, Crude-Entry Slope, Direction, and Furnace Heat (sim_13, HOILSLOPE26)

**Inventor:** the project. Sources: , , , .

Verbatim:
- : "?"
- : "Slope the bottom crude entry as well"
- : "?"
- : ""

### A. Angle study, same internal volume
The floor is tilted about its midspan, so internal chamber volume stays identical (volume ratio 1.000 at 3, 5.5, and 8 deg). The balance score rewards faster drainage, fewer dead puddles, and less floor coking, and penalizes an 8 deg floor whose high side loses about 70% of nominal pool depth, which raises vapor-bypass risk.

| Slope | Volume ratio | Drainage time cut | Dead-puddle cut | Holdup cut | Floor-coking cut | Pressure-drop cut | Wedge index | Balance score |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
{arow('3.0')}
{arow('5.5', True)}
{arow('8.0')}

**Optimal slope: 5.5 deg.** At 5.5 deg, drainage time falls 71.1%, dead-puddle volume falls 70.5%, liquid holdup falls 35.2%, floor coking falls 78.4%, and pressure drop falls 8.8%, while the shallow end still keeps about half the nominal pool depth. 8 deg drains a bit faster but loses too much high-side liquid depth.

### B. Sloped bottom crude entry ()
The bottom crude-entry duct / intake floor is sloped at the same 5.5 deg, left low and right high. This gives gravity-assisted bottoms drainage, sediment and asphaltene knock-out, and a smoother low-turbulence entry into the horizontal flash / sawtooth train.

| Case | Sediment / asphaltene knock-out | Inlet turbulence cut | Gravity drainage gain |
|---|---:|---:|---:|
| Worst | {cw['crude_entry']['sediment_asphaltene_knockout_pct']}% | {cw['crude_entry']['inlet_turbulence_reduction_pct']}% | {cw['crude_entry']['gravity_assisted_bottoms_drainage_gain_pct']}% |
| Middle | {cm['crude_entry']['sediment_asphaltene_knockout_pct']}% | {cm['crude_entry']['inlet_turbulence_reduction_pct']}% | {cm['crude_entry']['gravity_assisted_bottoms_drainage_gain_pct']}% |
| Best | {cb['crude_entry']['sediment_asphaltene_knockout_pct']}% | {cb['crude_entry']['inlet_turbulence_reduction_pct']}% | {cb['crude_entry']['gravity_assisted_bottoms_drainage_gain_pct']}% |

### C. Direction head-to-head ()
At 5.5 deg across an 11.0 m base, the hydrostatic head is {h['hydrostatic_head_m']} m ({h['hydrostatic_head_kpa']} kPa, {h['hydrostatic_head_psi']} psi). That head is small next to a pumped or pressure-driven transfer, so vapor headroom and hot-metal coking dominate the choice.

| Direction | Vapor headroom over FCC | Sediment away from hot FCC | Bottoms delivery to FCC | Low-turbulence entry | Hot-side coking risk | Composite |
|---|---:|---:|---:|---:|---:|---:|
| A: Left low, right high | {h['A']['vapor_headroom_over_fcc_index']} | {h['A']['sediment_away_from_hot_fcc_index']} | {h['A']['bottoms_delivery_to_fcc_index']} | {h['A']['low_turbulence_entry_index']} | {h['A']['hot_side_coking_risk_index']} | **{h['A']['composite_score']}** |
| B: Left high, right low | {h['B']['vapor_headroom_over_fcc_index']} | {h['B']['sediment_away_from_hot_fcc_index']} | {h['B']['bottoms_delivery_to_fcc_index']} | {h['B']['low_turbulence_entry_index']} | {h['B']['hot_side_coking_risk_index']} | {h['B']['composite_score']} |

**Winner: Direction A, left low and right high.** The higher right side sits over FCC heat and gives extra vapor disengagement space. Sediment drains to the cooler left drip sump, away from the hottest metal. Direction B wins only on gravity delivery of bottoms toward the right-side FCC. {h['reverse_applies_when']}

### D. Furnace heat, power, or surplus ()
Lower wall-fouling thermal resistance and less dead-puddle reboiling cut furnace duty. The saved heat is one quantity. It can cut firing, cut electric-rod import, or become surplus for the ORC. Those uses are alternatives, not added together. Avoided electric import stays at or below the thermal savings. ORC export is the saved heat times ORC efficiency, well below the saved heat.

| Case | Furnace duty saved (MWth) | Share of 93.53 MW staged duty | Avoided electric import (MWe) | Surplus to ORC export (MWe) | Incremental EBITDA ({D}M/yr) |
|---|---:|---:|---:|---:|---:|
| Worst | {cw['furnace_duty_saved_mwth']} | {cw['furnace_duty_saved_pct']}% | {cw['avoided_electric_import_mwe']} | {cw['surplus_heat_to_orc_export_mwe']} | {cw['incremental_ebitda_musd_yr']} |
| Middle | {cm['furnace_duty_saved_mwth']} | {cm['furnace_duty_saved_pct']}% | {cm['avoided_electric_import_mwe']} | {cm['surplus_heat_to_orc_export_mwe']} | {cm['incremental_ebitda_musd_yr']} |
| Best | {cb['furnace_duty_saved_mwth']} | {cb['furnace_duty_saved_pct']}% | {cb['avoided_electric_import_mwe']} | {cb['surplus_heat_to_orc_export_mwe']} | {cb['incremental_ebitda_musd_yr']} |

Middle-case split of the 3.37 MWth saved: {cm['fouling_resistance_heat_saved_mwth']} MWth from lower fouling resistance and {cm['dead_puddle_reboil_heat_saved_mwth']} MWth from less dead-puddle reboil. Incremental EBITDA uses the larger single energy credit plus maintenance, not both energy paths. Tier tables above include this V3 increment and a small internals cost. Syldrun commercial credit remains {D}0.
"""

marker = "## Inclined/Declined Tooth-Base"
if marker in res:
    res = res[: res.index(marker)].rstrip + "\n"
res = res.rstrip + "\n" + v3
wfile("RESULTS.md", res)

inc = open(os.path.join(RUN, "backup-v2", "INCLUSION-MATRIX.md"), encoding="utf-8").read
inc = inc.replace("INCLUSION MATRIX V2 GRAND MASTER", "INCLUSION MATRIX V3 FINAL")
inc = inc.replace("through ", "through ")
inc = inc.replace("All 16 Dec 26 Anchors Included & Verified", "All 17 Dec 26 Anchors Included & Verified")
inc = inc.rstrip + "\n| HOILSLOPE26 - Inclined/declined tooth floors, sloped crude entry, left-low/right-high direction |  tooth-floor incline/decline keeping the same volume, plus  sloped crude entry,  left-low/right-high direction, and  furnace heat/power/surplus | , , ,  (2026-12-26) | Main combine + sim_13 + RESULTS + V3 Schematic | sim_13 / test_16, test_17, test_18 | SIMMED & VERIFIED | the | Direction A selected; Direction B kept where gravity-only FCC drain applies |\n"
wfile("INCLUSION-MATRIX.md", inc)

cov = open(os.path.join(RUN, "backup-v2", "SIM-COVERAGE.md"), encoding="utf-8").read
cov = cov.replace("SIM COVERAGE V2 GRAND MASTER", "SIM COVERAGE V3 FINAL")
cov = cov.replace("Every one of the 16 Dec 26 anchor knobs", "Every one of the 17 Dec 26 anchor knobs")
cov = cov.replace("15/15 passing", "18/18 passing")
cov = cov.replace("16 anchors verified", "17 anchors verified")
cov = cov.rstrip + "\n| HOILSLOPE26 | sim_13_sloped_tooth_floors_and_crude_entry | test_16, test_17, test_18 | Yes | 5.5 deg optimum, Direction A winner, furnace duty saved 2.2/3.6/5.0%, energy conserved |\n"
wfile("SIM-COVERAGE.md", cov)

nom = open(os.path.join(RUN, "backup-v2", "NO-MISSES-AUDIT.md"), encoding="utf-8").read
nom = nom.replace("NO-MISSES VERBATIM AUDIT V2 GRAND MASTER", "NO-MISSES VERBATIM AUDIT V3 FINAL")
nom = nom.replace("-", "-")
nom = nom.replace("**29**", f"**{COMBINE['dec26_oil_supplement_ids']}**")
nom = nom.replace("**7,701**", f"**{tot:,}**")
nom = nom.replace(
    "**16** (12 V1 initial + 1 V1 live  + 3 V2 live , -, )",
    "**17** (16 through V2 + 1 V3 slope knob covering , , , )",
)
nom = nom.replace("Newly added with dedicated sims & tests:** 16", "Newly added with dedicated sims & tests:** 17")
nom = nom.replace("15 / 15 (100%)", "18 / 18 (100%)")
wfile("NO-MISSES-AUDIT.md", nom)

skip = open(os.path.join(RUN, "backup-v2", "SKIPPED-AND-LOW-RANKED.md"), encoding="utf-8").read
skip = skip.replace("V2 GRAND MASTER", "V3 FINAL")
skip = skip.replace("3,128", f"{COMBINE['catalog_total_items']:,}")
skip = skip.replace("9,781,256", f"{COMBINE['total_directed_pairs']:,}")
skip = skip.replace("4,890,628", f"{COMBINE['total_unordered_pairs']:,}")
wfile("SKIPPED-AND-LOW-RANKED.md", skip)

safe = open(os.path.join(RUN, "backup-v2", "SAFE-SUMMARY.md"), encoding="utf-8").read
safe = safe.replace("SAFE EXECUTIVE SUMMARY V2", "SAFE EXECUTIVE SUMMARY V3")
safe = safe.rstrip + "\n- **Sloped chamber floors and crude entry:** Internal floors and the crude-entry floor are sloped about 5.5 deg, left low and right high, keeping the same internal volume, draining liquid to low-corner outlets, and reducing furnace heat demand. Details stay under mutual NDA.\n"
wfile("SAFE-SUMMARY.md", safe)

png_b64 = base64.b64encode(open(os.path.join(RUN, "OIL-VACUUM-REFINERY-V3-FINAL-SCHEMATIC-2026-12-26.png"), "rb").read).decode("ascii")

def fmt(x):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html.escape(x))

blocks = []
in_ul = False
in_table = False
for line in open(os.path.join(RUN, "RESULTS.md"), encoding="utf-8").read.splitlines:
    s = line.strip
    if s.startswith("|") and s.endswith("|"):
        if in_ul:
            blocks.append("</ul>")
            in_ul = False
        cells = [c.strip for c in s[1:-1].split("|")]
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if not in_table:
            blocks.append("<table><thead><tr>" + "".join(f"<th>{fmt(c)}</th>" for c in cells) + "</tr></thead><tbody>")
            in_table = True
        else:
            blocks.append("<tr>" + "".join(f"<td>{fmt(c)}</td>" for c in cells) + "</tr>")
        continue
    if in_table:
        blocks.append("</tbody></table>")
        in_table = False
    if s.startswith("# "):
        blocks.append(f"<h1>{fmt(s[2:])}</h1>")
    elif s.startswith("## "):
        blocks.append(f"<h2>{fmt(s[3:])}</h2>")
    elif s.startswith("### "):
        blocks.append(f"<h3>{fmt(s[4:])}</h3>")
    elif s.startswith("- "):
        if not in_ul:
            blocks.append("<ul>")
            in_ul = True
        blocks.append(f"<li>{fmt(s[2:])}</li>")
    elif s == "":
        if in_ul:
            blocks.append("</ul>")
            in_ul = False
    else:
        if in_ul:
            blocks.append("</ul>")
            in_ul = False
        blocks.append(f"<p>{fmt(s)}</p>")
if in_table:
    blocks.append("</tbody></table>")
if in_ul:
    blocks.append("</ul>")

schem = f'<div class="schem"><h2>V3 Final CAD Schematic (the project - Dec 26, 2026)</h2><img src="data:image/png;base64,{png_b64}" style="width:100%; border:1px solid #1e293b;"/></div>'
html_body = "\n".join(blocks)
needle = "<h2>2. V2 Breakthrough"
if needle in html_body:
    html_body = html_body.replace(needle, schem + "\n<div style='page-break-before:always;'></div>\n" + needle, 1)
else:
    html_body = schem + html_body

doc = (
    '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/>'
    '<title>Step 4 V3 Final Oil Vacuum Refinery - Dec 26, 2026</title>'
    '<style>@page { size: letter landscape; margin: 0.36in; } '
    'body { font-family: -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 8.5pt; line-height: 1.31; color: #0f172a; } '
    'h1 { font-size: 13.5pt; color: #0f2942; border-bottom: 2px solid #0f2942; padding-bottom: 3px; } '
    'h2 { font-size: 10.6pt; color: #16426b; margin: 7px 0 4px 0; } '
    'h3 { font-size: 9.2pt; color: #1e3a8a; margin: 6px 0 3px 0; } '
    'table { border-collapse: collapse; width: 100%; margin: 4px 0 6px 0; font-size: 7.6pt; } '
    'th, td { border: 1px solid #cbd5e1; padding: 3px 5px; text-align: left; } '
    'th { background: #f1f5f9; }</style></head><body>'
    + html_body
    + "</body></html>\n"
)
wfile("step4/results-v3.html", doc)
print("WROTE_V3_REPORTS", "tiers_replaced", replaced)
