import re
T='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
for n in range(1,62):
    L=open(T+f'{n:02d}.txt',errors='ignore').read().splitlines()
    hs=[]
    for i,l in enumerate(L,1):
        s=l.strip()
        if not s or len(s)>120: continue
        if re.match(r'^(PART|Part)\s+[IVXLC0-9]+', s) or re.match(r'^\d+(\.\d+)*\.?\s+[A-Z][A-Za-z ,/&\-]{3,}$', s) or (s.isupper() and len(s)>8 and not s.startswith('FIG')) or re.match(r'^(SECTION|Section)\s+\d', s):
            if re.search(r'Page \d+$', s) or 'MYSTERIUM' in s or 'PROVISIONAL' in s: continue
            hs.append(f"{i}:{s[:80]}")
    print(f"=== {n:02d} ({len(hs)})")
    print(' || '.join(hs[:45]))
