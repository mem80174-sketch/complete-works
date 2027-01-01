import csv,collections
B='/workspace/legal/day-one-rebuild-2026-12-29/'
F=list(csv.DictReader(open('/workspace/legal/filings-rigor-review-2026-12-28/FILINGS.csv')))
R=list(csv.DictReader(open(B+'REGISTER.csv')))
app2n={f['Application'].replace(',',''):int(f['#']) for f in F}
m=collections.defaultdict(list)
for r in R:
    for a in r['filings'].replace(' ','').split(';'):
        a=a.replace(',','')
        if a in app2n: m[app2n[a]].append(r['n']+' '+r['name'])
        elif a: m['?'+a].append(r['n'])
for n in range(1,62):
    print(n, '; '.join(m.get(n,[]))[:400])
print([k for k in m if isinstance(k,str)])
