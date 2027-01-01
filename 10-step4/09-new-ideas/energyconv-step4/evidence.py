import re,json
from msgs_all import load
from etopics import ROUTES,MATS
M=load(); ev={}
for k,p in {**ROUTES,**MATS}.items():
    r=re.compile(p,re.I); hits=[m for m in M if r.search(m['txt'])]
    ev[k]={'n':len(hits),'earliest':[(h['id'],h['date'][:30],re.sub(r'\s+',' ',h['txt'])[:260]) for h in hits[:3]]}
json.dump({'n_msgs':len(M),'last':M[-1]['id'],'ev':ev},open('EVIDENCE-ENERGY.json','w'),indent=1,ensure_ascii=False)
print(len(M),M[-1]['id'])
for k,v in ev.items(): print(k,v['n'],'|',v['earliest'][0][0] if v['earliest'] else 'NONE','|',v['earliest'][0][2][:110] if v['earliest'] else '')
