#!/usr/bin/env python3
import os, sys, json, csv, subprocess, html, re
os.umask(0o077)
RUN = "/workspace/legal/09-new-ideas/step4-cybercab-200mpge-2026-12-24"
R = RUN + "/step4"
sys.path.insert(0, R)
import sim_cybercab_physics as s
P = json.load(open(R + "/PHYSICS-RESULTS.json"))
C = json.load(open(R + "/COMBINE-RESULTS.json"))
tests = subprocess.run([sys.executable, R + "/test_sim_cybercab.py"], capture_output=True, text=True)
tl = (tests.stderr or tests.stdout).strip.split("\n")
ntests = [l for l in tl if l.startswith("Ran ")][0]
tok = tests.returncode == 0
def f2(x): return "%.2f" % x
res, pick = s.run_physics
ceil = {}
for n, b in pick.items:
    b0 = s.evaluate(b, {}, s.ETA_CHG); ez = s.evaluate(b, {"aux_factor": 0.0}, s.ETA_CHG)
    ceil[n] = dict(p_aux=b["p_aux"], aux_dc=b0["breakdown_comb_dc"]["aux_fsd_hvac"], all_aux_removed=ez["mpge"]["comb"], lossless_chg=s.mpge(b0["dc"]["comb"]), both=s.mpge(ez["dc"]["comb"]))
rows = []
for n, t in P["tracks"].items:
    for key, v in t.items:
        case, ch = key.split("|")
        sv = v["saved_wall_wh_mi"]
        rows.append(dict(calibration=n, case=case, charging=ch,
            baseline_comb_mpge=round(v["baseline_mpge"]["comb"], 2),
            track1_comb_mpge=round(v["track1_mpge"]["comb"], 2), track1_city_mpge=round(v["track1_mpge"]["city"], 2), track1_hwy_mpge=round(v["track1_mpge"]["hwy"], 2),
            track2_credited_comb_mpge=round(v["track2_mpge_credited"]["comb"], 2),
            track1_comb_wall_wh_mi=round(v["track1_wall"]["comb"], 2),
            wheel_cda_reduction_pct=round(100 * v["wheel_cda_reduction"], 2), diffuser_cda_reduction_pct=round(100 * v["diffuser_cda_reduction"], 2),
            pad_charging_loss_cut_pct=round(100 * v["pad_chg_loss_cut"], 2),
            saved_wh_mi_wheel_fairings=round(sv["aero_wheels"], 2), saved_wh_mi_diffuser=round(sv["aero_diffuser"], 2),
            saved_wh_mi_charging_total=round(sv["charging"], 2), saved_wh_mi_total=round(sv["total"], 2),
            saved_wh_mi_harness_credited=0.0, saved_wh_mi_rear_trim_mass_credited=0.0,
            car_weight_delta="0 credited (rear trim mass not measured; fairings may add mass)",
            car_bom_delta="not costed (no cost data on record)"))
with open(R + "/RESULTS-TABLE.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys)); w.writeheader; w.writerows(rows)
mid = P["tracks"]["mid_aero"]
def pad_part(n, case):
    w = P["tracks"][n][case + "|wireless"]["saved_wall_wh_mi"]["charging"]
    d = P["tracks"][n][case + "|dc_plug"]["saved_wall_wh_mi"]["charging"]
    return w - d, d
def spread(case, ch):
    vals = [P["tracks"][n][case + "|" + ch]["track1_mpge"]["comb"] for n in P["tracks"]]
    return min(vals), max(vals)
L = ["| Track / charging | Worst MPGe comb (city / hwy) | Middle MPGe comb (city / hwy) | Best MPGe comb (city / hwy) |", "|---|---|---|---|"]
base = "175.94 (185.00 / 166.00)"
L.append("| Baseline EPA (certified, both charging paths) | %s | %s | %s |" % (base, base, base))
for tr, lab in (("track1", "Track 1 (today's Cybercab mods only)"), ("track2", "Track 2 (+ filed commercial techs, credited)")):
    for ch, cl in (("wireless", "wireless pad"), ("dc_plug", "DC plug")):
        cells = []
        for case in ("worst", "middle", "best"):
            v = mid[case + "|" + ch]
            m = v["track1_mpge"] if tr == "track1" else v["track2_mpge_credited"]
            lo, hi = spread(case, ch)
            cells.append("%s (%s / %s) [spread %s-%s]" % (f2(m["comb"]), f2(m["city"]), f2(m["hwy"]), f2(lo), f2(hi)))
        L.append("| %s, %s | " % (lab, cl) + " | ".join(cells) + " |")
HT = "\n".join(L)
L = ["| Case / charging | Wheel fairings | Rear diffuser | Charging: less energy drawn | Charging: pad efficiency | Harness I2R | Rear-trim mass | Total saved |", "|---|---|---|---|---|---|---|---|"]
for case in ("worst", "middle", "best"):
    for ch in ("wireless", "dc_plug"):
        v = mid[case + "|" + ch]["saved_wall_wh_mi"]
        pp, ld = pad_part("mid_aero", case)
        pad = pp if ch == "wireless" else 0.0
        L.append("| %s / %s | %s | %s | %s | %s | 0 credited (<0.09 upper bound) | 0 credited | %s |" % (case, ch, f2(v["aero_wheels"]), f2(v["aero_diffuser"]), f2(ld), f2(pad), f2(v["total"])))
ST = "\n".join(L)
bc = P["baseline_check"]; cal = P["calibrations"]
DEC24 = [
 ("-", "Start of the Cybercab 200+ MPGe thread (verbatim not available to this run; content carried by the private note header)"),
 ("-", "Cupped teardrop quick-release wheel-well fairings + lower tire flaps (note section 1)"),
 ("-", "Raised/angled rear trunk floor + rear underbody diffuser + trimmed rear skin/liner (note sections 2-3)"),
 ("", ""),
 ("", ""),
 ("", ""),
 ("", ""),
 ("", "Trunk not truck lol"),
 ("", ""),
 ("", ""),
 ("", "?"),
 ("", ""),
 ("", ""),
 ("", ""),
 ("", ""),
 ("", "?"),
 ("", ""),
 ("", "?"),
 ("", ""),
 ("", ""),
 ("", ""),
 ("", ""),
]
with open(RUN + "/DEC24-CYBERCAB-WORDS-SUPPLEMENT-PRIVATE.txt", "w") as fh:
    fh.write("the project Dec 24, 2026 Cybercab messages, copied from the parent conversation as relayed (the words master on disk ends at , Dec 23). PRIVATE.\n\n")
    for i, t in DEC24: fh.write("[%s] %s\n" % (i, t))
FS = C["filed_family_scores"]
combos = [
 ("1", "HCCPADFUN24 + #278 through-material wave power links (filed PPA-17, 64/206,028)", FS["INV278"]["HCCPADFUN24"],
  "Pad-side ferrite flux funnel/collar + shield on the shared depot inductive pad, paired with the filed inductive/resonant power-link family. Same physics: coupling across the air gap. Gain bounded by the charging-loss pool (20.69 Wh/mi); no measured coupling gain on record, so credited 0 in worst and only the labelled 2-4% charging-loss scenario in middle/best."),
 ("2", "HCCPENTHS24 + #264 all-in-one super cable (filed MYSTERIUM-BUNDLE-002 Part II, 64/224,720) + HCCALLIN24 ()", FS["INV264"]["HCCPENTHS24"],
  "the remove-steps / all-in-one cable idea + front-edge penthouse. Physics: harness I2R upper bound is under 0.09 Wh/mi DC, so the MPGe gain is about 0; the real wins are copper mass/BOM and assembly, which are not costed on record."),
 ("3", "HCCTRUNK24 (internal cooling bay venting into rear diffuser) + #269 battery pack thermal hold (filed PPA-17) + #104 distributed cooling", FS["INV269"]["HCCTRUNK24"],
  "Low-drag internal cooling path out through the diffuser plus the filed pack thermal hold / spreader. Can cut cooling energy (part of aux). EPA label cycles run HVAC off, so this shows up in real-world range more than in label MPGe; needs_sim, credited 0."),
 ("4", "HCCPENTHS24 + #269 battery pack / #383 battery+capacitor hybrid store (filed BUNDLE-004, 64/224,725)", FS["INV383"]["HCCPENTHS24"],
  "Front penthouse on the pack edge next to the filed honeycomb pack with pocket buffer. Buffer trims cell pulse-heating; buffer losses unmeasured (filed text says so). Small MPGe effect, needs_sim, credited 0."),
 ("5", "FSD compute/memory: #7 prism optical memory (filed PPA-FS-A, 64/205,038), #399 crystal unit (filed PN-9A, 64/210,233), #191 energy-per-bit right-sizing, vs aux/FSD load", FS["INV007"]["HCCPENTHS24"],
  "Lower-wattage compute/memory cuts aux load. Ceiling: removing ALL aux (incl. HVAC) gives %.2f MPGe on the middle calibration (%.2f low-aero, %.2f high-aero). Compute is only part of aux; no measured watt saving on record; credited 0." % (ceil["mid_aero"]["all_aux_removed"], ceil["low_aero"]["all_aux_removed"], ceil["high_aero"]["all_aux_removed"])),
]
hub = C["top_hubs"]
results = """# Step 4 Results - Cybercab 200+ MPGe Stack (Dec 24, 2026)

- **Inventor:** the project (sole inventor; review is not a co-inventor). Private, unfiled. Nothing filed, sent, paid or published.
- **Request:**  "" +  "".
- **Method:** first-order longitudinal dynamics, second by second, on the official EPA UDDS (city) and HWFET (highway) speed traces; EPA combined = 55%% city + 45%% highway on consumption. Sims are pointers, not proof. No over-unity.
- **Unit tests:** %s, %s.
- **Combine:** %s items, %s directed pairs, 0 skipped; all %s of %s master rows mapped.
- **Hub-fair scorer:** top10_concentration %s (old scorer %s); max hub %s at %.2f%% of top-10 lists (none above 40%%).

## 1. Baseline check (verified)
- EPA label: 176 MPGe combined, 185 city, 166 highway (window sticker report). 33,700 / 176 = %.2f Wh/mi wall.
- EPA recharge energy %s kWh AC from wall for the %s kWh pack -> wall-to-battery efficiency %.2f%% (charging loss %.2f%%).
- Recharge / 279 mi range = %.2f Wh/mi, consistent with the label.
- The EPA recharge figure is "AC from wall"; the filing notes wireless as the primary method. DC-plug vs wireless baselines are not separately published, so both start from the same certified 175.94 combined baseline (harmonic of 185/166).
- Baseline reproduced by every calibration: city 185.00, highway 166.00, combined 175.94.

## 2. Baseline energy split (calibrated, DC Wh/mi, combined)
| Calibration | CdA m2 | Crr | Drive eff | Regen eff | Aux W | Inertia net | Rolling | Aero | Aux | Charging loss (wall) |
|---|---|---|---|---|---|---|---|---|---|---|
""" % (ntests, "ALL PASS" if tok else "FAILURES", format(C["items_total"], ","), format(C["pairs_directed"], ","), C["master_rows_mapped"], C["master_rows"],
      C["top10_concentration"], C["top10_concentration_old"], hub[0][0], hub[0][1] * 100,
      bc["label_comb_wh_mi"], s.RECHARGE_KWH, s.BATT_KWH, bc["eta_chg_wall_to_battery"] * 100, bc["charging_loss_fraction"] * 100, bc["recharge_over_range_wh_mi"])
for n, v in cal.items:
    b = v["breakdown_comb_dc"]
    results += "| %s | %s | %.4f | %s | %s | %.0f | %.2f | %.2f | %.2f | %.2f | %.2f |\n" % (n, v["cda"], v["crr"], v["eta_drv"], v["eta_reg"], v["p_aux"], b["inertia_accel_net_of_regen"], b["rolling"], b["aero"], b["aux_fsd_hvac"], b["charging_loss"])
results += """
The split is not uniquely determined by two label numbers, so three calibrations spanning the plausible set are carried (low / mid / high aero share). Headline = mid. CdA is a calibrated effective value; at the reported Cd of about 0.199 it implies a frontal area of %.2f-%.2f m2, while width x height is %.2f m2. Treat the split as a range, not a measurement. Test mass ASSUMED = curb 3,113 lb + 300 lb.

## 3. Headline: Track 1 vs Track 2 (middle calibration; spread across the 3 calibrations in brackets)
%s

Track 2 equals Track 1 in credited MPGe because none of the filed commercial families has a measured vehicle-level saving on record. They are kept in the run as needs_sim with ceilings (section 5), not given invented numbers.

## 4. Wall Wh/mi saved per subsystem (middle calibration, combined)
%s

Notes:
- "Charging: less energy drawn" is charging loss avoided simply because the car uses less energy after the aero gains; it applies to both charging paths.
- "Charging: pad efficiency" applies only to wireless. Worst 0 (no measured gain). Middle 2%% / Best 4%% charging-loss cut = the optional in-chat estimate ( reply), not the number and not measured.
- Wheel fairings: Worst 0 because Cybercab already has flat aero wheel covers (reported Tesla design patent) and fairings can add drag or mass. Best = CdA cut that reproduces the public Car and Driver Model 3 aero-cover result (3.1%% lower consumption at 50 mph) on the highway cycle; a generous ceiling for an incremental gain on top of existing covers. Middle = half of Best.
- Rear diffuser: Worst 0, Best 2.5%% CdA cut (public sedan diffuser CFD, up to about 2.5%% drag improvement), Middle half.
- Harness (front penthouse): parametric upper bound %.3f Wh/mi DC if the whole listed run length were removed (ASSUMED gauges 16/10 mm2; %.3f at 35/25 mm2). Run lengths are optional layout estimates. Credited 0. Variant A (rear NACS) and Variant B (side-rocker NACS) are identical for driving MPGe because the charge bus is isolated while driving.
- Rear trim mass: %.3f MPGe per 5 lb removed, %.3f per 10 lb. Mass removed is not on record; credited 0. Fairing mass, if any, works the other way.
- Weight moved forward (penthouse): about 15-25 lb estimate from chat, under 0.5%% distribution change; no MPGe effect modeled.

## 5. Ceilings (why 200+ is not reached by this stack)
- 200 MPGe needs %s Wh/mi, a cut of %.2f Wh/mi (%.1f%%).
- Lossless charging ceiling: %.2f MPGe.
- All aux removed ceiling (middle calibration): %.2f MPGe (low-aero %.2f, high-aero %.2f).
- Best Track 1 result: %.2f MPGe (wireless, best case, high-aero calibration). Honest reading: the stack improves MPGe by roughly 3-7 MPGe in middle-to-best cases, and does not reach 200 on these bounds.

## 6. Weight, BOM, depot payback
- Car weight delta: 0 credited. Copper in the listed run lengths: %.2f-%.2f kg (only the shortened part is saved). Rear trim mass not measured.
- Car BOM delta: not costed; no cost data on record. Pad fix adds zero car BOM by design (note section 4).
- Depot pad, derived electricity price $%.3f/kWh (%s):

| Cars per pad (proxy) | Case | kWh saved / pad-year | USD saved / pad-year |
|---|---|---|---|
""" % (cal["low_aero"]["implied_frontal_area_m2_at_cd_0p199"], cal["high_aero"]["implied_frontal_area_m2_at_cd_0p199"], bc["box_frontal_area_w_x_h_m2"], HT, ST,
      P["sensitivity_harness"][0]["dc_wh_mi_saved_if_runs_removed"], P["sensitivity_harness"][2]["dc_wh_mi_saved_if_runs_removed"],
      P["sensitivity_mass_trim"][1]["comb_mpge_gain"], P["sensitivity_mass_trim"][2]["comb_mpge_gain"],
      P["target_200"]["wall_wh_mi_for_200"], P["target_200"]["cut_needed_wh_mi"], P["target_200"]["cut_needed_fraction"] * 100,
      ceil["mid_aero"]["lossless_chg"], ceil["mid_aero"]["all_aux_removed"], ceil["low_aero"]["all_aux_removed"], ceil["high_aero"]["all_aux_removed"],
      max(P["tracks"][n]["best|wireless"]["track1_mpge"]["comb"] for n in P["tracks"]),
      P["sensitivity_harness"][0]["copper_kg_in_removed_length"], P["sensitivity_harness"][2]["copper_kg_in_removed_length"],
      P["depot"]["derived_electricity_price_usd_per_kwh"], P["depot"]["price_basis"])
for d in P["depot"]["rows"]:
    results += "| %s | %s | %.1f | %.2f |\n" % (d["cars_per_pad_equiv"], d["case"], d["kwh_saved_per_pad_year"], d["usd_saved_per_pad_year"])
results += "\nPad hardware cost is not on record, so payback months are not computed: payback months = pad cost / (USD saved per year / 12). Uses EPA 15,000 mi/yr per car; robotaxi mileage may differ.\n\n## 7. Step 4 two-way combinations (functional, physics-checked)\nThe hub-fair tag scorer ranks by shared wording, so its top lists mix unrelated rows (for example bit-path rows for the wheel fairing). Combinations below are chosen by physical function; the hub-fair two-way score is shown for reference.\n\n| # | Combination (master row / family IDs) | Hub-fair two-way | Physics reading |\n|---|---|---|---|\n"
for c in combos:
    results += "| %s | %s | %s | %s |\n" % c
results += "\nTrack 1 internal pairs (hub-fair two-way): %s.\n\n" % ", ".join("%s %s" % (k, v) for k, v in C["track1_internal_pairs"].items)
results += "Syldrun (HSYLCTL1): kept out of all commercial / MPGe headlines per . Internal pointer scores only: %s.\n\n" % C["hsylctl1_internal_pointer"]
results += """## 8. Honest verdict
- Track 1 (today's mods alone): middle about %.1f MPGe wireless / %.1f DC plug; best about %.1f / %.1f; worst = baseline 175.94 if the aero parts add drag or the car already captures those gains.
- Track 2 (with filed techs): same credited numbers; upside sits in aux/compute, thermal and charging, all needs_sim.
- 200+ MPGe is not reached on these bounds. the own words () that it "might be a winner already" fit the cost and factory side better than a 200 MPGe claim.
""" % (mid["middle|wireless"]["track1_mpge"]["comb"], mid["middle|dc_plug"]["track1_mpge"]["comb"], mid["best|wireless"]["track1_mpge"]["comb"], mid["best|dc_plug"]["track1_mpge"]["comb"])
open(RUN + "/RESULTS.md", "w").write(results)
safe = """# SAFE-SUMMARY - Step 4 Cybercab 200+ MPGe stack (Dec 24, 2026)

Private engineering check for the project. Nothing filed, sent, paid or published.
- Baseline 175.94 MPGe combined (label 176; 185 city / 166 highway).
- Track 1, today's Cybercab mods only (middle calibration): worst 175.94; middle %.2f wireless / %.2f DC plug; best %.2f / %.2f.
- Track 2, with filed commercial techs: same credited numbers; filed families kept as needs_sim (no measured vehicle saving on record).
- 200 MPGe needs a %.1f Wh/mi (%.1f%%) cut; not reached on these bounds.
- %s, %s. Combine %s items, %s/%s master rows mapped.
- Syldrun excluded from commercial headlines. No trade secrets, sealed items or personal dates included.
""" % (mid["middle|wireless"]["track1_mpge"]["comb"], mid["middle|dc_plug"]["track1_mpge"]["comb"], mid["best|wireless"]["track1_mpge"]["comb"], mid["best|dc_plug"]["track1_mpge"]["comb"],
      P["target_200"]["cut_needed_wh_mi"], P["target_200"]["cut_needed_fraction"] * 100, ntests, "all pass" if tok else "failures", format(C["items_total"], ","), C["master_rows_mapped"], C["master_rows"])
open(RUN + "/SAFE-SUMMARY.md", "w").write(safe)
IM = ["# INCLUSION-MATRIX - Step 4 Cybercab 200+ MPGe (Dec 24, 2026)", "",
      "| Idea | Verbatim words | Earliest id and date | Where included | Sims and tests | Status | PUBLIC flag | Wording fixes |",
      "|---|---|---|---|---|---|---|---|"]
rowsIM = [
 ("Wheel-well fairings + flaps", "Cupped teardrop quick-release wheel-well fairings (front + rear) + lower tire air-deflector flaps (note section 1)", ", Dec 24 2026", "HCCWHEEL24; Track 1 knob", "cycle sim CdA cut", "included; scenario bounds", "wheel covers/flaps PUBLIC practice; the cupped quick-release door combination the", "none"),
 ("Raised trunk floor + diffuser + trim", "Raised/angled rear trunk floor ... underbody rear aero diffuser (7-12 deg) ... trims lower rear body/bumper/liner material (note sections 2-3)", ", Dec 24 2026", "HCCTRUNK24; Track 1 knob", "cycle sim CdA cut; mass sensitivity", "included; mass needs_sim", "diffuser PUBLIC; the trunk-floor/diffuser/cooling-bay combination the", " Trunk not truck applied"),
 ("Pad funnel + stage collapse", "", ", Dec 24 2026", "HCCPADFUN24 + HCCALLIN24; wireless charging knob", "charging efficiency scenario; depot rows", "included; pad gain unmeasured", "ferrite concentrators PUBLIC; the pad-only funnel + stage-collapse combination the", "none"),
 ("Pad cost condition", "", ", Dec 24 2026", "depot payback section", "depot kWh/USD rows", "included; pad cost not on record", "item", "none"),
 ("Front penthouse A/B", "", " (layout ), Dec 24 2026", "HCCPENTHS24; harness sensitivity", "I2R upper bound", "included; credited 0", "item", "none"),
 ("Plug needs no more help", "", ", Dec 24 2026", "DC plug path: no plug mod", "DC plug cases", "included", "item", "none"),
 ("Tire maxed", "?", ", Dec 24 2026", "rolling resistance unchanged", "baseline split", "included (no tire knob)", "the instruction", "none"),
 ("Keep structure strength", " ... .", ", Dec 24 2026", "only rear trim mass allowed", "mass sensitivity", "included", "the instruction", "none"),
 ("Weight moved", "?", ", Dec 24 2026", "weight-shift note", "none (no MPGe path)", "included as note", "item", "none"),
 ("Wheel bounce", "", ", Dec 24 2026", "fairing clearance note; no energy knob", "none", "included as note", "item", "none"),
 ("Step 4 request", "", ", Dec 24 2026", "this run", "all", "done", "instruction", "none"),
 ("With and without the techs", "", ", Dec 24 2026", "Track 1 vs Track 2", "both tracks", "done", "instruction", "none"),
 ("Syldrun control layer", "standing /", ", Nov 21 2026", "internal pointer only", "hub-fair score", "kept out of commercial headlines ()", "item", "none"),
]
for r in rowsIM: IM.append("| " + " | ".join(x.replace("|", "/") for x in r) + " |")
IM.append("")
IM.append("Master rows: all %s numbered rows (1-%s) are in the combine registry (%s mapped). Rows not EV-relevant stay mapped with no MPGe number." % (C["master_rows"], C["master_row_max"], C["master_rows_mapped"]))
open(RUN + "/INCLUSION-MATRIX.md", "w").write("\n".join(IM) + "\n")
SC = ["# SIM-COVERAGE - Step 4 Cybercab 200+ MPGe (Dec 24, 2026)", "", "| Idea id | Sim | Test | Gap |", "|---|---|---|---|"]
for a, sim_, tst, gap in [
 ("HCCWHEEL24", "cycle sim CdA reduction (worst/middle/best)", "monotone cases; lower CdA lowers energy", "no CFD; bounded by public analog"),
 ("HCCTRUNK24", "cycle sim diffuser CdA reduction; mass sensitivity", "mass monotone", "diffuser gain and trim mass unmeasured"),
 ("HCCPADFUN24", "charging-efficiency scenario; depot kWh/USD", "pad only helps wireless", "pad gain unmeasured; pad cost unknown"),
 ("HCCPENTHS24", "harness I2R upper bound (parametric gauges)", "breakdown sums", "gauges unknown"),
 ("HCCALLIN24", "mapped to stage collapse / super cable #264", "n/a", "needs_sim"),
 ("Track 2 filed families #269 #278 #264 #7 #399 #383 #104 #106", "ceilings (aux, charging)", "Track 2 credited = Track 1", "needs_sim, credited 0"),
 ("HSYLCTL1", "internal pointer score", "n/a", "excluded from commercial headlines"),
]:
    SC.append("| %s | %s | %s | %s |" % (a, sim_, tst, gap))
SC.append("")
SC.append("Gaps found and added: 6 master rows (#157, #161, #382, #392, #393, #394) were missed by the row parser on the first pass; parser fixed and all %s rows mapped." % C["master_rows"])
open(RUN + "/SIM-COVERAGE.md", "w").write("\n".join(SC) + "\n")
SK = ["# SKIPPED-AND-LOW-RANKED - Step 4 Cybercab (Dec 24, 2026)", "",
      "- Directed pairs: %s; skipped for volume: 0; cycled back in: 0." % format(C["pairs_directed"], ","),
      "- Low-ranked for MPGe (kept in run, credited 0, needs_sim): filed families #269, #278, #264, #7, #399, #383, #104, #106, #93, #340, #155, #191, #271, #26, #353, #358 - no measured vehicle-level saving on record.",
      "- Tested and found about 0 MPGe: front penthouse harness I2R (upper bound < 0.09 Wh/mi DC); rear trim mass (about 0.025 MPGe per lb) with unknown mass.",
      "- Excluded from commercial headlines: Syldrun HSYLCTL1 (). Trade-secret and sealed rows kept as private pointers only.",
      "- Variant B (side-rocker NACS): same driving MPGe as Variant A; kept as alternate."]
open(RUN + "/SKIPPED-AND-LOW-RANKED.md", "w").write("\n".join(SK) + "\n")
NM = """# NO-MISSES - Step 4 Cybercab (Dec 24, 2026)

- Words master entries checked (shared loader, day one through , Dec 23): %s.
- Ideas/instructions found: %s; covered by corpus: %s; low lexical coverage: %s (coverage heuristic only); chat only: %s.
- Dec 24 Cybercab messages - are NOT in the words master on disk (it ends at ). They were audited from the private note and the parent conversation and saved in DEC24-CYBERCAB-WORDS-SUPPLEMENT-PRIVATE.txt (%s entries). All are included (see INCLUSION-MATRIX).
- Master rows: %s of %s mapped after fixing the row parser (6 rows missed on first pass).
- Newly added: 5 Cybercab knobs (HCCWHEEL24, HCCTRUNK24, HCCPADFUN24, HCCPENTHS24, HCCALLIN24).
- Fixed mismatches:  "Trunk not truck" (note already says trunk); row parser whitespace.
""" % (C["words_entries"], C["words_ideas"], C["words_covered"], C["words_low_coverage"], C["words_chat_only"], len(DEC24), C["master_rows_mapped"], C["master_rows"])
open(RUN + "/NO-MISSES.md", "w").write(NM)
open(RUN + "/sealed/OPTIONAL-DESIGN-SUGGESTIONS-CYBERCAB.md", "w").write("# SEALED - optional suggestions (not the; numbered choices only)\n1. Measure wheel-fairing drag in CFD or coast-down before crediting any aero gain.\n2. Measure depot pad efficiency before and after a ferrite collar.\n3. Weigh the trimmed rear liner to credit mass savings.\n")
def md2html(md):
    out = []; tbl = False
    for line in md.split("\n"):
        if line.startswith("|"):
            cells = [c.strip for c in line.strip("|").split("|")]
            if all(re.fullmatch(r"-+", c) for c in cells): continue
            tag = "td" if tbl else "th"
            if not tbl: out.append("<table>"); tbl = True
            out.append("<tr>" + "".join("<%s>%s</%s>" % (tag, html.escape(c), tag) for c in cells) + "</tr>")
            continue
        if tbl: out.append("</table>"); tbl = False
        t = html.escape(line.replace("**", ""))
        if line.startswith("# "): out.append("<h1>%s</h1>" % t[2:])
        elif line.startswith("## "): out.append("<h2>%s</h2>" % t[3:])
        elif line.startswith("- "): out.append("<p class=b>- %s</p>" % t[2:])
        elif line.strip: out.append("<p>%s</p>" % t)
    if tbl: out.append("</table>")
    return "\n".join(out)
doc = "<html><head><meta charset='utf-8'><style>body{font-family:DejaVu Sans,Arial;font-size:9pt}table{border-collapse:collapse;margin:6px 0}td,th{border:1px solid #888;padding:2px 4px;font-size:7.5pt}h1{font-size:14pt}h2{font-size:11pt}p.b{margin:2px 0 2px 10px}</style></head><body>" + md2html(results) + md2html(safe) + "</body></html>"
hp = R + "/results.html"
open(hp, "w").write(doc)
subprocess.run(["libreoffice", "--headless", "--convert-to", "pdf", "--outdir", RUN, hp], capture_output=True)
os.replace(RUN + "/results.pdf", RUN + "/STEP4-CYBERCAB-200MPGE-RESULTS-2026-12-24.pdf")
print(ntests, tok)
