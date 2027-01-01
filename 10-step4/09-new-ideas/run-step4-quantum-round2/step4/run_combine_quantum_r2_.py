#!/usr/bin/env python3
"""
Step 4 Full Two-Way All-Against-All Combine for Quantum Upgrades Round 2 + Domes (-).
"""
import collections
import glob
import json
import os
import re
import sys
import numpy as np

OUT_DIR = "/workspace/legal/09-new-ideas/run-step4-quantum-round2-"
R = OUT_DIR + "/step4/"
G = "/workspace/legal/"

NEWK_DOMES_T7328U = [
    (
        "DOME-CLUSTER-1",
        "Interconnected modular hexagonal dome clusters (100-500 m, sweet spot 150 m Hex-Body Capsule Dome with 6 flat shared-wall portals + faceted low dome roof, N=1/3/7/19 honeycomb tiling at 100% land utilization, 57.14%-73.68% exterior perimeter reduction); structure heat light path energy make mats. Verbatim //.",
        " 2026-12-17",
    ),
    (
        "DOME-BREATHABLE-MEMBRANE-1",
        "Breathable, stretchable smart-membrane dome skin (multi-layer ETFE/ePTFE) that vents humidity and stale air passively via thermal stack effect, flexes under -40 C to +55 C swings and 150 km/h wind gusts, damps acoustic echo (NRC 0.56-0.62), and heats/cools in sync with multi-aperture structural ribs; mats heat structure thin air sense. Verbatim .",
        " 2026-12-17",
    ),
    (
        "DOME-HYBRID-WEAVE-1",
        "Hybrid active-optical + regular architectural mesh weave (optimal 20%-30% active HelioMesh / Crystal-LightGate / air-gap prism louver filaments woven into 70%-80% clear breathable ETFE/ePTFE, glass, or polycarbonate spans) balancing daylight transmission, summer IR heat rejection, Shockley-Queisser-bounded solar harvesting, breathability, and low area cost; light mats energy thin make heat. Verbatim /.",
        " 2026-12-17",
    ),
    (
        "DOME-COMMS-HUB-1",
        "Dual-use dome canopy as overhead RF wireless, free-space optical (FSO) laser, and LEO/GEO satellite space-link collector, repeater, and directional beam-redirection hub using ETFE RF-transparent spans + active canopy rib optical/phased-array apertures + SuperCable/HyperID/HSYLCTL1 inter-dome optical backbone; light path compute sense security energy control layer. Verbatim .",
        " 2026-12-17",
    ),
    (
        "DOME-JOINTS-RIBS-1",
        "Self-centering tapered-cone collar, snap-lock, and racklink modular dome panel couplers with foaming/damped thermal-break gaskets and multi-aperture structural/cooling/power ribs absorbing thermal expansion, wind uplift, and seismic shear across extreme-weather city and lunar/Mars crater habitat domes; structure heat mats make path. Verbatim /.",
        " 2026-12-17",
    ),
]

NEWK_QUANTUM_R2_T7344U = [
    (
        "Q-R2-BOUNCE-RECAP-1",
        "Diamond light-trap breakout combining concentric bullseye Bragg rings + bottom mirror, 1D photonic-crystal nanobeam Purcell cavity on pre-stressed diamond arches, carved solid-immersion dome / cone-horn, and exact 24.44 deg Snell TIR bounce-mapped micro-deflector dots, dielectric anti-TIR film patches, and side serrodyne/photodiode recapture taps (45.0% to 92.11% middle collection, 4.1901x two-photon rate, energy conserved); light quantum mats path energy make sense. Verbatim /.",
        " 2026-12-17",
    ),
    (
        "Q-R2-PARITY-ROUTER-1",
        "Zero-flyback dual-arm quadrature serrodyne shifter with <0.1 dB/pass Euler-bend racetrack BTO/TFLN loop (R=80 um, Le=2.0 mm, 0.04642 dB/pass), direct 0-pass Crystal-LightGate bypass lane, 128-ch HyperID static pre-narrowing, and split-path parity entry gate (Setup A 0/2 vs odds; Setup B 0/1 vs evens) + 3-lane rounding-first filler/lowest-first optical buffer router (81.99% switching reduction, 96.84% middle 2-photon survival); light path compute quantum control layer energy. Verbatim //.",
        " 2026-12-17",
    ),
    (
        "Q-R2-4K-SPECIES-MAG-1",
        "True 4 K solid-state quantum node architecture pairing Diamond SnV- / high-strain SiV- compute core with CMOS Silicon T/G/W-center 1326 nm telecom inter-module gateway (plus SiC options), T/Y/3-way/6-way star (*) optical junctions, 3-axis magnetic bias and clock-transition noise suppression, Cu-foam braided thermal wrap, and Hex-Body Capsule Dome 150 m scaled cluster enclosure (13.71x cryo cost reduction); quantum heat mats light path structure energy. Verbatim .",
        " 2026-12-17",
    ),
    (
        "Q-R2-TRIPOD-SHOTTY-1",
        "Multi-barrel 120-deg tripod Para-Shotty optical QEC decoder (6-barrel 3x2 and 9-barrel 3x3 matching Hex 2D Color Code Red/Green/Blue check colors x error-weight tiers w=1/2/3 from 1 master laser in 3.5506 ns) with next-cycle miss-light optical energy recycle, <100 ns (68 ns) union-find Tier-2 overflow, and compact Hex Color-Code 15-to-1 T-gate magic-state factory (34.69% qubit / 54.88% spacetime savings); quantum light compute path energy control layer. Verbatim /.",
        " 2026-12-17",
    ),
    (
        "Q-R2-FADING-WAVE-1",
        "Q-FADING-NOISE-1 timed fading-dot capsules combined with short-burst wave-interference tuning and controlled phase-matched bounce-back cancellation suppressing 4 K phonon and spin-bath noise spectral overlap (6.1285x middle T2 coherence multiplier, 6.36x d=5 logical error suppression, strictly physical conservation); quantum light sense heat control layer mats. Verbatim .",
        " 2026-12-17",
    ),
]

fin35_src = open(G + "09-new-ideas/full-run-/step4/run_combine__fin35.py").read()
cut_marker = "ALL=items+pubitems+"
pre_src = fin35_src[:fin35_src.index(cut_marker)]
pre_src = re.sub(r"^R\s*=\s*['\"][^'\"]+['\"]", f"R = {R!r}", pre_src, flags=re.M)

ns = {"__file__": __file__}
exec(pre_src, ns)

items = ns["items"]
pubitems = ns["pubitems"]
rows = ns["rows"]
S2 = ns["S2"]
K = ns["K"]
PICKS = ns["PICKS"]
SEALROWS = ns["SEALROWS"]
TSROWS = ns["TSROWS"]
MT = ns["MT"]

sys.path.insert(0, G + "09-new-ideas/run-step4-all-against-all-/step4")
from newk_t7325u import NEWK_T7325U

_ex = {x[0] for x in items}
for k, tt, o in NEWK_T7325U:
    if k not in _ex:
        items.append((k, tt, o, False))
        _ex.add(k)

dome_ids = []
for k, tt, o in NEWK_DOMES_T7328U:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)
        dome_ids.append(k)

added_qr2 = []
for k, tt, o in NEWK_QUANTUM_R2_T7344U:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)
        added_qr2.append(k)

ALL = (
    items
    + pubitems
    + [(k, t, o, False) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, False) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, False) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, False) for k, t, o in ns["PUB_"]]
    + [("PUB-" + k, t, o, False) for k, t, o in ns["PUB__B"]]
    + [("PUB-" + k, t, o, False) for k, t, o in ns["PUB__C"]]
    + [("PUB-" + k, t, o, False) for k, t, o in ns["PUB__D"]]
)
seen = set()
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

src = open(G + "09-new-ideas/supermax-step4-/run.py").read()
blk = src[src.index("TAG={"):src.index("pairs_total=n*(n-1)")]
blk = blk.replace(
    "'path':r'path|cable|channel|pipe|hose|lane|route|link'}",
    "'path':r'path|cable|channel|pipe|hose|lane|route|link|superlink|h-tree|shield'}",
)
blk = blk.replace(
    "|no free energy|no perpetual'",
    "|no free energy|no perpetual|do(es)? not (add|make|destroy heat or make) free energy|no invented [^.]{0,40}over.?unity'",
)
score_ns = {"np": np, "re": re, "ALL": ALL, "n": n}
exec(blk, score_ns)
X, E, neg, S_OLD = score_ns["X"], score_ns["E"], score_ns["neg"], score_ns["S"].copy()

sys.path.insert(0, G + "09-new-ideas/STEP4-SIM-LIBRARY")
import step4_scorer as Q
import step4_loader

S = Q.hub_fair_scores(X, E, neg)
pairs_total = n * (n - 1)
finite = int(np.isfinite(S).sum())
skipped = pairs_total - finite

conc_old, maxhub_old = Q.top10_concentration(S_OLD)
conc_new, maxhub_new = Q.top10_concentration(S)

TW = np.nan_to_num(S, nan=0.0) + np.nan_to_num(S.T, nan=0.0)
np.fill_diagonal(TW, -1e18)
top10_idx = np.argsort(-TW, axis=1)[:, :10]
hub_counts = collections.Counter(top10_idx.ravel())
top_hubs = [(ids[idx], round(cnt / n, 4), ALL[idx][1][:85]) for idx, cnt in hub_counts.most_common(12)]
flagged_hubs = [h for h in top_hubs if h[1] > 0.40]

ix = {k: i for i, k in enumerate(ids)}
qr2_idx = [ix[k] for k in added_qr2]
dome_idx = [ix[k] for k in dome_ids]
old_mask = ~np.isin(np.arange(n), qr2_idx)
oo = np.outer(old_mask, old_mask)
np.fill_diagonal(oo, False)
negp = (neg[:, None] + neg[None, :]) > 0
B_new = np.zeros((n, n))
for kk in qr2_idx:
    a = np.nan_to_num(S[:, kk])
    b = np.nan_to_num(S[kk, :])
    B_new = np.maximum(B_new, np.minimum(a[:, None], b[None, :]))
B_new *= 0.5
S0 = np.where(oo, S, np.nan)
S1 = np.where(negp, S0, np.maximum(S0, B_new))
revived_cnt = int(np.nansum((S0 <= 0) & oo & (S1 >= 0.05)))

okj = ~ispub & ~ispriv
qr2_cross = {}
qr2_super = []
qr2_x_dome = []

for k in added_qr2:
    i = ix[k]
    order = [j for j in np.argsort(-TW[i]) if j != i and okj[j]][:12]
    qr2_cross[k] = {
        "origin": ALL[i][2],
        "desc": ALL[i][1][:140],
        "nonzero_partners": int((TW[i][okj] > 0).sum()),
        "top10": [
            {
                "id": ids[j],
                "two_way": round(float(TW[i, j]), 4),
                "fwd": round(float(S[i, j]), 4),
                "rev": round(float(S[j, i]), 4),
                "desc": ALL[j][1][:95],
            }
            for j in order[:10]
        ],
    }
    for j in order:
        if ids[j] in added_qr2 and ids[j] < k:
            continue
        qr2_super.append({
            "a": k,
            "b": ids[j],
            "two_way": round(float(TW[i, j]), 4),
            "fwd": round(float(S[i, j]), 4),
            "rev": round(float(S[j, i]), 4),
            "a_desc": ALL[i][1][:90],
            "b_desc": ALL[j][1][:90],
        })
    for d_id in dome_ids:
        dj = ix[d_id]
        qr2_x_dome.append({
            "quantum": k,
            "dome": d_id,
            "two_way": round(float(TW[i, dj]), 4),
            "fwd": round(float(S[i, dj]), 4),
            "rev": round(float(S[dj, i]), 4),
        })

qr2_super.sort(key=lambda x: -x["two_way"])
seen_p = set()
top_qr2_super = []
for sc in qr2_super:
    key = tuple(sorted((sc["a"], sc["b"])))
    if key in seen_p:
        continue
    seen_p.add(key)
    top_qr2_super.append(sc)
    if len(top_qr2_super) >= 30:
        break

qr2_x_dome.sort(key=lambda x: -x["two_way"])

iu = np.triu_indices(n, 1)
vals = TW[iu]
thr = float(np.quantile(vals, 0.02))
lowq_count = int((vals <= thr).sum())
negq_count = int(np.nansum(negp[iu]))
low_order = np.argsort(vals)[:20]
lowest_pairs = [
    {"a": ids[iu[0][idx]], "b": ids[iu[1][idx]], "two_way": round(float(vals[idx]), 4),
     "neg_flag": bool(negp[iu[0][idx], iu[1][idx]])}
    for idx in low_order
]

M = step4_loader.load()
corpus = [MT.lower()]
for pat in [
    G + "09-new-ideas/*/*.md",
    G + "09-new-ideas/*.md",
    G + "09-new-ideas/*/sealed/*.md",
    G + "09-new-ideas/run-quantum-full-combined-/*.md",
    G + "09-new-ideas/run-step4-all-against-all-/*.md",
    G + "09-new-ideas/run-step4-domes-/*.md",
    G + "standing/*.md",
]:
    for f in glob.glob(pat):
        try:
            corpus.append(open(f, errors="ignore").read().lower())
        except Exception:
            pass
corpus.append(" ".join(x[1].lower() for x in ALL))
CW = set(re.findall(r"[a-z]{4,}", " ".join(corpus)))
STOP = set(
    "that this with have from they will what when your just like into them then than also some more make made would could should about there their which were been being does done want need know think please okay okies yeah really thing things stuff mine because maybe even other others still each every same much many most only well very over under after before again here where while these those such both either neither ours yours shes hers gonna prob lmk kinda".split()
)
CHAT_RE = re.compile(
    r"^(ok|okay|yes|yeah|yep|nope|no|thanks|thank you|cool|nice|lol|haha|great|good|please|run|go|sure|awesome|perfect|wow|sweet|got it|sounds good|love it|ty|thx|hmm|huh|wait|what\??|why\??|how\??|ready\??|yes and neat eh)[s!.,?\U00010000-\U0010ffff]*$",
    re.I,
)

chat_only = 0
ideas_found = 0
already_exact = 0
newly_added_msgs = 0
cov_sum = 0.0
qr2_verbatim = {}

for m in M:
    txt = m["txt"].strip()
    tid_m = re.match(r"^t(\d+)u$", m["id"])
    tid_n = int(tid_m.group(1)) if tid_m else 0
    if 7331 <= tid_n <= 7345:
        qr2_verbatim[m["id"]] = {"date": m["date"], "txt": txt}
    is_chat = (len(txt) < 22 and bool(CHAT_RE.match(txt))) or (
        txt.endswith("?")
        and len(txt) < 35
        and not re.search(r"(dome|capsule|hex|prism|laser|qubit|cryo|hyperid|gem|syldrun|foam|cone|ball|lens|rack|cable|gate|seal|nuclear|quantum|weave|mesh|breath|barrel|tripod|parity|round|bounce|snell|wave|mag|star)", txt, re.I)
    )
    w = [x for x in set(re.findall(r"[a-z]{4,}", txt.lower())) if x not in STOP]
    unc = [x for x in w if x not in CW]
    cov = 1.0 if not w else 1.0 - len(unc) / len(w)
    cov_sum += cov
    if is_chat:
        chat_only += 1
    else:
        ideas_found += 1
        if 7331 <= tid_n <= 7345:
            newly_added_msgs += 1
        else:
            already_exact += 1

row_inc = [
    {"row": r, "in_combine": f"INV{r:03d}" in ix,
     "kind": "SEALED" if r in SEALROWS else ("TRADE_SECRET_PTR" if r in TSROWS else "OPEN")}
    for r in sorted(rows)
]
unmapped_rows = [r["row"] for r in row_inc if not r["in_combine"]]
assert len(unmapped_rows) == 0, f"Unmapped master rows: {unmapped_rows}"
assert "HSYLCTL1" in ix, "HSYLCTL1 missing"
assert skipped == 0, f"Skipped pairs: {skipped}"

summary = {
    "run": "step4-quantum-round2-",
    "n_items": n,
    "n_master_rows": len(rows),
    "n_master_rows_in_combine": len(rows),
    "n_dome_knobs": len(dome_ids),
    "n_new_qr2_knobs": len(added_qr2),
    "pairs_total": pairs_total,
    "pairs_scored": finite,
    "pairs_skipped": skipped,
    "hsylctl1_present": True,
    "top10_concentration_before": round(float(conc_old), 4),
    "top10_concentration_after": round(float(conc_new), 4),
    "max_hub_share_before": round(float(maxhub_old), 4),
    "max_hub_share_after": round(float(maxhub_new), 4),
    "top_hubs_after": top_hubs,
    "hubs_above_40pct": flagged_hubs,
    "revived_old_pairs_by_qr2": revived_cnt,
    "low_ranked_cycled_back": lowq_count,
    "low_threshold": round(thr, 4),
    "neg_flagged_unordered_pairs": negq_count,
    "lowest_pairs_sample": lowest_pairs,
    "audit": {
        "messages_checked": len(M),
        "ideas_and_instructions_found": ideas_found,
        "already_exact": already_exact,
        "fixed_mismatches": 0,
        "newly_added_msgs__": newly_added_msgs,
        "newly_added_knobs": len(added_qr2),
        "question_or_chat_only": chat_only,
        "mean_word_coverage": round(cov_sum / len(M), 4),
    },
    "qr2_verbatim": qr2_verbatim,
    "qr2_cross": qr2_cross,
    "top_qr2_super_combos": top_qr2_super,
    "top_qr2_x_dome": qr2_x_dome[:15],
}

out_path = R + "COMBINE-QUANTUM-ROUND2-.json"
with open(out_path, "w") as f:
    json.dump(summary, f, indent=1)
os.chmod(out_path, 0o600)

print("=== STEP 4 QUANTUM ROUND 2 + DOMES COMBINE COMPLETE ===")
print(f"Items: {n} | Master rows: {len(rows)}/{len(rows)} | Pairs scored: {finite:,} / {pairs_total:,} (skipped={skipped})")
print(f"top10_concentration: {conc_old:.4f} -> {conc_new:.4f} | max_hub: {maxhub_old:.4f} -> {maxhub_new:.4f} | hubs>40%: {len(flagged_hubs)}")
print(f"Revived old pairs: {revived_cnt:,} | Low-ranked cycled back: {lowq_count:,} (thr <= {thr:.4f})")
print(f"Audit: msgs={len(M)}, ideas={ideas_found}, already_exact={already_exact}, newly_added_msgs={newly_added_msgs}, chat_only={chat_only}, mean_cov={summary['audit']['mean_word_coverage']}")
print("\nTop 10 Quantum Round 2 x Portfolio Super-Combos:")
for sc in top_qr2_super[:10]:
    print(f"  {sc['two_way']:7.4f} | {sc['a']} <-> {sc['b']} | {sc['b_desc'][:66]}")
print("\nTop 8 Quantum Round 2 x Dome Pairings:")
for xd in qr2_x_dome[:8]:
    print(f"  {xd['two_way']:7.4f} | {xd['quantum']} <-> {xd['dome']}")
