#!/usr/bin/env python3
# Day-1 audit (Dec 11, 2026) read-only scanner. Reads packets; writes only into this private audit folder.
import os, re, json, subprocess, hashlib, glob
B='/workspace/legal/09-new-ideas/'
OUT='/workspace/legal/trade-secrets-private/DAY1-PRIVATE-AUDIT-DEC11/'
cfg=json.load(open(B+'COMBINED-CLAIMS-REVIEW-DEC11/scripts/phase3-claims.json'))
import csv
summ={r['docket']:r for r in csv.DictReader(open(B+'COMBINED-CLAIMS-REVIEW-DEC11/PACKET-BUILD-SUMMARY.csv'))}
DASH=re.compile('[\u2012\u2013\u2014\u2015\u2212]')
SEALED={
 'sealed_project':r'syldrun|switch-?off\b|holdgate|hold-gate',
 'sealed_housing':r'capsule',
 'sealed_use':r'projectile|\bstun\b|\bstunn?(ing|er|s)?\b|warhead|weapon',
 'blast_nuclear':r'\bblast\b|fallout|nuclear|\bfission|\bfusion\b|transmut|neutron|proton',
 'framing':r'light[- ]?beings?|\bbible\b|lesser[- ]reality|\bangel',
 'vaulted':r'JX-PPA-052|two-note trumpet|trumpet|#325|#326|row 325|row 326|hunger model|solvency',
}
PERSONAL={
 'phone':r'(?<!\d)\(?\d{3}\)?[-. ]\d{3}[-.]\d{4}(?!\d)',
 'street':r'sotelo|\b\d{3,6}\s+[A-Z][a-z]+\s+(Drive|Dr\.|Street|St\.|Avenue|Ave\.|Road|Rd\.|Lane|Ln\.|Court|Ct\.|Boulevard|Blvd\.?)\b',
 'birth':r'1985|july\s+18|07/18|7/18/',
 'email_handle':r'[REDACTED]|stoniestglobe|@gmail\.com',
}
def pdftext(p): return subprocess.run(['pdftotext','-layout',p,'-'],capture_output=True,text=True).stdout
def pdftext_raw(p): return subprocess.run(['pdftotext',p,'-'],capture_output=True,text=True).stdout
def pages(p):
    o=subprocess.run(['pdfinfo',p],capture_output=True,text=True)
    m=re.search(r'^Pages:\s+(\d+)',o.stdout,re.M); return (int(m.group(1)) if m else None), o.returncode
def scan(text, pats, flags=re.I):
    hits={}
    for k,p in pats.items():
        L=[l.strip()[:220] for l in text.splitlines() if re.search(p,l,flags)]
        if L: hits[k]=L
    return hits
def count_claims(t):
    a=re.search(r'7\.\s*CLAIMS',t); b=re.search(r'8\.\s*ABSTRACT',t)
    if not a or not b: return None, 'section markers not found'
    sec=t[a.end():b.start()]
    nums=[int(m.group(1)) for m in re.finditer(r'(?m)^\s*(\d{1,3})\.\s+\S',sec)]
    n=0
    for x in nums:
        if x==n+1: n=x
    return n, 'sequential 1..%d (raw numbered lines %d)'%(n,len(nums))
TEXT_EXT=('.md','.txt','.csv','.json','.html','.py','.svg','.tex')
res={}
for d,c in cfg.items():
    P=B+c['folder']+'/'; r={'docket':d,'folder':c['folder']}
    sp=P+c['spec_pdf']; dp=P+c['draw_pdf']; md=B+c['spec_md']
    r['spec_pdf']=c['spec_pdf']; r['draw_pdf']=c['draw_pdf']
    r['spec_pdf_exists']=os.path.exists(sp); r['draw_pdf_exists']=os.path.exists(dp)
    r['spec_pages'],rc1=pages(sp); r['draw_pages'],rc2=pages(dp)
    r['pdfinfo_rc']=[rc1,rc2]
    r['total_pages']=(r['spec_pages'] or 0)+(r['draw_pages'] or 0)
    tl=pdftext(sp); tr=pdftext_raw(sp); r['pdftext_len']=len(tr)
    r['spec_sha']=hashlib.sha256(open(sp,'rb').read()).hexdigest()
    mdt=open(md,encoding='utf-8',errors='replace').read()
    r['dash_md']=len(DASH.findall(mdt)); r['dash_pdf']=len(DASH.findall(tr)); dt=pdftext(dp); r['dash_draw_pdf']=len(DASH.findall(dt))
    n,how=count_claims(tr); r['claims_pdf']=n; r['claims_pdf_how']=how
    nm,_=count_claims(mdt); r['claims_md']=nm
    r['claims_cfg']=len(c['claims'])
    s=summ.get(d,{}); r['claims_summary']=int(s['claims_total']) if s else None
    r['summary_spec_pages']=int(s['spec_pages']); r['summary_draw_pages']=int(s['drawing_pages']); r['summary_sha']=s['rebuilt_pdf_sha256']
    r['backup_exists']=os.path.isdir(P+'backups/pre-phase3-claims-20261211')
    r['backup_files']=sum(len(f) for _,_,f in os.walk(P+'backups/pre-phase3-claims-20261211'))
    ck={}
    for f in sorted(os.listdir(P)):
        if re.match(r'(SHA256SUMS|CHECKSUMS).*\.txt$',f):
            o=subprocess.run(['sha256sum','-c',f],cwd=P,capture_output=True,text=True)
            okn=o.stdout.count(': '+'O'+'K'); bad=[l for l in (o.stdout+o.stderr).splitlines() if not l.endswith(': '+'O'+'K')]
            ck[f]={'rc':o.returncode,'npass':okn,'bad':bad[:10]}
    r['checksums']=ck
    # leak scan current files (outside backups/ and superseded*)
    cur_hits={}; old_hits={}; nfiles=0; nold=0
    for root,ds,fs in os.walk(P):
        rel=os.path.relpath(root,P)
        isold = rel.startswith('backups') or rel.startswith('superseded')
        for f in fs:
            fp=os.path.join(root,f)
            if f.endswith('.pdf'): t=pdftext_raw(fp)
            elif f.endswith(TEXT_EXT): t=open(fp,encoding='utf-8',errors='replace').read()
            else: continue
            h=scan(t,SEALED); h.update(scan(t,PERSONAL))
            if isold: nold+=1
            else: nfiles+=1
            if h: (old_hits if isold else cur_hits)[os.path.relpath(fp,P)]=h
    r['leak_files_scanned_current']=nfiles; r['leak_files_scanned_backup']=nold
    r['leak_hits_current']=cur_hits; r['leak_hits_backup_count']=len(old_hits); r['leak_hits_backup_files']=sorted(old_hits)[:40]
    # spec-pdf specific
    r['spec_pdf_hits']=scan(tr,{**SEALED,**PERSONAL})
    r['serials']=sorted(set(re.findall(r'64/2\d\d,\d\d\d',mdt+tr)))
    # windows for serial checks
    win=[]
    for m in re.finditer(r'64/2\d\d,\d\d\d',tr.replace('\n',' ')):
        T=tr.replace('\n',' '); win.append((m.group(0),T[max(0,m.start()-90):m.end()+60]))
    r['serial_windows']=win
    # claims text in pdf that cite serials
    a=re.search(r'7\.\s*CLAIMS',tr); b=re.search(r'8\.\s*ABSTRACT',tr)
    sec=tr[a.end():b.start()] if a and b else ''
    cs=[]
    for m in re.finditer(r'(?ms)^\s*(\d{1,3})\.\s+(.*?)(?=^\s*\d{1,3}\.\s+|\Z)',sec):
        ss=re.findall(r'64/2\d\d,\d\d\d',m.group(2).replace('\n',' '))
        if ss: cs.append([int(m.group(1)),sorted(set(ss))])
    r['claims_citing_serials']=cs
    r['placeholder_lines_md']=[l.strip()[:200] for l in mdt.splitlines() if re.search(r'placeholder',l,re.I)]
    for f in ('README.md','FILING-CARD.md','PN-9C-filing-card.md'):
        if os.path.exists(P+f):
            t=open(P+f).read(); r.setdefault('card_claim_mentions',{})[f]=[l.strip()[:200] for l in t.splitlines() if re.search(r'claim',l,re.I)][:8]
    r['top_level_files']=sorted(os.listdir(P))
    res[d]=r
    print(d, r['spec_pages'], r['draw_pages'], r['claims_pdf'], r['claims_summary'], r['dash_md'], r['dash_pdf'], len(cur_hits), {k:v['rc'] for k,v in ck.items()}, r['backup_exists'], flush=True)
# report folders
rep={}
for F in ('PUBLIC-CEILING-AND-BENCHMARKS-DEC11','FULL-PRIOR-ART-SWEEP-DEC11','COMBINED-CLAIMS-REVIEW-DEC11'):
    hits={}; n=0
    for root,ds,fs in os.walk(B+F):
        for f in fs:
            fp=os.path.join(root,f)
            if f.endswith('.pdf'): t=pdftext_raw(fp)
            elif f.endswith(TEXT_EXT): t=open(fp,encoding='utf-8',errors='replace').read()
            else: continue
            n+=1; h=scan(t,{**SEALED,**PERSONAL}); d2=len(DASH.findall(t))
            if h or d2: hits[os.path.relpath(fp,B)]={'hits':h,'dashes':d2}
    rep[F]={'files':n,'hits':hits}
    print(F,n,len(hits),flush=True)
json.dump({'packets':res,'reports':rep},open(OUT+'scan-results.json','w'),indent=1)
os.chmod(OUT+'scan-results.json',0o600)
