import csv, json, os, glob, subprocess

# 1. Verify protected checksums
with open("/workspace/legal/step4-dayone-2026-12-31/work/checksums_start.json") as f:
    cs = json.load(f)
print("=== CHECKSUMS ===")
for c in cs["checks"]:
    p = c["file"]
    d = os.path.dirname(p)
    r = subprocess.run(["sha256sum", "-c", os.path.basename(p)], cwd=d, capture_output=True, text=True)
    print(p, "rc=", r.returncode, r.stderr.strip()[:120])

# 2. Load 25 needs_sim from SIM-COVERAGE.csv and step4_catalog.json
with open("/workspace/legal/step4-dayone-2026-12-31/SIM-COVERAGE.csv") as f:
    cov = [r for r in csv.DictReader(f) if r["status"] == "needs_sim"]
need_ids = {r["idea_id"] for r in cov}
print(f"\n=== 25 NEEDS_SIM ({len(cov)}) ===")

with open("/workspace/legal/step4-dayone-2026-12-31/work/step4_catalog.json") as f:
    cat = json.load(f)
cat_by_id = {}
if isinstance(cat, list):
    for x in cat:
        cat_by_id[str(x.get("id", x.get("idea_id", "")))] = x
elif isinstance(cat, dict):
    items = cat.get("items", cat.get("catalog", []))
    for x in items:
        cat_by_id[str(x.get("id", x.get("idea_id", "")))] = x

# Find dossier files
dossiers = {}
for base in ["/workspace/legal/day-one-rebuild-2026-12-29/dossiers", "/workspace/legal/day-one-rebuild-2026-12-29/private"]:
    if os.path.isdir(base):
        for p in sorted(glob.glob(os.path.join(base, "**/*"), recursive=True)):
            if os.path.isfile(p):
                bn = os.path.basename(p)
                dossiers[bn] = p

out = []
for r in cov:
    iid = r["idea_id"]
    cx = cat_by_id.get(iid, {})
    matched_dossiers = [p for bn, p in dossiers.items() if bn.startswith(iid + "-") or bn.startswith(iid + "_") or bn.startswith(iid + ".")]
    info = {
        "idea_id": iid,
        "name": r["name"],
        "kind": r["kind"],
        "catalog": {k: cx.get(k) for k in ("id","name","kind","family","track","source","earliest_id","earliest_date","dossier","private","tags") if k in cx},
        "dossiers": matched_dossiers,
    }
    out.append(info)
    print(f"{iid:16s} | {r['kind']:11s} | {r['name'][:55]:55s} | dossiers={len(matched_dossiers)} | fam={cx.get('family')}")

with open("/workspace/legal/step4-dayone-2026-12-31/gapfill/needs25_index.json", "w") as f:
    json.dump(out, f, indent=2)

# Check top combos structure
with open("/workspace/legal/step4-dayone-2026-12-31/work/family_top_combos.json") as f:
    ftc = json.load(f)
print("\nfamily_top_combos keys:", list(ftc.keys())[:15] if isinstance(ftc, dict) else type(ftc))
