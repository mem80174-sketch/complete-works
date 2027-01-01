#!/usr/bin/env python3
"""Card 6,  (""): per task type, the fixed order (the layer priority 5 6 4 1 2 3 with the six named checks
paired in the harness order) against an order tailored to the task type's fault mix. Chosen per task type by the numbers: tailored only when it cuts the expected
filter overhead by more than 0.1% in the worst case, else the fixed order. Fault mixes, fault rates and overhead units are (A) stand-ins. All figures modeled."""
import sys, json, random, itertools
sys.path.insert(0, "/workspace/legal/10-software-code")
from swstack import layers as L
CASES = ("worst", "middle", "best")
RATE = {"worst": 0.15, "middle": 0.05, "best": 0.01}                          # (A) share of items carrying a fault (same as the card 6 test)
KINDS = L.NAMED_FILTERS; COST = L.NAMED_OVERHEAD
FIXED = tuple(KINDS)                                                           # fixed order = harness pairing with the layer order: speed, accuracy, encryption, safety, privacy, hack_break_proof
# (A) fault-kind mix per task type (shares sum to 1)
MIX = {
 "load":     dict(speed=.10, accuracy=.10, encryption=.30, safety=.05, privacy=.35, hack_break_proof=.10),
 "store":    dict(speed=.05, accuracy=.10, encryption=.35, safety=.05, privacy=.30, hack_break_proof=.15),
 "add":      dict(speed=.10, accuracy=.65, encryption=.02, safety=.10, privacy=.01, hack_break_proof=.12),
 "subtract": dict(speed=.10, accuracy=.65, encryption=.02, safety=.10, privacy=.01, hack_break_proof=.12),
 "multiply": dict(speed=.15, accuracy=.60, encryption=.02, safety=.10, privacy=.01, hack_break_proof=.12),
 "divide":   dict(speed=.10, accuracy=.50, encryption=.02, safety=.30, privacy=.01, hack_break_proof=.07),
 "convert":  dict(speed=.15, accuracy=.40, encryption=.05, safety=.15, privacy=.05, hack_break_proof=.20),
 "wait":     dict(speed=.55, accuracy=.05, encryption=.05, safety=.20, privacy=.05, hack_break_proof=.10),
 "compare":  dict(speed=.12, accuracy=.30, encryption=.04, safety=.20, privacy=.04, hack_break_proof=.30),
 "jump":     dict(speed=.10, accuracy=.10, encryption=.05, safety=.25, privacy=.05, hack_break_proof=.45),
}
SHARE_FIXED = {k: 1.0 / 6 for k in KINDS}
def expected_overhead(order, mix, rate):
    """expected filter units per item, down pass then up pass ('both'); a faulty item stops at the first filter of its kind; clean items run all twelve steps."""
    clean = 2 * sum(COST[k] for k in order) * (1 - rate)
    bad = 0.0
    for kind, share in mix.items:
        pos = order.index(kind); bad += share * rate * sum(COST[k] for k in order[:pos + 1])   # caught in the down pass
    return clean + bad
def tailored(mix):
    return tuple(sorted(KINDS, key=lambda k: COST[k] / max(mix[k], 1e-9)))                   # cost-per-catch ascending: optimal for one fault per item
def real_run(order, mix, rate, n=6000, seed=6):
    """run the real FilterChain with this assignment: catch both ways and measured overhead."""
    rnd = random.Random(seed); chain = L.named_filter_chain(kinds=order)
    kinds = list(mix); w = [mix[k] for k in kinds]; faults = caught = clean = clean_ok = 0
    for _ in range(n):
        if rnd.random < rate:
            faults += 1; k = rnd.choices(kinds, weights=w)[0]; ok, _ = chain.run({"faults": (k,)}, "both"); caught += (not ok)
        else:
            clean += 1; ok, _ = chain.run({"faults":}, "both"); clean_ok += ok
    return dict(catch_pct=round(100 * caught / max(1, faults), 3), clean_pass_pct=round(100 * clean_ok / max(1, clean), 3), measured_overhead_per_item=round(chain.overhead / n, 4))
out = {"modeled": True, "fixed_order": FIXED, "rule": "tailored only if (1) worst-case expected overhead falls by more than 0.1% against the fixed order, (2) it still wins in at least 90% of 3,000 mis-estimated fault mixes with a mean gain above 0.1%, (3) catch stays 100% both ways; else fixed", "types": {}}
for t, mix in MIX.items:
    assert abs(sum(mix.values) - 1) < 1e-9
    tl = tailored(mix); row = {"tailored_order": tl, "cases": {}}
    for c in CASES:
        f, a = expected_overhead(FIXED, mix, RATE[c]), expected_overhead(tl, mix, RATE[c])
        row["cases"][c] = dict(fixed=round(f, 5), tailored=round(a, 5), gain_pct=round(100 * (f - a) / f, 4))
    rf, rt = real_run(FIXED, mix, RATE["worst"]), real_run(tl, mix, RATE["worst"])
    row["real_chain_worst"] = dict(fixed=rf, tailored=rt)
    # robustness: the fault mix is an estimate (A). Draw 3000 true mixes (each share times a lognormal factor, sigma 0.9), tailored order built from the assumed mix, compare in the worst case.
    rr = random.Random(hash(t) % 9973); wins = 0; gains = []
    for _ in range(3000):
        tm = {k: mix[k] * rr.lognormvariate(0, 0.9) for k in KINDS}; z = sum(tm.values); tm = {k: v / z for k, v in tm.items}
        f_, a_ = expected_overhead(FIXED, tm, RATE["worst"]), expected_overhead(tl, tm, RATE["worst"])
        gains.append(100 * (f_ - a_) / f_); wins += (a_ <= f_)
    row["robust_worst"] = dict(p_tailored_not_worse=round(wins / 3000, 4), mean_gain_pct=round(sum(gains) / len(gains), 4), p05_gain_pct=round(sorted(gains)[150], 4))
    use_t = (row["cases"]["worst"]["gain_pct"] > 0.1 and row["robust_worst"]["p_tailored_not_worse"] >= 0.90 and row["robust_worst"]["mean_gain_pct"] > 0.1
             and rt["catch_pct"] >= rf["catch_pct"] and rt["clean_pass_pct"] >= rf["clean_pass_pct"])
    row["uses"] = "tailored" if use_t else "fixed"; row["order"] = tl if use_t else FIXED
    out["types"][t] = row
# the hybrid total vs all-fixed and all-tailored (equal weight per task type)
tot = {}
for c in CASES:
    fx = sum(expected_overhead(FIXED, MIX[t], RATE[c]) for t in MIX); at = sum(expected_overhead(tailored(MIX[t]), MIX[t], RATE[c]) for t in MIX)
    hy = sum(expected_overhead(tuple(out["types"][t]["order"]), MIX[t], RATE[c]) for t in MIX)
    tot[c] = dict(all_fixed=round(fx, 4), all_tailored=round(at, 4), hybrid=round(hy, 4), hybrid_gain_vs_fixed_pct=round(100 * (fx - hy) / fx, 4), tailored_gain_vs_fixed_pct=round(100 * (fx - at) / fx, 4))
out["totals"] = tot
out["fixed_uses"] = [t for t, r in out["types"].items if r["uses"] == "fixed"]; out["tailored_uses"] = [t for t, r in out["types"].items if r["uses"] == "tailored"]
json.dump(out, open("card6_hybrid_order_check.json", "w"), indent=1)
for t, r in out["types"].items: print(t, r["uses"], r["order"] if r["uses"] == "tailored" else "", r["cases"]["worst"]["gain_pct"], r["robust_worst"], r["real_chain_worst"]["tailored"]["catch_pct"], r["real_chain_worst"]["fixed"]["catch_pct"])
print(out["totals"]); print("fixed:", out["fixed_uses"], "tailored:", out["tailored_uses"])
