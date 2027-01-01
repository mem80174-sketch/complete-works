import csv,collections,json,re
W=[json.loads(l) for l in open('/workspace/legal/day-one-rebuild-2026-12-29/WORDS-COMPLETE.jsonl')]
M={r['row']:r for r in csv.DictReader(open('/workspace/legal/day-one-rebuild-2026-12-29/MESSAGE-MAP.csv'))}
print('map rows', len(M), 'words rows', len(W))
mism=0
for i,w in enumerate(W):
    m=M.get(str(i))
    if not m or m['id']!=w['id']: mism+=1
print('id mismatches', mism)
pat=re.compile(r"\b(invent\w*|new idea|another idea|idea for|my idea|what if|could we|we could|design for|concept)\b", re.I)
hits=[]
for i,w in enumerate(W):
    if i==2633: continue
    if w['kind']!='message': continue
    if pat.search(w['text']):
        m=M[str(i)]
        hits.append((i,w['id'],m['category'],m['invention'][:50],m['note'][:40],w['text'].replace('\n',' ')[:220]))
print('hits',len(hits))
with open('sweep.txt','w') as f:
    for h in hits: f.write(' | '.join(map(str,h))+'\n')
