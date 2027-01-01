import re, json, glob, math, os, collections
from coverage import APP, STOP, norm
INFORMAL=set(map(norm,"""etcetera well don iirc tho hey seems gett say lol whatever try add step plac hav both above everyone mess makes sense possib maybe idk kinda gonna wanna thing ones part also need needs way""".split()))
def toks(s): return [t for t in (norm(w) for w in re.findall(r"[A-Za-z][A-Za-z\-]{2,}",s) if w.lower() not in STOP) if t not in INFORMAL and len(t)>2]
sents=[]
for f in sorted(glob.glob('filed-text/*.txt')):
    app=os.path.basename(f)[:-4]
    txt=re.sub(r'\s+',' ',open(f).read())
    ss=re.split(r'(?<=[.;])\s+(?=[A-Z\[(0-9])',txt)
    for i,s in enumerate(ss):
        win=' '.join(ss[i:i+2])
        sents.append((app,win[:700],set(toks(win))))
N=len(sents); df=collections.Counter()
for _,_,ts in sents:
    for t in ts: df[t]+=1
def idf(t): return math.log((N+1)/(df.get(t,0)+0.5))
def match(q_text, apps=None, k=3):
    q=list(dict.fromkeys(toks(q_text)))[:30]
    if not q: return None
    present=[t for t in q if df.get(t,0)>0]
    absent=[t for t in q if df.get(t,0)==0]
    # keep the 10 most distinctive present terms, plus up to 2 absent terms (missing concepts)
    q=sorted(present,key=lambda t:-idf(t))[:10]+absent[:2]
    tot=sum(min(idf(t),8) for t in q)
    sc=[]
    for app,txt,ts in sents:
        if apps and app not in apps: continue
        s=sum(min(idf(t),8) for t in q if t in ts)
        if s>0: sc.append((s,app,txt,ts))
    sc.sort(key=lambda x:-x[0])
    res=[]
    for s,app,txt,ts in sc[:k]:
        res.append({'score':round(s/tot,3),'app':app,'appno':APP.get(app,''),'quote':txt[:300],'hit':[t for t in q if t in ts],'miss':[t for t in q if t not in ts]})
    return {'q':q,'absent':absent,'top':res}
if __name__=='__main__':
    import sys
    for d in sys.argv[1:]:
        r=match(d); print(r['q'],r['absent']); [print(' ',x['score'],x['app'],x['quote'][:200]) for x in r['top']]
