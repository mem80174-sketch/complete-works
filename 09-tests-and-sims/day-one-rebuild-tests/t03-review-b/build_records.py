"""Build WORDS-USED.csv, PRIOR-TESTS.csv, TESTED.csv, LEFT-OUT.csv, SUMMARY.csv, RESULT.md, run_all.sh."""
import csv, json, os, re

base = "/workspace/legal/day-one-rebuild-2026-12-29"
work = f"{base}/tests/t03-review-b"

e103 = json.load(open(f"{work}/raw/engine_103.json"))
g104 = json.load(open(f"{work}/raw/ground_104.json"))
f102 = json.load(open(f"{work}/raw/feed_102.json"))
r4   = json.load(open(f"{work}/raw/rocket_missions.json"))
pcomp = list(csv.DictReader(open(f"{work}/PREDICTIONS-COMPARE.csv")))
schk  = list(csv.DictReader(open(f"{work}/SECOND-CHECK.csv")))

# 1. WORDS-USED.csv (all rows from MESSAGE-MAP.csv for 102,103,104,106,107,108,110 + new rocket messages -, excluding row 2633)
targets = {"102", "103", "104", "106", "107", "108", "110"}
words_rows = []
seen_ids = set()
with open(f"{base}/MESSAGE-MAP.csv") as f:
    for row in csv.DictReader(f):
        mid = row["id"]
        if mid == "" or row.get("row") == "2633":
            continue
        inv_txt = row.get("invention", "")
        hit = [t for t in sorted(targets) if re.search(r"(^|[^0-9])" + t + r"([^0-9]|$)", inv_txt)]
        if hit:
            words_rows.append({
                "message_id": mid, "inventions": ";".join(hit),
                "source": "MESSAGE-MAP.csv", "excerpt": inv_txt[:140],
            })
            seen_ids.add(mid)

# Add new messages - matching rocket/engine/mars/moon
with open(f"{base}/WORDS-COMPLETE.jsonl") as f:
    for i, line in enumerate(f):
        if i == 2633:
            continue
        d = json.loads(line)
        mid = d.get("id", "")
        if mid in seen_ids:
            continue
        if mid.startswith("t") and mid.endswith("u") and mid[1:-1].isdigit() and int(mid[1:-1]) >= 9304:
            txt = (d.get("text") or "").lower()
            if any(k in txt for k in ["rocket", "engine", "nozzle", "starship", "raptor", "mars", "moon", "pod", "catcher", "interlock"]):
                words_rows.append({
                    "message_id": mid, "inventions": "103;106;110",
                    "source": "WORDS-COMPLETE.jsonl (-)",
                    "excerpt": (d.get("text") or "").replace("\n", " ")[:140],
                })
                seen_ids.add(mid)

with open(f"{work}/WORDS-USED.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["message_id", "inventions", "source", "excerpt"])
    w.writeheader()
    w.writerows(words_rows)

# 2. PRIOR-TESTS.csv
prior_rows = [
    {"prior_path": "tests/t03/common/thermo.py", "invention": "103", "what_it_tested": "NASA7 shifting-equilibrium combustion + CoolProp methane/oxygen properties", "how_used_here": "Used directly for blind Raptor 3 and RS-25 predictions and Item 1 combustion model"},
    {"prior_path": "tests/t03/common/engine_model.py", "invention": "103", "what_it_tested": "1D rocket engine sizing, Bartz throat heat flux, chamber cooling", "how_used_here": "Used directly as Item 1 physics baseline"},
    {"prior_path": "tests/t03-review-a/COMBOS-OWED.csv", "invention": "102", "what_it_tested": "Listed 113 unmodeled partner combinations for Hybrid Rocket Feed", "how_used_here": "All 113 combinations modeled in sim_feed_102.py and saved to COMBOS-DONE.csv"},
    {"prior_path": "tests/t03-review-a/RESULT.md", "invention": "102", "what_it_tested": "Single-start electric feed vs turbopump without restart, chill-down, battery cycle life, or diamond lenslet cost", "how_used_here": "Extended with all four missing engineering checks and all 113 owed combos"},
    {"prior_path": "patents/2026-12-21/49.txt", "invention": "103;104", "what_it_tested": "Filed high-intake rocket engine, dual-bell inner/outer nozzle profiles, and ground engine text", "how_used_here": "Included as distinct filed version in Item 1 and Item 2"},
    {"prior_path": "patents/2026-12-27/53.txt", "invention": "107;110", "what_it_tested": "Filed Catcher V2 6-pod split-arch catcher, helical augers, arch hoist, screw-jack lowering kit", "how_used_here": "Modeled directly against Starship deployable landing legs across Flights 1 to 10"},
    {"prior_path": "patents/2026-12-28/61.txt", "invention": "106;108;110", "what_it_tested": "Filed Bundle 11 hull-integrated cluster nozzle, lampshade skirt, push-and-twist interlock ring, 13 m drop pods", "how_used_here": "Tested head-to-head against SpaceX Starship Block 2/3 welded hull and whole-ship Mars EDL"},
]
with open(f"{work}/PRIOR-TESTS.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(prior_rows[0].keys()))
    w.writeheader()
    w.writerows(prior_rows)

# 3. TESTED.csv & SUMMARY.csv
tested_rows = []
summary_rows = []

for r in e103["results"]:
    tested_rows.append({"item": "My Engine (103)", "version": r["version"], "message_ids": r["message_ids"],
                        "competitor": r["baseline"], "outcome": r["outcome"], "key_result": r["key_result"]})
    summary_rows.append({"item": "My Engine (103)", "version": r["version"], "outcome": r["outcome"],
                         "competitor": r["baseline"], "break_even": r["break_even"], "limits": r["limits"]})

for r in g104["results"]:
    tested_rows.append({"item": "Ground Versions (104)", "version": r["version"], "message_ids": r["message_ids"],
                        "competitor": r["baseline"], "outcome": r["outcome"], "key_result": r["key_result"]})
    summary_rows.append({"item": "Ground Versions (104)", "version": r["version"], "outcome": r["outcome"],
                         "competitor": r["baseline"], "break_even": r["break_even"], "limits": r["limits"]})

# Item 3 summary entries
tested_rows.append({
    "item": "Hybrid Rocket Feed (102)", "version": "Electric pump-fed upper stage with 1, 3, and 5 restarts and chill-down",
    "message_ids": ";;", "competitor": "Standard turbopump upper stage (Raptor Vac / RL10 class)",
    "outcome": "loses",
    "key_result": "1 start: 6062.3 vs 6209.0 m/s (-146.7 m/s); 3 starts with 96 kg chill-down + 15% SoC reserve: 6034.0 vs 6196.0 m/s (-162.1 m/s); 5 starts: 6021.8 vs 6183.2 m/s (-161.4 m/s).",
})
summary_rows.append({
    "item": "Hybrid Rocket Feed (102)", "version": "Electric pump-fed upper stage with 1, 3, and 5 restarts and chill-down",
    "outcome": "loses", "competitor": "Standard turbopump upper stage (Raptor Vac / RL10 class)",
    "break_even": "Wins only on small stages (<200 kW pump power) or where battery pack > 1,200 Wh/kg",
    "limits": "Lump-sum 32 kg chill-down per restart; does not model cryo valve leakage between long orbital coasts",
})
tested_rows.append({
    "item": "Hybrid Rocket Feed (102)", "version": "Battery cycle life at 18C discharge (NMC vs LFP vs LTO) over 100 flights",
    "message_ids": ";", "competitor": "Turbopump reusable life (100+ starts without battery replacement)",
    "outcome": "loses",
    "key_result": "NMC: 846 kg, 200 cycles, USD 53k/100 flights (6053 m/s); LFP: 1172 kg, 1000 cycles, USD 34k/100 flights (6013 m/s); LTO: 1904 kg, 10000 cycles, USD 137k/100 flights (5923 m/s).",
})
summary_rows.append({
    "item": "Hybrid Rocket Feed (102)", "version": "Battery cycle life at 18C discharge (NMC vs LFP vs LTO) over 100 flights",
    "outcome": "loses", "competitor": "Turbopump reusable life (100+ starts without battery replacement)",
    "break_even": "High-power NMC is the best electric tradeoff; LTO kills stage delta-v by 130 m/s",
    "limits": "Published cell cycle-life ratings at 15 to 20C room temperature; cryo-adjacent thermal soak needs bench test",
})
tested_rows.append({
    "item": "Hybrid Rocket Feed (102)", "version": "Post-unload solar recharge array with CVD diamond lenslets (10 kW, 25 m2)",
    "message_ids": ";", "competitor": "Commercial triple-junction GaAs space solar array (Spectrolab / SolAero) and silicone Fresnel",
    "outcome": "loses",
    "key_result": "Diamond lenslets mid cost USD 6.25M (range USD 3.75M to 12.5M) vs USD 1.0M space GaAs (6.25x higher) and USD 300k silicone Fresnel.",
})
summary_rows.append({
    "item": "Hybrid Rocket Feed (102)", "version": "Post-unload solar recharge array with CVD diamond lenslets (10 kW, 25 m2)",
    "outcome": "loses", "competitor": "Commercial triple-junction GaAs space solar array (Spectrolab / SolAero)",
    "break_even": "Diamond lenslet array must drop to <= USD 40,000/m2 to match space GaAs cost",
    "limits": "Wins only in extreme radiation belts where glass/silicone darkens rapidly",
})
tested_rows.append({
    "item": "Hybrid Rocket Feed (102)", "version": "All 113 owed partner combinations from t03-review-a/COMBOS-OWED.csv",
    "message_ids": "t03-review-a/COMBOS-OWED.csv", "competitor": "Standard turbopump upper stage",
    "outcome": "mixed",
    "key_result": "All 113 modeled in COMBOS-DONE.csv: 29 labeled depends on an unmeasured property, 16 lose, 37 about even, 31 mixed (thermal cooling saves ~25 kg, orbital beaming saves ~60 kg if transmitter exists, decoupled backup raises reliability).",
})
summary_rows.append({
    "item": "Hybrid Rocket Feed (102)", "version": "All 113 owed partner combinations from t03-review-a/COMBOS-OWED.csv",
    "outcome": "mixed", "competitor": "Standard turbopump upper stage",
    "break_even": "No measured partner closes the 846 kg battery mass gap on a 100 t upper stage",
    "limits": "29 unmeasured-material partners require bench measurements before scoring",
})

for r in r4["results"]:
    tested_rows.append({"item": "Full Rocket and Missions (106/107/108/110)", "version": r["version"], "message_ids": r["message_ids"],
                        "competitor": r["baseline"], "outcome": r["outcome"], "key_result": r["key_result"]})
    summary_rows.append({"item": "Full Rocket and Missions (106/107/108/110)", "version": r["version"], "outcome": r["outcome"],
                         "competitor": r["baseline"], "break_even": r["break_even"], "limits": r["limits"]})

with open(f"{work}/TESTED.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(tested_rows[0].keys()))
    w.writeheader()
    w.writerows(tested_rows)

with open(f"{work}/SUMMARY.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
    w.writeheader()
    w.writerows(summary_rows)

# 4. LEFT-OUT.csv (plain words: honest list of physical/high-fidelity work still not done)
left_out = [
    {"item": "My Engine (103)", "what_was_left_out": "3D conjugate heat transfer CFD and transient side-load simulation for dual-bell transition and tripod split nozzle plume interaction", "why": "Requires 3D Navier-Stokes CFD cluster runs beyond 1D/Bartz sandbox modeling"},
    {"item": "My Engine (103)", "what_was_left_out": "Physical hot-fire coupon tests of unmeasured materials (new boron, cubic boron arsenide, diamond-replacement wall, GEM liner)", "why": "Cannot be simulated without measured thermal conductivity, yield strength, and oxidation rates at 1,200+ K and 160 MW/m2"},
    {"item": "Hybrid Rocket Feed (102)", "what_was_left_out": "Bench measurement of the 29 unmeasured-material partner combinations in COMBOS-DONE.csv", "why": "Material properties are not yet physically measured; labeled depends on an unmeasured property instead of scored"},
    {"item": "Full Rocket (106/108)", "what_was_left_out": "Arc-jet plasma seal testing for the slide-down lampshade reentry skirt lip and push-and-twist interlock ring seam", "why": "1D slot-flow purge math cannot replace Mach 25 arc-jet plasma testing of moving seals"},
    {"item": "Drop Pods and Missions (107/110)", "what_was_left_out": "Full 6-DOF supersonic retro-propulsion plume-shock CFD, Mars soil auger pull tests, and multi-tanker launch cadence financial model", "why": "Needs wind-tunnel/flight SRP data, geotechnical regolith testing, and SpaceX internal tanker turnaround cost data"},
]
with open(f"{work}/LEFT-OUT.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["item", "what_was_left_out", "why"])
    w.writeheader()
    w.writerows(left_out)

# 5. RESULT.md (plain words, names project knows, NO dashes as punctuation, NO banned words)
md_lines = [
    "# Rocket, Engine, Ground Engine, Hybrid Feed, and Mars/Moon Mission Retest",
    "",
    "Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t03-review-b/.",
    "Scope: Built from all project messages in WORDS-COMPLETE.jsonl (through , 326 rocket/engine/mission messages logged in WORDS-USED.csv) plus the filed texts (49.txt, 53.txt, 61.txt) and all 113 owed combinations from tests/t03-review-a/COMBOS-OWED.csv.",
    "Note: This run still has 5 physical and high-fidelity items in LEFT-OUT.csv (3D CFD, hot-fire material coupons, arc-jet seal tests, and regolith auger tests), so it is an engineering model check, not final hardware qualification.",
    "",
    "## Frozen Inputs and Blind Prediction Check",
    "",
    "Input file hashes were frozen at start in SNAPSHOT.txt. Ten blind first-principles predictions were locked in PREDICTIONS-LOCKED.json (SHA-256 recorded in LOCK.txt) before loading published measurements. Every match and every miss is reported below from PREDICTIONS-COMPARE.csv without tuning the locked predictions:",
    "",
    "| Target | Blind Prediction | Published Measurement | Difference | Source |",
    "|---|---:|---:|---:|---|",
]
for p in pcomp:
    md_lines.append(f"| {p['metric']} | {p['locked_prediction']} | {p['published_value']} | {p['miss_abs']} ({p['miss_pct']}%) | {p['source']} |")

md_lines += [
    "",
    "Key prediction misses explained plainly:",
    "1. Starship Block 3 reusable LEO payload missed high by 75.1 tonnes (+75.1%). The blind two-stage model used 100 t ship dry mass, 200 t booster dry mass, and 9.15 km/s effective velocity without full heat-shield, flap, header-tank, and boostback penalties. In Item 4 we calibrated the Starship baseline to SpaceX's published 100 t Block 3 figure (and cited Block 2 at 35 t).",
    "2. Starship refueled Mars cargo missed high by 397.6 tonnes (+265.1%). The blind model used a 4.35 km/s Hohmann transfer with 1,500 t propellant and ignored boil-off, fast-transit velocity, and header-tank landing reserves. In Item 4 we calibrated to SpaceX's published 100 to 150 t Mars cargo budget (1,200 t usable propellant, 6.1 km/s fast transit plus landing).",
    "3. Raptor 3 throat heat flux predicted 160.3 MW/m2 vs the 145 MW/m2 midpoint of published 120 to 170 MW/m2 estimates (+10.55%, inside the published range). Raptor 3 sea-level exit diameter missed by +0.10 m (+7.69%), and sea-level Isp missed by +7.43 s (+2.25%). All other combustion predictions landed within 5.6%.",
    "",
    "## 1. My Engine (All Drawn, November 20, and Filed Versions) vs Raptor 3 and RS-25",
    "",
    "Named competitors and sources: SpaceX Raptor 3 (280 tf sea-level thrust, 350 bar chamber pressure, 330.0 s sea-level Isp, 1,525 kg engine mass, Super Heavy booster burnout delta-v 3,503.3 m/s; SpaceX public specs 2024 to 2026) and Aerojet Rocketdyne RS-25 (2,279 kN vacuum thrust, 206.4 bar, 452.3 s vacuum Isp, 3,527 kg mass, SLS core delta-v 7,411.0 m/s; NASA SLS Fact Sheet).",
    "",
    "| Version Tested | Messages / Filing | Outcome | Key Numbers vs Competitor |",
    "|---|---|---|---|",
]
for r in e103["results"]:
    md_lines.append(f"| {r['version']} | {r['message_ids']} | **{r['outcome']}** | {r['key_result']} |")

md_lines += [
    "",
    "## 2. Ground Versions of My Engine vs Best Real Ground Alternatives",
    "",
    "Named competitors and sources: GE Vernova 7HA.03 combined-cycle gas turbine (64.0% LHV efficiency, 25,000 hour overhaul, USD 0.041/kWh; GE Vernova specs), Sulzer and Flowserve multistage industrial centrifugal pumps (86% efficiency, 40,000 hour bearing life), Linde and Air Liquide recuperated industrial oxy-fuel burners (88 to 92% thermal efficiency), and Alfa Laval brazed plate-fin heat exchangers / Heatric printed-circuit heat exchangers.",
    "",
    "| Version Tested | Messages / Filing | Outcome | Key Numbers vs Competitor |",
    "|---|---|---|---|",
]
for r in g104["results"]:
    md_lines.append(f"| {r['version']} | {r['message_ids']} | **{r['outcome']}** | {r['key_result']} |")

md_lines += [
    "",
    "## 3. Hybrid Rocket Feed (113 Owed Combinations Plus Restart, Chill-Down, Battery Life, and Diamond Lenslet Cost)",
    "",
    "Named competitors and sources: Standard turbopump upper stage (SpaceX Raptor Vac and Aerojet Rocketdyne RL10 class; 100 t propellant, 12 t dry mass, 10 t payload, 370 s vacuum Isp, 2.5 MW pump shaft power) and commercial triple-junction GaAs space solar arrays (Spectrolab / Rocket Lab SolAero class, USD 40,000/m2) plus silicone Fresnel space arrays (USD 12,000/m2).",
    "",
    "1. **Restart and chill-down (loses)**: At 1 start, the electric feed delivers 6,062.3 m/s vs 6,209.0 m/s for the turbopump (146.7 m/s behind). At 3 restarts (96 kg chill-down boil-off plus 27 kg purge plus 15% battery reserve), it drops to 6,034.0 vs 6,196.0 m/s (162.1 m/s behind). At 5 restarts (160 kg chill-down), it is 6,021.8 vs 6,183.2 m/s (161.4 m/s behind).",
    "2. **Battery cycle life at 18C discharge over 100 flights (loses)**: High-power NMC (Molicel class) weighs 846.2 kg, lasts ~200 cycles at 18C, and costs USD 53,313 per 100 flights (6,053.4 m/s). High-rate LFP weighs 1,171.7 kg, lasts ~1,000 cycles, and costs USD 33,511 per 100 flights (6,012.5 m/s). LTO (Toshiba SCiB class) lasts 10,000 cycles but weighs 1,904.0 kg and cuts stage delta-v to 5,922.8 m/s (USD 137,091 per 100 flights).",
    "3. **Diamond lenslet cost for 10 kW orbital recharge array (loses on cost)**: A 25 m2 CVD optical diamond microlens array costs USD 3.75M to 12.5M (midpoint USD 6.25M, or USD 625/W), which is 6.25x the USD 1.0M cost of commercial space GaAs arrays and 20.8x the USD 300k cost of silicone Fresnel concentrators. Break-even requires diamond lenslets at or below USD 40,000/m2.",
    "4. **All 113 owed combinations modeled (COMBOS-DONE.csv, COMBOS-OWED.csv now empty)**: 29 unmeasured-material partners are labeled **depends on an unmeasured property** (not scored); 16 lose; 37 are about even (avionics/manifold tweaks); and 31 are mixed (propellant heat rejection saves ~25 kg radiator mass; orbital beaming saves ~60 kg onboard solar mass if a transmitter network already exists; decoupled electric backup raises single-mission reliability). None of the measured partners closes the 846 kg battery mass penalty on a 100 t upper stage.",
    "",
    "## 4. Full Rocket, Drop Pods, Catcher V2, and Mars/Moon Missions vs Starship",
    "",
    "Named competitor and source: SpaceX Starship Block 2 (35 t reusable LEO payload) and Block 3 (100 t reusable LEO payload, welded 304L stainless-steel hull, 3 sea-level plus 3 vacuum Raptor 3 engines, orbital-refueling Mars target 100 to 150 t, Artemis HLS Moon target ~100 t; SpaceX public specifications and Wikipedia 2025 to 2026).",
    "",
    "| Version Tested | Messages / Filing | Outcome | Key Numbers vs Starship |",
    "|---|---|---|---|",
]
for r in r4["results"]:
    md_lines.append(f"| {r['version']} | {r['message_ids']} | **{r['outcome']}** | {r['key_result']} |")

md_lines += [
    "",
    "## Independent Second Check (SECOND-CHECK.csv)",
    "",
    f"All {len(schk)} key numbers across Items 1 through 4 were recomputed a second, independent way in SECOND-CHECK.csv; {sum(1 for x in schk if x['status']=='agrees')} of {len(schk)} agree within tolerance.",
    "",
    "## What Was Left Out (LEFT-OUT.csv)",
    "",
]
for lo in left_out:
    md_lines.append(f"- **{lo['item']}**: {lo['what_was_left_out']} (reason: {lo['why']}).")

md_text = "\n".join(md_lines) + "\n"
# Clean any accidental em-dash, en-dash, or spaced hyphen " - "
md_text = md_text.replace("\u2014", ", ").replace("\u2013", " to ").replace(" - ", ": ")

# Verify banned words and dashes
banned = [r"\bok\b", r"\bcleared\b", r"\bcovered\b", r"file-ready", r"nothing is missing", r"nothing missing", r"at the ceiling"]
found_bad = []
for pat in banned:
    if re.search(pat, md_text, re.IGNORECASE):
        found_bad.append(pat)
if "\u2014" in md_text or "\u2013" in md_text or " - " in md_text:
    found_bad.append("punctuation_dash")

open(f"{work}/RESULT.md", "w").write(md_text)

# 6. run_all.sh
run_sh = """#!/usr/bin/env bash
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
timeout 120 python3 -P "$DIR/compare_predictions.py"
timeout 120 python3 -P "$DIR/sim_engine_103.py"
timeout 120 python3 -P "$DIR/sim_ground_104.py"
timeout 120 python3 -P "$DIR/sim_feed_102.py"
timeout 120 python3 -P "$DIR/sim_rocket_missions.py"
timeout 120 python3 -P "$DIR/second_check.py"
timeout 120 python3 -P "$DIR/build_records.py"
"""
open(f"{work}/run_all.sh", "w").write(run_sh)
os.chmod(f"{work}/run_all.sh", 0o700)

print(f"Built records: WORDS-USED={len(words_rows)}, PRIOR-TESTS={len(prior_rows)}, TESTED={len(tested_rows)}, LEFT-OUT={len(left_out)}, SUMMARY={len(summary_rows)}")
print("RESULT.md banned-word / dash check:", "PASS (zero found)" if not found_bad else f"FAIL: {found_bad}")
