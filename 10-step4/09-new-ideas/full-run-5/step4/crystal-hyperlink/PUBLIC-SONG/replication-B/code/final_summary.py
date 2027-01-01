import json, numpy as np
from repb_common import *
names = series_names(); SIG = 8.81e-6
x = load_series('NOTE-15Hz'); seg = x[250000:250000+2**20]; seg = seg-seg.mean()
def r_at(L): return float(np.dot(seg[:-L], seg[L:])/np.dot(seg, seg))
rep15 = {str(L): r_at(L) for L in (2940, 1470, 5880)}
print('15Hz exact-repeat check r(lag):', rep15)
I = json.load(open(WORK+'/inject_results.json')); L = [a for a in I['levels'] if a > 0]
def curve(kind, m, s):
    return np.array([[r for r in I['results'] if r['series'] == s and r['kind'] == kind and r['A'] == A][0]['recovery'][m] for A in L])
def a_at(c, lv):
    c = np.maximum.accumulate(c)
    if c.max() < lv: return None
    i = int(np.argmax(c >= lv))
    if i == 0: return float(L[0])
    return float(np.exp(np.interp(lv, [c[i-1], c[i]], [np.log(L[i-1]), np.log(L[i])])))
ul = {}
for kind, m in [('sine', 'mt_F|bg'), ('sine', 'ls|bg'), ('sine', 'ls|iaaft'), ('sine', 'mt_F|iaaft'), ('sine', 'hht|iaaft'), ('sine', 'hfd|iaaft'), ('sine', 'sampen|iaaft'), ('coupled', 'bic|iaaft'), ('motif', 'mp|iaaft'), ('chaos', 'hfd|iaaft'), ('chaos', 'sampen|iaaft'), ('common_line', 'xcoh_max|iaaft')]:
    LL = L if kind != 'common_line' else L
    per = {}
    for s in I['chosen']:
        try:
            c = curve(kind, m, s) if kind != 'common_line' else np.array([[r for r in I['results'] if r['series'] == s and r['kind'] == kind and r['A'] == A][0]['recovery'][m] for A in L])
        except Exception as e: continue
        per[s] = dict(A95_over_sigma=a_at(c, 0.95), A50_over_sigma=a_at(c, 0.5), recovery=[float(v) for v in c])
    vals = [v['A95_over_sigma'] for v in per.values()]
    worst = None if any(v is None for v in vals) else max(vals)
    ul[f'{kind}|{m}'] = dict(per_series=per, A95_worst_series_over_sigma=worst, A95_worst_abs_FS=(worst*SIG if worst else None), A95_worst_dBFS_peak=(float(20*np.log10(worst*SIG)) if worst else None))
    print(kind, m, 'A95 worst series /sigma =', worst)
TA = json.load(open(WORK+'/tierA_inject.json'))
tierA = {}
for s in TA['series']:
    row = {}
    for A in TA['levels']:
        r = [q for q in TA['results'] if q['series'] == s and q['A'] == A]
        row[str(A)] = dict(recovered=float(np.mean([q['recovered'] for q in r])), median_F=float(np.median([q['F'] for q in r])))
    tierA[s] = row
fp = {}
for s in I['chosen']:
    rr = [r for r in I['results'] if r['series'] == s and r['kind'] == 'sine' and r['A'] == 0.0][0]['recovery']; fp[s] = rr
json.dump(dict(rep15=rep15, upper_limits=ul, tierA_injection=tierA, false_positive_A0=fp, sigma_FS=SIG), open(WORK+'/final_summary.json', 'w'), indent=1)
# count candidates by strict rule
T = json.load(open(WORK+'/tierB_final.json')); D = json.load(open(WORK+'/tierB_discovery.json')); C = json.load(open(WORK+'/conf_replication.json'))
lp = {(d['a'], d['method']): d for d in D['tests'] if d['kind'] == 'cell'}
cand = []
for d in T['cells']:
    if d['global_p_bonf_primary'] is None or d['global_p_bonf_primary'] > 0.05: continue
    m = d['method']; sec = lp[(d['series'], m)]['local_p']['pr' if m not in ('mt_F', 'ls') else 'bg']
    cr = [c for c in C if c['series'] == d['series'] and c['method'] == m][0]
    inj_ok = {'sampen': 'chaos', 'hfd': 'sine/chaos', 'mp': 'NOT sensitive to injected motifs <=0.64 sigma', 'ls': 'sine'}.get(m, '')
    cand.append(dict(series=d['series'], method=m, obs=d['obs_disc'], z_primary=d['z'][NULLS[0 if m not in ('mt_F', 'ls') else 2]], ext_p_primary=d['ext_p'][NULLS[0 if m not in ('mt_F', 'ls') else 2]], how=d['how'][NULLS[0 if m not in ('mt_F', 'ls') else 2]], global_p_bonf=d['global_p_bonf_primary'], local_p_secondary=sec, conf_p=cr['conf_p'], conf_z=cr['conf_z'],
                     pass_rules_1_to_3=bool(sec <= 0.01 and cr['conf_p'] <= 0.05)))
json.dump(cand, open(WORK+'/candidates.json', 'w'), indent=1)
print(len(cand), 'eligible;', sum(c['pass_rules_1_to_3'] for c in cand), 'pass rules 1-3')
print([ (c['series'],c['method'],c['local_p_secondary'],c['conf_p']) for c in cand if not c['pass_rules_1_to_3']])
