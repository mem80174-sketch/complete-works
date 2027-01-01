#!/usr/bin/env python3
"""List recorded partners of each finished-batch invention with how the batch treated them (for hand review)."""
import csv, os, re, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lookup
from aliases import compile_aliases
HERE = os.path.dirname(os.path.abspath(__file__))
T = os.path.dirname(HERE)
items, links = lookup.load()
P = compile_aliases()
partners = collections.defaultdict(lambda: collections.defaultdict(set))
srcs = collections.defaultdict(set)
for l in links:
    if l['link_type'] in lookup.RECORDED:
        partners[l['item']][l['partner']].add(l['link_type'])
        srcs[(l['item'], l['partner'])].add(l['source'][:90])
levers = set(x[0] for x in json.load(open(HERE + '/levers.json'))['levers'])

def mentions(text):
    return set(d for d, a, p in P if p.search(text))

BATCH = {
 't01-review': ['013', '022'],
 't02': ['001', '002', '003', '004', '005', '006', '007'],
 't03': ['102', '103', '104'],
 't04': ['016', '034'],
 't06': ['023', '112', '126'],
}
def screen(batch):
    st = collections.defaultdict(dict)
    if batch == 't03':
        for f in ['t03/common/combination-screen.csv', 't03/private/combination-screen-private.csv']:
            for r in csv.DictReader(open(os.path.join(T, f))):
                k = lookup.key_of(items, r['n'], r['name'])
                for inv in BATCH['t03']: st[inv][k] = (r['screened'], r['reason'])
    elif batch == 't04':
        for r in csv.DictReader(open(os.path.join(T, 't04/common/combination-screen.csv'))):
            k = lookup.key_of(items, r['n'], r['name'])
            for inv, key in (('016', 'GEM'), ('034', 'interconnect')):
                s = 'in' if r['status'] == 'screened in' and r['applies_to'] in (key, 'both') else 'out'
                st[inv][k] = (s, r['reason'] + ' || ' + r['where_used'])
    elif batch == 't06':
        for r in csv.DictReader(open(os.path.join(T, 't06/common/combination-screen.csv'))):
            k = lookup.key_of(items, r['n'], r['title'])
            for inv in BATCH['t06']:
                v = r['for_' + inv]
                st[inv][k] = ('in' if v.startswith('in') else ('self' if v.startswith('self') else 'out'), v)
    return st

def texts(batch, inv):
    out = []
    b = os.path.join(T, batch)
    for root, ds, fs in os.walk(b):
        if 'rerun-original' in root or '/src' in root: continue
        for f in fs:
            if f.endswith(('.md', '.csv', '.json')) and 'inputs' not in f:
                p = os.path.join(root, f)
                out.append((os.path.relpath(p, T), open(p, encoding='utf-8', errors='replace').read()))
    return out

rows = []
for batch, invs in BATCH.items():
    st = screen(batch)
    tx = []
    for path, txt in texts(batch, None):
        for line in txt.splitlines():
            tx.append((path.split('/')[-1], line.strip()[:150], mentions(line)))
    for inv in invs:
        cand = dict(partners[inv])
        for lv in levers:
            if lv != inv and lv in items or lv.startswith('LEVER'):
                cand.setdefault(lv, set()).add('standing_lever')
        for p, types in sorted(cand.items()):
            if p == inv: continue
            s, why = st.get(inv, {}).get(p, ('', ''))
            # text evidence: lines in batch files naming the partner
            hits = []
            for path, line, ms in tx:
                if p in ms:
                    hits.append(path + ': ' + line)
            rows.append(dict(batch=batch, inv=inv, partner=p, types=','.join(sorted(types)), screen=s, why=why[:200], hits=len(hits), hit=' || '.join(hits[:3])[:400], src=' | '.join(sorted(srcs[(inv, p)]))[:200]))
with open(os.path.join(HERE, 'private', '_owed_candidates.json'), 'w') as fh:
    json.dump(rows, fh, indent=0)
print(len(rows), collections.Counter((r['batch'], r['screen']) for r in rows))
