#!/usr/bin/env python3
"""Honest checks on the cross-chip sharing model (): baseline with its own best clock, per-knob ablation, identical-chips test (nothing to compensate), seed robustness, latency sensitivity, conservation diagnostics, and the no-qubit-state-copy assertion."""
import sys, os, json, itertools
import xchip_race as X
from lane_util import *
res = {}; X_ = X
fams = list(X.FAM); cases = ("worst", "mid", "best"); R = json.load(open(X.HERE + "/ck/xchip.json"))
names = [n for n, _ in X.SA]
def knobs(best): 
    d = dict(X.OFFK)
    for n, v in best.items():
        sp = dict(X.SA + X.SB)[n]; d[n] = next(x for x in sp if str(x) == v)
    return d
out = {}
# 0. no qubit-state copy knob; sharing kinds limited to classical things
bad_names = [n for n, _ in X.SA + X.SB if "state" in n or "clone" in n or "copy" in n]
out["no_state_copy_knob"] = not bad_names
for fam in fams:
    for case in cases:
        key = f"{fam}|{case}"; sc = X.scen(fam, case); bestA = knobs(R[key]["A"]["best"]); bestB = knobs(R[key]["B"]["best"])
        base = R[key]["base"]; base_f0 = max(X.J(fam, case, {**X.OFFK, "f0": f}, sc) for f in (0.9, 1.0, 1.1))
        JA = X.J(fam, case, bestA, sc); JB = X.J(fam, case, bestB, sc)
        # ablation of lane A best
        abl = {}
        for n in names:
            if bestA[n] != X.OFFK[n]:
                k2 = dict(bestA); k2[n] = X.OFFK[n]; abl[n] = X.J(fam, case, k2, sc) / JA - 1
        # identical chips: nothing to compensate
        z = X.scenarios(fam, case, zero=True); jb0 = X.J(fam, case, dict(X.OFFK), z); fA0 = lambda p: X.J(fam, case, X.kd(X.SA, p), z)
        bA0, jA0, *_ = lane_A(X.SA, fA0, (0.0, "off", 0.0, 0.0, 0, 0, 8, "coarse", "pairs", 1.0), (("move", "period"),), {})
        base0_f0 = max(X.J(fam, case, {**X.OFFK, "f0": f}, z) for f in (0.9, 1.0, 1.1))
        # seeds
        gains = []
        for sd in (2, 3, 4, 5, 6):
            s2 = X.scenarios(fam, case, seed=sd); gains.append(X.J(fam, case, bestA, s2) / max(X.J(fam, case, {**X.OFFK, "f0": f}, s2) for f in (0.9, 1.0, 1.1)) - 1)
        # latency sensitivity (scale case latency)
        lat = {}
        old = dict(X.CASE[case])
        for mult in (1, 2, 4, 8):
            X.CASE[case]["lat"] = old["lat"] * mult; lat[str(mult)] = X.J(fam, case, bestA, sc) / max(X.J(fam, case, {**X.OFFK, "f0": f}, sc) for f in (0.9, 1.0, 1.1)) - 1
        X.CASE[case].update(old)
        m, dg = X.simulate(fam, case, bestA, sc); m0 = R[key]["m_base"]
        out[key] = dict(base=base, base_best_f0=base_f0, A=JA, B=JB, gain_vs_plain_baseline=JA / base - 1, gain_vs_baseline_with_best_clock=JA / base_f0 - 1, ablation_drop_when_knob_off=abl,
                        identical_chips=dict(base_best_f0=base0_f0, sharing_best=jA0, gain=jA0 / base0_f0 - 1), seed_gains=gains, latency_gain=lat, diag_fail=sorted({d[0] for d in dg if not d[1]}),
                        metrics=dict(work=(m0["W"], m["W"]), acc=(m0["acc"], m["acc"]), power=(m0["P"], m["P"]), Tmax=(m0["Tmax"], m["Tmax"])), all_on_vs_base=R[key]["all_on"] / base - 1)
        print(key, "gain vs base %.1f%% vs base+best clock %.1f%% | identical chips %.1f%% | seeds %.1f..%.1f%% | x8 latency %.1f%% | all-on %.1f%% | fail %s" % (100 * out[key]["gain_vs_plain_baseline"], 100 * out[key]["gain_vs_baseline_with_best_clock"], 100 * out[key]["identical_chips"]["gain"], 100 * min(gains), 100 * max(gains), 100 * lat["8"], 100 * out[key]["all_on_vs_base"], out[key]["diag_fail"]))
json.dump(out, open(X.HERE + "/ck/xchip_check.json", "w"), indent=1, default=str)
