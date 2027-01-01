from classify import *
import csv, collections, datetime
OUT='repo-path/legal/09-new-ideas/maxed-audit-/'
APPDATE={}
for a in ['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6','PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G','PPA-14','PPA-15']: APPDATE[a]=('Nov 23, 2026','Nov 23, 2027')
APPDATE['PPA-16']=('Nov 24, 2026','Nov 24, 2027'); APPDATE['PPA-17']=('Nov 24, 2026','Nov 24, 2027')
APPDATE['PPA-18']=('Nov 25, 2026 (USPTO ET date)','Nov 26, 2027 (Nov 25 is Thanksgiving; do not rely on it)')
for a in ['PPA-20C','PPA-19','PPA-20A','PPA-20B','PN-4','PN-3','PN-6','PPA-20D','PN-7']: APPDATE[a]=('Nov 30, 2026 (ET)','Nov 30, 2027')
for a in ['PN-8A','PN-8BC','PN-8D','PN-8E1','PN-8E2']: APPDATE[a]=('Dec 1, 2026 (ET; Nov 30 9:06-)','Dec 1, 2027')
HEADROOM=set(['PPA-1','PPA-2','PPA-3','PPA-4','PPA-5','PPA-6','PPA-FS-A','PPA-FS-B','PPA-FS-C','PPA-FS-D','PPA-FS-E','PPA-FS-F','PPA-FS-G','PPA-14','PPA-15','PPA-16','PPA-17','PPA-18','PPA-19'])
def famnote(app):
    if app in HEADROOM: return 'STRENGTHEN-PASS (Nov 27): HEADROOM at conversion (stack filed matter into the NP)'
    if app in ('PPA-20A','PPA-20B'): return 'STRENGTHEN-PASS (Nov 27): build-detail drafts MAXED as standalone inventions'
    if app: return 'Filed after the Nov 27 STRENGTHEN-PASS; not rated there'
    return ''
rows=[]
for n in range(1,382):
    t=tech(n); fl=filing(n)
    app=''
    if fl[2]:
        m=re.match(r'(PPA-[0-9A-Z-]+|PN-[0-9A-Z]+)',fl[2]); app=m.group(1) if m else ''
    d=APPDATE.get(app,('',''))
    readiness=''
    if fl[0]=='PN-9A': readiness='READY - in PN-9A: numbers reproduced exactly in Dec 1 full run, claims approved Dec 1, 2026'
    elif n in (378,379): readiness='WAIT - new sim-only (ASSUMED inputs); counsel coverage open (ref-item-42); no measured gain; no new filing needed yet'
    elif n in H8: readiness='WAIT - held in PN-8H until counsel finishes export / secrecy-order review (, Nov 30, 2026)'
    elif n==320: readiness='WAIT - hold, counsel first; sims fail as stoppers'
    elif fl[0]=='UNFILED': readiness='NO FILING NEEDED - policy/security note; concept already in filed text'
    elif fl[0]=='SEALED': readiness='SEALED - not for filing'
    elif fl[0]=='NOTITEM': readiness='n/a - rule row'
    rows.append(dict(row=n,name=name(n),tech_tag=t[0],basis=t[1],evidence=t[2],needs_real_test='yes' if t[0]!='SEALED' and t[2]!='POLICY' else 'n/a',heat_lane=heatlane(n) if n not in SEALED else 'private',filing_tag=fl[0],filing_status=fl[1],app=fl[2],first_prov_date=d[0],twelve_month_date=d[1],conversion_note=famnote(app),readiness=readiness))
with open(OUT+'MAXED-AUDIT-ROWS-.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys)); w.writeheader; w.writerows(rows)
cnt=collections.Counter(r['tech_tag'] for r in rows); fcnt=collections.Counter(r['filing_tag'] for r in rows)
cross=collections.Counter((r['tech_tag'],r['filing_tag']) for r in rows)
import json; json.dump({'tech':cnt,'filing':fcnt,'cross':{'|'.join(k):v for k,v in cross.items}},open('/tmp/counts.json','w'))
print(cnt,fcnt); 
for k,v in sorted(cross.items): print(k,v)
ev=collections.Counter(r['evidence'] for r in rows); print(ev)
