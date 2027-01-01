#!/usr/bin/env python3
"""Q3 (), the coldest stage (10-20 mK): what makes it smaller or cheaper. the answer as relayed: scaled-down simulations (build and test small, scale up), insulation, and thin spreading.
Stand-in model (all numbers A; conduction integrals are rounded textbook-order values, check NIST/Ekin before any use; no mK hardware exists in the words, so this is a sizing study, not a design):
 stage plate radius r holds N = 4 qubits/cm2 * pi r2; heat on the stage = dissipation (5 nW/qubit) + support conduction + radiation/inleak (cut by insulation layers) + wiring; the plate temperature must stay <= 15 mK,
 including the temperature step across the spreading film; cooling power needed scales with load and cost with power^0.8 plus plate volume, insulation and film. A scaled-down simulation at 1/s of the size costs 1/s3 as much
 but leaves an extrapolation margin that grows with s. J = qubits held per unit total cost (hardware + simulation)."""
import sys, os, json, math, time, itertools
from multiprocessing import Pool
from lane_util import *
from swstack.learning import LearnedStore
CS = {"worst": dict(leak=1.6, eff=0.8, ext=1.5), "mid": dict(leak=1.0, eff=1.0, ext=1.0), "best": dict(leak=0.7, eff=1.1, ext=0.7)}
SUP = {"stainless tube": (2.0e-3, 1.0), "kevlar cord": (4.0e-4, 0.8), "CFRP tube": (5.0e-4, 0.9), "foil-aerogel stack": (1.0e-4, 0.3), "glass-fibre epoxy": (6.0e-4, 0.6)}   # (conduction integral 100->20 mK W/m (A), relative strength)
def model(p, case):
    r, sup, nins, tf, ss = p; c = CS[case]; area = math.pi * r * r; N = 4.0 * area; I, strength = SUP[sup]
    A_s = 3 * (1.0e-7 * (r / 5.0) ** 2) / strength                                                 # three supports sized for plate mass (A)
    cond = A_s / 0.08 * I * c["leak"]; rad = 2.0e-8 * (area / 78.5) * c["leak"] / (1 + 0.8 * nins); wire = 1.0e-9 * N * c["leak"]
    Q = 5e-9 * N + cond + rad + wire
    dT = 0.0 if tf == 0 else 1e-3 * (r / 5.0) ** 2 / (1 + tf / 100.0)                             # K step across the plate with a thin spreading film of tf nm (A); no film = 1.5 mK per (r/5)^2
    if tf == 0: dT = 1.5e-3 * (r / 5.0) ** 2
    Tb = 0.015 - dT
    if Tb < 0.006: return 0.0
    Qc20 = Q / ((Tb / 0.020) ** 2) / c["eff"]                                                       # cooling power needed at 20 mK
    margin = 1.0 + 0.04 * (ss - 1) ** 1.2 * c["ext"]                                                # extrapolation margin from the scaled-down sim
    hw = (Qc20 * 1e6 * margin) ** 0.8 + 0.002 * r ** 3 + 0.4 * nins + 0.002 * tf ** 0.7 * r * 0.1
    sim = 0.3 * hw / (ss ** 3) + 0.05 * hw
    return N / (hw + sim)
SA = [("r", [2, 3, 5, 8, 12]), ("sup", ["kevlar cord", "CFRP tube", "foil-aerogel stack"]), ("n", [0, 2, 4, 8]), ("tf", [0, 50, 100, 200, 500]), ("ss", [1, 2, 4, 8])]
SB = [("r", [1.5, 2, 3, 4, 5, 6, 8, 10, 12, 16]), ("sup", list(SUP)), ("n", [0, 1, 2, 4, 6, 8, 12]), ("tf", [0, 20, 50, 100, 200, 500, 1000]), ("ss", [1, 2, 3, 4, 6, 8, 12])]
def cell(args):
    case, oc = args; f = lambda p: model(p, case); t0 = time.time; bA, jA, sA, g, ordn = lane_A(SA, f, (5, "CFRP tube", 0, 0, 1), (("r", "tf"), ("n", "sup")), oc); tA = time.time - t0
    t0 = time.time; bB, jB, sB = lane_B(SB, f, (5, "stainless tube", 0, 0, 1), 20261119, 200); tB = time.time - t0
    pts = list(itertools.product(*[v for _, v in SB])); jT = max(f(p) for p in pts); base = f((5, "stainless tube", 0, 0, 1)); one = {k: max(f(p) for p in pts if p[i] == bA[i] ) for i, k in enumerate(("r",))}
    # ablation: take away one of the three ideas from lane A's best (scaled sim -> ss=1; insulation -> n=0; thin spread -> tf=0)
    ab = {"no scaled sim": f(bA[:4] + (1,)), "no insulation": f(bA[:2] + (0,) + bA[3:]), "no thin spread": f(bA[:3] + (0,) + bA[4:]), "stainless supports instead": f((bA[0], "stainless tube") + bA[2:])}
    return case, dict(A=dict(best=list(bA), J=jA, steps=sA, secs=round(tA, 3), order=ordn), B=dict(best=list(bB), J=jB, steps=sB, secs=round(tB, 3)), truth_J=jT, base_J=base, ablation_A=ab, winner=winner(jA, jB), gains=g)
def run(store_path):
    store = LearnedStore(store_path); st, _ = store.load; counts = (st or {}).get("observer", {}).get("counts", {})
    with Pool(3) as pool: res = pool.map(cell, [(c, {n: counts.get(f"Q3|{n}", 0) for n, _ in SA}) for c in CS])
    newc = dict(counts)
    for case, r in res:
        for n, c in r["gains"].items: newc[f"Q3|{n}"] = newc.get(f"Q3|{n}", 0) + c
    store.save({"observer": {"counts": newc, "runs": (st or {}).get("observer", {}).get("runs", 0) + 1}, "brains": {"learned": {}, "learned_seen": 0}}); return dict(res)
if __name__ == "__main__":
    out = run(HERE + "/ck/cold.store"); json.dump(out, open(HERE + "/ck/coldstage.json", "w"), indent=1, default=str)
    for c, v in out.items: print(c, "A", v["A"]["best"], round(v["A"]["J"], 2), "B", v["B"]["best"], round(v["B"]["J"], 2), "truth", round(v["truth_J"], 2), "base", round(v["base_J"], 2), v["winner"], v["ablation_A"])
