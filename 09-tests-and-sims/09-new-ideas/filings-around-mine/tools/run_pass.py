import sys,json,time;sys.path.insert(0,'tools');import ppubs
import importlib
mod=importlib.import_module(sys.argv[1]); Q=mod.Q
a,b=sys.argv[2],sys.argv[3]; outf=sys.argv[4]
out={};log=[]
for key,label,q in Q:
    full=f'({q}) AND @pd>="{a}"<="{b}"'
    try:
        d=ppubs.search(full,500); n=d['numFound']; pats=d.get('patents') or []
    except Exception as e:
        n='ERR '+str(e)[:150]; pats=[]
    log.append(dict(key=key,label=label,query=full,num=n))
    print(key,label,'|',n,flush=True)
    for p in pats:
        g=p['guid']; r=out.setdefault(g,dict(guid=g,title=p.get('inventionTitle'),pd=(p.get('datePublished') or '')[:10],fd=((p.get('applicationFilingDate') or [''])[0] or '')[:10],app=p.get('applicationNumber'),applicant=p.get('applicantName'),assignee=p.get('assigneeName'),inv=p.get('inventorsShort'),type=p.get('type'),cpc=p.get('cpcInventiveFlattened'),hits=[]))
        r['hits'].append(f'{key}:{label}')
    time.sleep(0.4)
json.dump(dict(log=log,hits=out),open(outf,'w'),indent=1)
print('unique',len(out))
