import json, math, time, hashlib
import mp_core as m
from pathlib import Path
HERE = Path(__file__).resolve().parent
f4 = lambda x: f'{x:.4f}'
KINDS = {'CS': 'carbon steel', 'SS': 'stainless 304', 'AL': 'aluminum 6061-T6', 'PE': 'UHMW-PE'}
def kind_of(cid):
    if cid in KINDS: return cid
    return cid.split()[0]          # MIX-A / MIX-B / MIX-C / MIX-D
GROUPS = ['CS', 'SS', 'AL', 'PE', 'MIX-A', 'MIX-B', 'MIX-C', 'MIX-D']
t0 = time.time()
P = dict(m.BASE)
cands = m.candidates()
R = m.run(P, cands)
bars_cache = {cn: R[cn]['bars'] for cn in m.C3}
out = {'meta': {'base_params': {k: v for k, v in P.items()}, 'cases': m.CASES, 'candidates': len(cands), 'configs': len(m.CONFIGS)}}

# ---- regression: physics off, original four materials, must reproduce the original tier winners and scores
NAME = {'CS': 'carbon steel', 'SS': 'stainless', 'AL': 'aluminum', 'PE': 'UHMW-PE'}
orig = json.load(open(HERE.parent/'RUNS-DEC10-RESULTS.json'))['T2_six_tiers']['tiers']
P0 = dict(P); P0['physics'] = False
R0 = m.run(P0, [c for c in cands if c['kind'] == 'single'])
reg_ok = True; reg = {}
for cn in m.C3:
    for t in m.TIERS:
        w = max(R0[cn]['rows'], key=lambda r: r['t'][t]); st = orig[cn][t]
        same = abs(w['s']['P']-st['performance']) < 5e-5 and st['config'].endswith(NAME[w['cand']]) and st['config'].startswith(f"{w['cfg'][0]} bar")
        reg_ok &= same; reg[f'{cn} | {t}'] = dict(new=f"{w['cfg'][0]} bar(s), {w['cfg'][1]}, {w['cfg'][2]}, {NAME[w['cand']]}", performance=round(w['s']['P'], 4), original=st['config'], original_performance=st['performance'], match=same)
out['regression_physics_off'] = dict(all_match=reg_ok, detail=reg)

def best_by(rows, t, pred):
    c = [r for r in rows if pred(r)]
    return max(c, key=lambda r: r['t'][t]) if c else None
def desc(r, t): return f"{r['cand']} @ {r['cfg'][0]} bar(s), {r['cfg'][1]}, {r['cfg'][2]} = {f4(r['t'][t])}"

# ---- main winners
winners = {}
for cn in m.C3:
    rows = R[cn]['rows']; winners[cn] = {}
    for t in m.TIERS:
        w = best_by(rows, t, lambda r: True); bs = best_by(rows, t, lambda r: r['kind'] == 'single'); bm = best_by(rows, t, lambda r: r['kind'] != 'single')
        per = {g: best_by(rows, t, lambda r, g=g: kind_of(r['cand']) == g) for g in GROUPS}
        winners[cn][t] = dict(winner=w, best_single=bs, best_mix=bm, per_group=per)
out['main_winners'] = {cn: {t: dict(winner=desc(v['winner'], t), best_single=desc(v['best_single'], t), best_mix=desc(v['best_mix'], t), gap_mix_minus_single=round(v['best_mix']['t'][t]-v['best_single']['t'][t], 6),
    per_group={g: (desc(r, t) if r else None) for g, r in v['per_group'].items()}) for t, v in winners[cn].items()} for cn in m.C3}

# ---- sensitivities
def summarize(Pv, label, bars=None):
    Rv = m.run(Pv, cands, bars_cache=bars) if bars is not None else m.run(Pv, cands)
    s = {}
    for cn in m.C3:
        rows = Rv[cn]['rows']
        for t in m.TIERS:
            bs = best_by(rows, t, lambda r: r['kind'] == 'single'); bm = best_by(rows, t, lambda r: r['kind'] != 'single')
            s[f'{cn} | {t}'] = dict(best_single=desc(bs, t), single_score=bs['t'][t], best_mix=desc(bm, t), mix_score=bm['t'][t], gap=bm['t'][t]-bs['t'][t])
    return Rv, s
SENS = {}
def add(label, **kw):
    Q = dict(P); Q.update(kw)
    same_bars = not any(k in kw for k in ('f_heat', 'ks_scale', 'wear_scale', 'wall_same', 'bolt_min_face', 'locked_min_face', 'price_scale', 'T_rep_piece', 'T_rep_bar', 'wear_allow', 'defl_allow', 'join_cost_on', 'bond_line', 'eta'))
    Rv, s = summarize(Q, label, bars_cache if same_bars else None); SENS[label] = dict(params=kw, results=s, R=Rv)
add('physics only: extra parts for a mix counted at 0 (extra_custom_w=0)', extra_custom_w=0.0)
add('extra parts for a mix counted at 0.25', extra_custom_w=0.25)
add('extra parts for a mix counted at 0.5', extra_custom_w=0.5)
add('U = 1 dollar per index unit', U=1.0)
add('U = 5 dollars per index unit', U=5.0)
add('U = 80 dollars per index unit', U=80.0)
add('physics only and U = 1', extra_custom_w=0.0, U=1.0)
add('physics only and U = 5', extra_custom_w=0.0, U=5.0)
add('wear scale of the TIVAR sheet (1018 steel = 100, UHMW-PE = 10)', wear_scale='tivar')
add('absolute wear coefficient x 10', ks_scale=10.0)
add('absolute wear coefficient x 0.1', ks_scale=0.1)
add('frictional heat share f_heat = 0.05', f_heat=0.05)
add('frictional heat share f_heat = 0.001', f_heat=0.001)
add('same wall friction angle for all materials (23.0 deg)', wall_same=True)
add('bolted face minimum 12 mm (upper end of published 10-12 mm)', bolt_min_face=12e-3)
add('locked face minimum 1.0 mm (the wear allowance)', locked_min_face=1e-3)
add('joining dollars not counted', join_cost_on=False)
add('physics only (w=0) and bolt/lock/bond joints dollars not counted', extra_custom_w=0.0, join_cost_on=False)
out['sensitivity'] = {k: dict(params=v['params'], results={kk: {a: (b if isinstance(b, str) else round(b, 6)) for a, b in vv.items()} for kk, vv in v['results'].items()}) for k, v in SENS.items()}

# ---- break-even weight of a mix's extra made parts (0..1), per case and tier
def gap_at(w):
    Q = dict(P); Q['extra_custom_w'] = w; Rv = m.run(Q, cands, bars_cache=bars_cache); g = {}
    for cn in m.C3:
        for t in m.TIERS:
            bs = best_by(Rv[cn]['rows'], t, lambda r: r['kind'] == 'single'); bm = best_by(Rv[cn]['rows'], t, lambda r: r['kind'] != 'single')
            g[(cn, t)] = (bm['t'][t]-bs['t'][t], bm['cand'], bs['cand'])
    return g
g0 = gap_at(0.0); g1 = gap_at(1.0); be = {}
for key in g0:
    a, b = g0[key][0], g1[key][0]
    if a <= 0: be[key] = None; continue
    if b > 0: be[key] = '>1'; continue
    lo, hi = 0.0, 1.0
    for _ in range(14):
        mid = (lo+hi)/2
        if gap_at.__call__ and False: pass
        mid = (lo+hi)/2
        be.setdefault('_pending', {})
        break
    be[key] = 'bisect'
# bisect all crossing keys together (one run per step)
cross = [k for k, v in be.items() if v == 'bisect']
lo = {k: 0.0 for k in cross}; hi = {k: 1.0 for k in cross}
for _ in range(14):
    mids = {}
    ws = sorted({round((lo[k]+hi[k])/2, 8) for k in cross})
    gs = {w: gap_at(w) for w in ws}
    for k in cross:
        mid = round((lo[k]+hi[k])/2, 8)
        if gs[mid][k][0] > 0: lo[k] = mid
        else: hi[k] = mid
be_out = {}
for key in g0:
    v = be[key]
    be_out[f'{key[0]} | {key[1]}'] = dict(mix_wins_at_w0=g0[key][0] > 0, gap_at_w0=round(g0[key][0], 6), best_mix_at_w0=g0[key][1], best_single_at_w0=g0[key][2],
        break_even_w=(None if v is None else (v if v == '>1' else round((lo[key]+hi[key])/2, 4))))
out['break_even_extra_parts_weight'] = be_out

# ---- requested config tables
REQ = [(1, 'fixed teeth', 'none'), (2, 'fixed teeth', 'none'), (4, 'fixed teeth', 'none'), (8, 'fixed teeth', 'none'), (8, 'pins 16', 'Si photodiodes on tips')]
req = {}
for cfg in REQ:
    d = {}
    for cn in m.C3:
        rows = [r for r in R[cn]['rows'] if r['cfg'] == cfg]
        for g in ('CS', 'SS', 'AL', 'PE'):
            r = [x for x in rows if x['cand'] == g][0]
            d[(g, cn)] = dict(P=r['s']['P'], cost=r['s']['cost'], custom=r['s']['custom'], nir=r['s']['nir'], avail=r['s']['avail'], mass=r['s']['mass'], power=r['s']['power_W'], dollars=r['s']['dollars'], t=r['t'], cand=r['cand'])
        bm = {}
        for t in m.TIERS:
            r = max([x for x in rows if x['kind'] != 'single'], key=lambda x: x['t'][t]); bm[t] = (r['cand'], r['t'][t])
        d[('MIX', cn)] = bm
    req[cfg] = d

# ---- face thickness walk
walk = {}
for cfg in ((1, 'fixed teeth', 'none'), (8, 'pins 16', 'Si photodiodes on tips')):
    for cn in m.C3:
        rows = [r for r in R[cn]['rows'] if r['cfg'] == cfg and r['kind'] == 'A']
        for t in m.TIERS:
            walk[(cfg, cn, t)] = sorted([(r['cand'], r['t'][t]) for r in rows], key=lambda x: -x[1])[:3]

# ---- bar level table
bar_ids = ['CS', 'SS', 'AL', 'PE', 'MIX-A bolted 1-sided face 10 mm', 'MIX-A locked 1-sided face 2 mm', 'MIX-A bonded 1-sided face 1 mm', 'MIX-A bonded 2-sided face 2 mm',
           'MIX-B locked steel edge 3 mm', 'MIX-D locked steel teeth 3 mm', 'MIX-C locked steel smooth zone + UHMW-PE notched zone']
bar_tbl = {cn: {i: R[cn]['bars'][i] for i in bar_ids} for cn in m.C3}

# ---- write json
def clean(o):
    if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [clean(x) for x in o]
    if isinstance(o, set): return sorted(o)
    if isinstance(o, float): return round(o, 8)
    return o
out['bar_level'] = clean(bar_tbl)
(HERE/'MATERIAL-PHYSICS-RESULTS.json').write_text(json.dumps(clean(out), indent=1))

# ---- write markdown
L = []; A = L.append
A('# JX-PPA-040 (#386 lanes) material-physics six-tier run for the shaper bars')
A('')
A('Run on  (America/Los_Angeles). Scripts: runs-dec10/material-physics/mp_core.py (model) and mp_run.py (runs and tables). Full numbers: runs-dec10/material-physics/MATERIAL-PHYSICS-RESULTS.json. Source copies: runs-dec10/material-physics/sources/.')
A('No spec, claim, drawing, filing card, original script or original result was edited. Nothing was built or bench-tested. Scores are ranking indexes, not dollars or days, and are not for the claims.')
A('')
A('Labels: PUBLIC = a published figure with its source; DERIVED = arithmetic on published figures; ASSUMED = not from a source, stated plainly and swept in section 8.')
A('')
open(HERE/'_part1.txt', 'w').write('\n'.join(L))
import pickle
pickle.dump(dict(req=req, walk=walk, winners=out['main_winners'], be=be_out, sens={k: v['results'] for k, v in SENS.items()}, bar=clean(bar_tbl), reg_ok=reg_ok), open(HERE/'_tables.pkl', 'wb'))
print('done', round(time.time()-t0, 1), 's; regression', reg_ok)
