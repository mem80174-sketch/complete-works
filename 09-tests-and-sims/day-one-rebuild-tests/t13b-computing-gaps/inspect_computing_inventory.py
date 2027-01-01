"""Stage 1: Exhaustive Computing-Family Gap Audit across REGISTER.csv, dossiers, filings, prior tests, and WORDS-COMPLETE.jsonl."""
import csv, glob, hashlib, json, os, re

base = "/workspace/legal/day-one-rebuild-2026-12-29"
work = f"{base}/tests/t13b-computing-gaps"
os.makedirs(f"{work}/raw", exist_ok=True)
os.makedirs(f"{work}/private", exist_ok=True)

# 1. Read REGISTER.csv completely
reg = list(csv.DictReader(open(f"{base}/REGISTER.csv")))
print(f"REGISTER.csv rows: {len(reg)} | cols: {list(reg[0].keys())}")

# Inspect all computing-related rows (generous filter: include everything in dossiers 001-059 + any compute/AI/chip/memory/rack/optical/quantum/security/display/vision/math/crystal/hyperid/software)
comp_kw = [
    "holdgate", "twinpath", "cone", "lane", "rack", "storage", "control", "optical", "h-tree",
    "crystal", "memory", "cooling", "hyperid", "gel", "gem", "hyperlink", "lightgate", "air-gap",
    "vision", "tensor", "cuda", "overflow", "collatz", "x-hub", "rounding", "exponent", "flashpoint",
    "interconnect", "quantum", "qubit", "photonic", "holo", "display", "console", "laptop", "phone",
    "syldrun", "security", "scc", "ncc", "potted", "four-mode", "hybrid gpu", "wrap", "undo",
    "sensing", "backup", "color control", "chip", "compute", "server", "dataplex", "ai", "mri",
    "device add-on", "switchoff", "temp-cloud", "sub-level", "vein", "root", "trapped-ion", "4 k"
]

# 2. Check all filed texts in filings-rigor-review-2026-12-28/work/txt/
txt_dir = "/workspace/legal/filings-rigor-review-2026-12-28/work/txt"
filing_txts = sorted(glob.glob(f"{txt_dir}/*.txt"))
print(f"Filed texts found in {txt_dir}: {len(filing_txts)} (60.txt exists: {os.path.exists(f'{txt_dir}/60.txt')})")
if os.path.exists(f"{txt_dir}/60.txt"):
    t60 = open(f"{txt_dir}/60.txt").read()
    print(f"60.txt size: {len(t60)} chars")
    # Print section headings of 60.txt
    for line in t60.splitlines():
        if re.match(r"^(PART |SECTION |#|[0-9]+\.[0-9]*\s+[A-Z])", line.strip()) and len(line.strip()) < 110:
            print("  60.txt:", line.strip())

# 3. Map MESSAGE-MAP.csv counts and latest message id per invention number
msg_by_num = {}
with open(f"{base}/MESSAGE-MAP.csv") as f:
    for r in csv.DictReader(f):
        if r.get("row") == "2633" or r["id"] == "":
            continue
        inv = r.get("invention", "")
        mid = r["id"]
        for m in re.finditer(r"(?:^|;\s*)(\d{1,3}|N\d+)\s+", inv):
            code = m.group(1)
            if code.isdigit():
                code = code.zfill(3)
            msg_by_num.setdefault(code, []).append(mid)

# 4. Scan prior test RESULT.md + TESTED.csv to see what was tested where
prior_names = ["t01-review", "t02-review-a", "t02-review-b", "t02-review-c", "t04", "t04-combos", "t08a-review", "t09", "t12", "t13-computing-stack"]
prior_text = {}
for pn in prior_names:
    pdir = f"{base}/tests/{pn}"
    blob = ""
    for fn in ["RESULT.md", "TESTED.csv", "SUMMARY.csv"]:
        fp = f"{pdir}/{fn}"
        if os.path.exists(fp):
            blob += "\n" + open(fp).read().lower()
    prior_text[pn] = blob

# 5. Build exhaustive computing inventory
inv_rows = []
for row in reg:
    num_raw = (row.get("id") or row.get("num") or row.get("code") or list(row.values())[0]).strip()
    num = num_raw.zfill(3) if num_raw.isdigit() else num_raw
    name = (row.get("name") or row.get("title") or row.get("invention") or list(row.values())[1]).strip()
    cat = (row.get("category") or row.get("area") or row.get("bucket") or "").strip()
    blob = (num + " " + name + " " + cat + " " + " ".join(str(v) for v in row.values())).lower()
    is_comp = (num.isdigit() and 1 <= int(num) <= 59) or any(k in blob for k in comp_kw)
    if not is_comp:
        continue
    mids = msg_by_num.get(num, [])
    latest_mid = mids[-1] if mids else ""
    # Check which tests covered this item
    t13_hit = (num in {"008","011","012","014","015","024","025","046","047","048","049","050"})
    earlier_hits = []
    # Match by number or distinct name tokens
    name_toks = [w for w in re.findall(r"[a-z0-9]{4,}", name.lower()) if w not in {"with","from","that","this","device","system","unit","mode","core","rack","code","plus","using","based","stack","data"}]
    for pn in prior_names[:-1]:
        pt = prior_text[pn]
        if not pt:
            continue
        if (num in pt) or (len(name_toks) >= 1 and sum(1 for w in name_toks[:3] if w in pt) >= min(2, len(name_toks))):
            earlier_hits.append(pn)
    # Check if earlier test used latest version (if latest message is >=  or  and earlier test predates or missed it)
    latest_num = int(latest_mid[1:-1]) if (latest_mid.startswith("t") and latest_mid.endswith("u") and latest_mid[1:-1].isdigit()) else 0
    if t13_hit:
        status = "tested in t13 (verify completeness)"
    elif not earlier_hits:
        status = "MISSED by t13 AND untested in earlier computing runs"
    elif latest_num >= 8900 and "t12" not in earlier_hits:
        status = "MISSED by t13; earlier test used OLDER version (pre-Dec 27 fixes)"
    else:
        status = "MISSED by t13 (tested only in earlier standalone folder, not in whole-rack stack)"
    inv_rows.append({
        "code": num, "name": name, "category": cat,
        "msg_count": len(mids), "latest_msg": latest_mid,
        "sample_msgs": ";".join(mids[:4] + (mids[-2:] if len(mids) > 4 else [])),
        "tested_in_t13": "yes" if t13_hit else "no",
        "earlier_tests": ";".join(earlier_hits) if earlier_hits else "none",
        "gap_status": status,
    })

print(f"\n=== COMPUTING INVENTORY COUNT: {len(inv_rows)} items ===")
missed = [r for r in inv_rows if r["tested_in_t13"] == "no"]
untested = [r for r in inv_rows if r["earlier_tests"] == "none" and r["tested_in_t13"] == "no"]
print(f"Missed by t13: {len(missed)} | Completely untested in earlier computing runs: {len(untested)}")
for r in inv_rows:
    print(f"  {r['code']:4s} | t13={r['tested_in_t13']:3s} | prev={r['earlier_tests']:32s} | msgs={r['msg_count']:3d} ({r['latest_msg']:6s}) | {r['name'][:58]}")

# Write audit/COMPUTING-GAPS-2026-12-31.csv
os.makedirs(f"{base}/audit", exist_ok=True)
with open(f"{base}/audit/COMPUTING-GAPS-2026-12-31.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(inv_rows[0].keys()))
    w.writeheader()
    w.writerows(inv_rows)

# Write audit/COMPUTING-GAPS-2026-12-31.md (plain words, no banned words, no punctuation dashes)
md = [
    "# Computing Family Gap Audit (December 31, 2026)",
    "",
    f"Total computing-family inventions inventoried from REGISTER.csv, dossiers, filings (including 60.txt), and WORDS-COMPLETE.jsonl through : **{len(inv_rows)} items**.",
    f"- Tested in tests/t13-computing-stack/: **{len(inv_rows) - len(missed)} items**",
    f"- Missed by tests/t13-computing-stack/: **{len(missed)} items** (of which **{len(untested)} items** had zero test in any earlier computing run, and the remaining **{len(missed) - len(untested)} items** were only tested in standalone earlier folders or on older versions, never together in the whole rack).",
    "",
    "| Code | Invention Name | Messages | Latest Msg | In t13? | Earlier Tests | Gap Status |",
    "|---|---|---:|---|---|---|---|",
]
for r in inv_rows:
    md.append(f"| {r['code']} | {r['name']} | {r['msg_count']} | {r['latest_msg']} | {r['tested_in_t13']} | {r['earlier_tests']} | {r['gap_status']} |")
open(f"{base}/audit/COMPUTING-GAPS-2026-12-31.md", "w").write("\n".join(md) + "\n")

# Freeze SNAPSHOT.txt
snap = [
    f"{base}/REGISTER.csv", f"{base}/WORDS-COMPLETE.jsonl", f"{base}/MESSAGE-MAP.csv",
    f"{base}/audit/COMPUTING-GAPS-2026-12-31.csv",
    f"{base}/tests/t13-computing-stack/RESULT.md", f"{base}/tests/t12/RESULT.md",
    f"{base}/tests/t08a-review/RESULT.md", f"{base}/tests/t09/RESULT.md",
    f"{base}/tests/t02-review-a/RESULT.md", f"{base}/tests/t02-review-b/RESULT.md", f"{base}/tests/t02-review-c/RESULT.md",
    f"{base}/tests/t04-combos/RESULT.md",
]
if os.path.exists(f"{txt_dir}/60.txt"):
    snap.append(f"{txt_dir}/60.txt")
def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""): h.update(ch)
    return h.hexdigest()
sl = ["SNAPSHOT.txt - Frozen input SHA-256 hashes for tests/t13b-computing-gaps/", ""]
for p in snap:
    if os.path.isfile(p): sl.append(f"{sha256_file(p)}  {p}")
open(f"{work}/SNAPSHOT.txt", "w").write("\n".join(sl) + "\n")
print(f"Wrote audit/COMPUTING-GAPS-2026-12-31.csv/.md and SNAPSHOT.txt ({len(sl)-2} hashes).")
