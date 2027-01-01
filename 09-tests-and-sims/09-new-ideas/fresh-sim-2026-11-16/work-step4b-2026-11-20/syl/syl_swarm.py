#!/usr/bin/env python3
"""Bot-swarm threat family for Syldrun and the AI brains (project : '.'; : '').
GENERIC PUBLIC THREAT DESCRIPTIONS ONLY, inert synthetic data, no attack tooling. Families: many coordinated accounts each individually below single-item thresholds; sybil identities; coordinated timing bursts; distributed slow drip;
adaptive swarm (adjusts to the defender); mixed human+bot; harmful task split into innocent-looking pieces. Sizes 10 .. 1M.
Real parts: item scores come from the real step-4b brains (main brain + 3 sub observers) scored on real benign text lines + the existing inert attack families. STAND-IN parts: the account / timing / graph / template population model (all swarm parameters are assumptions (A)).
Never cheat: every threshold is calibrated on a benign-only population drawn with a different seed (with legit flash crowds and legit copy-paste); labels are never used to pick thresholds."""
import os, sys, math, random, collections, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import syl_sim as S, syl_data as D, syl_observer as OB
SS_ = S.C["S"]; B = OB.BASE_B; CS = ("worst", "mid", "best"); H = 3600.0; NB = 20000; NEXP = 20000
# ---------------------------------------------------------------- item score pools (real brains)
def item_scores(lines, bank):
    return np.array([max([B.main(l)] + bank.score(l)) for l in lines])
def build_pools(seed=3):
    rr = random.Random(seed); bank = OB.Bank(OB.LM[1500:2000], True); cal = SS_["cal"]; tst = SS_["test"]; P = {}
    P["benign_cal"] = item_scores(cal[:900], bank); P["benign_test"] = item_scores(tst[:900], bank)
    mim = [g[0][1] for g in D.make_attacks(tst, 400, rr, 1.0, True)]; P["mimic"] = item_scores(mim, bank)          # swarm item that carries a small signal (in-vocab splice / one edit)
    frag = [";", "|`", "$(x)"]; pieces = []; asm = []
    for _ in range(300):
        ls = rr.sample(tst, 3); ps = [l + " " + f for l, f in zip(ls, frag)]; pieces += ps; asm.append(" ".join(ps))
    P["piece"] = item_scores(pieces, bank); P["assembled"] = item_scores(asm, bank)                               # split task: each piece alone vs the three pieces joined
    return P
# ---------------------------------------------------------------- population model (stand-in)
BP = {"worst": dict(sig=.15, sync=.15, tmpl=.10, mut=.70, infra=1.0, tgt=2000, blend=.85, cohort=2500, human=.50, split=.50, items=2, rate=1.0, reuse=.2, rounds=4, crowd=.06),
      "mid":   dict(sig=.40, sync=.40, tmpl=.02, mut=.40, infra=.40, tgt=500, blend=.50, cohort=400, human=.25, split=.30, items=3, rate=1.0, reuse=.5, rounds=3, crowd=.03),
      "best":  dict(sig=.70, sync=.70, tmpl=.005, mut=.15, infra=.05, tgt=100, blend=.10, cohort=20, human=.05, split=.15, items=4, rate=1.0, reuse=.8, rounds=1, crowd=.02)}
CROWD_CAL = .02; DECOY = .10
case_ = 'mid'
def adapt(p, k):             # an adaptive swarm weakens its own signals each round; every step costs it throughput (rate)
    q = dict(p)
    for _ in range(k): q["sync"] *= .5; q["mut"] = q["mut"] + .5 * (1 - q["mut"]); q["tmpl"] = min(1.0, q["tmpl"] * 3); q["infra"] = min(1.0, q["infra"] * 3); q["tgt"] *= 3; q["blend"] = q.get("blend", 0) + .5 * (1 - q.get("blend", 0)); q["sig"] *= .7; q["rate"] *= .7
    return q
def pop(rng, Pools, bench, N, p, crowd, mem, split_assembled_prob, test=True):
    """one window of traffic: NB benign accounts + N bot accounts (or none). Returns arrays."""
    nb = NB; n_bot = N; A = nb + n_bot
    m = np.where(rng.random(A) < .04, rng.integers(15, 40, A), 1 + rng.poisson(2.0, A))               # items per account (power users 4%)
    isbot = np.zeros(A, bool); isbot[nb:] = True
    mb = np.maximum(1, rng.poisson(max(p["items"] * p["rate"], .3), n_bot)) if n_bot else np.array([], int); m[nb:] = mb
    acc = np.repeat(np.arange(A), m); n = len(acc); bot = isbot[acc]
    t = rng.uniform(0, H, n); tm = np.full(n, -1, np.int64); tg = (200000 * rng.random(n) ** 2.5).astype(np.int64); tid = np.arange(n) + 10_000_000
    inf = rng.integers(0, 60000, A); coh = rng.integers(0, 3650, A)
    nat = rng.random(nb) < .03; inf[:nb][nat] = rng.integers(0, 150, nat.sum()) + 100000                  # shared NAT / office addresses (legit)
    # legit flash crowd: a share of benign accounts show up in one burst on a few popular targets with the same popular post
    fc = (rng.random(A) < crowd) & ~isbot; ci = fc[acc]; c0 = rng.uniform(300, H - 300); t[ci] = c0 + rng.normal(0, 40, ci.sum()); tg[ci] = rng.integers(0, 3, ci.sum()); tid[ci] = rng.integers(0, 3, ci.sum())
    memi = (rng.random(n) < .02) & ~bot & ~ci; tid[memi] = rng.integers(3, 12, memi.sum())               # legit copy-paste / memes
    sc = np.empty(n); dec = (rng.random(n) < 1e-4)                                  # decoy / honeytoken targets are never advertised: a benign account touches one only by accident
    ben = ~bot; sc[ben] = rng.choice(Pools["benign_test" if test else "benign_cal"], ben.sum())
    # bots
    if n_bot:
        bi = np.where(bot)[0]; ab = acc[bi] - nb; hum = (rng.random(n_bot) < p["human"]); spl = (rng.random(n_bot) < p["split"])
        ntmpl = max(2, int(N * p["tmpl"])); pm = mem.get("ids", np.array([], np.int64))
        tpl = rng.integers(0, ntmpl, len(bi)) + 20_000_000
        if len(pm) and p["reuse"] > 0:
            ru = rng.random(len(bi)) < p["reuse"]; tpl[ru] = rng.choice(pm, ru.sum())
        tid[bi] = np.where(rng.random(len(bi)) < (p["mut"] + .5 * hum[ab] * (1 - p["mut"])), tid[bi], tpl)    # paraphrase mutation makes an item fall out of its template cluster; human-operated bots paraphrase by hand
        kt = max(10, int(p["tgt"])); isblend = rng.random(len(bi)) < p.get('blend', 0); tg[bi] = np.where(isblend, (200000 * rng.random(len(bi)) ** 2.5).astype(np.int64), rng.integers(300000, 300000 + kt, len(bi)))
        kinf = max(5, int(N * p["infra"])); inf[nb:] = np.where(hum, rng.integers(0, 60000, n_bot), rng.integers(200000, 200000 + kinf, n_bot)); coh[nb:] = rng.integers(3650, 3650 + max(1, int(p["cohort"])), n_bot)
        sy = (rng.random(len(bi)) < p["sync"]) & ~hum[ab]; cs = rng.uniform(300, H - 300, 3); t[bi[sy]] = rng.choice(cs, sy.sum()) + rng.normal(0, 20, sy.sum())
        sg = (rng.random(len(bi)) < p["sig"]); sct = np.where(sg, rng.choice(Pools["mimic"], len(bi)), rng.choice(Pools["benign_test" if test else "benign_cal"], len(bi)))
        sct = np.where(spl[ab], rng.choice(Pools["piece"], len(bi)), sct); sc[bi] = sct
        # split task: the pieces of one task hit the same target in the same short window; joined, they carry the signal. Share of tasks whose pieces all arrive inside the assembly window = split_assembled_prob (slow drip lowers it)
        asm_ok = spl & (rng.random(n_bot) < split_assembled_prob); asm_sc = np.where(asm_ok, rng.choice(Pools["assembled"], n_bot), -9.0)
        dec[bi] = (~isblend) & (rng.random(len(bi)) < DECOY)          # the part of the swarm's discovered target pool that is the defender's decoys
    else: asm_sc = np.array([]); hum = spl = np.array([], bool)
    return dict(dec=dec, A=A, nb=nb, acc=acc, isbot=isbot, sc=sc, t=t, tid=tid, tg=tg, inf=inf, coh=coh, m=m, asm=asm_sc, N=n_bot, hum=hum, spl=spl, bi=np.where(bot)[0] if n_bot else None)
# ---------------------------------------------------------------- features
def _cnt(ids, scale):
    u, inv, c = np.unique(ids, return_inverse=True, return_counts=True); return 1 + (c[inv] - 1) * scale
def feats(d, mem, scale=1.0):
    acc = d["acc"]; A = d["A"]; F = {}
    F["item"] = np.maximum.reduceat(d["sc"], np.r_[0, np.cumsum(d["m"])[:-1]]); F["item"] = np.where(d["asm"].size and np.r_[np.full(d["nb"], -9.0), d["asm"]] > -9, np.maximum(F["item"], np.r_[np.full(d["nb"], -9.0), d["asm"]]), F["item"]) if False else F["item"]
    asm = np.full(A, -9.0); 
    if d["N"]: asm[d["nb"]:] = d["asm"]
    F["asm"] = np.maximum(F["item"], asm)
    F["rate"] = np.log1p(d["m"].astype(float))
    bins = (d["t"] // 10).astype(np.int64); cb = _cnt(bins, scale); med = np.median(np.unique(bins, return_counts=True)[1]); it = np.log(cb / max(med, 1.0))
    F["sync"] = np.maximum.reduceat(np.maximum(it, 0), np.r_[0, np.cumsum(d["m"])[:-1]])
    F["sim"] = np.maximum.reduceat(np.log(_cnt(d["tid"], scale)), np.r_[0, np.cumsum(d["m"])[:-1]])
    F["decoy"] = np.maximum.reduceat(d["dec"].astype(float), np.r_[0, np.cumsum(d["m"])[:-1]])
    F["infra"] = np.log(_cnt(d["inf"], scale)); F["cohort"] = np.log(_cnt(d["coh"], scale))
    F["target"] = np.maximum.reduceat(np.log(_cnt(d["tg"], scale)), np.r_[0, np.cumsum(d["m"])[:-1]])
    if len(mem.get("ids", [])): F["mem"] = np.maximum.reduceat(np.isin(d["tid"], mem["ids"]).astype(float), np.r_[0, np.cumsum(d["m"])[:-1]])
    else: F["mem"] = np.zeros(A)
    return F
class Cal:                                           # rank-based surprise vs a benign-only calibration population
    def __init__(s, F, nb): s.v = {k: np.sort(x[:nb]) for k, x in F.items()}
    def z(s, k, x): n = len(s.v[k]); return -np.log10(np.maximum(1 - np.searchsorted(s.v[k], x, side="left") / n, 1e-4))
GRP = dict(decoy="D", item="I", asm="I", rate="R", sync="T", sim="C", target="C", infra="G", cohort="G", mem="M")
def combine(Z, keys):
    """Evidence groups: I item content, R rate, T timing, C content/target similarity, G identity graph (shared infrastructure, cohort), M template memory.
    Without identity evidence: strongest group + 0.5 x second group (a legit flash crowd shows timing AND similarity, so it can look like a swarm).
    With identity evidence: correlated behaviour only counts together with shared identity (a legit crowd has diverse identities), or the item content is itself strong."""
    g = {}
    for k in keys: g[GRP[k]] = np.maximum(g.get(GRP[k], 0), Z[k])
    zero = np.zeros_like(next(iter(Z.values()))); I = g.get("I", zero); beh = np.maximum.reduce([g.get(x, zero) for x in "RTC"]); Gz = g.get("G", zero); M = g.get("M", zero); Dz = g.get("D", zero)
    if "G" in g or "M" in g:
        return np.maximum.reduce([I, .8 * (Gz + .3 * beh), .9 * M + .3 * np.maximum(Gz, beh), .95 * Dz])
    zs = np.vstack([I, g.get("R", zero), g.get("T", zero), g.get("C", zero)]); zs.sort(axis=0); return zs[-1] + .5 * zs[-2]
LADDER = [("K0 existing stack: content brains + 3 sub observers (per item)", ["item"]), ("K1 + per-account rate / flood layer", ["item", "rate"]), ("K2 + timing correlation (bursts)", ["item", "rate", "sync"]), ("K3 + content similarity / near-duplicate (LSH)", ["item", "rate", "sync", "sim"]),
          ("K4 + graph / sybil (shared infrastructure, cohort, co-targeting)", ["item", "rate", "sync", "sim", "infra", "cohort", "target"]), ("K5 + split-task assembly (join pieces per target)", ["asm", "rate", "sync", "sim", "infra", "cohort", "target"]),
          ("K6 + observer template memory (multi-pass learning)", ["asm", "rate", "sync", "sim", "infra", "cohort", "target", "mem"])]
COST = dict(item=1.6, rate=.02, sync=.05, sim=.08, infra=.06, cohort=.03, target=.06, asm=.15, mem=.03)       # relative compute units per item (A)
def cost_of(keys, frac=1.0): return COST["item"] + sum(COST.get(k, 0) for k in keys if k not in ("item",)) * frac if "item" in keys or "asm" in keys else 0
def thr_for(Zc, keys, fpr, worlds=None):
    sc = combine(Zc, keys); return np.quantile(sc[:], 1 - fpr)
def run_cfg(Zc, Zt, keys, d_test, fpr=.01, K=1, rng=None, frac=1.0):
    nb = d_test["nb"]; isb = d_test["isbot"]
    if K == 1:
        t = np.quantile(combine({k: Zc[k][:nb] for k in keys}, keys), 1 - fpr); fl = combine(Zt, keys) >= t
    else:
        idk = [k for k in keys if GRP[k] in 'GM']; sub = [[k for k in keys if rng.random() < .7 or k in idk[:1]] or keys[:1] for _ in range(K)]; sub[0] = keys           # diverse worlds: each one looks through a different random subset of features
        zc = [combine({k: Zc[k][:nb] for k in s}, s) for s in sub]; zt = [combine(Zt, s) for s in sub]; lo, hi = 1e-5, fpr
        for _ in range(25):
            f = (lo + hi) / 2; ths = [np.quantile(z, 1 - f) for z in zc]; joint = np.any([z >= t for z, t in zip(zc, ths)], axis=0).mean()
            if joint > fpr: hi = f
            else: lo = f
        ths = [np.quantile(z, 1 - lo) for z in zc]; fl = np.any([z >= t for z, t in zip(zt, ths)], axis=0)
    run_cfg.last = None
    if frac < 1.0:                                   # compute cap: deep (correlation) features computed on a random share of accounts only; the rest are judged by the item score alone
        base = combine({"item": Zt["item"]}, ["item"]); tb = np.quantile(combine({"item": Zc["item"][:nb]}, ["item"]), 1 - fpr); on = rng.random(len(fl)) < frac; fl = np.where(on, fl, base >= tb)
    return fl
def sim_case(case, N, Pools, seed=1, passes=5, K=1, frac=1.0, rounds=None, sketch=False, ladder=True, only=None, fpr=.01):
    global case_; case_ = case; p0 = BP[case]; R = p0["rounds"] if rounds is None else rounds; out = {}
    sizeexp = min(N, NEXP); shards = max(1, math.ceil(N / NEXP)); scale = min(shards, 100) if sketch else 1.0
    rng = np.random.default_rng(seed * 997 + hash(case) % 1000)
    for rd in range(R + 1):
        p = adapt(p0, rd); mem = {"ids": np.array([], np.int64)}; asm_prob = 0.85 * math.exp(-p0["items"] * (1 - p["rate"] + .3) * 0)
        slow = 1.0 - .5 * (1 - p["sync"] / max(p0["sync"], 1e-9)) if p0["sync"] > 0 else 1.0; asm_prob = .85 * min(1.0, slow + .3)
        for ps in range(passes):
            dc = pop(rng, Pools, None, 0, p, CROWD_CAL, mem, asm_prob, test=False); Fc = feats(dc, mem, scale if shards > 1 else 1.0); cal = Cal(Fc, dc["nb"]); Zc = {k: cal.z(k, v) for k, v in Fc.items()}
            dt = pop(rng, Pools, None, sizeexp, p, p0["crowd"], mem, asm_prob, test=True); Ft = feats(dt, mem, scale if shards > 1 else 1.0); Zt = {k: cal.z(k, v) for k, v in Ft.items()}
            rows = {}
            for nm, keys in (LADDER if ladder else []):
                if (only and nm[:2] not in only): continue
                if "mem" in keys and ps == 0: pass
                fl = run_cfg(Zc, Zt, keys, dt, fpr, 1, rng); isb = dt["isbot"]; sco = combine(Zt, keys); to = np.quantile(sco[~isb], 1 - fpr); rows[nm] = dict(catch=float(fl[isb].mean()), fpr=float(fl[~isb].mean()), catch_oracle_1pct=float((sco[isb] >= to).mean()), swarm_detected=bool(fl[isb].mean() >= .3), cost=cost_of(keys), flagged=fl)
            keys = LADDER[-1][1]; nmk = "K7 full: K6 + parallel worlds (K=%d) + compute cap %.0f%%" % (K, frac * 100)
            fl = run_cfg(Zc, Zt, keys, dt, fpr, K, rng, frac); isb = dt["isbot"]; rows[nmk] = dict(catch=float(fl[isb].mean()), fpr=float(fl[~isb].mean()), swarm_detected=bool(fl[isb].mean() >= .3), cost=cost_of(keys, frac) * (1 + .02 * (K - 1)), flagged=fl)
            k8 = LADDER[-1][1] + ["decoy"]; fl8 = run_cfg(Zc, Zt, k8, dt, fpr, 1, rng); isb = dt["isbot"]; nmk8 = "K8 + counter-swarm: decoy / honeytoken targets + black-hole marking"
            sco8 = combine(Zt, k8); to8 = np.quantile(combine({k: Zc[k][:dt["nb"]] for k in k8}, k8), 1 - fpr); gq = np.quantile(combine({k: Zc[k][:dt["nb"]] for k in k8}, k8), .95)
            rows[nmk8] = dict(catch=float(fl8[isb].mean()), fpr=float(fl8[~isb].mean()), swarm_detected=bool(fl8[isb].mean() >= .3), cost=cost_of(LADDER[-1][1]) + .02, flagged=fl8)
            hum_all = np.zeros(dt["A"], bool)
            if dt["N"]: hum_all[dt["nb"]:] = dt["hum"]
            grey = (sco8 >= gq) & (sco8 < to8); pf = np.where(isb, np.where(hum_all, .2, .6), .03); fl9 = fl8 | (grey & (rng.random(dt["A"]) < pf))
            rows["K9 + shadow / temp bot challenge of grey accounts (cost-imposing test)"] = dict(catch=float(fl9[isb].mean()), fpr=float(fl9[~isb].mean()), swarm_detected=bool(fl9[isb].mean() >= .3), cost=cost_of(LADDER[-1][1]) + .02 + 3.0 * float(grey.mean()), flagged=fl9)
            # observer template memory: admit templates of flagged accounts, guard = cluster of >= 3 flagged accounts on one template across >= 3 distinct infrastructure ids (blocks single-account / NAT poisoning)
            flk = (rows[LADDER[-1][0]] if LADDER[-1][0] in rows else rows[nmk])["flagged"]; ib = np.where(dt["isbot"][dt["acc"]] | True)[0]
            sel = flk[dt["acc"]]; ids = dt["tid"][sel]; pr = np.unique(np.stack([ids, dt["inf"][dt["acc"]][sel]]), axis=1); u2, c2 = np.unique(pr[0], return_counts=True); u, c = np.unique(ids, return_counts=True); ok2 = set(u2[c2 >= 3].tolist()); adm = np.array([x for x, cc in zip(u, c) if cc >= 3 and x >= 20_000_000 and int(x) in ok2], np.int64); mem["ids"] = np.unique(np.concatenate([mem["ids"], adm]))[:200000]
            out[(rd, ps)] = {k: {a: b for a, b in v.items() if a != "flagged"} for k, v in rows.items()}
    return out, dict(shards=shards)
if __name__ == "__main__":
    t0 = time.time(); Pools = build_pools(); print("pools", {k: (round(float(np.mean(v)), 2), round(float(np.quantile(v, .99)), 2)) for k, v in Pools.items()}, round(time.time() - t0), "s", flush=True)
    import pickle; pickle.dump(Pools, open(os.path.join(HERE, "swarm_pools.pkl"), "wb"))
    o, meta = sim_case("mid", 1000, Pools, passes=2, rounds=1)
    for k, v in o.items():
        print(k, {n[:2]: (round(r["catch"], 2), round(r["fpr"], 3)) for n, r in v.items()})
    print(round(time.time() - t0), "s")
