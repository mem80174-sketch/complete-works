#  PART 2: build-breakdown / enablement audit of every master row against the 18 FILED provisionals (read-only) and the PPA-19 v2 draft.
# Heuristic, reproducible, then spot-checked by hand. Scores are pointers for a human (counsel) review, not legal conclusions.
import re,json,math,glob,collections,os
G='/workspace/legal/'; R=G+'09-new-ideas/spider-drones-build-audit-/'; T=R+'scratch/texts/'
MT=open(G+'INVENTIONS-MASTER.md').read
pre,rest=MT.split('## 2. The 11 sweep items',1); sec2,post=rest.split('## 3.',1)
rows={}
for l in (pre+'## 3.'+post).split('\n'):
    m=re.match(r'^\| *(\d+) *\|([^|]*)\|([^|]*)\|(.*)$',l)
    if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=(m.group(2).strip,m.group(3).strip,l)
assert sorted(rows)==list(range(1,325))
PK=['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6','PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G','PPA-14','PPA-15','PPA-16','PPA-17','PPA-18','PPA-19']
APP={'PPA-1':'64/204,907','PPA-2':'64/204,951','PPA-3':'64/204,976','PPA-4':'64/204,991','PPA-5':'64/205,008','PPA-6':'64/205,021','PPA-FS-A':'64/205,038','PPA-FS-B':'64/205,050','PPA-FS-C':'64/205,061','PPA-FS-D':'64/205,065','PPA-FS-E':'64/205,075','PPA-FS-F':'64/205,084','PPA-FS-G':'64/205,090','PPA-14':'64/205,094','PPA-15':'64/205,101','PPA-16':'64/205,358','PPA-17':'64/206,028','PPA-18':'64/206,175','PPA-19':'DRAFT v2 (not filed)'}
spec={p:open(T+p+'-specification-and-claims.txt').read for p in PK}
draw={p:open(T+p+'-drawings.txt').read for p in PK}
def desc(t):
    # description only: drop claim blocks but keep any SUPPLEMENTAL DESCRIPTION that follows them (FS-A..G, PPA-15 supplements)
    parts=re.split(r'\n\s*(?:CLAIMS|What is claimed[^\n]*|Claims \(optional[^\n]*|ADDITIONAL (?:OPTIONAL )?CLAIMS[^\n]*)\s*\n',t)
    out=parts[0]
    for x in parts[1:]:
        m=re.search(r'SUPPLEMENTAL DESCRIPTION',x)
        if m: out+='\n\n'+x[m.start:]
    return re.split(r'\n\s*ABSTRACT',out,flags=re.I)[0]
def paras(t):
    t=desc(t)
    ps=[re.sub(r'\s+',' ',x).strip for x in re.split(r'\n\s*\n|\[\d{4}\]',t)]; return [x for x in ps if len(x.split)>=12]
P={p:paras(spec[p]) for p in PK}
STOP=set('the a an and or of to in for on with by at from is are be as that this it its the into may can use used using via per not no all any each other than more most also new like try the her them they their best way ways make made will would could should what when where which while about over under same just only both every some such one two three'.split)
tok=lambda s:[w for w in re.findall(r'[a-z][a-z\-]{2,}',s.lower) if w not in STOP]
docs=[(p,i,tok(x)) for p in PK for i,x in enumerate(P[p])]
df=collections.Counter(w for _,_,d in docs for w in set(d)); N=len(docs)
idf=lambda w: math.log((N+1)/(df.get(w,0)+1))+1
def vec(ws):
    c=collections.Counter(ws); v={w:(1+math.log(n))*idf(w) for w,n in c.items}; z=math.sqrt(sum(x*x for x in v.values)) or 1; return {w:x/z for w,x in v.items}
DV=[(p,i,vec(d)) for p,i,d in docs]
def cos(a,b): return sum(x*b.get(w,0) for w,x in a.items)
# mapping: (1) private catalog per-row "Filing status" for rows 1-266 (family-level, authoritative for the Nov 23 families);
# (2) PPA-16/17/18 source traces for rows > 266 (low numbers in those traces can be pick ids, so not used); (3) PPA-19 master rows from its trace (picks excluded; counsel-deferred rows excluded);
# (4) explicit PPA refs in the master row text.
trace=collections.defaultdict(set)
cat=open(G+'11-go-to-market/CATALOG-FULL-PRIVATE.md').read
for n,f in re.findall(r'^### #(\d+) — .*?\n(?:.*\n){0,3}?- \*\*Filing status:\*\* (.*)$',cat,re.M):
    n=int(n)
    for r in re.findall(r'PPA-(?:FS-)?[A-G0-9]{1,2}',f):
        if r in PK: trace[n].add(r)
    if '64/205,101' in f: trace[n].add('PPA-15')
    if '64/205,084' in f: trace[n].add('PPA-FS-F')
for p,f in [('PPA-16','ppa-16-packet-2026-11-24/private-notes/PPA-16-SOURCE-TRACE-AND-CHECKS.md'),('PPA-17','ppa-17-packet-2026-11-24/private-notes/PPA-17-SOURCE-TRACE-AND-CHECKS.md'),('PPA-18','ppa-18-packet-2026-11-24/private-notes/PPA-18-SOURCE-TRACE-AND-CHECKS.md')]:
    for n in set(re.findall(r'#(\d{1,3})\b',open(G+f).read)):
        if 266<int(n)<=324: trace[int(n)].add(p)
for n in (295,301,302,305,316,318,319,320,324): trace[n].add('PPA-19')
for n,(t,o,l) in rows.items:
    for r in re.findall(r'\b(PPA-(?:FS-)?[A-G0-9]{1,2})\b',l):
        if r in PK and not (r=='PPA-19' and n in (317,321,322,323)): trace[n].add(r)
SEAL={43,303,304}; TS={30,296,297,298,299}|set(range(306,316))
MAT=re.compile(r'\b(steel|stainless|alumin(?:i)?um|titanium|copper|polymer|polycarbonate|composite|concrete|cement|glass|fibre|fiber|foam|ice|pykrete|silicon|ceramic|rubber|elastomer|resin|epoxy|graphite|carbon|nylon|polyethylene|hdpe|polypropylene|wood|pulp|basalt|geopolymer|water|gel|oil|alloy|magnet|lithium|sodium)\b',re.I)
ASM=re.compile(r'\b(assembl\w*|fasten\w*|weld\w*|bolt\w*|cast\w*|mou?ld\w*|print\w*|mount\w*|attach\w*|bond\w*|lamin\w*|machin\w*|insert\w*|seal\w*|clamp\w*|stack\w*|wound|winding|cur(?:e|ed|ing)|pour\w*|freez\w*|extrud\w*|fabricat\w*|manufactur\w*|install\w*)\b',re.I)
DIM=re.compile(r'\b\d[\d,.]*\s?(mm|cm|m|km|kg|t|kn|kpa|mpa|gpa|kw|mw|w|kwh|mwh|°c|c|hz|ghz|nm|um|µm|bar|l|m3|m2|%)\b',re.I)
FUN=re.compile(r'\b(configured to|so that|serves? (?:to|as)|functions? as|acts? as|in order to|which (?:holds|carries|cools|drives|stores|seals|guides))\b',re.I)
NUM=re.compile(r'\b[a-z]{3,}\s(\d{2,4}[a-z]?)\b')
SW=re.compile(r'software|agent|translator|token|observer|instruction|compiler|cuda|gpu platform|syldrun|control layer|malicious|scheduler|planner|algorithm|code',re.I)
VAR=re.compile(r'^\s*(try|lever|option|mode|use |reflective|reversed|gate geometry|intense|when every|include|pulsed|c2 |d1 )',re.I)
drawnums={p:set(re.findall(r'\b(\d{2,4}[a-z]?)\b',draw[p])) for p in PK}
figs={p:len(set(re.findall(r'FIG\.\s?(\d+)',draw[p]))) for p in PK}
PKG={}
for p in PK:
    t=desc(spec[p]); nn=len(set(NUM.findall(t))); mm=len(set(w.lower for w in MAT.findall(t))); aa=len(ASM.findall(t)); dd=len(DIM.findall(t))
    PKG[p]={'words':len(t.split),'numerals':nn,'materials':mm,'asm':aa,'dims':dd,'figs':figs[p],
            'grade':'strong' if (nn>=30 and mm>=5 and aa>=10 and dd>=10) else ('medium' if (nn>=20 and (aa>=8 or dd>=10)) else 'weak')}
json.dump(PKG,open(R+'step4/PACKET-BUILD-GRADES-.json','w'),indent=1)
res=[]
for n,(t,o,l) in sorted(rows.items):
    if n in SEAL or n in TS:
        res.append({'row':n,'title':t[:140],'type':'sealed' if n in SEAL else 'trade secret','where':'—','map':'excluded','score':'N/A','enable':'N/A (kept secret on purpose)','why':'named only by policy'}); continue
    typ='method/software' if SW.search(t) else ('variant/lever' if VAR.search(t) else 'apparatus')
    q=vec(tok(t+' '+re.sub(r'\(t\d+u[^)]*\)','',o)[:0]))
    sc=sorted(((cos(q,v),p,i) for p,i,v in DV),reverse=True)
    cand=[x for x in sc if (not trace[n]) or x[1] in trace[n]][:6]
    best=sc[0]
    mapped=sorted(trace[n]) if trace[n] else ([best[1]] if best[0]>=0.30 else [])
    how='traced' if trace[n] else ('inferred (text match %.2f)'%best[0] if mapped else 'none')
    if not mapped:
        res.append({'row':n,'title':t[:140],'type':typ,'where':'not in filed texts or PPA-19','map':how,'score':'MISSING','enable':'NONE (not disclosed in any filing)','why':'no filed/PPA-19 text found for this row (best match %.2f in %s)'%(best[0],best[1]),'sim':round(best[0],2)}); continue
    top=[x for x in sc if x[1] in mapped][:5]; txt=' '.join(P[x[1]][x[2]] for x in top)
    nums=set(NUM.findall(txt)); m=len(set(w.lower for w in MAT.findall(txt))); a=len(ASM.findall(txt)); d=len(DIM.findall(txt)); f=len(FUN.findall(txt))
    dn=sum(len(nums & drawnums[p]) for p in mapped); fig=sum(figs[p] for p in mapped)
    if typ=='apparatus':
        full = len(nums)>=4 and dn>=3 and m>=2 and a>=2 and f>=1 and top[0][0]>=0.30
        part = len(nums)>=1 or m>=1 or a>=1
    elif typ=='method/software':
        full = len(nums)>=3 and dn>=2 and f>=1 and a+len(re.findall(r'\bstep|first|then|block\b',txt,re.I))>=3 and top[0][0]>=0.30
        part = len(nums)>=1 or f>=1
    else:
        full = len(nums)>=2 and dn>=1 and (m>=1 or d>=1) and top[0][0]>=0.30
        part = True
    g=max((PKG[p]['grade'] for p in mapped),key=['weak','medium','strong'].index)
    if full and g=='weak': full=False
    if not part and g in ('medium','strong'): part=True
    score='FULL' if full else ('PARTIAL' if part else 'MISSING')
    if top[0][0]<0.12 and score=='FULL': score='PARTIAL'
    filed=[p for p in mapped if p!='PPA-19']
    enable={'FULL':'LOW risk','PARTIAL':'MEDIUM risk' if (len(nums)>=2 or m>=2) else 'HIGH risk (mostly functional words)','MISSING':'HIGH risk'}[score]
    res.append({'row':n,'title':t[:140],'type':typ,'where':', '.join(f'{p} ({APP[p]})' for p in mapped),'filed':bool(filed),'map':how,'score':score,'enable':enable,
                'pkt':g,'why':f'packet build grade {g}; row evidence: numerals {len(nums)} (in drawings {dn}), materials {m}, assembly/making words {a}, dimensions {d}, function phrases {f}, figs in packet {fig}, match {top[0][0]:.2f}','sim':round(top[0][0],2)})
json.dump(res,open(R+'step4/BUILD-AUDIT-.json','w'),indent=1)
c=collections.Counter(r['score'] for r in res); print(c)
print(collections.Counter((r['score'],r['type']) for r in res))
print(collections.Counter(r['map'].split(' ')[0] for r in res))
