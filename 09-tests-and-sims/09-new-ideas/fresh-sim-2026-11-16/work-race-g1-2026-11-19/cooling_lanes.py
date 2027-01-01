#!/usr/bin/env python3
""": cooling race in both lanes. Unified space = {the current cooling | freezer-style vapor compression} x refrigerant x supply temp x the five enhancements. Lane A = Syldrun coordinate descent (with pair moves),
Lane B = Bayesian optimisation; ground truth = exhaustive scan (cooling_race.best_cell). 3 representative cells per climate and case (Gen-1|today C, Gen-1|near M, Gen-2|ceiling P)."""
import sys, os, json, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.abspath(HERE + "/../work-race-2026-11-18"))
import cooling_race as CR
from race_common import Evaluator, coord_descent, bayes_opt
SP = [("mode", ["the", "fz"]), ("ref", list(CR.REF)), ("ts", [25, 20, 15, 10, 5, 0, -10, -20, -30]), ("fan", [0, 1]), ("wheel", [0, 1]), ("site", [0, 1]), ("store", [0, 1]), ("loops", [0, 1])]
def mk(Q, TBs, tamb, case):
    def f(p):
        mode, ref, ts, fan, wheel, site, store, loops = p
        if mode == "the": 
            if ref != "R134a" or ts != 25 or wheel: return 0.0                               # the setups have no refrigerant: the redundant knobs are pinned so the point is one design
        o = CR.cell(Q, TBs, tamb, mode, ref=ref, ts=ts, fan=fan, wheel=wheel, site=site, store=store, loops=loops, case=case)
        return 0.0 if o is None else o[0] / (Q + o[1])
    return f
def main:
    out = {}; reps = [("Gen-1_today", "C"), ("Gen-1_near", "M"), ("Gen-2_ceiling", "P")]
    for case in ("worst", "mid", "best"):
        for clim, T3 in CR.CLIM.items:
            ta = T3[CR.CASE_I[case]]
            for tier, L in reps:
                r = json.load(open(CR.OLD + f"/ck_A/t1_{tier}.json")) if case == "worst" else json.load(open(CR.CK + f"/t1_A_{tier}_{case}.json")); f = r["final"][case] if case == "worst" else r["final"]
                Q, TBs = f[L]["wall_kW"], f[L]["TBs"]; fn = mk(Q, TBs, ta, case); start = ("the", "R134a", 25, 0, 0, 0, 0, 0)
                evA = Evaluator(lambda pts: [fn(tuple(p)) for p in pts]); bA, jA, _ = coord_descent(SP, evA, start, (("mode", "ts"), ("fan", "wheel"), ("site", "store")))
                evB = Evaluator(lambda pts: [fn(tuple(p)) for p in pts]); bB, jB, _ = bayes_opt(SP, evB, {"mode": "cat", "ref": "cat"}, [start], random.Random(7), max_evals=120, n_rand=16, ncand=1200)
                the = CR.best_cell(Q, TBs, ta, "the", case); fz = CR.best_cell(Q, TBs, ta, "fz", case); truth = max(the[0], fz[0] if fz else 0)
                w = "tie" if abs(jA - jB) / max(jA, jB) < 0.005 else ("A" if jA > jB else "B")
                out[f"{clim}|{case}|{tier}|{L}"] = dict(A=dict(best=list(bA), J=jA, steps=evA.steps), B=dict(best=list(bB), J=jB, steps=evB.steps), truth=truth, his_only=the[0], freezer_only=fz[0] if fz else None, winner=w, keeps="the" if the[0] >= (fz[0] if fz else 0) * 1.005 else "freezer-enhanced")
        print(case, "done", flush=True)
    json.dump(out, open(HERE + "/ck/cooling_lanes.json", "w"), indent=1, default=str)
    import collections; c = collections.Counter(v["winner"] for v in out.values); k = collections.Counter(v["keeps"] for v in out.values); print(dict(c), dict(k))
if __name__ == "__main__": main
