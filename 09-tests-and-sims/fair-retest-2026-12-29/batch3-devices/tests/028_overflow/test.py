import numpy as np
def traffic(m,seed=0,N=20000):
  r=np.random.default_rng(seed); s=0; a=np.zeros(N,int)
  for i in range(N):
    if r.random()<0.05: s^=1
    a[i]=r.poisson(m*(1.6 if s else 0.4))
  return a
def sim(a,pol):
  q=0; on=False; wt=0; P=0; Q=0; act=8
  for x in a:
    q+=x
    if pol=='always': cap=12; P+=12
    elif pol=='overflow':
      if not on and wt==0 and q>=12: wt=2
      if wt>0:
        wt-=1
        if wt==0: on=True
      if on and q<=4: on=False
      cap=12 if on else 8; P+=cap
    elif pol=='idle':
      need=min(12,q)
      if need>act: act=min(need,act+6)  # wake half the deficit per cycle, about 2 cycles
      else: act=need
      cap=act; P+=max(act,0)
    s=min(q,cap); q-=s; Q+=q
  return P/len(a),Q/len(a)
for m in (6,7.5,9):
  a=traffic(m)
  print(m,{p:tuple(round(v,2) for v in sim(a,p)) for p in ('always','overflow','idle')})

# supplementary: same 8 always-on lanes, 4 extra lanes gated by ordinary idle detection
def idle4(a):
  q=0;P=0;Q=0;act=0
  for x in a:
    q+=x; need=min(4,max(0,q-8))
    act=min(need,act+2) if need>act else need
    cap=8+act; P+=cap; s=min(q,cap); q-=s; Q+=q
  return round(P/len(a),2),round(Q/len(a),2)
for m in (6,7.5,9): print('supplementary idle-gated 4 extra lanes',m,idle4(traffic(m)))
