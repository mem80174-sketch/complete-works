import json,re,glob,collections
B='/workspace/legal/day-one-rebuild-2026-12-29/'
W=[json.loads(l) for l in open(B+'WORDS-COMPLETE.jsonl')]
docs=''
for p in glob.glob(B+'dossiers/*')+glob.glob(B+'private/*')+[B+'REGISTER.csv',B+'NEW-CANDIDATES.md']:
    docs+=open(p,errors='ignore').read().lower()+'\n'
c=collections.Counter(); ids=collections.defaultdict(list)
for i,w in enumerate(W):
    if i==2633: continue
    t=re.sub(r'https?://\S+',' ',w['text'])
    for tok in re.findall(r"\b[A-Z][a-z]+[A-Z][A-Za-z]*\b|\b[A-Z]{4,}\b", t):
        c[tok]+=1
        if len(ids[tok])<4: ids[tok].append(w['id'])
miss=[(n,t) for t,n in c.items() if t.lower() not in docs]
miss.sort(reverse=True)
print(len(c), len(miss))
print(' | '.join(f"{t}:{n}:{','.join(ids[t][:2])}" for n,t in miss))
