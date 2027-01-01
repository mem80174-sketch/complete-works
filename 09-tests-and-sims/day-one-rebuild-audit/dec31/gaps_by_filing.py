import csv,collections,re,json
B='/workspace/legal/day-one-rebuild-2026-12-29/audit/'
rows={r['gap_id']:r for r in csv.DictReader(open(B+'GAPS-ALL.csv'))}
for v in csv.DictReader(open(B+'GAPS-VERIFIED.csv')):
    g=rows.get(v['gap_id'])
    if g:
        g['verdict']=v['merged_verdict'] or v['verdict']
        g['importance']=v['merged_importance'] or v['importance']
        g['verified_note']=v['verified_note']
        g['was_verified']='yes'
out=collections.defaultdict(list)
for g in rows.values():
    cites=set(int(x) for x in re.findall(r'T/(\d\d)\.txt', g['citation']+' '+g['claim']+' '+g.get('verified_note','')))
    g['filings']=sorted(cites)
    for c in cites: out[c].append(g)
json.dump(list(rows.values()), open('gaps_merged.json','w'))
print('verdicts after merge', collections.Counter(g['verdict'] for g in rows.values()))
for n in range(1,62):
    gs=out.get(n,[])
    c=collections.Counter(g['verdict'] for g in gs)
    print(n, len(gs), dict(c))
none=[g['gap_id'] for g in rows.values() if not g['filings']]
print('gaps with no T/NN citation', len(none), none[:30])
