import json,sys,re
A={a['id']:a for a in json.load(open('/workspace/legal/fair-retest-2026-12-29/batch3-other/all.json'))}
n=int(sys.argv[2]) if len(sys.argv)>2 else 1500
for i in sys.argv[1].split(','):
    a=A[int(i)]
    print('=====',i,a['name'])
    print('claim:',a['claim'],'| base:',a['base'],'| finding:',a['tf'])
    for e in a['ev'].split('; '):
        m=re.match(r'(.*?):(\d+)(?:-(\d+))?$',e)
        if not m: print('  ?',e); continue
        p,s,t=m.group(1),int(m.group(2)),int(m.group(3) or m.group(2))
        try: L=open(p,errors='ignore').read().split('\n')
        except Exception as x: print('  missing',p); continue
        txt='\n'.join(L[s-1:max(t,s+15)])
        txt=re.sub(r'\s+',' ',txt)
        print(' --',e.replace('/workspace/legal/','').replace('filings-rigor-review-2026-12-28/work/txt/',''),':',txt[:n])
