import numpy as np, random
r=np.random.default_rng(0); v=r.uniform(-1,1,10000)
q15=np.round(v*32768)/32768
print('Q15 MAE',np.abs(q15-v).mean(),'same format for both sides')
W=np.array([32,32,512,1024]); L=np.array([9.0,7.5,3.5,2.0])
E=lambda l:(W*l).sum()
print('filed inverse energy',E(L),'same total length uniform',E(np.full(4,L.mean())),'standard widest-shortest placer',E(np.sort(L)[::-1]))
def fold(n,k):
  tr=[]
  for _ in range(k):
    if n&1: n=(3*n+1)>>1; tr.append(1)
    else: n>>=1; tr.append(0)
  return n,tr
random.seed(1); tot=[];bs=[]
for _ in range(200):
  x=random.getrandbits(512)|(1<<511); y,t=fold(x,512)
  tot.append(y.bit_length()+len(t)); bs.append(x.bit_length())
print('Collatz lossless bits mean',np.mean(tot),'plain binary bits',np.mean(bs))
# lateral hops: sandwiched F S W F S W vs a unit with all modes in one lane
print('hops sandwiched 1; fused mixed-precision lane 0')
