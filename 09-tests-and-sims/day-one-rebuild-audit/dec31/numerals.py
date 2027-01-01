import re, json, collections
T='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
res={}
for n in range(1,62):
    L=open(T+f'{n:02d}.txt',errors='ignore').read().splitlines()
    table={}
    for i,l in enumerate(L,1):
        s=l.strip()
        m=re.match(r'^[\-\u2022]?\s*(\d{2,5}[A-Za-z]?)\s*(?:\||:|\t|\s{2,}|\s-\s)\s*([A-Za-z][^|]{2,80})', s)
        if m:
            num=m.group(1); name=m.group(2).strip()
            # skip paragraph numbers like [0012]
            if s.startswith('['): continue
            table.setdefault(num, []).append((i, name[:70]))
    # numerals used in prose with a preceding word: "widget 123" or "(123)"
    prose=collections.defaultdict(list)
    for i,l in enumerate(L,1):
        for m in re.finditer(r'\b([A-Za-z][A-Za-z\-]+)\s+\(?(\d{2,5}[A-Za-z]?)\)?(?=[\s,.;:)])', l):
            prose[m.group(2)].append((i, m.group(1).lower()))
    res[n]=dict(table_count=len(table), table={k:v[:3] for k,v in table.items()})
    # conflicts: same numeral, different leading names in table
    conf=[]
    for k,v in table.items():
        names=set(re.sub(r'[^a-z ]','',x[1].lower()).strip()[:25] for x in v)
        if len(names)>1:
            conf.append((k, v[:4]))
    res[n]['conflicts']=conf
    notab=[k for k in prose if k not in table and len(k)>=3]
    res[n]['prose_not_in_table']=len(notab)
    res[n]['prose_not_in_table_examples']=sorted(notab)[:12]
json.dump(res, open('numerals.json','w'))
for n in range(1,62):
    r=res[n]
    print(f"{n:02d} table numerals {r['table_count']:4d} | conflicting names {len(r['conflicts']):3d} | prose numerals not in table {r['prose_not_in_table']:4d}")
