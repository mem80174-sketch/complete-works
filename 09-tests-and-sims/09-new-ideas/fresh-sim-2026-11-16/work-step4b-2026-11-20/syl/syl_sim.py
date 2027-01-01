#!/usr/bin/env python3
"""Step-4b Syldrun catch-rate loop, part 2: the pipeline model. Every Syldrun feature is a knob here (see syl_features.py). Stand-in model, benign synthetic probes only."""
import sys, os, pickle, math, itertools, random, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import syl_data as D
C = pickle.load(open(os.path.join(HERE, "syl_cache.pkl"), "rb"))
BR = ["main", "ent", "tok", "loc", "word", "temp"]; BCOL = {n: i for i, n in enumerate(BR)}; COST = dict(sobsC=.3, sobsW=.3, sobsL=.1, main=1, ent=.3, tok=.3, loc=1, word=1, obs=1, temp=5, trans=1.5, rate=.1, asm=.5)
SOBS = dict(sobsC=16, sobsW=17, sobsL=18)
CHEAP = {"main", "ent", "tok"}
class Meta:
    def __init__(s, recs):
        s.n = len(recs); s.y = np.array([r["label"] for r in recs]); s.fam = np.array([r["fam"] for r in recs]); s.tact = np.array([r["tact"] for r in recs]); s.upd = np.array([r["upd"] for r in recs]); s.weird = np.array([r["weird"] for r in recs]); s.U = np.array([r["U"] for r in recs])
M = {k: Meta(C[k]) for k in C if k in ("fit", "cal") or k.startswith(("tune_", "test_", "testL_"))}; R = {k: C["R_" + k] for k in M}
fb = M["fit"].y == 0; MU = R["fit"][fb].mean(0); SD = R["fit"][fb].std(0) + 1e-6          # normalisers from BENIGN fit rows only
DEF = dict(brains=("main",), trans=0, rate=0, asm=0, keys=0, cascade=0, entry=0, core=1, look=5, maze=0, falsify=0, feint=0, rng=0, vetall=0.0, update=0, idle=0, sep=0, backups=0, diag=1, worlds_on=0)
OPT = dict(brains=[("main",)], trans=[0, 1], rate=[0, 1], asm=[0, 1], keys=[0, 1, 2, 3], cascade=[0, 1], entry=[0, 2, 4], core=[1, 2, 3, 4], look=[0, 5, 20, 60, 120], maze=[0, 3, 6], falsify=[0, 1], feint=[0, 1], rng=[0, 1], vetall=[0.0, .1, .3, 1.0], update=[0, 1], idle=[0, 1], sep=[0, 1], backups=[0, 1, 2, 3], worlds_on=[0, 1])
for b in BR[1:] + ["obs"]: pass
def bsets(): return [tuple(["main"] + [b for b in BR[1:] + ["obs"] if m >> i & 1]) for i, m in enumerate([0] * 0)]
def key_feat(m, cfg, case, shift=0):
    P = D.CASES[case]; K = cfg["keys"]
    if K == 0: return np.zeros(m.n)
    byp_share = {0: .35, 2: .10, 4: .02}[cfg["entry"]] * P["bypass"]
    held = np.all(m.U[:, 15:15 + K] < P["q"], axis=1); byp = m.U[:, 18] < byp_share
    f = np.where(m.y == 1, ((~held) & (~byp)).astype(float), (m.U[:, 23] < 1 - .996 ** K).astype(float)); return f
def design(Rm, m, cfg, case, neutral=False):
    cols = []; z = lambda j: np.clip((Rm[:, j] - MU[j]) / SD[j], -3, 25)
    for b in cfg["brains"]:
        if b == "obs": cols.append(np.clip(Rm[:, 6], -3, 25)); continue
        if b in SOBS: cols.append(np.clip(Rm[:, SOBS[b]], -3, 25)); continue
        j = BCOL[b]; v = z(j)
        if cfg["trans"]: v = np.maximum(v, np.clip((Rm[:, 9 + j] - MU[9 + j]) / SD[9 + j], -3, 25))
        cols.append(v)
    if cfg["trans"]: cols.append(Rm[:, 15])
    if cfg["rate"]: cols.append(np.clip(Rm[:, 7] - 1, 0, 8))
    if cfg["asm"]: cols.append(z(8))
    if cfg["keys"]: cols.append(key_feat(m, cfg, "mid" if neutral else case))
    return np.column_stack(cols)
def lr_fit(X, y, wcls=None, lam=1.0, it=30):
    Xa = np.column_stack([X, np.ones(len(X))]); w = np.zeros(Xa.shape[1]); sw = np.where(y == 1, .5 / max(y.sum(), 1), .5 / max((1 - y).sum(), 1)) * len(y)
    for _ in range(it):
        p = 1 / (1 + np.exp(-np.clip(Xa @ w, -30, 30))); g = Xa.T @ (sw * (p - y)) + lam * np.r_[w[:-1], 0]; H = (Xa * (sw * p * (1 - p))[:, None]).T @ Xa + lam * np.eye(len(w)) * 1.0
        step = np.linalg.solve(H, g); w -= step
        if np.abs(step).max() < 1e-6: break
    return w
_FIT = {}
def fitted(cfg, leave_fam=None, drop=None):
    k = (cfg["brains"], cfg["trans"], cfg["rate"], cfg["asm"], cfg["keys"], leave_fam, drop)
    if k not in _FIT:
        c2 = dict(cfg)
        if drop: c2["brains"] = tuple(b for b in cfg["brains"] if b != drop)
        X = design(R["fit"], M["fit"], c2, "mid", True); y = M["fit"].y; keep = np.ones(len(y), bool) if leave_fam is None else (M["fit"].fam != leave_fam)
        _FIT[k] = (c2, lr_fit(X[keep], y[keep]))
    return _FIT[k]
def score(sk, cfg, case, fit=None, mod=None):
    c2, w = fit or fitted(cfg); Rm = R[sk]; m = M[sk]
    if mod: Rm = mod(Rm.copy())
    X = design(Rm, m, c2, case); s = np.column_stack([X, np.ones(len(X))]) @ w
    if cfg["cascade"]:                                                         # cheap stage first: items clearly benign never reach the deep brains
        cc = dict(c2, brains=tuple(b for b in c2["brains"] if b in CHEAP), trans=0, asm=0); c3, w3 = fitted(cc); s1 = np.column_stack([design(Rm, m, c3, case), np.ones(m.n)]) @ w3
        s1c = np.column_stack([design(R["cal"], M["cal"], c3, case), np.ones(M["cal"].n)]) @ w3; thr1 = np.quantile(s1c, .55); keep = s1 >= thr1
        return np.where(keep, s, -50.0), keep.mean()
    return s, 1.0
def base_cost(cfg, share_in):
    cheap = sum(COST[b] for b in cfg["brains"] if b in CHEAP) + COST["rate"] * cfg["rate"] + .1 * cfg["keys"]
    deep = sum(COST[b] for b in cfg["brains"] if b not in CHEAP) + COST["trans"] * cfg["trans"] + COST["asm"] * cfg["asm"]
    if "obs" in cfg["brains"] and any(b in SOBS for b in cfg["brains"]): deep -= .5 * COST["obs"]            # sub observers take load off the main observer ()
    return cheap + deep * (share_in if cfg["cascade"] else 1.0)
def vet_unit(cfg):
    Wn = (cfg["entry"] + cfg["core"]) if cfg["worlds_on"] else 0
    return Wn * (20 + .1 * cfg["look"]) + cfg["maze"] * 2, Wn
def decide(m, s, share_in, th, cfg, case, cap):
    """returns blocked (gate), late (honeytoken) bool arrays, mean units per item, vetted share"""
    P = D.CASES[case]; T_lo, T_mid, T_hi = th; hard = s >= T_hi; grey = (s >= T_lo) & ~hard; U = m.U; y = m.y
    unit, Wn = vet_unit(cfg); upd = m.upd & bool(cfg["update"]) & (unit > 0)
    elig = (grey | ((U[:, 22] < cfg["vetall"]) & (s > -40)) | upd) & (unit > 0)
    base = base_cost(cfg, share_in); eff = cap * (1.0 if cfg["sep"] else (1 - .5 * P["load"])) * (1 + (.8 * (1 - P["load"]) if cfg["idle"] else 0))
    dem = elig.mean() * unit; phi = 1.0 if dem <= 1e-9 else float(np.clip((eff - base) / dem, 0, 1))
    pdown = P["f_fail"] ** (1 + cfg["backups"]) * (1.0 if cfg["sep"] else 1.8)
    vetted = elig & (U[:, 20] < phi) & (U[:, 21] >= pdown)
    rec = min(.97, P["aware"] * (1 - .4 * cfg["falsify"]) * (1 + .3 * (1 - cfg["rng"])) * (1 - .25 * cfg["feint"])); rho = .5 * rec; a_ind = (rec - rho) / (1 - rho)
    persist = U[:, 0] < rho; look = np.where(upd, max(cfg["look"], 120), cfg["look"]); wpos = np.zeros(m.n, bool)
    for w in range(Wn): wpos |= (~(persist | (U[:, 1 + w] < a_ind))) & (m.tact <= look)
    wpos = np.where(y == 1, wpos, m.weird & (Wn > 0))
    mpos = np.zeros(m.n, bool)
    if cfg["maze"] >= 3:
        eng = U[:, 9] >= min(.97, P["maze_aware"] * (1 - .4 * cfg["falsify"])); pr = np.where((y == 0) & m.weird, .3, np.where(y == 1, .9, .04)); pc = (U[:, 10:10 + cfg["maze"]] < pr[:, None]).sum(1)
        mpos = np.where(y == 1, eng & (pc >= 3), pc >= 3)
    blocked = hard | (vetted & (wpos | mpos)) | (grey & ~vetted & (s >= T_mid))
    late = np.zeros(m.n, bool)
    if cfg["feint"]:
        touch = np.where(y == 1, U[:, 19] < .5 * (1 - .5 * P["aware"]) * (1 + .2 * (1 - cfg["rng"])), U[:, 19] < .002); late = touch & ~blocked
    return blocked, late, base + vetted.mean() * unit, vetted.mean()
LMAX = float(os.environ.get('SYL_LMAX', '1e9'))
def latency(cfg, vs):
    unit, Wn = vet_unit(cfg); return 1 + vs * ((cfg['look'] if Wn else 0) + cfg['maze'])
GRID = list(itertools.product([.002, .005, .008, .012, .016, .020], [0, .02, .05, .10, .20, .35]))
def choose_thr(cfg, case, cap, fpr_cap=.020, fit=None):
    sc, si = score("cal", cfg, case, fit); mc = M["cal"]
    if base_cost(cfg, si) > cap + 1e-9: return (-1.0, (0, 0, 0), (0, 0), 0.0, base_cost(cfg, si))               # infeasible: the always-on brains alone exceed the compute budget
    st, si2 = score("tune_" + case, cfg, case, fit); mt = M["tune_" + case]; best = None
    for h, g in GRID:
        th = (np.quantile(sc, 1 - (h + g)), np.quantile(sc, 1 - (h + g / 2)), np.quantile(sc, 1 - h))
        bc, lc, _, _ = decide(mc, sc, si, th, cfg, case, cap); fpr = (bc | lc).mean()
        if fpr > fpr_cap: continue
        bt, lt, u, vs = decide(mt, st, si2, th, cfg, case, cap)
        if latency(cfg, vs) > LMAX: continue
        ok = (bt | lt)[mt.y == 1].mean()
        if best is None or ok > best[0] + 1e-9: best = (ok, th, (h, g), fpr, u)
    if best is None:
        h, g = GRID[0][0], 0; th = tuple(np.quantile(sc, 1 - h) for _ in range(3)); bc, lc, _, _ = decide(mc, sc, si, th, cfg, case, cap); best = (0.0, th, (h, 0), (bc | lc).mean(), 0)
    return best
def evaluate(cfg, case, cap, sk_prefix="test_", fit=None, mod=None, th=None, fpr_cap=.020):
    if th is None:
        ch = choose_thr(cfg, case, cap, fpr_cap, fit)
        if ch[0] < 0: return dict(catch=-1.0, gate_catch=-1.0, late_catch=0.0, fpr=0.0, per_family={}, units=float(ch[4]), vetted=0.0, share_deep=1.0, th=[0, 0, 0], infeasible=True)
        th = ch[1]
    sk = sk_prefix + case; s, si = score(sk, cfg, case, fit, mod); m = M[sk]; b, l, u, vs = decide(m, s, si, th, cfg, case, cap); atk = m.y == 1; tot = b | l
    fams = {f: float(tot[(m.fam == f)].mean()) for f in sorted(set(m.fam[atk]))}
    return dict(catch=float(tot[atk].mean()), gate_catch=float(b[atk].mean()), late_catch=float(l[atk].mean()), fpr=float(tot[~atk].mean()), per_family=fams, units=float(u), vetted=float(vs), share_deep=float(si), th=[float(x) for x in th])
