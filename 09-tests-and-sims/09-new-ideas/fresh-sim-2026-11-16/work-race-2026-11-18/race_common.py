"""Shared search code for the head-to-head race (). Lane A = coordinate descent in coupled groups, worst-case first, stop when a pass gains < 0.1% (the finished software method).
Lane B = Gaussian-process Bayesian optimisation (expected improvement, kriging-believer batches), stop when two blocks in a row gain < 0.1% (standard method).
Both count every distinct model evaluation ('steps') and the wall-clock seconds."""
import math, random, time, json, os
import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.stats import norm
EPS = 0.001      # 0.1%
class Evaluator:
    """Wraps a batch model function; caches by point; counts distinct evaluations; records the best-so-far trace."""
    def __init__(self, batch_fn, cache=None):
        self.fn = batch_fn; self.cache = {} if cache is None else cache; self.steps = 0; self.trace = []; self.best = -1.0; self.t0 = time.time
    def __call__(self, pts):
        new = [p for p in dict.fromkeys(pts) if p not in self.cache]
        if new:
            for p, v in zip(new, self.fn(new)):
                self.cache[p] = v; self.steps += 1
                if v > self.best: self.best = v
                self.trace.append((self.steps, round(time.time - self.t0, 2), self.best))
        return [self.cache[p] for p in pts]
def coord_descent(space, ev, start, pairs=, max_pass=8, eps=EPS):
    """space: list of (name, values); points are tuples in that order. Each pass: every knob (all values, others fixed), then pair moves; a move is kept only if it gains >= eps."""
    names = [n for n, _ in space]; vals = dict(space); cur = tuple(start); curJ = ev([cur])[0]; log = []
    for ps in range(1, max_pass + 1):
        gmax = 0.0; ch = {}
        for i, n in enumerate(names):
            cands = [cur[:i] + (v,) + cur[i + 1:] for v in vals[n] if v != cur[i]]
            if not cands: continue
            js = ev(cands); k = max(range(len(cands)), key=lambda j: js[j])
            if curJ > 0: g = js[k] / curJ - 1
            else: g = 1.0 if js[k] > 0 else 0.0
            if g >= eps: ch[n] = (cur[i], cands[k][i]); cur, curJ = cands[k], js[k]; gmax = max(gmax, g)
        for a, b in pairs:
            ia, ib = names.index(a), names.index(b); cands = []
            for va in vals[a]:
                for vb in vals[b]:
                    if (va, vb) == (cur[ia], cur[ib]): continue
                    p = list(cur); p[ia] = va; p[ib] = vb; cands.append(tuple(p))
            if not cands: continue
            js = ev(cands); k = max(range(len(cands)), key=lambda j: js[j]); g = (js[k] / curJ - 1) if curJ > 0 else (1.0 if js[k] > 0 else 0.0)
            if g >= eps: ch[a + "+" + b] = ((cur[ia], cur[ib]), (cands[k][ia], cands[k][ib])); cur, curJ = cands[k], js[k]; gmax = max(gmax, g)
        log.append(dict(pass_no=ps, max_gain_pct=round(100 * gmax, 4), changes={k: [str(x) for x in v] for k, v in ch.items}))
        if gmax < eps: break
    return cur, curJ, log
def _enc(space, kinds):
    def enc(p):
        f = []
        for (n, vs), v in zip(space, p):
            i = vs.index(v)
            if kinds.get(n, "ord") == "ord": f.append(i / (len(vs) - 1) if len(vs) > 1 else 0.0)
            else: f.extend([0.7 if j == i else 0.0 for j in range(len(vs))])
        return f
    return enc
def _rbf(A, B, ls):
    d = ((A[:, None, :] - B[None, :, :]) ** 2).sum(-1); return np.exp(-0.5 * d / ls ** 2)
def _fit(X, y):
    best = None
    for ls in (0.4, 0.8, 1.6, 3.2):
        K = _rbf(X, X, ls) + 1e-4 * np.eye(len(X))
        try: c = cho_factor(K)
        except Exception: continue
        a = cho_solve(c, y); lml = -0.5 * y @ a - np.log(np.diag(c[0])).sum
        if best is None or lml > best[0]: best = (lml, ls, c, a)
    return best
def bayes_opt(space, ev, kinds, init, rng, batch=4, block=16, eps=EPS, patience=2, max_evals=160, n_rand=12, ncand=3000):
    """init: list of points evaluated first (incumbent + random). Returns best point, J, log."""
    enc = _enc(space, kinds); allvals = [vs for _, vs in space]
    rand_pt = lambda: tuple(rng.choice(vs) for vs in allvals)
    pts = list(init)
    while len(pts) < len(init) + n_rand: pts.append(rand_pt)
    ev(pts); log = []; stall = 0
    def top:
        c = ev.cache; p = max(c, key=lambda q: c[q]); return p, c[p]
    prev = top[1]
    while ev.steps < max_evals:
        for _ in range(block // batch):
            obs = list(ev.cache.items); X = np.array([enc(p) for p, _ in obs]); y = np.array([v for _, v in obs]); ym, ys = y.mean, y.std or 1.0; yn = (y - ym) / ys
            bp, _ = top; cands = set
            for _ in range(ncand): cands.add(rand_pt)
            for _ in range(800):                                  # local moves around the incumbent
                q = list(bp)
                for _ in range(rng.choice((1, 2))):
                    i = rng.randrange(len(space)); q[i] = rng.choice(allvals[i])
                cands.add(tuple(q))
            cands = [c for c in cands if c not in ev.cache]
            if not cands: break
            chosen = []; Xc = np.array([enc(c) for c in cands]); Xb, yb = X.copy, yn.copy
            for _b in range(batch):
                if len(cands) == 0: break
                fit = _fit(Xb, yb)
                if fit is None: break
                _, ls, c, a = fit; Ks = _rbf(Xc, Xb, ls); mu = Ks @ a; v = np.maximum(1.0 - np.einsum("ij,ji->i", Ks, cho_solve(c, Ks.T)), 1e-12); sd = np.sqrt(v)
                zbest = yb.max; z = (mu - zbest) / sd; ei = (mu - zbest) * norm.cdf(z) + sd * norm.pdf(z); i = int(np.argmax(ei)); chosen.append(cands[i])
                Xb = np.vstack([Xb, Xc[i]]); yb = np.append(yb, mu[i]); Xc = np.delete(Xc, i, 0); cands.pop(i)
            if not chosen: break
            ev(chosen)
        now = top[1]; g = (now / prev - 1) if prev > 0 else (1.0 if now > 0 else 0.0)
        log.append(dict(steps=ev.steps, best=now, block_gain_pct=round(100 * g, 4)))
        stall = stall + 1 if g < eps else 0; prev = now
        if stall >= patience: break
    p, v = top; return p, v, log
