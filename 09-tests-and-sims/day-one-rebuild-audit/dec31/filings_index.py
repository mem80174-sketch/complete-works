import csv,os
rows=list(csv.DictReader(open('/workspace/legal/filings-rigor-review-2026-12-28/FILINGS.csv')))
T='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
for r in rows:
    n=int(r['#'])
    p=T+f'{n:02d}.txt'
    txt=open(p,errors='ignore').read()
    first=' '.join(l.strip() for l in txt.splitlines() if l.strip())[:110]
    print(n, r['Application'], r['Filing date'], '|', r['Plain-English name'][:120], '| lines', txt.count('\n'), '| rigor', r['Test rigor'], '|', first)
