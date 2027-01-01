"""Shared pieces for the  rerun: model, token classes, eviction simulation, features, targets, training."""
import os, sys, math, random, json, time
os.environ.setdefault('HF_HOME', '/workspace/kvbench-hf'); os.environ.setdefault('HF_HUB_OFFLINE', '1')
import numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ctl2
from transformers import AutoTokenizer, AutoModelForCausalLM
from sklearn.ensemble import HistGradientBoostingClassifier, HistGradientBoostingRegressor
torch.set_num_threads(int(os.environ.get('NT', '6')))
MID = 'Qwen/Qwen2.5-0.5B-Instruct'; SINK = 4; W = 32; R = 32; SEED = 0
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.join(HERE, '..', 'data')
tok = AutoTokenizer.from_pretrained(MID)
_model = None
def model():
    global _model
    if _model is None:
        _model = AutoModelForCausalLM.from_pretrained(MID, dtype=torch.float32, attn_implementation='ctl2').eval()
    return _model
def tc_table():
    p = os.path.join(DATA, 'tc_table.npy')
    if os.path.exists(p): return np.load(p)
    V = model().config.vocab_size; out = np.zeros((V, 4), dtype=np.float32)
    for i in range(len(tok)):
        s = tok.decode([i]); st = s.strip()
        out[i] = [('\n' in s), any(c in s for c in '.,;:!?()"\'-'), any(c.isdigit() for c in s), (st[:1].isupper() if st else 0)]
    np.save(p, out); os.chmod(p, 0o600); return out
TC = None
def tcs(ids):
    global TC
    if TC is None: TC = tc_table()
    return TC[np.asarray(ids)]
def attention_full(x):
    """head/layer-averaged full causal attention [T,T] for one sequence (1-D LongTensor)."""
    ctl2.reset(capture=True)
    with torch.no_grad(): model()(x[None])
    F, _ = ctl2.captured(); ctl2.reset()
    return F[0].double().numpy()
def simulate(A, C):
    T = len(A); Acum = np.cumsum(A, 0); cap = C - SINK - W
    heavy = []; evicted_at = np.full(T, -1); active = []
    marks = np.zeros((T, T), dtype=np.float32); last_hi = np.full((T, T), -1, dtype=np.int32)
    mk = np.zeros(T); lh = np.full(T, -1)
    for t in range(T):
        if t > SINK + W:
            j = t - W - 1
            if j >= SINK: heavy.append(j)
            if len(heavy) > cap:
                k = int(np.argmin(Acum[t - 1, heavy])); evicted_at[heavy[k]] = t; heavy.pop(k)
        act = np.zeros(T, dtype=bool); act[:min(SINK, t)] = True; act[max(SINK, t - W):t] = True; act[heavy] = True
        active.append(act)
        if t > 0:
            row = A[t, :t]; kk = min(C, t); top = np.argpartition(-row, kk - 1)[:kk]
            obs = top[act[top]]; mk[obs] += 1; lh[obs] = t
        marks[t] = mk; last_hi[t] = lh
    return np.array(active), evicted_at, Acum, marks, last_hi
class Win:
    def __init__(self, x, C, A=None):
        self.x = x; self.T = len(x); self.A = attention_full(x) if A is None else A; self.C = C
        self.active, self.evicted_at, self.Acum, self.marks, self.last_hi = simulate(self.A, C)
        self.tc = tcs(x.numpy())
        self.N = {}
        for t in range(C, self.T):
            top = np.argpartition(-self.A[t, :t], C - 1)[:C]; self.N[t] = set(top[~self.active[t][top]].tolist())
def evicted(w, t): return np.where(~w.active[t][:t])[0]
def feat_core(t, d, ev, A_s, A_s1, A_max5, A_mean17, Acum_prev, marks_s, last_hi_s, evicted_at, tc):
    s = t - d
    return np.stack([Acum_prev, marks_s, s - last_hi_s, t - ev, s - evicted_at[ev], ev / max(s, 1), tc[ev, 0], tc[ev, 1], tc[ev, 2], tc[ev, 3],
                     A_s, A_s1, A_max5, A_mean17], 1)
def feats(w, t, d, ev):
    s = t - d; A = w.A
    return feat_core(t, d, ev, A[s, ev], A[s - 1, ev], A[max(0, s - 4):s + 1, ev].max(0), A[max(0, s - 16):s + 1, ev].mean(0),
                     w.Acum[s - 1, ev], w.marks[s, ev], w.last_hi[s, ev], w.evicted_at, w.tc)
NMARK = 10   # first 10 columns need no computation on evicted keys ("marks only")
VARIANTS = ['v0_topset', 'A_mass', 'B_share', 'C_topR', 'D_mass_marksonly']
def build_train(wins, d, stride=2, seed=SEED, ntop=64, nrand=100):
    rng = np.random.default_rng(seed); X = []; Wt = []; Y = {k: [] for k in ('v0', 'A', 'B', 'C')}
    for w in wins:
        C = w.C
        for t in range(max(C, 20), w.T, stride):
            ev = evicted(w, t)
            if len(ev) < 2: continue
            m = w.A[t, ev]; order = np.argsort(-m); top = order[:ntop]; rest = order[ntop:]
            if len(rest) > nrand: rest_s = rng.choice(rest, nrand, replace=False); wr = len(rest) / nrand
            else: rest_s = rest; wr = 1.0
            sel = np.concatenate([top, rest_s]); wt = np.concatenate([np.ones(len(top)), np.full(len(rest_s), wr)])
            e = ev[sel]; ms = m[sel]
            X.append(feats(w, t, d, e)); Wt.append(wt)
            Y['v0'].append(np.array([j in w.N[t] for j in e]) if t in w.N else np.zeros(len(e), bool))
            Y['A'].append(ms * 100); Y['B'].append(ms / max(m.sum(), 1e-12) * 100)
            rank = np.empty(len(ev), int); rank[order] = np.arange(len(ev)); Y['C'].append(rank[sel] < R)
    X = np.concatenate(X); Wt = np.concatenate(Wt); Y = {k: np.concatenate(v) for k, v in Y.items()}
    return X, Wt, Y
def fit_variants(X, Wt, Y, seed=SEED, iters=150):
    M = {}
    M['v0_topset'] = ('cls', HistGradientBoostingClassifier(max_iter=iters, random_state=seed).fit(X, Y['v0'], sample_weight=Wt))
    M['A_mass'] = ('reg', HistGradientBoostingRegressor(max_iter=iters, random_state=seed).fit(X, Y['A'], sample_weight=Wt))
    M['B_share'] = ('reg', HistGradientBoostingRegressor(max_iter=iters, random_state=seed).fit(X, Y['B'], sample_weight=Wt))
    M['C_topR'] = ('cls', HistGradientBoostingClassifier(max_iter=iters, random_state=seed).fit(X, Y['C'], sample_weight=Wt))
    M['D_mass_marksonly'] = ('reg', HistGradientBoostingRegressor(max_iter=iters, random_state=seed).fit(X[:, :NMARK], Y['A'], sample_weight=Wt))
    return M
def score(M, name, F):
    kind, m = M[name]
    if name.startswith('D_'): F = F[:, :NMARK]
    return m.predict_proba(F)[:, 1] if kind == 'cls' else m.predict(F)
def topR(ev, sc, r=R): return set(ev[np.argsort(-sc)[:min(r, len(ev))]].tolist())
