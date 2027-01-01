"""Q57 BENCH, wikitext-2 perplexity, same windows/budgets/lookaheads as . Partial-saves after every (C,d)."""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q57common as q
rc = q.rc
sys.path.insert(0, q.B3)
import bench3_ppl as b3
import numpy as np
def main(Cs=(128, 256), ds=(1, 4)):
    t0 = time.time(); P = os.path.join(q.OUT, 'Q57-PPL.json')
    out = json.load(open(P)) if os.path.exists(P) else dict(setup=dict(model=rc.MID, R=rc.R, ms=list(q.MS), label='BENCH', note='same windows as '))
    trx = b3.windows('train', 6, rc.SEED); tex = b3.windows('test', 8, rc.SEED)
    trA = [rc.attention_full(x) for x in trx]; teA = [rc.attention_full(x) for x in tex]
    print('attention done', time.time() - t0, flush=True)
    for C in Cs:
        trw = [rc.Win(x, C, A) for x, A in zip(trx, trA)]; tew = [rc.Win(x, C, A) for x, A in zip(tex, teA)]
        res = out.get(f'C{C}', {})
        for d in ds:
            if f'd{d}' in res: continue
            X, Wt, Y = rc.build_train(trw, d)
            M = {'A_mass': ('reg', rc.HistGradientBoostingRegressor(max_iter=150, random_state=rc.SEED).fit(X, Y['A'], sample_weight=Wt)),
                 'C_topR': ('cls', rc.HistGradientBoostingClassifier(max_iter=150, random_state=rc.SEED).fit(X, Y['C'], sample_weight=Wt))}
            Xg, Wg, Yg, Ygc = q.build_train_gap(trw, d); G = q.fit_gap(Xg, Wg, Yg, Ygc)
            print(C, d, 'trained', len(X), len(Xg), time.time() - t0, flush=True)
            pols = ['lag', 'A_mass', 'RRF_lag_A'] + [f'HYB_A_m{m}' for m in q.MS] + [f'HYB_C_m{m}' for m in q.MS] + [f'GAP_mass_m{m}' for m in q.MS] + [f'GAP_top16_m{m}' for m in q.MS]
            sets = [{k: {} for k in pols} for _ in tew]
            for wi, w in enumerate(tew):
                for t in range(C, b3.L):
                    ev = rc.evicted(w, t)
                    if len(ev) == 0:
                        for k in pols: sets[wi][k][t] = set()
                        continue
                    s = t - d; F = rc.feats(w, t, d, ev); lag = w.A[s, ev]
                    sa = rc.score(M, 'A_mass', F); sc = rc.score(M, 'C_topR', F); g1 = q.gscore(G, 'GAP_mass', F); g2 = q.gscore(G, 'GAP_top16', F)
                    S = sets[wi]; S['lag'][t] = rc.topR(ev, lag); S['A_mass'][t] = rc.topR(ev, sa); S['RRF_lag_A'][t] = q.rrf(ev, lag, sa)
                    for m in q.MS:
                        S[f'HYB_A_m{m}'][t] = q.hybrid(ev, lag, sa, m); S[f'HYB_C_m{m}'][t] = q.hybrid(ev, lag, sc, m)
                        S[f'GAP_mass_m{m}'][t] = q.hybrid(ev, lag, g1, m); S[f'GAP_top16_m{m}'][t] = q.hybrid(ev, lag, g2, m)
            rd = dict(train_rows=int(len(X)), gap_train_rows=int(len(Xg)), hit_rate={}, lost_mass_recovered={})
            for k in pols:
                h = n = 0; g = l = 0.0
                for w, S in zip(tew, sets):
                    for t, N in w.N.items():
                        h += len(N & S[k][t]); n += len(N)
                        l += w.A[t, :t][~w.active[t][:t]].sum()
                        if S[k][t]: g += w.A[t, list(S[k][t])].sum()
                rd['hit_rate'][k] = h / max(1, n); rd['lost_mass_recovered'][k] = g / max(1e-12, l)
                rd['ppl_' + k] = b3.ppl_pol(tex, [b3.keep_mask(w.active, C, S[k]) for w, S in zip(tew, sets)], C)
                print(' ', C, d, k, round(rd['ppl_' + k]['ppl'], 3), round(rd['lost_mass_recovered'][k], 4), int(time.time() - t0), flush=True)
            res[f'd{d}'] = rd; out[f'C{C}'] = res; out['secs'] = time.time() - t0
            json.dump(out, open(P, 'w'), indent=1, default=float); os.chmod(P, 0o600)
if __name__ == '__main__':
    main()
