#!/usr/bin/env python3
"""usage: run2.py [nuc] [NP]. Per item and case (worst/middle/best): Lane A (coordinate descent, worst-case-first coupled moves, the software method as in the  race) vs Lane B (GP Bayesian optimisation).
Checkpoint per item in ck2/ (resume = rerun; finished items skipped)."""
import sys, os, json, time, random
from multiprocessing import Pool
from lib2 import *
HERE = RHERE
nuc = "nuc" in sys.argv[1:]
import models2, nuc2
ITS = nuc2.NITEMS if nuc else models2.ITEMS
CK = os.path.join(HERE, "ck2_nuc" if nuc else "ck2"); os.makedirs(CK, exist_ok=True)
def one(iid):
    p = os.path.join(CK, iid + ".json")
    if os.path.exists(p): return iid, "skip"
    it = ITS[iid]; sp = it["space"]; start = it["base"]; out = dict(id=iid, label=it["label"], unit=it["unit"], base=[str(x) for x in start], space_size=1, cases={})
    for n, v in sp: out["space_size"] *= len(v)
    for ci, case in enumerate(CASES):
        res = {}
        for lane in "AB":
            t0 = time.time; ev = Evaluator(lambda pts: [it["J"](p, case) for p in pts])
            if lane == "A": best, bj, log = coord_descent(sp, ev, start, it["pairs"])
            else: best, bj, log = bayes_opt(sp, ev, it["kinds"], [start], random.Random(20261119 + ci), batch=4, block=16, max_evals=200, n_rand=12)
            res[lane] = dict(best=[str(x) for x in best], J=bj, steps=ev.steps, secs=round(time.time - t0, 3), passes=len(log), converged=True)
        bj0 = it["J"](start, case); out["cases"][case] = dict(base_J=bj0, **res)
    json.dump(out, open(p, "w"), indent=1); return iid, "done"
if __name__ == "__main__":
    NP = int(next((a for a in sys.argv[1:] if a.isdigit), "6")); t0 = time.time
    with Pool(NP) as pl:
        for iid, st in pl.imap_unordered(one, list(ITS)): print(time.strftime("%H:%M:%S"), iid, st, flush=True)
    print("DONE wall %.0fs" % (time.time - t0))
