import numpy as np, pandas as pd, json
from scipy import stats
W='/workspace/ratio-rig-work'
rng=np.random.default_rng(718)
d=pd.read_csv(f'{W}/objects.csv')
obj=d[np.isfinite(d.M_total_Msun)&(d.ratio>0)].copy()
clean=obj[~obj.upper_limit].copy()
out={}
def em_gmm(X,k,ninit=15,iters=400):
    X=np.atleast_2d(X.T).T if X.ndim==1 else X
    n,p=X.shape; best=None
    for s in range(ninit):
        mu=X[rng.choice(n,k,replace=False)]; cov=np.array([np.cov(X.T).reshape(p,p)+1e-6*np.eye(p)]*k); w=np.ones(k)/k
        ll_old=-np.inf
        for it in range(iters):
            L=np.zeros((n,k))
            for j in range(k):
                L[:,j]=np.log(w[j]+1e-300)+stats.multivariate_normal(mu[j],cov[j],allow_singular=True).logpdf(X)
            m=L.max(1,keepdims=True); ll=(m[:,0]+np.log(np.exp(L-m).sum(1))).sum()
            R=np.exp(L-m); R/=R.sum(1,keepdims=True)
            Nk=R.sum(0)+1e-10; w=Nk/n; mu=(R.T@X)/Nk[:,None]
            for j in range(k):
                Z=X-mu[j]; cov[j]=(R[:,j][:,None]*Z).T@Z/Nk[j]+1e-4*np.eye(p)
            if abs(ll-ll_old)<1e-7: break
            ll_old=ll
        if best is None or ll>best[0]: best=(ll,w.copy(),mu.copy(),cov.copy())
    ll,w,mu,cov=best
    npar=(k-1)+k*p+k*p*(p+1)/2
    return dict(k=k,ll=ll,bic=-2*ll+npar*np.log(n),w=w.tolist(),mu=mu.tolist(),sd=[np.sqrt(np.diag(c)).tolist() for c in cov])
def gmm_scan(X,kmax=6):
    res=[em_gmm(X,k) for k in range(1,kmax+1)]
    b=np.array([r['bic'] for r in res]); return res,int(np.argmin(b))+1,b
def nmodes(x,h,grid):
    kde=stats.gaussian_kde(x,bw_method=h/np.std(x,ddof=1)); y=kde(grid)
    return int(((y[1:-1]>y[:-2])&(y[1:-1]>y[2:])).sum())
def silverman(x,B=500):
    grid=np.linspace(x.min()-1,x.max()+1,1500)
    lo,hi=1e-3,3*np.std(x)
    for _ in range(40):
        mid=(lo+hi)/2
        if nmodes(x,mid,grid)>1: lo=mid
        else: hi=mid
    hc=hi; var=np.var(x,ddof=1); cnt=0
    for b in range(B):
        xs=rng.choice(x,len(x))+hc*rng.normal(size=len(x))
        xs=x.mean()+(xs-x.mean())/np.sqrt(1+hc**2/var)
        if nmodes(xs,hc,grid)>1: cnt+=1
    return hc,cnt/B
def gap_test(x,hsmooth,B=2000):
    xs=np.sort(x); n=len(xs); a,b=int(0.05*n),int(0.95*n)
    g=np.diff(xs[a:b]); obs=g.max(); where=(xs[a:b][np.argmax(g)],xs[a:b][np.argmax(g)+1])
    cnt=0
    for _ in range(B):
        y=np.sort(rng.choice(x,n)+hsmooth*rng.normal(size=n)); gg=np.diff(y[a:b]).max()
        if gg>=obs: cnt+=1
    return obs,where,cnt/B
def bw_silverman(x): return 0.9*min(np.std(x,ddof=1),stats.iqr(x)/1.34)*len(x)**-0.2
for label,D in [('all_objects',obj),('clean_no_upper_limits',clean),('SPARC_only',obj[obj.cls.str.contains('SPARC')]),('dwarfs_only',obj[obj.cls.str.contains('McConnachie')]),('clusters_groups_only',obj[obj.cls.str.contains('cluster|group')]),('SLACS_ellipticals_only',obj[obj.cls.str.contains('SLACS')])]:
    x=np.log10(D.ratio.values); r={}
    r['N']=len(x); r['median_ratio']=float(np.median(D.ratio)); r['mean_log10_ratio']=float(x.mean()); r['sd_log10_ratio']=float(x.std(ddof=1))
    res,kb,b=gmm_scan(x[:,None],5 if len(x)>40 else 3); r['gmm1d_best_k']=kb; r['gmm1d_bic']=b.tolist(); r['gmm1d_best']=res[kb-1]
    r['gmm1d_dBIC_k1_minus_best']=float(b[0]-b.min())
    if len(x)>=20:
        hc,p=silverman(x,300 if len(x)>100 else 500); r['silverman_hcrit']=hc; r['silverman_p_unimodal']=p
        obsg,where,pg=gap_test(x,bw_silverman(x)); r['largest_gap_dex']=obsg; r['gap_between_ratios']=[10**where[0],10**where[1]]; r['gap_p']=pg
    if len(x)>=10:
        rs=stats.spearmanr(np.log10(D.M_total_Msun),x); r['spearman_vs_logM']=[rs.statistic,rs.pvalue]
        rs=stats.spearmanr(np.log10(D.R_kpc),x); r['spearman_vs_logR']=[rs.statistic,rs.pvalue]
    sig=np.sqrt(((D.ratio_err_lo+D.ratio_err_hi)/2)**2+0.06458670255552207**2)
    z=(D.ratio-5.364327223960661)/sig
    r['n_within_1sigma_of_5.364']=int((abs(z)<1).sum()); r['n_beyond_3sigma_of_5.364']=int((abs(z)>3).sum())
    r['n_below_5.364_beyond3s']=int((z<-3).sum()); r['n_above_5.364_beyond3s']=int((z>3).sum())
    out[label]=r
# 3D GMM in (logM, logR, logratio)
X=np.c_[np.log10(obj.M_total_Msun),np.log10(obj.R_kpc),np.log10(obj.ratio)]
res,kb,b=gmm_scan(X,6); out['gmm3d']=dict(best_k=kb,bic=b.tolist(),best=res[kb-1])
# purity of 3D clusters vs class
json.dump(out,open(f'{W}/cluster_stats.json','w'),indent=1,default=float)
for k,v in out.items():
    print('==',k); print({kk:vv for kk,vv in v.items() if kk not in('gmm1d_best','best')})
    if 'gmm1d_best' in v: print(' best gmm:',{kk:np.round(vv,4).tolist() if isinstance(vv,list) else vv for kk,vv in v['gmm1d_best'].items()})
print('3d best', out['gmm3d']['best']['mu'], out['gmm3d']['best']['w'])
