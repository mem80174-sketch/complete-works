"""Q57: gap model for GSM8K deployment (C=192), trained on GSM8K TRAIN teacher-forced generations ( GSM-TRAIN-GENS.json, same
40 train / 8 held-out split). Offline held-out validation of hybrids picks m (selection on TRAIN hold-out, never test)."""
import sys, os, json, pickle, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import q57common as q
rc = q.rc
import numpy as np, torch
from datasets import load_dataset
C = 192; NHOLD = 8
G = json.load(open(os.path.join(rc.DATA, 'GSM-TRAIN-GENS.json')))
M = pickle.load(open(os.path.join(rc.DATA, f'GSM-PRED-C{C}.pkl'), 'rb'))
ds = load_dataset('openai/gsm8k', 'main', split='train'); SUF = '\nPlease reason step by step, and put your final answer within \\boxed{}.'
eos = {rc.tok.eos_token_id, rc.tok.convert_tokens_to_ids('<|im_end|>')}
wins = []; t0 = time.time()
for i, o in zip(G['idx'], G['tokens']):
    o = [t for t in o if t not in eos]
    p = rc.tok.apply_chat_template([{'role': 'user', 'content': ds[i]['question'] + SUF}], tokenize=False, add_generation_prompt=True)
    x = torch.tensor(rc.tok(p).input_ids + o)
    if len(x) <= C + 20: continue
    wins.append(rc.Win(x, C))
tr, va = wins[:-NHOLD], wins[-NHOLD:]
Xg, Wg, Yg, Ygc = q.build_train_gap(tr, 1, stride=1); GM = q.fit_gap(Xg, Wg, Yg, Ygc)
print('gap rows', len(Xg), time.time() - t0, flush=True)
pols = ['lag', 'A_mass', 'C_topR', 'RRF_lag_A'] + [f'{b}_m{m}' for b in ('HYB_A', 'HYB_C', 'GAP_mass', 'GAP_top16') for m in q.MS]
val = {k: [0, 0, 0.0, 0.0] for k in pols}
for w in va:
    for t in range(max(C, 20), w.T):
        ev = rc.evicted(w, t)
        if len(ev) == 0 or t not in w.N: continue
        F = rc.feats(w, t, 1, ev); lag = w.A[t - 1, ev]; lost = w.A[t, ev].sum()
        sa = rc.score(M, 'A_mass', F); sc = rc.score(M, 'C_topR', F); g1 = q.gscore(GM, 'GAP_mass', F); g2 = q.gscore(GM, 'GAP_top16', F)
        S = {'lag': rc.topR(ev, lag), 'A_mass': rc.topR(ev, sa), 'C_topR': rc.topR(ev, sc), 'RRF_lag_A': q.rrf(ev, lag, sa)}
        for m in q.MS:
            S[f'HYB_A_m{m}'] = q.hybrid(ev, lag, sa, m); S[f'HYB_C_m{m}'] = q.hybrid(ev, lag, sc, m)
            S[f'GAP_mass_m{m}'] = q.hybrid(ev, lag, g1, m); S[f'GAP_top16_m{m}'] = q.hybrid(ev, lag, g2, m)
        for k, st in S.items():
            val[k][0] += len(w.N[t] & st); val[k][1] += len(w.N[t]); val[k][2] += w.A[t, list(st)].sum() if st else 0; val[k][3] += lost
out = dict(C=C, label='BENCH offline (GSM8K TRAIN hold-out, 8 seqs)', gap_train_rows=int(len(Xg)), val={k: dict(hit_rate=v[0] / max(1, v[1]), lost_mass_recovered=v[2] / max(1e-12, v[3])) for k, v in val.items()})
hyb = {k: v for k, v in out['val'].items() if k.startswith('HYB') or k.startswith('RRF')}; gap = {k: v for k, v in out['val'].items() if k.startswith('GAP')}
out['pick_hybrid'] = max(hyb, key=lambda k: hyb[k]['lost_mass_recovered']); out['pick_gap'] = max(gap, key=lambda k: gap[k]['lost_mass_recovered'])
P = os.path.join(q.OUT, 'Q57-GSM-VAL-C192.json'); json.dump(out, open(P, 'w'), indent=1); os.chmod(P, 0o600)
pickle.dump(GM, open(os.path.join(q.OUT, 'Q57-GAP-C192.pkl'), 'wb')); os.chmod(os.path.join(q.OUT, 'Q57-GAP-C192.pkl'), 0o600)
print(json.dumps(out, indent=1), time.time() - t0)
