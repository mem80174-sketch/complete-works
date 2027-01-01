"""JX-PPA-040 (#386 lanes) add-on mix test, Dec 10, 2026 (PT).
Extends the SAME scoring model as runs-dec10/runs_dec10.py (T2 six tiers) with mixed carbon steel + UHMW-PE shaper bars.
Does not import or run runs_dec10.py (that script rewrites its results file); the model code is copied and the original
results are reproduced and checked against RUNS-DEC10-RESULTS.json before any mix is scored.
Writes only inside runs-dec10/mix-test/. Scores are ranking indexes, not dollars or days. Never put these numbers in claims."""
import json, math
import numpy as np
from pathlib import Path
HERE = Path(__file__).resolve().parent
ORIG = HERE.parent / 'RUNS-DEC10-RESULTS.json'
C = ('worst', 'mid', 'best'); TAU = dict(worst=0.5, mid=0.2, best=0.05)
def comp(n, tau): return n*(1-math.exp(-(1.0/n)/tau)) if n > 0 else 0.0
def err(levels):
    xs = np.linspace(1, 3, 20001); L = np.array(levels)
    return float(np.abs(xs[:, None]-L[None, :]).min(axis=1).mean())

NIR = {'carbon steel (iron and steel)': 13, 'stainless steel (chromium)': 79, 'aluminum': 60, 'UHMW-PE plastic (US-made; no USGS figure)': 0,
       'silicon photodiodes (silicon metal)': 50, 'LEDs (gallium)': 100}
mats = {'carbon steel': 'carbon steel (iron and steel)', 'stainless': 'stainless steel (chromium)', 'aluminum': 'aluminum', 'UHMW-PE': 'UHMW-PE plastic (US-made; no USGS figure)'}
# Mixed bars. Every mix uses carbon steel (13 %) and UHMW-PE (0); the model's supply rule takes the highest reliance among materials used.
MIXES = {
    'MIX-A carbon steel core with UHMW-PE facing where it touches the lanes/carrier': ['carbon steel (iron and steel)', 'UHMW-PE plastic (US-made; no USGS figure)'],
    'MIX-B UHMW-PE body with carbon steel edge or tips': ['UHMW-PE plastic (US-made; no USGS figure)', 'carbon steel (iron and steel)'],
    'MIX-C split bar: carbon steel smooth zone + UHMW-PE notched zone (zones may be two pieces bolted to one bar, spec 6.9)': ['carbon steel (iron and steel)', 'UHMW-PE plastic (US-made; no USGS figure)'],
    'MIX-D UHMW-PE bar with carbon steel adjustable comb pins / teeth': ['UHMW-PE plastic (US-made; no USGS figure)', 'carbon steel (iron and steel)'],
}
def build(k_list, mat_names, mix_extra_made=0, mix_extra_bought=0):
    out = []
    for k in k_list:
        for notch in ('fixed teeth', 'pins 4', 'pins 8', 'pins 16'):
            for sense in ('none', 'Si photodiodes on tips', 'LEDs on tips'):
                for mat in mat_names:
                    made = k + (k if notch != 'fixed teeth' else 0)
                    bought = 2 + (k if notch != 'fixed teeth' else 0) + (2*k if sense != 'none' else 0)
                    if mat in MIXES:
                        used = list(MIXES[mat]); made += mix_extra_made; bought += mix_extra_bought
                    else:
                        used = [mats[mat]]
                    used = used + (['silicon photodiodes (silicon metal)'] if sense.startswith('Si') else []) + (['LEDs (gallium)'] if sense.startswith('LED') else [])
                    out.append(dict(k=k, notch=notch, sense=sense, mat=mat, made=made, bought=bought, nir=max(NIR[u] for u in used), used=used))
    return out
def perf(cf, tau):
    lv = 2 if cf['notch'] == 'fixed teeth' else int(cf['notch'].split()[1])
    werr = err([1+2*i/(lv-1) for i in range(lv)])
    save = {'none': 0.0}.get(cf['sense'], 0.4)
    return comp(2*cf['k'], tau)*(1-werr/2)/(1-save*0.5)
TIERS = ['1 cheapest-best', '2 cheapest-fastest', '3 cheapest-fastest-best', '4 cheapest-best, US supply', '5 cheapest-fastest, US supply', '6 cheapest-fastest-best, US supply']
def score(cf, P, c, wm):
    cost = cf['made']*wm+cf['bought']; spd = cf['made']; sc = 1+cf['nir']/100
    return {'cost_index': cost, 'custom_parts': spd, 'supply_factor': sc,
            '1 cheapest-best': P/cost, '2 cheapest-fastest': 1/(cost+spd), '3 cheapest-fastest-best': P/(cost*spd),
            '4 cheapest-best, US supply': P/(cost*sc), '5 cheapest-fastest, US supply': 1/((cost+spd)*sc), '6 cheapest-fastest-best, US supply': P/(cost*spd*sc)}
def rows_for(configs, c, wm):
    base = [cf for cf in configs if cf['k'] == 1 and cf['notch'] == 'fixed teeth' and cf['sense'] == 'none' and cf['mat'] == 'carbon steel'][0]
    Pb = perf(base, TAU[c]); rows = []
    for cf in configs:
        P = perf(cf, TAU[c]); s = score(cf, P, c, wm)
        for t in ('2 cheapest-fastest', '5 cheapest-fastest, US supply'):
            if P < Pb: s[t] = 0.0   # same gate as the original: must perform at least as well as the single carbon-steel bar
        rows.append(dict(cf=cf, P=P, **s))
    return rows, Pb
def winners(rows):
    return {t: max(rows, key=lambda r: r[t]) for t in TIERS}

R = {}
# ---- 1. reproduce the original 288-config grid and check against the stored results ----
orig_cfg = build((1, 2, 3, 4, 6, 8), list(mats))
stored = json.loads(ORIG.read_text())['T2_six_tiers']['tiers']
repro = {}; ok = True
for c, wm in zip(C, (3, 2, 1)):
    rows, Pb = rows_for(orig_cfg, c, wm); w = winners(rows)
    top = max(rows, key=lambda r: r['P'])
    repro[c] = {'baseline_performance': round(Pb, 4), 'top_performance': round(top['P'], 4)}
    chk = {}
    for t in TIERS:
        r = w[t]; st = stored[c][t]
        same = (st['performance'] == round(r['P'], 4) and st['cost_index'] == r['cost_index'] and st['custom_parts'] == r['custom_parts'] and st['max_import_reliance_pct'] == r['cf']['nir'] and st['config'].endswith(r['cf']['mat']))
        chk[t] = dict(config=f"{r['cf']['k']} bar(s), {r['cf']['notch']}, sensing: {r['cf']['sense']}, shaper material: {r['cf']['mat']}", matches_stored=same)
        ok = ok and same
    chk['top'] = dict(matches_stored=stored[c]['top performance (ceiling of this grid)']['performance'] == round(top['P'], 4))
    chk['baseline'] = dict(matches_stored=stored[c]['baseline_single_bar']['performance'] == round(Pb, 4))
    ok = ok and chk['top']['matches_stored'] and chk['baseline']['matches_stored']
    repro[c]['check'] = chk
R['reproduction_of_original_288_grid'] = dict(configs=len(orig_cfg), all_match=ok, detail=repro)
assert ok, 'original results not reproduced'

# ---- 2. extended grid: original 4 materials + mixes, same model (joining adds no counted part) ----
KS = (1, 2, 3, 4, 6, 8)
ext_cfg = build(KS, list(mats) + list(MIXES))
# sensitivity: ASSUMPTION that joining the steel and the plastic adds one bought part per bar (fasteners or adhesive) - swept 0/1/2
SENS = {'join adds 0 (same model)': (0, 0), 'join adds 1 bought part per bar (ASSUMPTION)': (0, 1), 'join adds 1 made part per bar (ASSUMPTION)': (1, 0)}
def key(cf): return (cf['k'], cf['notch'], cf['sense'])
table = {}; grid_winners = {}
for c, wm in zip(C, (3, 2, 1)):
    rows, Pb = rows_for(ext_cfg, c, wm)
    grid_winners[c] = {t: f"{w['cf']['k']} bar(s), {w['cf']['notch']}, sensing: {w['cf']['sense']}, shaper material: {w['cf']['mat']}" for t, w in winners(rows).items()}
    # is any mix a strict winner of any tier in the extended grid? compare best mix vs best single-material per tier
    gw = {}
    for t in TIERS:
        bm = max((r for r in rows if r['cf']['mat'] in MIXES), key=lambda r: r[t])
        bs = max((r for r in rows if r['cf']['mat'] not in MIXES), key=lambda r: r[t])
        gw[t] = dict(best_mix=f"{bm['cf']['k']} bar(s), {bm['cf']['notch']}, sensing: {bm['cf']['sense']}, {bm['cf']['mat']}", best_mix_score=round(bm[t], 4),
                     best_single=f"{bs['cf']['k']} bar(s), {bs['cf']['notch']}, sensing: {bs['cf']['sense']}, {bs['cf']['mat']}", best_single_score=round(bs[t], 4),
                     gap_mix_minus_single=round(bm[t]-bs[t], 4))
    grid_winners[c]['best_mix_vs_best_single_per_tier'] = gw
    sel = [k for k in sorted({key(r['cf']) for r in rows}, key=lambda k: (k[0], k[1], k[2])) if k[0] in (1, 2, 4, 8)]
    for kk in sel:
        for r in rows:
            if key(r['cf']) != kk: continue
            cf = r['cf']
            d = table.setdefault(f"{kk[0]} bar(s), {kk[1]}, sensing: {kk[2]}", {}).setdefault(cf['mat'], {})
            d[c] = dict(performance=round(r['P'], 4), cost_index=r['cost_index'], custom_parts=r['custom_parts'], max_import_reliance_pct=cf['nir'],
                        **{t: round(r[t], 4) for t in TIERS})
R['extended_grid'] = dict(configs=len(ext_cfg), winners=grid_winners)
R['per_config_table'] = table

# ---- 3. sensitivity on joining parts (ASSUMPTIONS) ----
sens = {}
for name, (em, eb) in SENS.items():
    cfg = build(KS, list(mats) + list(MIXES), em, eb)
    sens[name] = {}
    for c, wm in zip(C, (3, 2, 1)):
        rows, Pb = rows_for(cfg, c, wm); s = {}
        for t in TIERS:
            bm = max((r for r in rows if r['cf']['mat'] in MIXES), key=lambda r: r[t])
            bs = max((r for r in rows if r['cf']['mat'] not in MIXES), key=lambda r: r[t])
            s[t] = dict(best_mix_score=round(bm[t], 4), best_single=bs['cf']['mat'], best_single_score=round(bs[t], 4), gap_mix_minus_single=round(bm[t]-bs[t], 4))
        sens[name][c] = s
R['joining_sensitivity'] = sens

# ---- 4. published properties, for context only (not terms of the model) ----
R['published_properties_context_only'] = {
  'UHMW-PE sand slurry abrasion index (1018 steel = 100)': {'value': 10, 'source': 'Mitsubishi Chemical Advanced Materials TIVAR 1000 UHMW-PE ASTM product data sheet (MatWeb copy)', 'url': 'https://qcprecision.com/wp-content/uploads/2020/03/UHMW-DS.pdf'},
  'UHMW-PE dynamic coefficient of friction, dry vs steel': {'value': 0.12, 'source': 'same TIVAR 1000 data sheet (QTM 55007)', 'url': 'https://qcprecision.com/wp-content/uploads/2020/03/UHMW-DS.pdf'},
  'UHMW-PE specific gravity': {'value': '0.930 g/cc', 'source': 'same TIVAR 1000 data sheet (ASTM D792)', 'url': 'https://qcprecision.com/wp-content/uploads/2020/03/UHMW-DS.pdf'},
  'UHMW-PE tensile modulus': {'value': '0.552 GPa', 'source': 'same TIVAR 1000 data sheet (ASTM D638)', 'url': 'https://qcprecision.com/wp-content/uploads/2020/03/UHMW-DS.pdf'},
  'sand slurry relative volumetric abrasion, UHMW = 100': {'UHMW-PE': 100, 'carbon steel': 160, 'carbon steel specific gravity': 7.45, 'source': 'Redco UHMW engineering data', 'url': 'https://www.redwoodplastics.com/wp-content/uploads/2010/03/uhmw-engineering-data.pdf'},
  'kinetic friction': {'mild steel on mild steel': '.25-.35', 'mild steel on UHMW-PE': '.12-.20', 'source': 'Redco UHMW engineering data (ASTM D1894)', 'url': 'https://www.redwoodplastics.com/wp-content/uploads/2010/03/uhmw-engineering-data.pdf'},
  'iron and steel net import reliance 2025e': {'value': '13 %', 'source': 'USGS Mineral Commodity Summaries 2026, Iron and Steel', 'file': 'runs-dec10/usgs/mcs2026-iron-steel.pdf'},
  'bonding / joining cost of UHMW-PE to steel': 'no published figure found; not used',
  'cost per kg': 'no published figure used; the model cost index counts parts, not mass or price',
}
(HERE/'MIX-TEST-RESULTS.json').write_text(json.dumps(R, indent=1))
print('reproduced:', ok, 'orig configs', len(orig_cfg), 'ext configs', len(ext_cfg))
for c in C:
    print(c, json.dumps(grid_winners[c]['best_mix_vs_best_single_per_tier']))
for name in SENS:
    for c in C:
        print(name, c, {t: (v['best_mix_score'], v['best_single'], v['best_single_score'], v['gap_mix_minus_single']) for t, v in sens[name][c].items()})
for cfgname in ['1 bar(s), fixed teeth, sensing: none', '2 bar(s), fixed teeth, sensing: none', '4 bar(s), fixed teeth, sensing: none', '8 bar(s), fixed teeth, sensing: none', '8 bar(s), pins 16, sensing: Si photodiodes on tips']:
    print('==', cfgname)
    for m, d in table[cfgname].items():
        print('  ', m, {c: (d[c]['performance'], d[c]['cost_index'], d[c]['custom_parts'], d[c]['max_import_reliance_pct'], *[d[c][t] for t in TIERS]) for c in C})
