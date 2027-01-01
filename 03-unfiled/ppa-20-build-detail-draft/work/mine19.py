import re,glob,json,os
L='/workspace/legal'
def norm(s): return re.findall(r'[a-z0-9]+',s.lower)
def grams(w): return set(zip(w,w[1:],w[2:],w[3:]))
F=grams(norm(open(L+'/ppa-19-packet-2026-11-27/src/spec-body.md').read))
for f in glob.glob('filedtxt/*.txt'): F|=grams(norm(open(f).read))
dirs=['spidey-builders-','spidey-allpurpose-','spidey-allterrain-space-','spider-print-hbm-shapes-','tsunami-','hurricane-','hurricane-v2-','mobile-kits-','oil-replace-','new-fuel-','notebook-pages-','ppa19-fill-','ppa19-v3-drones-','spider-drones-build-audit-','fuel-energy-']
MAT=re.compile(r'\b(steel|alumin|copper|titanium|carbon fib|composite|concrete|cement|geopolymer|foam|resin|polymer|nylon|rubber|basalt|kevlar|aramid|glass|ceramic|lithium|sodium|iron|magnesium|pla\b|petg|abs\b|hdpe|pet\b|rebar|fibre|fiber|helium|hydrogen)\w*',re.I)
ASM=re.compile(r'\b(bolt|weld|print|cast|mold|mould|assembl|mount|attach|fasten|clamp|hinge|latch|pin|socket|bearing|actuator|motor|gearbox|servo|hydraulic|winch|cable|spring|frame|chassis|truss|panel|plate|module)\w*',re.I)
the=re.compile(r'“[^”]{20,}”|"[^"]{20,}"')
out=[]
for d in dirs:
    for f in glob.glob(f'{L}/09-new-ideas/{d}/**/*.md',recursive=True):
        if '/scratch/' in f or 'bak' in f: continue
        for i,p in enumerate(re.split(r'\n\s*\n',open(f,errors='ignore').read)):
            w=norm(p); g=list(zip(w,w[1:],w[2:],w[3:]))
            if len(g)<10: continue
            cov=sum(x in F for x in g)/len(g)
            m=len(set(x.lower for x in MAT.findall(p))); a=len(set(x.lower for x in ASM.findall(p)))
            if cov<0.5 and m>=1 and a>=2: out.append((m+a,f.replace(L+'/',''),i,re.sub(r'\s+',' ',p)[:600]))
out.sort(reverse=True)
json.dump(out,open('MINE19.json','w'),indent=0)
print(len(out))
for x in out[:40]: print(x[0],x[1],x[2],'|',x[3][:300])
