#!/usr/bin/env python3
"""FINAL the-only run of the group-2 materials/original-six material designs (M1-M7, PPA-1..6) and nuclear (separate file). HISONLY=1 drops every A:/S: library item (kept only as the analysis comparison = prior run ck/supermax_c3b).
usage: final_g2.py <label>  -> ck/g2_hisonly_<label>.json"""
import os, sys, json, time
os.environ["HISONLY"] = "1"; os.environ["OMP_NUM_THREADS"] = "1"
G1 = "/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19"; sys.path.insert(0, G1); os.chdir(G1)
LABEL = sys.argv[1]; os.environ["HIS_INCLUDE"] = sys.argv[2] if len(sys.argv) > 2 else ""; sys.argv = ["supermax.py", "fin"]
import supermax as S
from multiprocessing import Pool
from swstack.learning import LearnedStore
if __name__ == "__main__":
    st, _ = LearnedStore(G1 + "/ck/supermax.store").load; S.COUNTS.update((st or {}).get("observer", {}).get("counts", {}))
    specs = [s for s in S.specs if s["cls"] in ("g2", "nuc")]; S.ESCALATE = False
    S.FIRSTB.update({k: v[1] for k, v in S.first_results.items if v and v[1]})
    specs.sort(key=lambda s: {"worst": 0, "mid": 1, "middle": 1, "best": 2}[s["name"].split("|")[-1]]); S.SPECS.extend(specs); t0 = time.time
    with Pool(7) as pl: res = dict(pl.map(S.job, range(len(specs)), chunksize=1))
    rows = {n: dict(A_J=r["A"]["J"], B_J=r["B"]["J"], truth=r["truth"], A_best=r["A"]["best"], B_best=r["B"]["best"], A_top3=r["A"]["top3"], B_top3=r["B"]["top3"], start_J=r["start_J"], size=r["size"], A_steps=r["A"]["steps"], B_steps=r["B"]["steps"]) for n, r in sorted(res.items)}
    json.dump(dict(label=LABEL, wall=round(time.time - t0, 1), rows=rows), open("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-final-2026-11-19" + f"/ck/g2_hisonly_{LABEL}.json", "w"), indent=1, default=str)
    print(LABEL, len(rows), "cells wall %.1f" % (time.time - t0))
