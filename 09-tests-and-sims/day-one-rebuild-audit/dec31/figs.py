import re
T='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
for n in range(1,62):
    raw=open(T+f'{n:02d}.txt',errors='ignore').read()
    txt=re.sub(r'\s+',' ',raw)
    figs=[]; seen=set()
    for m in re.finditer(r'\bFIG(?:URE)?S?\.?\s*([0-9]{1,3}[A-Z]{0,2})\s*(?:\u2014|\u2013|-|:)?\s+(?:is|are|shows|show|illustrates)?\s*(.{10,150}?)(?=\sFIG(?:URE)?S?\.?\s*[0-9]|\s\[\d{4}\]|$)', txt):
        key=m.group(1)
        # only treat as caption if followed by dash or verb
        seg=txt[m.start():m.start()+14]
        if key in seen: continue
        seen.add(key)
        figs.append(f"{key}: {m.group(2)[:105]}")
    print(f"=== {n:02d} figure entries {len(figs)}")
    for f in figs[:26]: print('   ', f)
