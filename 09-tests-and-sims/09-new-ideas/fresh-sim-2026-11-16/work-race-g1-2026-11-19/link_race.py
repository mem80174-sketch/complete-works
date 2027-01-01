#!/usr/bin/env python3
""" (card 1): paired HoldGates/latches LINKED so they meet at a shared midpoint at the same time and resolve to the same value. HONEST NAME: a classical correlated (entanglement-like) link, the component,
NOT quantum entanglement (nothing here is a superposition, a Bell correlation or a quantum state). Timing skew comes from Syldrun's own lane-timing model (swstack.common.TIMING, translator.timing.sigma_total_ps).
Lane A = the linked holder (the link sees both arrivals, waits for both inside a meeting window, passes the shared value only if both agree, else holds and retries). Lane B = standard dual-rail pair with a
synchronizer and a checker (no shared midpoint: each side samples on its own clock edge). All fault rates and costs are assumptions (A)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/workspace/legal/10-software-code"); sys.path.insert(0, os.path.abspath(HERE + "/../work-race-2026-11-18"))
from swstack import common as CO
from swstack.translator import timing as TM
from race_common import Evaluator, coord_descent
PF = {"worst": 4e-3, "mid": 1e-3, "best": 1e-4}; PRICE = 5000.0; CB = 0.99
CN = {"worst": "worst", "mid": "middle", "best": "best"}
def Q(x): return 0.5 * math.erfc(x / math.sqrt(2))
def sig(case): return TM.sigma_total_ps(CN[case], 32)
def unsync(case, win_ui):                                   # P(|t1 - t2| > window), each arrival ~ N(0, sigma): difference sigma*sqrt2
    UI = CO.TIMING[CN[case]]["UI"]; return 2 * Q(win_ui * UI / (sig(case) * math.sqrt(2)))
def laneA_metrics(case, win_ui, R):
    pf = PF[case]; pu = unsync(case, win_ui); detected = pu + 2 * pf * (1 - pf) * (1 - pu)         # unsynced or disagreeing -> hold and retry
    silent = pf * pf * (1 - pu)                                                                       # both sides wrong the same way: the only silent error
    ok1 = 1 - detected; tries = sum(detected ** i for i in range(R + 1)); fail = detected ** (R + 1)   # expected attempts, probability all attempts fail (flagged to the next layer)
    time = (1 + 0.05 * win_ui) * tries; return dict(silent=silent, time=time, fail=fail, unsync=pu)
def laneB_metrics(case, win_ui, R):
    pf = PF[case]; pu = unsync(case, win_ui); mism = pu * 0.5 + 2 * pf * (1 - pf)                    # each side samples on its own edge: out-of-window -> random value
    silent = mism * (1 - CB) + pf * pf; detected = mism * CB
    tries = sum(detected ** i for i in range(R + 1)); fail = detected ** (R + 1); return dict(silent=silent, time=(1 + 0.05 * win_ui) * tries * 1.15, fail=fail, unsync=pu)   # +15% checker and synchronizer delay
def J(m): return (1 - m["fail"]) / m["time"] / (1 + PRICE * m["silent"])
def run:
    out = {}
    for c in ("worst", "mid", "best"):
        sp = [("win", [0.05, 0.1, 0.2, 0.35, 0.5, 1.0, 2.0, 4.0]), ("R", [0, 1, 2, 3])]
        evA = Evaluator(lambda pts: [J(laneA_metrics(c, *p)) for p in pts]); bA, jA, _ = coord_descent(sp, evA, (0.35, 1), (("win", "R"),))
        evB = Evaluator(lambda pts: [J(laneB_metrics(c, *p)) for p in pts]); bB, jB, _ = coord_descent(sp, evB, (0.349, 1), (("win", "R"),))
        # skew sweep (modeled sigma x1, x3, x10) at each lane's winner
        sk = {f"x{s}": dict(A=laneA_metrics(c, *bA)["unsync"], B=laneB_metrics(c, *bB)["unsync"]) for s in (1,)}
        sweep = {}
        for sc in (1, 3, 10):
            old = TM.sigma_total_ps
            TM.sigma_total_ps = lambda case, nbits=32, sc=sc, old=old: old(case, nbits) * sc
            sweep[f"sigma x{sc}"] = dict(A=J(laneA_metrics(c, *bA)), B=J(laneB_metrics(c, *bB)), A_unsync=laneA_metrics(c, *bA)["unsync"], B_unsync=laneB_metrics(c, *bB)["unsync"]); TM.sigma_total_ps = old
        # Monte Carlo of Lane A at its winner: both holders get the same bit, same-time arrival, shared resolution
        rng = random.Random(4); n = 400000; UI = CO.TIMING[CN[c]]["UI"]; s = sig(c); mA = laneA_metrics(c, *bA); R = bA[1]; win = bA[0] * UI; silent = 0; fails = 0; tt = 0
        for _ in range(n):
            for att in range(R + 1):
                tt += 1; t1, t2 = rng.gauss(0, s), rng.gauss(0, s); f1, f2 = rng.random < PF[c], rng.random < PF[c]
                if abs(t1 - t2) <= win and f1 == f2:
                    silent += f1 and f2; break                       # same wrong value on both: silent
            else: fails += 1
        out[c] = dict(A=dict(best=dict(window_UI=bA[0], retries=bA[1]), J=jA, **mA), B=dict(best=dict(window_UI=bB[0], retries=bB[1]), J=jB, **laneB_metrics(c, *bB)), winner="tie" if abs(jA - jB) / max(jA, jB) < 0.005 else ("A" if jA > jB else "B"),
                      skew_sweep=sweep, mc=dict(silent_mc=silent / n, silent_formula=mA["silent"], fail_mc=fails / n, fail_formula=mA["fail"], attempts_mc=tt / n, attempts_formula=mA["time"] / (1 + 0.05 * bA[0])))
        print(c, "A", out[c]["A"]["best"], round(jA, 4), "B", out[c]["B"]["best"], round(jB, 4), out[c]["winner"], "mc", out[c]["mc"])
    json.dump(out, open(HERE + "/ck/link.json", "w"), indent=1); return out
if __name__ == "__main__": run
