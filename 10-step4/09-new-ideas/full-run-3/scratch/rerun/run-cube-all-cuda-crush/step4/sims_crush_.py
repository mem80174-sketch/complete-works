""" part 2: CUDA crush before bench vs the BEST PUBLIC setup. Model-only, needs bench.
Reuses (read-only) the  paged grid + calibration. New public anchor: KVTuner (ICML 2025, arXiv 2502.04420):
K8V4 ~ KV8 and K4V2 ~ KV4 (perplexity, 9 models); nearly lossless 3.25-bit on math reasoning (Llama-3.1-8B), 4.0-bit (Qwen2.5-7B).
Best public setup = TriAttention compaction (any interval) + KIVI/KVQuant/KVTuner packing (incl. K8V4, K4V2)
+ ArkVale-style recall of evicted pages over PCIe or NVLink-C2C (GH200, public) + SGLang token pages."""
import json, math, itertools, sys
OLD = '/workspace/legal/09-new-ideas/full-run-/scratch/rerun/run-cuda-w11-/step4/'
G = json.load(open(OLD + 'PAGED-GRID-.json')); W = json.load(open(OLD + 'SIM-W11-.json'))
a = W['calib']['a_ms'] / 1e3; b = W['calib']['b_us_per_slot'] / 1e6; SCALE = W['calib']['scale_to_public']
LAYERS, KVH, HD = 36, 8, 128; BYTES16 = 2 * LAYERS * KVH * HD * 2; POSMETA = 4 * KVH * LAYERS; L = 32768
TRI = dict(mem=10.7, tps=563.5, acc=40.8); CASES = ('worst', 'mid', 'best')
QPEN = {16: (0, 0, 0), 8: (-0.5, -0.2, 0.0), 6: (-1.0, -0.5, -0.1), 4: (-1.4, -1.0, -0.6), 3: (-12.3, -5.9, -2.4)}
CATCH_REC = {'assumed': (0.0, 0.5, 0.8), 'breakeven': (0.83, 0.83, 0.83), 'strong': (0.9, 0.9, 0.9)}
RECALL_EFF = {'public-digest': (0.25, 0.5, 0.9), 'learned (Syldrun+marking, ) ASSUMED': (0.6, 0.8, 0.95)}
LINKS = {'PCIe5x16': 64e9, 'NVLink-C2C': 900e9, 'ideal (the K4/RACKLINK ceiling; no measured figure)': float('inf')}
GROUP = 32
def bits_eff(kb, vb, catch):
    def one(x):
        if x == 16: return 16.0
        return x + 32 / GROUP + (0.01 * 48 if catch else 0)
    return (one(kb) + one(vb)) / 2
def penalty(kb, vb, catch, ci, rec):
    """returns points or None (no public anchor -> conditional only)"""
    if kb == vb and kb in QPEN:
        p = QPEN[kb][ci]
        if kb == 3 and catch: p *= (1 - CATCH_REC[rec][ci])
        return p
    if (kb, vb) == (8, 4): return QPEN[8][ci]          # KVTuner: K8V4 ~ KV8 (perplexity; transfer to reasoning ASSUMED)
    if (kb, vb) == (4, 2): return QPEN[4][ci]          # KVTuner: K4V2 ~ KV4 (same caveat)
    if (kb, vb) == (4, 3): return QPEN[4][ci]          # bounded by K4V2 ~ KV4 (more V bits cannot be worse, ASSUMED monotone)
    if (kb, vb) == (8, 2): return None
    if (kb, vb) in ((3, 2), (2, 2), (3, 1)) : return None  # no public reasoning anchor: conditional on bench
    return None
def acc_from_budget(beff):
    if beff >= 3072: return 40.8
    if beff >= 2048: return 32.9 + (beff - 2048) / 1024 * 7.9
    return None
def ev(cfg):
    key = f"{cfg['mode']}|B{cfg['B']}|k{cfg['k']}|S{cfg['S']}|rho0.5"
    if key not in G: return None
    pg = G[key]; out = {}
    q = bits_eff(cfg['kb'], cfg['vb'], cfg['catch']) / 16
    meta = POSMETA / BYTES16 if cfg['mode'] == 'hole' else 0
    R = cfg.get('R', 0); tq = bits_eff(min(cfg['kb'], 4), min(cfg['vb'], 4), False) / 16 if R else 0
    for ci, c in enumerate(CASES):
        stage = 2 * R / LAYERS
        peak = pg['peak_slots'] * (q + meta) + stage * tq
        if cfg.get('rooms') == 'tailored':
            peak *= min(1.0, (4 + cfg['k'] + math.ceil((cfg['B'] - 4) / cfg['S']) * cfg['S']) / pg['peak_slots'])
        copy = 2 * pg['copies_per_token'] * (0.3 if cfg.get('hw') else 1)
        deq = 0 if q == 1 else 0.02
        t = a + b * (pg['avg_live'] * (q + meta) * (1 + deq) + R * tq * 1.02 + copy * q)
        if R:
            bw = LINKS[cfg['link']]; ov = (0.0, 0.5, 0.9)[ci]
            if bw != float('inf'): t += R * BYTES16 * tq / bw * (1 - ov)
        eta = RECALL_EFF[cfg.get('recall', 'public-digest')][ci]
        beff = cfg['B'] + eta * R
        acc = acc_from_budget(beff); pen = penalty(cfg['kb'], cfg['vb'], cfg['catch'], ci, cfg.get('rec', 'assumed'))
        acc = None if (acc is None or pen is None) else acc + pen
        out[c] = dict(mem=L / peak * SCALE, tps=1 / t, acc=acc)
    return out
PUBLIC_KNOBS = dict(kv=[(16, 16), (8, 8), (8, 4), (4, 4), (4, 2), (3, 3)], catch=[False], mode=['order', 'hole'], k=[128, 64, 32, 16], S=[16],
                    B=[3072, 2048], divert=[(0, None), (1024, 'PCIe5x16'), (2048, 'PCIe5x16'), (4096, 'PCIe5x16'), (1024, 'NVLink-C2C'), (2048, 'NVLink-C2C'), (4096, 'NVLink-C2C')],
                    hw=[False], rooms=['one-size'], recall=['public-digest'], rec=['assumed'])
HIS_KNOBS = dict(PUBLIC_KNOBS, kv=PUBLIC_KNOBS['kv'] + [(4, 3), (3, 2), (2, 2), (8, 2)], catch=[False, True], hw=[False, True], rooms=['one-size', 'tailored'],
                 divert=PUBLIC_KNOBS['divert'] + [(1024, 'ideal (the K4/RACKLINK ceiling; no measured figure)'), (2048, 'ideal (the K4/RACKLINK ceiling; no measured figure)'), (4096, 'ideal (the K4/RACKLINK ceiling; no measured figure)')],
                 recall=['public-digest', 'learned (Syldrun+marking, ) ASSUMED'], rec=['assumed', 'breakeven', 'strong'])
def build(st):
    cfg = dict(kb=st['kv'][0], vb=st['kv'][1], catch=st['catch'], mode=st['mode'], k=st['k'], S=st['S'], B=st['B'], hw=st['hw'], rooms=st['rooms'], recall=st['recall'], rec=st['rec'])
    if st['divert'][0]: cfg.update(R=st['divert'][0], link=st['divert'][1])
    return cfg
MODES = {'A no-loss': (0.2, 0.5), 'B within ~1 pt': (1.0, 2.0), 'C max memory within ~1 pt': (1.0, 2.0)}
def score(st, mode, minspeed=0.0):
    r = ev(build(st))
    if r is None: return -1e9, None
    tm, tw = MODES[mode]
    m, w = r['mid']['acc'], r['worst']['acc']
    if m is None or w is None or m < 40.8 - tm or w < 40.8 - tw or r['mid']['tps'] < minspeed: return -1e6, r
    if mode == 'B within ~1 pt': return r['mid']['tps'] + 1e-3 * r['mid']['mem'], r
    return r['mid']['mem'] + 1e-4 * r['mid']['tps'], r
def best(knobs, mode, minspeed=0.0, filt=None):
    bestv, bests, bestr = -1e18, None, None
    for v in itertools.product(*knobs.values):
        st = dict(zip(knobs, v))
        if filt and not filt(st): continue
        s, r = score(st, mode, minspeed)
        if s > bestv: bestv, bests, bestr = s, st, r
    return dict(state=bests, cfg=build(bests), res=bestr, score=bestv)
def loop_to_max(knobs, mode, minspeed=0.0, filt=None):
    """coordinate descent with one- and two-knob moves until a full round changes nothing"""
    cur = dict(zip(knobs, [v[0] for v in knobs.values])); hist = []
    f = lambda st: (score(st, mode, minspeed)[0] if (not filt or filt(st)) else -1e18)
    for rnd in range(1, 30):
        ch = False
        for d, o in knobs.items:
            bb = max(o, key=lambda x: f({**cur, d: x}))
            if f({**cur, d: bb}) > f(cur) + 1e-9: cur[d] = bb; ch = True
        for d1, d2 in itertools.combinations(knobs, 2):
            bb = max(itertools.product(knobs[d1], knobs[d2]), key=lambda x: f({**cur, d1: x[0], d2: x[1]}))
            if f({**cur, d1: bb[0], d2: bb[1]}) > f(cur) + 1e-9: cur[d1], cur[d2] = bb; ch = True
        hist.append(f(cur))
        if not ch: break
    return dict(state=cur, cfg=build(cur), res=ev(build(cur)), rounds=len(hist), history=hist)
def conditional(cfgs):
    """configs whose accuracy has no public anchor: report memory/speed, accuracy = 'needs bench'"""
    out = {}
    for n, c in cfgs.items:
        r = ev(c); out[n] = {k: dict(mem=v['mem'], tps=v['tps']) for k, v in r.items}
    return out
def main:
    out = {}
    bench_ok = lambda st: st['rec'] == 'assumed' and st['recall'] == 'public-digest' and not st['divert'][1] or (st['rec'] == 'assumed' and st['recall'] == 'public-digest' and 'ideal' not in str(st['divert'][1]))
    for mode in MODES:
        ms = 563.5 if mode != 'C max memory within ~1 pt' else 563.5
        pub = best(PUBLIC_KNOBS, mode, ms)
        his_now = best(HIS_KNOBS, mode, ms, filt=bench_ok)                 # only on-record/public-anchored assumptions
        his_cond = best(HIS_KNOBS, mode, ms)                               # includes bench-conditional assumptions
        lp = loop_to_max(HIS_KNOBS, mode, ms)
        out[mode] = dict(public_best=pub, his_best_anchored=his_now, his_best_conditional=his_cond, loop=lp,
                         loop_equals_exhaustive=abs(score(lp['state'], mode, ms)[0] - his_cond['score']) < 1e-6)
    base = dict(mode='hole', k=16, S=16, B=3072, hw=True, rooms='one-size', recall='public-digest', rec='assumed', catch=False)
    out['conditional_no_anchor'] = conditional({
        'K3V2 + catch-net, B3072 (needs bench accuracy)': dict(base, kb=3, vb=2, catch=True),
        'KV2 + catch-net, B3072 (needs bench accuracy)': dict(base, kb=2, vb=2, catch=True),
        'K8V2 (needs bench accuracy)': dict(base, kb=8, vb=2),
        'K3V2 + catch-net + divert 4096 ideal link, B2048': dict(base, kb=3, vb=2, catch=True, B=2048, R=4096, link='ideal (the K4/RACKLINK ceiling; no measured figure)'),
        'KV2 + catch-net + divert 4096 C2C, B2048': dict(base, kb=2, vb=2, catch=True, B=2048, R=4096, link='NVLink-C2C')})
    # link ceiling: best possible speed gain from any faster link than NVLink-C2C on the divert mode
    c2c = dict(base, kb=4, vb=2, B=2048, R=4096, link='NVLink-C2C'); ideal = dict(c2c, link='ideal (the K4/RACKLINK ceiling; no measured figure)')
    r1, r2 = ev(c2c), ev(ideal)
    out['link_ceiling'] = {c: r2[c]['tps'] / r1[c]['tps'] for c in CASES}
    # recall effectiveness lever
    lr = dict(c2c, R=1024, recall='learned (Syldrun+marking, ) ASSUMED'); r3 = ev(lr)
    out['learned_recall_R1024'] = r3; out['public_recall_R4096'] = r1
    # catch-net 3-bit break-even
    out['catch_breakeven_note'] = '3-bit uniform needs >=83% loss recovery to be within 1 pt (mid). Public K4V2 (3 bits avg) already reaches the KV4 penalty per KVTuner, so 3-bit catch-net only beats the public stack if it also goes below 3 bits average (K3V2, KV2) at <=1 pt.'
    out['tests'] = dict(tri_reproduced=abs(ev(dict(base, mode='order', k=128, hw=False, kb=16, vb=16))['mid']['tps'] - 563.5) < 1.0,
                        loops_fixed_point=all(out[m]['loop_equals_exhaustive'] for m in MODES),
                        his_ge_public=all(out[m]['his_best_conditional']['score'] >= out[m]['public_best']['score'] - 1e-9 for m in MODES),
                        link_ceiling_bounded=all(v < 1.2 for v in out['link_ceiling'].values))
    json.dump(out, open('SIM-CRUSH-.json', 'w'), indent=1, default=str)
    return out
if __name__ == '__main__':
    o = main; print(o['tests'])
    f = lambda r: ' / '.join(f"{r[c]['mem']:.1f}x {r[c]['tps']:.0f} {'' if r[c].get('acc') is None else round(r[c]['acc'],1)}" for c in CASES)
    for m in MODES:
        for k in ('public_best', 'his_best_anchored', 'his_best_conditional'):
            print(m, k, o[m][k]['cfg'], '|', f(o[m][k]['res']))
        print('  loop rounds', o[m]['loop']['rounds'], 'eq', o[m]['loop_equals_exhaustive'])
    for n, r in o['conditional_no_anchor'].items: print('COND', n, ' / '.join(f"{r[c]['mem']:.1f}x {r[c]['tps']:.0f}" for c in CASES))
    print('link ceiling', o['link_ceiling']); print('learned R1024', f(o['learned_recall_R1024'])); print('public R4096', f(o['public_recall_R4096']))
