
import json,re,sys,os
rr=json.load(open('/workspace/legal/filings-rigor-review-2026-12-28/work/rows.json'))
want=set(int(x) for x in sys.argv[2:])
w=int(sys.argv[1])
cache={}
for r in rr:
    i=int(r['i'])
    if i not in want: continue
    print('=====',i,r['rigor'],'|',r['test'][:300])
    for seg in r['evidence'].split(';'):
        m=re.search(r'(/workspace/[^\s:;]+\.(?:py|cpp|md|csv|json|txt)):\s*([0-9,\- ]+)',seg)
        if not m: print('  ??',seg[:150]); continue
        p=m.group(1)
        if 'work/txt/' in p: continue
        if p not in cache:
            try: cache[p]=open(p,errors='replace').read().split('\n')
            except Exception as e: print('  MISSING',p); cache[p]=[]
        L=cache[p]
        print('  --',p.replace('/workspace/legal/','').replace('09-new-ideas/',''))
        n=0
        for part in m.group(2).split(','):
            part=part.strip()
            if not part: continue
            a=int(part.split('-')[0]); b=int(part.split('-')[-1])
            for k in range(a,min(b,a+3)+1):
                if 0<k<=len(L) and L[k-1].strip():
                    s=L[k-1].strip()
                    if s.startswith(('"""','#','from ','import ')) and b>a: continue
                    print('    ',k,s[:w]); n+=1
                    if n>=w//8: break
            if n>=w//8: break
