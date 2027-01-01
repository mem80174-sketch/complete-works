import csv,collections
rows=list(csv.DictReader(open('/workspace/legal/day-one-rebuild-2026-12-29/MESSAGE-MAP.csv')))
print(len(rows))
print(collections.Counter(r['category'] for r in rows).most_common(40))
print(collections.Counter(r['reviewed'] for r in rows).most_common(10))
inv=collections.Counter()
for r in rows:
    for x in r['invention'].split(';'):
        inv[x.strip()]+=1
print(len(inv))
for k,v in sorted(inv.items(), key=lambda kv: kv[0]): print(v, k[:110])
