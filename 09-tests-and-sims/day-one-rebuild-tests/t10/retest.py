import json, math, os, random
import numpy as np
from sched import seq, PHI, G, vdc
H=os.path.dirname(os.path.abspath(__file__))
O={}
rng=np.random.default_rng(9)
# loop size sets: shared resonances
def shared(sizes,band=0.067,tol=0.002):
    hits=0;tot=0
    for i in range(len(sizes)):
        for j in range(i+1,len(sizes)):
            r=sizes[j]/sizes[i]; tot+=1
            # modes within band
            m=np.arange(1,40)
            if np.min(np.abs((m*r)-np.round(m*r)))<tol: hits+=1
    return hits
sets={'golden':[PHI**k for k in range(7)],'golden quarter':[PHI**(k/4) for k in range(7)],'root2':[2**(k/2) for k in range(7)],
      'primes':[math.sqrt(p) for p in (2,3,5,7,11,13,17)],'linear':[1+0.1*k for k in range(7)],'e':[math.e**k for k in range(7)]}
O['loops']={k:shared(v) for k,v in sets.items()}
# harmonic coincidences of channel spacing
simple=sorted({m/q for m in range(1,7) for q in range(1,7) if m>q})
def coinc(fr,tol=0.005):
    fr=sorted(fr);h=t=0
    for a in range(len(fr)):
        for b in range(a+1,len(fr)):
            r=fr[b]/fr[a];t+=1;h+=any(abs(r/s-1)<=tol for s in simple)
    return h/t
O['channels']={k:coinc([20*r**i for i in range(int(math.log(1000)/math.log(r))+1)]) for k,r in (('golden',PHI),('golden root',PHI**0.5),('root2',2**0.5),('third octave',2**(1/3)),('plastic',1.3247),('1.1',1.1))}
# 2D layouts: golden angle sunflower vs hex vs grid vs halton at equal count
def mind2(P):
    D=P[:,None]-P[None]; d=np.sqrt((D**2).sum(-1)); np.fill_diagonal(d,9e9); return float(d.min())
n=200
k=np.arange(n)+0.5; rr=np.sqrt(k/n); th=k*2*math.pi*(1-G)
sun=np.c_[rr*np.cos(th),rr*np.sin(th)]
def hexd(n):
    s=math.sqrt(math.pi/(n*math.sqrt(3)/2)); pts=[]
    for i in range(-20,21):
        for j in range(-20,21):
            x=(i+0.5*(j%2))*s; y=j*s*math.sqrt(3)/2
            if x*x+y*y<=1: pts.append((x,y))
    return np.array(pts)
hx=hexd(n)
rnd=np.array([[math.sqrt(u)*math.cos(2*math.pi*v),math.sqrt(u)*math.sin(2*math.pi*v)] for u,v in rng.random((n,2))])
O['layout2d']={'sunflower':mind2(sun),'hex':mind2(hx),'hex_count':len(hx),'random':mind2(rnd)}
# tuning search: golden section vs grid vs random on a 1D objective
def obj(x,c): return (x-c)**2+0.05*math.sin(20*x)
def gs(c,n=16):
    a,b=0.0,1.0
    for _ in range(n):
        x1=b-G*(b-a); x2=a+G*(b-a)
        if obj(x1,c)<obj(x2,c): b=x2
        else: a=x1
    return obj((a+b)/2,c)
res={'golden section':[],'grid':[],'random':[],'golden kronecker':[]}
for c in rng.random(200):
    res['golden section'].append(gs(c))
    res['grid'].append(min(obj(x,c) for x in np.linspace(0,1,16)))
    res['random'].append(min(obj(x,c) for x in rng.random(16)))
    res['golden kronecker'].append(min(obj(x,c) for x in seq('golden',16)))
O['tuning']={k:float(np.mean(v)) for k,v in res.items()}
# Collatz chunk schedules at equal table budget
def chunk(r,k):
    c=0;b=r
    for _ in range(k):
        if b&1: b=(3*b+1)//2; c+=1
        else: b//=2
    return c,b
def lookups(v,sch):
    i=0;cur=v
    while cur.bit_length()>64:
        k=sch[i%len(sch)]; i+=1
        r=cur&((1<<k)-1); q=cur>>k; c,b=chunk(r,k); cur=3**c*q+b
    return i
R=random.Random(1); vecs=[R.getrandbits(512)|(1<<511) for _ in range(20)]
O['chunks']={}
for nm,s in (('fixed 16',[16]),('fixed 21',[21]),('golden 13/21',[13,21]),('fib 8/13/21',[8,13,21]),('fixed 17',[17])):
    O['chunks'][nm]=dict(lookups=float(np.mean([lookups(v,s) for v in vecs])),entries=sum(1<<k for k in set(s)))
# wave barrier spacing search
lam=np.linspace(50,300,400)
def rows(sp):
    x=np.cumsum([0]+list(sp)); A=np.abs(np.exp(4j*np.pi*x[:,None]/lam).mean(0)); return float(A.max())
def norm(w,tot=150): w=np.array(w,float); return tot*w/w.sum()
best_g=min(rows(norm(seq('golden',3,o)+0.2)) for o in np.linspace(0,1,1296,endpoint=False))
best_r=min(rows(norm(rng.random(3)+0.2)) for _ in range(1296))
best_grid=min(rows(norm([a,b,c])) for a in np.linspace(0.2,1.2,11) for b in np.linspace(0.2,1.2,11) for c in np.linspace(0.2,1.2,11))
O['barrier_search']=dict(golden_tuned=best_g,random_tuned=best_r,grid_tuned=best_grid,equal=rows([50,50,50]))
# volley spacing: golden vs even slotting
O['volley']={k:float(np.mean([np.min(np.diff(np.r_[np.sort(seq(k,m)),np.sort(seq(k,m))[0]+1]))*m for m in range(4,40)])) for k in ('golden','vdc','even','random')}
json.dump(O,open(H+'/raw/retest.json','w'),indent=1)
print(json.dumps(O))
