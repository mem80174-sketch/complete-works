
import re, os, sys
D='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
n=int(sys.argv[1]); pat=sys.argv[2]; lim=int(sys.argv[3]) if len(sys.argv)>3 else 80
L=open(D+f'{n:02d}.txt',encoding='utf-8',errors='replace').read().split('\n')
c=0
for i,l in enumerate(L,1):
    if re.search(pat,l):
        print(i, re.sub(r'\s+',' ',l.strip())[:170]); c+=1
        if c>=lim: break
