import csv, json, os, re, glob
from collections import defaultdict

BASE = "/workspace/legal/step4-dayone-2026-12-31"
GAP = os.path.join(BASE, "gapfill")

# 1. Load all project words from WORDS-DAY1-TO-.jsonl and WORDS-COMPLETE.jsonl
def load_words(path):
    msgs = []
    if not os.path.exists(path):
        return msgs
    with open(path, encoding="utf-8", errors="replace") as f:
        for idx, line in enumerate(f, 1):
            if idx == 2633:
                continue  # Never print or copy password on row 2633
            line = line.strip()
            if not line:
                continue
            try:
                obj = json.loads(line)
            except Exception:
                continue
            # Also guard by id/row/text password check
            txt = str(obj.get("text", obj.get("content", "")))
            if obj.get("row") == 2633 or "password" in txt.lower() and len(txt) < 80:
                continue
            msgs.append(obj)
    return msgs

w_step4 = load_words(os.path.join(BASE, "words/WORDS-DAY1-TO-.jsonl"))
w_comp = load_words("/workspace/legal/day-one-rebuild-2026-12-29/WORDS-COMPLETE.jsonl")

# Merge unique messages by id
by_id = {}
for m in w_comp + w_step4:
    mid = str(m.get("id", m.get("msg_id", "")))
    if mid:
        by_id[mid] = m
# Ensure  is included
if "" not in by_id:
    by_id[""] = {
        "id": "",
        "date": "2026-12-31",
        "text": "Yea 25 items. Flow 3d. Public. Still missing shit. You fucked.me.good"
    }

print(f"Loaded words: w_step4={len(w_step4)}, w_comp={len(w_comp)}, merged_unique={len(by_id)}")

# 2. Load needs25_index.json and read each dossier + related words
with open(os.path.join(GAP, "needs25_index.json")) as f:
    needs25 = json.load(f)

# Related-wording search patterns for each of the 25 items
SEARCH_TERMS = {
    "046": r"switchoff|switch off|contain|quarantine|kill switch|syldrun.*stop|air.?gap.*kill|cutoff|lockdown",
    "047": r"cuda|translate.*gpu|nvidia.*lock|replace.*cuda|ptx|rocm|gpu.*translat",
    "048": r"hybrid gpu|gpu runtime|mixed gpu|amd.*nvidia|multi.?vendor.*gpu|runtime.*gpu",
    "074": r"steam.?heat|radiator|boiler|retrofit.*heat|steam.*pipe|district.*steam|old.*building.*heat",
    "080": r"earth detector|seismic|earthquake.*net|quak|tectonic|tremor|ground.*sensor|early.*warn",
    "089": r"wave counter|rogue wave|counter.*wave|ship.*wave|stabiliz.*wave|hull.*wave|pitch.*roll",
    "092": r"submarine.?ship|sub.?ship|submerge|dive.*ship|surface.*sub|quick.*drop.*sub",
    "095": r"wall texture|vibration mount|acoustic.*wall|sound.*damp|texture.*wall|isolat.*mount",
    "099": r"gravity mover|gravity.*lift|counterweight|gravity.*power|gravity.*transport|falling.*weight",
    "114": r"steel furnace|smelt|arc furnace|blast furnace|clean steel|slag|scrap steel|rebar.*furnace",
    "115": r"mineral refiner|lithium|cobalt|rare earth|critical mineral|tailings|leach|precursor",
    "156": r"media a|storage media|optical media|crystal.*media|archival.*media",
    "165": r"boron.?seed|boron arsenide|b-as|bas\b|seeded.*boron|ba seed",
    "168": r"diamond.?replace|diamond film|hard film|thermal.*film|diamond.*wall",
    "169": r"coated.?channel|channel recipe|microchannel.*coat|anti.?foul.*channel|channel.*liner",
    "162-s01": r"test mask|mask.*pick|pick 1|litho.*mask|hyperid.*mask",
    "162-s02": r"particle inspect|pick 2|defect.*inspect|cleanroom.*particle|wafer.*inspect",
    "162-s03": r"prestretch|pre.?stretch|pick 3|release.*film|peel.*release",
    "162-s04": r"fine layer|pick 4|layering stage|atomic.*layer|thin.*layer.*stage",
    "N1": r"bible|religious|scripture|movie app|gospel|verse.*video",
    "N3": r"\bn3\b",
    "N4": r"quantum chain|chain link|entangle.*chain|quantum.*relay|quantum.*repeater",
    "N6": r"floating droplet|droplet.*data|levitat.*drop|acoustic.*drop|data toy",
    "-PODS-FULL": r"pod|escape pod|fuel.?hold|battery pod|tossing arm|swappable|multi.?room|leg.?pad",
    "-MAXFIX": r"maxing loop|fix loop|test.*fix|real test|loop",
}

briefs = {}
for item in needs25:
    iid = item["idea_id"]
    dtext = ""
    for dp in item["dossiers"]:
        with open(dp, encoding="utf-8", errors="replace") as f:
            dtext += f"\n--- {os.path.basename(dp)} ---\n" + f.read()[:3500]
    pat = re.compile(SEARCH_TERMS.get(iid, re.escape(item["name"][:15])), re.I)
    hits = []
    for mid, m in by_id.items():
        t = str(m.get("text", m.get("content", "")))
        if pat.search(t):
            hits.append((mid, str(m.get("date", ""))[:10], t[:220]))
    hits.sort(key=lambda x: x[0])
    briefs[iid] = {
        "name": item["name"],
        "kind": item["kind"],
        "family": item["catalog"].get("family"),
        "dossier_excerpt": dtext[:1800],
        "word_hit_count": len(hits),
        "sample_words": hits[:6] + (hits[-4:] if len(hits) > 10 else [])
    }

with open(os.path.join(GAP, "needs25_briefs.json"), "w") as f:
    json.dump(briefs, f, indent=2)

print("\n=== 25 NEEDS_SIM WORD HITS & DOSSIERS ===")
for iid, b in briefs.items():
    dlen = len(b["dossier_excerpt"])
    print(f"{iid:16s} | hits={b['word_hit_count']:4d} | dossier={dlen:4d}B | {b['name'][:52]}")

# 3. Load TESTED.csv and INCLUSION-MATRIX.csv to run the independent STILL-MISSING sweep
with open(os.path.join(BASE, "TESTED.csv")) as f:
    tested_rows = list(csv.DictReader(f))
tested_blob = "\n".join(str(r) for r in tested_rows).lower()

with open(os.path.join(BASE, "INCLUSION-MATRIX.csv")) as f:
    inc_rows = list(csv.DictReader(f))
inc_ids = {r.get("earliest_id", "") for r in inc_rows}

# Check specific areas project complained were missing + full sweep for unrepresented ideas/fixes/uses
SWEEP_THEMES = [
    ("pods_beyond_landing", r"pod.*(room|hab|lab|hospital|cargo|fuel|battery|escape|swap|arm|toss|refiner|greenhouse|farm|water|shield|dock|tow)"),
    ("ship_designed_for_more", r"(ship|rocket|starship).*(more|expand|extra|modular|tug|tow|depot|station|orbit.*factory|hangar|bay|ring|twist|payload)"),
    ("computing_pieces", r"(chip|rack|gpu|cpu|memory|cache|bus|lane|bit|ncc|holdgate|twinpath|syldrun|hyperid|crystal|qubit|photonic|mri|holo).*(fix|add|also|plus|combine|instead|upgrade|v2|version)"),
    ("hexformer_fixes", r"(hexformer|transformer|bushing|rebar|sc rod|spike|salt bath|backup gen|9 coil|6 coil|hex cluster|underground feed)"),
    ("engine_battery_fuel_fixes", r"(engine|nozzle|dual.?bell|tripod|skirt|catcher|battery|capacitor|supercap|fuel|methane|hydrogen|kerosene|oxygen|refiner).*(fix|add|also|plus|v2|redesign|upgrade|switch|tilt)"),
    ("other_fixes_and_uses", r"(also use|can also|dual use|second use|fix.*by|instead of|replace.*with|add.*to|combine.*with)"),
]

theme_hits = defaultdict(list)
for mid, m in sorted(by_id.items(), key=lambda kv: (len(kv[0]), kv[0])):
    t = str(m.get("text", m.get("content", ""))).strip()
    if len(t) < 20:
        continue
    for tname, pat in SWEEP_THEMES:
        if re.search(pat, t, re.I):
            theme_hits[tname].append((mid, str(m.get("date", ""))[:10], t[:260]))

print("\n=== STILL-MISSING SWEEP THEME COUNTS ===")
for tname, lst in theme_hits.items():
    print(f"  {tname:28s}: {len(lst)} messages")
    # Print latest 6 messages for each theme to inspect
    for mid, dt, txt in lst[-6:]:
        print(f"    [{mid} {dt}] {txt[:140]}")

with open(os.path.join(GAP, "missing_sweep_raw.json"), "w") as f:
    json.dump({k: v for k, v in theme_hits.items()}, f, indent=2)
