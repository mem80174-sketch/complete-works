#!/usr/bin/env python3
""" (card 5): trap / bounce / store / release filters that let photons out one at a time, by speed (arrival time), weight (energy window), count (photon number) or other values.
SOURCE SIDE: a correlated pair source (thermal two-mode statistics, the standard heralded-photon arrangement) plus a store (delay loop) that holds the signal until the herald detector has spoken, then releases or bounces it.
DETECTOR SIDE: photon-number counting with m multiplexed detector bins. Exact photon-number statistics (binomial thinning, occupancy), no Monte Carlo.
HONEST LIMIT: a classical filter cannot make a photon out of nothing; it SELECTS among pulses using a second detection, so the result is a probabilistic heralded source (the release rate is a few percent), not an on-demand single-photon emitter; its purity is limited by multi-pair pulses, dark counts, stray light and loss.
Benchmark (published, public): quantum-dot / colour-centre emitters reach g2(0) of about 0.01 to 0.05 on demand. All numbers here are assumptions (A)."""
import sys, os, json, math, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, "/workspace/legal/10-software-code"); sys.path.insert(0, os.path.abspath(HERE + "/../work-race-2026-11-18"))
from swstack import common as CO
from swstack.translator import timing as TM
from race_common import Evaluator, coord_descent, bayes_opt
CASE = {"worst": dict(es=0.5, eh=0.6, dark=1e-3, eL=0.85, stray=2e-3), "mid": dict(es=0.7, eh=0.8, dark=1e-4, eL=0.92, stray=3e-4), "best": dict(es=0.85, eh=0.95, dark=1e-5, eL=0.97, stray=2e-5)}
CN = {"worst": "worst", "mid": "middle", "best": "best"}; NMAX = 10
def binom(n, k, p): return math.comb(n, k) * p ** k * (1 - p) ** (n - k)
def occ(h, k, m):                                           # P(k bins click | h photons into m bins)
    if h == 0: return 1.0 if k == 0 else 0.0
    if k > min(h, m) or k < 1: return 0.0
    # number of ways: Stirling of the second kind S(h,k) * m!/(m-k)! / m^h
    S = [[0] * (h + 2) for _ in range(h + 2)]; S[0][0] = 1
    for i in range(1, h + 1):
        for j in range(1, i + 1): S[i][j] = j * S[i - 1][j] + S[i - 1][j - 1]
    return S[h][k] * math.perm(m, k) / m ** h
def source(case, mu, gate, m, delta, win, latch):
    C = CASE[case]; t = CO.TIMING[CN[case]]; jit = t["jit"]; sg = TM.sigma_total_ps(CN[case], 32); s_t = jit if latch else sg            # the latch removes the skew term
    Tf = min(1.0, delta); eg = math.erf(win * s_t / (s_t * math.sqrt(2))) if win else 1.0 ; bgf = (Tf) * (win / 4.0 if win else 1.0)             # window in units of sigma: efficiency erf(w/sqrt2); background grows with window
    es, eh = C["es"] * Tf * (C["eL"] if gate != "none" else 1.0) * (eg if gate in ("time", "combo") else 1.0), C["eh"] * Tf * (eg if gate in ("time", "combo") else 1.0)
    dark = C["dark"] + C["stray"] * bgf
    P1 = Pm = Rel = 0.0
    for n in range(0, NMAX + 1):
        pn = mu ** n / (1 + mu) ** (n + 1)
        for hp in range(0, n + 1):
            ph = binom(n, hp, eh)
            for dc in (0, 1):                                   # at most one dark count (rare)
                pd = (1 - dark) if dc == 0 else dark; h = hp + dc
                if gate == "none": rel = 1.0
                elif gate in ("threshold", "energy", "time"): rel = 1.0 if h >= 1 else 0.0
                else:                                           # pnr / combo: release only when exactly one bin clicks (count rule), multiplexed over m bins
                    rel = occ(h, 1, m) if h >= 1 else 0.0
                if rel == 0: continue
                for s in range(0, n + 1):
                    ps = binom(n, s, es); w = pn * ph * pd * ps * rel
                    Rel += w
                    if s == 1: P1 += w
                    elif s >= 2: Pm += w
    pur = P1 / (P1 + Pm) if P1 + Pm > 0 else 0.0; g2 = (2 * sum(0 for _ in) )                       # g2 computed below
    # g2(0) = <s(s-1)>/<s>^2 over released pulses
    num = den = 0.0
    for n in range(0, NMAX + 1):
        pn = mu ** n / (1 + mu) ** (n + 1)
        for hp in range(0, n + 1):
            ph = binom(n, hp, eh)
            for dc in (0, 1):
                pd = (1 - dark) if dc == 0 else dark; h = hp + dc
                rel = 1.0 if gate == "none" else ((1.0 if h >= 1 else 0.0) if gate in ("threshold", "energy", "time") else (occ(h, 1, m) if h >= 1 else 0.0))
                if rel == 0: continue
                for s in range(0, n + 1):
                    w = pn * ph * pd * binom(n, s, es) * rel; num += w * s * (s - 1); den += w * s
    Rel_ = max(Rel, 1e-300); mean_s = den / Rel_; g2 = (num / Rel_) / (mean_s ** 2) if mean_s > 0 else float("nan")
    return dict(rate1=P1, purity=pur, g2=g2, release=Rel)
def Jsrc(m): return m["rate1"] / (1 + (m["g2"] / 0.05) ** 2) if m["g2"] == m["g2"] else 0.0       # single photons per pulse, halved when g2(0) = 0.05 (the benchmark emitters' level)
SP = [("gate", ["none", "threshold", "pnr", "energy", "time", "combo"]), ("mu", [0.005, 0.01, 0.02, 0.05, 0.1, 0.2, 0.5]), ("m", [1, 2, 4, 8, 16]), ("delta", [0.2, 0.5, 1.0]), ("win", [0, 1, 2, 4]), ("latch", [0, 1])]
def f_case(case, lane):
    def f(p):
        gate, mu, m, delta, win, latch = p
        if gate in ("none", "threshold", "pnr") and (delta != 1.0 or win != 0): return 0.0           # a plain gate has no energy or time filter
        if gate == "energy" and win != 0: return 0.0
        if gate == "time" and (delta != 1.0 or win == 0): return 0.0
        if gate == "combo" and (win == 0 or delta == 1.0): return 0.0
        if gate in ("none", "threshold", "energy", "time") and m != 1: return 0.0
        if lane == "B" and (gate in ("combo",) or latch): return 0.0                                  # B uses standard parts: no combined gate, no latch
        return Jsrc(source(case, mu, gate, m, delta, win, latch))
    return f
# detector side: count 1 / 2 / 3 incoming photons with m bins of efficiency eta; correct = number of clicks equals photon number
def det(case, m):
    eta = CASE[case]["eh"]; F = 0.0; conf = {}
    for n in (1, 2, 3):
        pc = 0.0
        for h in range(0, n + 1):
            ph = binom(n, h, eta); pc += ph * occ(h, h, m) if h >= 1 else 0.0 if False else ph * (1.0 if h == 0 and False else 0.0)
        # correct only if clicks == n (all photons detected in distinct bins)
        pc = binom(n, n, eta) * occ(n, n, m); F += pc / 3; conf[n] = pc
    two_as_one = binom(2, 2, eta) * occ(2, 1, m) + binom(2, 1, eta)                                 # 2 photons read as 1 click (merged or one lost)
    return dict(F=F, per_n=conf, two_as_one=two_as_one)
def main:
    out = {}
    for case in CASE:
        o = {}
        for lane in "AB":
            f = f_case(case, lane); ev = Evaluator(lambda pts: [f(tuple(p)) for p in pts])
            if lane == "A":
                res = [coord_descent(SP, ev, st, (("gate", "mu"), ("delta", "win"))) for st in (("threshold", 0.05, 1, 1.0, 0, 0), ("pnr", 0.02, 4, 1.0, 0, 0), ("combo", 0.02, 4, 0.5, 2, 1), ("time", 0.05, 1, 1.0, 2, 1))]
                b, bj, _ = max(res, key=lambda r: r[1])
            else:
                b, bj, _ = bayes_opt(SP, ev, {"gate": "cat"}, [("threshold", 0.05, 1, 1.0, 0, 0)], random.Random(11), batch=4, block=16, max_evals=160, n_rand=24, ncand=1500)
            mm = source(case, b[1], *[b[0], b[2], b[3], b[4], b[5]]) if False else source(case, b[1], b[0], b[2], b[3], b[4], b[5])
            o[lane] = dict(best=dict(zip([n for n, _ in SP], b)), J=bj, steps=ev.steps, **mm)
        raw = source(case, 0.05, "none", 1, 1.0, 0, 0); thr = source(case, 0.05, "threshold", 1, 1.0, 0, 0)
        o["raw_source_mu0.05"] = raw; o["threshold_herald_mu0.05"] = thr; o["raw_J"] = Jsrc(raw); o["threshold_J"] = Jsrc(thr)
        o["winner"] = "tie" if abs(o["A"]["J"] - o["B"]["J"]) / max(o["A"]["J"], o["B"]["J"], 1e-30) < 0.005 else ("A" if o["A"]["J"] > o["B"]["J"] else "B")
        dres = {m: det(case, m) for m in (1, 2, 4, 8, 16, 32)}; Jd = lambda m: dres[m]["F"] / (1 + 0.02 * m)
        o["detector"] = dict(by_m=dres, A_best=max(dres, key=Jd), B_best=max(dres, key=Jd))
        out[case] = o; print(case, "A", o["A"]["best"], "g2 %.3f purity %.3f rate1 %.4f" % (o["A"]["g2"], o["A"]["purity"], o["A"]["rate1"]), "| B", o["B"]["best"], "g2 %.3f purity %.3f rate1 %.4f" % (o["B"]["g2"], o["B"]["purity"], o["B"]["rate1"]), o["winner"], "| raw g2 %.2f thr g2 %.3f" % (raw["g2"], thr["g2"]))
    json.dump(out, open(HERE + "/ck/photon.json", "w"), indent=1, default=str)
if __name__ == "__main__": main
