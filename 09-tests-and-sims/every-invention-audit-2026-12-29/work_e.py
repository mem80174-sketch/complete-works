
import json,sys
d=json.load(open('/workspace/legal/filings-rigor-review-2026-12-28/work/rows.json'))
sh=lambda s: str(s).replace('/workspace/legal/filings-rigor-review-2026-12-28/work/txt/','T/').replace('/workspace/legal/09-new-ideas/','N/').replace('/workspace/legal/','L/')
for n in map(int,sys.argv[1:]):
    r=d[n-1]
    print('#',n)
    for k in ['test','evidence','claims','suffNote','flags']:
        print(k,':',sh(r[k])[:1400])
