import numpy as np
def net(taper,levels=4,b=4):
  # level i has b**i branches of length 1/sqrt(b)**i
  n=np.array([b**i for i in range(levels)]); L=np.array([b**(-i/2) for i in range(levels)])
  rr=np.array([(b**(-i/3))**taper for i in range(levels)])
  V=(n*L*rr**2).sum(); rr=rr/np.sqrt(V)
  Q=1/n
  return (n*L*Q**2/rr**4).sum()
u=net(0); f=net(1)
print('full Murray taper pumping vs uniform at equal volume',f/u)
print('standard Murray network',f/f)
print('wire energy compact 64 vs float64',64/64,'vs 512-bit integer',64/512)
