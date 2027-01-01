import csv, json, re, collections, hashlib, os, datetime

base = "/workspace/legal/day-one-rebuild-2026-12-29"
work = f"{base}/tests/t03-review-b"

# 1. Write SNAPSHOT.txt (frozen input hashes at start)
snap_files = [
    f"{base}/WORDS-COMPLETE.jsonl",
    f"{base}/MESSAGE-MAP.csv",
    f"{base}/REGISTER.csv",
    f"{base}/dossiers/102-hybrid-rocket-feed.md",
    f"{base}/dossiers/103-my-engine-58-395-398.md",
    f"{base}/dossiers/104-ground-versions-of-the-rocket-engine.md",
    f"{base}/dossiers/106-rocket-nozzle-and-reentry-skirt.md",
    f"{base}/dossiers/107-spacecraft-pods.md",
    f"{base}/dossiers/108-drop-pods.md",
    f"{base}/dossiers/110-moon-and-mars-mission-plans.md",
    f"{base}/tests/t03-review-a/COMBOS-OWED.csv",
    "/workspace/legal/filings-rigor-review-2026-12-28/work/txt/49.txt",
    "/workspace/legal/filings-rigor-review-2026-12-28/work/txt/61.txt",
]
with open(f"{work}/SNAPSHOT.txt", "w") as sf:
    sf.write(f"Frozen snapshot created: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S %Z')}\n")
    sf.write("Input file SHA-256 hashes and byte sizes:\n")
    for p in snap_files:
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        sz = os.path.getsize(p)
        sf.write(f"{h}  {sz:10d}  {p}\n")

# 2. Count messages per invention and check new messages ..
W = {json.loads(l)["id"]: json.loads(l) for l in open(f"{base}/WORDS-COMPLETE.jsonl")}
M = list(csv.DictReader(open(f"{base}/MESSAGE-MAP.csv")))
targets = {"102", "103", "104", "106", "107", "108", "110"}
by_inv = collections.defaultdict(list)
for r in M:
    invs = re.findall(r"\b(10[234678]|110)\b", r["invention"])
    for inv in set(invs):
        by_inv[inv].append(r["id"])
print("Message counts by invention in MESSAGE-MAP:")
for k in sorted(targets):
    print(f"  {k}: {len(by_inv[k])}")

new_hits = []
for mid, obj in W.items():
    if mid.startswith("t") and mid.endswith("u") and mid[1:-1].isdigit() and int(mid[1:-1]) >= 9304:
        if re.search(r"rocket|engine|mars|moon|starship|pod|nozzle|landing|cargo", obj["text"], re.I):
            new_hits.append((mid, obj["text"][:140].replace("\n", " ")))
print(f"New messages (+) matching rocket/engine/mars/moon: {len(new_hits)}")
for mid, txt in new_hits:
    print(f"  {mid}: {txt}")

# 3. Extract 61.txt key specs (Bundle 11: nozzle, skirt, drop pods, interlock, screw-jack, landing legs)
L61 = open("/workspace/legal/filings-rigor-review-2026-12-28/work/txt/61.txt", errors="ignore").read().splitlines()
print(f"\n61.txt total lines: {len(L61)}")
for i, l in enumerate(L61, 1):
    s = l.strip()
    if re.match(r"^(PART |SECTION |FIG\.|[0-9]+\.[0-9]+\s+[A-Z])", s) and len(s) < 130:
        print(f"  61:{i}: {s}")

# 4. Extract key numeric specs from 61.txt (payload, mass, diameter, legs, pods, screw-jack, interlock)
print("\n61.txt key terms (interlock, screw, jack, pod, leg, cargo, payload, nozzle, skirt, Mars, Moon):")
for pat in ["push-and-twist|interlock", "screw[- ]?jack|lowering", "drop pod|cylinder pod", "landing leg|arch", "payload|cargo"]:
    hits = [f"{i}: {l.strip()[:120]}" for i, l in enumerate(L61, 1) if re.search(pat, l, re.I)]
    print(f"  [{pat}] ({len(hits)} hits): " + " || ".join(hits[:3]))
