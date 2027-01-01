import numpy as np
from scipy.stats import norm
r=np.random.default_rng(0)
def det(rho,d=1.5,k=4,fa=0.001,n=200000):
  c=r.standard_normal((n,1)); e=r.standard_normal((n,k))
  z=np.sqrt(rho)*c+np.sqrt(1-rho)*e
  s=z.sum(1); th=np.quantile(s,1-fa)
  return ((s+k*d)>th).mean()
for rho in (0,0.3,0.6,0.9): print('correlation',rho,'fused detection',det(rho))
print('single sensor',norm.sf(norm.isf(0.001)-1.5))
