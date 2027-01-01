import json, os, math, glob
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
def load(n):
    p = os.path.join(D, n); return json.load(open(p)) if os.path.exists(p) else {}
PPL = load('RESULTS--PPL.json'); OLD = load('/workspace/legal/09-new-ideas/bench-sw-cuda-/data/RESULTS-T2-RECALL.json') if False else json.load(open('/workspace/legal/09-new-ideas/bench-sw-cuda-/data/RESULTS-T2-RECALL.json'))
GS = {}
for f in sorted(glob.glob(os.path.join(D, 'GSM-TEST-C192-*.json'))): GS.update(json.load(open(f)))
VAL = load('GSM-PRED-VAL-C192.json')
NAMES = dict(static='PUBLIC static (H2O score)', lag='PUBLIC query-aware (InfiniGen/Quest-like)', oracle='ORACLE ceiling (uses the step\'s own attention; not buildable)',
             v0_topset='the learned, OLD target (top-set entry), retrained', A_mass='the learned, target A: attention mass', B_share='the learned, target B: mass share',
             C_topR='the learned, target C: top-32 membership', D_mass_marksonly='the learned, target A, marks only (no key compute)')
ORDER = ['static', 'lag', 'v0_topset', 'A_mass', 'B_share', 'C_topR', 'D_mass_marksonly', 'oracle']
def sign_p(a, b):
    w = sum(1 for x, y in zip(a, b) if x and not y); l = sum(1 for x, y in zip(a, b) if y and not x); n = w + l; k = min(w, l)
    return w, l, (min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n) if n else 1.0)
def ppl_tables:
    out = []
    for C in (128, 256):
        r = PPL.get(f'C{C}')
        if not r: continue
        old = OLD.get(f'C{C}', {})
        out.append(f"**Budget C = {C} of 1,024 tokens, 32 recall slots (equal memory C+32).** Full cache {r['full']['ppl']:.3f}; eviction only (C) {r['h2o_C']['ppl']:.3f}; eviction with C+32 slots and no recall {r['h2o_C_plus_R_no_recall']['ppl']:.3f}. Reproduction check against : full {old.get('full', {}).get('ppl', float('nan')):.3f}, eviction only {old.get('h2o_C', {}).get('ppl', float('nan')):.3f}.\n")
        rows = ['| Recall policy | Lookahead | Hit rate | Lost attention mass recovered | Perplexity | Next-token acc |', '|---|---|---|---|---|---|']
        for d in (1, 4):
            rd = r.get(f'd{d}')
            if not rd: continue
            for k in ORDER:
                pp = rd['ppl_' + k]
                rows.append(f"| {NAMES[k]} | {d} | {100 * rd['hit_rate'][k]:.1f}% | {100 * rd['lost_mass_recovered'][k]:.1f}% | {pp['ppl']:.3f} | {100 * pp['next_token_acc']:.2f}% |")
        out.append('\n'.join(rows) + '\n')
    return '\n'.join(out) if out else '(not finished)'
def gsm_table:
    if not GS: return '(not finished)'
    names = dict(full='Full cache (no eviction)', h2o='Eviction only, 192 slots', h2o_plus='Eviction only, 224 slots (= equal memory to recall)', static='+ PUBLIC static recall (192+32)',
                 lag='+ PUBLIC query-aware recall (192+32)', **{'learned:' + k: '+ ' + NAMES[k].replace('the learned, ', 'the learned, ') + ' (192+32)' for k in ORDER if k not in ('static', 'lag', 'oracle')},
                 **{'lag+KV3': 'PUBLIC query-aware recall + KV3 (3-bit K and V)', 'learned:A_mass+KV3': 'the learned (target A) recall + KV3'})
    order = ['full', 'h2o', 'h2o_plus', 'static', 'lag', 'learned:v0_topset', 'learned:A_mass', 'learned:B_share', 'learned:C_topR', 'learned:D_mass_marksonly', 'lag+KV3', 'learned:A_mass+KV3']
    rows = ['| Config | Questions | Accuracy | ±95% | Hit rate | vs eviction-only 224 (won / lost, sign test p) | vs PUBLIC query-aware (won / lost, p) |', '|---|---|---|---|---|---|---|']
    for c in order:
        if c not in GS: continue
        r = GS[c]; p = r['acc']; n = r['n']; ci = 1.96 * math.sqrt(max(p * (1 - p), 1e-9) / n)
        a = '—'; b = '—'
        if 'h2o_plus' in GS and c not in ('full', 'h2o_plus'):
            w, l, pv = sign_p(r['per_q'], GS['h2o_plus']['per_q']); a = f'{w} / {l}, p={pv:.2f}'
        if 'lag' in GS and c not in ('full', 'lag', 'h2o', 'h2o_plus', 'static'):
            w, l, pv = sign_p(r['per_q'], GS['lag']['per_q']); b = f'{w} / {l}, p={pv:.2f}'
        hr = '—' if r.get('hit_rate') is None or c in ('full', 'h2o', 'h2o_plus') else f"{100 * r['hit_rate']:.1f}%"
        rows.append(f"| {names.get(c, c)} | {n} | {100 * p:.1f}% ({sum(r['per_q'])}/{n}) | {100 * ci:.1f} | {hr} | {a} | {b} |")
    return '\n'.join(rows)
def val_table:
    if not VAL: return '(n/a)'
    rows = ['| Policy (offline, 8 held-out GSM8K-train sequences) | Hit rate | Lost attention mass recovered |', '|---|---|---|']
    for k in ORDER: rows.append(f"| {NAMES[k]} | {100 * VAL['val'][k]['hit_rate']:.1f}% | {100 * VAL['val'][k]['lost_mass_recovered']:.1f}% |")
    return '\n'.join(rows)
if __name__ == '__main__':
    print(ppl_table if False else ppl_tables); print(gsm_table); print(val_table)
