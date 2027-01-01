#!/usr/bin/env python3
"""Q2 (): shadow copies sent right before each operation tell the controller to proceed or not. PHYSICS: an unknown quantum state cannot be copied (no-cloning), so a 'shadow' is modeled as a prepared/encoded
probe or a pre-check that sees the same noise at that moment (a probe qubit/ancilla in a KNOWN state, or the control pulse's classical twin), never a copy of the data state. A shadow only helps when the noise is correlated in time
between the probe and the operation (correlation rho below). Everything is an assumption (A); no qubit exists in the words and no quantum advantage is claimed (flag Q)."""
import sys, os, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.abspath(HERE + "/../work-race-2026-11-18"))
from race_common import Evaluator, coord_descent, bayes_opt
import random
CASE = {"worst": dict(b=0.30, pbad=0.20, pgood=1e-2, sens=0.75, rho=0.85, f=0.03, r=0.3), "mid": dict(b=0.10, pbad=0.10, pgood=1e-3, sens=0.88, rho=0.92, f=0.01, r=0.5), "best": dict(b=0.02, pbad=0.05, pgood=1e-4, sens=0.95, rho=0.97, f=0.002, r=0.7)}
CS = 0.2; TOP = 1.0                                           # time of one shadow check, one operation (op times)
def B(n, k, p): return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))
def shadow(c, n, k, R, w):
    C = CASE[c]; qd = C["sens"] * C["rho"]; qf = C["f"]
    if n == 0: return dict(err=C["b"] * C["pbad"] + (1 - C["b"]) * C["pgood"], time=TOP, shadows=0.0)
    pfb, pfg = B(n, k, qd), B(n, k, qf)
    def rec(state_bad, t):                                    # returns (error prob, expected time, expected shadows used) from this attempt on, for a given state
        flag = pfb if state_bad else pfg; chk = n * CS
        if t >= R: return (C["pbad"] if state_bad else C["pgood"], chk + TOP, n)
        eP, eT, eN = (C["pbad"] if state_bad else C["pgood"]), chk + TOP, n
        # branch: proceed
        err = (1 - flag) * (C["pbad"] if state_bad else C["pgood"]); tm = (1 - flag) * (chk + TOP); sh = (1 - flag) * n
        # branch: no-go, wait, state may clear (bad -> good w.p. r), try again
        nb = [(1.0, False)] if not state_bad else [(C["r"], False), (1 - C["r"], True)]
        for pr, st in nb:
            e2, t2, s2 = rec(st, t + 1); err += flag * pr * e2; tm += flag * pr * (chk + w + t2); sh += flag * pr * (n + s2)
        return err, tm, sh
    eb = rec(True, 0); eg = rec(False, 0)
    return dict(err=C["b"] * eb[0] + (1 - C["b"]) * eg[0], time=C["b"] * eb[1] + (1 - C["b"]) * eg[1], shadows=C["b"] * eb[2] + (1 - C["b"]) * eg[2])
def calib(c, N):
    C = CASE[c]
    if N is None: return shadow(c, 0, 0, 0, 0)
    beff = C["b"] * N / (N + 200.0); return dict(err=beff * C["pbad"] + (1 - beff) * C["pgood"], time=TOP + 20.0 / N, shadows=0.0)
ERRPRICE = 5000.0                                          # a failed operation costs a redo of a ~5,000-operation circuit (A); sensitivity run at 200 is in the report
def J(m, price=None): return (1 - m["err"]) / (m["time"] * (1 + 0.1 * m["shadows"])) / (1 + (price or ERRPRICE) * m["err"])      # throughput of good operations
def laneA(c):
    sp = [("n", [0, 1, 2, 3, 4, 5]), ("k", [1, 2, 3, 4, 5]), ("R", [0, 1, 2, 3, 4, 5, 6]), ("w", [2, 5, 10])]
    def f(p):
        n, k, R, w = p
        if n and k > n: return 0.0
        return J(shadow(c, n, k, R, w))
    ev = Evaluator(lambda pts: [f(tuple(p)) for p in pts]); res = [coord_descent(sp, ev, st, (("n", "k"), ("R", "w"))) for st in ((1, 1, 1, 5), (3, 1, 3, 2), (2, 2, 2, 5))]    # three starts (the one shadow; a wide pre-check; a voting pre-check)
    b, bj, _ = max(res, key=lambda r: r[1]); return b, bj, ev.steps
def laneB(c):
    sp = [("N", [10, 30, 100, 300, 1000, None])]; best = max(sp[0][1], key=lambda N: J(calib(c, N))); return best, J(calib(c, best))
if __name__ == "__main__":
    out = {}
    for c in CASE:
        b, bj, st = laneA(c); N, jb = laneB(c); mA = shadow(c, b[0], b[1], b[2], b[3]) if b[0] else shadow(c, 0, 0, 0, 0)
        out[c] = dict(A=dict(best=dict(zip(("shadows", "k_of_n", "retries", "wait"), b)), J=bj, steps=st, **mA), B=dict(best=f"calibrate every {N} ops" if N else "none", J=jb, **calib(c, N)), his_first=J(shadow(c, 1, 1, 1, 5)), none=J(shadow(c, 0, 0, 0, 0)), price200=dict(A=J(mA, 200), B=J(calib(c, N), 200), none=J(shadow(c, 0, 0, 0, 0), 200)),
                     winner="tie" if abs(bj - jb) / max(bj, jb) < 0.005 else ("A" if bj > jb else "B"), err_none=CASE[c]["b"] * CASE[c]["pbad"] + (1 - CASE[c]["b"]) * CASE[c]["pgood"])
        print(c, out[c]["A"]["best"], round(bj, 4), "err", mA["err"], "| B", out[c]["B"]["best"], round(jb, 4), "| none", round(out[c]["none"], 4), "|", out[c]["winner"])
    json.dump(out, open(HERE + "/ck/q2.json", "w"), indent=1)
