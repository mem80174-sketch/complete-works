import os, json, hashlib, tarfile, re, html
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/coal-stack-refinery-step4-"
V3D = RUN + "/v3-step4"
D3 = json.load(open(V3D + "/SIM-V3-RESULTS.json"))
D2 = json.load(open(RUN + "/step4/SIM-V2-RESULTS.json"))
V1 = json.load(open(RUN + "/step4/COAL-STEP4-SUMMARY.json"))["sims"]
C3 = json.load(open(V3D + "/step4/COAL-STEP4-V3-SUMMARY.json"))
C1 = json.load(open(RUN + "/step4/COAL-STEP4-SUMMARY.json"))
O = ["worst", "mid", "best"]

def f(x, dec=2):
    if x is None: return "n/a"
    if isinstance(x, (int, float)):
        return f"{x:,.0f}" if dec == 0 else f"{x:,.{dec}f}"
    return str(x)
def j(vals, dec=2): return " / ".join(f(v, dec) for v in vals)
def t3(s, k): return [D3[s][c][k] for c in O]

L = []; A = L.append
A("# Closed-Loop Coal-Stack & Sub-Furnace Refinery Retrofit - Step 4 v3 Results (Master Row #451)")
A("")
A("- Date: Tuesday, December 22, 2026 (PT). . Private / unfiled.")
A("- v3 trigger: project approved \"\" (), folding 3 final low-CapEx tweaks into #451.")
A("- v1 and v2 files are kept unchanged (checksums re-verified by unit test 21; copies in v1-baseline/ and v2-baseline/).")
A("- First-order physics, chemistry and economics pointers, not proof. Conservation of mass, heat, acid, carbon and ash enforced; no over-unity. Syldrun stays out of all commercial savings models (). Trade secrets, sealed and nuclear items kept separate.")
A("- Provenance: the 3 v3 tweaks (cenosphere skimming, activated-carbon compliance shield, lean starter pod) were included as an optional configuration and adopted by project with .")
A("- Logging note:  was appended verbatim. The text of  and  was not available to this run, so those two messages were not reconstructed; a note in the words log records this.")
A("")
A("## 1. The 3 v3 tweaks")
A("")
A("1. v3-1 Floating cenosphere skimming from the top of the existing hydrocyclone/leach tank before geopolymer mixing. Recoverable cenospheres 0.5% / 1.2% / 2.0% of fresh fly ash; price $1,000 / $1,600 / $2,400 per t; skimmer + drying/bagging CapEx $2.0M / $1.5M / $1.0M at 500 MW. Skimmed mass is subtracted from ash solids going to blocks.")
A("2. v3-2 Self-supplied activated-carbon Hg/heavy-metal injection plus wet oxidizing NOx/SO2 compliance shield. A 2% / 2.5% / 3% metered slip of the site coal-to-carbon output is used as PAC and subtracted from carbon sales. Avoided utility chemical spend $1.0M / $2.0M / $3.0M per yr at 500 MW, minus injection/oxidizer CapEx and OpEx. Tier C ash-only has no carbon line, so it buys PAC.")
A("3. v3-3 Lean 5% containerized slip-stream starter pod (~25 MW_e): ash-only + fail-open damper + on-site SO2 acid + cenosphere skimmer + mixed REO + geopolymer blocks, no carbon line, no CO2 regenerator, no REO polishing. Same 0.7 scaling exponent + 15% container factor as the v2 pod.")
A("")
A("## 2. v1 vs v2 vs v3 economics, 500 MW Full Hub (Worst / Mid / Best)")
A("")
A("| Metric | v1 | v2 | v3 |")
A("|---|---|---|---|")
A("| Ash processed (t/yr) | " + j([V1["plant_500mw_full4"][c]["total_ash_proc_tpy"] for c in O], 0) + " | " + j([D2["full_500_v2"][c]["ash_processed_tpy"] for c in O], 0) + " | " + j(t3("full_500_v3", "ash_processed_tpy"), 0) + " |")
A("| Geopolymer blocks (M 20-kg/yr) | " + j([V1["plant_500mw_full4"][c]["geo_blocks_m"] for c in O]) + " | " + j([D2["full_500_v2"][c]["geo_blocks_m"] for c in O]) + " | " + j(t3("full_500_v3", "geo_blocks_m")) + " |")
A("| CapEx ($M) | " + j([V1["plant_500mw_full4"][c]["capex_m"] for c in O]) + " | " + j([D2["full_500_v2"][c]["capex_m"] for c in O]) + " | " + j(t3("full_500_v3", "capex_m")) + " |")
A("| OpEx ($M/yr) | " + j([V1["plant_500mw_full4"][c]["opex_m"] for c in O]) + " | " + j([D2["full_500_v2"][c]["opex_m"] for c in O]) + " | " + j(t3("full_500_v3", "opex_m")) + " |")
A("| Net cash flow ex-45Q ($M/yr) | " + j([V1["plant_500mw_full4"][c]["net_cf_m"] for c in O]) + " | " + j([D2["full_500_v2"][c]["net_ex45q_m"] for c in O]) + " | " + j(t3("full_500_v3", "net_ex45q_m")) + " |")
A("| Net cash flow incl-45Q ($M/yr) | n/a | " + j([D2["full_500_v2"][c]["net_incl45q_m"] for c in O]) + " | " + j(t3("full_500_v3", "net_incl45q_m")) + " |")
A("| Payback ex-45Q (yr) | " + j([V1["plant_500mw_full4"][c]["payback_yr"] for c in O]) + " | " + j([D2["full_500_v2"][c]["payback_ex45q_yr"] for c in O]) + " | " + j(t3("full_500_v3", "payback_ex45q_yr")) + " |")
A("| Payback incl-45Q (yr) | n/a | " + j([D2["full_500_v2"][c]["payback_incl45q_yr"] for c in O]) + " | " + j(t3("full_500_v3", "payback_incl45q_yr")) + " |")
A("")
A("## 3. All scenarios side by side (Worst / Mid / Best)")
A("")
A("| Scenario | Version | CapEx ($M) | Net ex-45Q ($M/yr) | Net incl-45Q ($M/yr) | Payback ex-45Q (yr) | Payback incl-45Q (yr) |")
A("|---|---|---|---|---|---|---|")
def add(nm, ver, cap, nex, nin, pex, pin):
    A("| " + nm + " | " + ver + " | " + cap + " | " + nex + " | " + nin + " | " + pex + " | " + pin + " |")
rows = [
 ("500 MW Full Hub", "v1", V1["plant_500mw_full4"], "net_cf_m", "payback_yr", False),
 ("500 MW Full Hub", "v2", D2["full_500_v2"], "net_ex45q_m", "payback_ex45q_yr", True),
 ("500 MW Full v3 Hub", "v3", D3["full_500_v3"], "net_ex45q_m", "payback_ex45q_yr", True),
 ("500 MW Tier C Ash-Only", "v1", V1["plant_500mw_ash_only_tierC"], "net_cf_m", "payback_yr", False),
 ("500 MW Tier C Ash-Only + ZLD + Polishing", "v2", D2["tierC_500_v2"], "net_ex45q_m", "payback_ex45q_yr", True),
 ("500 MW Tier C Ash-Only + Cenospheres + ZLD + Polishing", "v3", D3["tierC_500_v3"], "net_ex45q_m", "payback_ex45q_yr", True),
 ("5% 25 MW_e Starter Pod (full-featured)", "v2", D2["pod_25_v2"], "net_ex45q_m", "payback_ex45q_yr", True),
 ("Lean 5% 25 MW_e Starter Pod", "v3", D3["lean_pod_25_v3"], "net_ex45q_m", "payback_ex45q_yr", True),
 ("500 MW + 100 kt/yr Legacy Pond (#383)", "v1 mid", None, None, None, False),
]
for nm, ver, d, nk, pk, has45 in rows:
    if d is None: continue
    add(nm, ver, j([d[c]["capex_m"] for c in O]), j([d[c][nk] for c in O]),
        j([d[c]["net_incl45q_m"] for c in O]) if has45 else "n/a",
        j([d[c][pk] for c in O]),
        j([d[c]["payback_incl45q_yr"] for c in O]) if has45 else "n/a")
for nm, ver, d, nk, pk in [("500 MW + 100 kt/yr Legacy Pond (#383)", "v1", V1["plant_500mw_plus_100kt_pond"], "net_cf_m", "payback_yr"),
                          ("500 MW + 100 kt/yr Legacy Pond (#383)", "v2", D2["pond_500_v2"], "net_ex45q_m", "payback_ex45q_yr"),
                          ("500 MW + 100 kt/yr Legacy Pond (#383)", "v3", D3["pond_500_v3"], "net_ex45q_m", "payback_ex45q_yr"),
                          ("1,000 MW Full Hub", "v1", V1["plant_1000mw_full4"], "net_cf_m", "payback_yr"),
                          ("1,000 MW Full Hub", "v2", D2["full_1000_v2"], "net_ex45q_m", "payback_ex45q_yr"),
                          ("1,000 MW Full v3 Hub", "v3", D3["full_1000_v3"], "net_ex45q_m", "payback_ex45q_yr")]:
    v1 = ver == "v1"
    add(nm, ver + " (mid)", f(d["mid"]["capex_m"]), f(d["mid"][nk]), "n/a" if v1 else f(d["mid"]["net_incl45q_m"]),
        f(d["mid"][pk]), "n/a" if v1 else f(d["mid"]["payback_incl45q_yr"]))
A("")
A("## 4. v3-1 Cenospheres and v3-2 compliance shield (500 MW Full v3, Worst / Mid / Best)")
A("")
A("| Item | Worst | Mid | Best |")
A("|---|---:|---:|---:|")
for lab, k, dec in [("Fresh fly ash (t/yr)", "fly_ash_tpy", 0), ("Cenospheres skimmed (t/yr)", "cenospheres_tpy", 0),
                    ("Cenosphere revenue ($M/yr)", "cenosphere_rev_m", 2), ("Geopolymer revenue given up by skimming ($M/yr)", "geo_rev_lost_to_ceno_m", 2),
                    ("Coal-to-carbon output (t/yr)", "c_prod_tpy", 0), ("Activated-carbon share made (t/yr)", "activated_carbon_made_tpy", 0),
                    ("Internal PAC slip (t/yr)", "pac_internal_tpy", 0), ("Carbon sold after slip (t/yr)", "c_sold_tpy", 0),
                    ("Forgone carbon sales ($M/yr)", "carbon_forgone_sales_m", 2), ("Avoided compliance chemical spend ($M/yr)", "compliance_savings_m", 2),
                    ("Shield net benefit ($M/yr)", "shield_net_m", 2), ("Shield CapEx ($M)", "shield_capex_m", 2)]:
    A("| " + lab + " | " + " | ".join(f(v, dec) for v in t3("full_500_v3", k)) + " |")
A("| Tier C ash-only purchased PAC (t/yr) | " + " | ".join(f(v, 0) for v in t3("tierC_500_v3", "pac_purchased_tpy")) + " |")
A("| Tier C ash-only purchased PAC cost ($M/yr) | " + " | ".join(f(v) for v in t3("tierC_500_v3", "pac_purchased_cost_m")) + " |")
A("")
A("Honest notes: cenospheres are usually well under a few percent of fly ash, and recovery depends on wet lagoons vs dry handling; pond-ash cenospheres are not credited. The compliance savings are avoided-spend assumptions, not quotes. Spent PAC is captured with the fly ash downstream and ends up in the ash stream; its small mass is not credited as a product.")
A("")
A("## 5. Lean 5% starter pod vs v2 full-featured pod (Worst / Mid / Best)")
A("")
A("| Pod metric | v2 full pod | v3 lean pod |")
A("|---|---|---|")
for lab, k, dec in [("CapEx ($M)", "capex_m", 2), ("OpEx ($M/yr)", "opex_m", 2), ("Net ex-45Q ($M/yr)", "net_ex45q_m", 2),
                    ("Payback ex-45Q (yr)", "payback_ex45q_yr", 2), ("Ash processed (t/yr)", "ash_processed_tpy", 0)]:
    A("| " + lab + " | " + j([D2["pod_25_v2"][c][k] for c in O], dec) + " | " + j(t3("lean_pod_25_v3", k), dec) + " |")
A("| Net incl-45Q ($M/yr) | " + j([D2["pod_25_v2"][c]["net_incl45q_m"] for c in O]) + " | " + j(t3("lean_pod_25_v3", "net_ex45q_m")) + " (no CO2 capture, so no 45Q) |")
A("| Cenospheres (t/yr) | n/a | " + j(t3("lean_pod_25_v3", "cenospheres_tpy"), 0) + " |")
A("| Mixed REO (kg/yr) | " + j([D2["pod_25_v2"][c]["reo_mixed_kg"] for c in O], 0) + " | " + j(t3("lean_pod_25_v3", "reo_mixed_kg"), 0) + " |")
A("")
A("The lean pod roughly halves CapEx, but it also drops the carbon-line revenue, so its mid net cash flow ($" + f(D3["lean_pod_25_v3"]["mid"]["net_ex45q_m"]) + "M/yr) is below the v2 pod ($" + f(D2["pod_25_v2"]["mid"]["net_ex45q_m"]) + "M/yr ex-45Q). Its mid payback (" + f(D3["lean_pod_25_v3"]["mid"]["payback_ex45q_yr"]) + " yr) is better than the v2 pod (" + f(D2["pod_25_v2"]["mid"]["payback_ex45q_yr"]) + " yr ex-45Q).")
A("")
A("## 6. Updated Step 4 combine and NO-MISSES counts")
A("")
A("| Count | v1 run | v3 run |")
A("|---|---:|---:|")
for lab, k in [("Items combined", "items_total"), ("Directed two-way pairs (0 skipped)", "pairs_directed"), ("Master rows (unique)", "master_rows_unique"),
               ("Words-log entries checked", "words_master_entries_checked"), ("Ideas / instructions found", "ideas_found"),
               ("Chat-only entries", "chat_only"), ("Bottom-2% pairs cycled back", "lowq_cycled_back")]:
    A("| " + lab + " | " + f(C1[k], 0) + " | " + f(C3[k], 0) + " |")
A("| Hub-fair top10_concentration | " + str(C1["top10_concentration"]) + " | " + str(C3["top10_concentration"]) + " |")
A("| Max hub share of top-10 lists | " + f(C1["max_hub_share"] * 100) + "% | " + f(C3["max_hub_share"] * 100) + "% |")
A("| Hubs above 40% | " + str(len(C1["flagged_hubs_gt_40pct"])) + " | " + str(len(C3["flagged_hubs_gt_40pct"])) + " |")
A("")
A("Top numbered master-row partners for #451 in v3: " + ", ".join("#" + str(x["row"]) + " (" + str(x["two_way"]) + ")" for x in C3["inv451_top_master_rows"][:10]) + ".")
A("")
A("New synergies: the scorer is tag-based, so the three new v3 knobs did not surface a new physical synergy on their own; their top partners were unrelated tag overlaps (for example GPU/latch items for cenospheres and hull items for the lean pod). The real links are by design: cenosphere skimming sits in the existing hydrocyclone/leach sorting stage, the PAC slip comes from the coal-to-carbon line, and the lean pod uses #152/#153 container packaging. #152/#153 remain among the top partners for #451.")
A("")
A("## 7. Updated tier options")
A("")
A("### Tier C - Commercial")
A("- C1: Stack side-stream + fail-open damper + ash-only pod with on-site acid leach, ZLD, starter REO polishing, cenosphere skimmer, and purchased-PAC compliance shield (optional add-on).")
A("- C2: Lean 5% containerized starter pod (~25 MW_e) with cenosphere skimmer and fail-open damper.")
A("- C3: Brownfield substation grid-buffer pack (#3 Wellspring, #353, #379, #384).")
A("")
A("### Tier M - Middle / rugged industrial")
A("- M1: Full 4-angle v3 hub with cenosphere skimming and self-supplied activated-carbon compliance shield.")
A("- M2: M1 plus 100 kt/yr legacy pond remediation (#383 Flash-Joule, off-peak).")
A("- M3: Surplus-acid route switched to ammonium-sulfate fertilizer where markets beat gypsum (alternate, not additive).")
A("")
A("### Tier P - Private / top-end best")
A("- P1: Full modular compute/power campus co-location in site-cast geopolymer panels.")
A("- P2: Oxy-fuel / syngas upgrade with concentrated CO2 stream.")
A("- P3: Future Syldrun control-layer hook, excluded from commercial outreach ().")
A("")
A("## 8. Unit tests")
A("")
A("test_sim_coal_stack_v3.py: 21 of 21 test methods PASS (15 carried forward from v2, re-applied to v3 outputs, plus 6 new: cenosphere mass subtracted from geopolymer solids, internal PAC subtracted from carbon sales, Tier C ash-only buys PAC, lean pod excludes carbon/CO2/polishing, carbon balance, v1/v2 files unchanged).")
A("")
A("Next per the filing order: prior-patent search, then prior-art screen, then drawings, then claims. Nothing filed, sent, paid or published.")
md = "\n".join(L) + "\n"
assert "\u2014" not in md and "\u2013" not in md
open(RUN + "/RESULTS-V3.md", "w").write(md)

styles = getSampleStyleSheet()
h1 = ParagraphStyle("h1", parent=styles["Heading1"], fontSize=13, spaceAfter=6)
h2 = ParagraphStyle("h2", parent=styles["Heading2"], fontSize=10.5, spaceBefore=8, spaceAfter=3)
body = ParagraphStyle("b", parent=styles["Normal"], fontSize=8.2, leading=10.6, spaceAfter=2)
cell = ParagraphStyle("c", parent=styles["Normal"], fontSize=6.8, leading=8.4)
def inl(x): return html.escape(x)
story = []; lines = md.split("\n"); i = 0
while i < len(lines):
    ln = lines[i]
    if ln.startswith("|"):
        tbl = []
        while i < len(lines) and lines[i].startswith("|"):
            cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                tbl.append([Paragraph(inl(c), cell) for c in cells])
            i += 1
        ncol = max(len(r) for r in tbl)
        avail = letter[0] - 80
        first = avail * (0.34 if ncol <= 4 else 0.24)
        widths = [first] + [(avail - first) / (ncol - 1)] * (ncol - 1)
        tb = Table(tbl, colWidths=widths, repeatRows=1)
        tb.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey), ("GRID", (0, 0), (-1, -1), 0.4, colors.grey), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        story.append(tb); story.append(Spacer(1, 4)); continue
    if ln.startswith("## "): story.append(Paragraph(inl(ln[3:]), h2))
    elif ln.startswith("# "): story.append(Paragraph(inl(ln[2:]), h1))
    elif ln.strip(): story.append(Paragraph(inl(ln), body))
    i += 1
pdf = RUN + "/RESULTS-V3.pdf"
SimpleDocTemplate(pdf, pagesize=letter, leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40).build(story)

P = "/workspace/legal/private-ideas/2026-12-22-coal-stack-subfurnace-refinery-step4.md"
pt = open(P).read()
if "## v3" not in pt:
    x = D3["full_500_v3"]
    pt = pt.rstrip("\n") + "\n\n## v3 (project: \"\", , Dec 22, 2026 PT)\n\n" + \
      "- v3 results: " + RUN + "/RESULTS-V3.md and " + RUN + "/RESULTS-V3.pdf\n" + \
      "- Sim: v3-step4/sim_coal_stack_v3.py; tests: v3-step4/test_sim_coal_stack_v3.py (21/21 PASS); combine: v3-step4/step4/COAL-STEP4-V3-SUMMARY.json\n" + \
      "- 500 MW Full v3 Hub net ex-45Q: $" + "M / $".join(f(x[c]["net_ex45q_m"]) for c in O) + "M per yr; incl-45Q: $" + "M / $".join(f(x[c]["net_incl45q_m"]) for c in O) + "M per yr.\n" + \
      "- Lean 5% pod CapEx: $" + "M / $".join(f(v) for v in t3("lean_pod_25_v3", "capex_m")) + "M.\n" + \
      "- v1 and v2 files kept unchanged. Nothing filed, sent, paid or published.\n"
    open(P, "w").write(pt)
os.chmod(P, 0o600)

for root, dirs, files in os.walk(RUN):
    os.chmod(root, 0o700)
    for fn in files: os.chmod(os.path.join(root, fn), 0o600)
snap = RUN + "/SNAPSHOT-COAL-STACK-STEP4-V3-.tgz"
with tarfile.open(snap, "w:gz") as tf:
    for fn in sorted(os.listdir(RUN)):
        if fn.startswith("SNAPSHOT-"): continue
        tf.add(os.path.join(RUN, fn), arcname=fn)
os.chmod(snap, 0o600)
h = hashlib.sha256(open(snap, "rb").read()).hexdigest()
open(snap + ".sha256", "w").write(h + "  " + os.path.basename(snap) + "\n")
os.chmod(snap + ".sha256", 0o600)
print("built", os.path.getsize(pdf), h)
