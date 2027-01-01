import sys,json,re,time,os;sys.path.insert(0,os.path.dirname(__file__));import ppubs,html
def clean(s): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
out={}
if os.path.exists('raw/docs.json'): out=json.load(open('raw/docs.json'))
for g in sys.argv[1:]:
    if g in out: continue
    try: d=ppubs.doc(g)
    except Exception as e: print('ERR',g,e); continue
    cl=clean(d.get('claimsHtml'))
    m=re.search(r'1\s*\.\s*(.{0,1500}?)(?=\s2\s*\.\s)',cl)
    out[g]=dict(guid=g,title=clean(d.get('inventionTitle')),pd=(d.get('datePublished') or '')[:10],fd=((d.get('applicationFilingDate') or [''])[0] or '')[:10],
      app=d.get('applicationNumber'),applicant=d.get('applicantName'),assignee=d.get('assigneeName'),inventors=d.get('inventorsName') or d.get('inventorsShort'),
      kind=d.get('kindCode'),type=d.get('type'),abstract=clean(d.get('abstractHtml'))[:1500],claim1=(m.group(1) if m else cl[:1500]),
      continuity=clean(str(d.get('continuityData')))[:600],priority=str(d.get('priorityClaimsDate'))[:200],relfd=str(d.get('relatedApplFilingDate'))[:300],
      desc_len=len(clean(d.get('descriptionHtml'))))
    print(g,out[g]['title'][:70]); time.sleep(6)
json.dump(out,open('raw/docs.json','w'),indent=1)
