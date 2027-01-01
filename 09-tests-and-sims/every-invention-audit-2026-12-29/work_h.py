
import re, os, sys, json
D='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
for n in map(int, sys.argv[1:]):
    L=open(D+f'{n:02d}.txt',encoding='utf-8',errors='replace').read().split('\n')
    print('=====',n, ' '.join(l.strip() for l in L[:15] if l.strip())[:700])
    seen=set(); cnt=0
    for i,l in enumerate(L):
        s=l.strip()
        m=re.match(r'^(\d+(\.\d+)*[A-Za-z]?\.?\s+)?(Standalone |STANDALONE )?(PART|PILLAR|INVENTION)\s+([IVXL]+(-[A-Z])?|\d+)\b', s)
        if m and len(s)<220:
            key=m.group(5)
            if key in seen: continue
            seen.add(key)
            nxt=' '.join(x.strip() for x in L[i:i+3])
            print(f'  {i+1}: {nxt[:230]}')
