"""Q-HEAT-SPLIT scope ( 'all things'): apply #379 (3 gates) + #380 rooms + #381 magnetism + the  heat-vs-cooling re-score
to EVERY inventions-master row #1-#381. Keyword class -> heat type / size; closable-gap from SIM-RESULTS- (sim, ASSUMED)."""
import json, re
D = json.load(open('IDDESC-.json')); SIM = json.load(open('/workspace/legal/09-new-ideas/full-run-/scratch/rerun/run-fullrun-/step4/SIM-RESULTS-.json'))
rs = SIM['rescore']
def cls(t):
    t = t.lower()
    if re.search(r'trade secret|sealed|named only|private pointer|redacted', t): return 'NAMED_ONLY', None
    if re.search(r'engine|exhaust|fuel|diesel|turbine|generator|combust|jet|rocket|boiler|steam|furnace|kiln|smelt', t): ht = 'engine_exhaust'
    elif re.search(r'chip|gpu|cpu|memory|hbm|rack|server|compute|data ?center|package|qubit|cuda|syldrun|store|tower|laser|optical|prism', t): ht = 'chip_rack'
    elif re.search(r'heat|thermal|cool|ice|battery|cell|energy|power|charge|motor|pump', t): ht = 'chip_rack'
    else: ht = 'none_or_low'
    if re.search(r'rack|data ?center|site|plant|factory|ship|vehicle|tunnel|desal|grid|city|hub|satellite|spider|hive|park|building|tower', t): size = 'large'
    elif re.search(r'phone|laptop|pill|capsule|dot|sensor|small|wearable|stick|chip', t): size = 'small'
    else: size = 'mid'
    return ht, size
rows = []; cnt = {}
for n in range(1, 387):
    k = 'INV%03d' % n
    if k not in D: rows.append({'row': n, 'heat_type': 'sealed (in combine, named only; private run)', 'lane': 'private', 'title': 'named only'}); cnt['private'] = cnt.get('private', 0) + 1; continue
    ht, size = cls(D[k][0] + ' ' + D[k][1])
    if ht == 'NAMED_ONLY':
        r = {'row': n, 'heat_type': 'named only (private run)', 'size': None, 'lane': 'private', 'closable_gap_pct': None}
    elif ht == 'none_or_low':
        r = {'row': n, 'heat_type': 'little waste heat', 'size': size, 'lane': 'gates as modes only (no recovery lane)', 'closable_gap_pct': 0.0}
    else:
        load = {'large': 'rack_40kW_ASSUMED', 'mid': 'laptop_0.15kW', 'small': 'small_device_0.1kW'}[size]
        g = [rs[f'{ht}_{c}']['net_pct_of_heat'][load] for c in ('worst', 'mid', 'best')]
        lane = ('recovery pays (sim mid)' if g[1] > 0 else ('recovery pays only in best case' if g[2] > 0 else 'recovery does not pay; heat-triggered capsule/gate modes only'))
        r = {'row': n, 'heat_type': ht, 'size': size, 'lane': lane, 'closable_gap_pct': {'worst': g[0], 'mid': g[1], 'best': g[2]}}
    r.update({'title': D[k][0][:90] if ht != 'NAMED_ONLY' else 'named only', 'modes': ['#379 heat gate', '#379 field/light/strain gate', '#381 new-magnetism gate', '#380 rooms (where data/light moves)'],
              'label': 'keyword class + sim (ASSUMED); needs bench'})
    rows.append(r); cnt[r['lane']] = cnt.get(r['lane'], 0) + 1
json.dump({'n_rows': len(rows), 'lane_counts': cnt, 'rows': rows}, open('HEAT-ALL-ROWS-.json', 'w'), indent=1)
print(len(rows), cnt, sum(1 for r in rows if r.get('status')))
