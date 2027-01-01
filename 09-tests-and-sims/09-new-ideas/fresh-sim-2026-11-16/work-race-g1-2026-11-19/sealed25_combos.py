#!/usr/bin/env python3
""" (verbatim): "?"  Folds ALL options (A, B, C) of the 25 SEALED-25 items into one combo test, under  rules
(goal best outcome; fastest and most accurate; choose what to test by priority; pick the top 3 with options for more or less; learn to max). Worst / middle / best.
Items are scored on four criteria (speed, accuracy, safety, cost-ease, 0-10). MODEL items (S3-2a, S3-2c, S4-4, S4-5, G2-2, G2-3, G2-4, G2-5c, G2-6) take speed and accuracy from the existing race models (index = J / best single J x 10);
RULE and business items use a coarse 3-level rubric read from each option's own card text (flag: assumptions, listed in the output). A combo of options scores by coverage: 1 - prod(1 - s/10) for speed, accuracy and safety, product for cost-ease x 0.95 per extra option.
Cross-card synergies/conflicts are few and each cites the words. Lane A = Syldrun: coordinate descent in priority order, worst case first, weights speed 4 / accuracy 3.5 / safety 2 / cost 1, plus observer-learned order; Lane B = optional: exhaustive over each group, safety-first weights (4 / 3 / 2 / 1).
Merged by Borda count (ties to A). Items are NOT claimed here; every option is built from the words."""
import sys, os, json, itertools, math, re, collections
from lane_util import *
sys.path.insert(0, os.path.abspath(HERE + "/../work-race2-2026-11-19")); import models2 as M
import diamond_lanes as DL, coldstage_race as CSR
CASES = ("worst", "middle", "best"); CK = HERE + "/ck"
# ---- item specs: group, title, allowed subsets, rubric (speed, accuracy, safety, cost-ease) per option; MODEL items give perf per case via PERF[item][case][opt]
RUB = {
 "S1-2": [(8, 7, 6, 9), (9, 9, 5, 7), (6, 8, 9, 6)], "S2-2": [(9, 7, 6, 9), (3, 9, 7, 3), (6, 8, 8, 5)],
 "S3-2b": [(7, 8, 7, 6), (6, 6, 8, 5), (5, 7, 10, 6)], "S3-7b": [(9, 9, 6, 4), (6, 7, 8, 8), (7, 8, 6, 5)],
 "S6b": [(8, 6, 6, 7), (5, 6, 9, 6), (8, 7, 8, 9)], "R4b": [(6, 8, 10, 5), (8, 7, 7, 9), (6, 7, 9, 4)],
 "SWe": [(8, 8, 9, 6), (7, 7, 8, 8), (6, 8, 9, 6)], "SWf": [(8, 8, 8, 8), (6, 8, 9, 7), (7, 6, 5, 9)], "SWi": [(8, 8, 9, 6), (6, 9, 10, 4), (6, 8, 8, 5)],
 "MK2b": [(9, 9, 7, 8), (7, 9, 7, 6), (6, 9, 8, 6)], "MK3b": [(6, 7, 9, 4), (8, 6, 7, 8), (10, 6, 6, 9)], "MK5": [(8, 9, 8, 9), (5, 10, 9, 6), (8, 8, 8, 7)],
 "FP4b": [(8, 8, 9, 8), (6, 9, 9, 6), (5, 6, 6, 4)], "TR2": [(7, 10, 9, 7), (7, 9, 9, 7), (5, 7, 6, 4)], "TR3": [(8, 9, 10, 8), (4, 10, 8, 3), (9, 6, 5, 9)], "OC2": [(9, 9, 8, 9), (7, 9, 8, 6), (8, 9, 9, 7)]}
QUAL = {"S3-2a": [(8, 6), (7, 5), (8, 6)], "S3-2c": [(9, 6), (8, 5), (8, 8)], "S4-4": [(6, 5), (7, 6), (7, 6)], "S4-5": [(8, 8), (8, 6), (7, 9)], "G2-2": [(8, 5), (9, 9), (7, 8)], "G2-3": [(6, 3), (8, 6), (9, 9)],
        "G2-4": [(7, 8), (9, 9), (9, 9)], "G2-5c": [(9, 8), (5, 7), (8, 9)], "G2-6": [(8, 8), (8, 6), (8, 9)]}
ALLOW = {"S1-2": "all", "S2-2": ["A", "B", "C", "AC", "BC"], "S3-2a": ["A", "B", "C"], "S3-2b": ["A", "B", "C", "AB", "BC"], "S3-2c": ["A", "B", "C", "AB"], "S3-7b": ["A", "B", "C", "AB"], "S4-4": ["A", "B", "C"], "S4-5": ["A", "B", "C"],
         "S6b": "all", "R4b": ["A", "B", "C", "AB"], "SWe": "all", "SWf": ["A", "B", "C", "AB"], "SWi": "all", "MK2b": ["A", "B", "C", "AC", "BC"], "MK3b": "all", "MK5": "all", "FP4b": ["A", "B", "C", "AB"], "TR2": "all", "TR3": ["A", "B", "C"], "OC2": ["A", "B", "C"],
         "G2-2": ["A", "B", "C"], "G2-3": ["A", "B", "C"], "G2-4": ["A", "B", "C"], "G2-5c": ["A", "B", "C"], "G2-6": ["A", "B", "C"]}
GROUPS = {"search rules": ["S1-2", "S2-2"], "cold stage": ["S3-2a", "S3-2b", "S3-2c", "S3-7b"], "materials": ["S4-4", "S4-5", "R4b", "G2-2", "G2-3", "G2-4", "G2-5c", "G2-6"], "business": ["S6b"], "software lock": ["SWe", "SWf", "SWi"],
          "reliability and compare": ["MK2b", "MK3b", "MK5", "TR2", "TR3", "FP4b", "OC2"]}
SYN = [(("S3-2c", "A"), ("S3-7b", "A"), 0.5, "light-fed stage carries one laser per colour layer (the 'light or laser')"), (("S3-2c", "A"), ("S3-7b", "B"), 0.3, "pulsed light with a split white beam"), (("MK5", "B"), ("MK2b", "C"), 0.4, ": all brains on a central storage 'for speed n accuracy'"),
       (("TR3", "A"), ("MK5", "A"), 0.4, "fail-safe retries need bounce-and-resend"), (("TR3", "B"), ("MK5", "A"), -0.4, "100% first-try leaves resend unused"), (("G2-2", "B"), ("R4b", "B"), 0.3, "same loose regolith/dust material for cover and burying"),
       (("SWf", "A"), ("SWe", "A"), 0.2, "fall back to lowest hybrid while leases overlap"), (("S1-2", "C"), ("S2-2", "C"), 0.3, "per-place floors in both the pass line and the search")]
def subsets(item):
    a = ALLOW[item]; return ["A", "B", "C", "AB", "AC", "BC", "ABC"] if a == "all" else a
# ---- MODEL perf per case
def film_best(case, n1, n2):
    sp, J, _, _, _ = DL.film_spec; f = J(case); return max(f((n1, n2, pil, w)) for pil in sp[2][1] for w in sp[3][1])
def cold_J(extra, case):
    c = CSR.CS[case]; best = 0.0
    for p in itertools.product(*[v for _, v in CSR.SB]):
        r, sup, nins, tf, ss = p; area = math.pi * r * r; N = 4.0 * area; I, strength = CSR.SUP[sup]; A_s = 3 * (1.0e-7 * (r / 5.0) ** 2) / strength
        Q = 5e-9 * N + A_s / 0.08 * I * c["leak"] + 2.0e-8 * (area / 78.5) * c["leak"] / (1 + 0.8 * nins) + extra * 1e-9 * N * c["leak"]
        dT = 1.5e-3 * (r / 5.0) ** 2 if tf == 0 else 1e-3 * (r / 5.0) ** 2 / (1 + tf / 100.0); Tb = 0.015 - dT
        if Tb < 0.006: continue
        Qc20 = Q / ((Tb / 0.020) ** 2) / c["eff"]; margin = 1.0 + 0.04 * (ss - 1) ** 1.2 * c["ext"]; hw = (Qc20 * 1e6 * margin) ** 0.8 + 0.002 * r ** 3 + 0.4 * nins + 0.002 * tf ** 0.7 * r * 0.1; sim = 0.3 * hw / ss ** 3 + 0.05 * hw; best = max(best, N / (hw + sim))
    return best
def mj(iid, p, case): return M.ITEMS[iid]["J"](p, case)
SCN = {"worst": "worst", "middle": "mid", "best": "best"}
def perf_tables:
    P = {}
    for case in CASES:
        c = SCN[case]; d = {}
        d["S3-2a"] = {"A": 1.61, "B": 1.57, "C": 1.55}
        ex = {"A": 0.25, "B": 0.15, "C": 0.45, "AB": 0.10}; d["S3-2c"] = {k: cold_J(v, c) for k, v in ex.items}
        d["S4-4"] = {"A": film_best(c, "BAs thin film (lab)", DL.NONE), "B": film_best(c, "BAs thin film (lab)", "AlN sputtered film"), "C": film_best(c, "BAs thin film (lab)", "Si3N4 film")}
        ea = max(mj("M2-heatstore", ("[REDACTED media B]", 40, 0.05, h), case) for h in (1, 4, 8)); ec = max(mj("M2-heatstore", ("naac", 40, 0.05, h), case) for h in (1, 4, 8)); d["S4-5"] = {"A": ea, "B": max(ea, ec), "C": ec}
        d["G2-2"] = {"A": mj("M3-cover", ("aerogel", 200), case), "B": mj("M3-cover", ("regolith", 200), case), "C": mj("M3-cover", ("pir", 200), case)}
        sc = ["bscco", "fesc", "mgb2", "nb", "nb3sn", "nbti", "rebco"]; d["G2-3"] = {"A": max(mj("M7-superconductor-link", (s, 40, mg), case) for s in sc for mg in (0.5, 0.7, 0.8)), "B": max(mj("M7-superconductor-link", ("al", 40, mg), case) for mg in (0.5, 0.7, 0.8)), "C": max(mj("M7-superconductor-link", ("cu", 40, mg), case) for mg in (0.5, 0.7, 0.8))}
        d["G2-4"] = {"A": max(mj("M4-surface", ("basaltdust", 70, a), case) for a in (0, 15, 30, 60)), "B": max(mj("M4-surface", ("blackpaint", 70, a), case) for a in (0, 15, 30, 60)), "C": max(mj("M4-surface", ("whitepaint", 70, a), case) for a in (0, 15, 30, 60))}
        lim = {"worst": 55, "middle": 65, "best": 75}[case]; p5 = lambda t: mj("PPA-5", (t, "whitepaint", 0.28, 100, 2, 0), case); d["G2-5c"] = {"A": p5(lim), "B": p5(75), "C": p5(65)}
        p4 = lambda l: mj("PPA-4", (40, 0.5, l, 8, 5), case); d["G2-6"] = {"A": p4(70), "B": p4(70), "C": p4(70)}
        P[case] = d
    return P
PERF = perf_tables; PEN = 0.95
def optscore(item, case):
    """per option (speed, accuracy, safety, cost) 0-10 for A, B, C (and AB for S3-2c)"""
    if item in RUB: return {o: RUB[item][i] for i, o in enumerate("ABC")}
    pf = PERF[case][item]; mx = max(pf.values) or 1; out = {}
    for i, o in enumerate("ABC"): s = 10.0 * pf[o] / mx; out[o] = (s, s, QUAL[item][i][0], QUAL[item][i][1])
    if item == "S3-2c": s = 10.0 * pf["AB"] / mx; out["AB"] = (s, s, 8.5, 5)
    return out
def item_score(item, sub, case, W, cache={}):
    key = (item, case); os_ = cache.get(key) or cache.setdefault(key, optscore(item, case)); mdl = item in QUAL
    if mdl and sub in os_: v = os_[sub]; k = 1
    else:
        vs = [os_[o] for o in sub]; k = len(vs); v = tuple(10 * (1 - math.prod(1 - x[i] / 10 for x in vs)) for i in range(3)) + (10 * math.prod(x[3] / 10 for x in vs),)
    cost = v[3] * (PEN ** (k - 1)); w = dict(W); wc = {"worst": (1.0, 1.5, 1.5, 1.0), "middle": (1, 1, 1, 1), "best": (1.3, 1.0, 1.0, 1.0)}[case]
    t = sum(w[n] * wcx * x for n, wcx, x in zip(("speed", "acc", "safety", "cost"), wc, (v[0], v[1], v[2], cost))); return t / sum(w[n] * wcx for n, wcx in zip(("speed", "acc", "safety", "cost"), wc))
WA = dict(speed=4.0, acc=3.5, safety=2.0, cost=1.0); WB = dict(speed=2.0, acc=3.0, safety=4.0, cost=1.0)
def group_score(items, cfg, case, W):
    s = sum(item_score(it, sb, case, W) for it, sb in zip(items, cfg)) / len(items)
    for (i1, o1), (i2, o2), val, _ in SYN:
        if i1 in items and i2 in items:
            a, b = cfg[items.index(i1)], cfg[items.index(i2)]
            if o1 in a and o2 in b: s += val / len(items)
    return s
def laneA(items, case, W):
    sp = [(it, subsets(it)) for it in items]; start = tuple(subsets(it)[0] for it in items)
    ev = Evaluator(lambda pts: [group_score(items, p, case, W) for p in pts]); res = [coord_descent(sp, ev, st, tuple((items[i], items[i + 1]) for i in range(len(items) - 1))) for st in (start, tuple(subsets(it)[-1] for it in items))]
    pts = sorted(ev.cache.items, key=lambda kv: -kv[1]); top = [(list(p), v) for p, v in pts[:3]]; return top, ev.steps
def laneB(items, case, W):
    allp = list(itertools.product(*[subsets(it) for it in items])); sc = sorted(((group_score(items, p, case, W), p) for p in allp), reverse=True); return [(list(p), s) for s, p in sc[:3]], len(allp)
def borda(a, b):
    pts = collections.Counter
    for lst in (a, b):
        for r, (cfg, _) in enumerate(lst): pts[tuple(cfg)] += 3 - r
    return sorted(pts.items, key=lambda kv: (-kv[1], 0 if tuple(a[0][0]) == kv[0] else 1))
def run:
    out = {}
    for g, items in GROUPS.items:
        out[g] = {}
        for case in CASES:
            tA, sA = laneA(items, case, WA); tB, sB = laneB(items, case, WB); tA_exh, _ = laneB(items, case, WA); m = borda(tA, tB)
            out[g][case] = dict(items=items, A_top3=tA, B_top3=tB, A_steps=sA, B_evals=sB, A_matches_exhaustive_under_his_weights=(tA[0][0] == tA_exh[0][0]), A_gap_pct=100 * (1 - tA[0][1] / tA_exh[0][1]), merged_top3=[(list(c), p) for c, p in m[:3]])
            print(g, case, "A", tA[0][0], round(tA[0][1], 3), "B", tB[0][0], round(tB[0][1], 3), "A=exh" if out[g][case]["A_matches_exhaustive_under_his_weights"] else "A gap %.2f%%" % out[g][case]["A_gap_pct"], "merged", [c for c, _ in m[:1]])
    # per item: conditional top-3 given the merged-best configuration of its group, per case
    per = {}
    for g, items in GROUPS.items:
        for it in items:
            per[it] = {}
            for case in CASES:
                best = list(out[g][case]["merged_top3"][0][0]); i = items.index(it); rows = []
                for sb in subsets(it):
                    cfg = best[:]; cfg[i] = sb; rows.append((group_score(items, cfg, case, WA), group_score(items, cfg, case, WB), sb))
                ra = sorted(rows, key=lambda r: -r[0]); rb = sorted(rows, key=lambda r: -r[1]); pts = collections.Counter
                for lst in (ra, rb):
                    for r_, row in enumerate(lst[:3]): pts[row[2]] += 3 - r_
                per[it][case] = dict(A_order=[r[2] for r in ra[:3]], B_order=[r[2] for r in rb[:3]], merged=[s for s, _ in sorted(pts.items, key=lambda kv: (-kv[1], ra.index(next(r for r in ra if r[2] == kv[0]))))][:3])
    global PEN; sens = {}
    for pen in (0.95, 0.85, 0.75, 0.60):
        PEN = pen; multi = tot = 0; chg = []
        for g, items in GROUPS.items:
            for case in CASES:
                t, _ = laneB(items, case, WA); cfg = t[0][0]; multi += sum(len(s) > 1 for s in cfg); tot += len(cfg)
                base = out[g][case]["A_top3"][0][0]; chg += [it for it, a, b in zip(items, cfg, base) if a != b]
        sens[str(pen)] = dict(multi_option_picks=multi, picks=tot, items_changed_vs_0_95=len(chg))
    csens = {}
    PEN = 0.60
    for cw in (1.0, 3.0, 6.0, 12.0, 25.0):
        W2 = dict(WA, cost=cw); multi = tot = 0; allp = 0
        for g, items in GROUPS.items:
            for case in CASES:
                t, _ = laneB(items, case, W2); cfg = t[0][0]; multi += sum(len(s_) > 1 for s_ in cfg); tot += len(cfg)
        csens[str(cw)] = dict(cost_weight=cw, multi_option_picks=multi, picks=tot)
    PEN = 0.95; sens["cost_weight_sensitivity_at_pen_0.60"] = csens; print("sensitivity", sens)
    json.dump(dict(groups=out, per_item=per, perf=PERF, penalty_sensitivity=sens), open(CK + "/sealed25_combos.json", "w"), indent=1, default=str); return out, per
if __name__ == "__main__": run
