#!/usr/bin/env python3
"""Step-4b Syldrun catch-rate improvement loop: coordinate ascent over every Syldrun knob until plateau; compute frontier. Objective = tune-set catch (worst .5, mid .3, best .2) at calibrated false-alarm <= 2.0%."""
import sys, os, json, time, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import syl_sim as S
WTS = dict(worst=.5, mid=.3, best=.2)
_E = {}
def key(cfg, cap): return (tuple(sorted((k, v) for k, v in cfg.items())), cap)
def J(cfg, cap):
    k = key(cfg, cap)
    if k not in _E:
        tot = 0; cost = 0; per = {}
        for c in S.D.CASES:
            ok, th, hg, fpr, u = S.choose_thr(cfg, c, cap); per[c] = ok; tot += WTS[c] * ok; cost += WTS[c] * u
        _E[k] = (tot - 1e-6 * cost, per, cost)
    return _E[k]
KN = [("b_" + b, [0, 1]) for b in ["ent", "tok", "loc", "word", "obs", "temp"]] + [("trans", [0, 1]), ("rate", [0, 1]), ("asm", [0, 1]), ("keys", [0, 1, 2, 3]), ("cascade", [0, 1]), ("worlds_on", [0, 1]), ("entry", [0, 2, 4]), ("core", [1, 2, 3, 4]), ("look", [0, 5, 20, 60, 120]), ("maze", [0, 3, 6]), ("falsify", [0, 1]), ("feint", [0, 1]), ("rng", [0, 1]), ("vetall", [0.0, .1, .3, 1.0]), ("update", [0, 1]), ("idle", [0, 1]), ("sep", [0, 1]), ("backups", [0, 1, 2, 3])]
def setk(cfg, k, v):
    c = dict(cfg)
    if k.startswith("b_"):
        b = k[2:]; bs = [x for x in c["brains"] if x != b]
        if v: bs.append(b)
        order = ["main", "ent", "tok", "loc", "word", "obs", "temp"]; c["brains"] = tuple(sorted(bs, key=order.index))
    else: c[k] = v
    return c
def getk(cfg, k): return (k[2:] in cfg["brains"]) * 1 if k.startswith("b_") else cfg[k]
def allon():
    c = dict(S.DEF); c.update(trans=1, rate=1, asm=1, keys=3, cascade=0, worlds_on=1, entry=4, core=4, look=120, maze=6, falsify=1, feint=1, rng=1, vetall=.3, update=1, idle=1, sep=1, backups=3); c["brains"] = ("main", "ent", "tok", "loc", "word", "obs", "temp"); return c
def ascend(cfg, cap, log, tag, maxr=10):
    cur = J(cfg, cap); hist = [dict(round=0, J=cur[0], per=cur[1], cfg=cfgstr(cfg))]
    for r in range(1, maxr + 1):
        start = cur[0]
        for k, opts in KN:
            for v in opts:
                if v == getk(cfg, k): continue
                c2 = setk(cfg, k, v); j = J(c2, cap)
                if j[0] > cur[0] + 1e-7: cfg, cur = c2, j
        hist.append(dict(round=r, J=cur[0], per=cur[1], cfg=cfgstr(cfg), gain=cur[0] - start)); log(f"[{tag} cap {cap}] round {r}: J {cur[0]:.4f} per {({k: round(v, 3) for k, v in cur[1].items()})} gain {cur[0] - start:.5f}")
        if cur[0] - start < 1e-3: break
    return cfg, cur, hist
def cfgstr(c): return {k: (list(v) if isinstance(v, tuple) else v) for k, v in c.items()}
def run(caps=(96,), log=print):
    out = {}
    for cap in caps:
        res = []
        for tag, st in (("from-off", dict(S.DEF)), ("from-all-on", allon())):
            cfg, cur, h = ascend(st, cap, log, tag); res.append((cur[0], cfg, cur, h, tag))
        res.sort(key=lambda x: -x[0]); best = res[0]
        out[cap] = dict(cfg=cfgstr(best[1]), J=best[0], tune_catch=best[2][1], start=best[4], hist={r[4]: r[3] for r in res}, J_by_start={r[4]: r[0] for r in res})
        log(f"== cap {cap}: best from {best[4]} J {best[0]:.4f}; other start {res[1][4]} J {res[1][0]:.4f}")
    return out
if __name__ == "__main__":
    t = time.time(); caps = [float(x) for x in sys.argv[1:]] or [96]
    o = run(caps); json.dump({str(k): v for k, v in o.items()}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "syl_search_%s%s.json" % ("_".join(str(int(c)) for c in caps), os.environ.get("SYL_TAG", ""))), "w"), indent=1); print("secs", round(time.time() - t, 1))
