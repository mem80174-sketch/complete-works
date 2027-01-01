#!/usr/bin/env python3
"""Card 4 (, ): compare on NaN / the non-number codes / out-of-range values. Options: (a) round and return, (b) pass on as the code, (c) pass on to apps.
Metrics per case (worst/middle/best): correct vs the vendor float32 compare, silent-wrong, passed-on share, modeled time and power. Resolution odds and hop costs are (A) stand-ins. All figures modeled."""
import sys, json, random, time, math
sys.path.insert(0, "/workspace/legal/10-software-code")
import numpy as np
from fractions import Fraction as Fr
from swstack import memory as M
from swstack.translator.overflow import nonnumber, NotANumber
random.seed(1091)
CASES = ("worst", "middle", "best")
SHARE = {"worst": 0.20, "middle": 0.05, "best": 0.005}                   # (A) share of compares that touch a non-number operand
KINDS = {"worst": {"nan": .30, "code_nan": .20, "code_range": .20, "inf": .08, "code_inf": .07, "too_big": .10, "too_small": .05},
         "middle": {"nan": .20, "code_nan": .15, "code_range": .10, "inf": .20, "code_inf": .10, "too_big": .15, "too_small": .10},
         "best": {"nan": .05, "code_nan": .05, "code_range": .05, "inf": .35, "code_inf": .15, "too_big": .25, "too_small": .10}}   # (A) operand-kind mix
P_HIS = {"worst": 0.999, "middle": 0.9999, "best": 1.0}                   # (A) the side resolves a passed-on pair correctly (it keeps the whole difference, )
P_APP = {"worst": 0.90, "middle": 0.97, "best": 0.995}                    # (A) apps resolve a passed-on pair correctly (they may not know the codes)
T = {"round": {"worst": 3.0, "middle": 2.0, "best": 1.0}, "the": {"worst": 8.0, "middle": 4.0, "best": 2.0}, "apps": {"worst": 40.0, "middle": 20.0, "best": 10.0}}   # (A) time units: convert+compare / hop to the handler / hop to apps
RES_T = {"the": 5.0, "apps": 10.0}                                         # (A) time to resolve after passing on
E = {"round": 2.5, "the": 2.5, "apps": 9.5}                                # (A) power units: round+compare; pass on + the handler; pass on + hop + app resolve
BASE_T = 1.0

def vf32(x):
    with np.errstate(all="ignore"):
        return float(np.float32(float(x))) if not isinstance(x, float) else float(np.float32(x))

def vendor_result(ua, ub):
    fa, fb = vf32(ua), vf32(ub)
    if fa != fa or fb != fb: return "unordered"
    return "lower" if fa < fb else ("higher" if fa > fb else "equal")

def make_operand(kind, rnd):
    sign = rnd.choice((-1, 1))
    if kind == "nan": return float("nan"), float("nan")
    if kind == "code_nan": return nonnumber(rnd.choice(("divide by zero", "invalid", "quiet NaN"))), float("nan")
    if kind == "inf": v = sign * float("inf"); return v, v
    if kind == "code_inf": return nonnumber("+infinity" if sign > 0 else "-infinity"), sign * float("inf")
    if kind == "too_big": v = Fr(sign) * Fr(10) ** rnd.randint(39, 60); return v, v
    if kind == "too_small": v = Fr(sign, 2 ** rnd.randint(160, 200)); return v, v
    if kind == "code_range":
        if rnd.random < .5: return nonnumber("too big"), sign * float("inf")           # hidden value the vendor would have seen
        return nonnumber("too small"), sign * 0.0 + 1e-60 * sign
def partner(rnd):
    r = rnd.random
    if r < .6: v = rnd.choice((0, 1, -3, 7, 2.5, Fr(22, 7), 1e30, -1e-8)); return v, v
    return make_operand(rnd.choice(list(KINDS["worst"])), rnd)

def run_case(case, n=20000):
    rnd = random.Random(hash(case) % 10007 + 1091); ks = list(KINDS[case]); ws = [KINDS[case][k] for k in ks]
    pairs = []
    for _ in range(n):
        k = rnd.choices(ks, weights=ws)[0]; a, ua = make_operand(k, rnd); b, ub = partner(rnd)
        if rnd.random < .5: a, ua, b, ub = b, ub, a, ua
        order = ["code_range", "code_nan", "nan", "code_inf", "inf", "too_big", "too_small"]
        present = {M._kind_of(a), M._kind_of(b)}
        cls = next(x for x in order if x in present)                       # the pair is classed by its hardest operand kind
        pairs.append((cls, a, b, vendor_result(ua, ub)))
    res = {}
    fns = {"a_round": M.compare_rounded, "b_his_code": M.compare_pass_code, "c_apps": M.compare_pass_apps}
    pr = random.Random(7)
    for name, fn in fns.items:
        per = {k: dict(n=0, correct=0, silent_wrong=0, passed_on=0, time=0.0, power=0.0) for k in ks}
        t0 = time.perf_counter
        for k, a, b, ven in pairs:
            r = fn(a, b); d = per[k]; d["n"] += 1
            if name == "a_round":
                d["time"] += BASE_T + T["round"][case]; d["power"] += E["round"]
                if r == ven: d["correct"] += 1
                else: d["silent_wrong"] += 1
            else:
                key = "the" if name == "b_his_code" else "apps"; p = (P_HIS if key == "the" else P_APP)[case]
                d["passed_on"] += 1; d["time"] += BASE_T + T[key][case] + RES_T[key]; d["power"] += E[key]
                if pr.random < p: d["correct"] += 1           # resolved to the vendor answer
                else: d["silent_wrong"] += 1
        meas_ns = (time.perf_counter - t0) * 1e9 / len(pairs)
        res[name] = dict(per_kind=per, measured_python_ns=round(meas_ns, 1))
    # hybrid: per kind pick by the numbers: lowest silent-wrong, then most correct, then lowest power*time
    pick = {}
    for k in ks:
        def key_of(nm):
            d = res[nm]["per_kind"][k]; n_ = max(1, d["n"])
            return (round(d["silent_wrong"] / n_, 6), -round(d["correct"] / n_, 6), (d["power"] / n_) * (d["time"] / n_))
        pick[k] = min(res, key=key_of)
    hy = dict(n=0, correct=0, silent_wrong=0, passed_on=0, time=0.0, power=0.0)
    for k in ks:
        d = res[pick[k]]["per_kind"][k]
        for f in hy: hy[f] += d[f]
    res["hybrid"] = dict(pick=pick, total=hy)
    def tot(nm):
        t = dict(n=0, correct=0, silent_wrong=0, passed_on=0, time=0.0, power=0.0)
        for d in res[nm]["per_kind"].values:
            for f in t: t[f] += d[f]
        return t
    summary = {}
    for nm in ("a_round", "b_his_code", "c_apps"): summary[nm] = tot(nm)
    summary["hybrid"] = hy
    for nm, t in summary.items:
        n_ = t["n"]
        summary[nm] = dict(correct_pct=round(100 * t["correct"] / n_, 3), silent_wrong_pct=round(100 * t["silent_wrong"] / n_, 3), passed_on_pct=round(100 * t["passed_on"] / n_, 2),
                           mean_time_units=round(t["time"] / n_, 3), mean_power_units=round(t["power"] / n_, 3))
    return dict(pairs=n, summary=summary, pick=pick, measured_ns={k: res[k]["measured_python_ns"] for k in fns},
                per_kind_silent_wrong_pct={nm: {k: round(100 * d["silent_wrong"] / max(1, d["n"]), 2) for k, d in res[nm]["per_kind"].items} for nm in fns})
out = {"modeled": True, "cases": {c: run_case(c) for c in CASES},
       "assumptions": "(A) non-number share, operand mix, resolve odds (the side 0.999/0.9999/1.0, apps 0.90/0.97/0.995), hop times and power units are mine; the vendor reference is float32 compare of the value the vendor would have seen."}
# does the code's NONNUMBER_COMPARE table equal the pick in every case?
picks = {c: out["cases"][c]["pick"] for c in CASES}
code = M.NONNUMBER_COMPARE
conv = {"a_round": "rounded", "b_his_code": "his_code", "c_apps": "to_apps"}
out["table_matches_picks"] = {c: {k: conv[v] == code[k] for k, v in picks[c].items} for c in CASES}
json.dump(out, open("card4_nonnumber_check.json", "w"), indent=1, default=str)
for c in CASES:
    print(c); [print("  ", nm, v) for nm, v in out["cases"][c]["summary"].items]; print("   pick", picks[c]); print("   ns", out["cases"][c]["measured_ns"])
print(out["table_matches_picks"])
