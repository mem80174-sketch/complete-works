#!/usr/bin/env python3
"""Run Lane A (Syldrun: coordinate descent in coupled groups, worst case first with warm start, observer-ordered knobs, learned store) and Lane B (optional: GP Bayesian optimisation, 3 seeds) on the combined-stack model, per workload x case x ingest tier.
Exhaustive scan of the whole (the-only) option space is the ground truth. Usage: cmb_run.py PASS  (PASS = 1,2,3: learned store carried over)"""
import sys, os, json, time, heapq, itertools, random
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19")
import cmb_model as M
from lane_util import lane_A, lane_B
TIERS = {"iso-bandwidth (m=1)": 1, "m up to 2": 2, "m up to 8 (free)": 8}
KINDS = {"mem": "cat", "omtune": "cat", "tim": "cat", "route": "cat"}
PAIRS = (("mem", "omtune"), ("mem", "m"), ("tim", "fz"), ("route", "mem"))
def space(mmax): return [(n, [x for x in v if n != "m" or x <= mmax]) for n, v in M.SPACE]
def canon(p):
    d = M.cfg_of(p)
    return not (d["mem"] == "HBM" and (d["omtune"] != "saved" or d["m"] != 1 or d["route"] != "saved"))
def exhaustive(wl, case, mmax, obj):
    top = []; per_n = {}; allon = None; n = 0
    for p in itertools.product(*[v for _, v in space(mmax)]):
        if not canon(p): continue
        j = M.Jp(p, wl, case, obj); d = M.cfg_of(p); ni = M.n_inv(d); n += 1
        if len(top) < 12: heapq.heappush(top, (j, p))
        elif j > top[0][0]: heapq.heapreplace(top, (j, p))
        if ni not in per_n or j > per_n[ni][0]: per_n[ni] = (j, p)
        if d["mem"] != "HBM" and d["tim"] != "public" and d["xchip"] and d["brains"] and d["core"] and not d["qubit"] and d["fz"] == 0 and (allon is None or j > allon[0]): allon = (j, p)
    return sorted(top, reverse=True), per_n, allon, n
def task(a):
    wl, tier, obj, counts, starts = a; mmax = TIERS[tier]; sp = space(mmax); out = {}; start = tuple(M.BASE[n] for n in M.NAMES); startA = start; gainsum = {}
    for case in M.CASES:                                                    # worst case first, warm start from the previous case's winner
        f = lambda p, c=case: M.Jp(p, wl, c, obj)
        bA, jA, stA, gains, order = lane_A(sp, f, startA, PAIRS, counts)
        for s0 in starts:                                                   # learned starts: winning configs from earlier passes (Syldrun's learned store), only those legal in this tier
            if all(s0[i] in dict(sp)[M.NAMES[i]] for i in range(len(s0))):
                b2, j2, st2, g2, _ = lane_A(sp, f, tuple(s0), PAIRS, counts); stA += st2
                if j2 > jA * (1 + 1e-12): bA, jA = b2, j2
        for k, v in gains.items: gainsum[k] = gainsum.get(k, 0) + v
        bestB = None; stB = 0
        for seed in (1, 2, 3):
            b, j, st = lane_B(sp, f, start, seed, 220); stB += st
            if bestB is None or j > bestB[1]: bestB = (b, j)
        top, per_n, allon, n = exhaustive(wl, case, mmax, obj)
        base = M.evaluate(M.BASE, wl, case); base = dict(base, J=M.Jp(tuple(M.BASE[n] for n in M.NAMES), wl, case, obj))
        out[case] = dict(A=dict(best=list(bA), J=jA, steps=stA, order=order), B=dict(best=list(bestB[0]), J=bestB[1], steps=stB), truth=dict(J=top[0][0], best=list(top[0][1])), top=[(j, list(p)) for j, p in top],
                         per_n={k: (v[0], list(v[1])) for k, v in per_n.items}, allon=(allon[0], list(allon[1])) if allon else None, space=n, base=dict(J=base["J"], tps=base["tps"], P=base["P"]))
        startA = bA
    return (wl, tier, obj), out, gainsum
if __name__ == "__main__":
    ps = sys.argv[1]; t0 = time.time; store = os.path.join(HERE, "learn_store.json")
    counts = json.load(open(store)) if (ps != "1" and os.path.exists(store)) else {}
    st_f = os.path.join(HERE, 'learn_starts.json'); starts = json.load(open(st_f)) if (ps not in ('1', '2') and os.path.exists(st_f)) else []
    jobs = [(wl, t, o, counts, starts) for o in ('speed', 'energy') for wl in M.WL for t in TIERS]
    with Pool(7) as pl: res = pl.map(task, jobs, chunksize=1)
    allc = dict(counts); R = {}
    for k, out, g in res:
        R["%s|%s|%s" % k] = out
        for a, b in g.items: allc[a] = allc.get(a, 0) + b
    json.dump(allc, open(store, "w"), indent=1)
    json.dump(dict(rows=R, wall=time.time - t0, counts=counts), open(os.path.join(HERE, f"ck_run_p{ps}.json"), "w"), default=str)
    json.dump(sorted({tuple(c['A']['best']) for rr in R.values for c in rr.values}), open(st_f, 'w'))
    ok = sum(1 for r in R.values for c in r.values if c["A"]["J"] >= c["truth"]["J"] * (1 - 1e-9)); okB = sum(1 for r in R.values for c in r.values if c["B"]["J"] >= c["truth"]["J"] * (1 - 1e-9))
    n = sum(len(r) for r in R.values); sa = sum(c["A"]["steps"] for r in R.values for c in r.values); sb = sum(c["B"]["steps"] for r in R.values for c in r.values)
    print("pass", ps, "cells", n, "A at truth", ok, "B at truth", okB, "A steps", sa, "B steps", sb, "wall %.1f" % (time.time - t0))
