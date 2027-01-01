
import json,re,sys
rows=json.load(open('/workspace/legal/every-invention-audit-2026-12-29/work_master.json'))
best={}
for n,i,c in rows:
    if n not in best: best[n]=(i,c)
json.dump(best, open('/workspace/legal/every-invention-audit-2026-12-29/work_master1.json','w'))
a,b=int(sys.argv[1]),int(sys.argv[2]); w=int(sys.argv[3])
for n in range(a,b+1):
    i,c=best[str(n)] if str(n) in best else best[n]
    t=re.sub(r'\s+',' ',c[0])
    if len(t)<14 and len(c)>1: t=t+' '+c[1]
    allt=' '.join(c)
    apps=sorted(set(re.findall(r'64/2(\d\d,\d{3})',allt)))
    fl=''
    m=re.search(r'(Dropped|DECLINED|declined|SCRAPPED|scrapped|not filed|TRADE SECRET|sealed|SEALED)', allt)
    print(f"{n} {t[:w]} {'@'+','.join(apps) if apps else ''} {m.group(1) if m else ''}")
