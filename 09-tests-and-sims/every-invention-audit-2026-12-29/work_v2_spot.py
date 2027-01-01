import json,re,sys,os
O='/workspace/legal/every-invention-audit-2026-12-29/'
L='/workspace/legal/'
D=L+'filings-rigor-review-2026-12-28/work/txt/'
E=[json.loads(l) for l in open(O+'v1/work_entries.jsonl')]
def ex(p): return p.replace('T/',D).replace('N/',L+'09-new-ideas/').replace('S/',L+'trade-secrets-private/').replace('L/',L)
for a in sys.argv[1:]:
    e=E[int(a)-1]
    print('#####',a,e['sev'],e['name'][:70]); print('  T:',e['text'])
    for x in e['ev'].split(';'):
        x=x.strip(); p=ex(x); f=re.sub(r':[0-9,\- ]+$','',p); m=re.search(r':(\d+)(?:-(\d+))?',p[len(f):])
        if not m or not os.path.isfile(f): print('  --',x); continue
        s=int(m.group(1)); t=int(m.group(2) or s+3)
        Ls=open(f,errors='replace').read().split('\n')
        print('  --',x[-70:])
        n=0
        for k in range(s,min(t,s+40)+1):
            if k<=len(Ls) and Ls[k-1].strip():
                print('     ',k,Ls[k-1].strip()[:130]); n+=1
                if n>=4: break
