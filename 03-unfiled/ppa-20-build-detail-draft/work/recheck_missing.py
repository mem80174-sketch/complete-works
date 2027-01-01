import json,re,glob,collections
STOP=set('the and of a an to in for with or on by the owner it is as at from that this be are all any more than not use used uses using new plus incl via into each its also only one two three per could can may maybe whatever help like such other some them they then there these those when where which while will would your yours just even kind kinda thing things stuff idea ideas words logged already said asked project pick picked rows row'.split)
def toks(s): return [w for w in re.findall(r'[a-z0-9]+',s.lower) if len(w)>3 and w not in STOP and not re.match(r't\d+u$',w)]
F={}
for f in glob.glob('filedtxt/*.txt'):
    F[f.split('/')[-1][:-4]]=re.findall(r'[a-z0-9]+',open(f).read.lower)
rows=json.load(open('audit-rows.json')); res=[]
for r in rows:
    if not r['score'].startswith('MISSING'): continue
    title=re.sub(r'\(t\d+u[^)]*\)','',r['title'])
    tw=list(dict.fromkeys(toks(title)))[:14]
    if len(tw)<3: continue
    best=(0,None)
    for name,w in F.items:
        pos=collections.defaultdict(list)
        for i,x in enumerate(w):
            if x in tw: pos[i//60].append(x)
        for b in pos:
            s=set(pos[b])|set(pos.get(b+1,[]))
            sc=len(s)/len(tw)
            if sc>best[0]: best=(sc,name)
    res.append(dict(row=r['row'],score=r['score'],where=r['where'],best=round(best[0],2),found_in=best[1],title=r['title'][:120]))
json.dump(res,open('MISSING-RECHECK.json','w'),indent=1)
c=collections.Counter
for x in res:
    band='likely disclosed (>=0.7)' if x['best']>=0.7 else 'maybe (0.5-0.7)' if x['best']>=0.5 else 'not found (<0.5)'
    c[(x['score'][:30],band)]+=1
for k,v in sorted(c.items): print(k,v)
