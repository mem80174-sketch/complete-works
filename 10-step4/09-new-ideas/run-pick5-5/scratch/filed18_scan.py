import subprocess,re,hashlib,json,glob,os,difflib,csv
L='/workspace/legal/'
R=L+'09-new-ideas/run-pick5-/'
FT=L+'ppa-20-build-detail-draft/work/filedtxt/'
APPS={'PPA-1':'64/204,907','PPA-2':'64/204,951','PPA-3':'64/204,976','PPA-4':'64/204,991','PPA-5':'64/205,008','PPA-6':'64/205,021','PPA-FS-A':'64/205,038','PPA-FS-B':'64/205,050','PPA-FS-C':'64/205,061','PPA-FS-D':'64/205,065','PPA-FS-E':'64/205,075','PPA-FS-F':'64/205,084','PPA-FS-G':'64/205,090','PPA-14':'64/205,094','PPA-15':'64/205,101','PPA-16':'64/205,358','PPA-17':'64/206,028','PPA-18':'64/206,175'}
def pdir(k):
    return {'PPA-16':L+'ppa-16-packet-2026-11-24/','PPA-17':L+'ppa-17-packet-2026-11-24/','PPA-18':L+'ppa-18-packet-2026-11-24/'}.get(k,L+'10-filing-packet/%s/'%k)
def pt(path):
    return subprocess.run(['pdftotext','-layout',path,'-'],capture_output=True,text=True).stdout
def pages(path):
    o=subprocess.run(['pdfinfo',path],capture_output=True,text=True).stdout
    m=re.search(r'Pages:\s+(\d+)',o); return int(m.group(1)) if m else 0
def norm(t): return re.sub(r'\s+',' ',re.sub(r'\f',' ',t)).strip()
rows=[]; allnum={}
for k,app in APPS.items():
    d=pdir(k)
    sp=d+'%s-specification-and-claims.pdf'%k; dr=d+'%s-drawings.pdf'%k
    t=pt(sp); n=norm(t)
    ft=norm(open(FT+k+'.txt').read())
    # text match: word-level
    a=n.split(); b=ft.split()
    same=(n==ft)
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False) if (not same and len(a)<40000) else None
    ratio=1.0 if same else (round(sm.ratio(),4) if sm else None)
    figs=sorted({int(x) for x in re.findall(r'FIG\.\s*(\d+)\b',t)})
    figdef=re.findall(r'^\s*FIG\.\s*(\d+[A-Z]?)\s+(?:is|are|shows|illustrates)',t,re.M)
    cl=t[t.rfind('CLAIMS'):] if 'CLAIMS' in t else t[-20000:]
    claims=re.findall(r'^\s*(\d+)\.\s+(?:A|An|The|In|One|Apparatus|Method)\b',cl,re.M)
    cn=[int(x) for x in claims]
    nclaims=max(cn) if cn else 0
    indep=len([1 for m in re.finditer(r'^\s*\d+\.\s+(A|An|In|One)\b',cl,re.M)])
    drp=pages(dr) if os.path.exists(dr) else 0
    spp=pages(sp)
    drh=hashlib.sha256(open(dr,'rb').read()).hexdigest()[:12] if os.path.exists(dr) else ''
    # page-text hashes for drawing pdf
    drpages=[hashlib.sha256(norm(p).encode()).hexdigest()[:10] for p in pt(dr).split('\f') if norm(p)] if os.path.exists(dr) else []
    appcount=len(re.findall(re.escape(app),open(L+'10-filing-packet/FILING-PACKET-INDEX.md').read()))
    nums=sorted(set(re.findall(r'\((\d{2,4})\)',t)))
    rows.append(dict(id=k,app=app,spec_pages=spp,drawing_pages=drp,fig_labels=len(figs),fig_max=max(figs) if figs else 0,fig_defs=len(figdef),claims=nclaims,indep=indep,words=len(a),filedtxt_exact=same,filedtxt_ratio=ratio,dr_hash=drh,n_numerals=len(nums),idx_mentions=appcount,drpages=drpages,size_fee_over_100=(spp+drp)>100,total_pages=spp+drp))
    print(k,spp,drp,len(figs),nclaims,indep,same,ratio,flush=True)
json.dump(rows,open(R+'filed18/filed18-scan.json','w'),indent=1)
