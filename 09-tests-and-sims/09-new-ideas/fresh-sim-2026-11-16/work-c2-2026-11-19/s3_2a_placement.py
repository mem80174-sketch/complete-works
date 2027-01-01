#!/usr/bin/env python3
"""C2 / S3-2a: where the coldest stage sits. The three placements, run through the cold-stage model (coldstage_race.model: insulation, thin spreading film, scaled-down sims),
each placement changing only the two terms the placement can change: the radiation/in-leak term and the step across the film; plus the support-conduction term for immersion.
Stand-in factors are (A), so the result is a ranking under assumed factors, shown as how often each placement wins when every factor is drawn from a wide range (x0.5 to x2 of the middle value).
Mid factors (A): vented case: rad x0.30, film step x1.0, support x1.0 | immersed in cold liquid: rad x0.05, film step x0.0, support x1.5 (liquid contact) | beside the liquid joined by thin film: rad x0.60, film step x1.3, support x1.0.
Same worst/mid/best leak cases as coldstage_race. Both lanes are not needed (ranking of 3), exhaustive over the knob grid is the ground truth."""
import sys, os, json, math, itertools, random
sys.path.insert(0, "../work-race-g1-2026-11-19")
import coldstage_race as Q
PL = {"A vented case": dict(rad=0.30, step=1.0, sup=1.0), "B in the cold liquid": dict(rad=0.05, step=0.0, sup=1.5), "C beside liquid + thin film": dict(rad=0.60, step=1.3, sup=1.0)}
def model(p, case, f):
    r, sup, nins, tf, ss = p; c = Q.CS[case]; area = math.pi * r * r; N = 4.0 * area; I, strength = Q.SUP[sup]
    A_s = 3 * (1.0e-7 * (r / 5.0) ** 2) / strength
    cond = A_s / 0.08 * I * c["leak"] * f["sup"]; rad = 2.0e-8 * (area / 78.5) * c["leak"] / (1 + 0.8 * nins) * f["rad"]; wire = 1.0e-9 * N * c["leak"]
    Q_ = 5e-9 * N + cond + rad + wire
    dT = (1.5e-3 * (r / 5.0) ** 2 if tf == 0 else 1e-3 * (r / 5.0) ** 2 / (1 + tf / 100.0)) * f["step"]
    Tb = 0.015 - dT
    if Tb < 0.006: return 0.0
    Qc20 = Q_ / ((Tb / 0.020) ** 2) / c["eff"]; margin = 1.0 + 0.04 * (ss - 1) ** 1.2 * c["ext"]
    hw = (Qc20 * 1e6 * margin) ** 0.8 + 0.002 * r ** 3 + 0.4 * nins + 0.002 * tf ** 0.7 * r * 0.1
    sim = 0.3 * hw / (ss ** 3) + 0.05 * hw
    return N / (hw + sim)
GRID = list(itertools.product(*[v for _, v in Q.SB]))
GRID_S = list(itertools.product(*[v for _, v in Q.SA]))
def best(case, f, G=None):
    j = max(G or GRID, key=lambda p: model(p, case, f)); return model(j, case, f), j
base = lambda case: max(model(p, case, dict(rad=1.0, step=1.0, sup=1.0)) for p in GRID)       # plain stage: no placement effect
out = {"mid_factors": {}, "win_share": {}}
for case in Q.CS:
    out["mid_factors"][case] = {k: dict(J=best(case, f)[0], cfg=list(best(case, f)[1]), vs_plain=best(case, f)[0] / base(case) - 1) for k, f in PL.items}
rnd = random.Random(20261119); wins = {c: {k: 0 for k in PL} for c in Q.CS}; N = 100
for case in Q.CS:
    for _ in range(N):
        fs = {k: {x: v * math.exp(rnd.uniform(math.log(0.5), math.log(2))) for x, v in f.items} for k, f in PL.items}
        js = {k: best(case, f, GRID_S)[0] for k, f in fs.items}; wins[case][max(js, key=js.get)] += 1
out["win_share"] = {c: {k: v / N for k, v in w.items} for c, w in wins.items}
json.dump(out, open("s3_2a_placement.json", "w"), indent=1)
for c in Q.CS: print(c, {k: (round(v["J"], 3), round(v["vs_plain"], 3)) for k, v in out["mid_factors"][c].items}, out["win_share"][c])
