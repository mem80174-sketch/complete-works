#!/usr/bin/env python3
"""Step 4 two-way combine for the project U.S. Waste-to-Mobility Closed-Loop System (Dec 24, 2026).
Reuses the canonical item builder, the TAG/E/neg engine and step4_scorer.hub_fair_scores,
and the shared words loader step4_loader.load. Private. Syldrun kept out of commercial headlines ()."""
import os, sys, re, json, collections, glob
os.umask(0o077)
import numpy as np
RUN = "/workspace/legal/09-new-ideas/step4-waste-to-mobility-2026-12-24"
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
# robust row parser (cybercab run found 6 rows missed by whitespace-sensitive parsing)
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
    ("HCCWHEEL24", "Cybercab cupped teardrop quick-release wheel-well fairing doors (front steering + rear) + lower tire air-deflector flaps (-)", "the"),
    ("HCCTRUNK24", "Cybercab raised/angled rear trunk floor, rear diffuser, internal cooling bay (-)", "the"),
]
for k, tt, o in CARRY:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k)

# NEW Dec 24 Waste-to-Mobility knobs, 100% project (verbatim source ids)
NEWK = [
    ("HW2MREF24", "Ethanol-plant captured CO2 + ethanol + sulfuric acid + lye + salt + silica + limestone + gypsum closed-loop mineral refinery, co-located with curtailed solar/wind; sodium sulfate split back to acid + lye (-)", "the"),
    ("HW2MBATT24", "Supercharged batteries: U.S. closed-loop waste-to-battery-precursor refinery; silicon-carbon anode precursor from silica, LFP iron sulfate precursor, sodium-ion soda ash, silica aerogel cell fire armor (-)", "the"),
    ("HW2MTIRE24", "EV tire materials: precipitated silica tread, silica gel in tire mats to spread and absorb shock like thin Roman concrete, bentonite/kaolin clay, corn starch, leftover coal ash, sulfur and soda ash (-, )", "the"),
    ("HW2MHUB24", "Quick-click drive shaft, axle, hub and wheel well: redesigned drive shaft and axle for quick tire equips/changes, tire and wheel well clicks into place, faster production like Tesla ()", "the"),
    ("HW2MCONC24", "Waste cleanup + metals + carbonated concrete from ash/slag/tailings with acid, lye, ethanol CO2, limestone and gypsum; upgraded bio-ethylene/SAF from ethanol (, )", "the"),
    ("HW2MALL24", "Combine everything since the owner started posting at 10:56 PM, not the materials list (, )", "the"),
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
FILED = ["INV451", "INV453", "INV269", "INV272", "INV003", "INV305", "INV319", "INV340", "INV352", "INV353", "INV383", "INV393", "INV396", "INV422", "INV423", "INV106", "INV119", "INV406", "INV407", "HCCWHEEL24", "H451COAL22", "H453STEEL23"]
filed_scores = {f: {a: (round(float(TW[ix[a], ix[f]]), 3) if f in ix else None) for a in anchors} for f in FILED}
filed_private = {f: (bool(ispriv[ix[f]]) if f in ix else None) for f in FILED}
hsyl = None
for k in ids:
    if k == "HSYLCTL1":
        hsyl = {a: round(float(TW[ix[a], ix[k]]), 3) for a in anchors}

mapped = [r for r in row_nums if f"INV{r:03d}" in ix]
missing_rows = [r for r in range(1, max(row_nums) + 1) if r not in row_nums]

M = step4_loader.load
corpus = [MT.lower]
for pat in [G + "09-new-ideas/*/*.md", G + "standing/*.md"]:
    for f in glob.glob(pat):
        try: corpus.append(open(f, errors="ignore").read.lower)
        except Exception: pass
for f in ["us-waste-to-mobility-master-combine-2026-12-24.md", "ethanol-co2-acid-lye-mineral-refinery-2026-12-24.md", "quick-click-axle-hub-wheelwell-concept-2026-12-24.md"]:
    corpus.append(open(G + "09-new-ideas/" + f).read.lower)
corpus.append(" ".join(x[1].lower for x in ALL))
CW = set(re.findall(r"[a-z]{4,}", " ".join(corpus)))
STOP = set("that this with have from they will what when your just like into them then than also some more make made would could should about there their which were been being does done want need know think please okay okies yeah really thing things stuff mine because maybe even other others still each every same much many most only well very over under after before again here where while these those such both either neither ours yours gonna prob lmk kinda".split)
CHAT_RE = re.compile(r"^(ok|okay|yes|yeah|yep|nope|no|thanks|thank you|cool|nice|lol|haha|great|good|please|run|go|sure|awesome|perfect|wow|sweet|got it|sounds good|love it|ty|thx|hmm|huh|wait|what\??|why\??|how\??)[\s!.,?\U00010000-\U00010ffff]*$", re.I)
chat_only = ideas = covered = low = 0
low_ids = []
for m in M:
    txt = m["txt"].strip
    is_chat = (len(txt) < 18 and bool(CHAT_RE.match(txt)))
    w = [x for x in set(re.findall(r"[a-z]{4,}", txt.lower)) if x not in STOP]
    unc = [x for x in w if x not in CW]
    cov = 1.0 if not w else 1.0 - len(unc) / len(w)
    if is_chat: chat_only += 1; continue
    ideas += 1
    if cov >= 0.85 or len(unc) < 2: covered += 1
    else: low += 1; low_ids.append(m["id"])

out = dict(items_total=n, pairs_directed=n * (n - 1), master_rows=len(row_nums), master_rows_mapped=len(mapped),
           master_row_max=max(row_nums), master_numbers_absent=missing_rows,
           top10_concentration=round(float(conc), 4), top10_concentration_old=round(float(conc_old), 4),
           max_hub_share=round(float(hub), 4), max_hub_share_old=round(float(hub_old), 4), top_hubs=top_hubs,
           anchors=anchors, partners_top20=partners, master_row_partners_top25=inv_partners,
           internal_pairs=internal, filed_family_scores=filed_scores, filed_private=filed_private,
           hsylctl1_internal_pointer=hsyl,
           words_entries=len(M), words_last_id=M[-1]["id"], words_chat_only=chat_only, words_ideas=ideas, words_covered=covered,
           words_low_coverage=low, words_low_ids=low_ids[:80], new_knobs=[k for k, _, _ in NEWK],
           private_rows_excluded_from_partner_lists=int(ispriv.sum))
json.dump(out, open(R + "/COMBINE-RESULTS.json", "w"), indent=2)
print(json.dumps({k: out[k] for k in out if k not in ("partners_top20", "master_row_partners_top25", "words_low_ids")}, indent=1))
for a in anchors:
    print("==", a)
    for p in inv_partners[a][:14]: print("   ", p["id"], p["two_way"], p["desc"][:110])
print("FILED", json.dumps(filed_scores))
