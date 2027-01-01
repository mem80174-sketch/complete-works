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

RUN = "/workspace/legal/bundle-11-rocket-nozzle-skirt-2026-12-27"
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


NEWK_ROCKET = [
    ("B11R_HULL_NOZZLE", "Cluster-fed hull-integrated staged converging-diverging aft expansion nozzle: the ship aft body itself compresses in stages then expands as the nozzle, fed by a compact group cluster of high-pressure methalox combustors so the wide hull is not one high-pressure chamber, with differential throttle vector steering and landing (, )", "the"),
    ("B11R_HEAT_SPREADER_OVERHANG", "Top overhang heat spreader that can be fitted lower, letting the vehicle get closer to the ground, using rounded belly-entry shapes ()", "the"),
    ("B11R_MODERATE_WAIST", "Moderate waist taper, lower but not too low, avoiding a deep pinch that may be unstable and risks breaking, with the new mats and cooling tech ()", "the"),
    ("B11R_LAMPSHADE_SKIRT", "Slide-down throw-away cheap covers, , adding bulk on reentry over thinner places ()", "the"),
    ("B11R_TWIST_SHELL_PURGE", "Cheap outer shell , twist-layered like chevrons, cones, rounded shapes, or free-form, with overlapping seal and positive purge needed in case of anything ()", "the"),
]
for k, d, own in NEWK_ROCKET:
    if k not in _ex:
        items.append((k, d, own, True)); _ex.add(k)


NEWK_POD = [
    ("B11R_PUSH_TWIST_INTERLOCK", "Modular cylinder detach using a  a bottle or T block teeth,  latch tech, or just latch tech for quick separation and connection; caret chevron better than T 90 angles; rounded and flat light bulb or block bulb brick-building lugs ()", "the"),
    ("B11R_QUICK_DROP_PODS", "Cylinder sections as quick drop pods, any fitting, extra safety pod or cylinder that is the whole or partial disk pod section, fuel pod, construction, cargo ()", "the"),
    ("B11R_POD_INTERIORS", "Drop pod  ()", "the"),
    ("B11P3_ORBITAL_DROP_POD", "Orbital-to-surface self-landing modular cylindrical drop pods (quick drops become quick stops): pressure-sealed fuselage sections detached on Mars or lunar orbit via twist-interlock/latch ring, carrying deployable entry heat shield/aero-decelerator and terminal retro-propulsion thrusters so the mothership stays in orbit without burning ascent propellant on every drop; supports tanker, mining, ISRU, habitat, and supply runs.", "2026-12-27 -"),
    ("B11P3_MINI_SELF_LEVEL_LEGS", "Scaled-down mini deployable self-leveling landing legs stowed around the lower rim of each cylindrical drop pod, with telescoping/articulated struts, crush shock absorbers, and pivoting footpads to self-level pre-stocked habitat/cargo/escape pods on uneven Martian or lunar regolith without a prepared pad.", "2026-12-27 -"),
    ("B11P3_SURVIVAL_LOADOUT", "Mission-swappable survival and emergency escape pod loadout stocking for pressure-sealed cylindrical drop pods: food rations, potable water, EVA/pressure suits, medical/trauma gear, repair tools, surface-to-orbit comms, and swappable habitat/mining/power racks.", "2026-12-27 , "),
    ("B11P3_THIRD_EGRESS_ARCH", "Swept-in unfiled #452 Conversion Addendum (-, Dec 22, 2026): dedicated lighter non-load-bearing 3rd crew-egress and service arch paired with two 180-degree opposing primary load-bearing planetary catch arches, aligned with the ~30-35 m spacecraft crew airlock for a dedicated crew jetway, elevator/stairs, umbilical tower, and redundant second egress path exploiting 0.165g lunar and 0.38g Martian gravity.", "2026-12-22 -; swept 2026-12-27 "),
]
for k, d, own in NEWK_POD:
    if k not in _ex:
        items.append((k, d, own, True)); _ex.add(k)

NEWK_RAD = [
    ("HRADSTACK26", "Layered graded-Z tungsten / boron-10 / hydrogen-rich radiation and heat shielding stack, civilian commercial space and orbital use (, , )", "the"),
    ("HRADPIANO26", "Lanthanide piano-key trace doping of graded radiation shielding, civilian (, )", "the"),
    ("HRADPEEN26", "Noble-gas ion-peening and seeded ceramic densification for radiation and thermal shielding tiles ()", "the"),
    ("HRADTHERM26", "High-temperature refractory radiation and heat shielding tiers C/M/P, civilian dual use (, )", "the"),
]
for k, d, own in NEWK_RAD:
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
dec27_supp = "/workspace/legal/bundle-11-3d-conical-stack-2026-12-27/backups/DEC27-BUNDLE10-WORDS-SUPPLEMENT-PRIVATE.txt"
b11_supp = "/workspace/legal/bundle-11-3d-conical-stack-2026-12-27/DEC27-BUNDLE11-WORDS-SUPPLEMENT-PRIVATE.txt"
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

NEWS = [k for k, _, _ in NEWK_ROCKET] + [k for k, _, _ in NEWK_POD]

FAMILIES = {
 "engine": re.compile(r"\b(engine|nozzle|rocket|propuls|thruster|combust)\w*", re.I),
 "battery": re.compile(r"batter|supercap|fuel cell|energy storage", re.I),
 "fuel": re.compile(r"\bfuels?\b|methalox|propellant", re.I),
 "radiation": re.compile(r"radiat|graded-z|boron-10|shielding", re.I),
 "thermal_cooling": re.compile(r"cool|thermal|heat spread|heat shield", re.I),
 "materials": re.compile(r"material|ceramic|\bmats\b|basalt|silica", re.I),
 "aerospace": re.compile(r"starship|re-?entry|spacecraft|mars|lunar|aero|catch-cradle|orbit", re.I),
}

def family_of(kid, desc):
    hits = [name for name, rx in FAMILIES.items if rx.search(desc) or rx.search(kid)]
    return hits

results = {}
family_hits = {}
for NEW in NEWS:
    iN = ix[NEW]
    row = TW[iN]
    order = np.argsort(-row)
    civ, priv = [], []
    fam = {name: [] for name in FAMILIES}
    for j in order:
        if j == iN:
            continue
        kb = ids[j]
        desc = ALL[j][1]
        e = {"partner": kb, "score": round(float(row[j]), 4), "class": item_class[kb], "category": item_reason[kb], "desc": desc[:180], "families": family_of(kb, desc)}
        if item_class[kb] == "CIVILIAN_SAFE":
            if len(civ) < 20:
                civ.append(e)
            for name in e["families"]:
                if len(fam[name]) < 8:
                    fam[name].append({"partner": kb, "score": e["score"], "desc": e["desc"]})
        else:
            if len(priv) < 10:
                priv.append(e)
    cross = [{"partner": k, "score": round(float(TW[iN, ix[k]]), 4)} for k in NEWS if k != NEW]
    rad = []
    for k in [x[0] for x in NEWK_RAD]:
        if k in ix:
            rad.append({"partner": k, "score": round(float(TW[iN, ix[k]]), 4), "class": item_class[k]})
    hs = round(float(TW[iN, ix["HSYLCTL1"]]), 4) if "HSYLCTL1" in ix else None
    results[NEW] = {
        "cross_new": cross,
        "top_civilian_partners": civ,
        "top_private_partners_PRIVATE": priv,
        "civilian_family_partners": fam,
        "radiation_knobs": rad,
        "HSYLCTL1_private": hs,
    }

# family coverage counts across whole catalog
fam_counts = {}
for name, rx in FAMILIES.items:
    civ_n = priv_n = 0
    for k, d, *_ in ALL:
        if rx.search(d) or rx.search(k):
            if item_class[k] == "CIVILIAN_SAFE":
                civ_n += 1
            else:
                priv_n += 1
    fam_counts[name] = {"civilian": civ_n, "private_or_sensitive": priv_n, "total": civ_n + priv_n}

rocket_words = open(os.path.join(RUN, "DEC27-BUNDLE11-ROCKET-WORDS-PRIVATE.txt"), encoding="utf-8").read
rocket_msgs = sorted(set(re.findall(r"t\d+u", rocket_words)))

res = {
 "generated_at": datetime.datetime.now.strftime("%Y-%m-%d %H:%M:%S PT"),
 "scope": "Full all-vs-all Step 4 for Bundle 11 rocket architecture (, , , , ). PRIVATE. Secret/sealed/nuclear crossings isolated.",
 "total_items": n,
 "civilian_items": civ_count,
 "private_secret_items": priv_count,
 "pairs_evaluated": n * (n - 1),
 "messages_checked_prior": messages_total,
 "rocket_message_ids_logged": rocket_msgs,
 "top10_concentration_old": round(float(conc_old), 4),
 "top10_concentration_new": round(float(conc_new), 4),
 "max_hub_share_old": round(float(max_share_old), 4),
 "max_hub_share_new": round(float(max_share_new), 4),
 "top_hubs": top_hubs,
 "hsylctl1_present": "HSYLCTL1" in ix,
 "radiation_knobs_present": {k: (k in ix) for k, _, _ in NEWK_RAD},
 "family_catalog_counts": fam_counts,
 "results": results,
 "note": "Scores are hub-fair combine affinities, not performance predictions. Private partners are listed only in this private file.",
}
out = os.path.join(RUN, "STEP4-BUNDLE11-LANDING-PODS-PRIVATE.json")
json.dump(res, open(out, "w"), indent=1)
os.chmod(out, 0o600)

md = [
 "# PRIVATE STEP 4 FULL ALL-VS-ALL: BUNDLE 11 ROCKET HULL-NOZZLE + LAMPSHADE SKIRT",
 f"Generated {res['generated_at']}. STRICTLY PRIVATE (mode 600). DO NOT UPLOAD.",
 "project : \"\"",
 "project : \"\"",
 f"Items {n} ({civ_count} civilian + {priv_count} private/secret) | directed pairs {n*(n-1):,} | prior messages loaded {messages_total} | rocket ids {', '.join(rocket_msgs)}",
 f"Hub-fair scorer: top10_concentration {conc_old:.4f} -> {conc_new:.4f} | max_hub_share {max_share_old:.4f} -> {max_share_new:.4f} | HSYLCTL1 present: {res['hsylctl1_present']}",
 "Radiation knobs present: " + ", ".join(f"{k}={v}" for k, v in res["radiation_knobs_present"].items),
 "Family catalog counts (description match; an item can sit in more than one family):",
]
for name, c in fam_counts.items:
    md.append(f"- {name}: civilian {c['civilian']}, private/sensitive {c['private_or_sensitive']}, total {c['total']}")
md.append("")
md.append("Top hubs: " + ", ".join(f"{h[0]} {h[1]} ({h[2]})" for h in top_hubs))
md.append("")
for NEW in NEWS:
    R_ = results[NEW]
    md.append(f"## {NEW}")
    md.append("Cross among rocket knobs: " + ", ".join(f"{c['partner']} {c['score']:.4f}" for c in R_["cross_new"]))
    md.append("Radiation knobs: " + ", ".join(f"{c['partner']} {c['score']:.4f}" + (" [private]" if c["class"] != "CIVILIAN_SAFE" else "") for c in R_["radiation_knobs"]))
    md.append("- Top civilian partners: " + "; ".join(f"{r['partner']} {r['score']:.4f}" for r in R_["top_civilian_partners"][:12]))
    for name, rows in R_["civilian_family_partners"].items:
        if rows:
            md.append(f"- Civilian {name}: " + "; ".join(f"{r['partner']} {r['score']:.4f} ({r['desc'][:90]})" for r in rows[:6]))
        else:
            md.append(f"- Civilian {name}: none matched in ranked scan")
    md.append("- Top private/secret partners (PRIVATE ONLY, excluded from civilian summary): " + "; ".join(f"{r['partner']} [{r['category']}] {r['score']:.4f}" for r in R_["top_private_partners_PRIVATE"]))
    md.append(f"- HSYLCTL1 control-layer (standing, private only): {R_['HSYLCTL1_private']}")
    md.append("")
outm = os.path.join(RUN, "STEP4-BUNDLE11-LANDING-PODS-PRIVATE.md")
open(outm, "w").write("\n".join(md) + "\n")
os.chmod(outm, 0o600)
print("items", n, "civ", civ_count, "priv", priv_count, "pairs", n*(n-1))
print("conc", round(float(conc_old),4), "->", round(float(conc_new),4))
print("rad", res["radiation_knobs_present"])
print("families", fam_counts)
for NEW in NEWS:
    R_ = results[NEW]
    print("\n==", NEW)
    print("civ:", "; ".join(f"{r['partner']} {r['score']:.4f}" for r in R_["top_civilian_partners"][:8]))
    print("rad:", R_["radiation_knobs"])
    for name in ("engine", "battery", "fuel", "radiation", "thermal_cooling", "materials", "aerospace"):
        rows = R_["civilian_family_partners"][name]
        print(name, "; ".join(f"{r['partner']} {r['score']:.4f}" for r in rows[:5]))


# Strict family pass: lexical hub-fair scores stay unchanged.
# This pass only filters partner descriptions so radiation-shielding,
# engine, battery and fuel rows are not confused with radiators or loose keyword hits.
CURATED_STRICT = {
    "latch": __import__("re").compile(r"latch|holdgate|snap", __import__("re").I),
    "interlock_connector": __import__("re").compile(r"interlock|connector|dock|coupl|bayonet", __import__("re").I),
    "pod_module": __import__("re").compile(r"\bpods?\b|modular|module section|drop", __import__("re").I),
    "tps_seal_purge": __import__("re").compile(r"thermal protection|heat shield|purge|\bseal\b|TPS", __import__("re").I),

 "radiation_shielding": re.compile(r"radiation[- ]shield|radiation and heat|graded-z|boron-10|ion-peen|radiation hardening|shielding stack|HRAD", re.I),
 "rocket_engine": re.compile(r"rocket|nozzle|raptor|starship.*engine|engine frame|bell nozzle", re.I),
 "battery": re.compile(r"batter", re.I),
 "fuel": re.compile(r"\bfuels?\b|propellant|methalox|fuel cell", re.I),
 "cooling_thermal": re.compile(r"cooling|coolant|heat spread|thermal", re.I),
 "materials": re.compile(r"new mats|ceramic|material", re.I),
}
strict = {}
for NEW in NEWS:
    iN = ix[NEW]
    row = TW[iN]
    strict[NEW] = {}
    for name, rx in CURATED_STRICT.items:
        hits = []
        for j, kb in enumerate(ids):
            if j == iN:
                continue
            if item_class[kb] != "CIVILIAN_SAFE":
                continue
            desc = ALL[j][1]
            if rx.search(desc) or rx.search(kb):
                hits.append((float(row[j]), kb, desc[:160]))
        hits.sort(reverse=True)
        strict[NEW][name] = [{"partner": kb, "score": round(sc, 4), "desc": desc} for sc, kb, desc in hits[:8]]
        strict[NEW][name + "_count"] = len(hits)

res["strict_civilian_families"] = strict
res["lexical_limit"] = "Hub-fair scores use the shared keyword tagger. 'ship' in Starship tags mobility, so marine hull sketches can rank high. Skirt and twist-shell knobs both tag only 'thin', so their raw top lists match. Strict family filters below do not change scores; they only select relevant civilian partners."
json.dump(res, open(out, "w"), indent=1)
os.chmod(out, 0o600)

md2 = ["", "## Strict civilian family filter (scores unchanged; keyword false positives removed)", res["lexical_limit"], ""]
for NEW in NEWS:
    md2.append(f"### {NEW}")
    for name in CURATED_STRICT:
        rows = strict[NEW][name]
        md2.append(f"- {name} ({strict[NEW][name + '_count']} civilian matches): " + "; ".join(f"{r['partner']} {r['score']:.4f} — {r['desc'][:110]}" for r in rows[:6]))
    md2.append("")
with open(outm, "a") as f:
    f.write("\n".join(md2) + "\n")
os.chmod(outm, 0o600)
print("STRICT DONE")
for NEW in NEWS:
    print("\n==", NEW)
    for name in CURATED_STRICT:
        rows = strict[NEW][name]
        print(name, strict[NEW][name+"_count"], "; ".join(f"{r['partner']} {r['score']:.4f}" for r in rows[:5]))
