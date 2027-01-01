#!/usr/bin/env python3
"""Private All-vs-All Step 4 Combine (INCLUDING Secrets, Sealed, Trade-Secret, Nuclear & Control-Layer Inventory)
for Part V (Bundle 11 wave folded into MYSTERIUM-BUNDLE-10 Part V), Dec 27, 2026 ().

STRICTLY PRIVATE OUTPUTS (mode 600):
  /workspace/legal/bundle-11-3d-conical-stack-2026-12-27/STEP4-ALL-VS-ALL-WITH-SECRETS-PRIVATE.md
  /workspace/legal/bundle-11-3d-conical-stack-2026-12-27/STEP4-ALL-VS-ALL-WITH-SECRETS-PRIVATE.json
"""
import os, sys, re, json, collections, datetime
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

NEWK_B10 = [
    ("B10_HG_CARRY", "HoldGate dynamic scale-down/boost with fused multiply-add streaming lanes, independent per-lane T=1 digital residual carry buckets, exact end flush and early-exit gate rescaling, paired with compatibility-bridging GPU software platform 64/205,094 (-, Dec 26 2026)", "the"),
    ("B10_3D_CUBE", "3D compute cube ('movie cube') X-lane by Y-toll-step by Z-precision-layer mapping reducing Manhattan hop distance and wire energy vs flat 2D grid, with optional bonded-silicon-edge optical-crystal HoldGate co-design (, Dec 26 2026)", "the"),
    ("B10_CER_HEX", "Ceramic-hex (r=10 mm, 20 mm width) pre-mounted braided carrier-sheet outer skin over roll-packed braided basalt/silica tube + resin + closed-cell foam varying core and thin ductile mild-steel (1-1.5 mm A36) or marine-aluminum (1.5-2 mm 5083) backing for curved marine hulls, EV battery pans, and fire/impact-resistant compute enclosures with optional GEM/HyperID tie-in (Dec 26 2026)", "the"),
    ("B10_OVF_LANE", "Power-gated congestion-triggered overflow shoulder lane (straight multi-lane road with segmented outward-widening shoulder lanes activated strictly on queue high-watermark jam and power-gated off at low watermark, ) coupled to HoldGate streaming tensor lanes ( + )", "the"),
    ("B10_HYB_OPT_SI", "Hybrid optical-crystal core with bonded-silicon-edge HoldGate register flush and per-lane T=1 carry bucket co-design for low-bit streaming tensor compute (, Dec 26 2026)", "the"),
    ("B10_SANDWICH_SUB1", "Sandwiched heterogeneous lane triad [Fast 1x/2x] | [Sub-1 Fractional] | [Wide 512b+] with Y-split router and HoldGate at split and/or doubled at merge, using shift/add/multiply-only sub-1 boosting with zero hardware division (-, Dec 27 2026)", "the"),
    ("B10_INROAD_SWITCH", "In-road sensor whole-lane dynamic switching fabric ('toll built into the road like a sensor') reading leading zeros/magnitude/exponent directly on the wire to flip entire lane width/mode in 1 cycle with zero tollbooth stall (, Dec 27 2026)", "the"),
    ("B10_INV_PATH_BAL", "Inverse path-length balancing across heterogeneous compute lanes where wider 512-bit/1024-bit lanes take shortest physical routing paths and super-fast narrow 1x/2x lanes take longer paths to align arrival skew and cut wire energy (, Dec 27 2026)", "the"),
    ("B10_COLLATZ_FOLD", "Collatz-guided chunked 8-bit/16-bit prefix lookup table scale-folding hardware pipeline on compute lanes and GPU/tensor interconnect bus for 512-bit+ wide words and sub-1 fractional streams using shift/add/multiply routing paired with compact 1-bit-per-step parity trace and HoldGate residual carry for 0.000000 exact round-trip recovery (, Dec 27 2026)", "the"),
    ("B10_EVERY_LANE_SUB1", "Every-lane interleaved sub-1 rounding lanes: a sub-1 rounding lane with a Y-split placed between every primary lane (... | [Lane] | [Sub-1 Y-Split] | [Lane] | ...) extending the sandwiched triad, with HoldGate exact release of rounding leftovers (Dec 27 2026)", "the"),
    ("B10_PRIME_MOBIUS_PACK", "Prime-stride bank packing (prime bank counts 17/31/61), multiples-of-4 Mobius mu=0 alignment, and Fibonacci/golden chunk scheduling options for Collatz compress -> cluster-pack -> HoldGate exact release pipeline (Dec 27 2026)", "the"),
]
for k, d, own in NEWK_B10:
    if k not in _ex:
        items.append((k, d, own, True)); _ex.add(k)

NEWK_PART5 = [
    ("P5_CONE_ENTRY", "3D conical spread-entry fan-out: one logical software front door feeding an outward-and-forward balanced 3D conical radial spread entry directly into 3D stacked lane clusters, replacing flat 90-degree T-junction bus distribution (-, Dec 27 2026)", "the"),
    ("P5_3D_XHUB_OMNI", "Scaled 2-level 3D intersecting-X omnidirectional hub: flat 45-degree X-plane intersected at 90 degrees by upright orthogonal X-planes (2-plane 8-direction or 3-plane 12-direction diagonal exits), scaling to 2-level hierarchy cutting hub spokes from 128 to 8 and beating full H-tree energy by 28.7%-29.8% at 0.0 ps skew (-, Dec 27 2026)", "the"),
    ("P5_ENDPOINT_VIA_LAND", "Endpoint-column vertical via landing architecture for 3D intersecting-X hubs and conical stacks: landing vertical TSV/interposer vias at destination endpoint columns rather than cramming them at hub center keepout (preventing 256-via vs 78-site overflow) with diagonal-capable routing layers ( sim discovery, Dec 27 2026)", "the"),
    ("P5_W_OVERLAY_SYNC", "W-overlay serpentine delay-matching synchronization (Global W-Overlay for 0.0 ps global skew, or 2-Zone W-Overlay staggered sync waves cutting energy 42.5%-44.2% vs full H-tree) layered atop 3D conical spread and scaled X-hub/mini-H-tree local hubs (, Dec 27 2026)", "the"),
    ("P5_ROUTING_SHAPE_LIB", "Modular geometric routing library {X, H, W, Y, K, V, F, E, D, P} inside a 3D conical stack: X/H zero-skew hubs, V forward cone slices, K straight trunk with angled sub-1/wide side taps, Y 120-degree hex splits, F/E multi-tap parallel combs, W delay matchers, and D/P bypass loops (, Dec 27 2026)", "the"),
    ("P5_DP_FAULT_BYPASS", "Power-gated D (dual-path ring) and P (stem + return loop) fault-bypass and thermal-avoidance retry loops dormant during normal traffic (+0.5% delay, ~1% energy) and gated on upon fault/stall/hotspot, lifting 1-2 faulted lane delivery from 96.84%-98.64% to 99.99%-100.0% and cutting overheated wait from 27.65 to 4.15 cycles (, Dec 27 2026)", "the"),
    ("P5_MORPHING_UNIV_EXIT", "Zero-cycle lookahead morphing universal hub exits: fine-grained narrow micro-slices at every branch/hub exit dynamically ganged via local pass-gate switches using 1-cycle-ahead packet header / HoldGate tag pre-switching, delivering 98.47% bits, -34.5% wait (49.0 vs 74.9 cycles), -19.0% powered slice-cycles (0.810x vs 1.000x fixed), avoiding 1-cycle regroup stall collapse to 68.91% (, Dec 27 2026)", "the"),
    ("P5_HOLLOW_HEX_STACK", "Solid and hollow-hex (and cube) 3D stacked lane clusters with explicit door-to-door pairings, digital software-side local cache/register handoff and physical HBM-style stacked silicon or optical-crystal core with bonded silicon edge (-, Dec 27 2026)", "the"),
    ("P5_CERAMIC_EDGE_FRAME", "Thin ceramic (AlN, SiC, Si3N4, or ceramic-silicon composite) side/edge thermal and structural interposer frame surrounding pure silicon logic dies in a 3D stacked compute module for heat spreading, CTE control, and mechanical rigidity (-, Dec 27 2026)", "the"),
    ("P5_8DOOR_HG_EXIT", "8-door HoldGate rapid-fire exit bay: multiple parallel lane exit doors fenced by synchronized HoldGates capable of rapid-fire burst output release or unified wide-door aggregation (-, Dec 27 2026)", "the"),
]

NEWK_PART6 = [
    ("P6_DECOY_BAIT_DOORS", "Hardware and software decoy/bait doors, canary lanes, decoy ports, and tarpits with zero legitimate traffic and allow-listed normal paths, rotating/fading to detect probes and bot swarms (, genericized commercial security)", "the"),
    ("P6_ENTRY_EXIT_MARKERS", "High-salience entry and exit integrity/trap markers stamped on inbound and outbound packet/kernel boundaries for fast tamper/anomalous-exit detection (, genericized commercial security)", "the"),
    ("P6_UPSTREAM_HEAVY_TRACE", "Upstream-heavy trace and trail density allocating denser audit/integrity sampling near suspected source hops and lighter sampling downstream to cap overhead (, genericized commercial security)", "the"),
    ("P6_COLLATZ_STATE_GATE", "Remainder-switched generalized Collatz / Conway-style state-transition authentication and tamper-response gate for hardware/firmware challenge-response and moving-target control-flow integrity ()", "the"),
    ("P6_MTD_SLOT_REMAP", "O(1) moving-target memory/lane slot and address remapping per epoch via keyed indirection table with finite anti-exhaustion caps and isolated quarantine intake slot ()", "the"),
    ("P6_HOLDGATE_QUAR_SCRUB", "HoldGate tamper/fault/anomaly quarantine via power-gated D/P bypass loops, zero-cycle lookahead morphing-exit permission/width enforcement, and unneeded-bit bounce-back / zero-leakage register scrubbing ()", "the"),
    ("P6_NATIVE_HYBRID_CUDA", "Unified native CUDA and CUDA-to-TPU/GPU/XPU translated kernel execution bridge dispatching directly into HoldGate per-lane carry engines, sandwiched sub-1/wide lanes, 3D conical spread-entry, scaled X-hub, and morphing exits ()", "the"),
    ("P6_MULTI_DOMAIN_FALLBACK", "Scalable N-plane independent hardware-cut-off runtime fallback architecture (N=2..6+, modeled sweet spot N=3-4) severing via HoldGate isolation gates from host vendor CUDA runtime and primary translated runtime so security/critical workloads always retain a clean fallback plane ()", "the"),
    ("P6_GEM_SILICON_HYBRID", "Gem-Silicon hybrid compute substrates placing thinned active CMOS/SiC/GaN logic chiplets (20-50 um) onto synthetic diamond-core/diamond-on-Si (1800 W/mK), 4H-SiC (420 W/mK), sapphire/SOS, or optical-crystal core with bonded silicon edge + side/top spreader ()", "the"),
    ("P6_ADAPTIVE_STIFF_SUB", "Adaptive-stiffness harden-or-soften flexible-to-rigid chiplet substrates using shape-memory polymer (SMP), dynamic-covalent vitrimer, or TPE + low-melting-point alloy (Field's metal / Ga-In) switchable ribs carrying 25 um thinned rigid silicon/gem-silicon islands linked by serpentine/W-overlay traces ()", "the"),
]

for k, d, own in NEWK_PART5 + NEWK_PART6:
    if k not in _ex:
        items.append((k, d, own, True)); _ex.add(k)

ALL = items + pubitems
n = len(ALL)
ids = [x[0] for x in ALL]
ix = {k: i for i, k in enumerate(ids)}

def classify_item(item_id, desc):
    u = item_id.upper
    dl = desc.lower
    reasons = []
    if "SYL" in u or ("syl" + "drun") in dl:
        reasons.append("SYLDRUN")
    if "NUC" in u or "nuclear" in dl or "fission" in dl or "fusion" in dl or "reactor" in dl or "isotop" in dl:
        reasons.append("NUCLEAR/SENSITIVE")
    if "SECRET" in u or "SEAL" in u or item_id in {f"INV{r:03d}" for r in (SEALROWS | TSROWS)}:
        reasons.append("SECRET/SEALED/TS")
    if reasons:
        return "PRIVATE_SECRET", "+".join(reasons)
    return "CIVILIAN_SAFE", "CIVILIAN"

item_class = {}
item_reason = {}
for k, d, *_ in ALL:
    c, r = classify_item(k, d)
    item_class[k] = c
    item_reason[k] = r

priv_count = sum(1 for c in item_class.values if c == "PRIVATE_SECRET")
civ_count = n - priv_count

sys.path.insert(0, G + "09-new-ideas/run-all-/step4")
from tagfix_t3247u import F as _F47
ALL_TAGGED = [(x[0], x[1] + " | tag-fix : " + _F47[x[0]]) + tuple(x[2:]) if x[0] in _F47 else x for x in ALL]

src = open(G + "09-new-ideas/supermax-step4-/run.py").read
blk = src[src.index("TAG={"):src.index("pairs_total=n*(n-1)")]
sns = {"np": np, "re": re, "ALL": ALL_TAGGED, "n": n}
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
top_hubs = [(ids[i], round(c / n, 4), item_class[ids[i]]) for i, c in hc.most_common(12)]

words_base = step4_loader.load
dec27_supp = os.path.join(RUN, "backups", "DEC27-BUNDLE10-WORDS-SUPPLEMENT-PRIVATE.txt")
b11_supp = os.path.join(RUN, "DEC27-BUNDLE11-WORDS-SUPPLEMENT-PRIVATE.txt")
dec27_msgs = set(re.findall(r"t\d+u", open(dec27_supp, encoding="utf-8").read)) | set("t" + m for m in re.findall(r"\[t(\d+u)", open(b11_supp, encoding="utf-8").read))
messages_total = len(words_base) + len(dec27_msgs)

p5_keys = [k for k, _, _ in NEWK_PART6]
b10_keys = [k for k, _, _ in NEWK_B10 + NEWK_PART5]

part5_x_part5 = []
for i_a, ka in enumerate(p5_keys):
    for kb in p5_keys[i_a + 1:]:
        sc = float(TW[ix[ka], ix[kb]])
        part5_x_part5.append({"a": ka, "b": kb, "score": round(sc, 4), "tag": "CIVILIAN-SAFE (carry into Bundle 10 Part VI)"})
part5_x_part5.sort(key=lambda r: -r["score"])

part5_x_b10 = []
for ka in p5_keys:
    for kb in b10_keys:
        sc = float(TW[ix[ka], ix[kb]])
        part5_x_b10.append({"a": ka, "b": kb, "score": round(sc, 4), "tag": "CIVILIAN-SAFE (carry into Bundle 10 Part VI)"})
part5_x_b10.sort(key=lambda r: -r["score"])

per_item_civilian = {}
per_item_private = {}
all_priv_pairs = []

for ka in p5_keys:
    ia = ix[ka]
    row = TW[ia]
    order = np.argsort(-row)
    civ_list = []
    priv_list = []
    for j in order:
        if j == ia: continue
        kb = ids[j]
        sc = float(row[j])
        if item_class[kb] == "CIVILIAN_SAFE":
            if len(civ_list) < 10:
                civ_list.append({
                    "partner": kb, "score": round(sc, 4),
                    "tag": "CIVILIAN-SAFE (carry into Bundle 10 Part VI)",
                    "desc": ALL[j][1][:160]
                })
        else:
            if len(priv_list) < 10:
                entry = {
                    "a": ka, "partner": kb, "score": round(sc, 4),
                    "category": item_reason[kb],
                    "tag": "SECRET / SEALED / SYLDRUN (KEEP STRICTLY PRIVATE - EXCLUDED FROM USPTO BUNDLE 10)",
                    "desc": ALL[j][1][:160]
                }
                priv_list.append(entry)
                all_priv_pairs.append(entry)
    per_item_civilian[ka] = civ_list
    per_item_private[ka] = priv_list

all_priv_pairs.sort(key=lambda r: -r["score"])

hsyl_vs_p5 = []
if "HSYLCTL1" in ix:
    hi = ix["HSYLCTL1"]
    for ka in p5_keys:
        hsyl_vs_p5.append({
            "a": ka, "b": "HSYLCTL1", "score": round(float(TW[ix[ka], hi]), 4),
            "tag": "SECRET / SEALED / SYLDRUN (KEEP STRICTLY PRIVATE - EXCLUDED FROM USPTO BUNDLE 10)"
        })
    hsyl_vs_p5.sort(key=lambda r: -r["score"])

result = {
    "generated_at": datetime.datetime.now.strftime("%Y-%m-%d %H:%M:%S PT"),
    "scope": "FULL ALL-VS-ALL STEP 4 INCLUDING SECRETS / SEALED / TRADE-SECRETS / NUCLEAR / SYLDRUN",
    "total_items": n,
    "civilian_items": civ_count,
    "private_secret_items": priv_count,
    "pairs_evaluated": n * (n - 1),
    "messages_checked": messages_total,
    "hsylctl1_present": "HSYLCTL1" in ix,
    "top10_concentration_old": round(float(conc_old), 4),
    "top10_concentration_new": round(float(conc_new), 4),
    "max_hub_share_old": round(float(max_share_old), 4),
    "max_hub_share_new": round(float(max_share_new), 4),
    "top_hubs": top_hubs,
    "part5_items": [{"id": k, "desc": d} for k, d, _ in NEWK_PART5],
    "part5_x_part5_top20": part5_x_part5[:20],
    "part5_x_b10_parts1to4_top25": part5_x_b10[:25],
    "per_item_civilian_top10": per_item_civilian,
    "per_item_private_secret_top10": per_item_private,
    "top_private_secret_crossings_overall": all_priv_pairs[:30],
    "hsylctl1_vs_part5": hsyl_vs_p5,
}

out_json = os.path.join(RUN, "STEP4-PART6-ALL-VS-ALL-WITH-SECRETS-PRIVATE.json")
with open(out_json, "w", encoding="utf-8") as f:
    json.dump(result, f, indent=2)
os.chmod(out_json, 0o600)

BT = chr(96)
md = []
md.append("# PRIVATE STEP 4 ALL-VS-ALL COMBINE (INCLUDING SECRETS / SEALED / SYLDRUN)")
md.append(f"**Generated:** {result['generated_at']} | **Classification:** STRICTLY PRIVATE (chmod 600) -- DO NOT UPLOAD TO USPTO")
md.append(f"**Total Inventory:** {BT}{n:,}{BT} items ({BT}{civ_count:,}{BT} civilian + {BT}{priv_count:,}{BT} secret/sealed/trade-secret/nuclear/Syldrun) | **Directed Pairs Evaluated:** {BT}{n*(n-1):,}{BT} | **Messages Checked:** {BT}{messages_total:,}{BT}")
md.append(f"**Hub-Fair Scorer:** top10_concentration {BT}{conc_old:.4f} -> {conc_new:.4f}{BT} | max_hub_share {BT}{max_share_old:.4f} -> {max_share_new:.4f}{BT} | HSYLCTL1 included: {BT}{result['hsylctl1_present']}{BT}")
md.append("")
md.append("> **MANDATORY SEPARATION RULE:** Every combination below is tagged either **CIVILIAN-SAFE (carry into Bundle 10 Part VI)** or **SECRET / SEALED / SYLDRUN (KEEP STRICTLY PRIVATE - EXCLUDED FROM USPTO BUNDLE 10)**. Per the Dec 20 rule, EVERY civilian-safe winner is carried into Bundle 10 Part VI; ZERO secret/sealed/Syldrun items enter Bundle 10.")
md.append("")
md.append("## 1. Part VI Wave Items Evaluated (10 Knobs)")
for k, d, _ in NEWK_PART6:
    md.append(f"- **{BT}{k}{BT}**: {d}")
md.append("")
md.append("## 2. Part VI x Part VI Top Synergies -- CIVILIAN-SAFE (carry into Bundle 10 Part VI)")
md.append("| Rank | Item A | Item B | Hub-Fair Score | Tag |")
md.append("|---:|---|---|---:|---|")
for idx, r in enumerate(part5_x_part5[:20], 1):
    md.append(f"| {idx} | {BT}{r['a']}{BT} | {BT}{r['b']}{BT} | {BT}{r['score']:.4f}{BT} | {r['tag']} |")
md.append("")
md.append("## 3. Part VI x Bundle 10 Parts I-IV Top Synergies -- CIVILIAN-SAFE (carry into Bundle 10 Part VI)")
md.append("| Rank | Part VI Item | Bundle 10 (Parts I-IV) Item | Hub-Fair Score | Tag |")
md.append("|---:|---|---|---:|---|")
for idx, r in enumerate(part5_x_b10[:25], 1):
    md.append(f"| {idx} | {BT}{r['a']}{BT} | {BT}{r['b']}{BT} | {BT}{r['score']:.4f}{BT} | {r['tag']} |")
md.append("")
md.append("## 4. Part VI x All Civilian Families (Top 5 Partners per Part VI Item) -- CIVILIAN-SAFE (carry into Bundle 10 Part VI)")
for ka in p5_keys:
    md.append(f"### {BT}{ka}{BT} (Civilian-Safe Winners)")
    for p in per_item_civilian[ka][:5]:
        md.append(f"- **{BT}{p['partner']}{BT}** ({BT}{p['score']:.4f}{BT}) -- *{p['tag']}*: {p['desc']}")
md.append("")
md.append("## 5. Part VI x Private / Secret / Sealed / Nuclear / Syldrun Inventory -- KEEP STRICTLY PRIVATE")
md.append("> **STRICTLY EXCLUDED FROM USPTO BUNDLE 10.** Logged here for the private master record only.")
md.append("")
md.append("### 5A. Top 25 Overall Part VI x Private/Secret/Sealed/Syldrun Crossings")
md.append("| Rank | Part VI Item | Private/Secret Partner | Category | Score | Tag |")
md.append("|---:|---|---|---|---:|---|")
for idx, r in enumerate(all_priv_pairs[:25], 1):
    md.append(f"| {idx} | {BT}{r['a']}{BT} | {BT}{r['partner']}{BT} | {BT}{r['category']}{BT} | {BT}{r['score']:.4f}{BT} | {r['tag']} |")
md.append("")
md.append("### 5B. Standing Control-Layer Rule (HSYLCTL1 x Part VI) -- Private Only")
md.append("| Part VI Item | Control Knob | Score | Notes | Tag |")
md.append("|---|---|---:|---|---|")
for r in hsyl_vs_p5:
    md.append(f"| {BT}{r['a']}{BT} | {BT}{r['b']}{BT} | {BT}{r['score']:.4f}{BT} | Software utilization/thermal/fault-gating scheduler only (no invented TB/s) | {r['tag']} |")
md.append("")
md.append("### 5C. Per-Item Top 3 Private/Secret/Sealed Partners (Private Archive Only)")
for ka in p5_keys:
    md.append(f"#### {BT}{ka}{BT} (Private/Secret Crossings -- Excluded from Filing)")
    for p in per_item_private[ka][:3]:
        md.append(f"- **{BT}{p['partner']}{BT}** [{BT}{p['category']}{BT}] ({BT}{p['score']:.4f}{BT}): {p['desc']}")

out_md = os.path.join(RUN, "STEP4-PART6-ALL-VS-ALL-WITH-SECRETS-PRIVATE.md")
with open(out_md, "w", encoding="utf-8") as f:
    f.write("\n".join(md) + "\n")
os.chmod(out_md, 0o600)

print(f"DONE: items={n} (civ={civ_count}, priv={priv_count}), pairs={n*(n-1):,}, msgs={messages_total:,}")
print(f"top10_conc: {conc_old:.4f} -> {conc_new:.4f} | max_hub: {max_share_old:.4f} -> {max_share_new:.4f}")
print("TOP 5 PartVI x PartVI:", [(r["a"], r["b"], r["score"]) for r in part5_x_part5[:5]])
print("TOP 5 PartVI x B10(I-IV):", [(r["a"], r["b"], r["score"]) for r in part5_x_b10[:5]])
print("TOP 5 PartVI x Private/Secret:", [(r["a"], r["partner"], r["category"], r["score"]) for r in all_priv_pairs[:5]])
print("HSYLCTL1 x PartVI top 3:", [(r["a"], r["score"]) for r in hsyl_vs_p5[:3]])
print("Total private/secret top crossings logged:", len(all_priv_pairs))