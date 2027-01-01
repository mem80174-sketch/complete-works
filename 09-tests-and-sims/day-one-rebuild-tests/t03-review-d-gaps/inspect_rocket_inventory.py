"""Job B Stage 1: Exhaustive Rocket, Engine, Ship, Pod, Catcher, Lander, Mission, Fuel, Battery, Hull, Heat-Shield, Comms/Guidance & Robot-on-Ship Gap Audit."""
import csv, glob, hashlib, json, os, re

base = "/workspace/legal/day-one-rebuild-2026-12-29"
work = f"{base}/tests/t03-review-d-gaps"
os.makedirs(f"{work}/raw", exist_ok=True)
os.makedirs(f"{work}/private", exist_ok=True)

reg = list(csv.DictReader(open(f"{base}/REGISTER.csv")))
# Print all rows matching space/rocket/ship/pod/catcher/hull/shield/fuel/battery/comms/robot/laser/solar/orbital/mars/moon/spider
kw = [
    "rocket", "engine", "nozzle", "skirt", "pod", "catcher", "lander", "mars", "moon", "orbit",
    "starhitch", "lifehaven", "pykrete", "hull", "wellspring", "sunreach", "swiftforge", "heliomesh",
    "sun ring", "fuel", "propellant", "battery", "capacitor", "heat", "shield", "thermal", "tile",
    "starlink", "comms", "guidance", "robot", "spider", "space", "craft", "ship", "tanker",
    "sabatier", "isru", "retrieve", "launch", "slingshot", "balloon", "dirigible", "buoyancy",
    "reentry", "ceramic", "sandwich", "interlock", "latch", "cargo", "drone", "wing", "vt"
]

# Read prior rocket tests (t03-review-a, t03-review-b, t03-review-c-pods)
prior_names = ["t03-review-a", "t03-review-b", "t03-review-c-pods"]
prior_text = {}
for pn in prior_names:
    blob = ""
    for fn in ["RESULT.md", "TESTED.csv", "SUMMARY.csv"]:
        fp = f"{base}/tests/{pn}/{fn}"
        if os.path.exists(fp):
            blob += "\n" + open(fp).read().lower()
    prior_text[pn] = blob

# Message counts from MESSAGE-MAP.csv
msg_by_num = {}
with open(f"{base}/MESSAGE-MAP.csv") as f:
    for r in csv.DictReader(f):
        if r.get("row") == "2633" or r["id"] == "": continue
        inv = r.get("invention", ""); mid = r["id"]
        for m in re.finditer(r"(?:^|;\s*)(\d{1,3}|N\d+)\s+", inv):
            code = m.group(1).zfill(3) if m.group(1).isdigit() else m.group(1)
            msg_by_num.setdefault(code, []).append(mid)

hits = []
for row in reg:
    num_raw = row["n"].strip()
    num = num_raw.zfill(3) if num_raw.isdigit() else num_raw
    name = row["name"].strip()
    fam = row["family"].strip()
    blob = (num + " " + name + " " + fam + " " + row.get("filings", "")).lower()
    if (num.isdigit() and 100 <= int(num) <= 116) or any(k in blob for k in kw):
        mids = msg_by_num.get(num, [])
        in_a = (num == "102")
        in_b = (num in {"102", "103", "104", "106", "107", "108", "110"})
        in_c = (num in {"106", "107", "108", "110"})
        hits.append({
            "code": num, "name": name, "family": fam, "filings": row.get("filings", ""),
            "msg_count": len(mids), "latest_msg": mids[-1] if mids else "",
            "t03_a": "yes" if in_a else "no", "t03_b": "yes" if in_b else "no", "t03_c": "yes" if in_c else "no",
        })

print(f"Matched {len(hits)} candidate space/rocket/ship/fuel/battery/robot/hull items:")
for h in hits:
    print(f"  {h['code']:4s} | a={h['t03_a']:3s} b={h['t03_b']:3s} c={h['t03_c']:3s} | fam={h['family']:20s} | msgs={h['msg_count']:3d} | {h['name']}")
