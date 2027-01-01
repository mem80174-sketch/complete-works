import json,re,collections,glob,os
B='/workspace/legal/day-one-rebuild-2026-12-29/'
W=[json.loads(l) for l in open(B+'WORDS-COMPLETE.jsonl')]
corpus=''
for p in glob.glob(B+'dossiers/*')+glob.glob(B+'private/*')+[B+'REGISTER.csv',B+'NEW-CANDIDATES.md',B+'MESSAGE-MAP.csv']:
    try: corpus+=open(p,errors='ignore').read().lower()+'\n'
    except: pass
print('corpus chars',len(corpus))
stop=set('the a an and or but to of in on for with is it that this i you my me we they the owner she be are was were have has had do does did not no yes so if as at by from all can will would could should just like what when then there their them your our its im dont thats let get got go also any more some one two about into out up down over than too very much many been being which who how why here now only even still well way make made see said say know think want need please thank thanks lol ok okay yeah yea oh wow cool'.split)
cnt=collections.Counter(); where=collections.defaultdict(list)
for i,w in enumerate(W):
    if i==2633: continue
    for tok in re.findall(r"[a-z][a-z\-]{3,}", w['text'].lower()):
        if tok in stop: continue
        cnt[tok]+=1
        if len(where[tok])<6: where[tok].append(w['id'])
missing=[]
for tok,c in cnt.items():
    if tok not in corpus and tok.rstrip('s') not in corpus:
        missing.append((c,tok,where[tok]))
missing.sort(reverse=True)
print('distinct tokens',len(cnt),'not in dossiers/register/map',len(missing))
with open('vocab-missing.txt','w') as f:
    for c,tok,ids in missing: f.write(f"{c} {tok} {' '.join(ids)}\n")
