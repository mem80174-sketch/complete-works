import csv, json, re, glob, collections
R='/workspace/legal/day-one-rebuild-2026-12-29/'
rows=list(csv.DictReader(open(R+'MESSAGE-MAP.csv')))
W=[json.loads(l) for l in open(R+'WORDS-COMPLETE.jsonl')]
assert len(W)==len(rows)
N={39,40,41,42}
def tags(r):
    return [int(m) for m in re.findall(r'(?:^|; )(\d+) ', r['invention'])]
sel={}
for i,r in enumerate(rows):
    if N & set(tags(r)): sel[i]='tagged'
for i in list(sel):
    for j in range(i-2,i+3):
        if 0<=j<len(rows) and j not in sel and rows[j]['time_pt'][:10]==rows[i]['time_pt'][:10]:
            sel[j]='session'
kw=re.compile(r'console|controller|cartridge|handheld|holster|gaming|gamer|levitat|hover|maglev|diamagnet|joystick|thumbstick|playstation|xbox|nintendo|video ?game|keyboard|ray ?trac', re.I)
for i,w in enumerate(W):
    if i not in sel and kw.search(w.get('text') or ''):
        sel[i]='keyword'
ids={r['id']:i for i,r in enumerate(rows)}
for n in (39,41):
    f=glob.glob(R+'dossiers/%03d-*.md'%n)[0]
    for m in re.findall(r't\d+u', open(f).read()):
        if m in ids and ids[m] not in sel: sel[ids[m]]='dossier'
out=[]
for i in sorted(sel):
    r=rows[i]; w=W[i]
    out.append(dict(row=i,id=r['id'],time=r['time_pt'],kind=r['kind'],cat=r['category'],inv=r['invention'],note=r['note'],why=sel[i],text=w.get('text') or '', wid=w['id']))
json.dump(out,open(R+'tests/t08/private/words_raw.json','w'))
print(len(out), collections.Counter(o['why'] for o in out))
print(collections.Counter(o['cat'] for o in out if o['why']=='tagged'))
print(sum(o['id']!=o['wid'] for o in out))
print(sum(len(o['text']) for o in out))
