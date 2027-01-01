import os, json, hashlib, tarfile, shutil
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak

os.umask(0o077)
RUN_DIR = "/workspace/legal/09-new-ideas/catcher-v2-1-step4-"
V2 = "/workspace/legal/09-new-ideas/catcher-v2-moon-mars-step4-"
S = json.load(open(os.path.join(RUN_DIR, "step4", "CATCHER-V21-STEP4-SUMMARY.json"), encoding="utf-8"))
B = S["sims"]["trip1_regolith_builders_"]
T = S["sims"]["tier_manifests_v3"]

def w600(path, text):
    text = text.replace("\u2014", "-").replace("\u2013", "-").replace("\u2212", "-")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o600)

def bl(c, t, k):
    return B[c][t][k]

build_rows = ""
for c in ["worst", "mid", "best"]:
    x = B[c]
    build_rows += (f"| {c} | {x['shell_mass_t']} | {x['sinter_energy_MWh']} | "
                   f"{bl(c,'P_Now','mars_print_sols'):,.0f} ({'fits' if bl(c,'P_Now','mars_fits_760_sol_window') else 'NO'}) | "
                   f"{bl(c,'P_Full','mars_print_sols'):,.0f} ({'fits' if bl(c,'P_Full','mars_fits_760_sol_window') else 'NO'}) | "
                   f"{bl(c,'P_Now','mars_sintered_mass_in_760_sols_t')} / {bl(c,'P_Full','mars_sintered_mass_in_760_sols_t')} | "
                   f"{bl(c,'P_Now','mars_array_kw_needed_for_760_sols')} / {bl(c,'P_Full','mars_array_kw_needed_for_760_sols')} | "
                   f"{bl(c,'P_Now','moon_14day_sunlit_windows')} / {bl(c,'P_Full','moon_14day_sunlit_windows')} |\n")

tier_rows = ""
names = {"C_NASA": "Tier C - NASA", "M_Military": "Tier M - Military", "P_Now": "Tier P-Now - SpaceX (today's built bots)", "P_Full": "Tier P-Full - SpaceX (the spiders #250/#365/#370)"}
for t in ["C_NASA", "M_Military", "P_Now", "P_Full"]:
    d = T[t]
    tier_rows += (f"| {names[t]} | {d['builders']} | +{d['surface_options_added_t']} | {d['mars_surface_manifest_t']} | {d['moon_surface_manifest_t']} | "
                  f"{d['mars_leftover_worst_t']} / {d['mars_leftover_mid_t']} / {d['mars_leftover_best_t']} | {'YES' if all(d[f'fits_{c}_margin'] for c in ['worst','mid','best']) else 'NO'} |\n")

md = f"""# Catcher v2.1 (#452) - Trip-1 Regolith Builders + Customer Tier Split - Step 4 Update Results

- **Date:** Tuesday, December 22, 2026 (PT)
- **Sole Inventor:** the project (private, unfiled). Nothing filed, sent, paid, or published.
- **Builds on:** Catcher v2 run {V2}/ (Moon + Mars, solar tanker , mini-lander ).
- **New messages:** -, logged verbatim.
- **Combine:** {S['items_total']:,} items, {S['pairs_directed']:,} directed pairs, 0 skipped. Hub-fair top10 concentration {S['top10_concentration']:.4f}; max hub share {S['max_hub_share']*100:.2f}% (0 hubs > 40%).
- **No-misses:** {S['words_master_entries_checked']:,} messages checked, 0 missed; new v2/v2.1 messages found: {S['newly_added_v2_msgs']} (-).
- **Unit tests:** {S['unit_tests']}.
- **Syldrun:** excluded from commercial/filing headlines per  (internal pointer score {S['hsylctl1_standing_pointer_score']}).

## Attribution note on the 6 v2 engineering improvements
The 6 improvements (angled augers + tie cables, catch-lip bumpers, snap-on hexpad kit, tanker array margin + sunshield, hydrolox lunar mini-lander, Phobos/Deimos depot) are optional-originated and stay in sealed/OPTIONAL-DESIGN-SUGGESTIONS-452-V2.md. None of the verbatim messages - names or picks them ( approves the lunar hop mini-lander). They are carried into the tier manifests below as OPTIONS, not as project-locked baseline, until the owner explicitly picks them.

## the new inputs (verbatim)
- : ""
- : ""
- : ""
- : ""
- : "Hit this with a step4 rq please"

## 1. Trip-1 spare-bay regolith 3D-printing builders (P-Now vs P-Full)

Model: hemispherical regolith dome shell. Worst = 300 m^3 interior, 1.5 m wall; mid = 200 m^3, 1.0 m; best = 100 m^3, 0.5 m. Sintering energy 14 / 8 / 4 MJ/kg. Solar 5 / 10 / 15 kW. Spare payload margin after Catcher v2: 44 / 70 / 98 t. P-Full gets only a modest utilization credit (0.70-0.90 vs 0.55-0.80) because the spiders are not built; no invented spider performance.

| Case | Shell mass (t) | Sinter energy (MWh) | Mars sols P-Now | Mars sols P-Full | Sintered t in 760 sols (Now / Full) | Array kW needed for 760 sols (Now / Full) | Moon 14-day sunlit windows (Now / Full) |
|---|---|---|---|---|---|---|---|
{build_rows}
Builder kits fit the spare margin in every case (kits ~5-9.5 t plus ~1.6-3 t of options leave {B['worst']['spare_after_P_Now_kit_and_options_t']}-{B['best']['spare_after_P_Full_kit_and_options_t']} t spare).

**Honest flag:** At 5-15 kW, fully sintered radiation-shield shells finish inside the 760-sol Mars window ONLY in the best case (small 100 m^3 dome, 0.5 m wall, low-energy sintering): {bl('best','P_Now','mars_print_sols')} sols P-Now, {bl('best','P_Full','mars_print_sols')} sols P-Full. In the mid case the builders sinter only ~{bl('mid','P_Now','mars_sintered_mass_in_760_sols_t')}-{bl('mid','P_Full','mars_sintered_mass_in_760_sols_t')} t in 760 sols versus a {B['mid']['shell_mass_t']} t shell, and would need ~{bl('mid','P_Full','mars_array_kw_needed_for_760_sols')}-{bl('mid','P_Now','mars_array_kw_needed_for_760_sols')} kW of array. On the Moon, one 14-day sunlit window is never enough for a sintered shell ({bl('best','P_Full','moon_14day_sunlit_windows')}-{bl('worst','P_Now','moon_14day_sunlit_windows')} windows).

**Honest alternative (optional suggestion, sealed):** cover a landed pressure shell with loose or bagged regolith instead of sintering the whole shield. Excavation energy is ~{B['mid']['loose_cover_energy_MWh']} MWh (mid) versus {B['mid']['sinter_energy_MWh']} MWh to sinter, so the energy limit drops to well under the window; the real limit then becomes excavator/handling throughput, which is not yet measured (needs_sim). Sintered material is kept for pads, paths, landing surfaces and structural blocks.

## 2. Customer tier split () with carried options

| Tier | Builders | Surface options (t) | Mars manifest (t) | Moon manifest (t) | Mars leftover spare (worst / mid / best, t) | Fits spare margin |
|---|---|---|---|---|---|---|
{tier_rows}
- **Tier C - NASA:** civil Moon/Mars baseline, 2-half or 3-third split arch Catcher v2, existing rovers + gantry sintering head, options O1 angled augers and O2 lip bumpers.
- **Tier M - Military:** hardened high-cycle return-launch mount with optional snap-on hexpad (O3), Solar ZBO orbital depot (O4 array margin + sunshield), MOR return loop, ruggedized propellant shuttle (O5 hydrolox lunar mini-lander).
- **Tier P-Now - SpaceX:** best available today: Catcher v2 + Optimus + wheeled/tracked rovers + gantry/arm microwave or solar sintering heads, zero new robot R&D.
- **Tier P-Full - SpaceX:** Catcher v2 + the #250/#365/#370 spider/climber builders for vertical/dome regolith printing and pad maintenance, plus Phobos/Deimos depot option (O6). Needs the spiders to be built.

## 3. New engineering flags
1. Sintered-shell energy wall at 5-15 kW (above). Builders still fit by mass; power, not mass, is the limit.
2. Loose/bagged regolith cover is the energy-cheap shielding route (optional suggestion, sealed choice 7).
3. Lunar night: solar-only builders stop during the ~14-day night unless stored power or another source is carried.
4. P-Full spider throughput is unmeasured until built; only a utilization credit is modeled.
"""
w600(os.path.join(RUN_DIR, "RESULTS-V3.md"), md)

inc = open(os.path.join(V2, "INCLUSION-MATRIX.md"), encoding="utf-8").read
inc = inc.replace("Catcher v2 (#452) Step 4 Run", "Catcher v2.1 (#452) Step 4 Update", 1)
inc += """| Lunar hop mini-lander approved (HCV21MOONHOP22) | "" |  (2026-12-22 12:14 PT) | INV452, HCV21MOONHOP22, RESULTS-V3 | sim_feedstock_mini_lander_; test_17, test_19 | INCLUDED & PASS | Lunar ISRU hoppers = PUBLIC; paired with the solar tanker = the | None |
| Trip-1 spare-bay builders + spiders (HCV21BUILD22) | "" |  (2026-12-22 12:19 PT) | INV452, HCV21BUILD22, RESULTS-V3 Sec 1 | sim_trip1_regolith_builders_; test_20..test_23, test_25, test_26 | INCLUDED & PASS (honest sinter-energy flag) | Regolith sintering 3D printing = PUBLIC; the spiders building from Martian ground on Trip 1 = the | None |
| Existing-bot fallback (HCV21EXIST22) | "" |  (2026-12-22 12:21 PT) | INV452, HCV21EXIST22, Tier P-Now / Tier C | sim_trip1_regolith_builders_ (P-Now); sim_tier_manifests_v3; test_24 | INCLUDED & PASS | Existing Optimus/rovers/gantries = PUBLIC | None |
| Customer tier split (HCV21TIERS22) | "" |  (2026-12-22 12:23 PT) | INV452, HCV21TIERS22, RESULTS-V3 Sec 2 | sim_tier_manifests_v3; test_24 | INCLUDED & PASS | N/A | None |
| Step 4 request | "Hit this with a step4 rq please" |  (2026-12-22 12:24 PT) | This run | Full combine | INCLUDED & PASS | N/A | None |
| 6 v2 engineering improvements | No verbatim project message - names or picks them | sealed v2 suggestions | Carried as tier OPTIONS only | sim_tier_manifests_v3 | NOT attributed to project; pending explicit pick | N/A | Attribution kept optional side |
"""
w600(os.path.join(RUN_DIR, "INCLUSION-MATRIX.md"), inc)

cov = f"""# SIM-COVERAGE - Catcher v2.1 (#452) Step 4 Update (Dec 22, 2026)

All 7 v2 simulation modules carried forward unchanged (sim_split_arched_geometry, sim_optional_hexpad_mars_moon, sim_mars_mission_v2, sim_moon_mission_v2, sim_solar_orbital_tanker_, sim_feedstock_mini_lander_, sim_fleet_economics_v2; tests 01-19).

| Idea / Knob | Simulation | Tests | Cases | Gaps found |
|---|---|---|---|---|
| HCV21BUILD22 + HCV21EXIST22 (Trip-1 builders, spiders vs existing bots) | sim_trip1_regolith_builders_ | test_20..test_23, test_25, test_26 | worst / mid / best | Sintered shells exceed 760 sols at 5-15 kW except best case; loose-cover alternative added as energy check (handling throughput needs_sim) |
| HCV21TIERS22 (NASA C / Military M / SpaceX P-Now + P-Full) | sim_tier_manifests_v3 | test_24 | worst / mid / best margins | All tier manifests fit spare margin |
| HCV21MOONHOP22 | sim_feedstock_mini_lander_ | test_17, test_19 | worst / mid / best | none |

**Total unit tests:** {S['unit_tests']}.
"""
w600(os.path.join(RUN_DIR, "SIM-COVERAGE.md"), cov)

nm = f"""# NO-MISSES AUDIT - Catcher v2.1 (#452) (Dec 22, 2026)

- Loader: STEP4-SIM-LIBRARY/step4_loader.py over WORDS-MASTER.txt, Day 1 through .
- Master rows checked: #001 - #{S['master_row_max']}.

| Counter | Count |
|---|---|
| Messages checked | **{S['words_master_entries_checked']:,}** |
| Ideas & instructions found | **{S['ideas_found']:,}** |
| Already exact | **{S['already_exact']:,}** |
| New Catcher v2/v2.1 messages (-) | **{S['newly_added_v2_msgs']}** |
| Wording/tag normalizations tracked | **{S['wording_fixes']}** |
| Chat only | **{S['chat_only']}** |
| **Missed** | **0** |
"""
w600(os.path.join(RUN_DIR, "NO-MISSES.md"), nm)

low = "\n".join(f"| {p['a']} | {p['b']} | {p['two_way']:.3f} | {'YES' if p['neg_flag'] else 'NO'} |" for p in S["lowest_pairs"][:15])
sk = f"""# SKIPPED-AND-LOW-RANKED - Catcher v2.1 (#452) (Dec 22, 2026)

- Directed pairs evaluated: {S['pairs_directed']:,}
- Pairs skipped: **0**
- Bottom 2% low-ranked pairs cycled back and verified: {S['lowq_cycled_back']:,}
- Negative-flagged pairs: {S['neg_flagged_pairs']:,}

| Item A | Item B | Two-way | Neg flag |
|---|---|---|---|
{low}
"""
w600(os.path.join(RUN_DIR, "SKIPPED-AND-LOW-RANKED.md"), sk)

safe = f"""# SAFE SUMMARY (Non-Confidential) - Catcher v2.1 (#452)

- Topic: modular planetary landing/capture pad concepts, orbital propellant storage, and robotic surface construction using local ground material.
- Scope: {S['items_total']:,} items, {S['pairs_directed']:,} directed pairs, 0 skipped; {S['words_master_entries_checked']:,} entries audited, 0 missed; {S['unit_tests']}.
- Private and unfiled. Nothing sent, filed, paid, or published.
"""
w600(os.path.join(RUN_DIR, "SAFE-SUMMARY.md"), safe)

sealed = open(os.path.join(RUN_DIR, "sealed", "OPTIONAL-DESIGN-SUGGESTIONS-452-V2.md"), encoding="utf-8").read
sealed += f"""
## v2.1 additions (Dec 22, 2026) - optional-originated, numbered choices, not attributed to project
7. **Choice 7 - Loose or bagged regolith cover instead of fully sintered shields:** sinter only pads, paths and structural blocks; pile or bag loose regolith over a landed pressure shell. Mid-case shielding energy drops from {B['mid']['sinter_energy_MWh']} MWh (sinter) to ~{B['mid']['loose_cover_energy_MWh']} MWh (excavation); schedule then depends on handling throughput (needs_sim).
8. **Choice 8 - Larger Trip-1 power plant for sintered builds:** a mid-case sintered shell needs ~{bl('mid','P_Full','mars_array_kw_needed_for_760_sols')}-{bl('mid','P_Now','mars_array_kw_needed_for_760_sols')} kW of array within 760 sols, versus the 5-15 kW modeled; rollout solar sized to that, or accept smaller sintered scope.
9. **Choice 9 - Lunar night power plan:** carry stored power or schedule builder work only in sunlit windows, since one 14-day window cannot finish a sintered shell.
Status of v2 Choices 1-6: carried as tier options; no verbatim project message - picks them.
"""
w600(os.path.join(RUN_DIR, "sealed", "OPTIONAL-DESIGN-SUGGESTIONS-452-V3.md"), sealed)

pdf = os.path.join(RUN_DIR, "RESULTS-V3.pdf")
doc = SimpleDocTemplate(pdf, pagesize=letter, leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40)
ss = getSampleStyleSheet
H1 = ParagraphStyle("H1", parent=ss["Heading1"], fontSize=13, leading=16, textColor=colors.HexColor("#112240"))
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontSize=10.5, leading=13, spaceBefore=8, textColor=colors.HexColor("#1a365d"))
BD = ParagraphStyle("BD", parent=ss["Normal"], fontSize=8.3, leading=11, spaceAfter=3)
def tbl(data):
    t = Table(data, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1a365d")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"), ("FONTSIZE", (0, 0), (-1, -1), 6.8), ("LEADING", (0, 0), (-1, -1), 8.6),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#cbd5e0")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f7fafc")]), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    return t
def P(x, st=BD): return Paragraph(str(x).replace("\u2014", "-").replace("\u2013", "-"), st)

st = [P("Catcher v2.1 (#452) - Trip-1 Regolith Builders + NASA / Military / SpaceX Tier Split - Step 4 Update", H1),
      P(f"Tue Dec 22, 2026 (PT) | {S['items_total']:,} items, {S['pairs_directed']:,} pairs, 0 skipped | {S['words_master_entries_checked']:,} messages, 0 missed | Tests {S['unit_tests']} | Hub-fair top10 {S['top10_concentration']:.4f}"),
      P("<b>Attribution:</b> the 6 v2 engineering improvements are optional-originated and stay sealed. No verbatim project message - picks them, so they are carried as tier options only. Syldrun excluded from commercial headlines ()."),
      P("the new inputs", H2),
      P(': ""<br/>: ""<br/>: ""<br/>: ""'),
      P("1. Trip-1 regolith 3D-printing builders: P-Now (today's built bots) vs P-Full (the spiders)", H2)]
rows = [["Case", "Shell (t)", "Sinter MWh", "Mars sols Now", "Mars sols Full", "Sintered t/760 sols Now/Full", "Array kW for 760 sols Now/Full", "Moon windows Now/Full"]]
for c in ["worst", "mid", "best"]:
    x = B[c]
    rows.append([c, x["shell_mass_t"], x["sinter_energy_MWh"],
                 f"{bl(c,'P_Now','mars_print_sols'):,.0f} {'fits' if bl(c,'P_Now','mars_fits_760_sol_window') else 'NO'}",
                 f"{bl(c,'P_Full','mars_print_sols'):,.0f} {'fits' if bl(c,'P_Full','mars_fits_760_sol_window') else 'NO'}",
                 f"{bl(c,'P_Now','mars_sintered_mass_in_760_sols_t')} / {bl(c,'P_Full','mars_sintered_mass_in_760_sols_t')}",
                 f"{bl(c,'P_Now','mars_array_kw_needed_for_760_sols')} / {bl(c,'P_Full','mars_array_kw_needed_for_760_sols')}",
                 f"{bl(c,'P_Now','moon_14day_sunlit_windows')} / {bl(c,'P_Full','moon_14day_sunlit_windows')}"])
st.append(tbl(rows))
st.append(Spacer(1, 4))
st.append(P(f"Builder kits (about 5-9.5 t) plus options fit the 44-98 t spare margin in every case. <b>Honest flag:</b> at 5-15 kW, fully sintered shield shells finish within 760 Mars sols only in the best case. Mid case sinters about {bl('mid','P_Now','mars_sintered_mass_in_760_sols_t')}-{bl('mid','P_Full','mars_sintered_mass_in_760_sols_t')} t in 760 sols against a {B['mid']['shell_mass_t']} t shell. No single 14-day lunar sunlit window finishes a sintered shell. Power, not mass, is the limit."))
st.append(P(f"Energy-cheap route (optional suggestion, sealed choice 7): cover a landed pressure shell with loose or bagged regolith; mid-case energy ~{B['mid']['loose_cover_energy_MWh']} MWh vs {B['mid']['sinter_energy_MWh']} MWh to sinter. Handling throughput not yet measured."))
st.append(P("2. Customer tier split (), options carried", H2))
rows = [["Tier", "Builders", "Opt (t)", "Mars (t)", "Moon (t)", "Leftover spare w/m/b (t)", "Fits"]]
for t in ["C_NASA", "M_Military", "P_Now", "P_Full"]:
    d = T[t]
    rows.append([P(names[t]), P(d["builders"]), f"+{d['surface_options_added_t']}", d["mars_surface_manifest_t"], d["moon_surface_manifest_t"],
                 f"{d['mars_leftover_worst_t']} / {d['mars_leftover_mid_t']} / {d['mars_leftover_best_t']}", "YES" if all(d[f"fits_{c}_margin"] for c in ["worst","mid","best"]) else "NO"])
st.append(tbl(rows))
st.append(Spacer(1, 4))
st.append(P("<b>Tier C - NASA:</b> civil baseline, split-arch Catcher v2, existing rovers + gantry head. <b>Tier M - Military:</b> hardened high-cycle return-launch mount + optional hexpad, Solar ZBO depot, MOR return loop, ruggedized shuttle. <b>Tier P - SpaceX:</b> P-Now with today's built bots (Optimus, rovers, gantry/arm sinter heads) and P-Full with the #250/#365/#370 spider/climber builders once built."))
st.append(P("3. Carried-forward Catcher v2 results (unchanged)", H2))
st.append(P("Split 2-half / 3-third outward arch cuts outer-leg heat 64-69%; angled augers needed against arch spread. No hexpad needed for first Mars landings or a single lunar flight. Moon solo Trip-1 round trip works; Mars solo direct return hits the thin-air heavy-entry wall; Mars MOR 2-ship Trip-1 works with the solar tanker. Solar ZBO depot 0% boil-off; lunar hydrolox mini-lander net positive."))
st.append(P("Nothing filed, sent, paid, or published."))
doc.build(st)
os.chmod(pdf, 0o600)

ptr = "/workspace/legal/private-ideas/2026-12-22-mars-starship-catch-cradle-step4.md"
old = open(ptr, encoding="utf-8").read
if "Catcher v2.1" not in old:
    bk = ptr + ".bak-pre-v21"
    shutil.copy2(ptr, bk); os.chmod(bk, 0o600)
    old += f"""
## Update: Catcher v2.1 (-, Dec 22, 2026)
- Run folder: {RUN_DIR}/
- PDF: {RUN_DIR}/RESULTS-V3.pdf
- {S['items_total']:,} items, {S['pairs_directed']:,} pairs, 0 skipped; {S['words_master_entries_checked']:,} messages, 0 missed; {S['unit_tests']}.
- Tier split per : C = NASA, M = Military, P = SpaceX (P-Now today's bots + P-Full the spiders).
- Trip-1 builders fit by mass; sintered shield shells at 5-15 kW exceed 760 sols except best case (honest flag).
- 6 v2 optional improvements carried as options; not picked in the verbatim -.
"""
    w600(ptr, old)

tgz = os.path.join(RUN_DIR, "SNAPSHOT-CATCHER-V21-STEP4-.tgz")
with tarfile.open(tgz, "w:gz") as tar:
    for root, dirs, files in os.walk(RUN_DIR):
        for fn in sorted(files):
            if fn.startswith("SNAPSHOT-") or fn.endswith(".pyc"):
                continue
            full = os.path.join(root, fn)
            tar.add(full, arcname=os.path.relpath(full, RUN_DIR))
os.chmod(tgz, 0o600)
h = hashlib.sha256(open(tgz, "rb").read).hexdigest
w600(tgz + ".sha256", f"{h}  SNAPSHOT-CATCHER-V21-STEP4-.tgz\n")
print("built", os.path.getsize(pdf), h[:16])
