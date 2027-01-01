import csv,collections
B='/workspace/legal/day-one-rebuild-2026-12-29/audit/'
for fn in ['GAPS-ALL.csv','GAPS-VERIFIED.csv']:
    rows=list(csv.DictReader(open(B+fn)))
    print('==',fn,len(rows), list(rows[0].keys()))
    print(collections.Counter(r['verdict'] for r in rows))
    print(collections.Counter(r['importance'] for r in rows))
    print(collections.Counter((r['verdict'],r['importance']) for r in rows))
