#!/usr/bin/env python3
""": the diamond-replacement sub-race run in both lanes over the same combo spaces. Lane A = Syldrun method: coordinate descent in coupled groups (the finished method) whose knob visiting order is set by an
observer that counts which knobs gained (persisted in a Syldrun learned store, so a second pass visits the productive knobs first). Lane B = Gaussian-process Bayesian optimisation. Ground truth = the exhaustive scan in diamond_all.json."""
import sys, os, json, math, random, itertools, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, "/workspace/legal/10-software-code")
import diamond_race as D
from race_common import Evaluator, coord_descent, bayes_opt
from swstack.learning import LearnedStore
T = D.T; P = D.P; CASE = D.CASE
IDS = [m for m in P if P[m][10] < 4 and m != "diamond"]; NONE = "-"
def plate_spec(use):
    u = D.USES[use]
    def J(case):
        def f(p):
            m1, m2, m3, fi = p; ls = [m for m in (m1, m2, m3) if m != NONE]
            if len(set(ls)) != len(ls) or not ls or (m1 == NONE) or (m2 == NONE and m3 != NONE): return 0.0
            k = len(ls); W = {1: [1.0], 2: None, 3: None}
            w = [1.0] if k == 1 else ([(0.2, 0.4, 0.5, 0.6, 0.8)[fi], 1 - (0.2, 0.4, 0.5, 0.6, 0.8)[fi]] if k == 2 else [(0.4, 0.6, 0.2, 0.34, 0.5)[fi]] + [(1 - (0.4, 0.6, 0.2, 0.34, 0.5)[fi]) / 2] * 2)
            layers = list(zip(ls, w))
            if not all(D.feas(m, u["dia"], u["t"] * f_, case) for m, f_ in layers): return 0.0
            kxy, kz, rho, cost = D.stack(layers, u["t"], case); R = D.song(kxy, kz, u["t"], u["a"], u["b"], u["h"]); mass = rho * math.pi * (u["dia"] / 20) ** 2 * (u["t"] / 10) / 1000
            return 1 / R / (1 + mass * cost / 1000.0)
        return f
    sp = [("m1", IDS), ("m2", [NONE] + IDS), ("m3", [NONE] + IDS), ("f", [0, 1, 2, 3, 4])]; return sp, J, ("cu", NONE, NONE, 0), (("m1", "m2"), ("m2", "m3")), {"m1": "cat", "m2": "cat", "m3": "cat"}
def tim_spec:
    C, L, CAL = T._media; fl = ["aln", "bn", "sic", "graphite", "gnp", "cnt", "cu", "ag", "al", "al2o3", "zno", "mgo"]; mats = ["[REDACTED media A]", "silicone", "epoxy", "paraffin", "peg", "beeswax"]
    def J(case):
        RK, RC = T.T3_RK[case], T.T3_RC[case]
        def f(p):
            mx, f1, f2, d, p1, p2 = p
            if f2 == f1 or f1 == NONE: return 0.0
            bad = ("cu", "ag", "al", "zno")
            if mx == "[REDACTED media A]" and (f1 in bad or f2 in bad): return 0.0
            s1 = L.FSHAPES[f1][0]; k = L.mix_k(C.MATS[mx]["k"], C.MATS[f1]["k"], p1, s1, d, Rk=RK)
            if k is None or L.eta_rel(p1, s1) > C.PASTE_ETA_REL_MAX: return 0.0
            blt = L.blt_um(d, p1, s1)
            if f2 != NONE:
                s2 = L.FSHAPES[f2][0]; k2 = L.mix_k(k, C.MATS[f2]["k"], p2, s2, d, Rk=RK)
                if k2 is None or L.eta_rel(p1 + p2, s2) > C.PASTE_ETA_REL_MAX: return 0.0
                k = k2; blt = max(blt, L.blt_um(d, p2, s2))
            return 1.0 / (L.r_tim(k, blt, RC) + CAL)
        return f
    sp = [("matrix", mats), ("f1", fl), ("f2", [NONE] + fl), ("d", [0.3, 1, 3, 10, 30]), ("p1", [0.1, 0.2, 0.3, 0.4, 0.5]), ("p2", [0.1, 0.2, 0.3])]
    return sp, J, ("silicone", "aln", NONE, 10, 0.3, 0.1), (("f1", "f2"), ("p1", "p2")), {"matrix": "cat", "f1": "cat", "f2": "cat"}
KF = {"diamond-like film": (8, "the"), "Si3N4 film": (20, "the"), "AlN sputtered film": (35, "the"), "SiC film": (60, "public"), "BN film": (15, "the"), "graphene stack": (5, "the"), "Al2O3 ALD": (2.5, "public"), "BAs thin film (lab)": (200, "the"), "cBN film": (100, "public"), "GaN film": (60, "public")}
def film_spec:
    names = list(KF)
    def J(case):
        def f(p):
            n1, n2, pil, w = p
            if n2 == n1: return 0.0
            k = KF[n1][0] if n2 == NONE else w * KF[n1][0] + (1 - w) * KF[n2][0]
            return (pil * 400 + (1 - pil) * k * CASE[case]["kf"]) * (1 - pil)
        return f
    return [("n1", names), ("n2", [NONE] + names), ("pil", [0.0, 0.05, 0.10, 0.20]), ("w", [0.3, 0.5, 0.7])], J, ("diamond-like film", NONE, 0.1, 0.5), (("n1", "n2"), ("pil", "w")), {"n1": "cat", "n2": "cat"}
def lane_A(sp, f, start, pairs, order_counts):
    names = [n for n, _ in sp]; ordn = sorted(names, key=lambda n: -order_counts.get(n, 0)); sp2 = [(n, dict(sp)[n]) for n in ordn]; perm = [names.index(n) for n in ordn]
    start2 = tuple(start[i] for i in perm); ev = Evaluator(lambda pts: [f(tuple(p[ordn.index(n)] for n in names)) for p in pts])      # points in reordered coordinates
    best2, bj, log = coord_descent(sp2, ev, start2, pairs); best = tuple(best2[ordn.index(n)] for n in names)
    gains = {}
    for ps in log:
        for k in ps["changes"]: 
            for part in k.split("+"): gains[part] = gains.get(part, 0) + 1
    return best, bj, ev.steps, gains, ordn
def lane_B(sp, f, start, kinds, seed):
    ev = Evaluator(lambda pts: [f(tuple(p)) for p in pts]); b, bj, _ = bayes_opt(sp, ev, kinds, [start], random.Random(seed), batch=4, block=16, max_evals=220, n_rand=24); return b, bj, ev.steps
def main:
    ex = json.load(open(HERE + "/ck/diamond_all.json"))["res"]; store = LearnedStore(HERE + "/ck/diamond.store"); out = {}
    st, status = store.load; counts = (st or {}).get("observer", {}).get("counts", {})
    specs = {"U1 TIM filler (diamond powder baseline)": tim_spec, "U2 bond-fill film": film_spec}
    for use in D.USES: specs[use] = plate_spec(use)
    newc = dict(counts)
    for case in D.CASE:
        for use, (sp, J, start, pairs, kinds) in specs.items:
            f = J(case); key = use.split[0]; oc = {n: counts.get(f"{key}|{n}", 0) for n, _ in sp}
            t0 = time.time; bA, jA, sA, g, ordn = lane_A(sp, f, start, pairs, oc); tA = time.time - t0
            t0 = time.time; bB, jB, sB = lane_B(sp, f, start, kinds, 20261119); tB = time.time - t0
            truth = ex[case][use]["top"][0]["J"]; w = "tie" if abs(jA - jB) / max(jA, jB, 1e-12) < 0.005 else ("A" if jA > jB else "B")
            out[f"{use}|{case}"] = dict(A=dict(best=list(bA), J=jA, steps=sA, secs=round(tA, 2), order=ordn), B=dict(best=list(bB), J=jB, steps=sB, secs=round(tB, 2)), exhaustive_J=truth, winner=w, A_vs_truth=jA / truth, B_vs_truth=jB / truth)
            for n, c in g.items: newc[f"{key}|{n}"] = newc.get(f"{key}|{n}", 0) + c
    store.save({"observer": {"counts": newc, "runs": ((st or {}).get("observer", {}).get("runs", 0) + 1)}, "brains": {"learned": {}, "learned_seen": 0}})
    json.dump(out, open(HERE + "/ck/diamond_lanes.json", "w"), indent=1, default=str)
    for k, v in out.items: print(k[:46], "A %.4g (%.3f of exhaustive, %d steps) B %.4g (%.3f, %d steps) -> %s" % (v["A"]["J"], v["A_vs_truth"], v["A"]["steps"], v["B"]["J"], v["B_vs_truth"], v["B"]["steps"], v["winner"]))
if __name__ == "__main__": main
