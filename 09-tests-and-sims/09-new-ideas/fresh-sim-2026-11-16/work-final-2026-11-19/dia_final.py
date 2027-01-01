#!/usr/bin/env python3
"""FINAL diamond-replacement race, the-only (provenance sweep rules). Uses: U1 TIM paste, U2 bond-fill film, U3 spreader foil, U4 5 mm base plate. Exhaustive over each the-only space (small), Lane A and Lane B on the same spaces, worst/mid/best.
the-ONLY: library src H (+cu, al, steel, water by id). Out: [REDACTED media A], paraffin(S), graphite sheet pgs, BAs, cBN, GaN, diamond-like film (optional film values), graphene stack, Cu-diamond, Cu-graphite (public composite), hopg, bp, sapphire, Cu-Mo, Al-SiC, Si.
Kept as OPTIONAL COMPARISON column: the same race with the full list (ck/diamond_all.json from group 1). Diamond is the BASELINE only. Cu pillars and vapor-chamber base stay as embodiments (the 12 Nov 11:36 PM 'Ok keep them'); the film k values stay [A]."""
import sys, os, json, math, itertools, random
G1 = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19"; FIN = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-final-2026-11-19"
sys.path.insert(0, G1); sys.path.insert(0, "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race2-2026-11-19"); os.chdir(G1)
import diamond_race as D
import lib2; M = lib2.MAT
FULL_P = dict(D.P)
HIS_PLATE = {"cu", "ag", "al", "aln", "bn", "si3n4", "sic", "vapor", "pgs"}   # + the drafted graphite sheet (pgs); diamond stays baseline only (5 mm diamond plate is unbuildable at size: flagged)
D.P = {k: v for k, v in FULL_P.items if k == "diamond" or k in HIS_PLATE}
from race_common import Evaluator, coord_descent, bayes_opt
CASE = D.CASE; NONE = "-"; out = {}
HM = [m for m in ("silicone", "epoxy", "peg", "beeswax", "soyester", "mineraloil", "pao") if M[m]["src"] == "H"] + ["[REDACTED media A]"]   # [REDACTED media A] paste: DERIVED from the ( metals/liquid, magnets/MHD, 18 Nov pastes)
HF = [f for f in ("aln", "bn", "sic", "graphite", "gnp", "cnt", "cu", "ag", "al", "al2o3", "zno", "mgo") if M[f]["src"] == "H"]
KF_HIS = {"Si3N4 film": 20, "AlN sputtered film": 35, "BN film": 15}
KF_ASST = {"SiC film [public film value]": 60, "Al2O3 ALD [public film value]": 2.5, "diamond-like film (optional stand-in, 'saved')": 8, "BAs thin film (lab)": 200, "cBN film [public]": 100, "GaN film [public]": 60, "graphene stack": 5}
def tim_f(case, mats, fl, baseline=False):
    C, L, CAL = D.T._media; RK, RC = D.T.T3_RK[case], D.T.T3_RC[case]
    def f(p):
        mx, f1, f2, d, p1, p2 = p
        if f1 == NONE or f2 == f1: return 0.0
        if mx == '[REDACTED media A]' and f1 in ('cu', 'ag', 'al', 'zno'): return 0.0
        s1 = L.FSHAPES[f1][0]; k = L.mix_k(C.MATS[mx]["k"], C.MATS[f1]["k"], p1, s1, d, Rk=RK)
        if k is None or L.eta_rel(p1, s1) > C.PASTE_ETA_REL_MAX: return 0.0
        blt = L.blt_um(d, p1, s1)
        if f2 != NONE:
            if mx == '[REDACTED media A]' and f2 in ('cu', 'ag', 'al', 'zno'): return 0.0
            s2 = L.FSHAPES[f2][0]; k2 = L.mix_k(k, C.MATS[f2]["k"], p2, s2, d, Rk=RK)
            if k2 is None or L.eta_rel(p1 + p2, s2) > C.PASTE_ETA_REL_MAX: return 0.0
            k = k2; blt = max(blt, L.blt_um(d, p2, s2))
        return 1.0 / (L.r_tim(k, blt, RC) + CAL)
    return f
def film_f(case, kf):
    names = list(kf)
    def f(p):
        n1, n2, pil, w = p
        if n2 == n1: return 0.0
        k = kf[n1] if n2 == NONE else w * kf[n1] + (1 - w) * kf[n2]
        return (pil * 400 + (1 - pil) * k * CASE[case]["kf"]) * (1 - pil)
    return f
def run_lanes(sp, f, start, pairs, kinds, seed=20261119):
    names = [n for n, _ in sp]; ev = Evaluator(lambda pts: [f(tuple(p)) for p in pts])
    coarse = [(n, v[::2] if len(v) > 3 else v) for n, v in sp]; cp = list(itertools.product(*[v for _, v in coarse])); cp = cp if len(cp) <= 3000 else random.Random(7).sample(cp, 3000)
    js = ev(cp); order = sorted(range(len(cp)), key=lambda i: -js[i])[:3]; starts = [tuple(start)] + [cp[i] for i in order if js[i] > 0]; best = None
    pr = tuple(pairs) + tuple((names[i], names[i + 1]) for i in range(len(names) - 1))
    for st in starts:
        b, bj, log = coord_descent(sp, ev, st, pr)
        if best is None or bj > best[1]: best = (b, bj)
    bA, jA = best; sA = ev.steps
    evb = Evaluator(lambda pts: [f(tuple(p)) for p in pts]); bB, jB, _ = bayes_opt(sp, evb, kinds, [start], random.Random(seed), batch=4, block=16, max_evals=240, n_rand=24)
    allp = list(itertools.product(*[v for _, v in sp])); vals = sorted(((f(p), p) for p in allp), key=lambda x: -x[0]); top = [(list(map(str, p)), v) for v, p in vals[:3]]
    return dict(A=dict(best=list(map(str, bA)), J=jA, steps=sA), B=dict(best=list(map(str, bB)), J=jB, steps=evb.steps), truth=vals[0][0], truth_best=list(map(str, vals[0][1])), top3=top, size=len(allp))
for case in CASE:
    # U1 paste
    sp = [("matrix", HM), ("f1", HF), ("f2", [NONE] + HF), ("d", [0.3, 1, 3, 10, 30]), ("p1", [0.1, 0.2, 0.3, 0.4, 0.5]), ("p2", [0.1, 0.2, 0.3])]
    fb = tim_f(case, HM, HF); r = run_lanes(sp, fb, ("silicone", "aln", NONE, 10, 0.3, 0.1), (("f1", "f2"), ("p1", "p2")), {"matrix": "cat", "f1": "cat", "f2": "cat"})
    dp = tim_f(case, HM, HF)(("silicone", "diampow", NONE, 3, 0.5, 0.1)); dpb = max(tim_f(case, HM, HF)((m, "diampow", NONE, d, p1, 0.1)) for m in HM for d in (0.3, 1, 3, 10, 30) for p1 in (0.1, 0.2, 0.3, 0.4, 0.5))
    nm = json.load(open(FIN + "/ck/newmedia_his.json")); n1 = 1.0 / nm["N1_best_all"][case]["R_case"]; n8 = 1.0 / (15.74 * {"worst": 1.656, "mid": 1.0, "best": 0.676}[case])
    r["N1_J"] = n1; r["N1_name"] = nm["N1_best_all"][case]["name"]; r["N8_J"] = n8; r["best_with_newmedia"] = max(r["truth"], n1, n8)
    r["baseline_diamond_powder"] = dpb; r["unit"] = "1/R (1 per mm2K/W)"; out[f"U1|{case}"] = r
    # U2 film (the films + Cu pillars)
    names = list(KF_HIS); sp = [("n1", names), ("n2", [NONE] + names), ("pil", [0.0, 0.05, 0.10, 0.20]), ("w", [0.3, 0.5, 0.7])]
    r = run_lanes(sp, film_f(case, KF_HIS), ("Si3N4 film", NONE, 0.1, 0.5), (("n1", "n2"), ("pil", "w")), {"n1": "cat", "n2": "cat"})
    r["baseline_diamond"] = max((p * 400 + (1 - p) * 300 * CASE[case]["kf"]) * (1 - p) for p in (0.0, 0.05, 0.10, 0.20)); r["unit"] = "G (W/m2K x 1e0, film)"
    allk = dict(KF_HIS, **KF_ASST); sp2 = [("n1", list(allk)), ("n2", [NONE] + list(allk)), ("pil", [0.0, 0.05, 0.10, 0.20]), ("w", [0.3, 0.5, 0.7])]
    fa = film_f(case, allk); best = max(((fa(p), p) for p in itertools.product(*[v for _, v in sp2])), key=lambda x: x[0]); r["assistant_comparison_best"] = dict(G=best[0], best=list(map(str, best[1])))
    r["saved_diamond_like_film_pillars"] = max(film_f(case, {"x": 8})(("x", NONE, p, 0.5)) for p in (0.0, 0.05, 0.10, 0.20)); out[f"U2|{case}"] = r
    # U3/U4 plates
    for use in D.USES:
        res = D.plates(use, case); bd = res["baseline"]
        his_top = res["top"][0]; ths = res["best_thermal"][0]; sol = res["top_solid"][0] if res["top_solid"] else None
        out[f"{use.split[0]}|{case}"] = dict(use=use, baseline=bd, best_J=dict(layers=his_top["layers"], R=his_top["R"], usd=his_top["usd"], J=his_top["J"]), best_thermal=dict(layers=ths["layers"], R=ths["R"], usd=ths["usd"]), best_solid=(dict(layers=sol["layers"], R=sol["R"], usd=sol["usd"], J=sol["J"]) if sol else None), n=res["n"])
json.dump(dict(his_plate=sorted(HIS_PLATE), matrices=HM, fillers=HF, results=out), open(FIN + "/ck/diamond_his.json", "w"), indent=1, default=str)
for k, v in out.items:
    if k.startswith("U1") or k.startswith("U2"): print(k, "A %.4g B %.4g truth %.4g" % (v["A"]["J"], v["B"]["J"], v["truth"]), v["truth_best"], "diamond base", v.get("baseline_diamond_powder") or v.get("baseline_diamond"))
    else: print(k, "base R %.4f feas %s | best R %.4f %s" % (v["baseline"]["R"], v["baseline"]["feasible"], v["best_J"]["R"], v["best_J"]["layers"]))
