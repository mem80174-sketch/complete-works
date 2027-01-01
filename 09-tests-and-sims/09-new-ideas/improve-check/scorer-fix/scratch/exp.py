import numpy as np,collections,sys
sys.path.insert(0,'.')
src=open('run.py').read(); ns={}
exec(src[:src.index('\npairs_total=n*(n-1)')],ns)
X=ns['X'];E=ns['E'];ids=ns['ids'];neg=ns['neg'];n=len(ids)
deg=X.sum(1)
def conc(S,k=10):
    S=S.copy(); np.fill_diagonal(S,-1e9); top=np.argsort(-(np.nan_to_num(S,nan=-1e9)+np.nan_to_num(S.T,nan=-1e9)),axis=1)[:,:k]
    c=collections.Counter(top.ravel()); mc=c.most_common(5)
    return round(sum(v for _,v in c.most_common(10))/(n*k),3),[(ids[i],round(v/n,3)) for i,v in mc], round(np.corrcoef(deg[top[:,0]],deg)[0,1] if True else 0,3), round(deg[top].mean(),2)
R=X@E@X.T
df=X.sum(0); idf=np.log((n+1)/(df+1))+1; print('df',dict(zip(ns['T'],df.astype(int))))
Xw=X*idf
Rw=Xw@E@Xw.T
cands={'old sqrt(1+a)(1+b)':R/np.sqrt((1+deg)[:,None]*(1+deg)[None,:]),
 'alpha0.75':R/((1+deg)[:,None]*(1+deg)[None,:])**0.75,
 'alpha1 (mean per tag pair)':R/((1+deg)[:,None]*(1+deg)[None,:]),
 'idf+alpha1':Rw/((1+Xw.sum(1))[:,None]*(1+Xw.sum(1))[None,:]),
 'idf+cosine(E-sym)':Rw/np.sqrt(np.outer((Xw**2).sum(1)+1,(Xw**2).sum(1)+1))}
print('mean deg',deg.mean().round(2),'max',deg.max())
for k,S in cands.items(): print(k,conc(S))
print('---')
for a in (0.8,0.85,0.9,0.95):
    print('alpha',a,conc(R/((1+deg)[:,None]*(1+deg)[None,:])**a))
So=cands['old sqrt(1+a)(1+b)']; m=np.nanmean(So,1)
print('lift (old/(mean_a*mean_b))^.5', conc(So/np.sqrt(np.outer(m,m)+1e-9)))
print('centered old - colmean', conc(So-m[None,:]))
print('---2')
for a in (0.5,0.75,0.9):
    Sa=R/((1+deg)[:,None]*(1+deg)[None,:])**a; ma=Sa.mean(1)
    print('alpha',a,'+lift',conc(Sa/np.sqrt(np.outer(ma,ma)+1e-9)))
