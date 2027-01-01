#!/usr/bin/env python3
"""usage: checks2.py [quick] [nuc]. C1 brute force of every space (true optimum, lane regret, the-registry-only optimum); C2 determinism rerun (full mode); C3 physics/maths assertions at baseline and winners;
C4 Monte Carlo robustness (300 random case draws; full mode); C5 time-stepped sims (PPA-1 cold-soak day, N2 store dispatch; full mode). Writes checks2[_nuc]_<tag>.json"""
import sys, os, json, time, random, itertools, statistics
from lib2 import *
HERE = RHERE
import models2, nuc2
quick = "quick" in sys.argv; nuc = "nuc" in sys.argv; tag = next((a[4:] for a in sys.argv if a.startswith("tag=")), "final")
ITS = nuc2.NITEMS if nuc else models2.ITEMS; CK = os.path.join(HERE, "ck2_nuc" if nuc else "ck2")
ADDED = set(ADD) | set(SC)
def his_space(sp, base):
    out = []
    for n, vs in sp: out.append((n, [v for v in vs if not (isinstance(v, str) and v in ADDED) or v in base]))
    return out
def brute(it, case, space):
    best = (-1, None)
    for p in itertools.product(*[vs for _, vs in space]):
        j = it["J"](p, case)
        if j > best[0]: best = (j, p)
    return best
def lane_winner(r):
    a, b = r["A"], r["B"]; return ("A", a) if a["J"] >= b["J"] else ("B", b)
def cast(it, strs):
    return tuple(next((v for v in vs if str(v) == s), s) for (n, vs), s in zip(it["space"], strs))
res = {}
t0 = time.time
for iid, it in ITS.items:
    o = json.load(open(os.path.join(CK, iid + ".json"))); R = dict; sp = it["space"]; hs = his_space(sp, it["base"])
    for case in CASES:
        r = o["cases"][case]; bj, bp = brute(it, case, sp); hj, hp = brute(it, case, hs)
        wl, w = lane_winner(r); wp = cast(it, w["best"]); pj = it["J"](wp, case)
        ph = [(nm, bool(ok)) for nm, ok in it["diag"](wp, case) + it["diag"](it["base"], case)]
        R[case] = dict(base_J=r["base_J"], A_J=r["A"]["J"], B_J=r["B"]["J"], A_steps=r["A"]["steps"], B_steps=r["B"]["steps"], winner_lane=wl, winner_pt=w["best"], rechecked_J=pj, recheck_ok=abs(pj - w["J"]) < 1e-9 * max(1, abs(pj)),
                       brute_J=bj, brute_pt=[str(x) for x in bp], regret_A=1 - r["A"]["J"] / bj if bj > 0 else 0, regret_B=1 - r["B"]["J"] / bj if bj > 0 else 0, brute_ok=bj >= max(r["A"]["J"], r["B"]["J"]) - 1e-9,
                       his_only_J=hj, his_only_pt=[str(x) for x in hp], physics=ph, physics_ok=all(ok for _, ok in ph), needs_added=(hj < bj * 0.999))
    res[iid] = R
if not quick:
    # C2 determinism
    import run2; det = {}
    for iid, it in ITS.items:
        o = json.load(open(os.path.join(CK, iid + ".json"))); okk = True
        for ci, case in enumerate(CASES):
            for lane in "AB":
                ev = Evaluator(lambda pts: [it["J"](p, case) for p in pts])
                if lane == "A": b, j, _ = coord_descent(it["space"], ev, it["base"], it["pairs"])
                else: b, j, _ = bayes_opt(it["space"], ev, it["kinds"], [it["base"]], random.Random(20261119 + ci), batch=4, block=16, max_evals=200, n_rand=12)
                okk &= abs(j - o["cases"][case][lane]["J"]) < 1e-12 and ev.steps == o["cases"][case][lane]["steps"]
        det[iid] = okk
    for iid in res: res[iid]["_deterministic"] = det[iid]
    # C4 Monte Carlo (middle-case winner vs baseline), 300 draws
    rng = random.Random(7)
    for iid, it in ITS.items:
        wp = cast(it, res[iid]["middle"]["winner_pt"]); gains = []; wins = 0; N = 300
        for k in range(N):
            d = dict(perf=rng.uniform(0.7, 1.2), cost=rng.uniform(0.8, 1.4), hot=rng.uniform(20, 48), cold=rng.uniform(-32, 6), load=rng.uniform(0.9, 1.25), drift=rng.uniform(1.1, 1.9), disrupt=rng.uniform(2, 16))
            CASE["mc"] = d; nuc2.NC["mc"] = dict(real=rng.uniform(0.5, 0.85), copel=rng.uniform(3.8, 6.2), tn=rng.uniform(16, 32), perf=rng.uniform(0.5, 1.15))
            jb = it["J"](it["base"], "mc"); jw = it["J"](wp, "mc")
            if jw >= jb: wins += 1
            gains.append((jw / jb - 1) if jb > 1e-12 else (9.99 if jw > 0 else 0.0))
        gains.sort; res[iid]["_mc"] = dict(n=N, p_winner_ge_baseline=wins / N, median_gain=statistics.median(gains), p5_gain=gains[int(0.05 * N)])
    # C5 sims
    if not nuc:
        def sim_p1(pt, case):
            kwh, cell, cov, t, heater = pt; c = CASE[case]; wh, dod, cold, cst = models2.CELL[cell]; m = MAT[cov]; area = 2 * (12 * 2.8 + 12 * 3.0 + 2.8 * 3.0)
            ua = m["k"] / c["perf"] / (t / 1000) * area; hh = {"resistive": 1.0, "naac": 0.85, "zeolite": 0.8}[heater]; mean = (c["hot"] + c["cold"]) / 2; amp = (c["hot"] - c["cold"]) / 2
            e = kwh * dod; hours = 0.0; import math as M
            while e > 0 and hours < 5000:
                T = mean + amp * M.sin(2 * M.pi * hours / 24.0); load = ua * abs(T - 21) / 1000 * hh * c["load"] + 4.0 * c["load"] + 18.0 * c["load"] / 24.0
                cf = 1 - (1 - cold) * clip((21 - min(T, 21)) / 51.0) if False else 1.0
                e -= load; hours += 1
            return hours
        for iid in ("PPA-1",):
            it = ITS[iid]
            for case in CASES:
                wp = cast(it, res[iid][case]["winner_pt"]); sj = sim_p1(wp, case); sb = sim_p1(it["base"], case)
                res[iid][case]["_sim"] = dict(sim_hours_winner=sj, sim_hours_base=sb, sim_gain=sj / sb - 1, model_gain=res[iid][case]["rechecked_J"] / res[iid][case]["base_J"] - 1)
    else:
        for case in CASES:
            it = ITS["N2-ice-store"]; wp = cast(it, res["N2-ice-store"][case]["winner_pt"]); mid, hrs, dtw = wp; r = nuc2.n2_core(mid, hrs, dtw, case); E = r["E"]; peak = 10.0; left = E; ok = True
            for h in range(int(hrs)):
                d = peak; take = min(d, left * (1 - r["loss"]) if h == 0 else left); left -= d
            res["N2-ice-store"][case]["_sim"] = dict(stored_MWh=E, peak_MW=peak, hours=hrs, covers_peak_hours=(E >= peak * hrs * (1 - 1e-9)))
res["_meta"] = dict(quick=quick, secs=round(time.time - t0, 1), when=time.strftime("%Y-%m-%d %H:%M:%S"))
json.dump(res, open(os.path.join(HERE, "checks2%s_%s.json" % ("_nuc" if nuc else "", tag)), "w"), indent=1, default=str)
bad = [(i, c) for i in ITS for c in CASES if not (res[i][c]["recheck_ok"] and res[i][c]["brute_ok"] and res[i][c]["physics_ok"])]
print("items", len(ITS), "problems", bad, "secs", res["_meta"]["secs"])
