#!/usr/bin/env python3
""" brain structure race: every main brain has 3 sub-brains, all brains share a central store, plus shadows, reflections (sub-observers) and observers, best number of each swept.
Applied to three domains: software (Gleiryn), CPU core decode, quantum control rack (classical control only, flag Q). Queueing stand-in model (A): Sakasegawa M/M/c wait approximation, constants are assumptions.
Lane A = the structure swept with the coordinate-descent method; Lane B = standard flat worker pool with one central queue. Per-axis picks from the real BrainPool sims (T5 rows) are cited next to these in the report."""
import sys, os, json, math, itertools
OLD = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "work-race-2026-11-18")); sys.path.insert(0, OLD)
from race_common import coord_descent, Evaluator
DOM = {"software": dict(load={"worst": 5.0, "middle": 3.0, "best": 1.8}, lat_pow=1, err_w=50, dup={"worst": 0.30, "middle": 0.15, "best": 0.05}),
       "cpu_core": dict(load={"worst": 6.0, "middle": 3.8, "best": 2.2}, lat_pow=1, err_w=50, dup={"worst": 0.30, "middle": 0.15, "best": 0.05}),
       "quantum_ctl": dict(load={"worst": 4.0, "middle": 2.6, "best": 1.6}, lat_pow=2, err_w=200, dup={"worst": 0.30, "middle": 0.15, "best": 0.05})}
PEAK = {"worst": 0.35, "middle": 0.15, "best": 0.05}; E1 = {"worst": 0.02, "middle": 0.005, "best": 0.0005}
def wq(lam, c, mu):                                   # Sakasegawa approximation of M/M/c mean wait (service time units)
    if c <= 0: return 1e3
    rho = lam / (c * mu)
    if rho >= 0.995: return 1e3 * (1 + rho)
    return rho ** (math.sqrt(2 * (c + 1)) - 1) / (c * (1 - rho)) / mu
def vote_err(e, m):
    if m <= 2: return e
    return sum(math.comb(m, k) * e ** k * (1 - e) ** (m - k) for k in range(m // 2 + 1, m + 1))
def J(p, dom, case, lane):
    D = DOM[dom]; lam = D["load"][case]
    if lane == "A": m, s, store, a, r, o = p; subs = m * s
    else: n, a, o = p; m, subs, store, r, s = 1, n - 1, 1, 0, 0
    if m < 1: return 0.0
    gain = 0.12 * (1 - 0.5 ** (o + r)); ovh = 0.015 * (o + r)                     # learning speeds service, costs feed capacity
    mu_main, mu_sub = 1.0 * (1 + gain) * (1 - ovh), 0.5 * (1 + gain) * (1 - ovh)
    cap_sh = a * 0.5 * (1 + gain) * PEAK[case]                                      # shadows add capacity only at peak
    total = m + subs + a; extra = 0.06 + 0.003 * total if store else 0.0           # central store access + contention
    dup = 0.0 if store else D["dup"][case]                                          # no shared store: duplicated misses re-fetch (3x service)
    mu_eff = (m * mu_main + subs * mu_sub + cap_sh) / max(1, m + subs + (a * PEAK[case]))
    svc = (1 + extra + 2 * dup) / mu_eff
    if lane == "A" and not store:                                                   # partitioned: each main + its subs is its own pool
        c = 1 + s; W = wq(lam / m * (1 / mu_eff), c, 1.0)  if False else wq(lam / m, c + a * PEAK[case] / m, 1 / svc)
    else:
        c = m + subs + a * PEAK[case]; W = wq(lam, c, 1 / svc)
    hp = wq(0.1 * lam, m, 1 / ((1 + extra) / mu_main))                              # high priority share (10%) goes to the mains first
    lat = 0.5 * (svc + W) + 0.5 * (1 + extra) / mu_main + 0.5 * hp                  # blend of normal and high-priority latency
    err = vote_err(E1[case], m) * (0.7 ** r) * (0.9 ** (o - 1))
    cost = 1 + 0.08 * m + 0.015 * subs + 0.05 * a + 0.01 * (o + r) + (0.05 if store else 0.0)
    return 1.0 / (lat ** D["lat_pow"] * (1 + D["err_w"] * err) * cost)
def run:
    out = {}
    for dom in DOM:
        for case in ("worst", "middle", "best"):
            spA = [("m", [1, 2, 3, 4]), ("s", [0, 1, 2, 3, 4, 5, 6]), ("store", [0, 1]), ("a", [0, 1, 2, 3, 4]), ("r", [0, 1, 2, 3, 4]), ("o", [1, 2, 3, 4])]
            startA = (3, 3, 1, 2, 2, 1)
            evA = Evaluator(lambda pts: [J(p, dom, case, "A") for p in pts]); bA, jA, _ = coord_descent(spA, evA, startA, (("m", "s"), ("a", "r")))
            ptsB = list(itertools.product(range(1, 25), range(0, 5), (1, 2, 3, 4))); jB = [J(p, dom, case, "B") for p in ptsB]; kb = max(range(len(ptsB)), key=lambda i: jB[i])
            # the structure as asked (3 subs per main, central store) with only the counts swept: m, a, r, o
            fix = max(itertools.product(range(1, 5), range(0, 5), range(0, 5), range(1, 5)), key=lambda q: J((q[0], 3, 1, q[1], q[2], q[3]), dom, case, "A"))
            out[f"{dom}|{case}"] = dict(A=dict(best=dict(zip([n for n, _ in spA], bA)), J=jA, steps=evA.steps), A_his_start=J(startA, dom, case, "A"),
                                       A_3sub_store=dict(best=dict(zip(("m", "a", "r", "o"), fix)), J=J((fix[0], 3, 1, fix[1], fix[2], fix[3]), dom, case, "A")),
                                       B=dict(best=dict(zip(("workers", "shadows", "observers"), ptsB[kb])), J=jB[kb]), no_store_same_counts=J((fix[0], 3, 0, fix[1], fix[2], fix[3]), dom, case, "A"))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ck", "brain_all.json"), "w"), indent=1); return out
if __name__ == "__main__":
    for k, v in run.items: print(k, "A", v["A"]["best"], round(v["A"]["J"], 4), "| his3sub+store", v["A_3sub_store"]["best"], round(v["A_3sub_store"]["J"], 4), "| nostore", round(v["no_store_same_counts"], 4), "| B", v["B"]["best"], round(v["B"]["J"], 4))
