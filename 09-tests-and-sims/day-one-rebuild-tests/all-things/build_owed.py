#!/usr/bin/env python3
"""Build COMBOS-OWED.csv from the candidate list plus hand-review decisions (REVIEW dict)."""
import csv, json, os, collections
os.umask(0o077)
HERE = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(HERE + '/private/_owed_candidates.json'))
items = {r['id']: r for r in csv.DictReader(open(HERE + '/ITEMS.csv'))}
exec(open(HERE + '/owed_review.py').read())   # defines REVIEW, SAME_BATCH, DROP
out = []
for r in rows:
    b, inv, p = r['batch'], r['inv'], r['partner']
    if p in SAME_BATCH.get(b, []) and inv in SAME_BATCH.get(b, []):
        continue
    key = (b, inv, p)
    if key in DROP or (b, '*', p) in DROP: continue
    types = r['types'].split(',')
    strong = any(t in types for t in ('works_with', 'his_message'))
    lever = 'standing_lever' in types
    if not strong and not lever and key not in REVIEW:
        continue   # message-map tag only: kept out unless hand review confirmed it
    dec = REVIEW.get(key)
    if dec is None:
        dec = AUTO(r)
    if dec is None or dec[0] == 'modeled':
        continue
    status, why = dec
    pname = items.get(p, {}).get('name', p)
    if items.get(p, {}).get('weapon_excluded') == 'yes':
        pname = items[p]['name']
    direction = 'partner adds to this invention'
    src = r['src'] or ('standing lever' if lever else '')
    out.append(dict(batch=b, invention=inv, invention_name=items[inv]['name'], partner=p, partner_name=pname,
                    direction=direction, status=status, why_relevant=why, evidence=','.join(types), source=src,
                    batch_screen=(r['screen'] + ': ' + r['why'])[:220] if r['screen'] else ('mentioned in batch' if r['hits'] else 'not mentioned in batch')))
cols = ['batch', 'invention', 'invention_name', 'partner', 'partner_name', 'direction', 'status', 'why_relevant', 'evidence', 'source', 'batch_screen']
with open(HERE + '/COMBOS-OWED.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=cols); w.writeheader(); w.writerows(out)
print(len(out), collections.Counter(o['batch'] for o in out), collections.Counter(o['status'] for o in out))
