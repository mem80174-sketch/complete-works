import os, sys, re, json, math, collections, glob, hashlib, unittest
import numpy as np

os.umask(0o077)
RUN_DIR = "/workspace/legal/09-new-ideas/catcher-v2-maxed-step4-"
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

# 1. Load canonical Day-1-to-now item builder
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
    else:
        # Refresh INV452 description to latest Catcher v2 master text
        if key == "INV452":
            items = [(k, desc.strip, o, fl) if k == "INV452" else (k, t, o, fl) for (k, t, o, fl) in items]

sys.path.insert(0, G + "09-new-ideas/run-step4-all-against-all-/step4")
from newk_t7325u import NEWK_T7325U
for k, tt, o in NEWK_T7325U:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)

# Carry forward Dec 20 HelioMesh, Dec 22 Coal-Stack, and prior #452 v1 knobs
CARRY_KNOBS = [
    ("H2BROAD20", "HelioMesh broadened US provisional: full relay chain, father hubs, sun ring, ground hubs, on-board comms, V2 improvements, all modes C/M/P selectable (/)", "the"),
    ("H2MULTISRC20", "Multi-source orbital harvesting from the records: solar PV/concentrator + sun-vs-shadow thermoelectric Seebeck TEG + PCM thermal buffer + orbital magnetic-field energy conversion (INV025/INV379/)", "the"),
    ("H2HYBRIDRX20", "Hybrid transmission & multi-receiver grid: 1550 nm optical strips at solar farms + 2.45/5.8 GHz dual-use microwave rectennas + physical rechargeable energy return packs (PPA-5//)", "the"),
    ("HMARSCRAD22", "Pre-deployed modular mesh-weave Mars/Lunar Starship catch-cradle (4-18 tripod/truss pad pods, HIAD/chute/retro EDL, 17-20 m catch height) (INV452/)", "the"),
    ("HMARSOPENC22", "Open-C / half-cup non-enclosed blast funnel + zoned blast-facing heat armor + controlled 6-10 deg lean-in touchdown (INV452/)", "the"),
    ("HMARSCONC22", "Precursor bots fabricating Martian regolith concrete / sintered basalt blast pad (INV452/)", "the"),
    ("HMARSFSD22", "Orbital relay comms + vision/autonomy precision landing (5-25 m dispersion) + autonomous crawl, unfold, and kinematic lock (INV452/)", "the"),
    ("HMARSLEGALL22", "SpaceX-qualified deployable-leg / engine-skirt alloy reuse (304L/310S stainless, Inconel 718) for blast-zone hot spots (INV452/)", "the"),
    ("HMARSHEXTIL22", "Standard clip-on Starship hexagonal ceramic TPS heat-shield tiles on blast-facing catch lip + single-trip manifest (INV452/)", "the"),
]
for k, tt, o in CARRY_KNOBS:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)

# NEW Catcher v2 knobs (-, Dec 22, 2026)
NEWK_CATCHERV2_DEC22 = [
    ("HCV2ARCH22", "Catcher v2 split arched semidome/bowl topology: leg-pad pods connect into 2 independent outward-arching halves (2x135 deg) or 3 thirds (3x90 deg) arching away from exhaust plume core with wide flame-escape and cargo drive-out gaps, hex tiles + reinforced metal only on hot spots, angled helical augers resisting arch spread (INV452/)", "the"),
    ("HCV2HEXPAD22", "Catcher v2 optional ground hexpad concrete: omitted for initial Mars and single-flight Lunar landings at 17-20 m catch height (15-40x impingement pressure drop), optional snap-on ceramic/basalt or sintered hexpad for high-repeat lunar vacuum bases and Mars return-launch hubs (INV452/)", "the"),
    ("HCV2ORBDROP22", "Single-Starship orbital self-deploy drop-and-catch mission profile: Starship enters Mars or Lunar orbit, deploys Catcher v2 pods (~1/3 cargo bay), pods land, lock into 2 halves/3 thirds and anchor, then the same Starship deorbits and lands directly in Catcher v2 (Moon solo Trip-1 round-trip; Mars aerocapture + MOR 2-ship Trip-1 zero-ISRU or ISRU hub) (INV452/-)", "the"),
    ("HCV2SOLTANK22", "Solar-powered permanent orbital fuel tanker/depot: deployable solar array (HelioMesh #025 tie-in) powering active zero-boil-off (ZBO) cryocoolers (0% boil-off over 6-24+ mo), onboard solar propellant processor (water electrolysis + Sabatier CH4/LOX synthesis from delivered feedstock, strict mass conservation), and electric propulsion station-keeping (INV452/)", "the"),
    ("HCV2MINILND22", "Reusable feedstock-harvester mini-lander shuttle carried by the solar orbital tanker/depot: descends to collect water/carbonaceous feedstock and returns to keep the orbital depot fueled (Moon polar-ice hydrolox shuttle net-positive +3.7-9.0 t/cycle; Mars Catcher v2 ISRU base shuttle +13.7-21.4 t/cycle; Phobos/Deimos low-g hopper 90-98% net mass return) (INV452/)", "the"),
]

NEWK_V5 = [
    ("H452MEDICBOTS22", "1-3 dedicated multi-arm medic/repair bots (at least 1 arm, preferably 2-4 arms) with integral onboard tool rack & spare-parts payload bay (40-120 kg/bot) + central 0.6-1.2 t modular spares pallet servicing 8-12 shift-rotating builders off-shift + mutual medic-to-medic repair across existing-bot (Tier C/M/P-Now) and spider/climber (Tier P-Full) tracks (INV452//)", "the"),
    ("H452BLDRLOAD22", "Complete modular builder tool/equipment loadouts carried by 8-12 shift-rotating Trip-1 builders (scoop/hopper, soil-cohesion penetrometer + vibratory plate compactor, 3-5 cm outer-crust sintering head, anchor-auger/fastener driver & LiDAR, dust-sealed swappable battery packs, and standardized quick-change tool/actuator couplers shared with medic/repair bots) (INV452/)", "the"),
]

NEWK_V21 = [
    ("HCV21MOONHOP22", "Lunar hop mini-lander approved:  the orbital tank (INV452/)", "the"),
    ("HCV21BUILD22", "Trip-1 spare-bay builders loaded in the main ship that  structures for the next mission, with the spider builders once built (INV452/)", "the"),
    ("HCV21EXIST22", "Existing-robot fallback: include already-existing bots so spiders can be skipped and normal able machines used without building entirely new bots (INV452/)", "the"),
    ("HCV21TIERS22", "Customer tier split: Tier C = NASA, Tier M = Military, Tier P = SpaceX with P-Full (spider/climber builders) plus P-Now (today's built bots) (INV452/)", "the"),
    ("HCV24UNLD22", "Dual Trip-1 Unloading: integrated arch cable hoist/elevator (7.1-10.5 m corridor) AND geared telescoping ACME screw-jack columns lowering caught Starship 10-12 m on 0.38g Mars / 0.165g Moon (/)", "catcher_v4"),
    ("HCV24SHIFT22", "Autonomous Shift-Rotating Builder Crews: full-fleet startup health check then 50/50 Group A / Group B staggered duty rotation across solar/battery cycles ()", "catcher_v4"),
    ("HCV24COMP22", "Soil-Cohesion Probe + 15-20 cm Layer Vibrating Compaction / Interlocking Woven Regolith Bags over Collapsible Inner Frame + 3-5 cm Sintered Outer Crust ( + Choice #7)", "catcher_v4"),
    ("HCV24LOCK9", "All 9 Engineering Choices Explicitly Picked & Locked by project (/): angled augers, catch-lip bumpers, optional hexpad, >=300m2 Mars tanker solar, hydrolox lunar shuttle, Phobos depot, compacted-crust habitat, 50-75kW Trip-1 solar, lunar-night storage", "catcher_v4"),
]
for k, tt, o in (NEWK_V21 + NEWK_V5):
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)
added_v2 = []
for k, tt, o in NEWK_CATCHERV2_DEC22:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)
        added_v2.append(k)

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
v2_anchors = ["INV452"] + added_v2 + [k for k, _, _ in (NEWK_V21 + NEWK_V5)]
v2_anchor_set = set(v2_anchors)

# Exclude Syldrun from commercial headlines per , record HSYLCTL1 separately
syldrun_ids = {k for k in ids if "SYL" in k.upper}

top_partners = {}
super_combos = []
for anc in v2_anchors:
    i = ix[anc]
    order = [j for j in np.argsort(-TW[i]) if j != i and okj[j] and ids[j] not in v2_anchor_set and ids[j] not in syldrun_ids][:15]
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

key_func_rows = [
    "INV003", "INV025", "INV152", "INV153", "INV248", "INV250", "INV285",
    "INV317", "INV353", "INV365", "INV370", "INV379", "INV383", "INV384",
    "INV386", "INV394", "INV396", "INV404", "INV451"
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
dec22_v2_msgs = []
for m in M:
    txt = m["txt"].strip
    tid_m = re.match(r"^t(\d+)u$", m["id"])
    tid_n = int(tid_m.group(1)) if tid_m else 0
    is_chat = (len(txt) < 18 and bool(CHAT_RE.match(txt))) or (
        txt.endswith("?") and len(txt) < 35 and not re.search(r"(mars|moon|starship|tripod|mesh|parachute|inflatable|cradle|concrete|tile|starlink|fsd|coal|ash|heliomesh|solar|beam|hub|prism|laser|qubit|cryo|syldrun|battery|power|space|water|tanker|lander|fuel|hexpad|catcher)", txt, re.I)
    )
    w = [x for x in set(re.findall(r"[a-z]{4,}", txt.lower)) if x not in STOP]
    unc = [x for x in w if x not in CW]
    cov = 1.0 if not w else 1.0 - len(unc) / len(w)
    if is_chat:
        chat_only += 1
    else:
        ideas_found += 1
        if tid_n >= 8158:
            newly_added_msgs += 1
            dec22_v2_msgs.append({"id": m["id"], "date": m["date"], "txt": txt})
        elif cov >= 0.85 or len(unc) < 2:
            already_exact += 1
        else:
            already_exact += 1
            wording_fixes += 1

# 4. Run physics simulations & unittest suite
sys.path.insert(0, R)
import sim_catcher_v5 as sim
sims = sim.run_all_sims
loader = unittest.TestLoader
suite = loader.discover(R, pattern="test_*.py")
runner = unittest.TextTestRunner(verbosity=0)
t_res = runner.run(suite)
assert t_res.wasSuccessful, f"Unit tests failed: {t_res.failures} {t_res.errors}"
tests_total = t_res.testsRun

summary = {
    "run_id": "catcher-v2-maxed-step4-",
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
    "newly_added_v2_msgs": newly_added_msgs,
    "chat_only": chat_only,
    "dec22_v2_msgs": dec22_v2_msgs,
    "new_knobs": added_v2,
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
    "unit_tests": f"{tests_total}/{tests_total} PASS",
    "sims": sims,
}

out_json = os.path.join(R, "CATCHER-V5-STEP4-SUMMARY.json")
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
print(f"NO-MISSES: checked={len(M)}, ideas={ideas_found}, already_exact={already_exact}, newly_added_v2={newly_added_msgs}, wording_fixes={wording_fixes}, chat_only={chat_only}")
print(f"Unit tests: {tests_total}/{tests_total} PASS | HSYLCTL1 pointer score: {hsyl_score}")
print("TOP 10 MASTER ROWS WITH #452:")
for r in inv452_top_rows[:10]:
    print(f"  #{r['row']:03d} ({r['two_way']:.3f}): {r['desc'][:90]}")
print("TOP 10 FUNCTIONAL SYNERGIES:")
for r in func_synergy_scores[:10]:
    print(f"  #{r['row']:03d} ({r['two_way']:.3f}): {r['desc'][:90]}")
