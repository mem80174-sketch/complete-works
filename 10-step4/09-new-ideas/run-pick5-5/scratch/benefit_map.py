import re,csv,glob,json,collections
exec(open('filed18_scan.py').read.split('def pdir')[0])
STOP=set('a an the of and or to in on at by for with from into onto per set unit part parts kit option options optional optional existing new each one two three'.split)
GEN=set('controller sensor pump valve frame plate housing tank pipe cable port coil store loop link cover wall base body door seal switch panel module system assembly element member channel line pad layer rail tube hose fan'.split)
def stem(w):
    w=w.lower
    for suf in ('ing','es','ed','s'):
        if w.endswith(suf) and len(w)-len(suf)>=3: return w[:-len(suf)]
    return w
def keys(name):
    name=re.sub(r'\([^)]*\)','',name)
    ws=[stem(w) for w in re.findall(r"[A-Za-z][A-Za-z\-]+",name) if w.lower not in STOP]
    return ws
# filed paragraphs
FP={}
for k in APPS:
    t=open(FT+k+'.txt').read
    paras=[stem_set for stem_set in (set(stem(w) for w in re.findall(r"[A-Za-z][A-Za-z\-]+",p)) for p in re.split(r'\n\s*\n|\[\d{4}\]',t)) if stem_set]
    FP[k]=paras
def supported(ws):
    hit=[]
    for k,paras in FP.items:
        if any(all(w in p for w in ws) for p in paras): hit.append(k)
    return hit
def parts_of(path):
    t=open(path).read
    m=re.search(r'^## Parts list.*?\n(.*?)(?=^## )',t,re.S|re.M)
    out={}
    for l in (m.group(1) if m else '').split('\n'):
        mm=re.match(r'\|\s*(\d{2,4})\s*\|\s*([^|]+?)\s*\|',l)
        if mm and not mm.group(2).startswith('Part'): out[mm.group(1)]=mm.group(2)
    return out
drafts=[('PN-3',R+'pn3/PN-3-FIN-BLOCK-PROVISIONAL-DRAFT-.md'),('PN-4',glob.glob(R+'ppa21/*DRAFT-.md')[0]),('PN-6',glob.glob(R+'b1/PN-6-*DRAFT-.md')[0]),('PN-7',glob.glob(R+'pn7/PN-7-*DRAFT-.md')[0])]
for k in 'ABCD': drafts.append(('PN-5'+k,glob.glob(R+'split/PN-5%s-*DRAFT-.md'%k)[0]))
rows=list(csv.DictReader(open(R+'map/CLAIM-PART-DRAWING-MAP-.csv')))
res={}
for lb,p in drafts:
    parts=parts_of(p); info={}
    for n,nm in parts.items:
        ws=keys(nm)
        generic=(not ws) or all(w in GEN for w in ws)
        hit=[] if generic else supported(ws)
        info[n]=dict(name=nm,generic=generic,hits=hit)
    spec=[n for n,i in info.items if not i['generic']]
    sup=[n for n in spec if info[n]['hits']]
    new=[n for n in spec if not info[n]['hits']]
    cnt=collections.Counter(h for n in sup for h in info[n]['hits'])
    claims=[r for r in rows if r['application']==lb]
    cl={'all_one':[],'partial':[],'new':[],'generic_only':[]}
    for r in claims:
        nums=re.findall(r'\b(\d{3,4}) ',r['parts']+' ')
        nums=[n for n in dict.fromkeys(nums) if n in info]
        sp=[n for n in nums if not info[n]['generic']]
        if not sp: cl['generic_only'].append(int(r['claim'])); continue
        if any(not info[n]['hits'] for n in sp):
            (cl['new'] if all(not info[n]['hits'] for n in sp) else cl['partial']).append(int(r['claim']))
            if not all(not info[n]['hits'] for n in sp): pass
        else:
            common=set.intersection(*[set(info[n]['hits']) for n in sp])
            (cl['all_one'] if common else cl['partial']).append(int(r['claim']))
    # fix: claims with some unsupported but some supported -> partial; ensure new only if all unsupported
    res[lb]=dict(n_parts=len(parts),n_specific=len(spec),n_supported=len(sup),n_new=len(new),new_parts=[(n,info[n]['name']) for n in new],top=cnt.most_common(4),claims={k:len(v) for k,v in cl.items},claims_new=cl['new'][:40],n_claims=len(claims))
    print(lb,res[lb]['n_parts'],len(spec),len(sup),len(new),res[lb]['top'],res[lb]['claims'])
json.dump(res,open(R+'filed18/benefit-newmatter.json','w'),indent=1)
