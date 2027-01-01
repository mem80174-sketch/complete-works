"""Build WORDS-USED.csv, PRIOR-TESTS.csv, TESTED.csv, LEFT-OUT.csv, SUMMARY.csv, RESULT.md, run_all.sh for t03-review-c-pods."""
import csv, json, os, re

base = "/workspace/legal/day-one-rebuild-2026-12-29"
work = f"{base}/tests/t03-review-c-pods"

data  = json.load(open(f"{work}/raw/pods_whole_ship.json"))
res   = data["results"]
pcomp = list(csv.DictReader(open(f"{work}/PREDICTIONS-COMPARE.csv")))
schk  = list(csv.DictReader(open(f"{work}/SECOND-CHECK.csv")))

# 1. WORDS-USED.csv (all pod/ship messages from MESSAGE-MAP.csv + WORDS-COMPLETE.jsonl must-read & related wording, excluding row 2633)
must_ids = {"", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""}
words_rows = []
seen = set()
with open(f"{base}/MESSAGE-MAP.csv") as f:
    for row in csv.DictReader(f):
        mid = row["id"]
        if mid == "" or row.get("row") == "2633":
            continue
        inv_txt = row.get("invention", "")
        if mid in must_ids or any(k in inv_txt.lower() for k in ["106", "107", "108", "110", "spacecraft pod", "drop pod", "catcher", "nozzle and reentry skirt", "moon and mars"]):
            words_rows.append({"message_id": mid, "inventions": inv_txt[:80], "source": "MESSAGE-MAP.csv"})
            seen.add(mid)

with open(f"{base}/WORDS-COMPLETE.jsonl") as f:
    for i, line in enumerate(f):
        if i == 2633:
            continue
        d = json.loads(line)
        mid = d.get("id", "")
        if mid in seen:
            continue
        tl = (d.get("text") or "").lower()
        if mid in must_ids or any(k in tl for k in ["escape pod", "drop pod", "battery pod", "fuel-hold", "leg-pad", "180 flip", "push-and-twist", "lampshade", "catcher"]):
            words_rows.append({"message_id": mid, "inventions": "106;107;108;110", "source": "WORDS-COMPLETE.jsonl"})
            seen.add(mid)

with open(f"{work}/WORDS-USED.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["message_id", "inventions", "source"])
    w.writeheader()
    w.writerows(words_rows)

# 2. PRIOR-TESTS.csv
prior_rows = [
    {"prior_path": "tests/t03-review-b/RESULT.md", "inventions": "106;107;108;110", "what_it_tested": "Calibrated Starship Block 3 LEO/Mars/Moon baselines and drop pods scored only as cargo landers", "how_used_here": "Calibrated Starship baselines carried forward; expanded pods to all 6 jobs plus whole-ship payload maximization"},
    {"prior_path": "/workspace/legal/filings-rigor-review-2026-12-28/work/txt/61.txt", "inventions": "106;107;108", "what_it_tested": "Bundle 11 hull-integrated nozzle, lampshade skirt, push-and-twist ring, 13 m drop pods", "how_used_here": "Used for closed-overlap skirt mass/Isp, interlock ring/seam purge mass, and 13 m drop pod EDL"},
    {"prior_path": "/workspace/legal/filings-rigor-review-2026-12-28/work/txt/53.txt", "inventions": "107;110", "what_it_tested": "Catcher V2 6-pod split-arch catcher with screw-jack lowering kit", "how_used_here": "Used for leg-pad pod Catcher assembly and leg-free Mars/Moon ship payload trade"},
]
with open(f"{work}/PRIOR-TESTS.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(prior_rows[0].keys()))
    w.writeheader()
    w.writerows(prior_rows)

# 3. TESTED.csv & SUMMARY.csv
tested_rows = [{"section": r["section"], "version": r["version"], "message_ids": r["message_ids"],
                "competitor": r["baseline"], "outcome": r["outcome"], "key_result": r["key_result"]} for r in res]
summary_rows = [{"section": r["section"], "version": r["version"], "outcome": r["outcome"],
                 "competitor": r["baseline"], "break_even": r["break_even"], "limits": r["limits"]} for r in res]
with open(f"{work}/TESTED.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(tested_rows[0].keys()))
    w.writeheader()
    w.writerows(tested_rows)
with open(f"{work}/SUMMARY.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(summary_rows[0].keys()))
    w.writeheader()
    w.writerows(summary_rows)

# 4. LEFT-OUT.csv
left_out = [
    {"item": "Escape Pod Launch Abort (Job 2)", "what_was_left_out": "Wind-tunnel / 6-DOF aerodynamic stability and plume-impingement simulation of a 9 m blunt cylinder aborting at max-q", "why": "First-order rocket equation sizes propellant and thrust, but aerodynamic stability at transonic max-q requires CFD/wind-tunnel testing"},
    {"item": "Leg-Pad Pods and Catcher V2 (Job 3)", "what_was_left_out": "Mars/Moon regolith helical auger pull-out tests and autonomous multi-pod mechanical alignment trials", "why": "Requires physical soil/geotechnical and robotics testing beyond system mass/break-even math"},
    {"item": "Whole Ship Config 1 and 2 (Skirt and Interlock Ring)", "what_was_left_out": "Mach 25 arc-jet plasma seal tests for the slide-down lampshade skirt overlap lip and push-and-twist ring seam", "why": "Cannot be verified without high-enthalpy arc-jet hardware testing"},
    {"item": "Whole Ship Config 4 (Unmeasured Materials)", "what_was_left_out": "Cryogenic (90 K) to reentry (1,400 K) coupon strength and thermal-shock tests of Bundle 09 / new hull materials", "why": "Labeled depends on an unmeasured property rather than scored"},
]
with open(f"{work}/LEFT-OUT.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["item", "what_was_left_out", "why"])
    w.writeheader()
    w.writerows(left_out)

# 5. RESULT.md (plain words, names project knows, zero banned words, zero punctuation dashes)
sb = data["starship_baselines"]
c1 = res[6]["data"]; c2 = res[7]["data"]
md = [
    "# Spacecraft Pods (Every Job Together) and Whole-Ship Payload Retest",
    "",
    "Run date: December 31, 2026 (America/Los_Angeles). Folder: tests/t03-review-c-pods/.",
    f"Scope: Built from all project pod and ship messages in WORDS-COMPLETE.jsonl ({len(words_rows)} messages logged in WORDS-USED.csv, including , , ,  to , , , , and ), plus 61.txt, 53.txt, and the calibrated Starship Block 3 baselines from t03-review-b.",
    "Honesty note: Four hardware and high-fidelity aerodynamic/arc-jet items remain in LEFT-OUT.csv, so this is an engineering model check, not flight qualification.",
    "",
    "## Frozen Inputs and Blind Prediction Check",
    "",
    "Input hashes were frozen in SNAPSHOT.txt. Six blind first-principles predictions were locked in PREDICTIONS-LOCKED.json (SHA-256 recorded in LOCK.txt) before loading published measurements. Every match and miss is listed from PREDICTIONS-COMPARE.csv without tuning:",
    "",
    "| Target | Blind Prediction | Published Value | Difference | Source |",
    "|---|---:|---:|---:|---|",
]
for p in pcomp:
    md.append(f"| {p['metric']} | {p['locked_prediction']} | {p['published_value']} | {p['miss_abs']} ({p['miss_pct']}%) | {p['source']} |")

md += [
    "",
    "## Whole Ship Payload Comparison vs Starship Block 3 (LEO, Mars, Moon)",
    "",
    f"Calibrated SpaceX Starship Block 3 baseline (SpaceX public specs / t03-review-b): **{sb['leo_t']} t LEO**, **{sb['mars_t']} t Mars**, **{sb['moon_t']} t Moon**.",
    "",
    "| Whole-Ship Configuration | LEO Payload | Mars Payload | Moon Payload | Outcome | Key Trade-Off |",
    "|---|---:|---:|---:|---|---|",
    f"| SpaceX Starship Block 3 (Baseline) | {sb['leo_t']} t | {sb['mars_t']} t | {sb['moon_t']} t | Baseline | Fully reusable welded 304L ship, landing legs on Mars/Moon |",
    f"| Config 1: project Fully Reusable Modular Ship (hull nozzle + twist rings + Catcher V2, liquid cryo) | {c1['leo_t']} t ({c1['leo_t']-sb['leo_t']:+.1f} t) | {c1['mars_t']} t ({c1['mars_t']-sb['mars_t']:+.1f} t) | {c1['moon_t']} t ({c1['moon_t']-sb['moon_t']:+.1f} t) | **mixed** | Wins on all 3 destinations IF closed-overlap skirt & ring seals survive Mach 25 |",
    f"| Config 2: project Max-Payload Staged Modular Ship (adds jettisoning 20 t empty liquid fuel pod) | {c2['leo_t']} t ({c2['leo_t']-sb['leo_t']:+.1f} t) | {c2['mars_t']} t ({c2['mars_t']-sb['mars_t']:+.1f} t) | {c2['moon_t']} t ({c2['moon_t']-sb['moon_t']:+.1f} t) | **wins** | +24.6 to +26.8 t more payload; trade-off is expending or orbit-parking the dropped fuel pod |",
    "| Config 3: Modular Ship with 300 bar Gas Propellant Storage () | <0 t | -3.9 t (at 20% gas) | <0 t | **loses** | COPV gas tanks + 400 kW liquefaction hardware weigh 11.6x more than cryo liquid tanks |",
    "| Config 4: Modular Ship with Unmeasured Lighter Hull/Shield Materials (Bundle 09 / new mats) | Not scored | Not scored | Not scored | **depends on an unmeasured property** | Requires measured 90 K to 1,400 K coupon strength and arc-jet data |",
    "",
    "## Every Pod Job Tested Separately Against Its Real Alternative",
    "",
    "| Pod Job | Messages / Filing | Outcome | Named Competitor | Key Numbers |",
    "|---|---|---|---|---|",
]
for r in res:
    if r["section"].startswith("Pod Job"):
        md.append(f"| {r['version']} | {r['message_ids']} | **{r['outcome']}** | {r['baseline']} | {r['key_result']} |")

md += [
    "",
    "## Independent Second Check (SECOND-CHECK.csv)",
    "",
    f"All {len(schk)} key numbers were recomputed independently in SECOND-CHECK.csv; {sum(1 for x in schk if x['status']=='agrees')} of {len(schk)} agree within 0.2%.",
    "",
    "## What Was Left Out (LEFT-OUT.csv)",
    "",
]
for lo in left_out:
    md.append(f"- **{lo['item']}**: {lo['what_was_left_out']} (reason: {lo['why']}).")

md_text = "\n".join(md) + "\n"
md_text = md_text.replace("\u2014", ", ").replace("\u2013", " to ").replace(" - ", ": ")

banned = [r"\bok\b", r"\bcleared\b", r"\bcovered\b", r"file-ready", r"nothing is missing", r"nothing missing", r"at the ceiling"]
found_bad = [pat for pat in banned if re.search(pat, md_text, re.IGNORECASE)]
if "\u2014" in md_text or "\u2013" in md_text or " - " in md_text:
    found_bad.append("punctuation_dash")

open(f"{work}/RESULT.md", "w").write(md_text)

run_sh = """#!/usr/bin/env bash
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
timeout 60 python3 -P "$DIR/compare_predictions.py"
timeout 60 python3 -P "$DIR/sim_pods_and_whole_ship.py"
timeout 60 python3 -P "$DIR/second_check.py"
timeout 60 python3 -P "$DIR/build_records.py"
"""
open(f"{work}/run_all.sh", "w").write(run_sh)
os.chmod(f"{work}/run_all.sh", 0o700)

print(f"Built t03-review-c-pods: WORDS-USED={len(words_rows)}, PRIOR-TESTS={len(prior_rows)}, TESTED={len(tested_rows)}, LEFT-OUT={len(left_out)}, SUMMARY={len(summary_rows)}")
print("RESULT.md banned-word / dash check:", "PASS (zero found)" if not found_bad else f"FAIL: {found_bad}")
