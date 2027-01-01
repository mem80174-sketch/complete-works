"""Read QUEUE.md tail, locate 61.txt/53.txt, extract ALL project pod/ship messages, and write SNAPSHOT.txt."""
import glob, hashlib, json, os, re

base = "/workspace/legal/day-one-rebuild-2026-12-29"
work = f"{base}/tests/t03-review-c-pods"
os.makedirs(f"{work}/raw", exist_ok=True)
os.makedirs(f"{work}/private", exist_ok=True)

# 1. QUEUE.md tail
q = open(f"{base}/tests/QUEUE.md").read()
print("=== QUEUE.md TAIL ===")
print(q[-1500:])

# 2. Check t03-review-b/SNAPSHOT.txt for exact 61.txt and 53.txt paths
sb = open(f"{base}/tests/t03-review-b/SNAPSHOT.txt").read()
print("\n=== t03-review-b SNAPSHOT paths ===")
print(sb)

# 3. Extract ALL project pod/ship messages from WORDS-COMPLETE.jsonl (excluding row 2633)
must_ids = {"", "", "", "", "", "", "", "", "", "", "", "", "", "", "", ""}
kw = [
    "escape pod", "drop pod", "battery pod", "fuel-hold", "fuel pod", "leg-pad", "leg pad",
    "180 flip", "jettison", "drop tank", "as gas", "store gas", "stored as gas", "liquef",
    "splittable", "push-and-twist", "push and twist", "interlock ring", "kitchen", "living",
    "medical", "toss", "starlink", "self-driving", "catcher", "lampshade", "more payload",
    "cargo middle", "fuel top", "battery at bottom"
]
must_hits = []
extra_hits = []
with open(f"{base}/WORDS-COMPLETE.jsonl") as f:
    for i, line in enumerate(f):
        if i == 2633:
            continue
        d = json.loads(line)
        mid = d.get("id", "")
        txt = d.get("text") or ""
        tl = txt.lower()
        if mid in must_ids:
            must_hits.append((mid, d.get("time_pt", ""), txt))
        elif any(k in tl for k in kw):
            extra_hits.append((mid, d.get("time_pt", ""), txt[:220].replace("\n", " ")))

print(f"\n=== MUST-READ POD/SHIP MESSAGES ({len(must_hits)}) ===")
for mid, tpt, txt in must_hits:
    print(f"--- {mid} [{tpt}] ---")
    print(txt[:600].replace("\n", " "))

print(f"\n=== RELATED-WORDING MESSAGES ({len(extra_hits)} hits, showing last 25) ===")
for mid, tpt, ex in extra_hits[-25:]:
    print(f"  {mid} [{tpt}]: {ex}")

# 4. Freeze SNAPSHOT.txt
snap_files = [
    f"{base}/WORDS-COMPLETE.jsonl",
    f"{base}/MESSAGE-MAP.csv",
    f"{base}/tests/QUEUE.md",
    f"{base}/tests/t03-review-b/RESULT.md",
    f"{base}/tests/t03-review-b/raw/rocket_missions.json",
]
# Find 61.txt and 53.txt anywhere under /workspace/legal
for name in ["61.txt", "53.txt"]:
    hits = glob.glob(f"/workspace/legal/**/{name}", recursive=True)
    if hits:
        snap_files.append(sorted(hits)[0])
        print("Found patent file:", sorted(hits)[0])

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for ch in iter(lambda: f.read(1 << 20), b""):
            h.update(ch)
    return h.hexdigest()

lines = ["SNAPSHOT.txt - Frozen input SHA-256 hashes for tests/t03-review-c-pods/", ""]
for p in sorted(set(snap_files)):
    if os.path.isfile(p):
        lines.append(f"{sha256_file(p)}  {p}")
open(f"{work}/SNAPSHOT.txt", "w").write("\n".join(lines) + "\n")
print(f"\nWrote SNAPSHOT.txt with {len(lines)-2} frozen input hashes.")
