# Phase 1 mine: find UNFILED build detail in internal sources, map to audit rows. Private. No network.
import re,json,glob,math,collections,os
L='/workspace/legal'
def norm(s): return re.findall(r'[a-z0-9]+',s.lower)
def grams(w): return set(zip(w,w[1:],w[2:],w[3:]))
F=set
for f in glob.glob('filedtxt/*.txt'): F|=grams(norm(open(f).read))
P19=grams(norm(open(L+'/ppa-19-packet-2026-11-27/src/spec-body.md').read))
SRC={
 'MASTER(the words)':[L+'/WORDS-MASTER.txt'],
 'CLAIMS-DRAFT-v11':[L+'/09-new-ideas/fresh-sim-2026-11-16/claims/CLAIMS-DRAFT-v11.md'],
 'FS-DRAWINGS-INDEX':[L+'/09-new-ideas/fresh-sim-2026-11-16/drawings/DRAWINGS-INDEX.md',L+'/09-new-ideas/fresh-sim-2026-11-16/drawings/DRAWINGS-V12-ADDENDUM-INDEX.md'],
 'PRISM-CONCEPT(open)':[L+'/09-new-ideas/prism-concept/CONCEPT-PRISM-OPTICAL-STACK.md'],
 'PRISM-LAWYER-PKG':sorted(glob.glob(L+'/09-new-ideas/prism-concept/lawyer-package/0[0-6]*.md')+glob.glob(L+'/09-new-ideas/prism-concept/lawyer-package/DRAWINGS-KEY.md')+glob.glob(L+'/09-new-ideas/prism-concept/lawyer-package/v3/*.md')),
 'FRESH-SIM-REPORT':[L+'/09-new-ideas/fresh-sim-2026-11-16/FRESH-SIM-REPORT.md',L+'/09-new-ideas/fresh-sim-2026-11-16/SPEC-SHEETS-2026-11-17.md'],
 'NP-1..6':[L+f'/03-nonprovisionals/NP-{i}/NP-{i}-specification-claims-abstract.md' for i in range(1,7)],
}
MAT=re.compile(r'\b(steel|aluminium|aluminum|copper|titanium|silicon|nitride|glass|ceramic|alumina|graphite|diamond|polymer|epoxy|composite|carbon fib|concrete|cement|foam|resin|nylon|ptfe|silicone|rubber|lithium|sodium|iron|nickel|indium|gold|solder|fibre|fiber|kevlar|basalt|wood|ice)\w*',re.I)
ASM=re.compile(r'\b(mount|bolt|weld|bond|solder|cast|mold|mould|print|machin|stamp|laminat|assembl|insert|fasten|clamp|attach|seal|braze|stack|cure|press|cut|drill|coat|deposit|etch|fit|install|wire|plug|snap|latch|hinge)\w*',re.I)
NUM=re.compile(r'\b[1-9]\d{1,2}[a-z]?\b')
DIM=re.compile(r'\d+(?:\.\d+)?\s?(?:mm|cm|µm|um|nm|m|kg|t|kW|kWh|W|°C|bar|in|ft)\b')
def paras(path):
    t=open(path,errors='ignore').read
    if 'MASTER' in path:
        for b in re.split(r'(?m)^(?=#\d{4} |\[(?:t\d|DECISION|\d{4}-)|t\d{3,4}u[ ,])',t):
            b=b.strip
            if len(b.split)<12: continue
            head=b.split('\n',1)[0][:60]
            yield 'master:'+head,b[:6000]
    else:
        for i,p in enumerate(re.split(r'\n\s*\n',t)):
            if len(p.split)>=12: yield f'{os.path.basename(path)}:p{i}',p.strip
rows=json.load(open('audit-rows.json'))
# tf-idf over row titles
docs=[norm(r['title']) for r in rows]
STOP=set('the and of a an to in for with or on by the owner it is as at from that this be are all any more than not use used uses using new plus incl via into each its also only one two three per'.split)
df=collections.Counter(w for d in docs for w in set(d) if w not in STOP)
N=len(docs)
def vec(w):
    c=collections.Counter(x for x in w if x not in STOP and x in df)
    v={k:(1+math.log(n))*math.log(N/df[k]) for k,n in c.items}
    s=math.sqrt(sum(x*x for x in v.values)) or 1
    return {k:x/s for k,x in v.items}
RV=[vec(d) for d in docs]
out=collections.defaultdict(list); stats=collections.Counter; seen=set
for sname,files in SRC.items:
    for f in files:
        if not os.path.exists(f): continue
        for pid,p in paras(f):
            key=(f,pid)
            if key in seen: continue
            seen.add(key)
            w=norm(p); g=list(zip(w,w[1:],w[2:],w[3:]))
            if len(g)<8: continue
            cov=sum(x in F for x in g)/len(g); cov19=sum(x in P19 for x in g)/len(g)
            stats[(sname,'paras')]+=1
            if cov>=0.5: stats[(sname,'already filed')]+=1; continue
            mat=len(MAT.findall(p)); asm=len(ASM.findall(p)); dim=len(DIM.findall(p)); num=len(NUM.findall(p))
            score=mat+asm+0.5*dim
            if score<3: continue
            stats[(sname,'unfiled build-signal')]+=1
            pv=vec(w); best=sorted(((sum(pv.get(k,0)*x for k,x in rv.items),i) for i,rv in enumerate(RV)),reverse=True)[:2]
            for s,i in best:
                if s>=0.18:
                    out[rows[i]['row']].append(dict(src=sname,file=f.replace(L+'/',''),pid=pid,sim=round(s,2),cov_filed=round(cov,2),cov_ppa19=round(cov19,2),mat=mat,asm=asm,dim=dim,words=len(w),snippet=re.sub(r'\s+',' ',p)[:240]))
for k in out: out[k].sort(key=lambda x:-(x['sim']*(x['mat']+x['asm'])))
json.dump(dict(stats={f'{a}|{b}':v for (a,b),v in stats.items},rows=out),open('PHASE1-MINE.json','w'),indent=1)
for k,v in sorted(stats.items): print(k,v)
print('rows with unfiled build candidates',len(out),'of',len(rows))
