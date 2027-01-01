#!/usr/bin/env python3
"""Supermax-ceiling improvement pass ( plan; the Syldrun rules : goal best, fastest and most accurate; choose what to test by priority; pick the top 3 with options for more or less; learn to max;
: scaled-down sims of everything first). usage: supermax.py <pass-label>   (p2 = phase 2, p4 = the extra max pass; the learned store carries over, so p4 starts from what p2 learned).
LANE A (Syldrun, the options only): stage 1 = scaled-down screen (every second value of every knob, <= 3000 points) -> keep the top 3; stage 2 = coordinate descent in coupled groups from those 3 + the original start,
knob order set by the observer store (learned counts), worst case first (its best seeds the next case); result = top 3 distinct points. LANE B: GP Bayesian optimisation, 3 seeds, larger budget; result = top 3.
Compared to the FIRST results (first-pass checkpoints) and to the exhaustive best where the space is <= 60,000 points. Covers: original-six life/overhaul (363 cells), coldest stage, quantum memory, linked holders (), photon source + selectors (),
group-2 items (14) and nuclear items (3, reported separately). Not re-run here: T1 package ceilings (18 min per lane), diamond/cooling lanes (already equal to exhaustive)."""
import sys, os, json, math, itertools, random, time, collections
from multiprocessing import Pool
from lane_util import *
sys.path.insert(0, os.path.abspath(HERE + "/../work-race2-2026-11-19"))
from swstack.learning import LearnedStore
import ppa_race as PPA, coldstage_race as CSR, qmem_race as QM, link2_race as LK2, photon2_race as PH2, models2, nuc2
LABEL = sys.argv[1] if len(sys.argv) > 1 else "p2"
def specs:
    S = []
    for case in ("worst", "mid", "best"):
        for item, (t, wear, hz, oc_, obs, plc, uses) in PPA.ITEMS.items:
            for use in uses:
                for place in plc: S.append(dict(name=f"ppa|{item}|{use[0]}|{place}|{case}", cls="ppa", sp=PPA.SB, f=(lambda p, a=(item, use[0], place, case): PPA.model(p, *a)), start=(20, None, 0.0), pairs=(("L", "I"),), kinds={}, key=item))
    for case in CSR.CS: S.append(dict(name=f"cold|{case}", cls="cold", sp=CSR.SB, f=(lambda p, c=case: CSR.model(p, c)), start=(5, "stainless tube", 0, 0, 1), pairs=(("r", "tf"), ("n", "sup"), ("tf", "ss")), kinds={"sup": "cat"}, key="Q3"))
    for case in QM.PT:
        S.append(dict(name=f"qmem|A-space|{case}", cls="qmem", sp=QM.SA, f=(lambda p, c=case: QM.J(QM.mem_A(c, *p)) or 0.0), start=(0, "count", 0, 1, 0, None), pairs=(("link", "K"), ("n", "k"), ("rule", "K")), kinds={"rule": "cat"}, key="Q4"))
        S.append(dict(name=f"qmem|B-space|{case}", cls="qmem", sp=QM.SB, f=(lambda p, c=case: QM.J(QM.mem_B(c, *p))), start=(1, None, 0, 0, 0), pairs=(("c", "K"),), kinds={}, key="Q4B"))
    for case in ("worst", "mid", "best"):
        S.append(dict(name=f"link2|{case}", cls="link2", sp=LK2.SA, f=(lambda p, c=case: LK2.J(LK2.metrics_A(c, *p))), start=(2, "same", "all", 0.35, 1), pairs=(("n", "rule"), ("win", "R"), ("kind", "rule")), kinds={"kind": "cat", "rule": "cat"}, key="L2"))
        S.append(dict(name=f"photon2|{case}", cls="photon2", sp=PH2.SP, f=PH2.f_case(case, "A"), start=("threshold", 0.05, 1, 1.0, 0, 0, "none"), pairs=(("gate", "mu"), ("delta", "win"), ("m", "sel")), kinds={"gate": "cat", "sel": "cat"}, key="P2"))
    for tag, ITS in (("g2", models2.ITEMS), ("nuc", nuc2.NITEMS)):
        for iid, it in ITS.items:
            for case in ("worst", "middle", "best"): S.append(dict(name=f"{tag}|{iid}|{case}", cls=tag, sp=it["space"], f=(lambda p, i=it, c=case: i["J"](p, c)), start=it["base"], pairs=it["pairs"], kinds=it["kinds"] or {}, key=iid))
    return S
def warm_points(spec):
    """C3 fix for D3: Lane B (standard BO) is warm-started with its own earlier best points (its first-pass best and its best from previous passes): standard practice, no knowledge from Lane A or from the designs is added."""
    out = []; sp = spec["sp"]
    for strs in WARM.get(spec["name"], []):
        try: p = tuple(next(x for x in v if str(x) == s) for (n, v), s in zip(sp, strs))
        except StopIteration: continue
        if p not in out: out.append(p)
    return out
def top3(cache):
    pts = sorted(((v, p) for p, v in cache.items if v > 0), key=lambda x: -x[0]); return [[list(map(str, p)), v] for v, p in pts[:3]]
SPECS = []; COUNTS = {}; FIRSTB = {}; ESCALATE = False; WARM = {}
def job(i):
    spec, counts = SPECS[i], COUNTS; sp = spec["sp"]; f = spec["f"]; names = [n for n, _ in sp]; t0 = time.time; size = math.prod(len(v) for _, v in sp)
    # ---- lane A: scaled-down screen (stage 1) then coordinate descent from the top 3 (stage 2)
    ordn = sorted(names, key=lambda n: -counts.get(f"{spec['key']}|{n}", 0)); perm = [names.index(n) for n in ordn]; sp2 = [sp[i] for i in perm]
    ev = Evaluator(lambda pts: [f(tuple(p[ordn.index(n)] for n in names)) for p in pts]); coarse = [(n, v[::2] if len(v) > 3 else v) for n, v in sp2]; csize = math.prod(len(v) for _, v in coarse)
    cp = list(itertools.product(*[v for _, v in coarse])) if csize <= 3000 else random.Random(7).sample(list(itertools.product(*[v for _, v in coarse])), 3000)
    js = ev(cp); order = sorted(range(len(cp)), key=lambda i: -js[i])[:3]; starts = [tuple(spec["start"][i] for i in perm)] + [cp[i] for i in order if js[i] > 0]
    scr_best = max(js) if js else 0.0; pairs = tuple(spec["pairs"]) + tuple((names[i], names[i + 1]) for i in range(len(names) - 1)); best = None; gains = {}
    for st in starts:
        b, bj, log = coord_descent(sp2, ev, st, pairs)
        if best is None or bj > best[1]: best = (b, bj)
        for ps in log:
            for k in ps["changes"]:
                for part in k.split("+"): gains[part] = gains.get(part, 0) + 1
    A = dict(best=[str(best[0][ordn.index(n)]) for n in names], J=best[1], steps=ev.steps, secs=round(time.time - t0, 3), scaled_screen=dict(points=len(cp), best_J=scr_best), top3=top3({tuple(p[ordn.index(n)] for n in names): v for p, v in ev.cache.items}))
    t3 = A["top3"]
    if t3 and t3[0][1] > A["J"] * (1 + 1e-12):   # best seen beats the descent's stopping point (gain under the 0.1% rule): keep the best seen
        A["best"] = [str(x) for x in t3[0][0]]; A["J"] = t3[0][1]
    # ---- lane B: 3-seed GP Bayesian optimisation
    t0 = time.time; evB = Evaluator(lambda pts: [f(tuple(p)) for p in pts]); bB = None
    for sd in (11, 22, 33):
        b, bj, _ = bayes_opt(sp, evB, spec["kinds"], [spec["start"]] + warm_points(spec), random.Random(sd), batch=4, block=16, max_evals=240, n_rand=24, ncand=2500)
        if bB is None or bj > bB[1]: bB = (b, bj)
    fb = FIRSTB.get(spec["name"]); esc = 0
    if ESCALATE and fb and bB[1] < fb * 0.999:   # phase 4 extra max: Lane B retries with more seeds and a larger budget when it fell below its own first pass
        for sd in (44, 55, 66, 77):
            b, bj, _ = bayes_opt(sp, evB, spec["kinds"], [spec["start"]] + warm_points(spec), random.Random(sd), batch=4, block=16, max_evals=420, n_rand=40, ncand=4000); esc += 1
            if bj > bB[1]: bB = (b, bj)
    B = dict(best=list(map(str, bB[0])), J=bB[1], escalated=esc, steps=evB.steps, secs=round(time.time - t0, 3), top3=top3(evB.cache))
    truth = None
    if size <= 60000: truth = max(f(p) for p in itertools.product(*[v for _, v in sp]))
    return spec["name"], dict(A=A, B=B, truth=truth, size=size, gains={f"{spec['key']}|{k}": v for k, v in gains.items}, start_J=f(tuple(spec["start"])))
def first_results:
    H = HERE; F = {}
    for k, v in json.load(open(H + "/ck/ppa.json")).items: it, use, pl, c = k.split("|"); F[f"ppa|{it}|{use}|{pl}|{c}"] = (v["A"]["J"], v["B"]["J"], v["A"]["steps"], v["B"]["steps"])
    for c, v in json.load(open(H + "/ck/coldstage.json")).items: F[f"cold|{c}"] = (v["A"]["J"], v["B"]["J"], v["A"]["steps"], v["B"]["steps"])
    q = json.load(open(H + "/ck/qmem.json"))
    for c in ("worst", "mid", "best"): F[f"qmem|A-space|{c}"] = (q[c]["A"]["J"], q[c]["A"]["J"], q[c]["A"]["steps"], q[c]["A"]["steps"]); F[f"qmem|B-space|{c}"] = (q[c]["B"]["J"], q[c]["B"]["J"], q[c]["B"]["steps"], q[c]["B"]["steps"])
    l2 = json.load(open(H + "/ck/link2.json")); p2 = json.load(open(H + "/ck/photon2.json"))
    for c in ("worst", "mid", "best"): F[f"link2|{c}"] = (l2[c]["A"]["J"], l2[c]["B"]["J"], l2[c]["A"]["steps"], l2[c]["B"]["steps"]); F[f"photon2|{c}"] = (p2[c]["A"]["J"], p2[c]["B"]["J"], p2[c]["A"]["steps"], p2[c]["B"]["steps"])
    for p in glob.glob(H + "/../work-race2-2026-11-19/ck2/*.json"):
        d = json.load(open(p))
        for c, v in d["cases"].items: F[f"g2|{d['id']}|{c}"] = (v["A"]["J"], v["B"]["J"], v["A"]["steps"], v["B"]["steps"])
    for p in glob.glob(H + "/../work-race2-2026-11-19/ck2_nuc/*.json"):
        d = json.load(open(p))
        for c, v in d["cases"].items: F[f"nuc|{d['id']}|{c}"] = (v["A"]["J"], v["B"]["J"], v["A"]["steps"], v["B"]["steps"])
    return F
import glob
if __name__ == "__main__":
    PREV = None
    if LABEL.startswith('c3'):                      # reuse verified (determinism-confirmed) phase-7 cells that nothing touches; rerun only cells whose Lane B fell below its own first pass (D3) and link2
        PREV = json.load(open(HERE + '/ck/supermax_p7.json'))['rows']
        for lab in ('p2', 'p3', 'p4', 'p6', 'p7'):
            pj = json.load(open(HERE + f'/ck/supermax_{lab}.json'))['rows'] if os.path.exists(HERE + f'/ck/supermax_{lab}.json') else {}
            for n, r in pj.items: WARM.setdefault(n, []).append(r['B_best'])
        for k, v in json.load(open(HERE + '/ck/ppa.json')).items:
            it, use, pl, c = k.split('|'); WARM.setdefault(f'ppa|{it}|{use}|{pl}|{c}', []).append([str(x) for x in v['B']['best']])
    store = LearnedStore(HERE + "/ck/supermax.store"); st, _ = store.load; counts = (st or {}).get("observer", {}).get("counts", {}); S = specs; t0 = time.time; COUNTS.update(counts); FIRSTB.update({k: v[1] for k, v in first_results.items if v and v[1]}); ESCALATE = LABEL in ('p4', 'p4b', 'p6', 'p7') or LABEL.startswith('c3')
    # worst case first (design rule): stable sort puts worst before middle before best
    S.sort(key=lambda s: {"worst": 0, "mid": 1, "middle": 1, "best": 2}[s["name"].split("|")[-1]])
    if PREV is not None:
        FB = FIRSTB; keep = []
        for s_ in S:
            pr = PREV.get(s_['name']); fb = FB.get(s_['name'])
            if pr is None or (fb and pr['B_J'] < fb * 0.999) or s_['name'].startswith('link2'): keep.append(s_)
        print('C3 rerun cells', len(keep), 'of', len(S), '(rest reused from verified p7)', flush=True); S = keep
    SPECS.extend(S)
    with Pool(7) as pl: res = dict(pl.map(job, range(len(S)), chunksize=3))
    newc = dict(counts)
    for n, r in res.items:
        for k, v in r["gains"].items: newc[k] = newc.get(k, 0) + v
    store.save({"observer": {"counts": newc, "runs": (st or {}).get("observer", {}).get("runs", 0) + 1}, "brains": {"learned": {}, "learned_seen": 0}})
    F = first_results; rows = {}
    if PREV is not None:
        rows.update({n: dict(r) for n, r in PREV.items if n not in res})
    for n, r in res.items:
        f0 = F.get(n); rows[n] = dict(A_J=r["A"]["J"], B_J=r["B"]["J"], truth=r["truth"], A_steps=r["A"]["steps"], B_steps=r["B"]["steps"], first=f0, A_best=r["A"]["best"], B_best=r["B"]["best"], A_top3=r["A"]["top3"], B_top3=r["B"]["top3"], scaled_screen=r["A"]["scaled_screen"], start_J=r["start_J"], size=r["size"])
    rows = {k: rows[k] for k in sorted(rows)}
    out = dict(label=LABEL, wall=round(time.time - t0, 1), rows=rows, learned_runs=(st or {}).get("observer", {}).get("runs", 0) + 1)
    json.dump(out, open(f"{HERE}/ck/supermax_{LABEL}.json", "w"), indent=1, default=str); json.dump(out, open(f"{HERE}/ck/supermax.json", "w"), indent=1, default=str)
    nA = sum(1 for r in rows.values if r["truth"] and r["A_J"] >= 0.999 * r["truth"]); nB = sum(1 for r in rows.values if r["truth"] and r["B_J"] >= 0.999 * r["truth"]); nt = sum(1 for r in rows.values if r["truth"])
    imp = [r["A_J"] / r["first"][0] - 1 for r in rows.values if r["first"] and r["first"][0] > 0]; impB = [r["B_J"] / r["first"][1] - 1 for r in rows.values if r["first"] and r["first"][1] > 0]
    print(LABEL, "cells", len(rows), "wall", out["wall"], "| A at exhaustive best", nA, "of", nt, "| B", nB, "| mean J change vs first A %.3f%% B %.3f%%" % (100 * sum(imp) / len(imp), 100 * sum(impB) / len(impB)), "| A steps", sum(r["A_steps"] for r in rows.values), "B steps", sum(r["B_steps"] for r in rows.values))
