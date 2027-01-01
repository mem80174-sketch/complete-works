import numpy as np
from scipy.stats import binom
exec(open('code/scan.py').read().split('# Pair families')[0].replace("rows.append","pass;rows.append"))
iu=np.triu_indices(N,1)
def paircount(x,lt,w):
    dd=np.abs(x[iu[0]]-x[iu[1]]); return int((abs(dd-abs(lt))<w).sum())
# rounding precision of each catalog value: relative half-unit of last printed digit
import pandas as pd
def relhalf(v):
    s=('%.6g'%v); 
    return 0.0
rngj=np.random.default_rng(5)
for fam,x in [('C dark/ordinary',lr),('D mass',lM),('E size',lR)]:
    nulls=smooth_draw(x,1000)
    for name,T in [('2',2.0),('2.17158262',0.6847/0.3153),('3.23',3.23),('3',3.0),('1.5',1.5),('8/3',8/3)]:
        k=np.log10(T); nl=np.array([paircount(y,k,0.005) for y in nulls])
        obs=paircount(x,k,0.005)
        jo=[paircount(x+rngj.uniform(-0.004,0.004,len(x)),k,0.005) for _ in range(100)]
        pj=np.mean([(1+(nl>=o).sum())/1001 for o in jo])
        print(fam,name,'obs',obs,'null',nl.mean().round(1),'p',(1+(nl>=obs).sum())/1001,' jittered(+/-0.004 dex) mean obs',np.mean(jo).round(1),'mean p',round(pj,3))
print('P(X>=8|27,0.10)=',binom.sf(7,27,0.10))
