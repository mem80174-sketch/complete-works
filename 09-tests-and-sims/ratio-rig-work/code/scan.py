import numpy as np, pandas as pd, json
from scipy import stats
W='/workspace/ratio-rig-work'
rng=np.random.default_rng(1836)
d=pd.read_csv(f'{W}/objects.csv')
D=d[np.isfinite(d.M_total_Msun)&(d.ratio>0)&(~d.upper_limit)].copy()
N=len(D)
mpme=1836.152673426   # CODATA 2022 (NIST allascii.txt)
mnmp=1.00137841946    # CODATA 2022
nu5=2.517e-3/7.42e-5  # NuFIT 5.0, arXiv:2007.14792, NO with SK-atm
targets={'1:2 (0.5)':0.5,'2:1 (2)':2.0,'OmegaL/Omegam 2.17158262':0.6847/0.3153,'Planck dark/ordinary 5.36432722':0.1200/0.02237,
 'difference 3.19274460':0.1200/0.02237-0.6847/0.3153,'3.23':3.23,'8/3':8/3,'3/8':3/8,'2/3':2/3,'1/3':1/3,
 'm_n/m_p (CODATA 2022)':mnmp,'m_p/m_e (CODATA 2022)':mpme,'NuFIT5.0 dm2 ratio':nu5}
lr=np.log10(D.ratio.values); lM=np.log10(D.M_total_Msun.values); lR=np.log10(D.R_kpc.values)
elo=D.ratio_err_lo.values; ehi=D.ratio_err_hi.values
frlo=elo/D.ratio.values; frhi=ehi/D.ratio.values
def bw(x): return 0.9*min(np.std(x,ddof=1),stats.iqr(x)/1.34)*len(x)**-0.2
def smooth_draw(x,B):
    h=2*bw(x)   # oversmoothed: removes any narrow feature at a target
    idx=rng.integers(0,len(x),(B,len(x)))
    y=x[idx]+h*rng.normal(size=(B,len(x)))
    return (y-y.mean(1,keepdims=True))*np.std(x)/np.sqrt(np.var(x)+h**2)+x.mean()  # variance-corrected
W_OBJ=0.02  # dex window for object ratios (+/- 4.7%)
W_PAIR=0.005  # dex window for pair ratios (+/- 1.16%)
B=20000
rows=[]
NULLS=[]
# Family A: object ratios within +/-0.02 dex of target
nullA=smooth_draw(lr,B)
for name,T in targets.items():
    lt=np.log10(T); obs=int((abs(lr-lt)<W_OBJ).sum()); nl=(abs(nullA-lt)<W_OBJ).sum(1)
    NULLS.append(nl);rows.append(dict(family='A: object dark/ordinary within +/-0.02 dex',target=name,T=T,obs=obs,null_mean=nl.mean(),p_raw=(1+(nl>=obs).sum())/(B+1)))
# Family B: objects consistent with target within their own 1-sigma error
for name,T in targets.items():
    def cnt(r,flo,fhi):
        return ((r-T<=fhi*r)&(T-r<=flo*r)).sum(-1)
    obs=int(cnt(D.ratio.values,frlo,frhi)); rr=10**nullA; nl=cnt(rr,frlo[None,:],frhi[None,:])
    NULLS.append(nl);rows.append(dict(family='B: objects consistent with target at 1 sigma',target=name,T=T,obs=obs,null_mean=nl.mean(),p_raw=(1+(nl>=obs).sum())/(B+1)))
# Pair families
iu=np.triu_indices(N,1)
def paircount(x,lt,w):
    dd=np.abs(x[iu[0]]-x[iu[1]])
    return int((abs(dd-abs(lt))<w).sum())
fold={}
for name,T in targets.items():
    k=round(abs(np.log10(T)),10); fold.setdefault(k,[]).append(name)
Bp=3000
for fam,x in [('C: pairwise dark/ordinary ratios',lr),('D: pairwise total-mass ratios',lM),('E: pairwise size ratios',lR)]:
    nulls=smooth_draw(x,Bp)
    for k,names in fold.items():
        w=min(W_PAIR,0.2*k)
        obs=paircount(x,k,w); nl=np.array([paircount(y,k,w) for y in nulls])
        NULLS.append(nl);rows.append(dict(family=fam,target=' = '.join(names),T=10**k,obs=obs,null_mean=nl.mean(),p_raw=(1+(nl>=obs).sum())/(Bp+1),window_dex=w))
R=pd.DataFrame(rows)
ntr=len(R)
R['p_sidak']=1-(1-R.p_raw)**ntr
R['p_bonf']=np.minimum(1,R.p_raw*ntr)
R['excess']=R.obs-R.null_mean
R.to_csv(f'{W}/ratio_scan.csv',index=False,float_format='%.6g')
print('N objects',N,'trials',ntr)
print(R[['family','target','obs','null_mean','p_raw','p_sidak']].to_string())
json.dump(dict(N=N,trials=ntr,W_OBJ=W_OBJ,W_PAIR=W_PAIR,B=B,Bp=Bp,targets=targets),open(f'{W}/scan_meta.json','w'),indent=1)

# global calibration: treat null draw j as fake observed data; how many of the 59 tests give p<0.05 / what min p?
nfake=[];minp=[]
for j in range(300):
    ps=[]
    for nl in NULLS:
        o=nl[j % len(nl)]; ps.append((1+(nl>=o).sum())/(len(nl)+1))
    ps=np.array(ps); nfake.append((ps<0.05).sum()); minp.append(ps.min())
nobs=(R.p_raw<0.05).sum()
print('observed #p<0.05:',nobs,' null mean',np.mean(nfake),' P(null>=obs)=',(np.array(nfake)>=nobs).mean())
print('observed min p',R.p_raw.min(),' P(null minp<=obs)=',(np.array(minp)<=R.p_raw.min()).mean())
json.dump(dict(nobs=int(nobs),null_mean=float(np.mean(nfake)),p_count=float((np.array(nfake)>=nobs).mean()),minp_obs=float(R.p_raw.min()),p_minp_global=float((np.array(minp)<=R.p_raw.min()).mean())),open(f'{W}/scan_global.json','w'))
