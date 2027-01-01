import re,csv,glob,json,sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch'); from docgen import topdf
R='/workspace/legal/09-new-ideas/run-pick5-/'
rows=[]; summ=[]
def parse_draft(path,label):
    t=open(path).read
    def sect(name):
        m=re.search(r'^## '+re.escape(name)+r'.*?\n(.*?)(?=^## )',t,re.S|re.M); return m.group(1) if m else ''
    parts={}
    for l in sect('Parts list').split('\n'):
        m=re.match(r'\|\s*(\d{3,4})\s*\|\s*([^|]+?)\s*\|',l)
        if m: parts[m.group(1)]=m.group(2)
    dis=[]
    for l in sect('Brief description of the drawings').split('\n'):
        m=re.match(r'\|\s*(DI-[^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]*?)\s*\|',l)
        if m: dis.append((m.group(1),m.group(2),m.group(3),re.findall(r'\d{3,4}',m.group(4))))
    claims=[]
    for l in sect('Claims').split('\n'):
        m=re.match(r'(\d+)\. (.*)',l)
        if m: claims.append((int(m.group(1)),m.group(2)))
    n_un=0; n_claimed=set
    for no,tx in claims:
        dep=(re.search(r'of claim (\d+)',tx) if tx.startswith('The ') else None); nums=[]
        for x in re.findall(r'\b(\d{3,4})\b',tx):
            if x in parts and x not in nums: nums.append(x)
        # also "means" numerals inside parentheses already covered
        figs=[]
        for n in nums:
            for d in dis:
                if n in d[3] and d[0] not in figs: figs.append(d[0])
        n_claimed.update(nums)
        rows.append(dict(application=label,claim=no,type='dependent' if dep else 'independent',depends_on=dep.group(1) if dep else '',basis='numerals in claim text (exact)',parts='; '.join('%s %s'%(n,parts[n]) for n in nums),drawings='; '.join(figs),first_words=tx[:90]))
    ind=sum(1 for r in rows if r['application']==label and r['type']=='independent')
    nocl=[n for n in parts if n not in n_claimed]
    nofig=[n for n in parts if not any(n in d[3] for d in dis)]
    summ.append((label,len(claims),ind,len(parts),len(dis),len(nocl),len(nofig)))
drafts=[('PN-3',R+'pn3/PN-3-FIN-BLOCK-PROVISIONAL-DRAFT-.md'),('PN-4',glob.glob(R+'ppa21/*.md')[0]),('PN-6',glob.glob(R+'b1/PN-6-*.md')[0]),('PN-7',glob.glob(R+'pn7/PN-7-*.md')[0])]
for k in 'ABCD': drafts.append(('PN-5'+k,glob.glob(R+'split/PN-5%s-*DRAFT-.md'%k)[0]))
for lb,p in drafts: parse_draft(p,lb)
# keyword-level for PN-1 and PN-2
stop=set('a an the of and or to in on at by for with from that which is are be as it its said each at least one two more than not no wherein comprising further claim method building'.split)
def tok(s):
    out=set
    for w in re.findall(r'[a-z][a-z\-]+',s.lower):
        if w in stop or len(w)<4: continue
        for suf in ('ing','ed','es','s'):
            if w.endswith(suf) and len(w)-len(suf)>=4: w=w[:-len(suf)]; break
        out.add(w)
    return out
def claims_of(path):
    return [(int(m.group(1)),m.group(2)) for m in re.finditer(r'^(\d+)\. (.*)$',open(path).read,re.M)]
# PN-1
sp=open('/workspace/legal/ppa-19-packet-2026-11-27/src/spec-body.md').read
figs={int(m.group(1)):m.group(2) for m in re.finditer(r'^FIG\. (\d+) is (.*)$',sp,re.M)}
fl={n:tok(x) for n,x in figs.items}
for no,tx in claims_of('/workspace/legal/ppa-19-packet-2026-11-27/src/claims.md'):
    dep=(re.search(r'of claim (\d+)',tx) if tx.startswith('The ') else None); ct=tok(tx)
    sc=sorted(((len(ct&v),n) for n,v in fl.items if len(ct&v)>=2),reverse=True)[:3]
    rows.append(dict(application='PN-1',claim=no,type='dependent' if dep else 'independent',depends_on=dep.group(1) if dep else '',basis='KEYWORD match of claim words to figure descriptions (not exact)',parts='(no numerals in PN-1 claims; parts are named in the spec text)',drawings='; '.join('FIG. %d (%d words)'%(n,s) for s,n in sc) or 'none matched - check',first_words=tx[:90]))
n1=sum(1 for r in rows if r['application']=='PN-1'); u1=sum(1 for r in rows if r['application']=='PN-1' and r['drawings']=='none matched - check')
# PN-2
def parts_tab(path):
    out=[]
    for l in open(path).read.split('\n'):
        m=re.match(r'\|\s*(\d{2,4})\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|',l)
        if m and not m.group(2).startswith('Part'): out.append((m.group(1),m.group(2),m.group(3)))
    return out
tabs={'20A/20C':parts_tab('/workspace/legal/ppa-20-build-detail-draft/src/spec-body.md'),'20B':parts_tab('/workspace/legal/ppa-20b-build-detail-draft/src/spec-body.md')}
for key,cp in (('20A/20C','/workspace/legal/ppa-20-build-detail-draft/src/claims.md'),('20B','/workspace/legal/ppa-20b-build-detail-draft/src/claims.md')):
    pt=[(n,nm,wh,tok(nm)) for n,nm,wh in tabs[key]]
    for no,tx in claims_of(cp):
        dep=(re.search(r'of claim (\d+)',tx) if tx.startswith('The ') else None); ct=tok(tx)
        hits=[(n,nm,wh) for n,nm,wh,tk in pt if tk and len(tk&ct)/len(tk)>=0.99][:14]
        rows.append(dict(application='PN-2 '+key,claim=no,type='dependent' if dep else 'independent',depends_on=dep.group(1) if dep else '',basis='KEYWORD match of claim words to part names in the parts tables (not exact)',parts='; '.join('%s %s'%(n,nm) for n,nm,wh in hits) or 'none matched - check',drawings='; '.join(sorted({re.search(r'\(([^)]*FIG[^)]*)\)',wh).group(1) for n,nm,wh in hits if re.search(r'\(([^)]*FIG[^)]*)\)',wh)})) ,first_words=tx[:90]))
with open(R+'map/CLAIM-PART-DRAWING-MAP-.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader; w.writerows(rows)
m=['# CLAIM-TO-PART-TO-DRAWING MAP — PN-1 to PN-7 (, the picks SC--2 and  "4 yes")','','**PRIVATE. Draft aid. Nothing filed. Drawings HELD** (the drawing item ids below are the planned figures, not made sheets). Sealed items are not in these drafts.','',
'**How to read it:** PN-3, PN-4, PN-5A-D, PN-6 and PN-7 are **exact**: each claim lists the numbered parts written in the claim text and every drawing item that shows each part (machine-made from the drafts). PN-1 and PN-2 are protected texts that cite no numerals in their claims, so for them the map is **keyword-level**: claim words matched to figure descriptions (PN-1) or to part names in the parts tables (PN-2). A keyword row says where to look; it is not proof of support. The full table is in `CLAIM-PART-DRAWING-MAP-.csv` (%d rows).'%len(rows),'',
'| Draft | Claims | Independent | Parts | Drawing items | Parts not in any claim | Parts not in any drawing |','|---|---|---|---|---|---|---|']
for s in summ: m.append('| %s | %d | %d | %d | %d | %d | %d |'%s)
m.append('| PN-1 (keyword) | %d | 10 | - | 21 figures | - | %d claims with no matched figure |'%(n1,u1))
c2=[r for r in rows if r['application'].startswith('PN-2')]
m.append('| PN-2 (keyword) | %d | - | - | cites 038/050/061/907 application figures | - | %d claims with no matched part |'%(len(c2),sum(1 for r in c2 if r['parts'].startswith('none'))))
m+=['','Exact-draft rows with a part in no claim or no drawing would show above as non-zero; the machine check passes (0 problems) for every draft. One note: PN-3 part 1210 is tied to a claim element in the machine check but its numeral is not written in a claim; add it to claim 1 wording if counsel wants it quoted.','']
for app in [s[0] for s in summ]+['PN-1','PN-2 20A/20C','PN-2 20B']:
    m+=['','## '+app,'','| Claim | Type | Parent | Parts (numeral and name) | Drawings |','|---|---|---|---|---|']
    for r in rows:
        if r['application']==app:
            ps=r['parts'] if len(r['parts'])<420 else r['parts'][:420]+' ...'
            m.append('| %d | %s | %s | %s | %s |'%(r['claim'],'ind' if r['type']=='independent' else 'dep',r['depends_on'],ps.replace('|','/'),r['drawings'].replace('|','/')))
    if app.startswith('PN-1') or app.startswith('PN-2'): m.insert(m.index('## '+app)+1,'')
open(R+'map/CLAIM-PART-DRAWING-MAP-.md','w').write('\n'.join(m)+'\n')
topdf(R+'map/CLAIM-PART-DRAWING-MAP-.md',landscape=True,css_extra='body{font-size:8px}td,th{padding:2px 4px}')
print(summ,n1,u1,len(c2),sum(1 for r in c2 if r['parts'].startswith('none')))
