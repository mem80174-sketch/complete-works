import csv,collections,json
rows=list(csv.DictReader(open('/workspace/legal/day-one-rebuild-2026-12-29/MESSAGE-MAP.csv')))
blank=[r for r in rows if not r['invention'].strip()]
print('blank invention', len(blank), collections.Counter(r['category'] for r in blank))
notes=collections.Counter(r['note'][:60] for r in rows if r['note'])
print('rows with notes', sum(1 for r in rows if r['note']))
for k,v in notes.most_common(60): print(v, k)
# invention-idea rows whose tag is not a register number
for r in rows:
    if r['category']=='invention idea':
        pass
ii=[r for r in rows if r['category']=='invention idea']
print(collections.Counter(r['invention'][:40] for r in ii).most_common(80))
