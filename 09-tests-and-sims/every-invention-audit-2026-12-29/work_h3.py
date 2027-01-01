
import re, sys
D='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
for n in map(int, sys.argv[1:]):
    L=open(D+f'{n:02d}.txt',encoding='utf-8',errors='replace').read().split('\n')
    print('=====',n, ' '.join(l.strip() for l in L[:12] if l.strip())[:900])
    seen=set()
    for i,l in enumerate(L):
        s=l.strip()
        if re.match(r'^\d+(\.\d+)?[A-Z]?\.?\s+[A-Z0-9][A-Z0-9 ,:/&\-()\'’]{15,}', s) or re.match(r'^(PART|PILLAR|Pillar|MODULE|Module)\s', s):
            k=s[:40]
            if k in seen: continue
            seen.add(k)
            print(f'  {i+1}: {s[:150]}')
            if len(seen)>60: break
