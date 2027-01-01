#!/usr/bin/env python3
"""Add the knobs, materials and picks from the Step 4 registry (read only) to the staged items, mapped to dossiers."""
import csv, json, os, re, collections
os.umask(0o077)
B = '/workspace/legal/day-one-rebuild-2026-12-29'
OUT = B + '/tests/all-things'
stage = json.load(open(OUT + '/private/_items_stage.json'))
items = [i for i in stage['items'] if i['kind'] not in ('knob', 'material', 'pick')]
priv = stage['priv']
# merge duplicate 183
dup = [i for i in items if i['id'] == '183']
if len(dup) > 1:
    dup[0]['source'] = '; '.join(d['source'] for d in dup)
    items = [i for i in items if not (i['id'] == '183' and i is not dup[0])]
items = [i for i in items if not (i['parent'] == '183')]

cat = {x['id']: x for x in json.load(open('/workspace/legal/09-new-ideas/run-step4-all-against-all-/step4/OPEN-CATALOG-.json'))}
R = json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
serves = collections.Counter(v for x in R['sims'] for v in (x.get('serves') or []) if isinstance(v, str))
pref = lambda k: (re.match(r'[A-Za-z#]+', k).group(0) if re.match(r'[A-Za-z#]+', k) else k)

# dossier master-number map from REGISTER names
reg = {int(r['n']): r for r in csv.DictReader(open(B + '/REGISTER.csv'))}
mnum = collections.defaultdict(set)
for n, r in reg.items:
    for a, b in re.findall(r'#(\d+)(?:\s*to\s*#?(\d+))?', r['name']):
        a = int(a); b = int(b) if b else a
        if b - a < 40:
            for k in range(a, b + 1): mnum[k].add('%03d' % n)
    for k in re.findall(r'#(\d+)', r['name']): mnum[int(k)].add('%03d' % n)

# keyword map for dossier names
STOP = set('and the of for with to a in on or the my from by an at as is it its used other new'.split)
dnames = {}
for i in items:
    if i['kind'] == 'dossier':
        nm = re.sub(r'\(.*?\)|#.*$', '', i['name']).lower
        dnames[i['id']] = nm
KW = {
 '100': ['heliomesh', 'helios'], '016': ['gem'], '014': ['hyperid', 'hyper id'], '015': ['hyperid'],
 '046': ['syldrun'], '103': ['engine', 'raptor'], '013': ['fin block', 'fins', 'fin '], '011': ['crystal unit', 'crystal'],
 '010': ['super cable', 'superunit', 'super unit'], '009': ['h-tree', 'superlink'], '018': ['lightgate'],
 '020': ['chaos cooling'], '022': ['refilling', 'self-refill'], '021': ['split cell'], '111': ['hybrid battery', 'supercapacitor', 'capacitor'],
 '116': ['super-battery', 'super battery'], '126': ['fuel'], '112': ['interlocking', 'meteorite'],
 '060': ['spider factory'], '061': ['giant spider', 'carrier'], '062': ['space spider'], '063': ['spider'],
 '085': ['water tunnel'], '096': ['tsunami'], '097': ['hurricane'], '076': ['dataplex'], '077': ['salt cooling'],
 '035': ['4 k', '4k'], '036': ['trapped-ion', 'trapped ion'], '037': ['photonic quantum'], '047': ['cuda'],
 '039': ['console'], '040': ['display'], '121': ['oil refinery'], '113': ['coal'], '114': ['steel'], '115': ['mineral'],
 '001': ['holdgate', 'twinpath'], '002': ['cone intake'], '003': ['multi-lane'], '006': ['control layer'],
 '033': ['roots', 'veins', 'flashpoint'], '023': ['ba seed', 'boron arsenide', 'tiny seed'], '034': ['three-tier'],
 '017': ['crystal hyperlink', 'hyperlink'], '008': ['color-coded', 'colour', 'color coded'], '024': ['four-mode', 'memory pool'],
 '088': ['gyro'], '091': ['sea-salt', 'sea salt'], '094': ['cargo hull'], '105': ['catcher'], '102': ['rocket feed'],
 '104': ['ground version'], '068': ['starhitch', 'lifehaven'], '069': ['pykrete'], '071': ['wellspring'], '072': ['sunreach'],
 '073': ['swiftforge'], '026': ['ai vision'], '043': ['probe'], '045': ['prism-face', 'prism face'], '028': ['overflow'],
 '119': ['basalt'], '120': ['hexformer'], '122': ['ceramic'], '124': ['radiation shield'], '127': ['nuclear'],
 '136': ['farm', 'food'], '078': ['waste-to-energy', 'waste to energy'], '158': ['making cascade', 'cascade'],
}
def map_knob(kid, txt, co):
    votes = collections.Counter
    for c in co:
        m = re.match(r'#(\d+)', c)
        if m:
            for d in mnum.get(int(m.group(1)),): votes[d] += 2
        m = re.match(r'INV(\d+)$', c)
        if m:
            for d in mnum.get(int(m.group(1)),): votes[d] += 2
    for m in re.findall(r'#(\d+)', txt):
        for d in mnum.get(int(m),): votes[d] += 2
    # message ids named in the label -> MESSAGE-MAP invention tags
    for mid in set(re.findall(r'\bt\d{1,5}u\b', txt + ' ' + kid)):
        for d in msg2dos.get(mid,):
            votes[d] += 2
    low = txt.lower
    for d, kws in KW.items:
        for kw in kws:
            if kw in low: votes[d] += 1
    for d, nm in dnames.items:
        if len(nm) > 6 and nm in low: votes[d] += 3
    if not votes: return '', 'unmapped'
    best = votes.most_common(3)
    return best[0][0], '; '.join('%s(%d)' % b for b in best)

SUPPLY = {
 'heat': r'cool|heat|thermal|fin\b|radiat|cryo|\b4 k\b|temperature|refriger|steam',
 'power': r'power|batter|energy|fuel|electric|solar|generator|capacitor|grid|nuclear|fusion|engine|turbine|charg',
 'compute': r'comput|processor|\bcpu|\bgpu|chip|memory|qubit|quantum|logic|tensor|number format|software|cuda|brain|\bai\b',
 'links': r'link|cable|interconnect|optical|light|lane|path|signal|wireless|prism|carrier|fiber|fibre|relay|beam',
 'structure': r'structur|hull|frame|panel|wall|building|dome|joint|interlock|latch|mount|housing|enclosure|rack|truss|rebar|concrete',
 'material': r'material|\bmat\b|mats\b|gel|ceramic|crystal|boron|diamond|film|coating|alloy|basalt|pykrete|media|semiconductor|superconductor|conductor',
 'control': r'control|schedul|firmware|syldrun|timing|route|routing|manage',
 'security': r'secur|tamper|vault|encrypt|protect|shield|backup|observer|admission|seal',
 'sensing': r'sens|detect|vision|camera|probe|scan|imaging|night-vision',
 'motion': r'robot|spider|vehicle|ship|rocket|propuls|pod|carrier|fleet|driv|wheel|levitat|gyro|flight|fly',
 'making': r'making|manufactur|growth|grow|fabricat|process|recipe|thinning|cascade|deposition',
 'water': r'water|desalin|tunnel|sea|ocean|pipe',
 'reuse': r'reuse|recaptur|recover|recycl|regenerat|heal|self-repair|repair|waste',
}
NEED = {
 'power': r'power|electric|batter|supply|charg',
 'cooling': r'cool|heat remov|thermal',
 'control': r'control|syldrun|firmware|schedul',
 'material': r'material|gel|crystal|coating|film',
 'links': r'link|cable|interconnect|optical',
 'structure': r'mount|frame|housing|enclosure|support',
}
def tags(text, table):
    t = text.lower
    return '; '.join(k for k, p in table.items if re.search(p, t))

def section(txt, head):
    m = re.search(r'^## ' + re.escape(head) + r'.*?$\n(.*?)(?=^## |\Z)', txt, re.S | re.M)
    return m.group(1).strip if m else ''

def tags_s(t): return tags(t, SUPPLY)

import csv as _c
msg2dos = collections.defaultdict(set)
for r in _c.DictReader(open(B + '/MESSAGE-MAP.csv')):
    for part in r['invention'].split(';'):
        m = re.match(r'\s*(\d{1,3}) ', part)
        if m and 1 <= int(m.group(1)) <= 187: msg2dos[r['id']].add('%03d' % int(m.group(1)))

co_of = collections.defaultdict(set)
for s in R['sims']:
    sv = [v for v in (s.get('serves') or []) if isinstance(v, str)]
    for v in sv: co_of[v].update(x for x in sv if x != v)

MATP = {'MAT', 'S2', 'ACC'}
added = collections.Counter; unmapped = []
priv_ids = set(i['id'] for i in items if i['private'] == 'yes')
for k in sorted(serves):
    if k in cat:
        c = cat[k]; origin = c['origin']; txt = c['txt']
    else:
        c = None; origin = ''; txt = ''
    p = pref(k)
    kind = None
    if k.startswith('PICK') or k.startswith('pick') or k.startswith('PK'):
        kind = 'pick'
    elif p in MATP and c:
        kind = 'material'
    elif c and p not in ('INV', 'PUB', 'CHOICE', 'SEAL', 'PORT', 'Q', 'EN') and not origin.upper.startswith('PUBLIC'):
        if p.startswith('H') or p in ('EXP', 'IMP', 'STAND', 'HB', 'HA', 'HS', 'HD', 'HC', 'HV'):
            kind = 'knob'
    if not kind: continue
    if c is None:
        # pick keys not in catalog: label from the sims that serve them
        fn = [s.get('function') or s['id'] for s in R['sims'] if k in (s.get('serves') or [])]
        txt = 'pick key served by ' + ', '.join(fn[:3])
        origin = 'registry serves'
    sealed = bool(re.search(r'sealed|named only|trade secret|private pointer', (txt + ' ' + origin).lower))
    d, how = map_knob(k, txt, co_of[k])
    if not d: unmapped.append(k)
    is_priv = sealed or d in priv_ids
    label = re.sub(r'\s+', ' ', txt).strip
    label = label.replace('\u2014', ',').replace('\u2013', '-')
    name = label[:150] if not is_priv else (k + ' (private, see private/ITEMS-PRIVATE.csv)')
    row = dict(id=k, name=name, aliases='', supplies=tags_s(label) if not is_priv else '', needs='',
               private='yes' if is_priv else 'no', source='STEP4-SIM-LIBRARY/REGISTRY.json serves; label from run-step4-all-against-all- OPEN-CATALOG (%s)' % origin[:40] if c else 'STEP4-SIM-LIBRARY/REGISTRY.json serves',
               kind=kind, parent=d, weapon_excluded='no', mapped_dossier=d, map_votes=how)
    if is_priv:
        priv.append(dict(id=k, name=k, purpose='', latest_design=label[:500], source=row['source']))
    items.append(row); added[kind] += 1

json.dump(dict(items=items, priv=priv), open(OUT + '/private/_items_stage.json', 'w'), indent=0)
print(added, 'unmapped', len(unmapped), unmapped[:30])
print('total', len(items), collections.Counter(i['kind'] for i in items))
