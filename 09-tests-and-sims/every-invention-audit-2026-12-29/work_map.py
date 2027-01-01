
import json,re,collections,os
D='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
hits=collections.defaultdict(set)
for i in range(1,62):
    t=open(D+f'{i:02d}.txt',errors='replace').read()
    for m in re.finditer(r'(?:#|row |Row |item |INV0*)(\d{1,3})\b', t):
        n=int(m.group(1))
        if 1<=n<=453: hits[n].add(i)
    c=len(re.findall(r'#\d{1,3}\b',t))
    if c>5: print(i,c)
best=json.load(open('/workspace/legal/every-invention-audit-2026-12-29/work_master1.json'))
bylab=collections.Counter()
refs=collections.Counter()
have=0
for n,(i,c) in best.items():
    allt=' '.join(c)
    r=set(re.findall(r'PPA-FS-[A-G]|PPA-\d+[A-D]?|PN-\d+[A-Z0-9]*|64/2\d\d,\d{3}|MYSTERIUM-[A-Z0-9-]+|HX6-\w+|FS-[A-G]',allt))
    if r: have+=1
    for x in r: refs[x]+=1
print('master rows with ref',have,'filings mention #',len(hits))
print(refs.most_common(50))
