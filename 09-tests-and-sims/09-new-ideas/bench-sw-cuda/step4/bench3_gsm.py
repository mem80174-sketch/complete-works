""" GSM8K with ONLINE eviction + recall (real decoding). Cache is simulated by masks over a full cache (same compute as full)."""
import os, sys, json, time, re, random, math, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rcommon as rc, ctl2
import numpy as np, torch
from datasets import load_dataset
from transformers import DynamicCache
from kvq import KVQuantizer
SINK, W, R = rc.SINK, rc.W, rc.R
SUF = '\nPlease reason step by step, and put your final answer within \\boxed{}.'
def extract(s):
    m = re.findall(r'\\boxed\{([^}]*)\}', s)
    t = m[-1] if m else (re.findall(r'-?[\d,]*\.?\d+', s) or [''])[-1]
    t = t.replace(',', '').replace('$', '').strip()
    try: return float(re.findall(r'-?\d*\.?\d+', t)[0])
    except Exception: return None
class Seq:
    pass
def init_seq(Af, Mf, ids_local, C, cap, N):
    s = Seq(); P = Af.shape[0]; s.t = P
    s.AcumM = np.zeros(N); s.AcumM[:P] = Mf.sum(0)
    s.AcumF = np.zeros(N); s.AcumF[:P] = Af.sum(0); s.AcumF_prev = np.zeros(N); s.AcumF_prev[:P] = s.AcumF[:P] - Af[P - 1]
    s.rows = [Af[r, :r + 1].copy() for r in range(max(0, P - 17), P)]
    s.marks = np.zeros(N); s.last_hi = np.full(N, -1)
    for r in range(1, P):
        row = Af[r, :r]; kk = min(C, r); top = np.argpartition(-row, kk - 1)[:kk]; s.marks[top] += 1; s.last_hi[top] = r
    s.tc = np.zeros((N, 4), dtype=np.float32); s.tc[:P] = rc.tcs(ids_local)
    s.act = np.zeros(N, bool); s.act[:P] = True; s.evicted_at = np.full(N, -1)
    cand = list(range(SINK, max(SINK, P - W)))
    if len(cand) > cap:
        order = sorted(cand, key=lambda j: -s.AcumM[j]); keep = order[:cap]
        for j in order[cap:]: s.act[j] = False; s.evicted_at[j] = P
        s.heavy = sorted(keep)
    else: s.heavy = cand
    s.cap = cap; s.C = C
    return s
def advance(s, t):
    j = t - W - 1
    if j >= SINK: s.heavy.append(j)
    if len(s.heavy) > s.cap:
        k = int(np.argmin(s.AcumM[s.heavy])); e = s.heavy.pop(k); s.act[e] = False; s.evicted_at[e] = t
def select(s, t, policy, M):
    ev = np.where(~s.act[:t])[0]
    if len(ev) == 0 or policy in ('h2o', 'h2o_plus'): return set()
    if policy == 'static': return rc.topR(ev, s.AcumF_prev[ev])
    if policy == 'lag': return rc.topR(ev, s.rows[-1][ev])
    if policy == 'oracle_unavailable': return set()
    name = policy.split(':')[1]
    F = rc.feat_core(t, 1, ev, s.rows[-1][ev], s.rows[-2][ev], np.max([r[ev] for r in s.rows[-5:]], 0), np.mean([r[ev] for r in s.rows[-17:]], 0),
                     s.AcumF_prev[ev], s.marks[ev], s.last_hi[ev], s.evicted_at, s.tc)
    return rc.topR(ev, rc.score(M, name, F))
def update(s, Frow, Mrow, tokid, recall, stats):
    t = s.t; C = s.C
    if t > C:
        top = np.argpartition(-Frow[:t], C - 1)[:C]; need = top[~s.act[:t][top]]
        stats['need'] += len(need); stats['hit'] += sum(1 for j in need if j in recall)
    kk = min(C, t); top = np.argpartition(-Mrow[:t], kk - 1)[:kk]; obs = top[s.act[:t][top]]; s.marks[obs] += 1; s.last_hi[obs] = t
    s.AcumM[:t + 1] += Mrow; s.AcumF_prev[:t + 1] = s.AcumF[:t + 1]; s.AcumF[:t + 1] += Frow
    s.rows.append(Frow.copy()); s.rows = s.rows[-17:]
    s.tc[t] = rc.tcs([tokid])[0]; s.act[t] = True; s.t += 1
def run(policy, split, idxs, C, M=None, kv=None, bs=8, max_new=320, save_tokens=False, label=''):
    ds = load_dataset('openai/gsm8k', 'main', split=split); rc.tok.padding_side = 'left'; mdl = rc.model()
    budget = C + R if policy == 'h2o_plus' else C; cap = budget - SINK - W
    res = []; gen = 0; stats = dict(need=0, hit=0); toks = []; t0 = time.time(); eos = {rc.tok.eos_token_id, rc.tok.convert_tokens_to_ids('<|im_end|>')}
    for b0 in range(0, len(idxs), bs):
        batch = [ds[i] for i in idxs[b0:b0 + bs]]; B = len(batch)
        prompts = [rc.tok.apply_chat_template([{'role': 'user', 'content': ex['question'] + SUF}], tokenize=False, add_generation_prompt=True) for ex in batch]
        enc = rc.tok(prompts, return_tensors='pt', padding=True); ids, am = enc.input_ids, enc.attention_mask
        T0 = ids.shape[1]; pads = (am == 0).sum(1).tolist(); pos = (am.cumsum(-1) - 1).clamp(min=0)
        cap_on = policy != 'full'; cache = DynamicCache(); quant = KVQuantizer(kv[0], kv[1], 0.0, 0.0) if kv else None
        ctl2.reset(valid=am.bool(), capture=cap_on)
        with torch.no_grad(): out = mdl(ids, attention_mask=am, position_ids=pos, past_key_values=cache, use_cache=True)
        cache = out.past_key_values
        seqs = []
        if cap_on:
            F, Mm = ctl2.captured(); N = T0 + max_new + 2
            for i in range(B):
                p = pads[i]; seqs.append(init_seq(F[i, p:, p:].double().numpy(), Mm[i, p:, p:].double().numpy(), ids[i, p:].numpy(), C, cap, N))
        if quant: quant(cache, am.bool())
        outs = [[] for _ in range(B)]; alive = [True] * B; nt = out.logits[:, -1].argmax(-1)
        for k in range(max_new):
            was = list(alive)
            for i in range(B):
                if alive[i]:
                    outs[i].append(int(nt[i])); gen += 1
                    if int(nt[i]) in eos: alive[i] = False
            if not any(alive): break
            am = torch.cat([am, torch.ones(B, 1, dtype=am.dtype)], 1); valid = am.bool(); pos = pos[:, -1:] + 1; Lk = T0 + k + 1
            keep = None; recs = [set()] * B
            if cap_on:
                keep = torch.zeros(B, 1, Lk, dtype=torch.bool)
                for i in range(B):
                    if not alive[i] and not was[i]: keep[i, 0, Lk - 1] = True; continue
                    s = seqs[i]; t = s.t
                    if k > 0: advance(s, t)
                    rec = select(s, t, policy, M); recs[i] = rec
                    row = s.act[:t].copy()
                    if rec: row[list(rec)] = True
                    keep[i, 0, pads[i]:pads[i] + t] = torch.from_numpy(row); keep[i, 0, Lk - 1] = True
            ctl2.reset(keep=keep, valid=valid, capture=cap_on)
            with torch.no_grad(): out = mdl(nt[:, None], attention_mask=am, position_ids=pos, past_key_values=cache, use_cache=True)
            cache = out.past_key_values
            if cap_on:
                F, Mm = ctl2.captured()
                for i in range(B):
                    if was[i] and (alive[i] or True):
                        update(seqs[i], F[i, 0, pads[i]:].double().numpy(), Mm[i, 0, pads[i]:].double().numpy(), int(nt[i]), recs[i], stats)
            ctl2.reset()
            if quant: quant(cache, valid)
            nt = out.logits[:, -1].argmax(-1)
        for ex, o in zip(batch, outs):
            pred = extract(rc.tok.decode(o, skip_special_tokens=True)); gold = float(ex['answer'].split('####')[-1].replace(',', '').strip())
            res.append(dict(ok=(pred is not None and abs(pred - gold) < 1e-6)))
            if save_tokens: toks.append(o)
        print(f'  {label or policy} {b0 + B}/{len(idxs)} acc {sum(r["ok"] for r in res) / len(res):.3f} {time.time() - t0:.0f}s', flush=True)
    r = dict(acc=sum(x['ok'] for x in res) / len(idxs), n=len(idxs), per_q=[x['ok'] for x in res], gen_tokens=gen, secs=time.time() - t0, C=C, policy=policy,
             hit_rate=(stats['hit'] / stats['need'] if stats['need'] else None), needed_events=stats['need'], kv=kv)
    if save_tokens: r['tokens'] = toks
    return r
def test_idx(n): return random.Random(0).sample(range(1319), n)
def train_idx(n): return random.Random(1).sample(range(7473), n)
