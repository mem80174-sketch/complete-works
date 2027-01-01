#!/usr/bin/env python3
# Day-1 audit report generator (Dec 11, 2026). Writes only into the two audit folders.
import json, csv, re, os, subprocess, datetime
B='/workspace/legal/09-new-ideas/'; L='/workspace/legal/'
PRIV=L+'trade-secrets-private/DAY1-PRIVATE-AUDIT-DEC11/'; PUB=B+'DAY1-FULL-AUDIT-DEC11/'
J=json.load(open(PRIV+'scan-results.json')); SC=json.load(open(PRIV+'serial-crosscheck.json')); PX=json.load(open(PRIV+'private-crosscheck.json'))
cfg=json.load(open(B+'COMBINED-CLAIMS-REVIEW-DEC11/scripts/phase3-claims.json'))
summ={r['docket']:r for r in csv.DictReader(open(B+'COMBINED-CLAIMS-REVIEW-DEC11/PACKET-BUILD-SUMMARY.csv'))}
STRICT=re.compile(r'syldrun|switch-?off\b|holdgate|hold-gate|capsule|light[- ]?beings?|\bbible\b|lesser[- ]reality|projectile|\bstun\b|\bstunn?(ing|er)\b|warhead|nuclear|fallout|\bblast\b|transmut',re.I)
PERS=re.compile(r'(?<!\d)\(?\d{3}\)?[-. ]\d{3}[-.]\d{4}(?!\d)|sotelo|july\s+18|07/18|7/18/|[REDACTED]|stoniestglobe|@gmail\.com',re.I)
def pdft(p): return subprocess.run(['pdftotext',p,'-'],capture_output=True,text=True).stdout
TEXT_EXT=('.md','.txt','.csv','.json','.html','.py','.svg','.tex')
rows=[]; priv_pk={}
card_vals={}
for d,r in J['packets'].items():
    c=cfg[d]; P=B+c['folder']+'/'
    up={}
    for f in (c['spec_pdf'],c['draw_pdf']):
        t=pdft(P+f); up[f]={'strict':[l.strip() for l in t.splitlines() if STRICT.search(l)],'pers':[l.strip() for l in t.splitlines() if PERS.search(l)]}
    up_strict=sum(len(v['strict']) for v in up.values()); up_pers=sum(len(v['pers']) for v in up.values())
    sup=[]
    for root,ds,fs in os.walk(P):
        rel=os.path.relpath(root,P)
        if rel.startswith('backups') or rel.startswith('superseded'): continue
        for f in fs:
            rp=os.path.normpath(os.path.join(rel,f))
            if rp in (c['spec_pdf'],c['draw_pdf']): continue
            fp=P+rp
            if f.endswith('.pdf'): t=pdft(fp)
            elif f.endswith(TEXT_EXT): t=open(fp,encoding='utf-8',errors='replace').read()
            else: continue
            hits=sorted(set(m.group(0).lower() for m in STRICT.finditer(t)))
            vt=sorted(set(m.group(0).lower() for m in re.finditer(r'trumpet|JX-PPA-052',t,re.I)))
            if hits or vt: sup.append([rp,hits,vt])
    # card values
    cv=None
    for f in os.listdir(P):
        if re.search(r'filing-card\.md$',f,re.I):
            for l in open(P+f):
                m=re.search(r'Specification PDF:\s*\**(\d+) pages\**,\s*(\d+) claims',l)
                if m: cv=(int(m.group(1)),int(m.group(2)))
    if d=='JX-PPA-040':
        for l in open(P+'FILING-CARD.md'):
            m=re.search(r'Upload 1:.*?\((\d+) pages, (\d+) claims\)',l)
            if m: cv=(int(m.group(1)),int(m.group(2)))
    ck=r['checksums']; ckparts=[]
    for k,v in ck.items():
        tot=v['npass']+sum(1 for b in v['bad'] if b.endswith('FAILED'))
        ckparts.append('%s %s %d/%d'%(k,'pass' if v['rc']==0 else 'FAIL',v['npass'],tot))
    current = {'JX-PPA-040':'SHA256SUMS-DEC11-v8.txt'}.get(d, 'CHECKSUMS.txt' if 'CHECKSUMS.txt' in ck and 'SHA256SUMS.txt' not in ck else 'SHA256SUMS.txt')
    cur_pass = ck[current]['rc']==0
    s=summ[d]
    cites=r['claims_citing_serials']
    flags=[]
    if d=='JX-PPA-050': flags.append('public civil-defense shelter citation text in spec (project to decide); thin independents 32 and 35')
    if d=='JX-PPA-064': flags.append('HZMB width 37.95 m (spec table, LISTING) vs 38 m (Phase 2 page)')
    if d=='JX-PPA-048': flags.append('section 6.15.7 still calls claims placeholders (2 mentions)')
    if d=='JX-PPA-043': flags.append('1 placeholder line, about ASSUMED load inputs, not claims')
    if d=='JX-PPA-047': flags.append('merge into 045 undecided')
    if d=='JX-PPA-045': flags.append('may absorb 047')
    if d=='JX-PPA-040': flags.append('legacy SHA256SUMS.txt fails 3 files; 6 older DEC10 manifests fail; FILING-CARD upload list names v5 spec; unversioned spec/drawings PDFs differ from v8/v5; no blank SB/15A in folder')
    if d=='JX-PPA-062': flags.append('claim 22 refers to incorporated applications without a number; spec has a no-military-use safeguard (public text)')
    if cv and (cv[0]!=r['spec_pages'] or cv[1]!=r['claims_pdf']): flags.append('filing card shows older numbers')
    if sup: flags.append('%d non-upload support files carry flagged terms (see private audit)'%len(sup))
    row=dict(docket=d,folder=c['folder'],short_name=s['plain_english_name'],spec_pdf=c['spec_pdf'],drawings_pdf=c['draw_pdf'],
      spec_pages=r['spec_pages'],drawing_pages=r['draw_pages'],total_pages=r['total_pages'],under_100='yes' if r['total_pages']<100 else 'NO',
      pdfinfo_readable='yes' if r['pdfinfo_rc']==[0,0] and r['pdftext_len']>0 else 'NO',
      claims_in_pdf=r['claims_pdf'],claims_in_summary_csv=r['claims_summary'],claims_match='yes' if r['claims_pdf']==r['claims_summary']==r['claims_md'] else 'NO',
      independent=s['independent'],dependent=s['dependent'],pages_match_summary='yes' if (r['spec_pages'],r['draw_pages'])==(r['summary_spec_pages'],r['summary_draw_pages']) else 'NO',
      spec_pdf_sha256_match_summary='yes' if r['spec_sha']==r['summary_sha'] else 'NO',
      dash_spec_source=r['dash_md'],dash_spec_pdf=r['dash_pdf'],dash_drawings_pdf=r['dash_draw_pdf'],
      upload_files_flagged_lines=up_strict,upload_files_personal_data_lines=up_pers,nonupload_files_flagged=len(sup),
      current_manifest=current,current_manifest_result='pass' if cur_pass else 'FAIL',all_manifests='; '.join(ckparts),
      backup_pre_phase3_exists='yes' if r['backup_exists'] else 'NO',backup_files=r['backup_files'],
      filing_card_pages_claims=('%d pages / %d claims'%cv) if cv else 'not stated',
      filing_card_current='yes' if cv and cv==(r['spec_pages'],r['claims_pdf']) else 'NO',
      claims_citing_filed_numbers=' '.join('c%d(%s)'%(n,'+'.join(x)) for n,x in cites) or 'none',
      serial_mentions=SC[d]['serial_mentions'],serials_not_in_inventory=len(SC[d]['not_in_inventory']),name_number_pairs_checked=SC[d]['name_pairs_checked'],name_number_mismatches=len(SC[d]['mismatches']),
      flags=' | '.join(flags) or 'none')
    rows.append(row); priv_pk[d]={'upload':up,'support':sup,'backup_hit_files':r['leak_hits_backup_count'],'backup_files_list':r['leak_hits_backup_files']}
with open(PUB+'UNFILED-21-AUDIT.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
json.dump(priv_pk,open(PRIV+'packet-flag-detail.json','w'),indent=1); os.chmod(PRIV+'packet-flag-detail.json',0o600)
# filed apps inventory
rh=list(csv.DictReader(open(B+'filed-check-/PATENT-CENTER-RECEIPT-HISTORY-.csv')))
sub={r['application_number']:r for r in csv.DictReader(open(B+'aia122-/submit-/SUBMIT-RESULTS-.csv'))}
fc={}
for l in open(B+'filed-check-/FILED-CHECK-.md'):
    if re.match(r'\|\s*\d+\s*\|',l):
        c2=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c2)>8 and c2[2].startswith('64/'): fc[c2[2]]=dict(filing=c2[1],filed_pt=c2[6],pages=c2[8])
def et2pt(s):
    m=re.match(r'(\d\d)/(\d\d)/(\d{4}) (\d+):(\d\d):(\d\d) (AM|PM) ET',s)
    if not m: return ''
    mo,da,y,h,mi,se,ap=m.groups(); h=int(h)%12+(12 if ap=='PM' else 0)
    t=datetime.datetime(int(y),int(mo),int(da),h,int(mi),int(se))-datetime.timedelta(hours=3)
    return t.strftime('%b %d, %Y %I:%M:%S %p PT').replace(' 0',' ')
def short(t):
    t=t.split(':')[0]
    t=re.sub(r'\s+and\s+its build-chain ladder','',t)
    t=re.sub(r'(?i)hex-capsule','hex',t)
    return (t[:110]+'...') if len(t)>110 else t
inv=[]
for r in rh:
    a=r['Application #']; y,mo,da=int(r['Receipt date'][6:]),int(r['Receipt date'][:2]),int(r['Receipt date'][3:5])
    dl=datetime.date(y+1,mo,da)
    s=sub.get(a,{})
    inv.append(dict(filing=fc.get(a,{}).get('filing',''),docket_as_filed=r['Attorney docket #'],application_number=a,patent_center_number=r['Patent Center #'],
      receipt_date_patent_center=r['Receipt date'],filed_time_pt_from_filed_check=fc.get(a,{}).get('filed_pt',''),
      twelve_month_nonprovisional_pct_deadline=dl.strftime('%Y-%m-%d'),deadline_weekday=dl.strftime('%A'),
      aia122_cnREDACTED=('submitted' if s.get('submitted')=='yes' else 'NOT submitted: '+s.get('reason_not_submitted','')),aia122_receipt_pt=et2pt(s.get('receipt_datetime','')),aia122_confirmation=s.get('confirmation',''),
      local_spec_pages=fc.get(a,{}).get('pages',''),short_title=short(r['Title'])))
inv.sort(key=lambda x:(x['twelve_month_nonprovisional_pct_deadline'],x['application_number']))
with open(PUB+'FILED-APPS-INVENTORY.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(inv[0].keys())); w.writeheader(); w.writerows(inv)
json.dump({'rows':rows,'inv':inv},open(PRIV+'gen-data.json','w'),indent=1); os.chmod(PRIV+'gen-data.json',0o600)
print('rows',len(rows),'inv',len(inv))
import collections
print(collections.Counter(x['twelve_month_nonprovisional_pct_deadline']+' '+x['deadline_weekday'] for x in inv))
for x in rows: print(x['docket'],x['total_pages'],x['claims_in_pdf'],x['current_manifest_result'],x['upload_files_flagged_lines'],x['upload_files_personal_data_lines'],x['nonupload_files_flagged'],x['filing_card_pages_claims'],x['filing_card_current'])
for x in inv[:3]+inv[-2:]: print(x)
