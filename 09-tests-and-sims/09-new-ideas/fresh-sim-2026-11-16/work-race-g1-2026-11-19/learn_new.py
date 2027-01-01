#!/usr/bin/env python3
"""Learning runs () for the late group-1 races: run 1 = the cold run already saved in ck/*.json; runs 2-4 reuse the Syldrun learned store (observer knob order). Records Lane A steps, accuracy vs the exhaustive best, per run."""
import os, json, sys
os.environ["TRUTH"] = "0"
import ppa_race as P, qmem_race as Q, coldstage_race as C
H = P.HERE; out = {}
j = json.load(open(H + "/ck/ppa.json")); tr = {k: v["truth_J"] for k, v in j.items()}
def ppa_stats(o): return dict(A_steps=sum(v["A"]["steps"] for v in o.values()), A_gap_pct=100 * (1 - sum(v["A"]["J"] / tr[k] for k, v in o.items()) / len(o)), B_steps=sum(v["B"]["steps"] for v in o.values()))
out["ppa"] = [ppa_stats(j)]
q = json.load(open(H + "/ck/qmem.json")); qs = lambda o: dict(A_steps=sum(v["A"]["steps"] for k, v in o.items() if k != "no_central"), A_gap_pct=100 * (1 - sum(v["A"]["J"] / v["truthA"] for k, v in o.items() if k != "no_central") / 3))
out["qmem"] = [qs(q)]; c = json.load(open(H + "/ck/coldstage.json")); cs = lambda o: dict(A_steps=sum(v["A"]["steps"] for v in o.values()), A_gap_pct=100 * (1 - sum(v["A"]["J"] / v["truth_J"] for v in o.values()) / 3))
out["coldstage"] = [cs(c)]
for r in range(3):
    jj = P.run(H + "/ck/ppa.store"); jj = {"|".join(k) if isinstance(k, tuple) else k: v for k, v in jj.items()}; out["ppa"].append(ppa_stats(jj))
    out["qmem"].append(qs(Q.run(H + "/ck/qmem.store"))); out["coldstage"].append(cs(C.run(H + "/ck/cold.store")))
json.dump(out, open(H + "/ck/learn_new.json", "w"), indent=1)
for k, v in out.items(): print(k, [(x["A_steps"], round(x["A_gap_pct"], 2)) for x in v])
