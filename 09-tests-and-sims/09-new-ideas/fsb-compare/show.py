import re,sys
from scan import *
cons=sys.argv[1].split(',')
specs_=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2]!='all' else [n for n in S if n!='PPA-FS-B']
mx=int(sys.argv[3]) if len(sys.argv)>3 else 450
for n in specs_:
    for k in cons:
        for pg,s in S[n]:
            if k=='solidshort':
                ok=re.search(r'\bshort',s,re.I) and re.search(r'\bsolid',s,re.I)
            else: ok=re.search(C[k],s,re.I)
            if ok: print(f'[{n} p{pg} {k}] {s[:mx]}')
