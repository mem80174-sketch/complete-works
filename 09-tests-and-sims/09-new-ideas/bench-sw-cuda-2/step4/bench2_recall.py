"""Test 2 (REAL attention, real perplexity): eviction to a budget (H2O-style cumulative attention) + recall of evicted tokens.
Recall hit rate = share of 'needed' evicted tokens (evicted, but inside the step's top-C attention of the full model) that the
recall buffer (R slots, chosen d steps ahead) already holds. Policies: public static (H2O score), public query-aware lag-d
(InfiniGen/Quest-like exact q.k from d steps earlier), the Syldrun learned recall (marking bits + wake-ahead, ):
(a) marks-only (no compute on evicted keys), (b) marks + attention history. Token-level eviction shared across layers/heads."""
import os, sys, json, time, math, random
os.environ.setdefault('HF_HOME', '/workspace/kvbench-hf')
import numpy as np, torch
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import attn_ctl
from transformers import AutoTokenizer, AutoModelForCausalLM
from datasets import load_dataset
from sklearn.ensemble import HistGradientBoostingClassifier
torch.set_num_threads(int(os.environ.get('NT', '6')))
MID = 'Qwen/Qwen2.5-0.5B-Instruct'; L = 1024; SINK = 4; W = 32; SEED = 0
tok = AutoTokenizer.from_pretrained(MID)
model = AutoModelForCausalLM.from_pretrained(MID, dtype=torch.float32, attn_implementation='ctl').eval
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')

def windows(split, n, seed):
    text = '\n\n'.join(load_dataset('Salesforce/wikitext', 'wikitext-2-raw-v1', split=split)['text'])
    ids = tok(text, return_tensors='pt').input_ids[0]
    if split == 'test':
        step = (len(ids) - L) // n; offs = [i * step for i in range(n)]
    else:
        offs = random.Random(seed).sample(range(0, len(ids) - L), n)
    return [ids[o:o + L] for o in offs]

def attention(x):
    attn_ctl.STATE.update(keep=None, capture=True, acc=None, nlayers=0)
    with torch.no_grad: model(x[None])
    A = (attn_ctl.STATE['acc'] / attn_ctl.STATE['nlayers']).double.numpy
    attn_ctl.STATE.update(capture=False, acc=None, nlayers=0)
    return A

def tok_class(ids):
    out = np.zeros((len(ids), 4))
    for i, t in enumerate(ids.tolist):
        s = tok.decode([t])
        out[i] = [('\n' in s), any(c in s for c in '.,;:!?"\'-'), any(c.isdigit for c in s), (s.strip[:1].isupper if s.strip else 0)]
    return out

def simulate(A, C):
    """H2O permanent eviction with cumulative attention. Returns per-step active mask, evicted list, eviction step, marks."""
    Acum = np.cumsum(A, 0)
    heavy_cap = C - SINK - W
    heavy = []; evicted_at = np.full(L, -1); active = []
    marks = np.zeros((L, L), dtype=np.float32)   # marks[t, j]: times j was in top-C (observable) while active, before t
    last_hi = np.full((L, L), -1, dtype=np.int32)
    mk = np.zeros(L); lh = np.full(L, -1)
    for t in range(L):
        if t > SINK + W:
            j = t - W - 1   # token leaving the recent window
            if j >= SINK: heavy.append(j)
            if len(heavy) > heavy_cap:
                sc = Acum[t - 1, heavy]; k = int(np.argmin(sc)); evicted_at[heavy[k]] = t; heavy.pop(k)
        act = np.zeros(L, dtype=bool); act[:min(SINK, t)] = True; act[max(SINK, t - W):t] = True; act[heavy] = True
        active.append(act)
        if t > 0:
            row = A[t, :t]; kk = min(C, t); top = np.argpartition(-row, kk - 1)[:kk]
            obs = top[act[top]]; mk[obs] += 1; lh[obs] = t
        marks[t] = mk; last_hi[t] = lh
    return np.array(active), evicted_at, Acum, marks, last_hi

def needed_sets(A, active, C):
    N = {}
    for t in range(C, L):
        row = A[t, :t]; top = np.argpartition(-row, C - 1)[:C]
        N[t] = set(top[~active[t][top]].tolist)
    return N

def features(t, d, ev, A, Acum, marks, last_hi, evicted_at, tc, full):
    s = t - d
    f = [Acum[s - 1, ev], marks[s, ev], s - last_hi[s, ev], t - ev, s - evicted_at[ev], ev / L, tc[ev, 0], tc[ev, 1], tc[ev, 2], tc[ev, 3]]
    if full:
        f += [A[s, ev], A[s - 1, ev], A[max(0, s - 4):s + 1, ev].max(0), A[max(0, s - 16):s + 1, ev].mean(0)]
    return np.stack(f, 1)

def evicted_list(t, active):
    return np.where(~active[t][:t])[0]

def policy_sets(win, C, R, d, models):
    A, active, evicted_at, Acum, marks, last_hi, tc = win
    sets = {k: {} for k in ['static', 'lag', 'his_marks', 'his_full']}
    for t in range(C, L):
        ev = evicted_list(t, active)
        if len(ev) == 0:
            for k in sets: sets[k][t] = set
            continue
        s = t - d; r = min(R, len(ev))
        sets['static'][t] = set(ev[np.argsort(-Acum[s - 1, ev])[:r]].tolist)
        sets['lag'][t] = set(ev[np.argsort(-A[s, ev])[:r]].tolist)
        for k, full in (('his_marks', False), ('his_full', True)):
            p = models[k].predict_proba(features(t, d, ev, A, Acum, marks, last_hi, evicted_at, tc, full))[:, 1]
            sets[k][t] = set(ev[np.argsort(-p)[:r]].tolist)
    return sets

def train(wins, C, d, full, seed=SEED):
    rng = np.random.default_rng(seed); X = []; Y = []
    for (A, active, evicted_at, Acum, marks, last_hi, tc) in wins:
        N = needed_sets(A, active, C)
        for t in range(C, L, 2):
            ev = evicted_list(t, active)
            if len(ev) == 0: continue
            y = np.array([j in N[t] for j in ev]); pos = np.where(y)[0]; neg = np.where(~y)[0]
            neg = rng.choice(neg, min(len(neg), max(20, 10 * len(pos))), replace=False) if len(neg) else neg
            sel = np.concatenate([pos, neg])
            X.append(features(t, d, ev[sel], A, Acum, marks, last_hi, evicted_at, tc, full)); Y.append(y[sel])
    X = np.concatenate(X); Y = np.concatenate(Y)
    m = HistGradientBoostingClassifier(max_iter=200, learning_rate=0.1, random_state=seed).fit(X, Y)
    return m, len(Y), float(Y.mean)

def ppl_with(x, keep):
    attn_ctl.STATE.update(keep=keep, capture=False)
    with torch.no_grad: lg = model(x[None]).logits[0]
    attn_ctl.STATE['keep'] = None
    lp = torch.log_softmax(lg[:-1].float, -1).gather(-1, x[1:, None])[:, 0]
    acc = (lg[:-1].argmax(-1) == x[1:])
    return -lp, acc

def keep_mask(active, C, extra=None):
    k = torch.ones(L, L, dtype=torch.bool).tril
    for t in range(C, L):
        row = torch.from_numpy(active[t].copy); row[t] = True
        if extra is not None and extra.get(t):
            row[list(extra[t])] = True
        k[t] = row & k[t]
    return k

def main(n_train=6, n_test=8, Cs=(128, 256), R=32, ds=(1, 4)):
    t0 = time.time; out = dict(setup=dict(model=MID, L=L, sink=SINK, recent=W, R=R, n_train=n_train, n_test=n_test, seed=SEED, budgets=list(Cs), lookahead=list(ds)))
    prep = lambda xs: [(x, attention(x)) for x in xs]
    tr = prep(windows('train', n_train, SEED)); te = prep(windows('test', n_test, SEED))
    print('attention done', time.time - t0, flush=True)
    for C in Cs:
        def sim(pairs):
            res = []
            for x, A in pairs:
                active, evicted_at, Acum, marks, last_hi = simulate(A, C); res.append((A, active, evicted_at, Acum, marks, last_hi, tok_class(x)))
            return res
        trw = sim(tr); tew = sim(te); simC = sim([(x, A) for x, A in te]) if False else None
        # baseline needs
        Ns = [needed_sets(w[0], w[1], C) for w in tew]
        n_ev_tokens = 0; rereferenced = 0
        for w, N in zip(tew, Ns):
            ev_all = set(np.where(w[2] >= 0)[0].tolist); needed_any = set.union(*N.values) if N else set
            n_ev_tokens += len(ev_all); rereferenced += len(ev_all & needed_any)
        tot_needed = sum(len(s) for N in Ns for s in N.values)
        resC = dict(evicted_tokens=n_ev_tokens, evicted_later_needed_frac=rereferenced / max(1, n_ev_tokens), needed_events=tot_needed,
                    mass_lost_frac=float(np.mean([sum(w[0][t, :t][~w[1][t][:t]].sum for t in range(C, L)) / (L - C) for w in tew])))
        # perplexity: full, H2O(C), H2O(C+R)
        def ppl_pol(masks):
            nl = []; ac = []
            for (x, _), k in zip(te, masks):
                a, b = ppl_with(x, k); nl.append(a[C:]); ac.append(b[C:])
            nl = torch.cat(nl); ac = torch.cat(ac)
            return dict(ppl=math.exp(nl.mean.item), next_token_acc=ac.float.mean.item, tokens=int(nl.numel))
        resC['full'] = ppl_pol([None] * len(te))
        resC['h2o_C'] = ppl_pol([keep_mask(w[1], C) for w in tew])
        bigger = []
        for x, A in te:
            act2 = simulate(A, C + R)[0]; bigger.append(keep_mask(act2, C))
        resC['h2o_C_plus_R_no_recall'] = ppl_pol(bigger)
        for d in ds:
            models = {}; info = {}
            for k, full in (('his_marks', False), ('his_full', True)):
                m, n, pr = train(trw, C, d, full); models[k] = m; info[k] = dict(train_rows=n, pos_rate=pr)
            hits = {}; mass = {}; sets_all = []
            for w, N in zip(tew, Ns):
                S = policy_sets(w, C, R, d, models); sets_all.append(S)
                A_, act_ = w[0], w[1]
                lost = sum(A_[t, :t][~act_[t][:t]].sum for t in N)
                for k, st in S.items:
                    h, n = hits.get(k, (0, 0))
                    hits[k] = (h + sum(len(N[t] & st[t]) for t in N), n + sum(len(N[t]) for t in N))
                    g, l = mass.get(k, (0.0, 0.0))
                    mass[k] = (g + sum(A_[t, list(st[t])].sum for t in N if st[t]), l + lost)
            rd = dict(train=info, hit_rate={k: h / max(1, n) for k, (h, n) in hits.items},
                      lost_mass_recovered={k: g / max(1e-12, l) for k, (g, l) in mass.items})
            for k in ['static', 'lag', 'his_marks', 'his_full']:
                rd['ppl_' + k] = ppl_pol([keep_mask(w[1], C, S[k]) for w, S in zip(tew, sets_all)])
            resC[f'd{d}'] = rd
            print(C, d, rd['hit_rate'], rd['lost_mass_recovered'], {k: round(v['ppl'], 3) for k, v in rd.items if k.startswith('ppl_')}, time.time - t0, flush=True)
        print(C, {k: resC[k] for k in ('full', 'h2o_C', 'h2o_C_plus_R_no_recall', 'evicted_later_needed_frac', 'mass_lost_frac')}, flush=True)
        out[f'C{C}'] = resC
        p = os.path.join(OUT, 'RESULTS-T2-RECALL.json'); json.dump(out, open(p, 'w'), indent=1, default=float); os.chmod(p, 0o600)
    out['secs'] = time.time - t0
    p = os.path.join(OUT, 'RESULTS-T2-RECALL.json'); json.dump(out, open(p, 'w'), indent=1, default=float); os.chmod(p, 0o600)

if __name__ == '__main__':
    main
