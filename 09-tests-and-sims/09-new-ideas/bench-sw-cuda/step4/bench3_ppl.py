""" Test 2 rerun (wikitext-2 perplexity, offline-simulated eviction as in ): learned recall trained on the RIGHT target.
Policies at equal memory (C resident + R=32 recall slots): static, query-aware lag-d (PUBLIC), the learned variants, oracle ceiling."""
import os, sys, json, time, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rcommon as rc
import numpy as np, torch
from datasets import load_dataset
import ctl2
L = 1024
def windows(split, n, seed):
    text = '\n\n'.join(load_dataset('Salesforce/wikitext', 'wikitext-2-raw-v1', split=split)['text'])
    ids = rc.tok(text, return_tensors='pt').input_ids[0]
    if split == 'test':
        step = (len(ids) - L) // n; offs = [i * step for i in range(n)]
    else:
        import random; offs = random.Random(seed).sample(range(0, len(ids) - L), n)
    return [ids[o:o + L] for o in offs]
def keep_mask(active, C, extra=None):
    k = torch.ones(L, L, dtype=torch.bool).tril
    for t in range(C, L):
        row = torch.from_numpy(active[t].copy); row[t] = True
        if extra is not None and extra.get(t): row[list(extra[t])] = True
        k[t] = row & k[t]
    return k
def ppl_pol(xs, masks, C):
    nl = []; ac = []
    for x, k in zip(xs, masks):
        ctl2.reset(keep=None if k is None else k[None])
        with torch.no_grad: lg = rc.model(x[None]).logits[0]
        ctl2.reset
        lp = torch.log_softmax(lg[:-1].float, -1).gather(-1, x[1:, None])[:, 0]
        nl.append(-lp[C:]); ac.append((lg[:-1].argmax(-1) == x[1:])[C:])
    nl = torch.cat(nl); ac = torch.cat(ac)
    return dict(ppl=math.exp(nl.mean.item), next_token_acc=ac.float.mean.item, tokens=int(nl.numel))
def main(Cs=(128, 256), ds=(1, 4), n_train=6, n_test=8):
    t0 = time.time; out = dict(setup=dict(model=rc.MID, L=L, sink=rc.SINK, recent=rc.W, R=rc.R, n_train=n_train, n_test=n_test, seed=rc.SEED, budgets=list(Cs), lookahead=list(ds), variants=rc.VARIANTS))
    trx = windows('train', n_train, rc.SEED); tex = windows('test', n_test, rc.SEED)
    trA = [rc.attention_full(x) for x in trx]; teA = [rc.attention_full(x) for x in tex]
    print('attention done', time.time - t0, flush=True)
    P = os.path.join(rc.DATA, 'RESULTS--PPL.json')
    if os.path.exists(P): out = json.load(open(P)); out['resumed'] = out.get('resumed', 0) + 1
    for C in Cs:
        trw = [rc.Win(x, C, A) for x, A in zip(trx, trA)]; tew = [rc.Win(x, C, A) for x, A in zip(tex, teA)]
        res = out.get(f'C{C}', dict)
        if 'full' not in res:
            res['full'] = ppl_pol(tex, [None] * len(tex), C)
            res['h2o_C'] = ppl_pol(tex, [keep_mask(w.active, C) for w in tew], C)
            res['h2o_C_plus_R_no_recall'] = ppl_pol(tex, [keep_mask(rc.simulate(A, C + rc.R)[0], C) for A in teA], C)
            res['needed_events'] = sum(len(s) for w in tew for s in w.N.values)
            print(C, {k: round(v['ppl'], 3) for k, v in res.items if isinstance(v, dict)}, time.time - t0, flush=True)
        for d in ds:
            if f'd{d}' in res: continue
            X, Wt, Y = rc.build_train(trw, d)
            M = rc.fit_variants(X, Wt, Y)
            info = dict(train_rows=int(len(X)), n_train_windows=len(trw), pos_rate_top_set=float(np.average(Y['v0'], weights=Wt)))
            pols = ['static', 'lag', 'oracle'] + rc.VARIANTS
            sets = [{k: {} for k in pols} for _ in tew]
            for wi, w in enumerate(tew):
                for t in range(C, L):
                    ev = rc.evicted(w, t)
                    if len(ev) == 0:
                        for k in pols: sets[wi][k][t] = set
                        continue
                    s = t - d; F = rc.feats(w, t, d, ev)
                    sets[wi]['static'][t] = rc.topR(ev, w.Acum[s - 1, ev]); sets[wi]['lag'][t] = rc.topR(ev, w.A[s, ev])
                    sets[wi]['oracle'][t] = rc.topR(ev, w.A[t, ev])
                    for v in rc.VARIANTS: sets[wi][v][t] = rc.topR(ev, rc.score(M, v, F))
            rd = dict(train=info, hit_rate={}, lost_mass_recovered={})
            for k in pols:
                h = n = 0; g = l = 0.0
                for w, S in zip(tew, sets):
                    for t, N in w.N.items:
                        h += len(N & S[k][t]); n += len(N)
                        lost = w.A[t, :t][~w.active[t][:t]].sum; l += lost
                        if S[k][t]: g += w.A[t, list(S[k][t])].sum
                rd['hit_rate'][k] = h / max(1, n); rd['lost_mass_recovered'][k] = g / max(1e-12, l)
                rd['ppl_' + k] = ppl_pol(tex, [keep_mask(w.active, C, S[k]) for w, S in zip(tew, sets)], C)
            res[f'd{d}'] = rd
            print(C, d, {k: round(v, 3) for k, v in rd['hit_rate'].items}, {k[4:]: round(v['ppl'], 3) for k, v in rd.items if k.startswith('ppl_')}, time.time - t0, flush=True)
            out[f'C{C}'] = res; out['secs'] = time.time - t0
            json.dump(out, open(P, 'w'), indent=1, default=float); os.chmod(P, 0o600)
if __name__ == '__main__':
    main
