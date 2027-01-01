#!/usr/bin/env python3
import os, glob, subprocess, hashlib, re, json
import pypdf
BASE='/workspace/legal/day-one-full-audit-2026-12-20'; SRC=BASE+'/packets'; OUT=BASE+'/bundled-6'
LAY=[('BUNDLE-01-MYSTERIUM-COMPUTE-TAMP',['B5-MYSTERIUM-UNF-COMPUTE-TAMP-001'],92),
('BUNDLE-02-MYSTERIUM-PN8H-UNF001',['B8-MYSTERIUM-PN8H-001','B2-MYSTERIUM-UNF-001'],91),
('BUNDLE-03-MYSTERIUM-HELIOMESH-PN5BD-UNF002',['B1-MYSTERIUM-HELIOMESH-001','B6-MYSTERIUM-UNF-PN5BD-001','B3-MYSTERIUM-UNF-002'],93),
('BUNDLE-04-MYSTERIUM-CORR-A1-A2-A3',['A1-MYSTERIUM-CORR-DRAW-001','A2-MYSTERIUM-CORR-PPA1-16','A3-MYSTERIUM-CORR-20ABCD-PN9'],72),
('BUNDLE-05-MYSTERIUM-DEFENSE-STEALTH-ARMOR',['B4-MYSTERIUM-MIL-001','B9-MYSTERIUM-SA-001','B10-MYSTERIUM-STEALTH-001','B11-MYSTERIUM-SD-SPIDEY-001'],40),
('BUNDLE-06-MYSTERIUM-NUC-001',['B7-MYSTERIUM-NUC-001'],8)]
def pages(f): return len(pypdf.PdfReader(f).pages)
def ptext(f,p): return subprocess.run(['pdftotext','-f',str(p),'-l',str(p),'-layout',f,'-'],capture_output=True,text=True).stdout
def sha(f): return hashlib.sha256(open(f,'rb').read()).hexdigest()
issues=[]; grand=0; npdf=0; result=[]
for name,srcs,target in LAY:
    d=os.path.join(OUT,name)
    pdfs=sorted(glob.glob(d+'/*.pdf'))
    if len(pdfs)!=4: issues.append(f'{name}: {len(pdfs)} top-level PDFs')
    npdf+=len(pdfs)
    extra=[x for x in os.listdir(d) if not x.endswith('.pdf') and x!='PRIVATE-DO-NOT-UPLOAD']
    if extra: issues.append(f'{name}: extra {extra}')
    sp=glob.glob(d+'/01-*.pdf')[0]; dp=glob.glob(d+'/02-*.pdf')[0]
    f15=glob.glob(d+'/03-*.pdf')[0]; f16=glob.glob(d+'/04-*.pdf')[0]
    ns, nd = pages(sp), pages(dp); grand+=ns+nd
    if ns+nd!=target or ns+nd>=100: issues.append(f'{name}: sheets {ns}+{nd}')
    bounds={'spec':[], 'draw':[]}
    for kind,merged,pre in (('spec',sp,'01-'),('draw',dp,'02-')):
        off=0
        for s in srcs:
            sf=glob.glob(f'{SRC}/{s}/{pre}*.pdf')[0]; n=pages(sf)
            for i in range(1,n+1):
                if ptext(sf,i)!=ptext(merged,off+i):
                    issues.append(f'{name} {kind}: page text mismatch {s} p{i} vs merged p{off+i}')
            bounds[kind].append((s,off+1,off+n)); off+=n
        if off!=pages(merged): issues.append(f'{name} {kind}: length mismatch')
    # blank pages
    for f in (sp,dp):
        for p in range(1,pages(f)+1):
            if len(ptext(f,p).strip())==0:
                # drawings may be image-only; check render ink
                issues.append(f'{os.path.basename(f)} p{p}: no text (check visually)')
    for f in (sp,dp):
        t=subprocess.run(['pdftotext',f,'-'],capture_output=True,text=True).stdout
        for ln in t.splitlines():
            if re.match(r'^\s*(CLAIMS?|WHAT IS CLAIMED( IS)?|I CLAIM)\s*:?\s*$', ln, re.I) or re.match(r'^\s*\d+\.\s+(A|An|The)\s.*comprising', ln) and False:
                issues.append(f'{os.path.basename(f)}: claims heading: {ln.strip()}')
    # forms
    r15=pypdf.PdfReader(f15); a=r15.get_fields(); r16=pypdf.PdfReader(f16); b=r16.get_fields()
    if len(r15.pages)!=2 or len(r16.pages)!=3: issues.append(f'{name}: form page counts')
    if str(a.get('Signature',{}).get('/V') or '')!='' or str(a.get('Date',{}).get('/V') or '')!='': issues.append(f'{name}: 15A sig/date not blank')
    if str(b.get('signature',{}).get('/V') or '')!='' or str(b.get('DATE',{}).get('/V') or '')!='': issues.append(f'{name}: 16 sig/date not blank')
    if b['Number of Pages'].get('/V')!=str(ns): issues.append(f'{name}: SB16 spec pages field')
    if b['Number of Sheets'].get('/V')!=str(nd): issues.append(f'{name}: SB16 drawing sheets field')
    if b['CORRESPONDENCE ADDRESS'].get('/V')!='REDACTED_CUSTOMER_NUMBER': issues.append(f'{name}: cust no')
    if b['ME'].get('/V')!='/On': issues.append(f'{name}: ME not checked')
    t15=str(a['Title of Invention'].get('/V')); t16=str(b['TITLE OF THE INVENTION 500 characters maxRow1'].get('/V'))
    if t15!=t16: issues.append(f'{name}: titles differ')
    dk=str(b['DOCKET NUMBER'].get('/V'))
    # appearance text completeness for title/docket
    def ap_text(reader, nm):
        for p in reader.pages:
            for an in p.get('/Annots') or []:
                an=an.get_object()
                if an.get('/T')==nm:
                    data=an['/AP']['/N'].get_object().get_data().decode('latin-1')
                    parts=re.findall(r'\((.*?)(?<!\\)\)\s*Tj', data, re.S)
                    return ' '.join(x.replace('\\(','(').replace('\\)',')') for x in parts)
        return None
    for reader,nm,exp in ((r15,'Title of Invention',t15),(r16,'TITLE OF THE INVENTION 500 characters maxRow1',t16),(r16,'DOCKET NUMBER',dk)):
        got=ap_text(reader,nm)
        if got is None or ' '.join(got.split())!=' '.join(exp.split()): issues.append(f'{name}: appearance text mismatch {nm}: {got!r}')
    for f in pdfs:
        t=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
        if '\u2013' in t or '\u2014' in t: issues.append(f'{os.path.basename(f)}: en/em dash in text')
        for k in a if f==f15 else []: pass
    result.append(dict(name=name,srcs=srcs,spec=ns,draw=nd,total=ns+nd,docket=dk,title=t16,bounds=bounds,
        files={os.path.basename(f):sha(f) for f in pdfs}))
# dashes in names and md
for root,dirs,files in os.walk(OUT):
    for x in dirs+files:
        if '\u2013' in x or '\u2014' in x: issues.append('dash in name '+x)
    for x in files:
        if x.endswith('.md'):
            t=open(os.path.join(root,x),encoding='utf-8').read()
            if '\u2013' in t or '\u2014' in t: issues.append('dash in '+x)
# permissions
for root,dirs,files in os.walk(OUT):
    if oct(os.stat(root).st_mode)[-3:]!='700': issues.append('dir mode '+root)
    for x in files:
        if oct(os.stat(os.path.join(root,x)).st_mode)[-3:]!='600': issues.append('file mode '+x)
# private copies identical
for name,srcs,_ in LAY:
    pv=os.path.join(OUT,name,'PRIVATE-DO-NOT-UPLOAD'); exp=set()
    for s in srcs:
        for f in glob.glob(f'{SRC}/{s}/*.md'):
            c=os.path.join(pv, s+'__'+os.path.basename(f)); exp.add(os.path.basename(c))
            if not os.path.exists(c) or sha(c)!=sha(f): issues.append('private copy mismatch '+c)
    if set(os.listdir(pv))!=exp: issues.append(f'{name}: private folder contents differ')
# originals untouched
chk=subprocess.run(['sha256sum','-c','--quiet','/tmp/orig_snap/packets.sha'],cwd=SRC,capture_output=True,text=True)
now=subprocess.run("find . -type f | wc -l",shell=True,cwd=SRC,capture_output=True,text=True).stdout.strip()
if chk.returncode!=0: issues.append('originals changed: '+chk.stdout+chk.stderr)
g=subprocess.run(['sha256sum','-c','--quiet','/tmp/orig_snap/guide.sha'],cwd=BASE,capture_output=True,text=True)
if g.returncode!=0: issues.append('guide changed')
print('upload PDFs',npdf,'grand sheets',grand,'original files now',now)
for r in result: print(r['name'], r['spec'], r['draw'], r['total'], r['docket'], 'bounds', r['bounds'])
print('ISSUES:', len(issues)); [print(' -',i) for i in issues]
json.dump(result, open('/tmp/bundle6_check/result.json','w'), indent=1)
