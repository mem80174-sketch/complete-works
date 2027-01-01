#!/usr/bin/env python3
"""Build + cache all streams (fit, cal, tune/test per case, ext + legacy, adaptive attackers are built later). Run once."""
import sys, os, pickle, random, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import syl_data as D
NU = 28
def to_stream(benign, groups, seed, mim_case=None):
    """records in shuffled units (fragments of a group stay adjacent). attacker srcs 1000+; benign srcs 0..199"""
    rr = random.Random(seed); units = []
    for l in benign: units.append([dict(txt=l, label=0, fam="benign", src=rr.randrange(200), tact=-1, upd=(rr.random() < .03), weird=(rr.random() < .005))])
    for g in groups: units.append([dict(txt=t, label=1, fam=f, src=1000 + s, tact=ta, upd=u, weird=False) for f, t, s, ta, u in g])
    rr.shuffle(units); recs = [x for u in units for x in u]
    g = np.random.default_rng(seed); n = len(recs); U = np.column_stack([(g.permutation(n) + g.random(n)) / n for _ in range(NU)])     # Latin-hypercube: every random attribute is stratified, so a small benign set has the right share of rare events
    ben = [r for r in recs if r["label"] == 0]; nw = round(.005 * len(ben)); wi = set(g.permutation(len(ben))[:nw].tolist())
    for i, r in enumerate(ben): r["weird"] = i in wi
    for r, u in zip(recs, U): r["U"] = u
    return recs
def build():
    S = D.split_data(); B = D.Brains(S); out = dict(S_sizes={k: len(v) for k, v in S.items()}); t0 = time.time()
    rr = random.Random(100)
    out["fit"] = to_stream(S["fit"], D.make_attacks(S["lm"], 1400, rr, .2, True), 101)
    out["cal"] = to_stream(S["cal"], [], 102)
    for ci, (c, P) in enumerate(D.CASES.items()):
        rt = random.Random(200 + ci); rs = random.Random(300 + ci)
        out["tune_" + c] = to_stream(S["cal"], D.make_attacks(S["lm"], 1100, rt, P["mim"], True), 400 + ci)   # tuning attacks: seed family A (benign = cal lines, a separate stream)
        out["test_" + c] = to_stream(S["test"], D.make_attacks(S["lm"], 1400, rs, P["mim"], True), 500 + ci)
        out["testL_" + c] = to_stream(S["test"], D.make_attacks(S["lm"], 1400, random.Random(600 + ci), P["mim"], False), 700 + ci)
    for k in [k for k in out if k in ("fit", "cal") or k.startswith(("tune_", "test_", "testL_"))]:
        init = S["lm"][1500:2000]; out["R_" + k] = D.featurize(out[k], B, init); print("featurized", k, len(out[k]), round(time.time() - t0, 1), flush=True)
    out["S"] = S
    pickle.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "syl_cache.pkl"), "wb")); print("done")
if __name__ == "__main__": build()
