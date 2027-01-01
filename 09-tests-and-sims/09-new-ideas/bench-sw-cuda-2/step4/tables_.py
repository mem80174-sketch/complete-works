"""Build the measured tables for RESULTS- from the real-run JSON files."""
import json, os, math
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
def load(n):
    p = os.path.join(D, n); return json.load(open(p)) if os.path.exists(p) else {}
P, Gm, T2 = load('RESULTS-T1-PPL.json'), {**load('RESULTS-T1-GSM.json'), **load('RESULTS-T1-GSM-B.json')}, load('RESULTS-T2-RECALL.json')
def rec(base, plain, test):
    loss = base - plain
    return None if abs(loss) < 1e-12 else 100 * (test - plain) / (base - plain)   # % of the loss won back
def ci(p, n):
    se = math.sqrt(max(p * (1 - p), 1e-9) / n); return 1.96 * se
def t1_ppl:
    b = P['FP16']['ppl']; rows = ['| Config | Bits/value | Perplexity | Δ vs FP16 | Next-token acc | Caught |', '|---|---|---|---|---|---|']
    for k, v in sorted(P.items, key=lambda kv: (-kv[1]['bits'], kv[1]['ppl'])):
        rows.append(f"| {k} | {v['bits']:.2f} | {v['ppl']:.3f} | {v['ppl'] - b:+.3f} | {100 * v['next_token_acc']:.2f}% | {100 * v['caught_frac']:.2f}% |")
    return '\n'.join(rows)
def recovery_rows:
    out = []
    b = P['FP16']['ppl']
    for plain, tests in (('KV3', ['KV3+catch1%', 'KV3+catch2%']), ('KV2', ['KV2+catch1%', 'KV2+catch2%', 'KV2+catch4%'])):
        for t in tests:
            if t in P and plain in P:
                r = dict(cfg=t, vs=plain, extra_bits=P[t]['bits'] - P[plain]['bits'], ppl_rec=rec(b, P[plain]['ppl'], P[t]['ppl']))
                if Gm and t in Gm and plain in Gm and 'FP16' in Gm:
                    r['acc_rec'] = rec(Gm['FP16']['acc'], Gm[plain]['acc'], Gm[t]['acc']) if Gm[plain]['acc'] < Gm['FP16']['acc'] else 'n/a'
                    a, p_, f = Gm[t]['per_q'], Gm[plain]['per_q'], Gm['FP16']['per_q']
                    r['won_back'] = sum(1 for x, y in zip(a, p_) if x and not y); r['newly_lost'] = sum(1 for x, y in zip(a, p_) if y and not x)
                    n_ = r['won_back'] + r['newly_lost']; k_ = min(r['won_back'], r['newly_lost'])
                    r['sign_p'] = min(1.0, 2 * sum(math.comb(n_, i) for i in range(k_ + 1)) / 2 ** n_) if n_ else 1.0
                out.append(r)
    return out
def t1_rec:
    rows = ['| Catch-net config | vs plain | Extra bits | % of perplexity loss won back | % of GSM8K accuracy loss won back | GSM8K questions won back / newly lost |', '|---|---|---|---|---|---|']
    for r in recovery_rows:
        a = '—' if r.get('acc_rec') is None else (f"n/a ({r['vs']} lost no GSM8K accuracy)" if r['acc_rec'] == 'n/a' else f"{r['acc_rec']:.0f}%")
        w = '—' if 'won_back' not in r else f"{r['won_back']} / {r['newly_lost']} (sign test p={r['sign_p']:.2f})"
        rows.append(f"| {r['cfg']} | {r['vs']} | +{r['extra_bits']:.2f} | {r['ppl_rec']:.0f}% | {a} | {w} |")
    return '\n'.join(rows)
def t1_gsm:
    if not Gm: return '(GSM8K not finished)'
    b = Gm['FP16']['acc']; rows = ['| Config | Bits/value | GSM8K acc (n=64, seed 0) | ±95% | Δ vs FP16 (pts) | Same as FP16 on |', '|---|---|---|---|---|---|']
    for k, v in sorted(Gm.items, key=lambda kv: (-kv[1]['bits'], -kv[1]['acc'])):
        same = sum(1 for x, y in zip(v['per_q'], Gm['FP16']['per_q']) if x == y)
        rows.append(f"| {k} | {v['bits']:.2f} | {100 * v['acc']:.1f}% ({sum(v['per_q'])}/{v['n']}) | {100 * ci(v['acc'], v['n']):.1f} | {100 * (v['acc'] - b):+.1f} | {same}/{v['n']} |")
    return '\n'.join(rows)
def t2:
    out = []
    for C in (128, 256):
        r = T2.get(f'C{C}')
        if not r: continue
        out.append(f"**Budget C = {C} of 1,024 tokens** (evicted tokens: {r['evicted_tokens']}; share of evicted tokens needed again later: {100 * r['evicted_later_needed_frac']:.1f}%; attention mass lost per step: {100 * r['mass_lost_frac']:.1f}%)\n")
        out.append(f"Perplexity: full cache {r['full']['ppl']:.3f}; eviction only {r['h2o_C']['ppl']:.3f}; eviction with {C}+32 slots and no recall {r['h2o_C_plus_R_no_recall']['ppl']:.3f}.\n")
        rows = ['| Recall policy (R=32) | Lookahead | Hit rate | Lost attention mass recovered | Perplexity | Next-token acc |', '|---|---|---|---|---|---|']
        names = dict(static='PUBLIC static (H2O score)', lag='PUBLIC query-aware lag-d (InfiniGen/Quest-like)', his_marks='the learned, marks only ()', his_full='the learned, marks + history')
        for d in (1, 4):
            rd = r.get(f'd{d}')
            if not rd: continue
            for k in ('static', 'lag', 'his_marks', 'his_full'):
                pp = rd['ppl_' + k]
                rows.append(f"| {names[k]} | {d} | {100 * rd['hit_rate'][k]:.1f}% | {100 * rd['lost_mass_recovered'][k]:.1f}% | {pp['ppl']:.3f} | {100 * pp['next_token_acc']:.2f}% |")
        out.append('\n'.join(rows) + '\n')
    return '\n'.join(out) if out else '(Test 2 not finished)'
if __name__ == '__main__':
    print(t1_ppl); print; print(t1_rec); print; print(t1_gsm); print; print(t2)
