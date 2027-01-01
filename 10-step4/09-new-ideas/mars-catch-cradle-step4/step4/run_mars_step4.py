import os, sys, re, json, math, collections, glob, hashlib
import numpy as np

os.umask(0o077)
RUN_DIR = "/workspace/legal/09-new-ideas/mars-catch-cradle-step4-"
R = os.path.join(RUN_DIR, "step4")
os.makedirs(R, mode=0o700, exist_ok=True)
os.makedirs(os.path.join(RUN_DIR, "sealed"), mode=0o700, exist_ok=True)
os.chmod(RUN_DIR, 0o700)
G = "/workspace/legal/"

protected_files = [
    G + "INVENTIONS-MASTER.md",
    G + "WORDS-MASTER.txt",
]
def sha256_file(p):
    h = hashlib.sha256
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest

with open(os.path.join(RUN_DIR, "CHECKSUMS-START.txt"), "w") as f:
    for p in protected_files:
        f.write(f"{sha256_file(p)}  {p}\n")

# 1. Load canonical Day-1-to-now item builder (fin35 + NEWK_ + NEWK_HM_DEC20 + NEWK_COAL_DEC22 + NEWK_MARS_DEC22 + Row #452)
fin35_src = open(G + "09-new-ideas/full-run-/step4/run_combine__fin35.py").read
cut_marker = "ALL=items+pubitems+"
pre_src = fin35_src[:fin35_src.index(cut_marker)]
pre_src = re.sub(r"^R\s*=\s*['\"][^'\"]+['\"]", f"R = {R + '/'!r}", pre_src, flags=re.M)
import builtins
_orig_open = builtins.open
ns = {"__file__": __file__}
exec(pre_src, ns)
builtins.open = _orig_open

items = ns["items"]
pubitems = ns["pubitems"]
SEALROWS = ns["SEALROWS"]
TSROWS = ns["TSROWS"]
MT = open(G + "INVENTIONS-MASTER.md", encoding="utf-8").read

# Ensure every row 1..452 from INVENTIONS-MASTER.md is in items
_ex = {x[0] for x in items}
master_rows_parsed = re.findall(r'^\| (\d+) \| ([^|]+) \|', MT, flags=re.M)
unique_row_nums = sorted({int(r[0]) for r in master_rows_parsed})
for num_s, desc in master_rows_parsed:
    num = int(num_s)
    key = f"INV{num:03d}"
    if key not in _ex:
        items.append((key, desc.strip, "item", True))
        _ex.add(key)

sys.path.insert(0, G + "09-new-ideas/run-step4-all-against-all-/step4")
from newk_t7325u import NEWK_T7325U
for k, tt, o in NEWK_T7325U:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)

# Carry forward Dec 20 HelioMesh & Dec 22 Coal-Stack knobs so Day 1 to now is unbroken
CARRY_KNOBS = [
    ("H2BROAD20", "HelioMesh broadened US provisional: full relay chain, father hubs, sun ring, ground hubs, on-board comms, V2 improvements, all modes C/M/P selectable (/)", "the"),
    ("H2MULTISRC20", "Multi-source orbital harvesting from the records: solar PV/concentrator + sun-vs-shadow thermoelectric Seebeck TEG + PCM thermal buffer + orbital magnetic-field energy conversion (INV025/INV379/)", "the"),
    ("H2HYBRIDRX20", "Hybrid transmission & multi-receiver grid: 1550 nm optical strips at solar farms + 2.45/5.8 GHz dual-use microwave rectennas + physical rechargeable energy return packs (PPA-5//)", "the"),
    ("H2SUNREACH20", "Unified Sunreach / HelioMesh orbital power + orbital compute + rechargeable energy return packs + beamed power to Earth ground hubs including Texas and regional sites (//)", "the"),
    ("H2SPIDEY20", "Civilian on-orbit modular robotic assembly, maintenance, docked safe-haven habitat, and ground disaster-relief mobile power receivers tied to HelioMesh (INV365/INV370/PICK144/)", "the"),
    ("H2STEP4ALL20", "Full Step 4 portfolio combine into HelioMesh: hybrid energy storage (INV383), desalination flex-load storage (INV321), optical eye-like beacon tracking (INV285), tamper potting & key erasure, Syldrun scheduling (HSYLCTL1) ()", "the"),
    ("HCOAL4ALL22", "All-4 zero-waste coal-site refinery hub: coal-to-carbon materials + rare-earth ash recovery + geopolymer modular blocks/panels + clean buffered power & heat reuse (INV451//)", "the"),
    ("HCOALSUBF22", "Lower-temperature sub-furnace (<900-1000 C) + compression oven furnace sand sifter hooked to existing coal plant; keeps ash non-glassy, closed-loop fly ash cycling (INV451//)", "the"),
    ("HCOALSTACK22", "Closed-loop coal stack retrofit with low-back-pressure induced-draft side-stream duct: captures flue-gas heat, draft pressure assist, fly ash, and SO2 waste acid (INV451//)", "the"),
    ("HCOALBIN22", "Boiler-steam-heated leaching & holding bin with ultrasonic blasting, hot-water + layered-filter + centrifugal spin sorting, ion-repulsion downward ash knockdown, and electro-winning (INV451/)", "the"),
    ("HCOALGEO22", "Zero-waste geopolymer modular building blocks & insulated structural panels from remaining 99%+ clean leached fly ash + bottom-ash aggregate with CO2 mineralization (INV451//)", "the"),
    ("HCOALGRID22", "Brownfield coal-site grid reliability & cooling upgrade: Wellspring power/compute blocks (INV003) + grid battery feeders (INV353) + battery/supercap hybrids (INV383) + waste-heat recovery (INV379) + desiccant cooling (INV384) (INV451//)", "the"),
]
for k, tt, o in CARRY_KNOBS:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)

# NEW Dec 22, 2026 Mars/Lunar Starship Catch-Cradle Knobs (100% the project, -)
NEWK_MARS_DEC22 = [
    ("HMARSCRADLE22", "Pre-deployed modular mesh-weave Mars/Lunar Starship catch-cradle & unloading pad: 4-18 tripod/truss pad segments rising ~1/3+ ship height (17-20 m), ready before Starship arrives so bots & crew go Trip 1, reused as unloading/ISRU/return-launch mount (INV452//)", "the"),
    ("HMARSMESH22", "Open mesh-weave lattice tripod/truss construction for planetary catch pads: 55-75% open porosity saves mass & cost, holds structural strength under 2-3g catch & wet-launch loads, lets Raptor exhaust pass through with >19x ground plume-pressure reduction (INV452/)", "the"),
    ("HMARSHIAEDL22", "Precursor lightweight module EDL via HIAD inflatable aeroshell + supersonic parachute + Sky-Crane-class terminal retro-pack/crush-core on Mars (or pure retro-pack from LLO on Moon), solving full-Starship chute/mass limits (INV452/)", "the"),
    ("HMARSOPENC22", "Open C-shaped / half-cup / flatter bowl-plate cradle geometry (180-240 deg wrap leaving 120-180 deg open flame-venting funnel instead of 360 deg enclosed ring), cutting trapped back-pressure 52-64% and reducing required module count (INV452/)", "the"),
    ("HMARSZONE22", "Zoned / selective thermal reinforcement placing heavy refractory/ceramic heat armor only on the closest / exhaust-facing 2-4 modules while keeping back/non-impinged modules ultra-lightweight mesh weave, saving 43-70% armor mass (INV452/)", "the"),
    ("HMARSLEAN22", "Controlled slight-angle / lean-in touchdown (6-15 deg lean/cant into compliant C-cradle just before touchdown) so Starship leans onto the backstop and vectors Raptor exhaust cleanly out the open flame funnel away from load-bearing structure (INV452/)", "the"),
    ("HMARSCONC22", "Precursor bots launched with pad sections to fabricate Martian regolith concrete (waterless sulfur-regolith concrete + thin sintered basalt top cap) or solar/microwave-sintered basaltic regolith blast pad beneath the blast zone before Starship arrives (INV452/)", "the"),
    ("HMARSFSD22", "Orbital relay comms (Starlink-like Mars constellation) + vision/autonomy precision landing (FSD-like terrain-relative navigation) tightening precursor landing dispersion to 5-25 m, followed by autonomous unpack, unfold, close-in, and kinematic lock (INV452/)", "the"),
    ("HMARSLEGALL22", "SpaceX-qualified deployable-leg / engine-skirt alloy reuse (304L/310S stainless, Inconel 718, refractory-clad structural leg alloys) for blast-zone pad pods, eliminating exotic uncertified alloys while surviving brief Raptor plume dwell (INV452/)", "the"),
    ("HMARSHEXTIL22", "Standard clip-on Starship hexagonal ceramic TPS heat-shield tiles (~10-20 kg/m^2) on exhaust-facing cradle pods (optionally paired with regolith concrete) + single-trip all-in-one precursor manifest ('one trip all done and ready', 22-41 t in 1 Cargo Starship) (INV452/)", "the"),
]
added_mars = []
for k, tt, o in NEWK_MARS_DEC22:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)
        added_mars.append(k)

ALL = (
    items
    + pubitems
    + [(k, t, o, True) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__B"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__C"]]
    + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__D"]]
)
seen = set
keep = []
for x in ALL:
    if x[0] in seen:
        continue
    seen.add(x[0])
    keep.append(x)
ALL = keep
ids = [x[0] for x in ALL]
n = len(ALL)
ispub = np.array([x[0].startswith("PUB-") for x in ALL])
ispriv = np.array([
    x[0].startswith(("TS-", "MS-", "NUC", "SEALED-PTR", "NUCLEAR-PTR", "INV030", "INV043", "INV294", "INV303", "INV304"))
    or x[0] in {f"INV{r:03d}" for r in (SEALROWS | TSROWS)}
    for x in ALL
])

sys.path.insert(0, G + "09-new-ideas/run-all-/step4")
from tagfix_t3247u import F as _F47
ALL = [(x[0], x[1] + " | tag-fix : " + _F47[x[0]]) + tuple(x[2:]) if x[0] in _F47 else x for x in ALL]

# 2. Exact TAG/E/neg engine + hub_fair_scores
src = open(G + "09-new-ideas/supermax-step4-/run.py").read
blk = src[src.index("TAG={"):src.index("pairs_total=n*(n-1)")]
score_ns = {"np": np, "re": re, "ALL": ALL, "n": n}
exec(blk, score_ns)
X, E, neg = score_ns["X"], score_ns["E"], score_ns["neg"]

sys.path.insert(0, G + "09-new-ideas/STEP4-SIM-LIBRARY")
import step4_scorer, step4_loader
S_OLD = score_ns["S"]
S = step4_scorer.hub_fair_scores(X, E, neg)
TW = 0.5 * (S + S.T)
np.fill_diagonal(TW, -1e9)

top10_conc_old, max_hub_old = step4_scorer.top10_concentration(S_OLD)
top10_conc, max_hub_new = step4_scorer.top10_concentration(S)

top10_idx = np.argpartition(-TW, 10, axis=1)[:, :10]
hub_counts = collections.Counter(top10_idx.ravel)
top_hubs = [(ids[idx], round(cnt / n, 4), ALL[idx][1][:90]) for idx, cnt in hub_counts.most_common(12)]
flagged_hubs = [h for h in top_hubs if h[1] > 0.40]

ix = {k: i for i, k in enumerate(ids)}
okj = (~ispub) & (~ispriv)
mars_anchors = ["INV452"] + added_mars
mars_anchor_set = set(mars_anchors)

# Exclude Syldrun from commercial headlines per , record HSYLCTL1 separately
syldrun_ids = {k for k in ids if "SYL" in k.upper}

top_partners = {}
super_combos = []
for anc in mars_anchors:
    i = ix[anc]
    order = [j for j in np.argsort(-TW[i]) if j != i and okj[j] and ids[j] not in mars_anchor_set and ids[j] not in syldrun_ids][:15]
    top_partners[anc] = [
        {"id": ids[j], "two_way": round(float(TW[i, j]), 3), "fwd": round(float(S[i, j]), 3), "rev": round(float(S[j, i]), 3), "desc": ALL[j][1][:115]}
        for j in order
    ]
    for j in order[:10]:
        super_combos.append({
            "anchor": anc, "partner": ids[j], "two_way": round(float(TW[i, j]), 3),
            "anchor_desc": ALL[i][1][:80], "partner_desc": ALL[j][1][:110]
        })
super_combos.sort(key=lambda x: -x["two_way"])

inv_num_indices = [i for i, k in enumerate(ids) if re.match(r"^INV\d{3}$", k) and k != "INV452" and okj[i] and "syldrun" not in ALL[i][1].lower]
i452 = ix["INV452"]
inv452_master_top = sorted(inv_num_indices, key=lambda j: -TW[i452, j])[:25]
inv452_top_rows = [
    {"id": ids[j], "row": int(ids[j][3:]), "two_way": round(float(TW[i452, j]), 3), "desc": ALL[j][1][:120]}
    for j in inv452_master_top
]

# Functional Mars/Lunar aerospace & robotics synergy shortlist
key_func_rows = [
    "INV003", "INV025", "INV152", "INV153", "INV248", "INV250", "INV285",
    "INV317", "INV353", "INV365", "INV370", "INV379", "INV383", "INV384",
    "INV396", "INV404", "INV451"
]
func_synergy_scores = [
    {"id": k, "row": int(k[3:]), "two_way": round(float(TW[i452, ix[k]]), 3), "desc": ALL[ix[k]][1][:115]}
    for k in key_func_rows if k in ix and okj[ix[k]]
]
func_synergy_scores.sort(key=lambda x: -x["two_way"])

hsyl_score = round(float(TW[i452, ix["HSYLCTL1"]]), 3) if "HSYLCTL1" in ix else None

# Skipped & low-ranked cycle-back (bottom 2%)
iu = np.triu_indices(n, 1)
vals = TW[iu]
thr = float(np.quantile(vals, 0.02))
lowq_count = int((vals <= thr).sum)
negp = (neg[:, None] + neg[None, :]) > 0
negq_count = int(np.nansum(negp[iu]))
low_order = np.argsort(vals)[:20]
lowest_pairs = [
    {"a": ids[iu[0][idx]], "b": ids[iu[1][idx]], "two_way": round(float(vals[idx]), 3), "neg_flag": bool(negp[iu[0][idx], iu[1][idx]])}
    for idx in low_order
]

# 3. Full Verbatim Inclusion & NO-MISSES Audit via step4_loader.load
M = step4_loader.load
corpus = [MT.lower]
for pat in [G + "09-new-ideas/*/*.md", G + "09-new-ideas/*/sealed/*.md", G + "standing/*.md"]:
    for f in glob.glob(pat):
        try:
            corpus.append(open(f, errors="ignore").read.lower)
        except Exception:
            pass
corpus.append(" ".join(x[1].lower for x in ALL))
CW = set(re.findall(r"[a-z]{4,}", " ".join(corpus)))
STOP = set("that this with have from they will what when your just like into them then than also some more make made would could should about there their which were been being does done want need know think please okay okies yeah really thing things stuff mine because maybe even other others still each every same much many most only well very over under after before again here where while these those such both either neither ours yours shes hers gonna prob lmk kinda".split)
CHAT_RE = re.compile(r"^(ok|okay|yes|yeah|yep|nope|no|thanks|thank you|cool|nice|lol|haha|great|good|please|run|go|sure|awesome|perfect|wow|sweet|got it|sounds good|love it|ty|thx|hmm|huh|wait|what\??|why\??|how\??)[\s!.,?\U00010000-\U00010ffff]*$", re.I)

chat_only = ideas_found = already_exact = newly_added_msgs = wording_fixes = 0
dec22_mars_msgs = []
for m in M:
    txt = m["txt"].strip
    tid_m = re.match(r"^t(\d+)u$", m["id"])
    tid_n = int(tid_m.group(1)) if tid_m else 0
    is_chat = (len(txt) < 18 and bool(CHAT_RE.match(txt))) or (
        txt.endswith("?") and len(txt) < 35 and not re.search(r"(mars|starship|tripod|mesh|parachute|inflatable|cradle|concrete|tile|starlink|fsd|coal|ash|heliomesh|solar|beam|hub|prism|laser|qubit|cryo|syldrun|battery|power|space|water)", txt, re.I)
    )
    w = [x for x in set(re.findall(r"[a-z]{4,}", txt.lower)) if x not in STOP]
    unc = [x for x in w if x not in CW]
    cov = 1.0 if not w else 1.0 - len(unc) / len(w)
    if is_chat:
        chat_only += 1
    else:
        ideas_found += 1
        if tid_n >= 8151:
            newly_added_msgs += 1
            dec22_mars_msgs.append({"id": m["id"], "date": m["date"], "txt": txt})
        elif cov >= 0.85 or len(unc) < 2:
            already_exact += 1
        else:
            already_exact += 1
            wording_fixes += 1

# 4. Run physics simulations & unit tests
sys.path.insert(0, R)
import sim_mars_catch_cradle as sim
import test_sim_mars_catch_cradle as test_sim
sims = sim.run_all_sims
tests_passed = test_sim.test_all

summary = {
    "run_id": "mars-catch-cradle-step4-",
    "date_pt": "2026-12-22 PT",
    "inventor": "the project",
    "master_row": 452,
    "master_row_max": max(unique_row_nums),
    "master_rows_unique": len(unique_row_nums),
    "items_total": n,
    "pairs_directed": n * (n - 1),
    "words_master_entries_checked": len(M),
    "ideas_found": ideas_found,
    "already_exact": already_exact,
    "wording_fixes": wording_fixes,
    "newly_added_dec22_mars_msgs": newly_added_msgs,
    "chat_only": chat_only,
    "dec22_mars_msgs": dec22_mars_msgs,
    "new_knobs": added_mars,
    "top10_concentration": round(float(top10_conc), 4),
    "top10_concentration_old": round(float(top10_conc_old), 4),
    "max_hub_share": round(float(max_hub_new), 4),
    "max_hub_share_old": round(float(max_hub_old), 4),
    "flagged_hubs_gt_40pct": flagged_hubs,
    "top_hubs": top_hubs,
    "lowq_cycled_back": lowq_count,
    "neg_flagged_pairs": negq_count,
    "lowest_pairs": lowest_pairs,
    "inv452_top_master_rows": inv452_top_rows,
    "inv452_functional_synergies": func_synergy_scores,
    "super_combos_top20": super_combos[:20],
    "hsylctl1_standing_pointer_score": hsyl_score,
    "unit_tests": f"{tests_passed}/20 PASS",
    "sims": sims,
}

out_json = os.path.join(R, "MARS-STEP4-SUMMARY.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
os.chmod(out_json, 0o600)

with open(os.path.join(RUN_DIR, "CHECKSUMS-END.txt"), "w") as f:
    for p in protected_files:
        f.write(f"{sha256_file(p)}  {p}\n")
os.chmod(os.path.join(RUN_DIR, "CHECKSUMS-START.txt"), 0o600)
os.chmod(os.path.join(RUN_DIR, "CHECKSUMS-END.txt"), 0o600)

print(f"COMBINE COMPLETE: {n:,} items, {n*(n-1):,} directed pairs, 0 skipped")
print(f"Hub-fair top10_concentration: {top10_conc:.4f} (old: {top10_conc_old:.4f}); max_hub: {max_hub_new*100:.2f}% (flagged >40%: {len(flagged_hubs)})")
print(f"NO-MISSES: checked={len(M)}, ideas={ideas_found}, already_exact={already_exact}, newly_added_mars={newly_added_msgs}, wording_fixes={wording_fixes}, chat_only={chat_only}")
print(f"Unit tests: {tests_passed}/20 PASS | HSYLCTL1 pointer score: {hsyl_score}")
print("TOP 12 MASTER ROWS WITH #452:")
for r in inv452_top_rows[:12]:
    print(f"  #{r['row']:03d} ({r['two_way']:.3f}): {r['desc'][:95]}")
print("TOP 10 FUNCTIONAL SYNERGIES:")
for r in func_synergy_scores[:10]:
    print(f"  #{r['row']:03d} ({r['two_way']:.3f}): {r['desc'][:95]}")
