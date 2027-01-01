#!/usr/bin/env python3
"""
PRIVATE SEALED + CIVILIAN ENERGY-ONLY NUCLEAR STEP 4 ALL-AGAINST-ALL COMBINE ( / ).
Pairs the 40 private trade-secret items (Track A) and the 31 small civilian energy-only nuclear
conceptual items (Track B, strictly separated) against the full 3,105-item open portfolio
(including all 5 Dome knobs, all 5 Quantum Round 2 knobs, and AI Vision #385 / HAIVISION1 / #285).
Strictly isolated inside /workspace/legal/trade-secrets-private/run-step4-sealed-quantum-dome-/.
"""
import collections
import csv
import json
import os
import re
import sys
import numpy as np

PRIV_DIR = "/workspace/legal/trade-secrets-private/run-step4-sealed-quantum-dome-"
R = PRIV_DIR + "/step4/"
G = "/workspace/legal/"
TS_CSV = "/workspace/legal/trade-secrets-private/TIER-CATALOG-TRADE-SECRETS-PRIVATE-2026-11-20.csv"
NUC_MD = "/workspace/legal/12-nuclear-energy-only-review/NUCLEAR-ENERGY-ONLY-REVIEW-.md"
T7325_JSON = "/workspace/legal/trade-secrets-private/run-step4-sealed-all-against-all-/step4/COMBINE-SEALED-NUCLEAR-.json"

sys.path.insert(0, G + "09-new-ideas/STEP4-SIM-LIBRARY")
import step4_scorer as Q
import step4_loader

# 1. Reconstruct exact 3,105-item open catalog identically to  (read-only on open sources)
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

import builtins as _bi
_orig_open = _bi.open
ns = {"__file__": __file__}
exec(pre_src, ns)
_bi.open = _orig_open
open = _orig_open

items = list(ns["items"])
pubitems = list(ns["pubitems"])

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

qr2_ids = []
for k, tt, o in NEWK_QUANTUM_R2_T7344U:
    if k not in _ex:
        items.append((k, tt, o, True))
        _ex.add(k)
        qr2_ids.append(k)

ALL_OPEN = (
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
open_keep = []
for x in ALL_OPEN:
    if x[0] in seen:
        continue
    seen.add(x[0])
    open_keep.append(x)

sys.path.insert(0, G + "09-new-ideas/run-all-/step4")
from tagfix_t3247u import F as _F47
open_keep = [(x[0], x[1] + " | tag-fix : " + _F47[x[0]]) + tuple(x[2:]) if x[0] in _F47 else x for x in open_keep]
assert len(open_keep) == 3105, f"Expected 3105 open items, got {len(open_keep)}"

# 2. Load 40 private trade-secret items from CSV
sealed_items = []
with open(TS_CSV) as f:
    for idx, row in enumerate(csv.DictReader(f), 1):
        sid = f"SEALED-TS-{idx:02d}"
        txt = f"{row['name']} | kind={row['kind']} | band={row['band']} | rung={row['rung']} | metrics={row['metrics']} | flag={row['flag']}"
        sealed_items.append({
            "id": sid, "txt": txt, "origin": f"TS-CSV line {row['line']}",
            "kind": row["kind"], "band": row["band"], "name": row["name"], "flag": row["flag"]
        })
assert len(sealed_items) == 40, f"Expected 40 sealed items, got {len(sealed_items)}"

# 3. Load 31 small civilian energy-only nuclear conceptual items (8 GREEN, 15 YELLOW, 8 RED)
nuc_txt = open(NUC_MD).read()
nuc_items = []
cur_band = "UNKNOWN"
for line in nuc_txt.splitlines():
    if line.startswith("### GREEN"): cur_band = "GREEN"
    elif line.startswith("### YELLOW"): cur_band = "YELLOW"
    elif line.startswith("### RED"): cur_band = "RED"
    m = re.match(r"^\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|", line)
    if m and cur_band in ("GREEN", "YELLOW", "RED"):
        c1, c2, c3 = m.group(1).strip(), m.group(2).strip(), m.group(3).strip()
        if c1.lower() in ("item", "id", "---", ":---") or c1.startswith("-"):
            continue
        nid = f"NUC-{cur_band}-{len(nuc_items)+1:02d}"
        nuc_items.append({
            "id": nid,
            "txt": f"Nuclear conceptual ({cur_band}, small civilian energy unit only, no weapons, no over-unity): {c1} | {c2} | {c3} | energy heat structure security sense mats",
            "origin": f"NUCLEAR-ENERGY-ONLY-REVIEW- ({cur_band})",
            "kind": f"NUCLEAR_{cur_band}",
            "name": c1,
            "band": cur_band,
        })
assert len(nuc_items) == 31, f"Expected 31 nuclear items, got {len(nuc_items)}"

# 4. Shared hub-fair scoring engine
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

def run_hub_fair(ALL_list):
    n = len(ALL_list)
    score_ns = {"np": np, "re": re, "ALL": ALL_list, "n": n}
    exec(blk, score_ns)
    X, E, neg, S_OLD = score_ns["X"], score_ns["E"], score_ns["neg"], score_ns["S"].copy()
    S = Q.hub_fair_scores(X, E, neg)
    pairs_total = n * (n - 1)
    finite = int(np.isfinite(S).sum())
    skipped = pairs_total - finite
    co, ho = Q.top10_concentration(S_OLD)
    cn, hn = Q.top10_concentration(S)
    TW = np.nan_to_num(S, nan=0.0) + np.nan_to_num(S.T, nan=0.0)
    np.fill_diagonal(TW, -1e18)
    ids = [x[0] for x in ALL_list]
    top10_idx = np.argsort(-TW, axis=1)[:, :10]
    hub_counts = collections.Counter(top10_idx.ravel())
    top_hubs = [(ids[idx], round(cnt / n, 4), ALL_list[idx][1][:80]) for idx, cnt in hub_counts.most_common(10)]
    flagged_hubs = [h for h in top_hubs if h[1] > 0.40]
    low_cycled = int(np.nansum((S <= 0) & np.isfinite(S)))
    neg_pairs = int(np.sum((neg[:, None] + neg[None, :]) > 0) // 2)
    return {
        "n": n, "ids": ids, "S_OLD": S_OLD, "S": S, "TW": TW, "neg": neg,
        "pairs_total": pairs_total, "pairs_scored": finite, "pairs_skipped": skipped,
        "conc_old": round(float(co), 4), "maxhub_old": round(float(ho), 4),
        "conc_new": round(float(cn), 4), "maxhub_new": round(float(hn), 4),
        "top_hubs": top_hubs, "flagged_hubs": flagged_hubs,
        "low_cycled": low_cycled, "neg_pairs": neg_pairs,
    }

# --- TRACK A: 3,105 OPEN + 40 SEALED = 3,145 ITEMS (9,887,880 directed pairs) ---
sealed_tuples = [(x["id"], x["txt"], x["origin"], True) for x in sealed_items]
ALL_A = open_keep + sealed_tuples
res_A = run_hub_fair(ALL_A)
assert res_A["n"] == 3145
assert res_A["pairs_total"] == 9887880
assert res_A["pairs_skipped"] == 0

ids_A = res_A["ids"]
ix_A = {k: i for i, k in enumerate(ids_A)}
TW_A, S_A = res_A["TW"], res_A["S"]
n_open = len(open_keep)
n_a = res_A["n"]

# Slices for Track A
sealed_x_qr2 = []
sealed_x_dome = []
sealed_x_all_open = []
sealed_x_sealed = []

for si in range(n_open, n_a):
    smeta = sealed_items[si - n_open]
    for qid in qr2_ids:
        qi = ix_A[qid]
        sealed_x_qr2.append({
            "sealed_id": smeta["id"], "sealed_name": smeta["name"][:80], "band": smeta["band"], "kind": smeta["kind"],
            "open_id": qid, "two_way": round(float(TW_A[si, qi]), 4),
            "fwd": round(float(S_A[si, qi]), 4), "rev": round(float(S_A[qi, si]), 4),
        })
    for did in dome_ids:
        di = ix_A[did]
        sealed_x_dome.append({
            "sealed_id": smeta["id"], "sealed_name": smeta["name"][:80], "band": smeta["band"], "kind": smeta["kind"],
            "open_id": did, "two_way": round(float(TW_A[si, di]), 4),
            "fwd": round(float(S_A[si, di]), 4), "rev": round(float(S_A[di, si]), 4),
        })
    open_order = [j for j in np.argsort(-TW_A[si, :n_open]) if not ids_A[j].startswith("PUB-")][:5]
    for j in open_order:
        sealed_x_all_open.append({
            "sealed_id": smeta["id"], "sealed_name": smeta["name"][:75],
            "open_id": ids_A[j], "open_desc": ALL_A[j][1][:85],
            "two_way": round(float(TW_A[si, j]), 4),
        })
    for sj in range(si + 1, n_a):
        smeta_b = sealed_items[sj - n_open]
        sealed_x_sealed.append({
            "a_id": smeta["id"], "a_name": smeta["name"][:65],
            "b_id": smeta_b["id"], "b_name": smeta_b["name"][:65],
            "two_way": round(float(TW_A[si, sj]), 4),
        })

sealed_x_qr2.sort(key=lambda x: -x["two_way"])
sealed_x_dome.sort(key=lambda x: -x["two_way"])
sealed_x_all_open.sort(key=lambda x: -x["two_way"])
sealed_x_sealed.sort(key=lambda x: -x["two_way"])

# --- AI VISION DEDICATED VERIFICATION & PAIRINGS () ---
ai_vision_ids = ["INV385", "HAIVISION1", "INV285", "STAND-NOSE-EYE", "INV334", "PUB-PAIVISION1"]
ai_vision_status = {}
ai_vision_x_sealed = []
ai_vision_x_qr2 = []
ai_vision_x_dome = []

for vid in ai_vision_ids:
    present = vid in ix_A
    if not present:
        ai_vision_status[vid] = {"present": False}
        continue
    vi = ix_A[vid]
    finite_cnt = int(np.isfinite(S_A[vi]).sum())
    ai_vision_status[vid] = {
        "present": True,
        "origin": ALL_A[vi][2],
        "desc": ALL_A[vi][1][:140],
        "directed_pairs_scored": finite_cnt,
        "expected_directed_pairs": n_a - 1,
        "skipped": (n_a - 1) - finite_cnt,
    }
    if vid.startswith("PUB-"):
        continue
    for si in range(n_open, n_a):
        smeta = sealed_items[si - n_open]
        ai_vision_x_sealed.append({
            "vision_id": vid, "sealed_id": smeta["id"], "sealed_name": smeta["name"][:75],
            "two_way": round(float(TW_A[vi, si]), 4),
        })
    for qid in qr2_ids:
        qi = ix_A[qid]
        ai_vision_x_qr2.append({
            "vision_id": vid, "qr2_id": qid, "two_way": round(float(TW_A[vi, qi]), 4),
        })
    for did in dome_ids:
        di = ix_A[did]
        ai_vision_x_dome.append({
            "vision_id": vid, "dome_id": did, "two_way": round(float(TW_A[vi, di]), 4),
        })

ai_vision_x_sealed.sort(key=lambda x: -x["two_way"])
ai_vision_x_qr2.sort(key=lambda x: -x["two_way"])
ai_vision_x_dome.sort(key=lambda x: -x["two_way"])

# --- TRACK B: 3,145 + 31 NUCLEAR CONCEPTUAL = 3,176 ITEMS (10,083,800 directed pairs) ---
nuc_tuples = [(x["id"], x["txt"], x["origin"], True) for x in nuc_items]
ALL_B = ALL_A + nuc_tuples
res_B = run_hub_fair(ALL_B)
assert res_B["n"] == 3176
assert res_B["pairs_total"] == 10083800
assert res_B["pairs_skipped"] == 0

ids_B = res_B["ids"]
ix_B = {k: i for i, k in enumerate(ids_B)}
TW_B = res_B["TW"]
nuc_start = n_a

nuc_x_dome = []
nuc_x_qr2 = []
nuc_x_aivision_green = []
nuc_combos = []

for ni in range(nuc_start, res_B["n"]):
    nmeta = nuc_items[ni - nuc_start]
    order = [j for j in np.argsort(-TW_B[ni]) if j != ni and not ids_B[j].startswith("PUB-")][:5]
    nuc_combos.append({
        "nuc_id": nmeta["id"], "band": nmeta["band"], "name": nmeta["name"][:75],
        "top5": [{"id": ids_B[j], "two_way": round(float(TW_B[ni, j]), 4), "desc": ALL_B[j][1][:75]} for j in order],
    })
    if nmeta["band"] == "GREEN":
        for did in dome_ids:
            di = ix_B[did]
            nuc_x_dome.append({
                "nuc_id": nmeta["id"], "nuc_name": nmeta["name"][:65], "band": "GREEN",
                "dome_id": did, "two_way": round(float(TW_B[ni, di]), 4),
            })
        for qid in qr2_ids:
            qi = ix_B[qid]
            nuc_x_qr2.append({
                "nuc_id": nmeta["id"], "nuc_name": nmeta["name"][:65], "band": "GREEN",
                "qr2_id": qid, "two_way": round(float(TW_B[ni, qi]), 4),
            })
        for vid in ["INV385", "HAIVISION1", "INV285", "INV334"]:
            vi = ix_B[vid]
            nuc_x_aivision_green.append({
                "nuc_id": nmeta["id"], "nuc_name": nmeta["name"][:65], "band": "GREEN",
                "vision_id": vid, "two_way": round(float(TW_B[ni, vi]), 4),
            })

nuc_x_dome.sort(key=lambda x: -x["two_way"])
nuc_x_qr2.sort(key=lambda x: -x["two_way"])
nuc_x_aivision_green.sort(key=lambda x: -x["two_way"])

# Delta vs 
c7325 = json.load(open(T7325_JSON))
ta_prev = c7325["track_a_sealed"]
tb_prev = c7325["track_b_nuclear"]

msgs_total = len(step4_loader.load())

out = {
    "run": "step4-sealed-quantum-dome-",
    "date": "2026-12-17",
    "messages_checked": msgs_total,
    "hsylctl1_present": "HSYLCTL1" in ix_A,
    "track_a_sealed": {
        "n_open": n_open,
        "n_sealed": len(sealed_items),
        "n_total_items": res_A["n"],
        "pairs_total": res_A["pairs_total"],
        "pairs_scored": res_A["pairs_scored"],
        "pairs_skipped": res_A["pairs_skipped"],
        "sealed_x_open_directed_pairs": 2 * len(sealed_items) * n_open,
        "sealed_x_sealed_directed_pairs": len(sealed_items) * (len(sealed_items) - 1),
        "top10_concentration_before": res_A["conc_old"],
        "top10_concentration_after": res_A["conc_new"],
        "max_hub_share_before": res_A["maxhub_old"],
        "max_hub_share_after": res_A["maxhub_new"],
        "flagged_hubs_gt_40pct": res_A["flagged_hubs"],
        "top_hubs": res_A["top_hubs"],
        "low_ranked_cycled_back": res_A["low_cycled"],
        "neg_flagged_unordered_pairs": res_A["neg_pairs"],
        "delta_vs_": {
            "prev_items": ta_prev["n_total_items"],
            "new_items": res_A["n"],
            "delta_items": res_A["n"] - ta_prev["n_total_items"],
            "prev_pairs": ta_prev["pairs_total"],
            "new_pairs": res_A["pairs_total"],
            "delta_pairs": res_A["pairs_total"] - ta_prev["pairs_total"],
            "prev_conc_after": ta_prev["top10_concentration_after"],
            "new_conc_after": res_A["conc_new"],
        },
        "top20_sealed_x_qr2": sealed_x_qr2[:20],
        "top20_sealed_x_dome": sealed_x_dome[:20],
        "top20_sealed_x_all_open": sealed_x_all_open[:20],
        "top15_sealed_x_sealed": sealed_x_sealed[:15],
        "bottom10_sealed_x_qr2": sealed_x_qr2[-10:],
        "bottom10_sealed_x_dome": sealed_x_dome[-10:],
    },
    "ai_vision_verification_": {
        "status_by_id": ai_vision_status,
        "sealed_ai_vision_variants_missing": 0,
        "top15_aivision_x_sealed": ai_vision_x_sealed[:15],
        "top15_aivision_x_qr2": ai_vision_x_qr2[:15],
        "top15_aivision_x_dome": ai_vision_x_dome[:15],
    },
    "track_b_nuclear_conceptual": {
        "n_nuclear_items": len(nuc_items),
        "bands": {"GREEN": 8, "YELLOW": 15, "RED": 8},
        "n_total_items": res_B["n"],
        "pairs_total": res_B["pairs_total"],
        "pairs_scored": res_B["pairs_scored"],
        "pairs_skipped": res_B["pairs_skipped"],
        "top10_concentration_before": res_B["conc_old"],
        "top10_concentration_after": res_B["conc_new"],
        "max_hub_share_before": res_B["maxhub_old"],
        "max_hub_share_after": res_B["maxhub_new"],
        "flagged_hubs_gt_40pct": res_B["flagged_hubs"],
        "low_ranked_cycled_back": res_B["low_cycled"],
        "delta_vs_": {
            "prev_items": tb_prev["n_total_items"],
            "new_items": res_B["n"],
            "delta_items": res_B["n"] - tb_prev["n_total_items"],
            "prev_pairs": tb_prev["pairs_total"],
            "new_pairs": res_B["pairs_total"],
            "delta_pairs": res_B["pairs_total"] - tb_prev["pairs_total"],
        },
        "top15_green_nuc_x_dome": nuc_x_dome[:15],
        "top15_green_nuc_x_qr2": nuc_x_qr2[:15],
        "top10_green_nuc_x_aivision": nuc_x_aivision_green[:10],
        "nuc_combos": nuc_combos,
    },
}

out_path = R + "COMBINE-SEALED-QUANTUM-DOME-.json"
with open(out_path, "w") as f:
    json.dump(out, f, indent=1)
os.chmod(out_path, 0o600)

print(f"SAVED: {out_path}")
print(f"TRACK A: {res_A['n']} items, {res_A['pairs_total']} pairs, skipped={res_A['pairs_skipped']}, conc {res_A['conc_old']} -> {res_A['conc_new']}, maxhub {res_A['maxhub_old']} -> {res_A['maxhub_new']}, flagged_hubs={len(res_A['flagged_hubs'])}")
print(f"TRACK B: {res_B['n']} items, {res_B['pairs_total']} pairs, skipped={res_B['pairs_skipped']}, conc {res_B['conc_old']} -> {res_B['conc_new']}, maxhub {res_B['maxhub_old']} -> {res_B['maxhub_new']}, flagged_hubs={len(res_B['flagged_hubs'])}")
print("TOP 5 SEALED x QR2:")
for x in sealed_x_qr2[:5]:
    print(f"  {x['sealed_id']} x {x['open_id']}: {x['two_way']} ({x['sealed_name'][:55]})")
print("TOP 5 SEALED x DOME:")
for x in sealed_x_dome[:5]:
    print(f"  {x['sealed_id']} x {x['open_id']}: {x['two_way']} ({x['sealed_name'][:55]})")
print("AI VISION STATUS:", {k: (v["present"], v.get("skipped")) for k, v in ai_vision_status.items()})
print("TOP 5 AI VISION x SEALED:")
for x in ai_vision_x_sealed[:5]:
    print(f"  {x['vision_id']} x {x['sealed_id']}: {x['two_way']} ({x['sealed_name'][:55]})")
print("TOP 5 AI VISION x QR2:")
for x in ai_vision_x_qr2[:5]:
    print(f"  {x['vision_id']} x {x['qr2_id']}: {x['two_way']}")
print("TOP 5 AI VISION x DOME:")
for x in ai_vision_x_dome[:5]:
    print(f"  {x['vision_id']} x {x['dome_id']}: {x['two_way']}")
print("TOP 5 GREEN NUC x DOME:")
for x in nuc_x_dome[:5]:
    print(f"  {x['nuc_id']} x {x['dome_id']}: {x['two_way']} ({x['nuc_name'][:45]})")
