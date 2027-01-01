import re
T='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
for n in range(1,62):
    L=open(T+f'{n:02d}.txt',errors='ignore').read().splitlines()
    figs=[]
    for i,l in enumerate(L,1):
        if re.search(r'\bFIG(?:URE)?\.?\s*\d', l, re.I) and re.search(r'\bis a\b|\bshows\b|\billustrat', l, re.I):
            s=re.sub(r'\s+',' ',l.strip())
            figs.append(s[:150])
    parts=[]
    for i,l in enumerate(L,1):
        s=l.strip()
        if re.match(r'^(PART|Part)\s+[IVX0-9A-Z]', s) or re.match(r'^MODULE\s', s):
            parts.append(re.sub(r'\s+',' ',s)[:120])
    print(f'=== {n:02d} figs {len(figs)} parts {len(parts)}')
    for p in parts[:12]:
        print('  P', p)
    for f in figs[:8]:
        print('  F', f)
