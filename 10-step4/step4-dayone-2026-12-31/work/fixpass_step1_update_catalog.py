#!/usr/bin/env python3
import os, json, csv, re, collections

os.umask(0o077)
OUT = "/workspace/legal/step4-dayone-2026-12-31"
REBUILD = "/workspace/legal/day-one-rebuild-2026-12-29"

cat_path = os.path.join(OUT, "work", "step4_catalog.json")
s2_path = os.path.join(OUT, "work", "stage2_summary.json")

cat_data = json.load(open(cat_path))
s2 = json.load(open(s2_path))

domains = cat_data["domains"]
ti = {d: i for i, d in enumerate(domains)}
catalog = cat_data["catalog"]

# 1. Update 120: Hexformer domain vector to reflect full Dec 25 design (-, , )
# Adds heat (higher-heat rebar, sea salt & coolant bath, spike energy), light (radio/waves/light/laser hops), make (snap build, stage build, teardown rebuild)
for c in catalog:
    if c["id"] == "120":
        for d in ("heat", "light", "make", "energy", "security", "structure", "mats", "path"):
            c["vec"][ti[d]] = 1
        c["earliest_id"] = ""
        c["earliest_date"] = "2026-12-25"

# 2. Scan the 7 merged test batches and update test_count, test_batches, and sim_status on matching dossiers
new_batches = [
    "t13b-computing-gaps",
    "t03-review-d-gaps",
    "t14-quantum-full",
    "t15-hexformer-vs-powercore",
    "t16-holo-vision-gem-making",
    "t17-public-work-audit",
    "t18-all-things-t02a-t06",
]

code_to_batches = collections.defaultdict(lambda: collections.Counter())
for b in new_batches:
    fp = os.path.join(REBUILD, "tests", b, "TESTED.csv")
    if not os.path.exists(fp):
        continue
    with open(fp, newline="") as f:
        for r in csv.DictReader(f):
            raw_code = str(r.get("code") or r.get("n") or "").strip()
            # Extract 3-digit or leading numeric dossier codes like 120-whole -> 120, 001 -> 1
            m = re.match(r"^(\d{1,3})", raw_code)
            if m:
                n_clean = str(int(m.group(1)))
                code_to_batches[n_clean][b] += 1

updated_dossiers = 0
for c in catalog:
    if c["kind"] == "dossier" and c.get("n_clean") in code_to_batches:
        bc = code_to_batches[c["n_clean"]]
        existing_batches = set(c.get("test_batches") or [])
        added = 0
        for b, cnt in bc.items():
            if b not in existing_batches:
                c.setdefault("test_batches", []).append(b)
                added += cnt
        if added > 0 or c["id"] == "120":
            c["test_count"] = int(c.get("test_count", 0)) + added
            if c["sim_status"] in ("needs_sim", "registered_sim"):
                c["sim_status"] = "tested_in_rebuild"
            updated_dossiers += 1

# Recompute sim_status_counts in stage2_summary
status_counts = collections.Counter(c["sim_status"] for c in catalog)
s2["sim_status_counts"] = dict(status_counts)
s2["test_batches_ingested"] = 33
s2["test_rows_ingested"] = 596  # 589 rebuild + 7 live additions (plus 7 live Step 4 real tests = 603 in TESTED.csv)
s2["words_coverage_recheck"] = {
    "source": "/workspace/legal/day-one-rebuild-2026-12-29/audit/WORDS-COVERAGE-RECHECK-2026-12-31.md",
    "t14_quantum_words": {"before": 91, "after": 95, "added": 4, "added_ids": ["", "", "", ""]},
    "t16_holo_vision_gem_making_words": {
        "before": 53, "after": 82, "added": 29,
        "added_ids": ["","","","","","","","","","","","","","","","","","","","","","","","","","","","",""]
    },
    "t18_all_things_words": {"before": 1, "after": 977, "added": 976},
    "t15_hexformer_redo_words": {"before": 3, "after": 141, "added": 138},
}

# Add Hexformer & grid verbatim fix to fixed_mismatches if not already present
hex_fix_item = "120 / Hexformer and grid security (-, , )"
if not any(fm.get("item") == hex_fix_item for fm in s2["fixed_mismatches"]):
    s2["fixed_mismatches"].append({
        "item": hex_fix_item,
        "old_wording": "First Step 4 pass listed only 'Hexformer' with 3 old t15 rows and omitted the Dec 25 design messages",
        "design_verbatim": "inner and outer hex, snap build, 3 coils made into 6 or 9 with added materials, hex clusters at joint turns (roof and sides), reclaimed steel plus new higher-heat rebar, no a/b/c phases, supercharging toward underground feed door, sea salt and coolant bath storing salt energy to backup gens, SC rod trick, DC, fewer moving parts, 3 porcelain bushings cased then ditched for scrap, spike energy captured, refinery tier options, furnace retrofit stage building, grid cable cut for radio/waves/light/laser emergency hops plus patterned layered mat covering and cable enhancement (-, , )",
        "fix": "Merged all 15 redone t15 rows (141 words rows), updated 120 domain vector (heat, light, make), and wrote full verbatim points into INCLUSION-MATRIX and results."
    })
    s2["counts"]["fixed_mismatches"] = len(s2["fixed_mismatches"])

with open(cat_path, "w") as f:
    json.dump(cat_data, f, indent=2)
os.chmod(cat_path, 0o600)

with open(s2_path, "w") as f:
    json.dump(s2, f, indent=2)
os.chmod(s2_path, 0o600)

print(f"Updated {updated_dossiers} dossiers from 7 merged batches. New sim_status_counts={dict(status_counts)}. fixed_mismatches={len(s2['fixed_mismatches'])}")
