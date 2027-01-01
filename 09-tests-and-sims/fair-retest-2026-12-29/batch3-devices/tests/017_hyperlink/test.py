import itertools, random
L=['M','A','C','V']
W={('M','A'):1.0,('A','C'):0.5,('M','C'):0.3,('C','V'):0.2,('A','V'):0.2,('M','V'):0.1}
def best(w,like,rev):
  b=1e9
  for o in itertools.permutations(L):
    p={x:(i+0.5)/4 for i,x in enumerate(o)}
    q={x:(p[x] if rev else 1-p[x]) for x in L}
    s=sum(v*(p[a]+q[c]+p[c]+q[a]) for (a,c),v in w.items())+sum(like*(p[x]+q[x]) for x in L)
    b=min(b,s)
  return b
s,r=best(W,1.0,False),best(W,1.0,True)
print('filed weights same',round(s,3),'reversed',round(r,3),'saving',1-r/s)
random.seed(1); sv=[]
for _ in range(2000):
  w={k:random.random() for k in W}; lk=random.random()
  sv.append(1-best(w,lk,False)/best(w,lk,True))
sv.sort()
print('random saving median',sv[1000],'p10',sv[200],'p90',sv[1800],'share>=10%',sum(x>=0.1 for x in sv)/2000)
# supplementary: like-to-like weight varied with filed cross weights
for lk in (0,0.25,0.5,1,2,4):
  print('supplementary like weight',lk,'saving',1-best(W,lk,True)/best(W,lk,False))
eff=0.6*0.689*0.71862
print('optical wall to unit efficiency',eff,'wired',0.98)

# supplementary: skewed traffic, each layer has a random activity and pair traffic is the product
random.seed(2); sv=[]
for _ in range(2000):
  act={x:random.expovariate(1) for x in L}
  w={(a,c):act[a]*act[c] for a,c in W}
  lk=random.random(); sv.append(1-best(w,lk,True)/best(w,lk,False))
sv.sort()
print('supplementary skewed median',sv[1000],'p10',sv[200],'p90',sv[1800],'share>=10%',sum(x>=0.1 for x in sv)/2000)
