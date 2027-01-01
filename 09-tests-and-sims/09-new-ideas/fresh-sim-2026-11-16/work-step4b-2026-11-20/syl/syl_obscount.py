#!/usr/bin/env python3
"""Observer COUNT and TOPOLOGY sweep (project : '').
N = 1, 2, 3, 5, 10, 20 observers; topologies: CLONES (same type, different data slices), DIVERSE (the four observer types cycled: bigram, local trigram, word pair, length/entropy profile), HIERARCHY (one full main observer + N-1 specialised sub observers that report up, the 'reflection').
Learning modes: SHARDED + SHARED (live traffic split across observers, every accepted line goes to a central store that all observers learn) and REPLICATED (every observer reads all traffic, learns only its own accepted lines, no sharing).
Six learning passes (pass 0 = the checks). Aggregate = max of the observer z-scores, threshold from benign calibration at 2% FPR (never cheat). Measured on real benign text with inert synthetic attacks (12 families); miss-overlap compares with the 0.95 found for diverse brains earlier.
Wall-clock per pass = lines per observer (parallel); compute = total lines processed plus 0.1 per share message. Stand-in parts: the attack mix and the traffic."""
import sys, os, math, random, itertools, json, time, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import syl_observer as OB, syl_data as D
LM = OB.LM; SS_ = OB.SS_; CS = list(D.CASES); NS = [1, 2, 3, 5, 10, 20]; PASSES = 6; TYPES = [OB.CharM, OB.SubC, OB.SubW, OB.SubL]
def make_obs(i, topo, n, seed):
    rr = random.Random(seed * 1000 + i); init = rr.sample(LM[1000:2000], 500)
    if topo == "clones": cls = OB.CharM
    elif topo == "diverse": cls = TYPES[i % 4]
    else: cls = OB.CharM if i == 0 else TYPES[(i - 1) % 3 + 1]
    return cls(init)
def attacks(rr, case, k, pool):
    return [g[0][1] for g in D.make_attacks(pool, k, rr, D.CASES[case]["mim"], True)]
def zscore(o, l): return o.z(l)
def run(topo, n, mode, case, seed=1, log=None):
    rr = random.Random(seed + 17); obs = [make_obs(i, topo, n, seed) for i in range(n)]
    cal = SS_["cal"][:700]; tst = SS_["test"][:500]; atk_t = attacks(random.Random(777 + CS.index(case)), case, 260, tst); seen = [set for _ in obs]; res = []
    def evaluate:
        zc = np.array([[o.z(l) for l in cal] for o in obs]); zt = np.array([[o.z(l) for l in tst] for o in obs]); za = np.array([[o.z(l) for l in atk_t] for o in obs])
        mc = zc.max(0); th = np.quantile(mc, .98); catch = float((za.max(0) >= th).mean); fpr = float((zt.max(0) >= th).mean)
        mm = zc.mean(0); thm = np.quantile(mm, .98); catch_mean = float((za.mean(0) >= thm).mean); fpr_mean = float((zt.mean(0) >= thm).mean)
        miss = []
        for k in range(n):
            tk = np.quantile(zc[k], .98); miss.append(set(np.where(za[k] < tk)[0]))
        jac = [len(a & b) / max(len(a | b), 1) for a, b in itertools.combinations(miss, 2)] if n > 1 else [1.0]
        evaluate.extra = (catch_mean, fpr_mean)
        return catch, fpr, float(np.mean(jac)), [float((za[k] >= np.quantile(zc[k], .98)).mean) for k in range(n)]
    lines_proc = 0
    for p in range(PASSES + 1):
        if p > 0:
            pool = LM[1800 + 200 * (p - 1):1800 + 200 * p]; traffic = list(pool) + attacks(rr, case, 60, pool); rr.shuffle(traffic)
            if mode == "quorum":                                                 # every observer judges every line; learned by all only if a majority sees it as normal and none sees it as strongly odd (needs >= 3 observers to mean anything)
                for l in traffic:
                    zs = [o.z(l) for o in obs]; lines_proc += n
                    if sum(z < 1.2 for z in zs) > n / 2 and max(zs) < 3.0 and len(l) <= 200 and l not in seen[0]:
                        for j, o in enumerate(obs): o.learn(l); seen[j].add(l)
                slices = [[] for _ in obs]; central = []
            elif mode == "sharded": slices = [traffic[i::n] for i in range(n)]
            else: slices = [traffic] * n
            central = []
            for i, o in enumerate(obs):
                for l in slices[i]:
                    lines_proc += 1
                    if o.z(l) < 1.5 and len(l) <= 200 and l not in seen[i]:
                        o.learn(l); seen[i].add(l); central.append((i, l))
            if mode == "sharded" and n > 1:
                for i, l in central:
                    for j, o in enumerate(obs):
                        if j != i and l not in seen[j]: o.learn(l); seen[j].add(l)
                lines_proc += 0.1 * len(central) * (n - 1)
        c, f, j, solo = evaluate; wall = (len(traffic) / n if mode == "sharded" else len(traffic)) if p > 0 else 0
        res.append(dict(catch_mean=evaluate.extra[0], fpr_mean=evaluate.extra[1], pass_no=p, catch=c, fpr=f, miss_overlap=j, solo=solo, wall_lines=wall, compute=lines_proc))
    return res
def summarize(res):
    fin = res[-1]["catch"]; first = res[0]["catch"]; conv = next((r["pass_no"] for r in res if r["catch"] >= first + .9 * (fin - first)), PASSES) if fin > first + .005 else 0
    return dict(start=first, final=fin, gain=fin - first, passes_to_90pct_of_gain=conv, fpr=res[-1]["fpr"], overlap=res[-1]["miss_overlap"], wall=sum(r["wall_lines"] for r in res), compute=res[-1]["compute"])
if __name__ == "__main__":
    out = {}; cs = sys.argv[1]; fn = os.path.join(HERE, f"SYL-OBSERVER-COUNT-{cs}.json"); t0 = time.time
    if os.path.exists(fn): out = json.load(open(fn))
    for case in [cs]:
        for topo in ("clones", "diverse", "hierarchy"):
            for mode in ("sharded", "replicated", "quorum"):
                for n in NS:
                    key = f"{case}|{topo}|{mode}|{n}"
                    if key in out: continue
                    out[key] = run(topo, n, mode, case); json.dump(out, open(fn, "w"), default=float)
                print(case, topo, mode, round(time.time - t0), "s", flush=True)
    print("done")
