#!/usr/bin/env python3
"""Analysis of the combine run (pass 4): headline gains, candidates (top 3), ablation, sensitivities, baselines. Writes ck_analysis.json"""
import json, math, itertools, sys, os
import cmb_model as M
from cmb_run import TIERS, space, canon
R = json.load(open("ck_run_p4.json"))["rows"]; WLS = list(M.WL); CS = M.CASES
def gm(xs): return math.exp(sum(math.log(x) for x in xs) / len(xs))
def cfgs(p): return M.cfg_of(tuple(p))
def ev(p, wl, c, **kw): return M.evaluate(cfgs(p) if not isinstance(p, dict) else p, wl, c, **kw)
BASEP = tuple(M.BASE[n] for n in M.NAMES)
out = dict(headline={}, candidates={}, ablation={}, single={}, sens={}, baselines={}, ties={})
# ---- 1. headline: truth winner vs public baseline per workload x tier x case (speed objective), plus energy objective
for tier in TIERS:
    for wl in WLS:
        row = {}
        for c in CS:
            rs = R[f"{wl}|{tier}|speed"][c]; re_ = R[f"{wl}|{tier}|energy"][c]; b = ev(BASEP, wl, c)
            t = ev(rs["A"]["best"], wl, c); te = ev(re_["A"]["best"], wl, c)
            row[c] = dict(base_tps=b["tps"], tps=t["tps"], tps_gain=t["tps"] / b["tps"] - 1, J_gain=rs["A"]["J"] / rs["base"]["J"] - 1, P_base=b["P"], P=t["P"], ept_ratio=t["ept"] / b["ept"], R=t["R"],
                          en_gain_tokens_per_J=(1 / te["ept"]) / (1 / b["ept"]) - 1, en_tps_ratio=te["tps"] / b["tps"], A_best=rs["A"]["best"], A_at_truth=rs["A"]["J"] >= rs["truth"]["J"] * (1 - 1e-9), B_at_truth=rs["B"]["J"] >= rs["truth"]["J"] * (1 - 1e-9), A_vs_truth=rs["A"]["J"] / rs["truth"]["J"], B_vs_truth=rs["B"]["J"] / rs["truth"]["J"], A_steps=rs["A"]["steps"], B_steps=rs["B"]["steps"])
        out["headline"][f"{tier}|{wl}"] = row
# ---- 2. candidates: pool = Lane A winners + exhaustive top lists, scored on all 18 points under the speed objective, per tier
from multiprocessing import Pool
BASEV = {(wl, c): ev(BASEP, wl, c) for wl in WLS for c in CS}
def _score_chunk(args):
    mm, first = args; res = []
    sp = space(mm)
    for rest in itertools.product(*[v for _, v in sp[1:]]):
        p = (first,) + rest
        if not canon(p): continue
        g = {c: gm([M.evaluate(cfgs(p), wl, c)["J"] / BASEV[(wl, c)]["J"] for wl in WLS]) for c in CS}
        ept = gm([M.evaluate(cfgs(p), wl, c)["ept"] / BASEV[(wl, c)]["ept"] for wl in WLS for c in CS])
        res.append((p, g, ept))
    return res
def full_scores(tier):
    mm = TIERS[tier]; firsts = space(mm)[0][1]
    with Pool(7) as pl: parts = pl.map(_score_chunk, [(mm, f) for f in firsts])
    return [x for r in parts for x in r]
for tier in TIERS:
    allsc = full_scores(tier); out.setdefault("n_scored", {})[tier] = len(allsc)
    sc = [(min(g.values), g, p, e) for p, g, e in allsc]
    sc.sort(key=lambda x: (-round(x[1]["worst"], 2), -round((x[1]["mid"] + x[1]["best"]) / 2, 3), x[3], M.n_inv(cfgs(x[2]))))   # worst case first (design rule), then mid+best, then fewest parts
    out["candidates"][tier] = [dict(cfg=cfgs(p), score=g, minscore=m_, n_inv=M.n_inv(cfgs(p)), per_wl={wl: {c: ev(p, wl, c)["J"] / ev(BASEP, wl, c)["J"] - 1 for c in CS} for wl in WLS}, per_wl_ept={wl: {c: ev(p, wl, c)["ept"] / ev(BASEP, wl, c)["ept"] for c in CS} for wl in WLS}, per_wl_P={wl: {c: ev(p, wl, c)["P"] for c in CS} for wl in WLS}) for m_, g, p, e_ in sc[:12]]
    out["ties"][tier] = [dict(cfg=cfgs(p), minscore=m_) for m_, g, p, e_ in sc[:12]]
# ---- 3. ablation of the top candidate per tier (turn each piece off) and each piece alone
PIECES = {"memory line": dict(mem="HBM", omtune="saved", m=1, route="saved"), "more bandwidth fitted (m>1)": dict(m=1), "the TIM": dict(tim="public"), "freezer-style loop": dict(fz=0), "cross-chip sharing": dict(xchip=0), "Syldrun brains": dict(brains=0), "the CPU core": dict(core=0), "qubit support": dict(qubit=0), "tuned lane routing": dict(route="saved"), "tuned memory setting": dict(omtune="saved")}
for tier, cl in out["candidates"].items:
    top = cl[0]["cfg"]; res = {}
    for name, off in PIECES.items:
        c2 = dict(top); c2.update(off); res[name] = {c: gm([ev(c2, wl, c)["J"] / ev(top, wl, c)["J"] for wl in WLS]) - 1 for c in CS}
    out["ablation"][tier] = res
    single = {}
    for name, off in PIECES.items:
        on = {k: top[k] for k in off}; c2 = dict(M.BASE); c2.update(on); single[name] = {c: gm([ev(c2, wl, c)["J"] / ev(BASEP, wl, c)["J"] for wl in WLS]) - 1 for c in CS}
    out["single"][tier] = single
# ---- 4. sensitivities for the overall top candidate (free tier) and the iso-bandwidth one
def cand(tier, i=0): return out["candidates"][tier][i]["cfg"]
SENS = {}
for tier in TIERS:
    top = cand(tier); s = {}
    for label, kw in (("as run (FP8 weights, BF16 KV)", {}), ("public baseline and the stack both: FP4 weights + FP8 KV (decode/prefill only)", dict(wf=0.5, kf=0.5))):
        s[label] = {}
        for wl in WLS:
            kind = M.WL[wl]["kind"]; s[label][wl] = {}
            for c in CS:
                if kw and kind == "train": s[label][wl][c] = None; continue
                b = M.evaluate(M.BASE, wl, c, **kw); t = M.evaluate(top, wl, c, **kw); s[label][wl][c] = t["tps"] / b["tps"] - 1
    # no clock boost: fmax capped at 1.0
    old = {c: M.PUBCASE[c]["fmax"] for c in CS}
    for c in CS: M.PUBCASE[c]["fmax"] = 1.0
    s["no clock above rated"] = {wl: {c: M.evaluate(top, wl, c)["tps"] / M.evaluate(M.BASE, wl, c)["tps"] - 1 for c in CS} for wl in WLS}
    for c in CS: M.PUBCASE[c]["fmax"] = old[c]
    # beta (non-GEMM bytes per FLOP) halved: compute-heavier world
    oldb = {c: M.PUBCASE[c]["beta"] for c in CS}
    for c in CS: M.PUBCASE[c]["beta"] = oldb[c] * 0.5
    s["non-GEMM memory traffic halved"] = {wl: {c: M.evaluate(top, wl, c)["tps"] / M.evaluate(M.BASE, wl, c)["tps"] - 1 for c in CS} for wl in WLS}
    for c in CS: M.PUBCASE[c]["beta"] = oldb[c]
    # compute dies cannot ingest more bandwidth: m forced 1
    t1 = dict(top); t1["m"] = 1
    s["bandwidth ingest m forced to 1"] = {wl: {c: M.evaluate(t1, wl, c)["tps"] / M.evaluate(M.BASE, wl, c)["tps"] - 1 for c in CS} for wl in WLS}
    SENS[tier] = s
out["sens"] = SENS
# ---- 5. other public baselines (same workloads, same code, own rated power): tokens/s per rated kW ratio of the top free-tier candidate (on Rubin dies) vs each baseline
top = cand("m up to 8 (free)")
for hw in M.HW:
    out["baselines"][hw] = {wl: {c: (M.evaluate(top, wl, c)["tps"] / M.HW["VR-NVL72"]["Pcap"]) / (M.evaluate(M.BASE, wl, c, hw_name=hw)["tps"] / M.HW[hw]["Pcap"]) for c in CS} for wl in WLS}
    out["baselines"][hw + "|public-only"] = {wl: {c: M.evaluate(M.BASE, wl, c, hw_name=hw)["tps"] for c in CS} for wl in WLS}
json.dump(out, open("ck_analysis.json", "w"), indent=1, default=str)
for tier in TIERS:
    print(tier, "top candidate", out["candidates"][tier][0]["cfg"], {c: round(v, 3) for c, v in out["candidates"][tier][0]["score"].items})
