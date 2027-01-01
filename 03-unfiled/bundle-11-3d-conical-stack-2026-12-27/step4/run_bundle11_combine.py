#!/usr/bin/env python3
"""Day-One Step 4 All-Against-All Combine for private BUNDLE 11 (3D conical spread-entry wave, -).
Copied from the Bundle 10 engine (read-only copy in ../backups); Bundle 10 itself is not modified.
Original Bundle 10 header follows:
Day-One Step 4 All-Against-All Combine for MYSTERIUM-BUNDLE-10:
Part I:   HoldGate + Per-Lane Carry Tensor Math Engine (-)
Part II:  Ceramic-Hex (r=10 mm) Tube-Foam Sandwich Panel (Dec 26 refinement)
Part III: Power-Gated Congestion-Triggered Overflow Lane ()

Uses canonical Day-One loader, tagfix_, step4_loader.py, and step4_scorer.hub_fair_scores.
Private control-layer and restricted pointers are excluded from open commercial rankings."""
import os, sys, re, json, collections
os.umask(0o077)
import numpy as np

RUN = "/workspace/legal/bundle-11-3d-conical-stack-2026-12-27"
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
for num_s, desc in master_rows:
    key = f"INV{int(num_s):03d}"
    if key not in _ex:
        items.append((key, desc.strip, "item", True)); _ex.add(key)

sys.path.insert(0, G + "09-new-ideas/run-step4-all-against-all-/step4")
from newk_t7325u import NEWK_T7325U
for k, tt, o in NEWK_T7325U:
    if k not in _ex:
        items.append((k, tt, o, True)); _ex.add(k)

# Add MYSTERIUM-BUNDLE-10 focus knobs (Parts I, II, III)
NEWK = [
    ("B10_HG_CARRY",
     "HoldGate dynamic scale-down/boost with fused multiply-add streaming lanes, independent per-lane T=1 digital residual carry buckets, exact end flush and early-exit gate rescaling, paired with compatibility-bridging GPU software platform 64/205,094 (-, Dec 26 2026)",
     "the"),
    ("B10_3D_CUBE",
     "3D compute cube ('movie cube') X-lane by Y-toll-step by Z-precision-layer mapping reducing Manhattan hop distance and wire energy vs flat 2D grid, with optional bonded-silicon-edge optical-crystal HoldGate co-design (, Dec 26 2026)",
     "the"),
    ("B10_CER_HEX",
     "Ceramic-hex (r=10 mm, 20 mm width) pre-mounted braided carrier-sheet outer skin over roll-packed braided basalt/silica tube + resin + closed-cell foam varying core and thin ductile mild-steel (1-1.5 mm A36) or marine-aluminum (1.5-2 mm 5083) backing for curved marine hulls, EV battery pans, and fire/impact-resistant compute enclosures with optional GEM/HyperID tie-in (Dec 26 2026)",
     "the"),
    ("B10_OVF_LANE",
     "Power-gated congestion-triggered overflow shoulder lane (straight multi-lane road with segmented outward-widening shoulder lanes activated strictly on queue high-watermark jam and power-gated off at low watermark, ) coupled to HoldGate streaming tensor lanes ( + )",
     "the"),
    ("B10_HYB_OPT_SI",
     "Hybrid optical-crystal core with bonded-silicon-edge HoldGate register flush and per-lane T=1 carry bucket co-design for low-bit streaming tensor compute (, Dec 26 2026)",
     "the"),
    ("B10_SANDWICH_SUB1",
     "Sandwiched heterogeneous lane triad [Fast 1x/2x] | [Sub-1 Fractional] | [Wide 512b+] with Y-split router and HoldGate at split and/or doubled at merge, using shift/add/multiply-only sub-1 boosting with zero hardware division (-, Dec 27 2026)",
     "the"),
    ("B10_INROAD_SWITCH",
     "In-road sensor whole-lane dynamic switching fabric ('toll built into the road like a sensor') reading leading zeros/magnitude/exponent directly on the wire to flip entire lane width/mode in 1 cycle with zero tollbooth stall (, Dec 27 2026)",
     "the"),
    ("B10_INV_PATH_BAL",
     "Inverse path-length balancing across heterogeneous compute lanes where wider 512-bit/1024-bit lanes take shortest physical routing paths and super-fast narrow 1x/2x lanes take longer paths to align arrival skew and cut wire energy (, Dec 27 2026)",
     "the"),
    ("B10_COLLATZ_FOLD",
     "Collatz-guided chunked 8-bit/16-bit prefix lookup table scale-folding hardware pipeline on compute lanes and GPU/tensor interconnect bus for 512-bit+ wide words and sub-1 fractional streams using shift/add/multiply routing paired with compact 1-bit-per-step parity trace and HoldGate residual carry for 0.000000 exact round-trip recovery (, Dec 27 2026)",
     "the"),
    ("B10_EVERY_LANE_SUB1",
     "Every-lane interleaved sub-1 rounding lanes: a sub-1 rounding lane with a Y-split placed between every primary lane (... | [Lane] | [Sub-1 Y-Split] | [Lane] | ...) extending the sandwiched triad, with HoldGate exact release of rounding leftovers (parent-relayed upgrade after , Dec 27 2026)",
     "the"),
    ("B10_PRIME_MOBIUS_PACK",
     "Prime-stride bank packing (prime bank counts 17/31/61), multiples-of-4 Mobius mu=0 alignment, and Fibonacci/golden chunk scheduling options for Collatz compress -> cluster-pack -> HoldGate exact release pipeline (parent-relayed upgrade after , Dec 27 2026)",
     "the"),
]

for k, d, own in NEWK:
    if k not in _ex:
        items.append((k, d, own, True)); _ex.add(k)

# Add BUNDLE 11 focus knobs (project -, Dec 27 2026)
NEWK_B11 = [
    ("B11_CONE_ENTRY",
     "3D conical spread-entry fan-out: one logical software front door (universal chip translator front door) feeding an outward-and-forward balanced 3D conical radial spread entry that feeds 3D stacked lane clusters directly, replacing flat 90-degree left/right T-junction bus distribution (-, Dec 27 2026)",
     "the"),
    ("B11_3D_HEX_CUBE_STACK",
     "Digital and physical 3D stacked lane clusters shaped as cube or hex or hollow with door pairings, software digital side stacked for near instant transfers via local cache and register handoff, physical stacking via solid hardware HBM stacking methods or optical-crystal all-in-one core with bonded silicon (-, Dec 27 2026)",
     "the"),
    ("B11_CERAMIC_THERMAL_FRAME",
     "Thin ceramic thermal and structural interposer frame around pure silicon logic dies, high-ceramic or ceramic-composite mix with silicon that handles heat well and conducts, cheaper stronger piece framing 3D stacked compute (-, Dec 27 2026)",
     "the"),
    ("B11_HG_RAPID_EXIT",
     "Multi-door exit bay: many exit doors since all the lanes,  rapid fire outputs or throughput, HoldGate above many exits then rapid fire (-, Dec 27 2026)",
     "the"),
]
for k, d, own in NEWK_B11:
    if k not in _ex:
        items.append((k, d, own, True)); _ex.add(k)

ALL = items + pubitems
n = len(ALL)
ids = [x[0] for x in ALL]
ispriv = np.array([
    ("SECRET" in x[0].upper or "SEAL" in x[0].upper or "NUC" in x[0].upper
     or x[0] in {f"INV{r:03d}" for r in (SEALROWS | TSROWS)})
    for x in ALL
])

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
conc_old, max_share_old = step4_scorer.top10_concentration(S_OLD)
conc_new, max_share_new = step4_scorer.top10_concentration(S)
top10_idx = np.argpartition(-TW, 10, axis=1)[:, :10]
hc = collections.Counter(top10_idx.ravel)
top_hubs = [(ids[i], round(c / n, 4)) for i, c in hc.most_common(10)]

words_base = step4_loader.load
dec27_supp = os.path.join(RUN, "backups", "DEC27-BUNDLE10-WORDS-SUPPLEMENT-PRIVATE.txt")
b11_supp = os.path.join(RUN, "DEC27-BUNDLE11-WORDS-SUPPLEMENT-PRIVATE.txt")
dec27_msgs = set(re.findall(r"t\d+u", open(dec27_supp, encoding="utf-8").read)) | set("t" + m for m in re.findall(r"\[t(\d+u)", open(b11_supp, encoding="utf-8").read))
messages_total = len(words_base) + len(dec27_msgs)

ix = {k: i for i, k in enumerate(ids)}
syl = {k for k in ids if "SYL" in k.upper or "syl" "drun" in ALL[ix[k]][1].lower}
has_hsylctl1 = "HSYLCTL1" in ix

focus_keys = [k for k, _, _ in NEWK_B11] + [k for k, _, _ in NEWK]
focus_top = {}
low_ranked = []
excluded_pairs = []

for fk in focus_keys:
    fi = ix[fk]
    row = TW[fi]
    order = np.argsort(-row)
    open_partners = []
    for j in order:
        if j == fi: continue
        pj = ids[j]
        sc = float(row[j])
        if pj in syl or ispriv[j]:
            if len(excluded_pairs) < 40 and sc > 0.0:
                excluded_pairs.append({"a": fk, "b": pj, "score": round(sc, 4), "b_desc": ALL[j][1][:140]})
            continue
        if len(open_partners) < 8:
            open_partners.append({"id": pj, "score": round(sc, 4), "desc": ALL[j][1][:160]})
    # Also capture bottom 3 tested pairs for SKIPPED-AND-LOW-RANKED
    for j in order[-3:]:
        if j == fi or ids[j] in syl or ispriv[j]: continue
        low_ranked.append({"a": fk, "b": ids[j], "score": round(float(row[j]), 4), "b_desc": ALL[j][1][:120]})
    focus_top[fk] = open_partners

res = {
    "total_items": n,
    "pairs_evaluated": n * (n - 1),
    "messages_checked": messages_total,
    "control_layer_registry_flag": has_hsylctl1,
    "top10_concentration_old": round(float(conc_old), 4),
    "top10_concentration_new": round(float(conc_new), 4),
    "max_hub_share_old": round(float(max_share_old), 4),
    "max_hub_share_new": round(float(max_share_new), 4),
    "top_hubs": top_hubs,
    "focus_top_open": focus_top,
    "low_ranked_sample": low_ranked[:15],
    "excluded_private_or_control_pairs_count": len(excluded_pairs),
}
out_json = os.path.join(R, "COMBINE-RESULTS.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(res, f, indent=2)
os.chmod(out_json, 0o600)
print(f"Step 4 Combine Complete: items={n}, pairs={n*(n-1)}, msgs={messages_total}")
print(f"top10_concentration: old={conc_old:.4f} -> new={conc_new:.4f} | max_hub_share: old={max_share_old:.4f} -> new={max_share_new:.4f}")
for fk, plist in focus_top.items:
    print(f"  {fk} top-3 open:", [(p["id"], p["score"]) for p in plist[:3]])
