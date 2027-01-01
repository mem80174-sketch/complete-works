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


NEWK_EXTRA = [
    ("P6_SUBLEVEL_UNDERLANE", "Sub-level rounding underlanes: narrow sub-1 fractional and rounding lanes dropped through compact vertical stepped-via or tapered drop-ducts onto a dedicated sub-level rounding plane beneath every fast and wide lane in all directions, removing sideways rounding lanes from the main highway (, )", "the"),
    ("P7_SYL_MULTICUDA_FALLBACK", "Standalone non-secret multi-CUDA scalable N-plane independent cut-off fallback severed by a hardware HoldGate isolation bar, with direct native CUDA and hybrid translated CUDA paths (Part VII)", "the"),
    ("P7_SYL_CONTROL_LAYER", "Standalone non-secret control-layer scheduler orchestrating thermal and cooling scheduling, fault quarantine, zero-cycle lookahead lane morphing, and HoldGate synchronization (Part VII)", "the"),
    ("P7_SYL_BIDIR_TRACE_CLONES", "Standalone non-secret bidirectional upstream and downstream adaptive audit trace density with owner-perimeter defensive clones, shadow-mirror instances, sentinel bots, and decoy replicas confined to the owner boundary (Part VII, )", "the"),
    ("B10_NEGEXP_SCALE", "Tiny signed negative-exponent multiplicative scaling: giant magnitudes transported as compact signed mantissas in (-1, 1) paired with an arbitrary configurable large negative scale exponent (2^-512, -1024, -4096, -65536 or smaller, configurable E-bit exponent field), exponent addition and sign-parity tracking on narrow-lane multiplication, scale-exponent counter renormalization preventing underflow, rare aligned additions through sub-level rounding underlanes, and a single exact scale-up inflate-on-exit multiply at the HoldGate exit (, , )", "the"),
]
for k, d, own in NEWK_EXTRA:
    if k not in _ex:
        items.append((k, d, own, True)); _ex.add(k)

NEWK_3TIER = [
    ("B10_TIER1_CU_GEM_LOCAL", "Tier 1 micron local hops: microscopic copper wires with Gem-Silicon or high-thermal-conductivity hybrid substrates and cladding, copper kept as the conductor where wires are still needed, used below the crossover distance where copper beats optical emitter/detector overhead (, )", "the"),
    ("B10_TIER2_LASER_PRISM_OPT", "Tier 2 medium and long hops of millimeters and beyond: laser prism crystal optical waveguides replacing wide copper runs, with WDM wavelength stacking, emitter/detector EO/OE conversion energy counted, paired with negative-exponent compact payloads and exit Flashpoints ()", "the"),
    ("B10_TIER3_WAVE_HOP_PAST", "Tier 3 selective obstacle hop-past: wireless EM, mmWave, or THz links for broadcast, synchronization, and congestion or fault bypass, plus micron-scale acoustic or vibration waves scoped to local thermal and tamper sensing and alert paths ()", "the"),
    ("B10_3TIER_CUDA_SECURITY", "Three-tier hybrid interconnect integrated with CUDA, replacement CUDA, and security: scheduling and physical channel-domain isolation across copper-hybrid, optical prism-crystal, and wireless EM hop-past channels, with N-plane cut-off fallback and unused-return recapture ()", "the"),
]
NEWK_PREV = [
    ("B10_TAPER_ROOT_VEIN", "Tapered tree, root, and vein all-direction spreading with Murray-law-style tapering widths for power, cooling, and compact-mantissa data fan-out ()", "the"),
    ("B10_UNEQUAL_DIRECT_EXIT", "Unequal-length direct-to-exit paths enabled by negative-exponent compact transit, HoldGate synchronization, gated D/P capillary cross-links ()", "the"),
    ("B10_FLASHPOINT_EXIT", "Flashpoint converters at the exit pad or pin or staged mid-path converting tiny negative-exponent values into large positive outputs ()", "the"),
]
for k, d, own in NEWK_PREV:
    if k not in _ex:
        items.append((k, d, own, True)); _ex.add(k)

for k, d, own in NEWK_3TIER:
    if k not in _ex:
        items.append((k, d, own, True)); _ex.add(k)

NEWK_WRAP = [
    ("B10_CRYSTAL_WRAP_RACK", "Crystal wrapping or embedding of the full rack-level build chain inside a crystal or optical-hybrid shell providing physical, optical, electromagnetic, and thermal-path containment to close security gaps ()", "the"),
    ("B10_PATHCUT_NEUTRALIZE", "Physical hardware path-cut switches across copper, optical, and RF channels with four owner-perimeter signal modes: reflect, divert, absorb by energy absorption, and counter-phase neutralize plus hardware path-cut lock of contaminated signals ()", "the"),
    ("P7_SSC_MULTIKEY_STREAMS", "SSC non-secret redundant multi-key upstream and downstream streams and multiple door copy keys to always get in and out, able to cut the hardware path itself and lock contaminated AI, bot, or hacker signals on owner-perimeter hardware by energy absorption or path cut ()", "the"),
]
for k, d, own in NEWK_WRAP:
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



PARTS = {
 "I": ["B10_HG_CARRY", "B10_3D_CUBE", "B10_HYB_OPT_SI"],
 "II": ["B10_CER_HEX"],
 "III": ["B10_OVF_LANE"],
 "IV": ["B10_SANDWICH_SUB1", "B10_INROAD_SWITCH", "B10_INV_PATH_BAL", "B10_COLLATZ_FOLD", "B10_EVERY_LANE_SUB1", "B10_PRIME_MOBIUS_PACK"],
 "V": [k for k, _, _ in NEWK_PART5],
 "VI": [k for k, _, _ in NEWK_PART6] + ["P6_SUBLEVEL_UNDERLANE", "B10_NEGEXP_SCALE", "B10_TAPER_ROOT_VEIN", "B10_UNEQUAL_DIRECT_EXIT", "B10_FLASHPOINT_EXIT"] + [k for k, _, _ in NEWK_3TIER],
 "VII": ["P7_SYL_MULTICUDA_FALLBACK", "P7_SYL_CONTROL_LAYER", "P7_SYL_BIDIR_TRACE_CLONES"],
}
NEWS = [k for k, _, _ in NEWK_WRAP]
results = {}
for NEW in NEWS:
    iN = ix[NEW]
    by_part = {}
    for p, ks in PARTS.items:
        rows = [{"partner": k, "score": round(float(TW[iN, ix[k]]), 4), "class": item_class[k]} for k in ks if k in ix]
        rows.sort(key=lambda r: -r["score"])
        by_part[p] = rows
    cross = [{"partner": k, "score": round(float(TW[iN, ix[k]]), 4)} for k in NEWS + ["B10_NEGEXP_SCALE", "B10_FLASHPOINT_EXIT"] + [k for k, _, _ in NEWK_3TIER] if k != NEW]
    row = TW[iN]
    order = np.argsort(-row)
    civ, priv = [], []
    for j in order:
        if j == iN: continue
        kb = ids[j]
        e = {"partner": kb, "score": round(float(row[j]), 4), "class": item_class[kb], "category": item_reason[kb], "desc": ALL[j][1][:150]}
        if item_class[kb] == "CIVILIAN_SAFE":
            if len(civ) < 12: civ.append(e)
        else:
            if len(priv) < 8: priv.append(e)
        if len(civ) >= 12 and len(priv) >= 8: break
    hs = round(float(TW[iN, ix["HSYLCTL1"]]), 4) if "HSYLCTL1" in ix else None
    results[NEW] = {"by_part": by_part, "cross_new": cross, "top_civilian_partners": civ, "top_private_partners_PRIVATE": priv, "HSYLCTL1_private": hs}
res = {"generated_at": datetime.datetime.now.strftime("%Y-%m-%d %H:%M:%S PT"),
 "scope": "Max-loop Step 4 all-vs-all including secrets for crystal-wrap rack enclosure, multi-key streams, and hardware path-cut neutralization (), PRIVATE",
 "total_items": n, "civilian_items": civ_count, "private_secret_items": priv_count, "pairs_evaluated": n*(n-1),
 "messages_checked": messages_total,
 "top10_concentration_old": round(float(conc_old), 4), "top10_concentration_new": round(float(conc_new), 4),
 "max_hub_share_old": round(float(max_share_old), 4), "max_hub_share_new": round(float(max_share_new), 4),
 "top_hubs": top_hubs, "hsylctl1_present": "HSYLCTL1" in ix, "results": results}
out = os.path.join(RUN, "STEP4-CRYSTAL-WRAP-PATHCUT-MAXLOOPS-PRIVATE.json")
json.dump(res, open(out, "w"), indent=1); os.chmod(out, 0o600)
md = ["# PRIVATE STEP 4 MAX-LOOP ALL-VS-ALL (INCLUDING SECRETS): CRYSTAL-WRAP RACK ENCLOSURE + MULTI-KEY STREAMS + HARDWARE PATH-CUT NEUTRALIZATION ()",
 f"Generated {res['generated_at']} PT. STRICTLY PRIVATE (mode 600). DO NOT UPLOAD TO USPTO.",
 f"Items {n} ({civ_count} civilian + {priv_count} private/secret) | directed pairs {n*(n-1):,} | messages {messages_total}",
 f"Hub-fair scorer: top10_concentration {conc_old:.4f} -> {conc_new:.4f} | max_hub_share {max_share_old:.4f} -> {max_share_new:.4f} | HSYLCTL1 present: {res['hsylctl1_present']}",
 "Top hubs: " + ", ".join(f"{h[0]} {h[1]} ({h[2]})" for h in top_hubs), ""]
for NEW in NEWS:
    R_ = results[NEW]
    md.append(f"## {NEW}")
    md.append("Cross among new knobs: " + ", ".join(f"{c['partner']} {c['score']:.4f}" for c in R_["cross_new"]))
    for p, rows in R_["by_part"].items:
        md.append(f"- Part {p}: " + "; ".join(f"{r['partner']} {r['score']:.4f}" + (" [classified private by ID rule]" if r['class'] != "CIVILIAN_SAFE" else "") for r in rows))
    md.append("- Top civilian partners overall: " + "; ".join(f"{r['partner']} {r['score']:.4f}" for r in R_["top_civilian_partners"][:8]))
    md.append("- Top private/secret partners (PRIVATE ONLY, excluded from USPTO): " + "; ".join(f"{r['partner']} [{r['category']}] {r['score']:.4f}" for r in R_["top_private_partners_PRIVATE"]))
    md.append(f"- HSYLCTL1 control-layer (standing, private utilization scheduling only): {R_['HSYLCTL1_private']}")
    md.append("")
outm = os.path.join(RUN, "STEP4-CRYSTAL-WRAP-PATHCUT-MAXLOOPS-PRIVATE.md")
open(outm, "w").write("\n".join(md) + "\n"); os.chmod(outm, 0o600)
print("\n".join(md))
