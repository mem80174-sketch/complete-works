#!/usr/bin/env python3
"""Phase 6 max pass for the cross-chip sharing model: Lane A = coordinate descent from 4 starts + best seen (the options only), Lane B = 5-seed GP BO (420 evals) over the wider list + exhaustive truth of the wider list. Merges into ck/xchip.json (keeps first-pass values as 'first')."""
import sys, os, json, itertools, random, time
import xchip_race as X
from lane_util import *
from multiprocessing import Pool
def job(a):
    fam, case = a; sc = X.scen(fam, case); names = [n for n, _ in X.SA]
    fA = lambda p: X.J(fam, case, X.kd(X.SA, p), sc); fB = lambda p: X.J(fam, case, X.kd(X.SB, p), sc)
    starts = [(0.0, "off", 0.0, 0.0, 0, 0, 8, "coarse", "pairs", 1.0), (1.0, "updown", 1.0, 1.0, 1, 1, 1, "fine", "central", 1.0), (0.5, "down", 0.5, 0.5, 1, 1, 2, "medium", "central", 1.0), (0.25, "updown", 0.0, 0.5, 1, 0, 4, "medium", "pairs", 1.1)]
    ev = Evaluator(lambda pts: [fA(tuple(p)) for p in pts]); best = None
    for st in starts:
        b, bj, _ = coord_descent(X.SA, ev, st, (("move", "period"), ("heat", "power"), ("clock", "power"), ("store", "shadow"), ("sense", "period")))
        if best is None or bj > best[1]: best = (b, bj)
    seen = max(ev.cache.items, key=lambda kv: kv[1])
    if seen[1] > best[1]: best = (seen[0], seen[1])
    evB = Evaluator(lambda pts: [fB(tuple(p)) for p in pts]); bB = None
    for sd in (3, 13, 23, 33, 43):
        b, bj, _ = bayes_opt(X.SB, evB, {}, [(0.0, "off", 0.0, 0.0, 0, 0, 8, "coarse", "pairs", "rule", 1.0)], random.Random(sd), batch=4, block=16, max_evals=420, n_rand=40, ncand=4000)
        if bB is None or bj > bB[1]: bB = (b, bj)
    seenB = max(evB.cache.items, key=lambda kv: kv[1])
    if seenB[1] > bB[1]: bB = (seenB[0], seenB[1])
    tA = max(fA(p) for p in itertools.product(*[v for _, v in X.SA])); tB = max(fB(p) for p in itertools.product(*[v for _, v in X.SB]))
    return (fam, case), dict(A=dict(best=dict(zip(names, map(str, best[0]))), J=best[1], steps=ev.steps), B=dict(best=dict(zip([n for n, _ in X.SB], map(str, bB[0]))), J=bB[1], steps=evB.steps), exhaustive_A=tA, exhaustive_B=tB)
if __name__ == "__main__":
    t0 = time.time; keys = [(f, c) for c in ("worst", "mid", "best") for f in X.FAM]
    with Pool(6) as pl: res = dict(pl.map(job, keys))
    R = json.load(open(HERE + "/ck/xchip.json")); out = {}
    for (f, c), v in res.items:
        k = f"{f}|{c}"; r = R[k]; r.setdefault("first", dict(A=r["A"]["J"], B=r["B"]["J"], exhaustive_A=r["exhaustive_A"]))
        for lane in ("A", "B"):
            if v[lane]["J"] > r[lane]["J"] * (1 + 1e-12):
                m, _ = X.simulate(f, c, X.kd(X.SA if lane == "A" else X.SB, tuple(next(x for x in dict(X.SA + X.SB)[n] if str(x) == v[lane]["best"][n]) for n in (dict(X.SA) if lane == "A" else dict(X.SB)))), X.scen(f, c)); r[lane].update(best=v[lane]["best"], J=v[lane]["J"], m=m)
            r[lane]["steps_p6"] = v[lane]["steps"]
        r["exhaustive_A"] = max(r["exhaustive_A"], v["exhaustive_A"]); r["exhaustive_B"] = v["exhaustive_B"]; r["winner"] = winner(r["A"]["J"], r["B"]["J"]); out[k] = r
    json.dump(out, open(HERE + "/ck/xchip.json", "w"), indent=1, default=str); json.dump(dict(wall=time.time - t0), open(HERE + "/ck/xchip_p6_time.json", "w"))
    for k, r in out.items: print(k, "A %.4f (first %.4f) B %.4f (first %.4f) exhA %.4f exhB %.4f %s" % (r["A"]["J"], r["first"]["A"], r["B"]["J"], r["first"]["B"], r["exhaustive_A"], r["exhaustive_B"], r["winner"]))
