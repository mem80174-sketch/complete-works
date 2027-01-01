#!/usr/bin/env python3
import csv, json, os, sys, collections
os.umask(0o077)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from aliases import ALIAS
OUT = '/workspace/legal/day-one-rebuild-2026-12-29/tests/all-things'
st = json.load(open(OUT + '/private/_items_stage.json'))
cols = ['id', 'name', 'aliases', 'supplies', 'needs', 'private', 'source', 'kind', 'parent', 'mapped_dossier', 'weapon_excluded']
with open(OUT + '/ITEMS.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(cols)
    for i in st['items']:
        al = [a for a in i['aliases'].split('; ') if a]
        for a in ALIAS.get(i['id'], []):
            if a not in al: al.append(a)
        w.writerow([i['id'], i['name'], '; '.join(al), i['supplies'], i['needs'], i['private'], i['source'], i['kind'], i['parent'], i['mapped_dossier'], i['weapon_excluded']])
with open(OUT + '/private/ITEMS-PRIVATE.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['id', 'name', 'purpose', 'latest_design', 'source']); w.writeheader()
    for p in st['priv']: w.writerow(p)
print(len(st['items']), len(st['priv']), collections.Counter(i['kind'] for i in st['items']))
