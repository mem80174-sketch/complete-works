import os, json, hashlib, tarfile, re, html
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/coal-stack-refinery-step4-"
D = json.load(open(RUN + "/step4/SIM-V2-RESULTS.json"))
V1 = json.load(open(RUN + "/step4/COAL-STEP4-SUMMARY.json"))["sims"]
O = ["worst", "mid", "best"]

def f(x, dec=2):
    if x is None: return "n/a"
    if isinstance(x, (int, float)):
        if dec == 0: return f"{x:,.0f}"
        return f"{x:,.{dec}f}"
    return str(x)

def row(label, vals, dec=2, unit=""):
    return "| " + label + " | " + " | ".join(f(v, dec) + unit for v in vals) + " |"

def trio(s, k): return [D[s][c][k] for c in O]

L = []
A = L.append
A("# Closed-Loop Coal-Stack & Sub-Furnace Refinery Retrofit - Step 4 v2 Results (Master Row #451)")
A("")
A("- Date: Tuesday, December 22, 2026 (PT). . Private / unfiled.")
A("- v2 trigger: project asked \"Ok can it be improved?\" () and approved all 5 physics-backed upgrades with \"All please\" ().")
A("- v1 files are kept unchanged in this folder (and copied to v1-baseline/) for side-by-side comparison.")
A("- First-order physics, chemistry and economics pointers, not proof. Conservation of mass, energy and chemistry enforced; no over-unity. Syldrun stays out of all commercial savings models ().")
A("- Provenance: upgrades v2-3 (REO polishing), v2-4 (fail-open damper) and v2-5 (5% starter pod) began as optional engineering choices A1-A3 in the v1 sealed file; project adopted them with . Upgrades v2-1 and v2-2 are optional heat/acid accounting upgrades adopted by the same approval. Nothing filed, sent, paid or published.")
A("")
A("## 1. The 5 v2 upgrades")
A("")
A("1. v2-1 Strict flue waste-heat budget partition: bin + curing first, then #379 WHR sized to keep net auxiliary power positive, then #321-style ZLD wash-water evaporation, then low-temperature CO2 capture on what is left (no main-turbine steam).")
A("2. v2-2 Strict on-site SO2 acid budget partition: primary ash/REE leach + alumina leach first, surplus acid to FGD gypsum (ammonium-sulfate fertilizer as alternate, not additive), plus gallium, germanium and lithium recovery.")
A("3. v2-3 Downstream ion-exchange / membrane REO polishing to separated magnet-grade oxides (80% / 86% / 92% separation recovery; separated price $75 / $95 / $110 per kg).")
A("4. v2-4 Automatic fail-open bypass damper on the stack side-stream duct in every commercial and industrial case (no forced outage).")
A("5. v2-5 5% containerized slip-stream starter pod (~25 MW_e equivalent, #152/#153 container packaging).")
A("")
A("## 2. v1 vs v2 economics, 500 MW Full Hub (Worst / Mid / Best)")
A("")
A("| Metric | v1 Worst | v1 Mid | v1 Best | v2 Worst | v2 Mid | v2 Best |")
A("|---|---:|---:|---:|---:|---:|---:|")
v1f = V1["plant_500mw_full4"]; v2f = D["full_500_v2"]
def cmp_row(label, k1, k2, dec=2, pre=""):
    return "| " + label + " | " + " | ".join(pre + f(v1f[c][k1], dec) for c in O) + " | " + " | ".join(pre + f(v2f[c][k2], dec) for c in O) + " |"
A(cmp_row("Ash processed (t/yr)", "total_ash_proc_tpy", "ash_processed_tpy", 0))
A(cmp_row("REO output (kg/yr; v1 mixed, v2 separated)", "reo_kg_yr", "reo_separated_kg", 0))
A(cmp_row("Geopolymer blocks (M 20-kg/yr)", "geo_blocks_m", "geo_blocks_m"))
A(cmp_row("CapEx ($M)", "capex_m", "capex_m", 2, "$"))
A(cmp_row("OpEx ($M/yr)", "opex_m", "opex_m", 2, "$"))
A(cmp_row("Net cash flow ex-45Q ($M/yr)", "net_cf_m", "net_ex45q_m", 2, "$"))
A("| Net cash flow incl-45Q ($M/yr) | n/a | n/a | n/a | " + " | ".join("$" + f(v2f[c]["net_incl45q_m"]) for c in O) + " |")
A(cmp_row("Payback ex-45Q (yr)", "payback_yr", "payback_ex45q_yr"))
A("| Payback incl-45Q (yr) | n/a | n/a | n/a | " + " | ".join(f(v2f[c]["payback_incl45q_yr"]) for c in O) + " |")
A("")
A("Reading: v2 adds critical minerals, gypsum, ZLD salts, separated REO pricing and CO2 capture, but also adds CapEx (polishing, ZLD, gypsum, CO2 unit, damper) and OpEx. Ex-45Q net cash flow rises modestly; payback lengthens slightly because of the added CapEx. The 45Q credit ($60 / $72.5 / $85 per t captured) is upside only and subject to eligibility rules.")
A("")
A("## 3. All v2 scenarios (Worst / Mid / Best)")
A("")
names = [("full_500_v2", "500 MW Full v2 Hub"), ("tierC_500_v2", "500 MW Tier C Ash-Only + ZLD + Polishing"),
         ("pod_25_v2", "5% Slip-Stream 25 MW_e Starter Pod"), ("pond_500_v2", "500 MW + 100 kt/yr Legacy Pond (#383 Flash-Joule)"),
         ("full_1000_v2", "1,000 MW Full v2 Hub")]
A("| Scenario | CapEx W/M/B ($M) | Net ex-45Q W/M/B ($M/yr) | Net incl-45Q W/M/B ($M/yr) | Payback ex-45Q W/M/B (yr) | Payback incl-45Q W/M/B (yr) |")
A("|---|---|---|---|---|---|")
for s, nm in names:
    d = D[s]
    A("| " + nm + " | " + " / ".join(f(d[c]["capex_m"]) for c in O) + " | " + " / ".join(f(d[c]["net_ex45q_m"]) for c in O) + " | " +
      " / ".join(f(d[c]["net_incl45q_m"]) for c in O) + " | " + " / ".join(f(d[c]["payback_ex45q_yr"]) for c in O) + " | " +
      " / ".join(f(d[c]["payback_incl45q_yr"]) for c in O) + " |")
A("")
A("v1 reference (net cash flow, payback): 500 MW Tier C ash-only $7.39M / $22.87M / $46.88M, 8.80 / 2.19 / 0.81 yr; 1,000 MW Full mid $70.92M, 2.82 yr; 500 MW + pond mid $57.69M, 2.20 yr.")
A("")
A("Starter pod note: the pod CapEx ($23.07M / $19.24M / $15.96M) is a first-order scale estimate (0.7 exponent plus 15% container factor) from the full-hub cost, well above the earlier $4M-$6M pilot guess in the sealed choices. Treat the pod as a demonstration unit; its worst case does not pay back on cash flow alone.")
A("")
A("## 4. Flue waste-heat budget partition (MW_th, operating average)")
A("")
for s, nm in names:
    A("### " + nm)
    A("")
    A("| Heat use | Worst | Mid | Best |")
    A("|---|---:|---:|---:|")
    A(row("Available flue waste heat", trio(s, "flue_heat_mw")))
    A(row("1) Leaching bin + geopolymer curing", trio(s, "bin_heat_mw")))
    A(row("2) #379 WHR (thermal input)", trio(s, "whr_heat_mw")))
    A(row("3) ZLD wash-water evaporation", trio(s, "zld_heat_mw")))
    A(row("4) CO2 capture regenerator", trio(s, "co2_heat_mw")))
    A(row("Sum of allocated heat", trio(s, "heat_sum_mw")))
    A(row("#379 WHR electric output (MW_e)", trio(s, "whr_mw_e")))
    A(row("Aux load: ID fan + ZLD + polishing + gypsum + CO2 compression (MW_e)", trio(s, "aux_total_mw_e")))
    A(row("Net auxiliary power (MW_e)", trio(s, "net_aux_mw_e")))
    A("")
A("CO2 capture is limited by electricity, not heat: compressing captured CO2 costs about 0.09-0.11 MWh_e per t, and #379 WHR from low-grade flue heat converts only 8%-14%. Holding a positive net-power margin leaves some heat that goes to WHR instead of CO2 regeneration. Pond add-on: the #383 Flash-Joule pulses (18.68 / 12.64 / 8.37 MW_e average) are an off-peak plant load; net auxiliary power including FJ is -18.56 / -12.50 / -8.21 MW_e, drawn from the plant or grid off-peak.")
A("")
A("## 5. On-site SO2 acid budget partition (t/yr H2SO4-equivalent)")
A("")
for s, nm in names:
    d = D[s]
    A("### " + nm)
    A("")
    A("| Acid use | Worst | Mid | Best |")
    A("|---|---:|---:|---:|")
    A(row("SO2 captured (t/yr)", trio(s, "so2_cap_tpy"), 0))
    A(row("On-site acid produced", trio(s, "acid_produced_tpy"), 0))
    A(row("1a) Primary ash + REE/Ga/Ge/Li leach", trio(s, "acid_primary_leach_tpy"), 0))
    A(row("1b) Alumina leach", trio(s, "acid_alumina_tpy"), 0))
    A(row("2) Surplus acid to FGD gypsum", trio(s, "acid_surplus_tpy"), 0))
    A(row("FGD gypsum produced (t/yr)", trio(s, "gypsum_tpy"), 0))
    A(row("Alternate: ammonium sulfate (t/yr, not additive)", trio(s, "nh4sulfate_alt_tpy"), 0))
    A("")
A("Pond add-on: the extra 100 kt/yr pond ash uses up the surplus acid, so alumina recovery is cut to what the remaining acid allows and no gypsum is made. No purchased acid is needed in any scenario.")
A("")
A("## 6. Critical minerals, CO2 and water (500 MW Full v2 Hub, Worst / Mid / Best)")
A("")
A("| Output | Worst | Mid | Best |")
A("|---|---:|---:|---:|")
A(row("Mixed REO recovered (kg/yr)", trio("full_500_v2", "reo_mixed_kg"), 0))
A(row("Separated REO after polishing (kg/yr)", trio("full_500_v2", "reo_separated_kg"), 0))
A(row("  of which scandium subset (kg/yr, not added)", trio("full_500_v2", "sc_subset_of_reo_kg"), 0))
A(row("Gallium (kg/yr)", trio("full_500_v2", "ga_kg"), 0))
A(row("Germanium (kg/yr)", trio("full_500_v2", "ge_kg"), 0))
A(row("Lithium (kg/yr) / LCE (t/yr)", [f(D['full_500_v2'][c]['li_kg'],0) + " / " + f(D['full_500_v2'][c]['lce_t'],1) for c in O]))
A(row("Alumina Al2O3 (t/yr)", trio("full_500_v2", "al2o3_t"), 0))
A(row("FGD gypsum (t/yr)", trio("full_500_v2", "gypsum_tpy"), 0))
A(row("CO2 captured (t/yr)", trio("full_500_v2", "co2_captured_tpy"), 0))
A(row("CO2 captured (% of stack CO2)", trio("full_500_v2", "co2_captured_pct_stack"), 2, "%"))
A(row("  of which mineralized into blocks (t/yr, storage)", trio("full_500_v2", "co2_mineralized_stored_tpy"), 0))
A(row("Wash water recycled (%)", [D['full_500_v2'][c]['recycle_frac']*100 for c in O], 0, "%"))
A(row("ZLD evaporated blowdown (t/yr)", trio("full_500_v2", "zld_evap_tpy"), 0))
A(row("ZLD salts recovered (t/yr)", trio("full_500_v2", "zld_salt_tpy"), 0))
A("")
A("Concentration assumptions (conservative, literature-grounded): US coal-ash REE+Y+Sc means about 330 mg/kg (Powder River Basin) to 585 mg/kg (Appalachian), Springer 2024 compilation of Taggart et al.; v1 REO values 300 / 450 / 650 ppm kept. Gallium about 20-60 ppm in ash (USGS Bulletin 1823 reports about 39-58 ppm), modeled 20 / 30 / 45 ppm. Scandium about 25-40 ppm (USGS), counted inside the REE+Y+Sc basket. Germanium world coal mean about 2.2 ppm, ash enriched, modeled 3 / 6 / 10 ppm for ordinary US utility ash (Ge-rich coals excluded). Lithium modeled 60 / 100 / 150 ppm. Al2O3 content 18% / 22% / 26% (Class F fly ash), recovery 15% / 25% / 35%. Prices are modeling assumptions, not quotes.")
A("")
A("Honest CO2 note: waste-heat-only capture removes 1.06% / 3.47% / 6.22% of stack CO2. Mineralization stores part of the captured CO2 in the blocks; it is not counted twice. Clean N2, water vapor and the remaining CO2 still vent.")
A("")
A("## 7. 5% slip-stream starter pod (Worst / Mid / Best)")
A("")
A("| Pod metric | Worst | Mid | Best |")
A("|---|---:|---:|---:|")
for lab, k, dec in [("Ash processed (t/yr)", "ash_processed_tpy", 0), ("Separated REO (kg/yr)", "reo_separated_kg", 0), ("Gallium (kg/yr)", "ga_kg", 0),
                    ("Germanium (kg/yr)", "ge_kg", 0), ("Alumina (t/yr)", "al2o3_t", 0), ("Geopolymer blocks (M/yr)", "geo_blocks_m", 2),
                    ("CO2 captured (t/yr)", "co2_captured_tpy", 0), ("CapEx ($M)", "capex_m", 2), ("OpEx ($M/yr)", "opex_m", 2),
                    ("Net ex-45Q ($M/yr)", "net_ex45q_m", 2), ("Net incl-45Q ($M/yr)", "net_incl45q_m", 2),
                    ("Payback ex-45Q (yr)", "payback_ex45q_yr", 2), ("Payback incl-45Q (yr)", "payback_incl45q_yr", 2)]:
    A(row(lab, trio("pod_25_v2", k), dec))
A("")
A("## 8. Updated tier options (multiple options per tier)")
A("")
A("### Tier C - Commercial")
A("- C1: Stack side-stream + fail-open damper + ash-only pod with steam-heated on-site acid leach, ZLD, starter REO polishing and geopolymer line (500 MW Tier C v2: CapEx $88.35M / $82.54M / $75.87M; ex-45Q net $7.87M / $24.76M / $51.45M per yr).")
A("- C2: 5% containerized slip-stream starter pod (~25 MW_e equivalent) with fail-open damper, used to prove yields before full scale.")
A("- C3: Brownfield substation grid-buffer pack (#3 Wellspring, #353, #379, #384).")
A("")
A("### Tier M - Middle / rugged industrial")
A("- M1: Full 4-angle v2 hub with heat and acid partitions, critical minerals, gypsum, ZLD, polishing, CO2 capture and damper.")
A("- M2: M1 plus 100 kt/yr legacy pond remediation (#383 Flash-Joule, off-peak power).")
A("- M3: Surplus-acid route switched to ammonium-sulfate fertilizer where local fertilizer markets beat gypsum (alternate, not additive).")
A("")
A("### Tier P - Private / top-end best")
A("- P1: Full modular compute/power campus co-location in site-cast geopolymer panels.")
A("- P2: Oxy-fuel / syngas upgrade giving a concentrated CO2 stream, so capture is no longer limited by dilute-flue waste heat.")
A("- P3: Future Syldrun control-layer hook, excluded from commercial outreach ().")
A("")
A("## 9. Unit tests")
A("")
A("test_sim_coal_stack_v2.py: 15 of 15 test methods PASS. They check v1 baseline reproduction, heat partition sum <= available flue heat, WHR below Carnot, positive net auxiliary power, CO2 regeneration duty, CO2 not double counted with mineralization, acid partition sum <= produced acid, gypsum stoichiometry, mineral recovery bounded by content, solids mass balance, water balance, revenue no-double-counting, monotonic Worst < Mid < Best, pod = 5% slip, damper in every case, and payback consistency.")
A("")
A("Next per the filing order: prior-patent search, then prior-art screen, then drawings, then claims. Nothing filed, sent, paid or published.")
md = "\n".join(L) + "\n"
md = md.replace("\u2014", "-").replace("\u2013", "-")
assert "\u2014" not in md and "\u2013" not in md
open(RUN + "/RESULTS-V2.md", "w").write(md)

# PDF from the markdown
styles = getSampleStyleSheet
h1 = ParagraphStyle("h1", parent=styles["Heading1"], fontSize=13, spaceAfter=6)
h2 = ParagraphStyle("h2", parent=styles["Heading2"], fontSize=10.5, spaceBefore=8, spaceAfter=3)
h3 = ParagraphStyle("h3", parent=styles["Heading3"], fontSize=9.5, spaceBefore=5, spaceAfter=2)
body = ParagraphStyle("b", parent=styles["Normal"], fontSize=8.2, leading=10.6, spaceAfter=2)
cell = ParagraphStyle("c", parent=styles["Normal"], fontSize=7.0, leading=8.6)
def inl(t):
    t = html.escape(t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return t
story = []; lines = md.split("\n"); i = 0
while i < len(lines):
    ln = lines[i]
    if ln.startswith("|"):
        tbl = []
        while i < len(lines) and lines[i].startswith("|"):
            cells = [c.strip for c in lines[i].strip.strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                tbl.append([Paragraph(inl(c), cell) for c in cells])
            i += 1
        ncol = max(len(r) for r in tbl)
        avail = letter[0] - 80
        first = avail * (0.40 if ncol <= 4 else 0.28)
        widths = [first] + [(avail - first) / (ncol - 1)] * (ncol - 1) if ncol > 1 else [avail]
        t = Table(tbl, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey), ("GRID", (0, 0), (-1, -1), 0.4, colors.grey), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
        story.append(t); story.append(Spacer(1, 4)); continue
    if ln.startswith("### "): story.append(Paragraph(inl(ln[4:]), h3))
    elif ln.startswith("## "): story.append(Paragraph(inl(ln[3:]), h2))
    elif ln.startswith("# "): story.append(Paragraph(inl(ln[2:]), h1))
    elif ln.strip: story.append(Paragraph(inl(ln), body))
    i += 1
pdf = RUN + "/RESULTS-V2.pdf"
SimpleDocTemplate(pdf, pagesize=letter, leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40).build(story)

# private pointer v2 section
P = "/workspace/legal/private-ideas/2026-12-22-coal-stack-subfurnace-refinery-step4.md"
pt = open(P).read
if "## v2" not in pt:
    pt = pt.rstrip("\n") + "\n\n## v2 (project approved all 5 upgrades,  / , Dec 22, 2026 PT)\n\n" + \
      "- v2 results: " + RUN + "/RESULTS-V2.md and " + RUN + "/RESULTS-V2.pdf\n" + \
      "- Sim: step4/sim_coal_stack_v2.py; tests: step4/test_sim_coal_stack_v2.py (15/15 PASS); data: step4/SIM-V2-RESULTS.json\n" + \
      "- 500 MW Full v2 Hub net ex-45Q: $" + "M / $".join(f(v2f[c]["net_ex45q_m"]) for c in O) + "M per yr; incl-45Q: $" + "M / $".join(f(v2f[c]["net_incl45q_m"]) for c in O) + "M per yr.\n" + \
      "- 500 MW Full v2 payback ex-45Q: " + " / ".join(f(v2f[c]["payback_ex45q_yr"]) for c in O) + " yr; incl-45Q: " + " / ".join(f(v2f[c]["payback_incl45q_yr"]) for c in O) + " yr.\n" + \
      "- v1 files kept unchanged. Nothing filed, sent, paid or published.\n"
    open(P, "w").write(pt)
os.chmod(P, 0o600)

for root, dirs, files in os.walk(RUN):
    os.chmod(root, 0o700)
    for fn in files: os.chmod(os.path.join(root, fn), 0o600)

snap = RUN + "/SNAPSHOT-COAL-STACK-STEP4-V2-.tgz"
with tarfile.open(snap, "w:gz") as tf:
    for fn in sorted(os.listdir(RUN)):
        if fn.startswith("SNAPSHOT-"): continue
        tf.add(os.path.join(RUN, fn), arcname=fn)
os.chmod(snap, 0o600)
h = hashlib.sha256(open(snap, "rb").read).hexdigest
open(snap + ".sha256", "w").write(h + "  " + os.path.basename(snap) + "\n")
os.chmod(snap + ".sha256", 0o600)
print("built", os.path.getsize(pdf), h)
