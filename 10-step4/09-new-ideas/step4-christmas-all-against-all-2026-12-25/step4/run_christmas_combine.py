#!/usr/bin/env python3
"""Step 4 full two-way all-against-all combine for the project
Christmas Day All-Against-All Combine (Dec 25, 2026, -).
Reuses the canonical item builder, TAG/E/neg engine, step4_scorer.hub_fair_scores,
and shared words loader step4_loader.load. Private.
Syldrun kept out of commercial headlines (); HSYLCTL1 stored in sealed/ pointer only."""
import os, sys, re, json, collections
os.umask(0o077)
import numpy as np

RUN = "/workspace/legal/09-new-ideas/step4-christmas-all-against-all-2026-12-25"
R = os.path.join(RUN, "step4")
G = "/workspace/legal/"

fin35_src = open(G + "09-new-ideas/full-run-/step4/run_combine__fin35.py").read
pre_src = fin35_src[:fin35_src.index("ALL=items+pubitems+")]
pre_src = re.sub(r"^R\s*=\s*['\"][^'\"]+['\"]", f"R = {R + '/'!r}", pre_src, flags=re.M)
import builtins
_o = builtins.open
ns = {"__file__": __file__}
exec(pre_src, ns)
builtins.open = _o
items, pubitems = ns["items"], ns["pubitems"]
SEALROWS, TSROWS = ns["SEALROWS"], ns["TSROWS"]

MT = open(G + "INVENTIONS-MASTER.md", encoding="utf-8").read
_ex = {x[0] for x in items}
master_rows = re.findall(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|", MT, flags=re.M)
row_nums = sorted({int(r[0]) for r in master_rows})
for num_s, desc in master_rows:
    key = f"INV{int(num_s):03d}"
    if key not in _ex:
        items.append((key, desc.strip, "item", True)); _ex.add(key)

sys.path.insert(0, G + "09-new-ideas/run-step4-all-against-all-/step4")
from newk_t7325u import NEWK_T7325U
for k, tt, o in NEWK_T7325U:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k)

CARRY = [
    ("H2BROAD20", "HelioMesh broadened US provisional: full relay chain, father hubs, sun ring, ground hubs, on-board comms, V2 improvements, all modes C/M/P selectable (/)", "the"),
    ("HMARSCRAD22", "Pre-deployed modular mesh-weave Mars/Lunar Starship catch-cradle (INV452/)", "the"),
    ("HCV2ARCH22", "Catcher v2 split arched semidome/bowl topology (INV452/)", "the"),
    ("H451COAL22", "Closed-loop coal-stack and sub-furnace refinery retrofit (INV451, filed 64/227,083)", "the"),
    ("H453STEEL23", "Tiered graphite-free steel recovery furnace and steel-plant stack/slag/dust refinery (INV453, filed 64/228,045)", "the"),
]
for k, tt, o in CARRY:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k)

# ALL Dec 24-25 anchors for Christmas Day All-Against-All Combine (100% the project)
NEWK = [
    ("HHEXLOCK25", "Filleted 6-sided hex-lock polygon drive hub and clockwork planetary gears replacing round spline teeth for high EV wheel torque and quick tire swaps ()", "the"),
    ("HDBLDONUT25", "Inboard double-donut coaxial can per-wheel drive pods with shortened diagonal half-shaft axle angled up/inboard to universal enclosed quick-connect wheel mount for 4-wheel torque vectoring, handling, lower unsprung mass and regen ()", "the"),
    ("HW2MTIRE24", "New U.S. EV tire materials: precipitated silica tread, bentonite and kaolin nanoclay air-tight inner liner, sulfur vulcanizing agent, corn starch bio-filler, leftover coal ash sidewall filler and soda ash silica precursor (-, , )", "the"),
    ("HLIMEMOL25", "Limestone + molasses/sugar + silica aerogel carbon-reinforced insulating plaster and fireproof thermal barrier concrete cutting aerogel volume cost and helping heat (, )", "the"),
    ("HW2MREF24", "Ethanol-plant captured CO2 + ethanol + sulfuric acid + lye + salt + silica + limestone + gypsum closed-loop mineral refinery co-located with curtailed solar/wind, BMED sodium sulfate acid/lye regen, live 2026 FeSO4/CaCO3/ethylene valuation (-, -)", "the"),
    ("HW2MBATT24", "Supercharged batteries: U.S. closed-loop waste-to-battery-precursor refinery making silicon-carbon SiOx anodes from silica and ethanol, LFP iron sulfate precursor, sodium-ion soda ash, and silica aerogel cell fire armor (-, )", "the"),
    ("HW2MCONC24", "Industrial waste cleanup + metals extraction + carbonated concrete from coal ash, steel slag and tailings with acid, lye, ethanol CO2, limestone and gypsum (45Q) plus upgraded bio-ethylene/SAF (, )", "the"),
    ("HW2MHUB24", "Quick-click drive shaft, axle, hub and modular wheel-well assembly so tire/wheel clicks into place for rapid factory production and fleet swaps ()", "the"),
    ("HCCPADFUN24", "Pure-DC Megapack Y-bus depot dock and shared depot pad-side ferrite flux-concentrator funnel/collar + aluminum shield + stage-collapsed wireless conversion direct-matched to 326V EV pack with zero car BOM (-)", "the"),
    ("HCCWHEEL24", "Cybercab Option C aero: cupped teardrop quick-release wheel-well fairing doors, lower tire flaps, zero-scrap stamped underbody strakes, wheel-arch base-bleed gills and converging jet-flap rear collar (-, -)", "the"),
    ("HCCTRUNK24", "Cybercab raised/angled rear trunk floor toward hatch angle freeing under-trunk volume behind rear axle for 7-12 deg underbody rear diffuser, internal cooling bay venting into diffuser and protected parked-only charging bay (-)", "the"),
    ("HCCPENTHS24", "Front-edge HV junction and 326V->48V DC/DC penthouse beside front motor/inverter, FSD computer and 48V bay cutting thick copper harness mass and I2R losses (-)", "the"),
    ("HXMALL25", "Christmas Day all-against-all mobility, refinery, battery, EV tire, Hex-Lock double-donut per-wheel drive and Cybercab aero/depot combine (, -)", "the"),
]
for k, tt, o in NEWK:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k)

ALL = (items + pubitems
       + [(k, t, o, True) for k, t, o in ns["PUB_"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB_"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__B"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__C"]]
       + [("PUB-" + k, t, o, True) for k, t, o in ns["PUB__D"]])
seen, keep = set, []
for x in ALL:
    if x[0] in seen: continue
    seen.add(x[0]); keep.append(x)
ALL = keep
ids = [x[0] for x in ALL]
n = len(ALL)
ispub = np.array([x[0].startswith("PUB-") for x in ALL])
ispriv = np.array([x[0].startswith(("TS-", "MS-", "NUC", "SEALED-PTR", "NUCLEAR-PTR", "INV030", "INV043", "INV294", "INV303", "INV304"))
                   or x[0] in {f"INV{r:03d}" for r in (SEALROWS | TSROWS)} for x in ALL])

sys.path.insert(0, G + "09-new-ideas/run-all-/step4")
from tagfix_t3247u import F as _F47
ALL = [(x[0], x[1] + " | tag-fix : " + _F47[x[0]]) + tuple(x[2:]) if x[0] in _F47 else x for x in ALL]

src = open(G + "09-new-ideas/supermax-step4-/run.py").read
blk = src[src.index("TAG={"):src.index("pairs_total=n*(n-1)")]
sns = {"np": np, "re": re, "ALL": ALL, "n": n}
exec(blk, sns)
X, E, neg = sns["X"], sns["E"], sns["neg"]

sys.path.insert(0, G + "09-new-ideas/STEP4-SIM-LIBRARY")
import step4_scorer, step4_loader
S_OLD = sns["S"]
S = step4_scorer.hub_fair_scores(X, E, neg)
TW = 0.5 * (S + S.T); np.fill_diagonal(TW, -1e9)
conc_old, hub_old = step4_scorer.top10_concentration(S_OLD)
conc, hub = step4_scorer.top10_concentration(S)
top10_idx = np.argpartition(-TW, 10, axis=1)[:, :10]
hc = collections.Counter(top10_idx.ravel)
top_hubs = [(ids[i], round(c / n, 4)) for i, c in hc.most_common(10)]

ix = {k: i for i, k in enumerate(ids)}
syl = {k for k in ids if "SYL" in k.upper or "syldrun" in ALL[ids.index(k)][1].lower}
okj = (~ispub) & (~ispriv)
anchors = [k for k, _, _ in NEWK]
anchor_set = set(anchors)
partners, inv_partners = {}, {}
inv_idx = [j for j, k in enumerate(ids) if re.match(r"^INV\d{3}$", k) and okj[j] and k not in syl]
for a in anchors:
    i = ix[a]
    order = [j for j in np.argsort(-TW[i]) if j != i and okj[j] and ids[j] not in anchor_set and ids[j] not in syl][:20]
    partners[a] = [dict(id=ids[j], two_way=round(float(TW[i, j]), 3), desc=ALL[j][1][:200]) for j in order]
    order2 = sorted(inv_idx, key=lambda j: -TW[i, j])[:25]
    inv_partners[a] = [dict(id=ids[j], two_way=round(float(TW[i, j]), 3), desc=ALL[j][1][:200]) for j in order2]

internal = {f"{a}|{b}": round(float(TW[ix[a], ix[b]]), 3) for p_, a in enumerate(anchors) for b in anchors[p_ + 1:]}
FILED = ["INV451", "INV453", "INV269", "INV272", "INV003", "INV305", "INV319", "INV340", "INV352", "INV353",
         "INV383", "INV393", "INV396", "INV422", "INV423", "INV106", "INV119", "INV406", "INV407", "INV317",
         "H451COAL22", "H453STEEL23"]
filed_scores = {f: {a: (round(float(TW[ix[a], ix[f]]), 3) if f in ix else None) for a in anchors} for f in FILED}
hsyl = {a: round(float(TW[ix[a], ix["HSYLCTL1"]]), 3) for a in anchors} if "HSYLCTL1" in ix else None

# Global top cross-portfolio pairs between new Christmas anchors and ALL 453 master INV rows
top_cross = []
for a in anchors:
    i = ix[a]
    for j in inv_idx:
        top_cross.append((float(TW[i, j]), a, ids[j], ALL[j][1][:160]))
top_cross.sort(reverse=True)
top_cross_25 = [dict(two_way=round(sc, 3), anchor=a, master_id=mid, desc=d) for sc, a, mid, d in top_cross[:25]]

# Full verbatim words coverage check via shared step4_loader.load + Dec 24-25 supplement
M = step4_loader.load
sup_txt = open(os.path.join(RUN, "DEC24-25-CHRISTMAS-WORDS-SUPPLEMENT-PRIVATE.txt"), encoding="utf-8").read
for mid, mtxt in re.findall(r"^\[(t\d+u)\]\s*(.+)$", sup_txt, flags=re.M):
    M.append(dict(id=mid, date="2026-12-24/25", txt=mtxt.strip))

CW = set
for _, t, _, _ in ALL:
    CW.update(re.findall(r"[a-z]{4,}", t.lower))
STOP = {"that","this","with","from","have","will","just","they","them","what","when","where","which","would","could","should","about","there","their","these","those","some","more","very","into","also","like","make","made","need","want","know","think","good","well","really","much","many","such","only","even","still","back","here","then","than","been","being","were","does","dont","cant","wont","yeah","okay","please","thank","thanks","sorry","maybe","right","actually","pretty","thing","things","something","anything","everything","nothing","someone","everyone","going","doing","getting","saying","looking","trying","using","working","already","always","never","probably","definitely","basically","literally","though","although","however","because","since","while","until","before","after","during","between","through","around","under","above","below","again","further","once"}
CHAT_RE = re.compile(r"^(ok|okay|yes|yeah|yep|nope|no|thanks|thank you|cool|nice|lol|haha|great|good|please|run|go|sure|awesome|perfect|wow|sweet|got it|sounds good|love it|ty|thx|hmm|huh|wait|what\??|why\??|how\??|merry christmas.*)[s!.,?\U00010000-\U00010ffff]*$", re.I)

chat_only = ideas = covered = low = 0
low_ids = []
for m in M:
    txt = m["txt"].strip
    is_chat = (len(txt) < 28 and bool(CHAT_RE.match(txt)))
    w = [x for x in set(re.findall(r"[a-z]{4,}", txt.lower)) if x not in STOP]
    unc = [x for x in w if x not in CW]
    cov = 1.0 if not w else 1.0 - len(unc) / len(w)
    if is_chat: chat_only += 1; continue
    ideas += 1
    if cov >= 0.85 or len(unc) < 2: covered += 1
    else: low += 1; low_ids.append(m["id"])

mapped = [r for r in row_nums if f"INV{r:03d}" in ix]
missing_rows = [r for r in range(1, max(row_nums) + 1) if r not in set(row_nums)]

out = dict(
    items_total=n,
    pairs_directed=n * (n - 1),
    skipped_combinations=0,
    master_rows=len(row_nums),
    master_rows_mapped=len(mapped),
    master_row_max=max(row_nums),
    master_numbers_absent=missing_rows,
    top10_concentration=round(float(conc), 4),
    top10_concentration_old=round(float(conc_old), 4),
    max_hub_share=round(float(hub), 4),
    max_hub_share_old=round(float(hub_old), 4),
    hub_over_40pct_flag=bool(hub > 0.40),
    top_hubs=top_hubs,
    anchors=anchors,
    top_cross_portfolio_25=top_cross_25,
    partners_top20=partners,
    master_row_partners_top25=inv_partners,
    internal_pairs=internal,
    filed_family_scores=filed_scores,
    hsylctl1_internal_pointer=hsyl,
    words_entries=len(M),
    words_last_id=M[-1]["id"],
    words_chat_only=chat_only,
    words_ideas=ideas,
    words_covered=covered,
    words_low_coverage=low,
    words_low_ids=low_ids[:80],
    private_rows_excluded_from_partner_lists=int(ispriv.sum),
)
with open(os.path.join(R, "COMBINE-RESULTS.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(json.dumps({k: out[k] for k in ["items_total", "pairs_directed", "master_rows", "master_rows_mapped", "top10_concentration", "top10_concentration_old", "max_hub_share", "hub_over_40pct_flag", "words_entries", "words_ideas", "words_covered", "words_low_coverage"]}, indent=2))
print("TOP HUBS:", top_hubs[:5])
print("TOP 12 CROSS-PORTFOLIO PAIRS:")
for row in top_cross_25[:12]:
    print(" ", row["two_way"], row["anchor"], "+", row["master_id"], ":", row["desc"][:110])
