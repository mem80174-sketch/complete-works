"""Exhaustive W11 knob search + two-way (both orders) pair combine, . Model-only; uses sims_w11_.evaluate."""
import json, itertools
import sims_w11_t3758u as S
D = json.load(open('SIM-W11-.json'))
G = D['paged']; a = D['calib']['a_ms'] / 1e3; b = D['calib']['b_us_per_slot'] / 1e6; scale = D['calib']['scale_to_public']
TRI = dict(mem=10.7, tps=563.5, acc=40.8)
def ev(cfg):
    key = f"{cfg['mode']}|B{cfg['B']}|k{cfg['k']}|S{cfg['S']}|rho0.5"
    if key not in G: return None
    out = {}
    for c in S.CASES:
        e = S.evaluate(cfg, G[key], a, b, c)
        out[c] = dict(mem=e['mem_ratio_model'] * scale, tps=e['tps'], acc=e['acc'])
    return out
base = dict(mode='order', B=3072, k=128, S=16, bits=16, catch=False)
# ---- exhaustive ----
rows = []
for bits, catch in [(16, False)] + [(x, y) for x in (8, 6, 4, 3) for y in (False, True)]:
    for mode in ('order', 'hole'):
        for k, Sz in [(128, 16), (64, 16), (32, 16), (16, 16), (128, 8), (128, 32), (32, 8), (32, 32), (16, 8), (16, 32)]:
            for B in (2048, 3072):
                for R, link in [(0, None)] + [(r, l) for r in (1024, 2048, 4096) for l in ('PCIe5x16', 'NVLink-C2C')]:
                    for hw in (False, True):
                        for hbm in (1.0, 0.73):
                            cfg = dict(mode=mode, B=B, k=k, S=Sz, bits=bits, catch=catch, hw=hw, hbm=hbm)
                            if R: cfg.update(R=R, link=link, tier_bits=4 if bits <= 4 else 8)
                            r = ev(cfg)
                            if r: rows.append(dict(cfg=cfg, res=r))
def ok(r, tol_mid, tol_worst):
    m, w = r['res']['mid']['acc'], r['res']['worst']['acc']
    return m is not None and w is not None and m >= TRI['acc'] - tol_mid and w >= TRI['acc'] - tol_worst
def his_pieces(cfg):
    p = []
    if cfg['catch']: p.append('catch-net (#342, )')
    if cfg.get('R'): p.append('#117 divert+recall ()')
    if cfg['k'] < 128: p.append('continuous compaction via super path ( Q5/#147 )')
    if cfg['S'] != 16: p.append('cul-de-sac/variable blocks (#108)')
    if cfg['hw']: p.append('HW compaction engine in crystal unit (+)')
    if cfg['hbm'] == 1.0: p.append('tunnel-cooled HBM if stacked ()')
    return p
bests = {}
for name, tm, tw in [('strict_no_loss (mid >= 40.6, worst >= 40.3)', 0.2, 0.5), ('within_1pt (mid >= 39.8, worst >= 38.8)', 1.0, 2.0),
                     ('within_1pt_mid_only (mid >= 39.8)', 1.0, 99)]:
    cand = [r for r in rows if ok(r, tm, tw) and r['cfg']['hbm'] == 1.0]
    cand.sort(key=lambda r: (-round(r['res']['mid']['mem'], 1), -r['res']['mid']['tps']))
    top = cand[:5]
    pub = [r for r in cand if not his_pieces({**r['cfg'], 'hbm': 0})]
    pub.sort(key=lambda r: (-round(r['res']['mid']['mem'], 1), -r['res']['mid']['tps']))
    fast = sorted(cand, key=lambda r: -r['res']['mid']['tps'])[:3]
    bests[name] = dict(top_by_memory=top, fastest=fast, best_public_only=pub[:2], n=len(cand))
# ---- two-way pairs both orders ----
FAM = {'pack8': dict(bits=8), 'pack6catch': dict(bits=6, catch=True), 'pack4': dict(bits=4), 'pack4catch': dict(bits=4, catch=True),
       'pack3': dict(bits=3), 'pack3catch': dict(bits=3, catch=True), 'hole': dict(mode='hole'), 'k16': dict(k=16), 'k32': dict(k=32),
       'S8': dict(S=8), 'S32': dict(S=32), 'divertC2C': dict(B=2048, R=2048, link='NVLink-C2C', tier_bits=4),
       'divertPCIe': dict(B=2048, R=2048, link='PCIe5x16', tier_bits=4), 'hw': dict(hw=True), 'nostunnel': dict(hbm=0.73)}
DIM = {'pack8': 'bits', 'pack6catch': 'bits', 'pack4': 'bits', 'pack4catch': 'bits', 'pack3': 'bits', 'pack3catch': 'bits',
       'hole': 'mode', 'k16': 'k', 'k32': 'k', 'S8': 'S', 'S32': 'S', 'divertC2C': 'divert', 'divertPCIe': 'divert', 'hw': 'hw', 'nostunnel': 'hbm'}
pairs = []; nonc = 0
for A, Bn in itertools.permutations(FAM, 2):
    c1 = {**base, **FAM[A], **FAM[Bn]}; c2 = {**base, **FAM[Bn], **FAM[A]}
    r1 = ev(c1); r2 = ev(c2)
    if r1 is None: pairs.append(dict(a=A, b=Bn, status='not-in-grid')); continue
    conflict = DIM[A] == DIM[Bn]
    same = json.dumps(r1, sort_keys=True) == json.dumps(r2, sort_keys=True)
    if not same and not conflict: nonc += 1
    m = r1['mid']
    pairs.append(dict(a=A, b=Bn, conflict_same_dimension=conflict, order_matters=not same,
                      mem_vs_tri=m['mem'] / TRI['mem'], speed_vs_tri=m['tps'] / TRI['tps'], acc_mid=m['acc'],
                      acc_worst=r1['worst']['acc']))
scored = [p for p in pairs if 'mem_vs_tri' in p]
low = [p for p in scored if (p['acc_worst'] is None or p['acc_worst'] < 38.8) or p['speed_vs_tri'] < 1.0]
out = dict(n_configs=len(rows), n_evals=len(rows) * 3, bests=bests, pairs=pairs, n_pairs=len(pairs),
           n_pairs_scored=len(scored), noncommuting_nonconflict_pairs=nonc, low_ranked=low, skipped=[p for p in pairs if 'status' in p])
# ---- merged W11 + cube-rooms loop to max (): coordinate descent until a full round changes nothing ----
import math
def rooms_factor(cfg):
    # tailored rooms by function (sink 4 + recent ring of size k + compacted heavy room) vs one-size blocks
    key = f"{cfg['mode']}|B{cfg['B']}|k{cfg['k']}|S{cfg['S']}|rho0.5"
    if cfg.get('rooms') != 'tailored' or key not in G: return 1.0
    tailored = 4 + cfg['k'] + math.ceil((cfg['B'] - 4) / cfg['S']) * cfg['S']
    return G[key]['peak_slots'] / tailored
def ev2(cfg):
    r = ev(cfg)
    if r is None: return None
    f = rooms_factor(cfg)
    return {c: dict(mem=v['mem'] * f, tps=v['tps'], acc=v['acc']) for c, v in r.items}
DIMS = dict(bits=[(16, False), (8, False), (6, True), (4, False), (4, True), (3, False), (3, True)], mode=['order', 'hole'], k=[128, 64, 32, 16], S=[16, 8, 32],
            B=[3072, 2048], divert=[(0, None), (1024, 'NVLink-C2C'), (2048, 'NVLink-C2C'), (4096, 'NVLink-C2C'), (2048, 'PCIe5x16')], hw=[False, True], rooms=['one-size', 'tailored'])
def build(st):
    cfg = dict(mode=st['mode'], B=st['B'], k=st['k'], S=st['S'], bits=st['bits'][0], catch=st['bits'][1], hw=st['hw'], hbm=1.0, rooms=st['rooms'])
    if st['divert'][0]: cfg.update(R=st['divert'][0], link=st['divert'][1], tier_bits=4 if cfg['bits'] <= 4 else 8)
    return cfg
def objective(tm, tw, minspeed, key):
    def f(st):
        r = ev2(build(st))
        if r is None: return -1e9
        m, w = r['mid']['acc'], r['worst']['acc']
        if m is None or w is None or m < TRI['acc'] - tm or w < TRI['acc'] - tw or r['mid']['tps'] < minspeed: return -1e6
        return r['mid'][key] + 1e-4 * (r['mid']['tps'] if key == 'mem' else r['mid']['mem'])
    return f
loops = {}
start = dict(bits=(16, False), mode='order', k=128, S=16, B=3072, divert=(0, None), hw=False, rooms='one-size')
for name, tm, tw, ms, key in [('no-loss, max memory', 0.2, 0.5, 0, 'mem'), ('no-loss, max memory, speed >= Tri', 0.2, 0.5, 563.5, 'mem'),
                              ('within 1pt robust, max memory', 1.0, 2.0, 0, 'mem'), ('within 1pt robust, max memory, speed >= Tri', 1.0, 2.0, 563.5, 'mem'),
                              ('within 1pt robust, max speed', 1.0, 2.0, 0, 'tps'), ('no-loss, max speed', 0.2, 0.5, 0, 'tps')]:
    f = objective(tm, tw, ms, key); cur = dict(start); hist = []
    for rnd in range(1, 30):
        changed = False
        for d, opts in DIMS.items:          # one-knob moves
            best = max(opts, key=lambda o: f({**cur, d: o}))
            if f({**cur, d: best}) > f(cur) + 1e-9: cur[d] = best; changed = True
        for d1, d2 in itertools.combinations(DIMS, 2):   # two-knob moves (both together), so linked knobs like budget+divert are found
            best = max(itertools.product(DIMS[d1], DIMS[d2]), key=lambda o: f({**cur, d1: o[0], d2: o[1]}))
            if f({**cur, d1: best[0], d2: best[1]}) > f(cur) + 1e-9: cur[d1], cur[d2] = best; changed = True
        hist.append(dict(round=rnd, score=f(cur)))
        if not changed: break
    # exhaustive check of the loop result over the same merged space (to confirm the fixed point is the global best)
    best_ex = max((dict(zip(DIMS, v)) for v in itertools.product(*DIMS.values)), key=f)
    r = ev2(build(cur)); rx = ev2(build(best_ex))
    loops[name] = dict(final=build(cur), rounds=len(hist), history=hist, res=r, exhaustive_best=build(best_ex), exhaustive_res=rx,
                       loop_equals_exhaustive=abs(f(cur) - f(best_ex)) < 1e-6)
out['merged_loops'] = loops
json.dump(out, open('COMBINE-W11-.json', 'w'), indent=1, default=str)
for n, L in loops.items:
    r = L['res']; print('LOOP', n, 'rounds', L['rounds'], 'eq_exh', L['loop_equals_exhaustive'], L['final'], ' / '.join(f"{c}: {r[c]['mem']:.1f}x {r[c]['tps']:.0f} {r[c]['acc'] if r[c]['acc'] is None else round(r[c]['acc'],1)}" for c in S.CASES))
    if not L['loop_equals_exhaustive']:
        rx = L['exhaustive_res']; print('   EXH', L['exhaustive_best'], ' / '.join(f"{c}: {rx[c]['mem']:.1f}x {rx[c]['tps']:.0f} {rx[c]['acc']}" for c in S.CASES))
print('configs', len(rows), 'pairs', len(pairs), 'scored', len(scored), 'noncommuting(non-conflict)', nonc, 'low', len(low), 'skipped', len(out['skipped']))
for k, v in bests.items:
    print('==', k, 'n=', v['n'])
    for r in v['top_by_memory'][:3] + v['best_public_only'] + v['fastest'][:1]:
        print('  ', {x: r['cfg'][x] for x in r['cfg']}, '|', ' / '.join(f"{c}: {r['res'][c]['mem']:.1f}x {r['res'][c]['tps']:.0f}tps {r['res'][c]['acc']}" for c in S.CASES), '| the:', his_pieces(r['cfg']))
