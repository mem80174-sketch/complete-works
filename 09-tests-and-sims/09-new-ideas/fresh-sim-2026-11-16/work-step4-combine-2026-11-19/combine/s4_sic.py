#!/usr/bin/env python3
"""STEP 4 real test of the SiC heat-expansion options (card C9 'keep all for step 4'): old value 4.0 (the sims), published range 2.28-2.77, its middle, and a wider range, through the REAL Lane A combine model.
 part 1 (cheap): re-evaluate every LOOP2 r8 flagship design under each value -> change in J, and whether the design is still the best base.
 part 2 (full search): re-run the Lane A search for the tasks that use SiC, under each value -> new best design and J.
usage: python3 s4_sic.py p1 | p2"""
import sys, json, os, time
mode = sys.argv[1]; sys.argv = ["x", "9", "f1"]
import s4_combine as C
M = C.M
VALS = {"old sims 4.0": 4.0, "published low 2.28": 2.28, "published mid 2.52": 2.525, "published high 2.77": 2.77, "wide low 2.0": 2.0, "wide high 4.5": 4.5}
ORIG = {k: M.BASES[k] for k in ("sic", "sic+cu-inserts")}
def setv(v):
    M.BASES["sic"] = M._b(150, v); M.BASES["sic+cu-inserts"] = M._b(0.3 * 400 + 0.7 * 150, 0.3 * 17 + 0.7 * v)
def restore(): M.BASES.update(ORIG)
r8 = json.load(open("ck/combine_f1_r8.json"))["rows"]
uses = {k: {c: v["best"] for c, v in r.items() if dict(zip(C.NAMES, v["best"]))["base"] in ("sic", "sic+cu-inserts")} for k, r in r8.items()}; uses = {k: v for k, v in uses.items() if v}
if mode == "p1":
    out = dict(n_tasks=len(r8), n_tasks_using_sic=len(uses), n_cells_using_sic=sum(len(v) for v in uses.values()), values=VALS, rows={}, base_pick={})
    allbases = {}
    for k, r in r8.items():
        wl, tier, o = k.split("|"); mmax = C.TIERS[tier]
        for c, v in r.items():
            allbases[c] = allbases.get(c, {}); b = dict(zip(C.NAMES, v["best"]))["base"]; allbases[c][b] = allbases[c].get(b, 0) + 1
    out["base_choice_counts_r8"] = allbases
    for nm, val in VALS.items():
        setv(val); ch = []
        for k, cs in uses.items():
            wl, tier, o = k.split("|"); mmax = C.TIERS[tier]
            for c, p in cs.items():
                p = tuple(p); setv(4.0); r0 = C.ev(p, wl, c, mmax); setv(val); r1 = C.ev(p, wl, c, mmax); ch.append(dict(task=k, case=c, tps_old=r0["tps"], tps_new=r1["tps"], J_old=r0["J"], J_new=r1["J"], rel=r1["J"] / r0["J"] - 1, risk_old=r0["risk"], risk_new=r1["risk"]))
        out["rows"][nm] = dict(mean_rel_tps=sum(x["rel"] for x in ch) / max(1, len(ch)), max_abs_rel=max((abs(x["rel"]) for x in ch), default=0), cells=ch)
    restore(); json.dump(out, open("ck/sic_p1.json", "w"), indent=1, default=str); os.chmod("ck/sic_p1.json", 0o600)
    print(out["n_tasks_using_sic"], "tasks use SiC;", {n: round(v["mean_rel_tps"] * 100, 3) for n, v in out["rows"].items()}, out["base_choice_counts_r8"])
else:
    from multiprocessing import Pool
    import itertools
    jobs = [(k, nm) for k in list(uses)[:int(os.environ.get("SIC_N", "6"))] for nm in VALS]
    def run(a):
        k, nm = a; setv(VALS[nm]); t = time.time(); key, res = C.task(tuple(k.split("|"))); restore()
        return dict(task=k, value=nm, secs=time.time() - t, res={c: dict(best=x["best"], tps=x["tps"], x_vs_baseline=x["x_vs_baseline"], base=dict(zip(C.NAMES, x["best"]))["base"]) for c, x in res.items()})
    with Pool(8) as pl: R = pl.map(run, jobs, chunksize=1)
    json.dump(R, open("ck/sic_p2.json", "w"), indent=1, default=str); os.chmod("ck/sic_p2.json", 0o600); print("done", len(R))
