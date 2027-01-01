
import re,sys,os
D='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
T={i:re.sub(r'\s+',' ',open(D+f'{i:02d}.txt',errors='replace').read()) for i in range(1,62)}
for q in sys.argv[1:]:
    res=[]
    ex=''
    for i,t in T.items():
        ms=list(re.finditer(q,t,re.I))
        if ms:
            res.append(f'{i}:{len(ms)}')
            if not ex and i>18: ex=t[max(0,ms[0].start()-60):ms[0].end()+140]; exn=i
    print(q,'=>',' '.join(res)[:250]); 
    if ex: print('    ',exn,ex)
