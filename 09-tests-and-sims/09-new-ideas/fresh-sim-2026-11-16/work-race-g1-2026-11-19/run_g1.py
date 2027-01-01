#!/usr/bin/env python3
"""Group-1 race, per-case (worst/mid/best) searches. Resume = rerun; finished checkpoints are skipped.
Reuses finished worst-case checkpoints of ../work-race-2026-11-18 (ck_A, ck_B). All figures modeled stand-ins (A)."""
import sys, os, json, time, random, shutil
from multiprocessing import Pool
OLD = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "work-race-2026-11-18")); HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, OLD)
import race_tasks as T
from race_common import *
CK = os.path.join(HERE, "ck"); os.makedirs(CK, exist_ok=True)
def say(m): print(time.strftime("%H:%M:%S"), m, flush=True)
def done(n): p = os.path.join(CK, n + ".json"); return json.load(open(p)) if os.path.exists(p) else None
def save(n, o): json.dump(o, open(os.path.join(CK, n + ".json"), "w"), indent=1, default=str)
def t1_case(lane, tier, case, pool, seed):
    import der_params as DP
    sp = T.t1_space(lane, tier); base = T.t1_baseline(tier); start = tuple(base[n] for n in T.ORDER); pc = DP.case(case); t0 = time.time
    ev = Evaluator(lambda pts: [T.t1_J(o) for o in pool.map(T._run, [T.t1_task(tier, p, pc, "s") for p in pts], chunksize=1)])
    if lane == "A": best, bj, log = coord_descent(sp, ev, start, T.PAIRS)
    else: best, bj, log = bayes_opt(sp, ev, T.KINDS, [start], random.Random(seed), max_evals=200)
    secs = time.time - t0
    def sc(point):
        o = pool.map(T._run, [T.t1_task(tier, point, pc, "f")])[0]
        return dict(J=T.t1_J(o), **({L: dict(TBs=o[L]["TBs"], wall_kW=o[L]["wall_kW"], n=o[L]["n"]) for L in "CMP"} if o.get("feasible") else {}))
    return dict(lane=lane, tier=tier, case=case, best=dict(zip(T.ORDER, best)), steps=ev.steps, secs=round(secs, 1), final=sc(best), baseline=sc(start), baseline_point=base, space_size=int(np.prod([len(v) for _, v in sp])))
def t2_case(lane, lanes, case, seed):
    S = T._opt; t0 = time.time
    if lane == "A":
        sp = [("b", [2, 4, 8]), ("hold", [0, 1]), ("twin", [0, 1]), ("rsp", [0, 1]), ("s", [round(0.005 * i, 3) for i in range(0, 31)])]
        J = lambda p, c: T.fab_J(S, lanes, ("veins", p[0]), (p[3], p[1], p[2]), ("pool", p[4]), c); start = (8, 1, 1, 1, 0.05); kinds = None
    else:
        schemes = [("none",), ("mirror",)] + [("groups", g, k) for g in (8, 16, 32, 64) for k in (1, 2, 3, 4, 6)]
        sp = [("kind", ["tree", "roots", "grid", "prism", "table"]), ("b", [2, 4, 8]), ("rsp", [0, 1]), ("scheme", schemes)]
        J = lambda p, c: T.fab_J(S, lanes, (p[0], p[1]), (p[2], 0, 0), p[3], c); start = ("tree", 8, 1, ("groups", 16, 1)); kinds = {"kind": "cat", "scheme": "cat", "rsp": "cat"}
    ev = Evaluator(lambda pts: [J(p, case) for p in pts])
    if lane == "A": best, bj, log = coord_descent(sp, ev, start, (("hold", "twin"),))
    else: best, bj, log = bayes_opt(sp, ev, kinds, [start], random.Random(seed), batch=4, block=16, max_evals=150, n_rand=16)
    return dict(lane=lane, lanes=lanes, case=case, best=[str(x) for x in best], steps=ev.steps, secs=round(time.time - t0, 2), J=J(best, case),
                the=T.fab_J(S, lanes, ("veins", 8), (1, 1, 1), ("pool", 0.05), case))
def t3_case(lane, case, seed):
    C, L, CAL = T._media; t0 = time.time; K = C.MATS["[REDACTED media A]"]["k"]
    if lane == "A":
        sp = [("blt", [8, 10, 12, 15, 20, 25, 30, 40, 50])]; R = lambda p: L.r_tim(K, p[0], T.T3_RC[case]) + CAL; start = (15,)
        ev = Evaluator(lambda pts: [1.0 / R(p) for p in pts]); best, bj, log = coord_descent(sp, ev, start); desc = f"[REDACTED media A] pure, bond line {best[0]} um"
        return dict(lane=lane, case=case, best=desc, steps=ev.steps, secs=round(time.time - t0, 3), J=bj, J_base=1.0 / R(start), R=1.0 / bj)
    sp = [("matrix", T.TIM_MATRICES), ("filler", C.FILLERS), ("shape", [0, 1]), ("d", C.DIAMETERS_um), ("phi", C.FRACTIONS)]
    def Jb(p): r = T.tim_R(C, L, CAL, p, case); return 0.0 if r is None else 1.0 / r
    start = ("[REDACTED media A]", "bn", 0, 10, 0.2); start = start if Jb(start) > 0 else ("silicone", "al2o3", 0, 10, 0.5)
    ev = Evaluator(lambda pts: [Jb(p) for p in pts]); best, bj, log = bayes_opt(sp, ev, {"matrix": "cat", "filler": "cat"}, [start], random.Random(seed), batch=4, block=16, max_evals=400, n_rand=24)
    shs = L.FSHAPES[best[1]]; desc = f"{best[0]} + {best[1]} {shs[min(best[2], len(shs) - 1)]} d{best[3]} um phi {best[4]}"
    return dict(lane=lane, case=case, best=desc, maturity=L.maturity(best[0], best[1]), steps=ev.steps, secs=round(time.time - t0, 3), J=bj, J_base=Jb(start), R=1.0 / bj)
if __name__ == "__main__":
    seed0 = 20261119
    for case in ("worst", "mid", "best"):
        for lane in "AB":
            for i, n in enumerate((1024, 2048, 4096)):
                k = f"t2_{lane}_{n}_{case}"
                if done(k) is None: save(k, t2_case(lane, n, case, seed0 + i))
            k = f"t3_{lane}_{case}"
            if done(k) is None: save(k, t3_case(lane, case, seed0))
    say("T2/T3 per-case done")
    pool = Pool(8, initializer=T._init)
    for case in ("mid", "best"):
        for i, tier in enumerate(T.TIERS):
            for lane in "AB":
                k = f"t1_{lane}_{tier.replace('|', '_')}_{case}"
                if done(k) is None:
                    r = t1_case(lane, tier, case, pool, seed0 + i); save(k, r); say(f"{k} J {r['final']['J']:.1f} base {r['baseline']['J']:.1f} steps {r['steps']} secs {r['secs']}")
    pool.close; say("T1 mid/best done")
