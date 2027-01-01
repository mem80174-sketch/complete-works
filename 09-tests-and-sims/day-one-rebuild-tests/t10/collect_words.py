import csv, json, re, os, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
R='/workspace/legal/day-one-rebuild-2026-12-29/'
rows=list(csv.DictReader(open(R+'MESSAGE-MAP.csv')))
W=[json.loads(l) for l in open(R+'WORDS-COMPLETE.jsonl')]
assert len(W)==len(rows)
def tags(r): return [int(m) for m in re.findall(r'(?:^|; )(\d+) ', r['invention'])]
sel={}
for i,r in enumerate(rows):
    if 43 in tags(r): sel[i]='tagged'
for i in list(sel):
    for j in range(i-3,i+4):
        if 0<=j<len(rows) and j not in sel and rows[j]['time_pt'][:10]==rows[i]['time_pt'][:10]:
            sel[j]='session'
kw=re.compile(r'\batto|\bpico|femto|golden|giddens|fibonacci|\bfib\b|mobius|möbius|microscope|periscope|parascope|\bprobe|interferomet|entangle|quark|collider|echo|\btiming|\btimings|ceramic|strange metal|light knot|\bknot|prism|sub-?nano|nanomet|electron|invisible ink|projector', re.I)
for i,w in enumerate(W):
    if i not in sel and kw.search(w.get('text') or ''): sel[i]='keyword'
for i in range(5500,5830):
    if i not in sel and rows[i]['category'] in ('invention idea','design change/fix'): sel[i]='dec7-9 additions'
ids={r['id']:i for i,r in enumerate(rows)}
for m in re.findall(r't\d+u', open(R+'dossiers/043-probe-stack-and-golden-ratio-timing.md').read()):
    if m in ids and ids[m] not in sel: sel[ids[m]]='dossier'
out=[dict(row=i,id=rows[i]['id'],time=rows[i]['time_pt'],kind=rows[i]['kind'],cat=rows[i]['category'],inv=rows[i]['invention'],why=sel[i],text=W[i].get('text') or '') for i in sorted(sel)]
json.dump(out,open('private/words_raw.json','w'))
print(len(out), collections.Counter(o['why'] for o in out))
print(collections.Counter(o['kind'] for o in out))
