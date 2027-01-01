#!/usr/bin/env python3
""" (verbatim): "" +  (link them, meet in the middle, same value). Extends link_race.py (kept unchanged) with the holder-count and kind options the words name:
n = 2 holders (the pair) or 3 (pair plus one extra), kind = same (HoldGates only) or mixed (a HoldGate and a latch: different failure modes, so a smaller common-mode share), rule = all-agree (hold and retry on any disagreement)
or vote (n=3: two of three, no retry on a single disagreement). Classical correlated link, NOT quantum entanglement. Lane B = standard: dual-rail + checker (n=2), or TMR / 5-modular redundancy with a voter, each side on its own clock edge.
All rates assumptions (A). J = (1 - fail) / time / (n/2 area) / (1 + 5000 x silent)."""
import sys, os, json, math, itertools, random
from lane_util import *
import link_race as L
PF = L.PF; PRICE = L.PRICE; CM = {"same": 0.10, "mixed": 0.02}
def metrics_A(case, n, kind, rule, win, R):
    if rule == "vote" and n < 3: return None
    pf = PF[case]; cm = CM[kind] * pf; pi = pf - cm; pu = 1 - (1 - L.unsync(case, win)) ** (n - 1)           # more holders, more arrivals that must meet inside the window
    if rule == "all":
        ok, allbad = (1 - pi) ** n, pi ** n; det_pf = 1 - ok - allbad; sil_pf = allbad
    else:
        ok = (1 - pi) ** 3 + 3 * pi * (1 - pi) ** 2; sil_pf = 1 - ok; det_pf = 0.0
    detected = pu + (1 - pu) * det_pf; silent = (1 - pu) * sil_pf + cm
    tries = sum(detected ** i for i in range(R + 1)); fail = detected ** (R + 1); time = (1 + 0.05 * win) * tries * (1 + 0.03 * (n - 2))
    return dict(silent=silent, time=time, fail=fail, unsync=pu, n=n)
def metrics_B(case, n, win, R):
    if n == 2: m = L.laneB_metrics(case, win, R); m["n"] = 2; return m
    pf = PF[case]; pu = L.unsync(case, win) ; k = n // 2 + 1
    wrong = sum(math.comb(n, i) * pf ** i * (1 - pf) ** (n - i) for i in range(k, n + 1)); silent = wrong + pu * 0.5 * 0.3
    return dict(silent=silent, time=(1 + 0.05 * win) * 1.2 * (1 + 0.03 * (n - 2)), fail=0.0, unsync=pu, n=n)
def J(m): return 0.0 if m is None else (1 - m["fail"]) / m["time"] / (m["n"] / 2.0) / (1 + PRICE * m["silent"])
SA = [("n", [2, 3]), ("kind", ["same", "mixed"]), ("rule", ["all", "vote"]), ("win", [0.05, 0.1, 0.2, 0.35, 0.5, 1.0, 2.0, 4.0]), ("R", [0, 1, 2, 3])]
SB = [("n", [2, 3, 5]), ("win", SA[3][1]), ("R", [0, 1, 2, 3])]
def run:
    out = {}
    for c in ("worst", "mid", "best"):
        evA = Evaluator(lambda pts: [J(metrics_A(c, *p)) for p in pts]); res = [coord_descent(SA, evA, st, (("n", "rule"), ("win", "R"))) for st in ((2, "same", "all", 0.35, 1), (3, "mixed", "vote", 0.35, 1), (3, "same", "all", 0.35, 1))]
        bA, jA, _ = max(res, key=lambda r: r[1]); evB = Evaluator(lambda pts: [J(metrics_B(c, *p)) for p in pts]); bB, jB, _ = coord_descent(SB, evB, (2, 0.349, 1), (("win", "R"),))
        tA = max(J(metrics_A(c, *p)) for p in itertools.product(*[v for _, v in SA])); tB = max(J(metrics_B(c, *p)) for p in itertools.product(*[v for _, v in SB]))
        old_model = L.J(L.laneA_metrics(c, 0.35, 1)); own = {f"n{n}/{kd}/{ru}": max(J(metrics_A(c, n, kd, ru, w, r)) for w in SA[3][1] for r in SA[4][1]) for n in (2, 3) for kd in ("same", "mixed") for ru in ("all", "vote") if not (ru == "vote" and n < 3)}
        old = own['n2/same/all']   # F-L1 fix: the pair-only baseline is now scored in the SAME model (same common-mode term), the pre- pair = two HoldGates (same kind, all-agree)
        mA = metrics_A(c, *bA); out[c] = dict(A=dict(best=dict(zip([n for n, _ in SA], bA)), J=jA, steps=evA.steps, **mA), B=dict(best=dict(zip([n for n, _ in SB], bB)), J=jB, steps=evB.steps, **metrics_B(c, *bB)), exhaustive=dict(A=tA, B=tB), pair_only_prev_J=old, old_separate_model_J=old_model, by_design=own, winner=winner(jA, jB))
        print(c, "A", out[c]["A"]["best"], round(jA, 4), "silent %.2e" % mA["silent"], "| B", out[c]["B"]["best"], round(jB, 4), "| truth", round(tA, 4), round(tB, 4), "| pair-only", round(old, 4), out[c]["winner"])
    json.dump(out, open(HERE + "/ck/link2.json", "w"), indent=1); return out
if __name__ == "__main__": run
