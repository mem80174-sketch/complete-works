#!/usr/bin/env python3
"""C3: coldest stage best version with the C2 placement answer folded in as a sixth knob (A vented case / B in the cold liquid / C beside + film), both lanes vs exhaustive, worst/mid/best.
The old best (no placement knob) is the baseline, so the gain is what the placement choice adds on top of the saved best version."""
import sys, json, itertools
sys.path.insert(0, "../work-race-g1-2026-11-19")
import coldstage_race as Q, s3_2a_placement as S
from lane_util import lane_A, lane_B
PLK = list(S.PL)
SB = Q.SB + [("pl", PLK)]; SA = SB   # same wide list as the supermax cold cells, so the exhaustive truth is shared
old = json.load(open("../work-race-g1-2026-11-19/ck/supermax_pre_c3.json"))["rows"]
out = {}
for case in Q.CS:
    f = lambda p: S.model(p[:5], case, S.PL[p[5]])
    start = (5, "CFRP tube", 0, 0, 1, PLK[0]); bA, jA, sA, g, o = lane_A(SA, f, start, (("r", "tf"), ("n", "sup"), ("pl", "n")), {n: 0 for n, _ in SA})
    first = (jA, bA, sA)
    ws = old[f"cold|{case}"]["A_best"]; ws = (float(ws[0]) if "." in ws[0] else int(ws[0]), ws[1], int(ws[2]), int(ws[3]), int(ws[4]))            # warm start: the saved best version, with each placement
    for pl in PLK:
        b2, j2, s2, g2, _ = lane_A(SA, f, ws + (pl,), (("r", "tf"), ("n", "sup"), ("pl", "n"), ("ss", "r")), {n: 0 for n, _ in SA}); sA += s2
        if j2 > jA * (1 + 1e-12): bA, jA = b2, j2
    bB, jB, sB = lane_B(SB, f, (5, "stainless tube", 0, 0, 1, PLK[0]), 20261119, 200)
    jT = max(f(p) for p in itertools.product(*[v for _, v in SB])); base_old = old[f"cold|{case}"]["truth"]
    out[case] = dict(A_first_start_only=dict(J=first[0], best=list(first[1])), A=dict(best=list(bA), J=jA, steps=sA), B=dict(best=list(bB), J=jB, steps=sB), truth=jT, previous_best_no_placement=base_old, gain_over_previous_best=jA / base_old - 1, A_vs_truth=jA / jT, B_vs_truth=jB / jT)
    print(case, "first-start J", round(first[0],3), bA, round(jA, 3), "B", round(jB, 3), "truth", round(jT, 3), "prev best", round(base_old, 3), f"{(jA/base_old-1)*100:+.1f}%")
json.dump(out, open("c3_cold.json", "w"), indent=1)
