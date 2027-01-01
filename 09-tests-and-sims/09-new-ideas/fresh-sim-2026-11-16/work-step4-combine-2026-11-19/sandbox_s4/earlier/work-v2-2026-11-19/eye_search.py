"""EYE-1: phoropter-style pairwise better/worse cycling as a combine search method. The words: #0808 "...." and
 "."
Method: each knob is a 'lens wheel'. Pass 1: for each wheel, show option B against the current champion A, keep the better (A/B, 'worse or better'); cycle wheels until a whole cycle changes nothing.
Pass 2 ('new combos with the other cycled lenses'): pairs of wheels are cycled together the same way (champion vs every two-wheel combo), optional.  Evaluation counter included.
usage: eye_search.py -> ck/eye_search.json  (compares with the saved flag r6 best of the real combine; estimates)"""
import sys, os, json, itertools, random, time
sys.argv=["ultra_combine.py","1","flag"]; sys.path.insert(0,os.getcwd)
import ultra_combine as C
from multiprocessing import Pool
D6=json.load(open("../work-ultimate-2026-11-19/ck/combine_flag_r6.json"))["rows"]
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
        for i in wheels:                                # one wheel at a time, A (champion) vs B (next lens)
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
def cell(a):
    wl,tier,o,c=a; mmax=C.TIERS[tier]; sp=[(n,[x for x in v if n!="m" or x<=mmax]) for n,v in C.SP]
    base=C.ev(C.BASEP,wl,c,mmax); raw=lambda p: C.obj(C.ev(p,wl,c,mmax),o,base)
    ref=D6[f"{wl}|{tier}|{o}"][c]; out=dict(ref_J=ref["truth_J"])
    for name,pairs,start in (("P1_from_baseline",False,C.BASEP),("P1+pairs_from_baseline",True,C.BASEP)):
        F=Counter(raw); b,j=phoropter(F,sp,start,pairs); out[name]=dict(J=j,ratio=j/ref["truth_J"],evals=F.n,same_pick=list(b)==[str(x) if not isinstance(x,(int,float)) else x for x in ref["best"]] or list(map(str,b))==list(map(str,ref["best"])))
    return a,out
if __name__=="__main__":
    t0=time.time; sample=sys.argv_extra if hasattr(sys,"argv_extra") else None
    jobs=[(wl,t,o,c) for o in C.OBJS for wl in C.M.WL for t in C.TIERS for c in C.CK]
    if os.environ.get("EYE_SAMPLE"): jobs=jobs[::int(os.environ["EYE_SAMPLE"])]
    with Pool(7) as pl: R=dict(("|".join(a),o) for a,o in pl.map(cell,jobs,chunksize=2))
    json.dump(dict(cells=R,wall=time.time-t0,space_size=__import__("math").prod(len(v) for _,v in C.SP)),open("ck/eye_search.json","w"),indent=1,default=str)
    for k in ("P1_from_baseline","P1+pairs_from_baseline"):
        r=[v[k]["ratio"] for v in R.values]; e=[v[k]["evals"] for v in R.values]
        print(k,"cells",len(r),"min ratio %.4f mean %.4f"%(min(r),sum(r)/len(r)),"found >=0.999:",sum(x>=0.999 for x in r),"same pick:",sum(v[k]["same_pick"] for v in R.values),"evals mean %.0f max %d"%(sum(e)/len(e),max(e)))
    print("space",__import__("math").prod(len(v) for _,v in C.SP),"wall %.0f"%(time.time-t0))
