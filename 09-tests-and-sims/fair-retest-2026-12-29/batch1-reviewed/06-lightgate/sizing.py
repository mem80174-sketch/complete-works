# Supplementary: shared resonance rate normalized by the number of resonance pairs, with equal mean loop length.
import numpy as np, json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
phi=(1+5**0.5)/2; rng=np.random.default_rng(1)
def rate(Ls,band=0.05,tol=2e-6):
    Ls=np.array(Ls,float); Ls=Ls/Ls.mean()*5000
    res=[np.arange(math.ceil((1-band/2)*L),math.floor((1+band/2)*L)+1)/L for L in Ls]
    cnt=0; pairs=0
    for i in range(7):
        for j in range(i+1,7):
            a,b=res[i],res[j]; k=np.clip(np.searchsorted(b,a),1,len(b)-1)
            d=np.minimum(abs(b[k]-a),abs(b[k-1]-a)); cnt+=(d<tol).sum(); pairs+=len(a)*len(b)
    exp=pairs*2*tol/band
    return float(cnt/exp)
S={'equal':[1]*7,'integer':range(1,8),'fib':(1,2,3,5,8,13,21),'golden':[phi**i for i in range(7)],
   'golden_quarter':[phi**(i/4) for i in range(7)],'sqrt2':[2**(i/2) for i in range(7)],'e':[math.e**(i/4) for i in range(7)],
   'prime':(101,103,107,109,113,127,131)}
R={k:rate(list(v)) for k,v in S.items()}
r=[rate(rng.uniform(1,2,7)) for _ in range(30)]
R['random_mean']=float(np.mean(r)); R['random_min']=float(min(r)); R['random_max']=float(max(r))
json.dump(R,open('sizing.json','w'),indent=1); print(R)
