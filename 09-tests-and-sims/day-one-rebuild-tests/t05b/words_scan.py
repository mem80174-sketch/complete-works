import csv, json, re, sys
R='/workspace/legal/day-one-rebuild-2026-12-29/'
rows=[json.loads(x) for x in open(R+'WORDS-COMPLETE.jsonl')]
mm=list(csv.DictReader(open(R+'MESSAGE-MAP.csv')))
sib=['116','115','111','126','117','118','120','107','110','108','66','21','102','104','78','91','103']
sel={}
for r in mm:
    tags=[t.strip().split(' ')[0] for t in r['invention'].split(';')]
    i=int(r['row'])
    hit=[t for t in tags if t in sib]
    if hit: sel[i]=hit
for i in list(range(8935,9045))+list(range(9605,9625)):
    sel.setdefault(i,['session'])
kw=re.compile(r'batter|fuel cell|alumin|ammonia|chlorin|supercharg|swap', re.I)
for i,r in enumerate(rows):
    if i not in sel and kw.search(r['text']) and mm[i]['category'] not in ('chat',):
        sel[i]=['keyword']
json.dump({str(k):v for k,v in sel.items()}, open('words_sel.json','w'))
import collections
c=collections.Counter(mm[i]['category'] for i in sel)
print(len(sel), c.most_common())
print(collections.Counter(t for v in sel.values() for t in v))
