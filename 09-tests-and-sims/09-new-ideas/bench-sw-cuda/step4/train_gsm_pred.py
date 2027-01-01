"""Train the Syldrun learned-recall variants for the GSM8K deployment on teacher-forced model generations from the GSM8K TRAIN split
(on-distribution, never the test questions). Reports offline validation on 8 held-out train sequences."""
import sys, os, json, pickle, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rcommon as rc, numpy as np, torch
from datasets import load_dataset
C = int(sys.argv[1]); NHOLD = 8
G = json.load(open(os.path.join(rc.DATA, 'GSM-TRAIN-GENS.json')))
ds = load_dataset('openai/gsm8k', 'main', split='train'); SUF = '\nPlease reason step by step, and put your final answer within \\boxed{}.'
eos = {rc.tok.eos_token_id, rc.tok.convert_tokens_to_ids('<|im_end|>')}
wins = []; t0 = time.time()
for i, o in zip(G['idx'], G['tokens']):
    o = [t for t in o if t not in eos]
    p = rc.tok.apply_chat_template([{'role': 'user', 'content': ds[i]['question'] + SUF}], tokenize=False, add_generation_prompt=True)
    x = torch.tensor(rc.tok(p).input_ids + o)
    if len(x) <= C + 20: continue
    wins.append(rc.Win(x, C))
print('sequences usable', len(wins), 'of', len(G['idx']), 'mean len', np.mean([w.T for w in wins]), time.time() - t0, flush=True)
tr, va = wins[:-NHOLD], wins[-NHOLD:]
X, Wt, Y = rc.build_train(tr, 1, stride=1)
print('train rows', len(X), time.time() - t0, flush=True)
M = rc.fit_variants(X, Wt, Y)
val = {k: [0, 0, 0.0, 0.0] for k in ['static', 'lag', 'oracle'] + rc.VARIANTS}
for w in va:
    for t in range(max(C, 20), w.T):
        ev = rc.evicted(w, t)
        if len(ev) == 0 or t not in w.N: continue
        F = rc.feats(w, t, 1, ev); s = t - 1; lost = w.A[t, ev].sum()
        S = {'static': rc.topR(ev, w.Acum[s - 1, ev]), 'lag': rc.topR(ev, w.A[s, ev]), 'oracle': rc.topR(ev, w.A[t, ev])}
        for v in rc.VARIANTS: S[v] = rc.topR(ev, rc.score(M, v, F))
        for k, st in S.items():
            val[k][0] += len(w.N[t] & st); val[k][1] += len(w.N[t]); val[k][2] += w.A[t, list(st)].sum() if st else 0; val[k][3] += lost
out = dict(C=C, n_seq_train=len(tr), n_seq_val=len(va), train_rows=int(len(X)), val={k: dict(hit_rate=v[0] / max(1, v[1]), lost_mass_recovered=v[2] / max(1e-12, v[3]), needed_events=v[1]) for k, v in val.items()})
json.dump(out, open(os.path.join(rc.DATA, f'GSM-PRED-VAL-C{C}.json'), 'w'), indent=1); os.chmod(os.path.join(rc.DATA, f'GSM-PRED-VAL-C{C}.json'), 0o600)
pickle.dump(M, open(os.path.join(rc.DATA, f'GSM-PRED-C{C}.pkl'), 'wb')); os.chmod(os.path.join(rc.DATA, f'GSM-PRED-C{C}.pkl'), 0o600)
print(json.dumps(out['val'], indent=1), time.time() - t0)
