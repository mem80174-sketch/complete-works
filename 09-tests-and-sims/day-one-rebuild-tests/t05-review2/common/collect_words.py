
import csv, json, re, os
B="/workspace/legal/day-one-rebuild-2026-12-29"
H=os.path.dirname(os.path.abspath(__file__))
rows=list(csv.DictReader(open(B+"/MESSAGE-MAP.csv")))
W=[json.loads(l) for l in open(B+"/WORDS-COMPLETE.jsonl")]
T={"111":"111 Hybrid battery","021":"21 Heat-activated","116":"116 Super-battery","126":"126 New fuel"}
kw=re.compile(r'capacitor|supercap|super cap|split cell|hybrid (store|batter)|batter|fuel cell|bloom|waste heat|excess heat|heat (to|into) (electric|power|energy)|thermoelectric|pn.?9c|\b379\b|\b383\b|stores? to fund|energy storage', re.I)
sel={}
for i,r in enumerate(rows):
    inv=r['invention']
    for k,t in T.items():
        if re.search(r'(^|;\s*)'+re.escape(t), inv): sel.setdefault(i,set()).add('tag'+k)
    if kw.search(W[i].get('text') or ''): sel.setdefault(i,set()).add('kw')
core=[i for i,s in sel.items() if 'tag111' in s or 'tag021' in s]
for i in core:
    for j in range(max(0,i-2), min(len(rows),i+3)):
        if W[j]['time_pt'][:10]==W[i]['time_pt'][:10]: sel.setdefault(j,set()).add('near')
out=[]
for i in sorted(sel):
    r=rows[i]; w=W[i]
    out.append(dict(row=i,id=w['id'],time=w['time_pt'],kind=w.get('kind'),cat=r['category'],inv=r['invention'],note=r['note'],why=sorted(sel[i]),text=w.get('text') or '',card=w.get('card') or w.get('question') or ''))
json.dump(out,open(os.path.join(H,'..','private','words_raw.json'),'w'))
from collections import Counter
print(len(out), Counter(x for o in out for x in o['why']))
print(Counter(o['cat'] for o in out).most_common(15))
print(set(k for w in W[4000:4100] for k in w))
