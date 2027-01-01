import re,json
L='/workspace/legal/'
rows=[]
for ln in open(L+'INVENTIONS-MASTER.md',encoding='utf-8'):
    m=re.match(r'^\|\s*#?(\d+)\s*\|(.*)$',ln)
    if m:
        cells=[c.strip() for c in m.group(2).split('|')]
        rows.append(dict(n=int(m.group(1)),title=cells[0] if cells else '',label=cells[1] if len(cells)>1 else '',words=cells[2] if len(cells)>2 else '',src=cells[3] if len(cells)>3 else '',raw=ln))
# dedupe by n keep first
seen={};
for r in rows: seen.setdefault(r['n'],r)
rows=list(seen.values())
KW={'polariz':5,'reverse':4,'wave':3,'ocean':3,'underwater':4,'water':1,'tidal':4,'tide':3,'buoy':3,'float':2,'inflat':3,'expand':2,'breakwater':5,'tsunami':6,'harvest':3,'recaptur':3,'store':1,'battery':1,'shield':2,'bounce':3,'reflect':3,'magnet':2,'hex':2,'section':1,'syldrun':2,'HSYLCTL1':3,'hull':2,'pykrete':2,'pocket':1,'anchor':2,'pressure':1,'turbine':3,'piston':2,'spring':1,'flywheel':2,'hydraul':2,'mesh':1,'net':0,'wall':1,'barrier':3,'damp':3,'absorb':2}
def score(t):
    t=t.lower();s=0;hits=[]
    for k,w in KW.items():
        c=t.count(k.lower())
        if c and w: s+=w*min(c,3);hits.append(k)
    return s,hits
out=[]
for r in rows:
    s,h=score(r['title']+' '+r['words'])
    out.append((s,r['n'],h,r['label'],r['title'][:240],r['words'][:200],r['src'][:120]))
out.sort(reverse=True)
json.dump([dict(score=s,n=n,hits=h) for s,n,h,lab,t,w,sr in out[:90]],open('PIECES-MASTER-CANDIDATES.json','w'),indent=1)
print(len(rows),'rows')
for s,n,h,lab,t,w,sr in out[:70]: print(s,'#%d'%n,lab[:12],'|',t[:150].replace('\n',' '),'|',','.join(h))
