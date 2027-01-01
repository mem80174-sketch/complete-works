import re,sys,glob
T='/workspace/legal/filings-rigor-review-2026-12-28/work/txt/'
F={}
for i in range(1,62):
    L=open(T+f'{i:02d}.txt',errors='replace').read().split('\n')
    # join into windows of 3 lines
    F[i]=L
def q(p,n=6):
    r=re.compile(p,re.I); hits=[]
    for i,L in F.items():
        last=-9
        for k in range(len(L)):
            w=' '.join(x.strip() for x in L[k:k+3])
            m=r.search(w)
            if m and k>last+2 and m.start()<len(L[k].strip())+1:
                hits.append((i,k+1,w[max(0,m.start()-60):m.end()+90])); last=k
    from collections import Counter
    print('##',p,dict(Counter(h[0] for h in hits)))
    for h in hits[:n]: print('  ',h)
for a in sys.argv[1:]: q(a)
