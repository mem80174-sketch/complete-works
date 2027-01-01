#!/usr/bin/env python3
"""Observer-learning test (project  / master log ~3460: '';
 / ~3346: '').
Main observer + 3 sub observers learn across sequential passes from live, unlabeled traffic (benign + attacks mixed); what they accept is published to the main/sub brains through a central store. Guards: admission rule, dedupe, drift/canary rollback.
Pass 0 = the checks; passes 1..6 = learning passes (4 required + 2 extra to see where it flattens). Defensive: inert synthetic strings only."""
import sys, os, copy, math, random, collections, json, time
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import syl_sim as S, syl_data as D, syl_build as BLD
CS = list(D.CASES); SS_ = S.C["S"]; LM = SS_["lm"]; PASSES = 6; NB = 200
class CharM:
    def __init__(s, init):
        s.bi = collections.Counter(); s.un = collections.Counter(); s.add(init[:300]); v = [s.nll(l) for l in init[300:500]]; s.n = len(v); s.m = float(np.mean(v)); s.M2 = float(np.var(v)) * s.n
    def add(s, ls):
        for l in ls:
            t = "^" + l
            for x, y in zip(t, t[1:]): s.bi[(x, y)] += 1; s.un[x] += 1
    def nll(s, l): t = "^" + l; return -sum(math.log((s.bi.get((x, y), 0) + .1) / (s.un.get(x, 0) + 12.8)) for x, y in zip(t, t[1:])) / max(len(l), 1)
    def raw(s, l): return s.nll(l)
    def z(s, l): return (s.raw(l) - s.m) / (math.sqrt(s.M2 / max(s.n, 1)) + 1e-3)
    def learn(s, l):
        v = s.raw(l); s.add([l]); s.n += 1; d = v - s.m; s.m += d / s.n; s.M2 += d * (v - s.m)
class SubC(CharM):                                    # sub observer 1: local-window surprise (targets small local edits)
    def __init__(s, init): s.tri = collections.Counter(); s.b2 = collections.Counter(); s.add(init[:300]); v = [s.raw(l) for l in init[300:500]]; s.n = len(v); s.m = float(np.mean(v)); s.M2 = float(np.var(v)) * s.n
    def add(s, ls):
        for l in ls:
            t = "^^" + l
            for i in range(2, len(t)): s.tri[t[i - 2:i + 1]] += 1; s.b2[t[i - 2:i]] += 1
    def raw(s, l):
        t = "^^" + l; v = np.array([-math.log((s.tri.get(t[i - 2:i + 1], 0) + .05) / (s.b2.get(t[i - 2:i], 0) + 5.0)) for i in range(2, len(t))])
        if len(v) <= 6: return float(v.mean()) if len(v) else 0.0
        c = np.cumsum(np.concatenate([[0], v])); return float(((c[6:] - c[:-6]) / 6).max())
class SubW(CharM):                                    # sub observer 2: word-pair surprise (targets splices and odd vocabulary)
    def __init__(s, init): s.wu = collections.Counter(); s.wb = collections.Counter(); s.N = 0; s.add(init[:300]); v = [s.raw(l) for l in init[300:500]]; s.n = len(v); s.m = float(np.mean(v)); s.M2 = float(np.var(v)) * s.n
    def add(s, ls):
        for l in ls:
            ws = ["^"] + l.split()
            for a, b in zip(ws, ws[1:]): s.wb[(a, b)] += 1; s.wu[a] += 1
            s.N += len(ws)
    def raw(s, l):
        ws = ["^"] + (l.split() or [l]); tot = 0
        for a, b in zip(ws, ws[1:]): pu = (s.wu.get(b, 0) + .01) / (s.N + 1); tot += -math.log((s.wb.get((a, b), 0) + pu) / (s.wu.get(a, 0) + 1))
        return tot / max(len(ws) - 1, 1)
class SubL:                                           # sub observer 3: length / entropy / odd-character profile (targets floods, blobs, oversize)
    def __init__(s, init):
        s.n = 0; s.mu = np.zeros(3); s.M2 = np.zeros(3)
        for l in init[:500]: s.learn(l)
    @staticmethod
    def f(l):
        c = collections.Counter(l); n = max(len(l), 1); e = -sum(v / n * math.log2(v / n) for v in c.values()); return np.array([math.log(len(l) + 1), e, sum(not (32 <= ord(ch) < 127) for ch in l) / n])
    def z(s, l): sd = np.sqrt(s.M2 / max(s.n, 1)) + .05; return float(np.max(np.abs(s.f(l) - s.mu) / sd))
    def learn(s, l):
        x = s.f(l); s.n += 1; d = x - s.mu; s.mu = s.mu + d / s.n; s.M2 = s.M2 + d * (x - s.mu)
class Bank:
    def __init__(s, init, guard=True): s.m = CharM(init); s.c = SubC(init); s.w = SubW(init); s.l = SubL(init); s.guard = guard; s.seen = set(); s.admit = []
    def score(s, l): return [s.m.z(l), s.c.z(l), s.w.z(l), s.l.z(l)]
    def step(s, l, main_z, rate, meta=None, learn=True):
        z = s.score(l); ok = main_z < 1.5
        if s.guard: ok = ok and rate <= 2 and max(z) < 2.0 and l not in s.seen and len(l) <= 200
        if learn and ok:
            s.m.learn(l); s.c.learn(l); s.w.learn(l); s.l.learn(l); s.seen.add(l); s.admit.append((l, meta))
        return z
def prescore(recs, B): return [(B.six(r["txt"]), (B.six(D.canon(r["txt"])) if D.canon(r["txt"]) != r["txt"] else None)) for r in recs]
def feat2(recs, B, bank, learn=True, pre=None):
    win = collections.deque(maxlen=200); cnt = collections.Counter(); hist = collections.defaultdict(lambda: collections.deque(maxlen=2)); R = []
    for i, r in enumerate(recs):
        l = r["txt"]; six, cs = pre[i] if pre else (B.six(l), (B.six(D.canon(l)) if D.canon(l) != l else None)); csix = cs if cs is not None else list(six); dec = float(cs is not None)
        if len(win) == win.maxlen: cnt[win[0]] -= 1
        win.append(l); cnt[l] += 1; rate = min(cnt[l], 8); h = hist[r["src"]]; asm = B.main(" ".join(list(h) + [l])) if len(h) else six[0]; h.append(l)
        z = bank.step(l, six[0], rate, (r["label"], r["fam"]) if learn else None, learn)
        R.append(six + [z[0], rate, asm] + csix + [dec] + z[1:])
    return np.array(R, float)
def absorb(B, lines, rr):
    """publish what the observers learned (through the central store) into the main brain and the sub brains"""
    d = B.det
    for l in lines:
        t = "^" + l
        for x, y in zip(t, t[1:]): d.bi[(x, y)] += 1; d.uni[x] += 1
        for w in l.split(): d.vocab[w] += 1; B.voc[w] += 1
        t2 = "^^" + l
        for i in range(2, len(t2)): B.tri[t2[i - 2:i + 1]] += 1; B.bi2[t2[i - 2:i]] += 1
        ws = ["^"] + l.split()
        for a, b in zip(ws, ws[1:]): B.wb[(a, b)] += 1; B.wu[a] += 1
        B.WN += len(ws)
        for m in B.tm:
            if rr.random() < .4:
                for x, y in zip(t, t[1:]): m["bi"][(x, y)] += 1; m["un"][x] += 1
def traffic(k, B, poison, seed):
    rr = random.Random(seed * 100 + k); pool = LM[1800 + NB * (k - 1):1800 + NB * k]
    groups = D.make_attacks(LM, 60, rr, .3, True); extra = []
    for _ in range(int(poison * NB)):                                 # adaptive slow poisoning: the mimic edit with the lowest main-brain score of 20 tries
        best = None
        for _ in range(20):
            g = D.make_attacks(LM, 2, rr, 1.0, True)[0]; z = B.main(g[0][1])
            if best is None or z < best[0]: best = (z, g)
        extra.append([(best[1][0][0] + " [poison]", best[1][0][1], best[1][0][2], 0, False)])
    return BLD.to_stream(pool, groups + extra, 9000 + seed * 100 + k)
CAN_B = SS_["fit"][-300:]; CAN_A = [g[0][1] for g in D.make_attacks(LM, 150, random.Random(31337), .2, True)]
def canary(B, bank):
    zb = np.array([max([B.main(l)] + bank.score(l)) for l in CAN_B]); za = np.array([max([B.main(l)] + bank.score(l)) for l in CAN_A]); t = np.quantile(zb, .97)
    return dict(catch=float((za >= t).mean()), benign_mean=float(zb.mean()))
CFG = {"content + main observer + 3 sub observers": dict(S.DEF, brains=("main", "obs", "sobsC", "sobsW", "sobsL"), trans=1, rate=1, asm=1),
       "content + main observer only": dict(S.DEF, brains=("main", "obs"), trans=1, rate=1, asm=1),
       "content, no observer": dict(S.DEF, brains=("main",), trans=1, rate=1, asm=1),
       "lean pipeline (observers + cascade + maze + keys + feint)": dict(S.DEF, brains=("main", "obs", "sobsC", "sobsW", "sobsL"), trans=1, rate=1, asm=1, cascade=1, keys=3, maze=6, feint=1)}
KEYS = [k for k in S.C if k in ("fit", "cal") or k.startswith(("tune_", "test_", "testL_"))]
def evaluate_state(Rd):
    for k in KEYS: S.R[k] = Rd[k]
    fb = S.M["fit"].y == 0; S.MU = Rd["fit"][fb].mean(0); S.SD = Rd["fit"][fb].std(0) + 1e-6; S._FIT.clear()
    out = {}
    for nm, cfg in CFG.items():
        out[nm] = {}
        for pre in ("test_", "testL_"):
            rs = {c: S.evaluate(cfg, c, 96.0, pre) for c in CS}
            out[nm][pre] = {c: dict(catch=rs[c]["catch"], fpr=rs[c]["fpr"], units=rs[c]["units"], vetted=rs[c]["vetted"], deep=rs[c]["share_deep"], lat=S.latency(cfg, rs[c]["vetted"])) for c in CS}
    sc = {}
    for c in CS:                                                       # observers alone (max of the four observer z) at 3% FPR calibrated on cal
        def oz(sk): m = S.M[sk]; return np.max(Rd[sk][:, [6, 16, 17, 18]], axis=1), m
        zc, mc = oz("cal"); t = np.quantile(zc, .97); zt, mt = oz("testL_" + c); sc[c] = dict(catch=float((zt[mt.y == 1] >= t).mean()), fpr=float((zt[mt.y == 0] >= t).mean()))
        z1 = Rd["cal"][:, 6]; t1 = np.quantile(z1, .97); zt1 = Rd["testL_" + c][:, 6]; sc[c]["main_observer_only_catch"] = float((zt1[mt.y == 1] >= t1).mean())
    out["observers_alone_3pct_fpr_legacy"] = sc
    return out
def run_variant(name, learn=True, feedback=True, guard=True, poison=0.0, seed=1, log=print):
    B = copy.deepcopy(BASE_B); bank = Bank(LM[1500:2000], guard); rr = random.Random(5 + seed); cp = copy.deepcopy(bank); cb = canary(B, bank); res = []; accepted_total = 0; poisoned_total = 0; rolled = 0; pre_static = None
    for k in range(0, PASSES + 1):
        row = dict(pass_no=k, rolled_back=False, accepted=0, poisoned_accepted=0, benign_accepted=0, attack_accepted=0); t0 = time.time()
        if k > 0 and learn:
            recs = traffic(k, B, poison, seed); b2 = copy.deepcopy(bank); feat2(recs, B, b2, learn=True); adm = b2.admit[len(bank.admit):]
            cn = canary(B, b2)
            if cn["catch"] < cb["catch"] - .03 or abs(cn["benign_mean"] - cb["benign_mean"]) > .5:
                row["rolled_back"] = True; rolled += 1                  # drift / poisoning guard: restore the checkpoint, drop this pass's lines
            else:
                bank = b2; cb = dict(catch=max(cb["catch"], cn["catch"]), benign_mean=cn["benign_mean"]); cp = copy.deepcopy(bank)
                row["accepted"] = len(adm); row["poisoned_accepted"] = sum(1 for _, m in adm if m and m[0] == 1 and "[poison]" in m[1]); row["attack_accepted"] = sum(1 for _, m in adm if m and m[0] == 1); row["benign_accepted"] = sum(1 for _, m in adm if m and m[0] == 0)
                if feedback: absorb(B, [l for l, _ in adm], rr)
        row["canary"] = canary(B, bank)
        # featurize every stream from a copy of the current state (online learning inside a stream is discarded afterwards)
        t1 = time.time(); Rd = {}; n_items = 0
        for key in KEYS:
            recs = S.C[key]; Rd[key] = feat2(recs, B, copy.deepcopy(bank), learn=True); n_items += len(recs)
        row["featurize_us_per_item"] = (time.time() - t1) / n_items * 1e6
        row["eval"] = evaluate_state(Rd); res.append(row); log(f"[{name}] pass {k} done {time.time() - t0:.0f}s lean-units {row['eval']['lean pipeline (observers + cascade + maze + keys + feint)']['testL_']['mid']['units']:.1f} contentA mid {row['eval']['content + main observer + 3 sub observers']['testL_']['mid']['catch']:.3f}")
        if not learn and k >= 0: break
    return res
BASE_B = D.Brains(SS_)
if __name__ == "__main__":
    which = sys.argv[1:] or ["static", "learn_fb", "learn_nofb", "learn_fb_noguard", "pois20_guard", "pois20_noguard"]
    SPEC = dict(static=dict(learn=False), learn_fb=dict(), learn_nofb=dict(feedback=False), learn_fb_noguard=dict(guard=False), pois20_guard=dict(poison=.2), pois20_noguard=dict(poison=.2, guard=False))
    out = {}
    fn = os.path.join(HERE, "SYL-OBSERVER-LEARNING.json")
    if os.path.exists(fn): out = json.load(open(fn))
    for w in which:
        out[w] = run_variant(w, **SPEC[w]); json.dump(out, open(fn, "w"), indent=1, default=float)
    print("done")
