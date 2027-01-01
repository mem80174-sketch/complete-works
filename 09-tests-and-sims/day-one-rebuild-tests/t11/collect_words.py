import csv, json, re, os, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R='/workspace/legal/day-one-rebuild-2026-12-29/'
rows=list(csv.DictReader(open(R+'MESSAGE-MAP.csv')))
W=[json.loads(l) for l in open(R+'WORDS-COMPLETE.jsonl')]
assert len(W)==len(rows)
def tags(r): return [int(m) for m in re.findall(r'(?:^|; )(\d+) ', r['invention'])]
sel={}
for i,r in enumerate(rows):
    t=tags(r)
    if 87 in t: sel[i]='tagged 087'
    elif 71 in t: sel[i]='tagged 071'
    elif 85 in t: sel[i]='sibling 085'
    elif 86 in t: sel[i]='sibling 086'
    elif 76 in t: sel[i]='sibling 076'
core=[i for i,v in sel.items() if v.startswith('tagged')]
for i in core:
    for j in range(i-3,i+4):
        if 0<=j<len(rows) and j not in sel and rows[i]['time_pt'][:10]==rows[j]['time_pt'][:10]:
            sel[j]='session'
kw=re.compile(r'wellspring|compute campus|power island|ppa-?4\b|sunreach|water reserve|drinking water|drink|desal|microb|bacteri|steril|decontam|hazmat|vacuum.{0,40}water|water.{0,40}vacuum|water storage|store water|water tank|clean water|fresh water|backup generator|pykrete|data ?cent', re.I)
for i,w in enumerate(W):
    if i not in sel and kw.search(w.get('text') or ''): sel[i]='keyword'
ids={r['id']:i for i,r in enumerate(rows)}
for f in ('dossiers/087-hazmat-handling-set-and-earthquake-water-reserve.md','dossiers/071-wellspring-3.md','dossiers/085-water-tunnel-network-321-367-368.md'):
    for m in re.findall(r't\d+u', open(R+f).read()):
        if m in ids and ids[m] not in sel: sel[ids[m]]='dossier'
out=[dict(row=i,id=rows[i]['id'],time=rows[i]['time_pt'],kind=rows[i]['kind'],cat=rows[i]['category'],inv=rows[i]['invention'],why=sel[i],text=W[i].get('text') or '') for i in sorted(sel)]
json.dump(out,open('private/words_raw.json','w'))
print(len(out), collections.Counter(o['why'] for o in out))
print(collections.Counter(o['cat'] for o in out))
