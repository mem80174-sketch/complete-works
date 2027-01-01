import sys,json,re,csv
sys.path.insert(0,'/workspace/legal/09-new-ideas/maxed-audit-/scripts')
from classify import *
OUT='/workspace/legal/09-new-ideas/improve-sizing-/outputs/'
rows=[x for x in csv.DictReader(open('/workspace/legal/09-new-ideas/maxed-audit-/MAXED-AUDIT-ROWS-.csv')) if x['tech_tag']=='ROOM TO IMPROVE']
res={}
for x in rows:
    n=int(x['row'])
    ss=sims.get(n,[])
    trig=None
    for k,v in ss:
        if vhead(v) in('PARTIAL','MIXED') or ('FAIL' in vhead(v) and any(vhead(v2)=='PASS' for k2,v2 in ss)) or re.search(r'WEAK SPOT|FLAG at|still (needs|assumption|open)|needs_sim|unless',v):
            trig=k;break
    res[n]={'name':x['name'],'basis':x['basis'],'manual':n in MANUAL,'trigger_sim':trig,'sims':[k for k,v in ss],'heat':heat.get(n),'twelve':x['twelve_month_date'],'filing':x['filing_status'],'app':x['app'],'master':master.get(n,'')[:1500]}
json.dump(res,open(OUT+'room42.json','w'),indent=1,default=str)
from collections import Counter
print(Counter(v['trigger_sim'] for v in res.values()))
for n,v in res.items(): print(n,v['trigger_sim'],v['manual'],'heat' if (v['heat'] or {}).get('heat_type')=='engine_exhaust' else '')
