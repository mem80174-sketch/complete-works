import csv, json, re, glob, collections, os
R='/workspace/legal/day-one-rebuild-2026-12-29/'
H=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(R+'MESSAGE-MAP.csv')))
W=[json.loads(l) for l in open(R+'WORDS-COMPLETE.jsonl')]
assert len(W)==len(rows)
N={40,128,39,41}
def tags(r):
    return [int(m) for m in re.findall(r'(?:^|; )(\d+) ', r['invention'])]
sel={}
for i,r in enumerate(rows):
    t=set(tags(r))
    if {40,128}&t: sel[i]='tagged'
    elif N&t: sel[i]='sibling'
for i in [k for k,v in sel.items() if v=='tagged']:
    for j in range(i-2,i+3):
        if 0<=j<len(rows) and j not in sel and rows[j]['time_pt'][:10]==rows[i]['time_pt'][:10]:
            sel[j]='session'
kw=re.compile(r'holo|hologram|monitor|display|\btv\b|television|projector|projection|screen|oled|static electric|retroreflect|voxel|volumetric|samsung|\blg\b|sony|asus|alienware|dell|imac|apple|voxon|looking glass|touchable|midair', re.I)
for i,w in enumerate(W):
    if i not in sel and kw.search(w.get('text') or ''):
        sel[i]='keyword'
kw2=re.compile(r'capsule|pixel|reverse prism|lightgate|holdgate|cleaner|stray|prism', re.I)
for i,w in enumerate(W):
    if i not in sel and kw2.search(w.get('text') or '') and rows[i]['category'] in ('invention idea','design change/fix'):
        sel[i]='earlier idea'
ids={r['id']:i for i,r in enumerate(rows)}
for m in ('','','','','','','','','',''):
    if m in ids and ids[m] not in sel: sel[ids[m]]='earlier idea'
for n in (40,128):
    f=glob.glob(R+'dossiers/%03d-*.md'%n)[0]
    for m in re.findall(r't\d+u', open(f).read()):
        if m in ids and ids[m] not in sel: sel[ids[m]]='dossier'
out=[]
for i in sorted(sel):
    r=rows[i]; w=W[i]
    out.append(dict(row=i,id=r['id'],time=r['time_pt'],kind=r['kind'],cat=r['category'],inv=r['invention'],note=r['note'],why=sel[i],text=w.get('text') or '', att=w.get('attachments') or []))
json.dump(out,open(H+'/private/words_raw.json','w'))
print(len(out), collections.Counter(o['why'] for o in out))
