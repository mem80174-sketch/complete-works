#!/usr/bin/env python3
"""drives all world experiments in parallel; writes ck/world_results.json (all cells) and PROGRESS lines."""
import sys, os, json, time, itertools
from multiprocessing import Pool
W = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, W)
import s2_world as S
BASE = dict(depth=4, marks=S.MK, core=True, gates=1.0, phantom=True, learn=True, full=True)
def prog(m): open(W + "/PROGRESS-STEP2.txt", "a").write(f"{time.strftime('%H:%M:%S')} PROGRESS: {m}\n")
def cells(cfgs, advs, cases, N, seed=1): return [(c, a, k, N, seed) for c in cfgs for a in advs for k in cases]
def run(pool, cl): return pool.map(S.run_cell, cl, chunksize=8)
if __name__ == "__main__":
    t0 = time.time; out = {}; ADV = list(S.ADV) + ["fuzz"]
    with Pool(7) as pool:
        # E1 presets and policy variants (N=300; fuzz agents 600)
        VAR = dict(S.PRESETS)
        VAR["PRIMARY (project ): marked-bad only, 2 alerts incl. a mark, live gates in every layer"] = dict(S.PRIMARY)
        VAR["ALT capture-everything-first (1 alert, any item)"] = {**BASE, "order": "capture", "corro": 1}
        VAR["ALT marked-bad only but 1 alert"] = {**S.PRIMARY, "corro": 1}
        VAR["ALT marked-bad only, 3 alerts"] = {**S.PRIMARY, "corro": 3}
        VAR["PRIMARY + reroute-and-revet 3x ( temp-cloud vetting)"] = {**S.PRIMARY, "reroute": 3}
        VAR["ALT marked-bad only, 3 alerts + reroute-and-revet 3x"] = {**S.PRIMARY, "corro": 3, "reroute": 3}
        VAR["L7 FULL + pull-first order"] = {**BASE, "order": "pull"}
        VAR["L8 FULL + pull-first + 2-alert corroboration"] = {**BASE, "order": "pull", "corro": 2}
        VAR["L9 FULL capture-first + 2-alert corroboration"] = {**BASE, "corro": 2}
        VAR["L10 marks + pull only (no core)"] = dict(depth=4, marks=S.MK, order="pull")
        out["presets"] = {}
        for nm, cfg in VAR.items:
            rs = run(pool, cells([cfg], ADV, S.CASES4, 300) )
            out["presets"][nm] = dict(cfg=cfg, rows=rs)
        prog(f"E1 presets done {time.time-t0:.0f}s"); json.dump(out, open(W + "/ck/world_results.json", "w"))
        # E2 full factorial of the 6 binary factors (N=40, 3 cases)
        fac = []
        for d, m, c, p, g, f in itertools.product((1, 4), (0, 8), (0, 1), (0, 1), (0, 1), (0, 1)):
            if (p or g) and not c: continue
            if f and not (m or c) and d == 1: pass
            fac.append(dict(depth=d, marks=(S.MK if m else), core=bool(c), phantom=bool(p), learn=bool(p), gates=float(g), full=bool(f), order="pull" if m else "capture", corro=2 if (c and g) else 1))
        out["factorial"] = [dict(cfg=c, rows=run(pool, cells([c], S.ADV, S.CASES, 40, 2))) for c in fac]
        prog(f"E2 factorial {len(fac)} configs done {time.time-t0:.0f}s"); json.dump(out, open(W + "/ck/world_results.json", "w"))
        # E3 sweeps on the FULL pull-first corro2 base (N=150)
        B2 = dict(S.PRIMARY); sw = {}
        def sweep(name, key, vals, extra=None):
            sw[name] = []
            for v in vals:
                cfg = {**B2, **(extra or {}), key: v}; rs = run(pool, cells([cfg], ADV, S.CASES4, 150, 3)); sw[name].append(dict(value=(list(v) if isinstance(v, tuple) else v), cfg=cfg, rows=rs))
        sweep("mark count (greedy order)", "marks", [tuple(S.MK[:k]) for k in (0, 1, 2, 3, 4, 6, 8)])
        sweep("gate coverage (capture-everything-first alternative)", "gates", [0.0, .25, .5, .75, 1.0], dict(order="capture", corro=1))
        sweep("gate coverage (primary)", "gates", [0.0, .25, .5, .75, 1.0])
        sweep("nest depth", "depth", [1, 2, 3, 4, 6, 8])
        sweep("alerts needed (corroboration)", "corro", [1, 2, 3])
        sweep("entry sweep period", "sweep", [2, 5, 10, 20, 50])
        sweep("order", "order", ["capture", "pull", "marked-core"])
        sweep("reroute-and-revet hops", "reroute", [0, 1, 2, 3, 5])
        sweep("phantom+learning", "phantom", [False, True], dict(learn=True))
        sweep("learning off/on", "learn", [False, True])
        sweep("full setup in every layer", "full", [False, True])
        # individual mark kinds alone (which kinds earn their keep)
        sw["single mark kind"] = []
        for m in S.MK:
            cfg = {**B2, "marks": (m,)}; sw["single mark kind"].append(dict(value=m, cfg=cfg, rows=run(pool, cells([cfg], ADV, S.CASES4, 150, 3))))
        sw["leave one mark out"] = []
        for m in S.MK:
            cfg = {**B2, "marks": tuple(x for x in S.MK if x != m)}; sw["leave one mark out"].append(dict(value=m, cfg=cfg, rows=run(pool, cells([cfg], ADV, S.CASES4, 150, 3))))
        out["sweeps"] = sw; prog(f"E3 sweeps done {time.time-t0:.0f}s"); json.dump(out, open(W + "/ck/world_results.json", "w"))
        # E4 unknown adversaries: 1500 fuzz agents per case on key configs
        fz = {}
        for nm in ("L0 the earlier lock (1 temp shadow cloud, interceptors)", "L1 + nested layers (cloud>box>cloud>sandbox)", "L10 marks + pull only (no core)", "PRIMARY (project ): marked-bad only, 2 alerts incl. a mark, live gates in every layer", "PRIMARY + reroute-and-revet 3x ( temp-cloud vetting)", "ALT marked-bad only, 3 alerts", "ALT marked-bad only, 3 alerts + reroute-and-revet 3x", "ALT capture-everything-first (1 alert, any item)", "L8 FULL + pull-first + 2-alert corroboration", "L9 FULL capture-first + 2-alert corroboration", "L6 FULL: + full setup inside every layer"):
            fz[nm] = run(pool, cells([VAR[nm]], ["fuzz"], S.CASES4, 1500, 9))
        out["fuzz"] = fz; prog(f"E4 fuzz done {time.time-t0:.0f}s")
    out["wall"] = time.time - t0; json.dump(out, open(W + "/ck/world_results.json", "w")); os.chmod(W + "/ck/world_results.json", 0o600); print("done", out["wall"])
