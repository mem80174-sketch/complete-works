"""Race tasks: T1 package/chip tiers (the saved package model), T2 fabric (routes + spares), T3 TIM compound, T5 software. All figures modeled (A)."""
import os, sys, json, math, random, time
from multiprocessing import Pool
H = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); sys.path.insert(0, H + "/work-derate-2026-11-18")
from race_common import *
# ---------------------------------------------------------------- T1 package tiers
KNOBS = {
 "today": dict(shape=["square", "rect4"], rateP=[18], lam=[32], rows=[1, 2], loss_cut=[0, 1.5], wpe=[0.15, 0.20], cool=["C1"], topP=[0], intercept=[None], ext_laser=[False, True], margin=[0.15]),
 "near": dict(shape=["square", "rect4", "rect8", "hollow_rect4_c20"], rateP=[18, 25], lam=[32, 64], rows=[2, 3], loss_cut=[1.5, 3.0], wpe=[0.20, 0.25], cool=["C2", "C3", "C3+", "C4"], topP=[0, 8, 12], intercept=[None, 6.0], ext_laser=[False, True], margin=[0.15, 0.10]),
 "ceiling": dict(shape=["square", "rect4", "rect8", "hollow_rect4_c20", "hollow_rect4_c30"], rateP=[18, 25, 32], lam=[32, 64, 128], rows=[2, 3, 4], loss_cut=[1.5, 3.0, 4.0], wpe=[0.20, 0.25, 0.30], cool=["C3+", "C4", "C5"], topP=[0, 8, 12], intercept=[None, 6.0, 3.0], ext_laser=[False, True], margin=[0.15, 0.10])}
TIERS = {"Gen-1|today": "today", "Gen-1|near": "near", "Gen-1|ceiling": "ceiling", "Gen-2|near": "near", "Gen-2|ceiling": "ceiling"}
MEDIA_B = {"Gen-1|today": ["MA", "MA-lite"], "Gen-1|near": ["MB", "MB-d"], "Gen-1|ceiling": ["MC-r", "MC-p", "MC-a"], "Gen-2|near": ["MB", "MB-d"], "Gen-2|ceiling": ["MC-r", "MC-p", "MC-a"]}
ORDER = ["shape", "cool", "rateP", "lam", "rows", "loss_cut", "wpe", "topP", "intercept", "ext_laser", "margin"]
KINDS = {"shape": "cat", "cool": "cat", "intercept": "cat", "ext_laser": "cat"}
PAIRS = (("topP", "intercept"), ("lam", "rows"), ("rateP", "cool"), ("shape", "cool"))
_D = None
def _init:
    global _D
    sys.path.insert(0, H + "/work-derate-2026-11-18"); import der_pkg as D; D.init; _D = D
def _run(task):
    return _D.run(task)
def t1_space(lane, tier):
    kn = KNOBS[TIERS[tier]]; sp = []
    for n in ORDER:
        v = list(kn[n])
        if n == "ext_laser" and lane == "A": v = [False]
        if n == "cool" and lane == "B": v = v + MEDIA_B[tier]
        sp.append((n, v))
    return sp
def t1_baseline(tier):
    import der_pkg as D
    KN = json.load(open(H + "/work-rngfix/prism-concept/ceiling-v4/results/ceiling_v4.json"))["results"][tier]["knobs"]; cn = D.SAVED[tier]; sh = D.best_shapes[(tier, cn)]
    return {**{k: KN[k] for k in ORDER if k not in ("shape", "cool")}, "shape": sh, "cool": cn}
def t1_task(tier, point, par, tid):
    d = dict(zip(ORDER, point)); km = {k: d[k] for k in ORDER if k not in ("shape", "cool")}
    return (tid, tier, d["cool"], d["shape"], par, km)
def t1_J(out):
    return sum(out[L]["TBs"] for L in "CMP") if out.get("feasible") else 0.0
def run_t1(lane, tier, pool, seed, base_cache=None):
    import der_params as DP
    sp = t1_space(lane, tier); base = t1_baseline(tier); start = tuple(base[n] for n in ORDER)
    pw = DP.case("worst"); t0 = time.time
    def batch(pts): return [t1_J(o) for o in pool.map(_run, [t1_task(tier, p, pw, "s") for p in pts], chunksize=1)]
    ev = Evaluator(batch)
    if lane == "A":
        best, bj, log = coord_descent(sp, ev, start, PAIRS)
    else:
        best, bj, log = bayes_opt(sp, ev, KINDS, [start], random.Random(seed), max_evals=200)
    secs = time.time - t0
    def score(point):
        res = {}
        for c in ("worst", "mid", "best", "paper"):
            o = pool.map(_run, [t1_task(tier, point, DP.case(c), "f")])[0]
            res[c] = dict(J=t1_J(o), **({L: dict(TBs=o[L]["TBs"], wall_kW=o[L]["wall_kW"], n=o[L]["n"]) for L in "CMP"} if o.get("feasible") else {}))
        return res
    return dict(lane=lane, tier=tier, best=dict(zip(ORDER, best)), J_search=bj, steps=ev.steps, secs=round(secs, 1), log=log, trace=ev.trace[::max(1, len(ev.trace) // 40)] + [ev.trace[-1]],
                final=score(best), baseline_point=base, baseline=score(start), space_size=int(np.prod([len(v) for _, v in sp])), converged=(log[-1].get("max_gain_pct", log[-1].get("block_gain_pct", 0)) < 0.1) if log else True)
# ---------------------------------------------------------------- T2 fabric (routes + spares)
def _opt:
    sys.path.insert(0, H + "/work-optimal-2026-11-18"); import opt_sw as S; S.CACHE.clear; return S
F_CASES = {"worst": "worst", "mid": "mid", "best": "best"}; F_PF = {"worst": 0.04, "mid": 0.01, "best": 0.001}; LAT_CAP = 5.0
def fab_J(S, lanes, route, mods, scheme, case):
    from math import comb
    kind, b = route
    if scheme[0] == "pool": ov = scheme[1]; y = S.pgood(lanes, int(lanes * ov), F_PF[case])
    elif scheme[0] == "groups": _, g, k = scheme; ov = k / g; y = S.pgood(g, k, F_PF[case]) ** (lanes // g)
    elif scheme[0] == "mirror": ov = 1.0; y = (1 - F_PF[case] ** 2) ** lanes
    else: ov = 0.0; y = S.pgood(lanes, 0, F_PF[case])
    S.E["SPARE"] = min(ov, 0.2)
    try: r = S.E["evaluate"](, (kind, b, "steer" if kind != "table" else "-"), mods, lanes, F_CASES[case])
    except Exception: return 0.0
    if not r["covers"] or r["latency_ns"] > LAT_CAP: return 0.0
    return r["success"] * y / (1 + ov)
def a_pt(p, lanes_case): pass
def run_t2(lane, lanes, seed):
    S = _opt; t0 = time.time
    if lane == "A":
        sp = [("b", [2, 4, 8]), ("hold", [0, 1]), ("twin", [0, 1]), ("rsp", [0, 1]), ("s", [round(0.005 * i, 3) for i in range(0, 31)])]
        def J(p, c): b, h, t, rs, s = p; return fab_J(S, lanes, ("veins", b), (rs, h, t), ("pool", s), c)
        start = (8, 1, 1, 1, 0.05); kinds = None
    else:
        schemes = [("none",), ("mirror",)] + [("groups", g, k) for g in (8, 16, 32, 64) for k in (1, 2, 3, 4, 6)]
        sp = [("kind", ["tree", "roots", "grid", "prism", "table"]), ("b", [2, 4, 8]), ("rsp", [0, 1]), ("scheme", schemes)]
        def J(p, c): k, b, rs, sc = p; return fab_J(S, lanes, (k, b), (rs, 0, 0), sc, c)
        start = ("tree", 8, 1, ("groups", 16, 1)); kinds = {"kind": "cat", "scheme": "cat", "rsp": "cat"}
    ev = Evaluator(lambda pts: [J(p, "worst") for p in pts])
    if lane == "A": best, bj, log = coord_descent(sp, ev, start, (("hold", "twin"),))
    else: best, bj, log = bayes_opt(sp, ev, kinds, [start], random.Random(seed), batch=4, block=16, max_evals=150, n_rand=16)
    secs = time.time - t0
    return dict(lane=lane, lanes=lanes, best=[str(x) for x in best], J_search=bj, steps=ev.steps, secs=round(secs, 2), log=log, final={c: J(best, c) for c in F_CASES}, baseline={c: J(start, c) for c in F_CASES},
                his_baseline={c: fab_J(S, lanes, ("veins", 8), (1, 1, 1), ("pool", 0.05), c) for c in F_CASES}, space_size=int(np.prod([len(v) for _, v in sp])), trace=ev.trace[::max(1, len(ev.trace) // 30)] + [ev.trace[-1]])
# ---------------------------------------------------------------- T3 TIM compound
def _media:
    sys.path.insert(0, H + "/work-redo-2026-11-18"); cwd = os.getcwd; os.chdir(H + "/work-redo-2026-11-18")
    import c_media as C, media_lib as L
    CAL = json.load(open(H + "/work-redo-2026-11-18/results/media.json"))["tim_calibration"]["offset_mm2KW"]; os.chdir(cwd); return C, L, CAL
T3_RK = {"worst": 2e-8, "mid": 5e-9, "best": 1e-9}; T3_RC = {"worst": 2.0, "mid": 1.0, "best": 0.5}
TIM_MATRICES = ["silicone", "epoxy", "mineraloil", "pao", "siloil", "soyester", "beeswax", "soywax", "tallow", "paraffin", "peg", "[REDACTED media A]"]
def tim_R(C, L, CAL, p, case):
    mx, fl, shi, d, phi = p; shs = L.FSHAPES[fl]; sh = shs[min(shi, len(shs) - 1)]
    if mx == "[REDACTED media A]" and fl in ("cu", "ag", "al", "zno"): return None
    k = L.mix_k(C.MATS[mx]["k"], C.MATS[fl]["k"], phi, sh, d, Rk=T3_RK[case])
    if k is None or L.eta_rel(phi, sh) > C.PASTE_ETA_REL_MAX: return None
    return L.r_tim(k, L.blt_um(d, phi, sh), T3_RC[case]) + CAL
def run_t3(lane, seed):
    C, L, CAL = _media; t0 = time.time; K = C.MATS["[REDACTED media A]"]["k"]
    if lane == "A":                                    # the saved liquid-metal TIM: only the bond-line thickness can be tuned
        sp = [("blt", [8, 10, 12, 15, 20, 25, 30, 40, 50])]; R = lambda p, c: L.r_tim(K, p[0], T3_RC[c]) + CAL; start = (15,)
        ev = Evaluator(lambda pts: [1.0 / R(p, "worst") for p in pts]); best, bj, log = coord_descent(sp, ev, start)
        fin = {c: 1.0 / R(best, c) for c in T3_RC}; base = {c: 1.0 / R(start, c) for c in T3_RC}; desc = f"[REDACTED media A] pure, bond line {best[0]} um"; mat = "today"; size = 9
    else:
        sp = [("matrix", TIM_MATRICES), ("filler", C.FILLERS), ("shape", [0, 1]), ("d", C.DIAMETERS_um), ("phi", C.FRACTIONS)]
        def Jb(p, c): r = tim_R(C, L, CAL, p, c); return 0.0 if r is None else 1.0 / r
        start = ("[REDACTED media A]", "bn", 0, 10, 0.2); start = start if Jb(start, "worst") > 0 else ("silicone", "al2o3", 0, 10, 0.5)
        ev = Evaluator(lambda pts: [Jb(p, "worst") for p in pts]); best, bj, log = bayes_opt(sp, ev, {"matrix": "cat", "filler": "cat"}, [start], random.Random(seed), batch=4, block=16, max_evals=400, n_rand=24)
        fin = {c: Jb(best, c) for c in T3_RK}; base = {c: Jb(start, c) for c in T3_RK}
        shs = L.FSHAPES[best[1]]; desc = f"{best[0]} + {best[1]} {shs[min(best[2], len(shs) - 1)]} d{best[3]} um phi {best[4]}"; mat = L.maturity(best[0], best[1])
        size = int(np.prod([len(v) for _, v in sp]))
    secs = time.time - t0
    return dict(lane=lane, best=desc, maturity=mat, J_search=bj, steps=ev.steps, secs=round(secs, 2), log=log, final=fin, baseline=base, R_final={c: 1.0 / v for c, v in fin.items if v > 0}, space_size=size)
def t3_exhaustive:
    C, L, CAL = _media; best = (0, None)
    for mx in TIM_MATRICES:
        for fl in C.FILLERS:
            for shi in (0, 1):
                if shi >= len(L.FSHAPES[fl]) and shi > 0: continue
                for d in C.DIAMETERS_um:
                    for phi in C.FRACTIONS:
                        r = tim_R(C, L, CAL, (mx, fl, shi, d, phi), "worst")
                        if r is not None and 1.0 / r > best[0]: best = (1.0 / r, (mx, fl, shi, d, phi))
    return best
# ---------------------------------------------------------------- T5 software (the stack: tunables of opt_sw + the adaptive brain count of )
sys.path.insert(0, H + "/work-allinv-2026-11-18")
_BP_A = [("fixed", 3), ("adaptive", (0.85, 0.4, 0.05, 0.01, 400)), ("adaptive", (0.95, 0.4, 0.05, 0.01, 400)), ("adaptive", (0.85, 0.6, 0.05, 0.01, 400)), ("adaptive", (1.1, 0.4, 0.05, 0.01, 400))]
_BP_B = [("fixed", 1), ("fixed", 2), ("fixed", 3), ("fixed", 4)]
def J_brain_policy(S, v, case):
    import adaptive_model as AM
    cs = {"worst": "worst", "middle": "middle", "best": "best"}[case]
    def f:
        if v[0] == "fixed": k = AM.avg(f"fixed{v[1]}", cs, seeds=range(1, 6)) if v[1] in (1, 2, 3) else AM.avg("fixed3", cs, seeds=range(1, 6))
        else:
            up, down, fh, fm, dw = v[1]; k = AM.avg("adaptive", cs, seeds=range(1, 6), up=up, down=down, fail_hi=fh, fail_mid=fm, dwell=dw)
        pen = 1.0 + (0.05 * (v[1] - 3) if v[0] == "fixed" and v[1] > 3 else 0.0)        # more than 3 brains: more cost, same model as fixed 3
        return 1.0 / (k["score"] * pen)
    return S.cached(f"bp|{v}|{case}", f)
def sw_groups(S, lane):
    G = S.groups
    bp = _BP_A if lane == "A" else _BP_B
    G["G6"] = [dict(id="brain_policy", label="Main-brain policy on a load that changes (fixed count, or adaptive 3/2/1)", unit="policy", grid=bp, base=("fixed", 3), basis="the 3 brains (item 23); adaptive = ", J=lambda v, c, cur: J_brain_policy(S, v, c))]
    return G
def run_t5(lane, seed):
    S = _opt; t0 = time.time; G = sw_groups(S, lane); rows = []; hist = []; ents = {}
    if lane == "A":
        for name, tun in G.items:
            r, cur = S.run_group(name, tun, hist); rows += r
        rows += S.clouds_keys
    else:
        for name, tun in G.items:
            for t in tun:
                grid = t["grid"]; fJ = lambda v, c, t=t: t["J"](v, c, {u["id"]: u["base"] for u in tun})
                if len(grid) <= 16: b = max(grid, key=lambda v: fJ(v, "worst"))              # exhaustive 1-D grid (the standard choice for a small grid)
                else:
                    tup = isinstance(grid[0], tuple); W = (lambda p: p) if tup else (lambda p: (p,)); U = (lambda p: p) if tup else (lambda p: p[0])
                    gl = [W(g) for g in grid]; sp = [("x%d" % i, sorted(set(g[i] for g in gl), key=lambda z: (z is None, z))) for i in range(len(gl[0]))]; gset = set(gl)
                    ev = Evaluator(lambda pts: [fJ(U(tuple(p)), "worst") if tuple(p) in gset else 0.0 for p in pts])
                    b, _, _ = bayes_opt(sp, ev, {}, [W(t["base"])], random.Random(seed), batch=4, block=16, max_evals=120, n_rand=16); b = U(b)
                pc = S.per_case_opt(grid, fJ, t["base"], t["id"])
                rows.append(dict(id=t["id"], label=t["label"], baseline=t["base"], build_value=b, per_case=pc, gain_worst_pct=round(100 * (fJ(b, "worst") / fJ(t["base"], "worst") - 1), 4) if fJ(t["base"], "worst") > 0 else None))
        rows += S.clouds_keys
    secs = time.time - t0
    out = {}
    for r in rows:
        if r["id"].startswith(("cloud_copies", "mesh_keys")): continue
        t = next(t for g in G.values for t in g if t["id"] == r["id"]); cur = {u["id"]: u["base"] for g in G.values for u in g}
        cur.update({q["id"]: q["build_value"] for q in rows if "build_value" in q and q["id"] in cur})
        b = r["build_value"]; bb = r["baseline"]; fJ = lambda v, c: t["J"](v, c, cur)
        out[r["id"]] = dict(build=str(b), baseline=str(bb), J={c: fJ(b, c) for c in S.CASES}, J_base={c: fJ(bb, c) for c in S.CASES})
    for r in rows:
        if r["id"].startswith(("cloud_copies", "mesh_keys")):
            out[r["id"]] = dict(build=str(r["build_value"]), baseline=str(r["baseline"]), J={c: r["per_case"][c]["J_opt"] if r["per_case"][c]["opt"] == r["build_value"] else None for c in S.CASES})
    return dict(lane=lane, steps=len(S.CACHE), secs=round(secs, 2), rows=out, hist=hist)
