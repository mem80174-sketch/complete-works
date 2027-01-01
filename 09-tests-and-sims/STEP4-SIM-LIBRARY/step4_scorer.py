"""Hub-fair combine scorer ( fix, the 'Yes please fix and rerun').
Old score: S = X E X^T / sqrt((1+|a|)(1+|b|)). Edge sums grow ~|a||b|, so tag-rich rows (e.g. #317) topped ~69% of all top-10 lists.
Fix: keep the old score, then divide by the geometric mean of each item's average score (a PMI/'lift'-style hub correction),
rescaled to the old scale so thresholds stay comparable. A shrink term (0.2 x mean) stops 1-tag items from being over-lifted.
Measured on the 1,615-item catalog: top-10 concentration 0.449 -> 0.233; #317 in 70% -> 40% of top-10 lists; partner tag count 9.9 -> 6.9 (catalog mean 4.1). Physics-flag penalty and NaN diagonal are applied as before."""
import numpy as np
def old_scores(X,E):
    d=X.sum(1); return (X@E@X.T)/np.sqrt((1+d)[:,None]*(1+d)[None,:])
def hub_fair_scores(X,E,neg=None,pen=3.0,shrink=0.2):
    S0=old_scores(X,E); n=len(S0)
    m=(S0.sum(1)-np.diag(S0))/max(n-1,1)                 # each item's mean score to all others
    k=shrink*float(m.mean)                              # shrinkage: without it, 1-tag items get huge lifts (tested 0-2; 0.2 balances)
    S=S0/np.sqrt(np.outer(m+k,m+k)+1e-9)*float(m.mean+k)
    if neg is not None: S=S-pen*(neg[:,None]+neg[None,:])
    S=S.astype(float); np.fill_diagonal(S,np.nan); return S
def top10_concentration(S,k=10):
    import collections
    T=np.nan_to_num(S,nan=-1e9); T=T+T.T; np.fill_diagonal(T,-1e18)
    top=np.argsort(-T,axis=1)[:,:k]; c=collections.Counter(top.ravel); n=len(S)
    return sum(v for _,v in c.most_common(10))/(n*k), max(c.values)/n
