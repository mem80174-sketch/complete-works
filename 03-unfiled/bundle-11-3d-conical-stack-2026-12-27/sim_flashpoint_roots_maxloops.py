#!/usr/bin/env python3
"""First-order modeled benchmark + max-depth iterative optimization loops for -:
(a) tapered tree/root/vein all-direction spreading (Murray-law style) vs uniform-width routing,
(b) unequal-length direct-to-exit paths with compact negative-exponent transit (50-72 bits) + HoldGate sync + gated D/P capillary cross-links,
(c) Flashpoint converters (tiny negative-exponent -> large positive) at exit pad/pin vs staged mid-path vs centralized,
(d) HSYLCTL1 control-layer scheduling (utilization only) + recapture rule.
Private, mode 600. Modeled pointers, not silicon measurements. Deep exponents handled symbolically (bit counts only)."""
import os, json, math, random
os.umask(0o077)
random.seed(20261227)
OUT = "/workspace/legal/bundle-11-3d-conical-stack-2026-12-27"

# ---------------- geometry ----------------
SIDE = 10.0          # mm die/interposer side
LEAVES = 256         # exit endpoints
BRANCH = 4           # children per branch point
LEVELS = int(round(math.log(LEAVES, BRANCH)))  # 4

def subtree_side(level):
    # level 0 = root region (whole die), level LEVELS = leaf
    return SIDE / (BRANCH ** (level / 2.0)) if BRANCH == 4 else SIDE / (2 ** level)

def seg_lengths():
    # segment length at each level ~ half the subtree span difference
    L = []
    for lv in range(LEVELS):
        L.append(0.5 * (subtree_side(lv) - subtree_side(lv + 1)) * math.sqrt(2) / 1.0)
    return L
SEGL = seg_lengths()

def descendants(level):
    return BRANCH ** (LEVELS - level)

def segments_at(level):
    return BRANCH ** (level + 1)

# ---------------- (a) tapered vs uniform ----------------
# Wire energy proxy ~ capacitance ~ width * length. Uniform: every segment sized for the trunk.
# Murray-style taper: width_level proportional to (flow)^(1/3) for power/fluid; for data fan-out the
# "width" is the number of parallel bit wires, which cannot drop below the payload width, so data taper
# is limited by the compact payload (50-72 bits) -> honest floor.
def taper_eval(alpha, kind, payload_bits=None, trunk_bits=None):
    """alpha: taper aggressiveness 0..1 (0 = uniform). Returns energy proxy and min width ratio."""
    E = 0.0; minw = 1.0
    trunk_flow = LEAVES
    for lv in range(LEVELS):
        flow = descendants(lv + 1)  # leaves served by each segment at this level
        if kind == "power_fluid":
            w_murray = (flow / trunk_flow) ** (1.0 / 3.0)
        else:
            # data: parallel wires proportional to flow only if each leaf needs its own lane; with shared
            # time-multiplexed compact transit, width floor = payload
            w_murray = max(flow / trunk_flow, payload_bits / trunk_bits)
        w = 1.0 - alpha * (1.0 - w_murray)
        minw = min(minw, w)
        E += segments_at(lv) * SEGL[lv] * w
    return E, minw

uniform_pf, _ = taper_eval(0.0, "power_fluid")

# ---------------- (b) unequal-length direct-to-exit paths ----------------
# Leaf distances from root: tree path length is equal by construction for a symmetric tree; real placement
# gives unequal root-to-exit distances. Model leaf distances as distribution over the die.
leaves_xy = []
for i in range(16):
    for j in range(16):
        leaves_xy.append(((i + 0.5) * SIDE / 16 - SIDE / 2, (j + 0.5) * SIDE / 16 - SIDE / 2))
def route_len(x, y, kind):
    if kind == "manhattan":
        return abs(x) + abs(y)
    return math.hypot(x, y)  # direct diagonal / any-direction root-vein

DELAY_PS_PER_MM = 110.0   # first-order global wire incl. repeaters
COMPACT_BITS = {"worst": 72, "middle": 64, "best": 50}
WIDE = {"512": 512, "1024": 1024}

def path_stats(kind):
    d = [route_len(x, y, kind) for x, y in leaves_xy]
    return {"mean_mm": sum(d) / len(d), "min_mm": min(d), "max_mm": max(d), "d": d}

# ---------------- (c) Flashpoint placement ----------------
# Energy proxy = sum over hops of bits_on_wire * length. Compact transit carries C bits.
# After a Flashpoint converts to the large positive value, the wire carries the full wide value W.
# Exit pad placement: conversion happens at the pad/pin, so no on-chip wide hop remains.
# Deep exponent: wide output width W_deep = |e| + mantissa bits (symbolic, no big ints).
def wide_bits_for_exp(e, mant=48):
    return max(512, abs(e) + mant) if abs(e) <= 512 else abs(e) + mant

def flash_energy(path_mm, C, W, placement, hops, staged_frac=0.5):
    if placement == "exit_pad":
        return C * path_mm
    if placement == "staged_mid":
        return C * path_mm * staged_frac + W * path_mm * (1 - staged_frac)
    if placement == "centralized":
        # convert at root: wide for the whole path except a short compact ingress (1/hops)
        return C * path_mm / hops + W * path_mm * (1 - 1 / hops)
    if placement == "exit_bay_before_pad":
        # previous model: compact through hops, then one wide hop from exit bay to pad (1 hop)
        hop = path_mm / hops
        return C * (path_mm - hop) + W * hop
    raise ValueError(placement)

# ---------------- loops ----------------
# Loop objective: total on-chip delivery energy proxy for compact transit + Flashpoint, relative to
# uniform-width wide-lane baseline. Each loop tunes one knob set; stop when marginal gain < 0.25%.
CASES = {
    "worst":  {"C": 72, "route": "manhattan", "alpha_cap": 0.6, "dp_fault": 0.04, "sched_util_gain": 0.00},
    "middle": {"C": 64, "route": "direct",    "alpha_cap": 0.85, "dp_fault": 0.02, "sched_util_gain": 0.00},
    "best":   {"C": 50, "route": "direct",    "alpha_cap": 1.0, "dp_fault": 0.01, "sched_util_gain": 0.00},
}

def evaluate(case, alpha, placement, W, hops, dp_on, sched):
    c = CASES[case]
    ps = path_stats(c["route"])
    # data fan-out uses compact payload; data taper limited by payload floor
    Ed, _ = taper_eval(alpha, "data", payload_bits=c["C"], trunk_bits=W)
    Eu, _ = taper_eval(0.0, "data", payload_bits=c["C"], trunk_bits=W)
    taper_factor = Ed / Eu
    mean_path = ps["mean_mm"]
    e_new = flash_energy(mean_path, c["C"], W, placement, hops) * taper_factor
    # gated D/P capillary cross-links: dormant cost small; used only on fault fraction
    if dp_on:
        e_new *= (1.0 + 0.010 + 0.5 * c["dp_fault"] * 0.05)
    base = W * mean_path  # uniform wide-lane baseline, conversion at root
    return e_new, base, ps

loops = []
state = {case: {"alpha": 0.0, "placement": "exit_bay_before_pad", "dp": False, "sched": False} for case in CASES}
prev_metric = {} 
loop_defs = [
    ("Loop 1: enable compact negative-exponent transit (exit-bay Flashpoint, uniform widths)", {"compact": True}),
    ("Loop 2: move Flashpoint to exit pad/pin", {"placement": "exit_pad"}),
    ("Loop 3: tapered root/vein widths (Murray-style, payload floor)", {"taper": True}),
    ("Loop 4: unequal-length direct any-direction root/vein paths + HoldGate sync", {"direct": True}),
    ("Loop 5: gated D/P capillary cross-links", {"dp": True}),
    ("Loop 6: HSYLCTL1 scheduling + recapture of unused returns", {"sched": True}),
    ("Loop 7: refinement pass (re-tune taper alpha)", {"refine": True}),
]

HOPS = 8
W = 512
trace = []
converged_at = None
prev_total = None
for li, (name, act) in enumerate(loop_defs, 1):
    row = {"loop": li, "action": name, "cases": {}}
    for case in CASES:
        st = state[case]
        if "placement" in act: st["placement"] = act["placement"]
        if act.get("taper"): st["alpha"] = CASES[case]["alpha_cap"]
        if act.get("direct"): CASES[case]["route"] = "direct"
        if act.get("dp"): st["dp"] = True
        if act.get("sched"): st["sched"] = True
        if act.get("refine"):
            best_a, best_e = st["alpha"], None
            for k in range(0, 21):
                a = k / 20
                if a > CASES[case]["alpha_cap"]: break
                e, b, _ = evaluate(case, a, st["placement"], W, HOPS, st["dp"], st["sched"])
                if best_e is None or e < best_e:
                    best_e, best_a = e, a
            st["alpha"] = best_a
        e, base, ps = evaluate(case, st["alpha"], st["placement"], W, HOPS, st["dp"], st["sched"])
        # scheduling: raises utilization toward physical limit; modeled as reduced idle/wait overhead only,
        # bounded, no invented bandwidth. Use a utilization factor on wasted wait energy.
        wait_overhead = {"worst": 0.12, "middle": 0.08, "best": 0.05}[case]
        recapture = 0.0
        if st["sched"]:
            recovered_wait = wait_overhead * {"worst": 0.35, "middle": 0.50, "best": 0.65}[case]
            # recapture: unused thermal/bit returns, conversion efficiency < 1
            unused_return = {"worst": 0.03, "middle": 0.05, "best": 0.08}[case]
            conv_eff = {"worst": 0.05, "middle": 0.10, "best": 0.20}[case]
            recapture = unused_return * conv_eff
            e = e * (1 + wait_overhead - recovered_wait) * (1 - recapture)
        else:
            e = e * (1 + wait_overhead)
        base_w = base * (1 + wait_overhead)
        saving = 100 * (1 - e / base_w)
        # arrival
        d = ps["d"]
        arr = [x * DELAY_PS_PER_MM for x in d]
        skew_raw = max(arr) - min(arr)
        row["cases"][case] = {
            "energy_proxy": round(e, 3), "baseline_proxy": round(base_w, 3),
            "saving_vs_uniform_wide_pct": round(saving, 2),
            "absolute_energy_proxy": round(e, 3),
            "alpha": st["alpha"], "placement": st["placement"], "route": CASES[case]["route"],
            "mean_path_mm": round(ps["mean_mm"], 3), "min_path_mm": round(ps["min_mm"], 3), "max_path_mm": round(ps["max_mm"], 3),
            "raw_arrival_skew_ps": round(skew_raw, 1),
            "holdgate_release_skew_ps": 0.0,
            "holdgate_wait_for_short_paths_ps": round(max(arr) - min(arr), 1),
            "mean_arrival_ps": round(sum(arr) / len(arr), 1),
            "max_arrival_release_ps": round(max(arr), 1),
        }
    total = sum(row["cases"][c]["saving_vs_uniform_wide_pct"] for c in CASES) / 3
    row["mean_saving_pct"] = round(total, 2)
    if prev_total is not None:
        row["marginal_gain_pct_points"] = round(total - prev_total, 3)
        row["marginal_relative_pct"] = round(100 * (total - prev_total) / max(prev_total, 1e-9), 3)
    prev_total = total
    trace.append(row)
    if li > 1 and row.get("marginal_relative_pct", 1) < 0.25 and converged_at is None:
        converged_at = li
        # continue remaining loops? stop after convergence once refinement done
        if li >= 6:
            break

# ---------------- detailed comparisons ----------------
# (a) taper table
taper_rows = []
for kind in ("power_fluid", "data"):
    for alpha in (0.0, 0.5, 1.0):
        if kind == "data":
            E, mw = taper_eval(alpha, kind, payload_bits=64, trunk_bits=512)
            E0, _ = taper_eval(0.0, kind, payload_bits=64, trunk_bits=512)
        else:
            E, mw = taper_eval(alpha, kind)
            E0 = uniform_pf
        taper_rows.append({"kind": kind, "alpha": alpha, "energy_proxy": round(E, 3),
                           "saving_vs_uniform_pct": round(100 * (1 - E / E0), 2), "min_width_ratio": round(mw, 4)})

# cooling: Murray law minimizes pumping power for fixed volume; report hydraulic resistance proxy
# pressure drop ~ length / r^4, flow splits. Compare uniform vs Murray radii.
def cooling_pump(alpha):
    P = 0.0
    for lv in range(LEVELS):
        flow = descendants(lv + 1) / LEAVES
        r_m = (descendants(lv + 1) / LEAVES) ** (1 / 3)
        r = 1.0 - alpha * (1.0 - r_m)
        n = segments_at(lv)
        P += n * SEGL[lv] * (flow ** 2) / (r ** 4) / n ** 0  # per-segment
        P -= 0
    return P
def cooling_equal_volume(alpha):
    # Murray optimum is defined at fixed total channel volume: scale all radii so volume matches uniform.
    vol_u = sum(segments_at(lv) * SEGL[lv] * 1.0 for lv in range(LEVELS))
    vol = 0.0; radii = []
    for lv in range(LEVELS):
        r_m = (descendants(lv + 1) / LEAVES) ** (1 / 3)
        r = 1.0 - alpha * (1.0 - r_m)
        radii.append(r); vol += segments_at(lv) * SEGL[lv] * r * r
    k = math.sqrt(vol_u / vol)
    P = 0.0
    for lv in range(LEVELS):
        flow_each = 1.0 / segments_at(lv)   # total flow 1 split evenly
        r = radii[lv] * k
        P += segments_at(lv) * SEGL[lv] * flow_each ** 2 / r ** 4
    vol2 = sum(segments_at(lv) * SEGL[lv] * (radii[lv] * k) ** 2 for lv in range(LEVELS))
    return P, vol2
cool_ev = []
Pev0 = cooling_equal_volume(0.0)[0]
for alpha in (0.0, 0.5, 1.0):
    P, v = cooling_equal_volume(alpha)
    cool_ev.append({"alpha": alpha, "pumping_proxy_equal_volume": round(P, 4), "vs_uniform_pct": round(100 * (P / Pev0 - 1), 2), "volume": round(v, 3)})
cool = []
P0 = cooling_pump(0.0)
for alpha in (0.0, 0.5, 1.0):
    P = cooling_pump(alpha)
    cool.append({"alpha": alpha, "pumping_proxy": round(P, 4), "vs_uniform_pct": round(100 * (P / P0 - 1), 2)})

# (b) route comparison
routes = {}
for kind in ("manhattan", "direct"):
    ps = path_stats(kind)
    arr = [x * DELAY_PS_PER_MM for x in ps["d"]]
    routes[kind] = {"mean_mm": round(ps["mean_mm"], 3), "min_mm": round(ps["min_mm"], 3), "max_mm": round(ps["max_mm"], 3),
                    "mean_arrival_ps": round(sum(arr) / len(arr), 1), "raw_skew_ps": round(max(arr) - min(arr), 1)}
routes["direct_mean_path_reduction_pct"] = round(100 * (1 - routes["direct"]["mean_mm"] / routes["manhattan"]["mean_mm"]), 2)

# (c) Flashpoint placement table, 8-hop and unequal root/vein, W=512 and 1024, deep exponents symbolic
flash_rows = []
for topo, hops in (("8-hop fixed", 8), ("unequal root/vein", 8)):
    for case in CASES:
        c = CASES[case]
        route = "manhattan" if topo == "8-hop fixed" else c["route"]
        ps = path_stats(route)
        mp = ps["mean_mm"]
        for Wl, Wb in (("512", 512), ("1024", 1024), ("deep e=-65536", wide_bits_for_exp(-65536)), ("deep e=-(2^20)", wide_bits_for_exp(-(2**20)))):
            base = Wb * mp
            r = {"topology": topo, "case": case, "compact_bits": c["C"], "wide": Wl, "wide_bits": Wb, "mean_path_mm": round(mp, 3)}
            for pl in ("centralized", "staged_mid", "exit_bay_before_pad", "exit_pad"):
                e = flash_energy(mp, c["C"], Wb, pl, hops)
                r[pl + "_saving_pct"] = round(100 * (1 - e / base), 2)
            flash_rows.append(r)

# D/P capillary
dp_rows = []
for case in CASES:
    f = CASES[case]["dp_fault"]
    dp_rows.append({"case": case, "fault_fraction": f, "dormant_energy_overhead_pct": 1.0,
                    "delivery_without_bypass_pct": round(100 * (1 - f), 2),
                    "delivery_with_gated_bypass_pct": round(100 * (1 - f * f), 3)})

res = {"model": "first-order modeled, not silicon measured; no over-unity; HSYLCTL1 utilization only",
       "geometry": {"side_mm": SIDE, "leaves": LEAVES, "branch": BRANCH, "levels": LEVELS, "segment_lengths_mm": [round(x, 3) for x in SEGL]},
       "loops": trace, "converged_at_loop": converged_at,
       "taper": taper_rows, "cooling_murray": cool, "cooling_murray_equal_volume": cool_ev, "routes": routes,
       "flashpoint": flash_rows, "dp_capillary": dp_rows}
json.dump(res, open(os.path.join(OUT, "BENCHMARK-FLASHPOINT-ROOTS-PRIVATE.json"), "w"), indent=1)

L = []
L.append("FLASHPOINT + ROOT/VEIN MAX-LOOP BENCHMARK (first-order modeled) -")
L.append(f"Geometry: {LEAVES} exits, branch {BRANCH}, levels {LEVELS}, segment lengths {[round(x,3) for x in SEGL]} mm")
L.append("\nLOOP TRACE (saving vs uniform wide 512-bit baseline):")
for r in trace:
    cs = r["cases"]
    L.append(f"  {r['action']}: worst {cs['worst']['saving_vs_uniform_wide_pct']}% | middle {cs['middle']['saving_vs_uniform_wide_pct']}% | best {cs['best']['saving_vs_uniform_wide_pct']}% | mean {r['mean_saving_pct']}% | marginal {r.get('marginal_gain_pct_points','-')} pts ({r.get('marginal_relative_pct','-')}%)")
    for c in ("worst", "middle", "best"):
        x = cs[c]
        L.append(f"      {c}: alpha={x['alpha']} placement={x['placement']} route={x['route']} mean_path={x['mean_path_mm']}mm raw_skew={x['raw_arrival_skew_ps']}ps HG_release_skew={x['holdgate_release_skew_ps']}ps release_at={x['max_arrival_release_ps']}ps")
L.append(f"Converged at loop: {converged_at}")
L.append("\nTAPER:")
for t in taper_rows: L.append(f"  {t}")
L.append("COOLING (Murray pumping proxy; tapering raises resistance if flow per branch is unchanged - see note):")
for t in cool: L.append(f"  fixed-trunk {t}")
L.append("COOLING equal total channel volume (Murray optimum condition):")
for t in cool_ev: L.append(f"  {t}")
L.append("\nROUTES:")
for k, v in routes.items(): L.append(f"  {k}: {v}")
L.append("\nFLASHPOINT PLACEMENT (saving vs centralized wide baseline):")
for r in flash_rows:
    L.append(f"  {r['topology']} {r['case']} C={r['compact_bits']} {r['wide']}({r['wide_bits']}b): centralized {r['centralized_saving_pct']}% | staged_mid {r['staged_mid_saving_pct']}% | exit_bay_before_pad {r['exit_bay_before_pad_saving_pct']}% | exit_pad {r['exit_pad_saving_pct']}%")
L.append("\nD/P CAPILLARY:")
for r in dp_rows: L.append(f"  {r}")
txt = "\n".join(L)
open(os.path.join(OUT, "BENCHMARK-FLASHPOINT-ROOTS-PRIVATE.txt"), "w").write(txt + "\n")
print(txt)
