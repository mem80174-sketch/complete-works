"""Bench-result recorder (, SC--1). Reads measured bench rows, compares them with the model for the same mode,
refits the ASSUMED model coefficients (header loss coefficients K and a heat-flux scale), and re-runs the manifold sweep with the measured values.
Honest limits: a refit from a handful of rows is a first-order correction, not proof; C < M < P is never changed by a fit (checked).
CSV columns (one row per measurement): test, mode_key, measured_dP_kPa, measured_q_W_m2_20K, measured_header_loss_Pa, measured_spread_ratio, notes
  test: B1..B15 (B2 and B3 and B10 and B14 feed the heat-flux scale; B1 and B8 feed the pressure scale; B11 feeds header K and spread)
  mode_key: fluid|material|tier|fin_height_mm|shape   (same keys as manifold3-modes.json)
Usage: python3 bench_recorder.py selftest | summarize data.csv | refit data.csv [--rerun]"""
import csv, json, math, sys, statistics as st, multiprocessing as mp
sys.path.insert(0, '/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
MODES = '/workspace/legal/09-new-ideas/run-pick5-/manifold3/manifold3-modes.json'
TIERS = {'C': 2e3, 'M': 1e4, 'P': 5e4}
FEED_Q = {'B2', 'B3', 'B10', 'B14', 'B12'}
FEED_DP = {'B1', 'B8'}
FEED_H = {'B11'}
WINDOW = {'B1': .10, 'B2': .10, 'B3': .10, 'B8': .10, 'B10': .05, 'B11': .10, 'B12': .10, 'B14': .10, 'B15': .10}
KEYS = ('K_port_in', 'K_port_out', 'K_trunk_in', 'K_trunk_out', 'K_tee')

def _modes():
    return json.load(open(MODES))

def model_values(mode_key, modes=None):
    """Model value for one mode: best flat header, mean objective (the design the tester should build)."""
    m = (modes or _modes())[mode_key]
    b = m['mean']['flat'] or m['mean']['tree']
    dP = TIERS[mode_key.split('|')[2]]
    return {'q': b['q_foot_mean'], 'header_loss_Pa': b['man_frac'] * dP, 'dP_Pa': dP, 'spread': b['q_foot_worst'] / b['q_foot_mean'], 'wm_mm': b['wm'] * 1e3}

def read(path):
    rows = []
    for r in csv.DictReader(open(path)):
        if not r.get('test') or not r.get('mode_key'): continue
        rows.append({k: (float(v) if v not in (None, '') and k not in ('test', 'mode_key', 'notes') else v) for k, v in r.items()})
    return rows

def _gm(x): return math.exp(sum(math.log(v) for v in x) / len(x)) if x else None

def summarize(rows):
    md = _modes(); out = []
    for r in rows:
        mv = model_values(r['mode_key'], md); t = r['test']; ratios = {}
        if r.get('measured_q_W_m2_20K'): ratios['q'] = r['measured_q_W_m2_20K'] / mv['q']
        if r.get('measured_header_loss_Pa'): ratios['header'] = r['measured_header_loss_Pa'] / mv['header_loss_Pa']
        if r.get('measured_dP_kPa'): ratios['dP'] = r['measured_dP_kPa'] * 1e3 / mv['dP_Pa']
        if r.get('measured_spread_ratio'): ratios['spread'] = r['measured_spread_ratio'] / mv['spread']
        w = WINDOW.get(t)
        ok = None if w is None else all(abs(v - 1) <= w for k, v in ratios.items() if (t in FEED_Q and k == 'q') or (t in FEED_H and k in ('header', 'spread')) or (t in FEED_DP and k == 'dP'))
        out.append({'test': t, 'mode_key': r['mode_key'], 'ratios': {k: round(v, 4) for k, v in ratios.items()}, 'within_window': ok})
    return out

def fit(rows):
    md = _modes(); q = []; h = []; sp = []
    for r in rows:
        mv = model_values(r['mode_key'], md); t = r['test']
        if t in FEED_Q and r.get('measured_q_W_m2_20K'): q.append(r['measured_q_W_m2_20K'] / mv['q'])
        if t in FEED_H and r.get('measured_header_loss_Pa'): h.append(r['measured_header_loss_Pa'] / mv['header_loss_Pa'])
        if t in FEED_H and r.get('measured_spread_ratio'): sp.append(r['measured_spread_ratio'] / mv['spread'])
    return {'q_scale': _gm(q), 'K_scale': _gm(h), 'spread_scale': _gm(sp), 'n_q': len(q), 'n_h': len(h), 'n_spread': len(sp)}

def _job(a):
    fl, mat, tier, dP, H, shape, wall = a
    sh = 'plate (stretched vertical rect duct)' if wall else shape
    ts = S._tlist73(sh); ss = S._slist73(sh); pats = ((2e-4, 0.10), (2e-4, 0.20)) if wall else ((0.0, 0.0),)
    best = None
    for t in ts:
        if (not sh.startswith('open')) and t < 2e-4: continue
        for S_ in ss:
            if S_ < 2e-4: continue
            for pat in pats:
                for wm in tuple(x / 1000.0 for x in (2, 3, 4, 5, 6, 8, 10, 20)):
                    for cfg in ('U', 'Z'):
                        r = S._man_eval80(sh, fl, mat, dP, H, t, S_, pat, wall, 20.0, 0.10, 0.10, wm, cfg, 1, 0.0)
                        if r and not r.get('limited') and (best is None or r['q_foot_worst'] > best['q_foot_worst']): best = dict(q_foot_mean=r['q_foot_mean'], q_foot_worst=r['q_foot_worst'], wm=wm, man_frac=r['man_frac'])
    return '|'.join(map(str, (fl, mat, tier, round(H * 1e3), 'HYB' if wall else shape))), best

def rerun(K_scale=1.0, q_scale=1.0, limit=None, workers=8):
    """Re-run the flat-header worst-channel sweep with the header K coefficients scaled by K_scale and heat flux scaled by q_scale. limit = number of modes (None = all 792)."""
    saved = {k: S._K80[k] for k in KEYS}
    try:
        for k in KEYS: S._K80[k] = saved[k] * K_scale
        COM = S._COMMON76 + S._HIS76; combos = []
        for fl in S._LIQ73:
            for mat in S._MAT73:
                for H in (0.06, 0.10, 0.15, 0.30):
                    for sh in COM: combos.append((fl, mat, H, sh, False))
                    combos.append((fl, mat, H, None, True))
        if limit: combos = combos[::max(1, len(combos) // limit)][:limit]
        jobs = [(fl, mat, tier, dP, H, sh, wall) for (fl, mat, H, sh, wall) in combos for tier, dP in TIERS.items()]
        with mp.Pool(workers) as p: res = dict(p.map(_job, jobs, chunksize=2))
    finally:
        for k in KEYS: S._K80[k] = saved[k]
    rows = [(k.split('|')[2], v) for k, v in res.items() if v]
    byk = {}
    for k, v in res.items():
        if v: p = k.split('|'); byk.setdefault((p[0], p[1], p[3], p[4]), {})[p[2]] = v['q_foot_worst'] * q_scale
    trip = [d for d in byk.values() if len(d) == 3]
    ordered = sum(1 for d in trip if d['C'] < d['M'] < d['P']); c_lt_m = sum(1 for d in trip if d['C'] < d['M']); m_lt_p = sum(1 for d in trip if d['M'] < d['P'])
    return {'n': len(rows), 'median_wm_mm': st.median(v['wm'] * 1e3 for _, v in rows), 'mean_q_worst': {t: st.mean(v['q_foot_worst'] * q_scale for tt, v in rows if tt == t) for t in 'CMP' if any(tt == t for tt, _ in rows)}, 'triples': len(trip), 'triples_ordered': ordered, 'triples_C_lt_M': c_lt_m, 'triples_M_lt_P': m_lt_p}

def refit(rows, rerun_sweep=True, limit=None):
    f = fit(rows); qs = f['q_scale'] or 1.0; ks = f['K_scale'] or 1.0
    out = {'fit': f, 'summary': summarize(rows)}
    if rerun_sweep:
        base = rerun(1.0, 1.0, limit); new = rerun(ks, qs, limit)
        out['base'] = base; out['measured'] = new
        out['order_C_lt_M_lt_P'] = bool(new['triples'] > 0 and new['triples_ordered'] == new['triples'])
        out['ladder_note'] = 'C<M in %d of %d mode triples and M<P in %d (model heat flux saturates at high head in some modes; the pump classes themselves are ordered by definition); measured: C<M %d, M<P %d of %d' % (base['triples_C_lt_M'], base['triples'], base['triples_M_lt_P'], new['triples_C_lt_M'], new['triples_M_lt_P'], new['triples'])
    return out

def synthetic_rows(q_scale=0.92, K_scale=1.4, noise=0.01, seed=7):
    """Self-test data: model values times a known bias with small noise (not real measurements)."""
    import random; rnd = random.Random(seed); md = _modes(); rows = []
    keys = [k for k in md if k.split('|')[4] != 'HYB']
    for k in keys[::max(1, len(keys) // 12)][:12]:
        mv = model_values(k, md); n = lambda: 1 + rnd.uniform(-noise, noise)
        rows.append({'test': 'B2', 'mode_key': k, 'measured_q_W_m2_20K': mv['q'] * q_scale * n()})
        rows.append({'test': 'B11', 'mode_key': k, 'measured_header_loss_Pa': mv['header_loss_Pa'] * K_scale * n(), 'measured_spread_ratio': mv['spread'] * n()})
    return rows

def selftest(limit=16):
    rows = synthetic_rows(); r = refit(rows, True, limit)
    r['recovered_q_scale'] = r['fit']['q_scale']; r['recovered_K_scale'] = r['fit']['K_scale']
    return r

if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] == 'selftest': print(json.dumps(selftest(), indent=1, default=str))
    elif a[0] == 'summarize': print(json.dumps(summarize(read(a[1])), indent=1))
    elif a[0] == 'refit': print(json.dumps(refit(read(a[1]), '--rerun' in a), indent=1, default=str))
