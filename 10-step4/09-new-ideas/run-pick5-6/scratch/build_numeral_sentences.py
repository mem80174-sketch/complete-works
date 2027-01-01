import json,re,sys,collections
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch'); from docgen import topdf
EY='/workspace/legal/09-new-ideas/run-pick5-/eyecheck/'; OUT='/workspace/legal/09-new-ideas/run-pick5-/ppa-20c/'
u=json.load(open(EY+'uniq.json')); pm=u['pagemap']; uq=u['uniq']; o2=json.load(open(EY+'ocr2.json'))
corr=json.load(open(EY+'numerals-corrected.json'))
BAD={'000','0000','00','0０００'}; FIX={'9421':'942'}
def pnums(items):
    r=set()
    for it in items:
        t=it[4].strip().replace(']','').replace(')','').rstrip('.')
        if re.fullmatch(r'\d{2,4}',t) and t not in BAD: r.add(FIX.get(t,t))
    return r
# page -> fig, numerals, labels  (unique pages)
page={}
for h,v in uq.items():
    f=v['file']; n=f.split('/')[1][-1]; pg=int(re.search(r'p-(\d+)',f).group(1))
    its=v['items']; alln=pnums(its)|pnums(o2['hi/%s-%02d.png'%(n,pg)])
    figs=[]
    for it in its:
        m=re.match(r'FIG\.?\s?(\d+[A-Za-z]?)',it[4].strip())
        if m: figs.append(m.group(1))
    labels=[it[4].strip() for it in its if re.fullmatch(r"[A-Za-z][A-Za-z0-9 ,\-/&'()°μ.:;]{2,50}",it[4].strip()) and not it[4].strip().startswith('FIG')]
    page[h]={'fig':sorted(set(figs),key=lambda x:int(re.match(r'\d+',x).group())),'nums':alln,'labels':labels}
# names from the 20A / 20B markdown tables
def tables(path,start,end):
    t=open(path).read(); i=t.find(start); j=t.find(end,i+5) if end else len(t); sec=t[i:j]
    d={}
    for line in sec.split('\n'):
        c=[x.strip() for x in line.strip().strip('|').split('|')]
        if len(c)>=4 and re.fullmatch(r'\d{1,4}',c[0]): d[c[0]]=c[1:5]
    return d
A='/workspace/legal/ppa-20-build-detail-draft/src/spec-body.md'; B='/workspace/legal/ppa-20b-build-detail-draft/src/spec-body.md'
names={'PPA-FS-A':tables(A,'### 8. Optical','### 9.')}
heads=[('PPA-FS-B','### 2. Intake'),('PPA-FS-C','### 3. Path family'),('PPA-FS-D','### 4. Edge-length'),('PPA-FS-E','### 5. Function-placed'),('PPA-FS-F','### 6. Control layer'),('PPA-FS-G','### 7. Container')]
for k,(n,h) in enumerate(heads):
    names[n]=tables(B,h,heads[k+1][1] if k+1<len(heads) else '### 8.' if '### 8.' in open(B).read() else None)
for n in names: print(n,len(names[n]))
# per filing -> figs
FILES={'PPA-FS-A':'A','PPA-FS-B':'B','PPA-FS-C':'C','PPA-FS-D':'D','PPA-FS-E':'E','PPA-FS-F':'F','PPA-FS-G':'G'}
out={}
for n,L in FILES.items():
    keys=sorted(k for k in pm if k.startswith('pages/FS-%s/'%L)) if False else sorted(k for k in pm if '/FS-%s/'%L in k or k.startswith('FS-%s/'%L))
    figs=collections.OrderedDict()
    for k in sorted(keys,key=lambda s:int(re.search(r'p-(\d+)',s).group(1))):
        pg=page[pm[k]]; pn=int(re.search(r'p-(\d+)',k).group(1))
        for f in (pg['fig'] or ['(none)']):
            e=figs.setdefault(f,{'sheets':[],'nums':set(),'labels':[]}); e['sheets'].append(pn); e['nums']|=pg['nums']; e['labels']+=pg['labels']
    out[n]=figs
json.dump({n:{f:{'sheets':e['sheets'],'nums':sorted(e['nums'],key=int),'labels':e['labels']} for f,e in fg.items()} for n,fg in out.items()},open(OUT+'data/fs-figs-numerals.json','w'),indent=1) if __import__('os').path.isdir(OUT+'data') else None

# ------------- names + sentences
FSA_EXTRA={'500':'commercial line','502':'military line (named only)','504':'private line'}
FSF={'906':'control layer','902':'switchable midpoint','904':'depot','888':'depot','910':'recycle unit','844':'inner door','860':'index member','928':'rack frame','930':'rack frame','932':'rack frame','954':'container and wall rack','956':'container and wall rack'}
def nm(n,ref):
    r=names.get(n,{}).get(ref)
    if r: return r[0].lower(),'20A/20B row'
    if n=='PPA-FS-A' and ref in FSA_EXTRA: return FSA_EXTRA[ref],'20A text'
    if n=='PPA-FS-F' and ref in FSF: return FSF[ref],'20B section 6 table'
    for o in ('PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-G'):
        r=names.get(o,{}).get(ref)
        if r and o!=n: return r[0].lower()+' (as in '+o[-4:]+')','other FS row'
    return None,None
def sentence(n,fig,e):
    parts=[];unk=[]
    for r in sorted(e['nums'],key=int):
        nme,src=nm(n,r)
        if nme: parts.append('%s %s'%(nme,r))
        else: unk.append(r); parts.append('[name to confirm] %s'%r)
    s='In FIG. %s, '%fig
    if parts: s+='the drawing shows '+', '.join(parts[:-1])+(' and ' if len(parts)>1 else '')+parts[-1]+'.'
    else: s+='the reference numerals shown are '+', '.join(unk)+'.'
    return s,unk
FD={}
rows15=json.load(open('/workspace/legal/09-new-ideas/run-pick4-/ppa-20c/data/ppa20c-rows.json'))['PPA-15']
md=[]
md.append('# PPA-20C-N: spec sentences that carry the drawing reference numerals — CONTENT DRAFT ( pick 1)\n')
md.append('**For project\'s review and for counsel. Nothing is filed, sent or contacted.** Prepared Sat Nov 28, 2026, Pacific time. Source of every numeral: the filed drawing sheets, read by OCR (two passes) and then **checked by eye** (see `eyecheck/EYE-CHECK-LOG-.md`). Source of every part name: the PPA-20A / 20B parts tables (FS filings) and the PPA-20C rows (PPA-15). A name that is not in those tables is shown as "[name to confirm]"; nothing is invented.\n')
md.append('**How to use.** (1) The sentence for each FIG says only what the sheet already shows: part name plus its numeral. It adds no function or fact. (2) These filed provisionals cannot be edited. The sentences are for the nonprovisional specifications (or a new provisional that incorporates the filed ones), so text and drawings use the same numerals; whether that counts as new matter is a question for counsel. (3) Where the filed drawing shows a numeral with no name in any table, the row says [name to confirm]; project or counsel fills it from the drawing.\n')
md.append('**Finding about FS-F.** The filed FS-F drawing file repeats the sheets of the other FS filings: 58 of its 68 sheets are byte-identical to FS-A sheets, and FIG. 57 to FIG. 67 repeat sheets of FS-B, C, D, E and G. Its own sheet is FIG. 78. Its specification text describes only the control layer. So FS-F is drawn with 65 figures its own text does not describe (cross-check, ). Question for counsel: is repeating sheets across applications fine, or should the nonprovisional keep each figure with one family?\n')
tot=0;unkall=0;summary=[]
for n in ('PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G'):
    figs=out[n]; md.append('\n## %s (%s)\n'%(n.replace('PPA-',''),'application '+json.load(open('/workspace/legal/09-new-ideas/run-pick4-/scratch/crosscheck-data.json'))[n]['app']))
    md.append('| FIG. | Sheet(s) | Numerals on the sheet (checked) | Proposed spec sentence | Names to confirm |\n|---|---|---|---|---|')
    k=0
    for f,e in figs.items():
        if n=='PPA-FS-F' and f!='78': continue
        if f=='(none)': continue
        s,unk=sentence(n,f,e); k+=1; tot+=1; unkall+=len(unk)
        md.append('| %s | %s | %s | %s | %s |'%(f,','.join(map(str,e['sheets'])),' '.join(sorted(e['nums'],key=int)) or '(none)',s,((', '.join(unk)+'; sheet labels (OCR, noisy): '+'; '.join(dict.fromkeys(l for l in e['labels'] if l!='NOT TO SCALE'))[:230]) if unk else '—')))
    if n=='PPA-FS-F': md.append('\nThe other 67 sheets of the FS-F drawing file repeat the sheets of FS-A to FS-G, so their sentences are in those sections.')
    summary.append((n,k))
md.append('\n## PPA-15 (application 64/205,101)\n')
md.append('The PPA-15 spec text uses only 10 numerals, while its 34 drawing sheets carry 198. The sentences below are built from the PPA-20C rows (name from the drawing label or the filed spec). The same numerals and names are in `ppa-20c/PPA-20C-DRAFT.md`.\n')
md.append('| FIG. | Numerals on the sheet | Proposed spec sentence |\n|---|---|---|')
bf=collections.OrderedDict()
for r in rows15['rows']:
    for f in (r.get('figs') or []): bf.setdefault(f,[]).append(r)
for f in sorted(bf,key=lambda x:int(re.match(r'\d+',x).group())):
    rs=sorted(bf[f],key=lambda r:int(r['ref']))
    parts=['%s %s'%(r['part'].strip().rstrip('.').lower(),r['ref']) for r in rs]
    desc=rows15['figdesc'].get(f,'') if isinstance(rows15.get('figdesc'),dict) else ''
    s='In FIG. %s, the drawing shows '%f+(', '.join(parts[:-1])+' and '+parts[-1] if len(parts)>1 else parts[0])+'.'
    md.append('| %s | %s | %s |'%(f,' '.join(r['ref'] for r in rs),s)); tot+=1
md.append('\n## Summary\n\n| Filing | FIG. sentences drafted |\n|---|---|')
for n,k in summary: md.append('| %s | %d |'%(n,k))
md.append('| PPA-15 | %d |'%len(bf)); md.append('\nTotal sentences: %d. Numerals still without a name (FS filings): %d (listed per row above).\n'%(tot,unkall))
open(OUT+'PPA-20C-N-SPEC-NUMERAL-SENTENCES-.md','w').write('\n'.join(md))
json.dump({'total':tot,'unk':unkall,'by':dict(summary),'ppa15':len(bf)},open(OUT+'data/numeral-sentences-stats.json','w'))
topdf(OUT+'PPA-20C-N-SPEC-NUMERAL-SENTENCES-.md')
print(tot,unkall,summary,len(bf))
