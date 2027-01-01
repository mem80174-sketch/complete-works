import numpy as np, itertools
P=np.array([((i-3.5),j-3.5,k*0.05) for i,j,k in itertools.product(range(8),range(8),range(4))])
def octo(d):
  a,b=np.abs(d[:,0]),np.abs(d[:,1]); return np.maximum(a,b)+(np.sqrt(2)-1)*np.minimum(a,b)+np.abs(d[:,2])
man=lambda d:np.abs(d).sum(1)
for name,src in (('edge source',np.array([0,-4.5,0.075])),('center source',np.array([0,0,0.075]))):
  d=P-src
  m,o,e=man(d),octo(d),np.linalg.norm(d,axis=1)
  print(name,'manhattan mean/max',m.mean().round(3),m.max().round(3),'45deg',o.mean().round(3),o.max().round(3),'straight',e.mean().round(3),e.max().round(3))
# two-level hub with 2x2 clusters
H=np.array([(np.floor((x+3.5)/2)*2+0.5-3.5,np.floor((y+3.5)/2)*2+0.5-3.5,0.075) for x,y,z in P])
for name,src in (('edge source',np.array([0,-4.5,0.075])),('center source',np.array([0,0,0.075]))):
  top=octo(H-src); loc=octo(P-H)
  z=top.max()+loc.max()
  print(name,'two-level X-hub zero-skew length',round(z,3),'direct 45deg zero-skew',round(octo(P-src).max(),3))
