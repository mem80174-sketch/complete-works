#!/usr/bin/env python3
"""FINAL combine run. usage: FM_MODE=the|n1|asst fm_run.py  -> ck/fm_<mode>.json. Per workload x ingest tier x objective x case: Lane A (Syldrun), Lane B (3-seed GP BO), exhaustive truth over the REDUCED space
(qp in {0,1}, ql=0, qubit=0: the other quantum bits, secure link/timing and the qubit-support load are cost-only in this model, so J can only fall when they are on; proven in fm_dominance check) and the public Vera Rubin NVL72 baseline."""
import os, sys, json, time, heapq, itertools, random
from multiprocessing import Pool
FIN = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-final-2026-11-19"; CMB = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-combine-2026-11-19"
sys.path.insert(0, FIN); sys.path.insert(0, CMB); os.environ["OMP_NUM_THREADS"] = "1"
import fm as M
from lane_util import lane_A, lane_B
MODE = M.MODE
TIERS = {"iso-bandwidth (m=1)": 1, "m up to 2": 2, "m up to 8 (free)": 8}
PAIRS = (("mem", "omtune"), ("mem", "m"), ("tim", "fz"), ("route", "mem"), ("base", "tim"), ("qp", "route"), ("pyk", "fz"))
def space(mmax, reduced=False):
    out = []
    for n, v in M.SPACE:
        v = [x for x in v if n != "m" or x <= mmax]
        if reduced and n == "qp": v = [0, 1]
        if reduced and n in ("ql", "qubit"): v = [0]
        out.append((n, v))
    return out
def canon(p):
    d = M.cfg_of(p); return not (d["mem"] == "HBM" and (d["omtune"] != "saved" or d["m"] != 1 or d["route"] != "saved"))
def exhaustive(wl, case, mmax, obj):
    top = []; n = 0
    for p in itertools.product(*[v for _, v in space(mmax, True)]):
        if not canon(p): continue
        j = M.Jp(p, wl, case, obj); n += 1
        if len(top) < 12: heapq.heappush(top, (j, p))
        elif j > top[0][0]: heapq.heapreplace(top, (j, p))
    return sorted(top, reverse=True), n
def task(a):
    wl, tier, obj, counts = a; mmax = TIERS[tier]; sp = space(mmax); out = {}; start = tuple(M.BASE[n] for n in M.NAMES); startA = start
    for case in M.CASES:
        f = lambda p, c=case: M.Jp(p, wl, c, obj)
        # Lane A (Syldrun) = coordinate descent with pair moves, MULTI-START: from the baseline, from the previous case's best, and 200 seeded random starts (deterministic); keeps the best. Never below its own baseline start.
        rg = random.Random(7); starts = [start, startA] + [tuple(rg.choice(v) for _, v in sp) for _ in range(200)]; bA = None; stA = 0; jA = -1
        for s0 in starts:
            b0, j0, s1, gains0, order0 = lane_A(sp, f, s0, PAIRS, counts); stA += s1
            if j0 > jA: bA, jA, gains, order = b0, j0, gains0, order0
        bB = None; stB = 0
        for sd in (11, 22, 33):
            b, j, s = lane_B(sp, f, start, sd, 240); stB += s
            if bB is None or j > bB[1]: bB = (b, j)
        if MODE == 'asst' or os.environ.get('FM_NOEXH'):   # comparison column only: no exhaustive scan (space too large); Lane A / B best, labelled
            bb = bA if jA >= bB[1] else bB[0]; top, n = [(max(jA, bB[1]), tuple(bb))], 0
        else: top, n = exhaustive(wl, case, mmax, obj)
        base = M.evaluate(M.BASE, wl, case); bestc = M.cfg_of(top[0][1]); tb = M.evaluate(bestc, wl, case)
        out[case] = dict(A=dict(best=list(bA), J=jA, steps=stA), B=dict(best=list(bB[0]), J=bB[1], steps=stB), truth=dict(J=top[0][0], best=list(top[0][1])), top=[(j, list(p)) for j, p in top[:6]], n_exh=n,
                         base=dict(J=base["J"], Jp=f(start), tps=base["tps"], P=base["P"], ept=base["ept"]), best=dict(tps=tb["tps"], P=tb["P"], ept=tb["ept"], R=tb["R"], Tj=tb["Tj"], f=tb["f"]))
        startA = bA
    return (wl, tier, obj), out
if __name__ == "__main__":
    t0 = time.time; counts = json.load(open(CMB + "/learn_store.json")) if os.path.exists(CMB + "/learn_store.json") else {}
    jobs = [(wl, t, o, counts) for o in ("speed", "energy") for wl in M.WL for t in TIERS]
    with Pool(7) as pl: res = pl.map(task, jobs, chunksize=1)
    R = {"%s|%s|%s" % k: v for k, v in res}
    json.dump(dict(mode=MODE, rows=R, wall=time.time - t0, tims=M.TIMS, bases=list(M.BASES)), open(FIN + f"/ck/fm_{MODE}" + os.environ.get("FM_TAG", "") + ".json", "w"), default=str)
    n = sum(len(r) for r in R.values); okA = sum(1 for r in R.values for c in r.values if c["A"]["J"] >= c["truth"]["J"] * 0.995); okB = sum(1 for r in R.values for c in r.values if c["B"]["J"] >= c["truth"]["J"] * 0.995)
    print(MODE, "cells", n, "A within 0.5% of truth", okA, "B", okB, "wall %.0f" % (time.time - t0))
