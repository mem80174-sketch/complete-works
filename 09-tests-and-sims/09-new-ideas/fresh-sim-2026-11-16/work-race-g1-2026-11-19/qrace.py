#!/usr/bin/env python3
"""Qubit / quantum-side stand-in races (all classical support; NO qubit physics; flag Q). Lane A = the saved classical majority vote / the fibre line (claim 77), tuned with the coordinate-descent method;
Lane B = standard methods. Inputs marked (A) are assumptions, material conduction integrals are rounded textbook-order values (flag: check against NIST/Ekin before any use)."""
import sys, os, json, math, time, random
OLD = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "work-race-2026-11-18")); sys.path.insert(0, OLD)
from race_common import coord_descent, Evaluator
E0 = {"worst": 1e-2, "mid": 1e-3, "best": 1e-4}                       # single-read readout error (the saved cases, ALL-INVENTIONS-PASS)
def vote_err(e, n): return sum(math.comb(n, k) * e**k * (1 - e)**(n - k) for k in range(n // 2 + 1, n + 1))
def sprt(e, m):                                                         # lead-margin stopping: stop when one outcome leads by m (gambler's ruin)
    r = (1 - e) / e; pw = 1.0 / (1.0 + r**m); pc = 1 - pw; mu = 1 - 2 * e; return pw, m * (pc - pw) / mu
TARGET = 1e-6                                                           # required readout error (A)
def J6(err, reads): return (1.0 / reads) if err <= TARGET else 0.0        # fewest reads (time, energy) that still meets the error target
def t6(lane, case):
    e = E0[case]
    if lane == "A":
        sp = [("n", list(range(1, 16, 2)))]; J = lambda p: J6(vote_err(e, p[0]), p[0]); start = (3,)
        ev = Evaluator(lambda pts: [J(p) for p in pts]); b, bj, _ = coord_descent(sp, ev, start); return dict(lane=lane, case=case, best=f"majority of {b[0]}", err=vote_err(e, b[0]), reads=b[0], J=bj, J_base=J(start), steps=ev.steps)
    sp = [("m", list(range(1, 11)))]; J = lambda p: J6(*sprt(e, p[0])); ev = Evaluator(lambda pts: [J(p) for p in pts]); b = max(sp[0][1], key=lambda m: J((m,))); ev(([(m,) for m in sp[0][1]]))
    pw, T = sprt(e, b); return dict(lane=lane, case=case, best=f"lead-by-{b} stop", err=pw, reads=T, J=J((b,)), J_base=J6(vote_err(e, 3), 3), steps=ev.steps)
# T7 cold-stage line: heat on the 4 K stage per line, lines supported by a 1.5 W (A) stage budget; integrals of k dT, W/m, rounded (A)
INT = {"fibre_silica": (9, 240), "ss_coax": (170, 3070), "phbronze_coax": (450, 12000), "nbti_line": (150, 2500), "cu_line": (25000, 170000)}   # (4-50 K, 50-300 K)
DISS = {"fibre_silica": 20e-6, "ss_coax": 0.0, "phbronze_coax": 0.0, "nbti_line": 0.0, "cu_line": 0.0}                            # W/line dissipated at 4 K (photodiode for fibre) (A)
BW = {"fibre_silica": 1.0, "ss_coax": 0.7, "phbronze_coax": 0.6, "nbti_line": 0.9, "cu_line": 0.3}                                 # relative signal quality factor (A), used as a ≥0.6 gate
def t7J(p, case):
    mat, d_um, anchor, L = p; A = math.pi * (d_um * 1e-6 / 2) ** 2
    if mat in ("ss_coax", "phbronze_coax", "nbti_line", "cu_line"): A *= 6.0   # conductor+dielectric cross-section factor (A)
    i450, i50 = INT[mat]; leak = A / L * (i450 + (0 if anchor else i50)) * {"worst": 1.5, "mid": 1.0, "best": 0.7}[case]
    q = leak + DISS[mat]
    if BW[mat] < 0.6 or (not anchor and mat in ("cu_line",)): return 0.0
    return 1.5 / q
def t7(lane, case):
    if lane == "A":
        sp = [("d", [125, 80, 50, 40]), ("anchor", [0, 1]), ("L", [0.1, 0.2, 0.3, 0.5])]; J = lambda p: t7J(("fibre_silica",) + (p[0], p[1], p[2]), case); start = (125, 0, 0.2)
        ev = Evaluator(lambda pts: [J(p) for p in pts]); b, bj, _ = coord_descent(sp, ev, start); return dict(lane=lane, case=case, best=f"fibre d{b[0]}um anchor{b[1]} L{b[2]}m", J=bj, J_base=J(start), steps=ev.steps)
    sp = [("mat", list(INT)), ("d", [125, 80, 50, 40, 25]), ("anchor", [0, 1]), ("L", [0.1, 0.2, 0.3, 0.5])]; J = lambda p: t7J(p, case); start = ("fibre_silica", 125, 0, 0.2)
    ev = Evaluator(lambda pts: [J(p) for p in pts]); import itertools
    pts = list(itertools.product(*[v for _, v in sp])); js = ev(pts); k = max(range(len(pts)), key=lambda i: js[i]); b = pts[k]
    return dict(lane=lane, case=case, best=f"{b[0]} d{b[1]}um anchor{b[2]} L{b[3]}m", J=js[k], J_base=J(start), steps=ev.steps)
if __name__ == "__main__":
    out = {}
    for task, f in (("t6", t6), ("t7", t7)):
        for case in ("worst", "mid", "best"):
            for lane in "AB": t0 = time.time; r = f(lane, case); r["secs"] = round(time.time - t0, 4); out[f"{task}_{lane}_{case}"] = r; print(task, lane, case, r["best"], f"J {r['J']:.4g} base {r['J_base']:.4g}")
    json.dump(out, open(os.path.join(os.path.dirname(__file__), "ck", "q_all.json"), "w"), indent=1, default=str)
