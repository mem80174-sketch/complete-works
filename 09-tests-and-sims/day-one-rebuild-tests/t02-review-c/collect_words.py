import csv, json, re, glob, collections, os
os.umask(0o077)
R='/workspace/legal/day-one-rebuild-2026-12-29/'
D=R+'tests/t02-review-c/'
rows=list(csv.DictReader(open(R+'MESSAGE-MAP.csv')))
W=[json.loads(l) for l in open(R+'WORDS-COMPLETE.jsonl')]
assert len(rows)==len(W)
def tags(r): return [int(m) for m in re.findall(r'(?:^|; )(\d+) ', r['invention'])]
CORE={6,7}; SIB={1,2,3,4,5,8,9,10,18,27,28,46}
sel={}
for i,r in enumerate(rows):
    t=set(tags(r))
    if CORE&t: sel[i]='tagged'
    elif SIB&t: sel[i]='sibling'
for i in list(sel):
    if sel[i]!='tagged': continue
    for j in range(i-4,i+5):
        if 0<=j<len(rows) and j not in sel and rows[j]['time_pt'][:10]==rows[i]['time_pt'][:10]:
            sel[j]='session'
kw=re.compile(r'control layer|throttle|clock|traffic|lane|observer|brains?\b|vending|vendor machine|serdes|\badc\b|\bdac\b|jitter|regulator|gear|enclosure|container|flood|submerg|capsule|encas|gravity|aqueduct|water.?wheel|turbine|hexagon|sphere|warehouse|factory|immersion|drain|seal|rack', re.I)
for i,w in enumerate(W):
    if i not in sel and kw.search(w.get('text') or ''): sel[i]='keyword'
for i,r in enumerate(rows):
    if i not in sel and '2026-11-20'<=r['time_pt'][:10]<='2026-11-24': sel[i]='session'
ids={r['id']:i for i,r in enumerate(rows)}
for n in CORE:
    f=glob.glob(R+'dossiers/%03d-*.md'%n)[0]
    for m in re.findall(r't\d+u|card@\d+', open(f).read()):
        if m in ids and ids[m] not in sel: sel[ids[m]]='dossier'
out=[dict(row=i,id=rows[i]['id'],time=rows[i]['time_pt'],kind=rows[i]['kind'],cat=rows[i]['category'],inv=rows[i]['invention'],why=sel[i],text=W[i].get('text') or '',note=rows[i]['note']) for i in sorted(sel)]
json.dump(out,open(D+'private/words_raw.json','w'))
print(len(out), collections.Counter(o['why'] for o in out))
print(collections.Counter(o['cat'] for o in out if o['why']=='tagged'))
