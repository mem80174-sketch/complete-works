""": extend the engines-per-hole walk past the end of the PUBLIC best-known packing table (n<=20) as run work.
Computed this pass: smallest container radius R (unit engine radius) found by a penalty optimiser with restarts, for n = 1..60.
A computed packing is FEASIBLE (an upper bound on the best ratio); validated against the PUBLIC table for n <= 20. Not the number."""
import numpy as np, json, sys
sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4448u
from scipy.optimize import minimize
def solve(n,restarts=40,seed=0):
    if n==1: return 1.0
    rng=np.random.default_rng(seed+n); best=None
    for r in range(restarts):
        R0=1.1*np.sqrt(n/0.82)+0.2
        ang=rng.uniform(0,2*np.pi,n); rad=np.sqrt(rng.uniform(0,1,n))*(R0-1)
        x0=np.concatenate([rad*np.cos(ang),rad*np.sin(ang),[R0]])
        iu=np.triu_indices(n,1)
        for mu in (10.0,100.0,1e3,1e4,1e5):
            def f(z):
                p=z[:2*n].reshape(2,n).T; R=z[-1]
                D=p[:,None,:]-p[None,:,:]; d=np.sqrt((D**2).sum(-1))+np.eye(n)
                o=np.clip(2-d,0,None); np.fill_diagonal(o,0)
                rn=np.sqrt((p**2).sum(1))+1e-12; b=np.clip(rn+1-R,0,None)
                val=R+mu*(0.5*(o**2).sum+(b**2).sum)
                g=np.zeros_like(p)
                g+=mu*(-2*((o/d)[:,:,None]*D).sum(1))
                g+=mu*(2*b/rn)[:,None]*p
                gR=1-mu*2*b.sum
                return val,np.concatenate([g.T.ravel,[gR]])
            x0=minimize(f,x0,jac=True,method='L-BFGS-B',options={'maxiter':5000}).x
        p=x0[:2*n].reshape(2,n).T; d=np.sqrt(((p[:,None,:]-p[None,:,:])**2).sum(-1))[iu]
        s=d.min/2 if n>1 else 1   # rescale so no overlap remains -> feasible
        R=(np.sqrt((p**2).sum(1)).max+s)/s
        if best is None or R<best: best=R
    return float(best)
PUB={1:1.0,2:2.0,3:2.1547,4:2.4142,5:2.7013,6:3.0,7:3.0,8:3.3048,9:3.6131,10:3.8130,11:3.9238,12:4.0296,13:4.2361,14:4.3284,15:4.5213,16:4.6154,17:4.7920,18:4.8637,19:4.8637,20:5.1223}
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 60
out={}
for n in range(1,NMAX+1):
    R=solve(n,restarts=30 if n<=30 else 12); out[n]={'R_over_r_computed':round(R,4),'hole_fill_computed':round(n/R**2,4)}
    if n in PUB: out[n]['R_over_r_PUBLIC_best_known']=PUB[n]; out[n]['computed_minus_public']=round(R-PUB[n],4)
    print(n,out[n],flush=True)
json.dump({'note':__doc__,'table':out},open('/workspace/legal/09-new-ideas/full-run-/PACKING-EXT-.json','w'),indent=1)
