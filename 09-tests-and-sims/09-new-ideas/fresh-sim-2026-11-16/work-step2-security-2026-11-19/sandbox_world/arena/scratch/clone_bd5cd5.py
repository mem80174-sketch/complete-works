"""phoropter search library (EYE-1). See eye_search.py for the experiment."""
import itertools
class Counter:
    def __init__(s,f): s.f=f; s.n=0; s.cache={}
    def __call__(s,p):
        if p not in s.cache: s.n+=1; s.cache[p]=s.f(p)
        return s.cache[p]
def phoropter(F,sp,start,pairs=False,order=None,rng=None):
    """returns best, J, evaluations. F counts unique evaluations."""
    b=tuple(start); j=F(b); n=len(sp)
    wheels=list(range(n)) if order is None else order
    while True:
        moved=False
        for i in wheels:                                # one wheel at a time, A (champion) vr B (next lens)
            for v in sp[i][1]:
                if v==b[i]: continue
                p=list(b); p[i]=v; jj=F(tuple(p))
                if jj>j*(1+1e-12): b,j,moved=tuple(p),jj,True
        if not moved:
            if not pairs: break
            for i1,i2 in itertools.combinations(wheels,2):   # pass 2: cycle two wheels together
                for a1 in sp[i1][1]:
                    for a2 in sp[i2][1]:
                        p=list(b); p[i1]=a1; p[i2]=a2; jj=F(tuple(p))
                        if jj>j*(1+1e-12): b,j,moved=tuple(p),jj,True
            if not moved: break
    return b,j
