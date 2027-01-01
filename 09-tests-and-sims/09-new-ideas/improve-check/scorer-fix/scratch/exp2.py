import numpy as np,collections,sys
sys.path.insert(0,'.'); src=open('run.py').read(); ns={}
exec(src[:src.index('\npairs_total=n*(n-1)')],ns)
X=ns['X'];E=ns['E'];ids=ns['ids'];n=len(ids);deg=X.sum(1)
import step4_scorer as Q
S0=Q.old_scores(X,E).astype(float); m=(S0.sum(1)-np.diag(S0))/(n-1)
for kf in (0.05,0.1,0.2,0.3):
    k=kf*m.mean(); S=S0/np.sqrt(np.outer(m+k,m+k))*(m.mean()+k); np.fill_diagonal(S,np.nan)
    c,h=Q.top10_concentration(S); T=np.nan_to_num(S,nan=-1e9); T=T+T.T
    iu=np.triu_indices(n,1); o=np.argsort(-T[iu])[:200]; gd=(deg[iu[0][o]]+deg[iu[1][o]]).mean()/2
    top=np.argsort(-T,axis=1)[:,:10]; pd=deg[top].mean()
    cnt=collections.Counter(top.ravel()).most_common(3)
    print(kf,round(c,3),round(h,3),'partner tags',round(pd,2),'top200 pair tags',round(gd,2),[(ids[i],round(v/n,2)) for i,v in cnt])
