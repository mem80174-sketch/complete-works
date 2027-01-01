import re,json
from msgs_all import load
from topics import T
M=load()
ev={}
for k,p in T.items():
    r=re.compile(p,re.I); hits=[m for m in M if r.search(m['txt'])]
    ev[k]={'n':len(hits),'earliest':[(h['id'],h['date'],h['txt'][:300].replace('\n',' ')) for h in hits[:3]],'latest':[(h['id'],h['date'],h['txt'][:200].replace('\n',' ')) for h in hits[-2:]]}
json.dump(ev,open('EVIDENCE-TOPICS.json','w'),indent=1,ensure_ascii=False)
for k,v in ev.items():
    print(f"== {k}: {v['n']} msgs")
    for e in v['earliest'][:2]: print('   ',e[0],e[1][:22],'|',e[2][:200])
