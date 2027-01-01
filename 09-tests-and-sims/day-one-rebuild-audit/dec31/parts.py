import re
T='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
for n in range(1,62):
    L=open(T+f'{n:02d}.txt',errors='ignore').read().splitlines()
    hs=[]
    for i,l in enumerate(L,1):
        s=re.sub(r'\s+',' ',l.strip())
        if re.match(r'^(PART|Part)\s+([IVXLC]+|\d+|[A-Z])\b', s) or re.match(r'^(MODULE|Module|SECTION|Section)\s+\d', s):
            hs.append(f"{i}:{s[:120]}")
    if hs:
        print(f"=== {n:02d} ({len(hs)})")
        for h in hs[:40]: print('   ', h)
