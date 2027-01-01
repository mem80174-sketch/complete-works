
import json,sys
d=json.load(open('repo-path/legal/filings-rigor-review-2026-12-28/work/rows.json'))
sh=lambda s: str(s).replace('repo-path/legal/filings-rigor-review-2026-12-28/work/txt/','T/').replace('repo-path/legal/09-new-ideas/','N/').replace('repo-path/legal/','L/')
for n in map(int,sys.argv[1:]):
    r=d[n-1]
    print('#',n)
    for k in ['test','evidence','claims','suffNote','flags']:
        print(k,':',sh(r[k])[:1400])
