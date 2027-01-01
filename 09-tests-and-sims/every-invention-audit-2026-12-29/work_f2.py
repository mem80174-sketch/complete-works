
import json,sys,re
d=json.load(open('/workspace/legal/filings-rigor-review-2026-12-28/work/rows.json'))
a,b=int(sys.argv[1]),int(sys.argv[2]); L=int(sys.argv[3]) if len(sys.argv)>3 else 500
sh=lambda s: str(s).replace('/workspace/legal/filings-rigor-review-2026-12-28/work/txt/','T/').replace('/workspace/legal/09-new-ideas/','N/').replace('/workspace/legal/','L/')
for r in d[a-1:b]:
    print(f"#{r['i']} {r['rigor']} T: {sh(r['test'])[:L]}")
    print(f"   E: {sh(r['evidence'])[:300]}")
    print(f"   C: {sh(r['claims'])[:220]} | S: {sh(r['suffNote'])[:220]}")
