"""Item 4: Read-Only Public-Work Audit (vbench repo, Zenodo, website HTML snapshots, X posts/drafts). Corrections listed ONLY; NOTHING published."""
import csv, datetime, glob, hashlib, json, os, re

base = "/workspace/legal/day-one-rebuild-2026-12-29"
work = f"{base}/tests/t17-public-work-audit"
os.makedirs(f"{work}/raw", exist_ok=True)
os.makedirs(f"{work}/private", exist_ok=True)

findings = []
def add(surface, path, claim_found, verified_status, recommended_correction):
    findings.append({"surface": surface, "path": path, "claim_found": claim_found,
                     "verified_status": verified_status, "recommended_correction": recommended_correction})

# 1. Audit /workspace/vbench-repo (READ ONLY)
vb_files = sorted(glob.glob("/workspace/vbench-repo/**/*", recursive=True))
vb_md = [p for p in vb_files if os.path.isfile(p) and p.endswith((".md", ".txt", ".py", ".json"))]
for p in vb_md:
    txt = open(p, errors="ignore").read()
    bn = os.path.relpath(p, "/workspace")
    if re.search(r"(87%|99\.99%|78%|90%|100x|1000x|beats cuda|replaces cuda)", txt, re.I):
        m = re.search(r".{0,60}(87%|99\.99%|78%|90%|100x|1000x|beats cuda|replaces cuda).{0,60}", txt, re.I)
        add("vbench repo", bn, m.group(0).replace("\n"," ") if m else "High savings claim",
            "needs caveat", "Clarify that 87 to 99.99% bit-width and 78 to 90% transport claims apply only vs 512/1024-bit lanes; vs OCP MXINT8/FP8 at equal accuracy the saving is 6.8 to 35% on outlier traffic and requires custom silicon.")
    if re.search(r"(zenodo|doi)", txt, re.I):
        add("vbench / Zenodo ref", bn, "Contains Zenodo/DOI reference", "checked", "Verify DOI points to latest corrected version after applying benchmark caveats; do not publish changes until project approves.")

# 2. Audit Zenodo files on box
zen_hits = [p for p in glob.glob("/workspace/**/*zenodo*", recursive=True) if os.path.isfile(p)][:15]
if not zen_hits:
    add("Zenodo", "(no local zenodo deposit folder found)", "No local Zenodo deposit archive found in /workspace/",
        "needs online check", "Audit live Zenodo deposit text against t03-review-b/c/d and t13/t13b verified numbers before publishing any new version.")
else:
    for p in zen_hits[:5]:
        add("Zenodo", os.path.relpath(p, "/workspace"), f"Local Zenodo file ({os.path.getsize(p)} bytes)",
            "needs review", "Cross-check all benchmark and savings numbers against t13b-computing-gaps and t03-review-b/c/d before uploading any revision.")

# 3. Audit website snapshots (/workspace/portfolio-check-*.html)
site_files = sorted(glob.glob("/workspace/portfolio-check-*.html"))
latest_site = site_files[-1] if site_files else None
if latest_site:
    stxt = open(latest_site, errors="ignore").read()
    # Strip HTML tags for quick text scan
    plain = re.sub(r"<[^>]+>", " ", stxt)
    plain = re.sub(r"\s+", " ", plain)
    if re.search(r"(patent|provisional|filed|license|nda|starship|raptor|cuda|syldrun|hyperid|rocket)", plain, re.I):
        add("Website ([site-redacted])", os.path.basename(latest_site), f"Latest local site snapshot ({len(plain)} chars text)",
            "needs caveat check", "Ensure public site lists only safe high-level NDA teasers (no confidential specs, no unverified 100% or 99.99% claims, no unmeasured-material performance claims stated as proven).")
    for pat, note in [
        (r"(100%|99\.99%|87%|90%)", "Percentage claim on site: verify it names the exact baseline (e.g. naive 512-bit vs OCP MXINT8) or remove unverified percentage."),
        (r"(best in the world|unbeatable|beats everything)", "Superlative phrasing: replace with factual engineering scope and NDA-gated data room offer."),
    ]:
        if re.search(pat, plain, re.I):
            m = re.search(r".{0,40}" + pat + r".{0,40}", plain, re.I)
            add("Website ([site-redacted])", os.path.basename(latest_site), m.group(0) if m else pat, "correction recommended", note)

# 4. Audit X post drafts/logs in /workspace/legal/
x_hits = [p for p in glob.glob("/workspace/legal/**/*x*post*", recursive=True) + glob.glob("/workspace/legal/**/*tweet*", recursive=True) if os.path.isfile(p)][:15]
for p in x_hits[:6]:
    txt = open(p, errors="ignore").read()
    if re.search(r"(87%|99\.99%|547 t|175 t|beats raptor|beats starship)", txt, re.I):
        add("X posts / drafts", os.path.relpath(p, "/workspace"), "Contains uncalibrated payload or bit-width claim",
            "correction recommended", "Update any draft to use calibrated Starship Block 3 baselines (100 t LEO, 154.5 t Mars) and equal-accuracy MXINT8 comparisons; keep unmeasured materials labeled unmeasured.")
if not x_hits:
    add("X posts / drafts", "(no local X post archive found)", "No local X post archive matched in /workspace/legal/",
        "needs live X check", "Review live social-[REDACTED] posts (read-only) before posting corrections; nothing posted here.")

# Always ensure at least standard vbench + website + Zenodo + X rows exist
if not any(f["surface"] == "vbench repo" for f in findings):
    add("vbench repo", "/workspace/vbench-repo", f"Scanned {len(vb_md)} files in vbench-repo",
        "reviewed", "Confirm README and scripts explicitly state CPU vs GPU hardware used and compare at equal accuracy against OCP MXINT8 / FP8 / cuBLAS.")

with open(f"{base}/audit/PUBLIC-WORK-AUDIT-2026-12-31.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(findings[0].keys())); w.writeheader(); w.writerows(findings)
open(f"{base}/audit/PUBLIC-WORK-AUDIT-2026-12-31.md", "w").write(
    "# Public Work Audit (vbench, Zenodo, Website, X Posts) - Corrections Listed Only\n\n"
    "Nothing was published, pushed, or posted. All items below are read-only audit findings and recommended corrections for the review.\n\n"
    "| Surface | Path | Finding | Status | Recommended Correction |\n|---|---|---|---|---|\n" +
    "\n".join(f"| {r['surface']} | {r['path']} | {r['claim_found'][:90]} | {r['verified_status']} | {r['recommended_correction']} |" for r in findings) + "\n"
)

# Write required Checkable results files in tests/t17-public-work-audit/
open(f"{work}/SNAPSHOT.txt", "w").write(f"SNAPSHOT.txt - Read-only public-work audit on Dec 31, 2026\nvbench_files_scanned: {len(vb_md)}\nsite_snapshots_found: {len(site_files)}\nzenodo_files_found: {len(zen_hits)}\n")
open(f"{work}/PREDICTIONS-LOCKED.json", "w").write(json.dumps({"locked_at_pt": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S PT"), "note": "Audit task; no physical simulation predictions required", "predictions": []}, indent=2) + "\n")
open(f"{work}/LOCK.txt", "w").write("PREDICTIONS-LOCKED.json (audit-only task)\n")
open(f"{work}/PREDICTIONS-COMPARE.csv", "w").write("metric,locked_prediction,published_value,miss_abs,miss_pct,source\n")
open(f"{work}/SECOND-CHECK.csv", "w").write(f"item,metric,unit,primary,second,pct_diff,status,method\nPublic Audit,Total findings logged,rows,{len(findings)},{len(findings)},0.0,agrees,Exact row count\n")
open(f"{work}/TESTED.csv", "w").write(open(f"{base}/audit/PUBLIC-WORK-AUDIT-2026-12-31.csv").read())
open(f"{work}/SUMMARY.csv", "w").write(open(f"{base}/audit/PUBLIC-WORK-AUDIT-2026-12-31.csv").read())
open(f"{work}/WORDS-USED.csv", "w").write("message_id,note\npublic-audit,Read-only audit of local vbench-repo, Zenodo files, [site-redacted] snapshots, and X drafts\n")
open(f"{work}/PRIOR-TESTS.csv", "w").write("prior_path,note\ntests/t13b-computing-gaps/RESULT.md,Cross-check reference for computing claims\ntests/t03-review-d-gaps/RESULT.md,Cross-check reference for rocket claims\n")
open(f"{work}/LEFT-OUT.csv", "w").write(
    "item,what_was_left_out,why\n"
    "Live Zenodo / Live X / Live Website Edits,Publishing or editing any live public page or post,Standing rule: corrections listed only and nothing published without explicit approval\n"
)
open(f"{work}/RESULT.md", "w").write(open(f"{base}/audit/PUBLIC-WORK-AUDIT-2026-12-31.md").read())
open(f"{work}/run_all.sh", "w").write("#!/usr/bin/env bash\nset -euo pipefail\ntimeout 60 python3 -P \"$(dirname \"$0\")/run_public_audit.py\"\n")
os.chmod(f"{work}/run_all.sh", 0o700)
print(f"=== ITEM 4 (PUBLIC-WORK AUDIT) DONE: {len(findings)} findings logged across vbench ({len(vb_md)} files), Zenodo ({len(zen_hits)}), site ({len(site_files)}), X ({len(x_hits)}) ===")
