"""Q57 (/) BENCH helpers: (a) hybrid recall = PUBLIC query-aware (lag) keeps R-m slots, learned recall fills m slots
only from tokens query-aware did NOT pick ("fills only its misses"); (b) gap-targeted model = learned recall trained only on
query-aware's misses (evicted tokens outside the lag top-R set). Equal memory: always C resident + R=32 recall slots.
Reuses the  bench (read-only import)."""
import os, sys
B3 = '/workspace/legal/09-new-ideas/bench-sw-cuda-/step4'
sys.path.insert(0, B3)
import rcommon as rc
import numpy as np
from sklearn.ensemble import HistGradientBoostingRegressor, HistGradientBoostingClassifier
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
MS = (8, 16, 24)
def build_train_gap(wins, d, stride=2, seed=rc.SEED, ntop=64, nrand=100):
    """rows = evicted tokens NOT in lag's top-R at step t (query-aware's misses); target = attention mass at t (x100)."""
    rng = np.random.default_rng(seed + 7); X = []; Wt = []; Y = []; Yc = []
    for w in wins:
        C = w.C
        for t in range(max(C, 20), w.T, stride):
            ev = rc.evicted(w, t)
            if len(ev) < rc.R + 2: continue
            s = t - d
            lagset = set(ev[np.argsort(-w.A[s, ev])[:rc.R]].tolist())
            keep = np.array([j not in lagset for j in ev]); evm = ev[keep]
            m = w.A[t, evm]; order = np.argsort(-m); top = order[:ntop]; rest = order[ntop:]
            if len(rest) > nrand: rest_s = rng.choice(rest, nrand, replace=False); wr = len(rest) / nrand
            else: rest_s = rest; wr = 1.0
            sel = np.concatenate([top, rest_s]); wt = np.concatenate([np.ones(len(top)), np.full(len(rest_s), wr)])
            e = evm[sel]; X.append(rc.feats(w, t, d, e)); Wt.append(wt); Y.append(m[sel] * 100)
            rank = np.empty(len(evm), int); rank[order] = np.arange(len(evm)); Yc.append(rank[sel] < 16)
    return np.concatenate(X), np.concatenate(Wt), np.concatenate(Y), np.concatenate(Yc)
def fit_gap(X, Wt, Y, Yc, seed=rc.SEED, iters=150):
    return {'GAP_mass': ('reg', HistGradientBoostingRegressor(max_iter=iters, random_state=seed).fit(X, Y, sample_weight=Wt)),
            'GAP_top16': ('cls', HistGradientBoostingClassifier(max_iter=iters, random_state=seed).fit(X, Yc, sample_weight=Wt))}
def gscore(G, name, F):
    kind, m = G[name]
    return m.predict_proba(F)[:, 1] if kind == 'cls' else m.predict(F)
def hybrid(ev, lag_sc, fill_sc, m, r=rc.R):
    """lag keeps top (r-m); fill picks top m among the rest (lag's misses)."""
    r = min(r, len(ev)); keep_n = max(0, r - m)
    order = np.argsort(-lag_sc); L = ev[order[:keep_n]]
    rest_idx = order[keep_n:]
    if len(rest_idx) == 0 or r - keep_n == 0: return set(L.tolist())
    f = rest_idx[np.argsort(-fill_sc[rest_idx])[:r - keep_n]]
    return set(L.tolist()) | set(ev[f].tolist())
def rrf(ev, a, b, r=rc.R, k=20):
    ra = np.empty(len(ev)); ra[np.argsort(-a)] = np.arange(len(ev)); rb = np.empty(len(ev)); rb[np.argsort(-b)] = np.arange(len(ev))
    sc = 1 / (k + ra) + 1 / (k + rb)
    return set(ev[np.argsort(-sc)[:min(r, len(ev))]].tolist())
