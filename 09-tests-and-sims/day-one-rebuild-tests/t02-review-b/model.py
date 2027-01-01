import json, math, os, zlib
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
INP=json.load(open(os.path.join(H,'inputs.json')))
def I(k): return INP[k][0]
CU,AG,AL=1.72e-8,1.59e-8,2.82e-8
def save(n,o):
    json.dump(o,open(os.path.join(H,'raw',n+'.json'),'w'),indent=1,default=lambda x: x.item() if hasattr(x,'item') else str(x))
def load(n): return json.load(open(os.path.join(H,'raw',n+'.json')))
def bisect(f,lo,hi,n=60):
    flo=f(lo)
    for _ in range(n):
        m=(lo+hi)/2; fm=f(m)
        if (fm>0)==(flo>0): lo,flo=m,fm
        else: hi=m
    return (lo+hi)/2

def bus(P,sources,V=None,A=None,L=None,rho=CU,n=None,taper=False):
    """Two-conductor busbar. sources: list of (position_m, share). Returns loss W."""
    V=V or I('bus_V'); A=(A or I('bus_mm2'))*1e-6; L=L or I('bus_m'); n=n or I('trays')
    It=P/V; ev={}
    for x in (np.arange(n)+0.5)/n*L: ev[round(x,6)]=ev.get(round(x,6),0)-It/n
    s=sum(w for _,w in sources)
    for x,w in sources: ev[round(x,6)]=ev.get(round(x,6),0)+It*w/s
    xs=sorted(ev); cur=0; segs=[]
    for i in range(len(xs)-1):
        cur+=ev[xs[i]]; segs.append((xs[i+1]-xs[i],abs(cur)))
    if taper:
        # same total copper, area proportional to current (Kelvin optimum), floor 10 percent
        w=[max(c,0.1*It) for _,c in segs]; tot=sum(l*a for (l,_),a in zip(segs,w)); k=A*L/tot
        return sum(2*rho*l*c*c/(a*k) for (l,c),a in zip(segs,w))
    return sum(2*rho*l*c*c/A for l,c in segs)

def edge_sources(k,L=2.0): return [((i+0.5)/k*L,1) for i in range(k)]
TOPBOT=[(0.0,1),(2.0,1)]

def hts(cur,l,leads=2,cryo=None):
    q=leads*I('lead_W_kA')*cur/1000+I('cryostat_W_m')*l
    return q*(cryo or I('cryo_W_W'))

def teg(Th,Tc,ZT):
    m=math.sqrt(1+ZT); return max(0,1-Tc/Th)*(m-1)/(m+Tc/Th)

def pipe(flow_m3s,D,L,nu=0.73e-6,rho=994):
    v=flow_m3s/(math.pi*D*D/4); Re=v*D/nu
    f=64/Re if Re<2300 else (0.79*math.log(Re)-1.64)**-2
    dp=f*L/D*0.5*rho*v*v
    return dp, dp*flow_m3s/0.5

def link_pJb(d,kind):
    if kind=='cu': return 1.0+I('cu_pJb_m')*d
    return I('cpo_pJb')
def best_link(d): return min(link_pJb(d,'cu'),link_pJb(d,'opt'))

def feed_sim(T=6000,load=0.7,banks=8,mode='shared',wake=6,svc=4,look=0,seed=5,hit=0.0,hop=1,servers=None,skew=0.0):
    """Store feed. Each request targets a bank (skew makes some banks hot).
    shared: a crossbar hop of 'hop' ticks, any request waits for its bank.
    rows: dedicated window per bank, no crossbar hop.
    servers: number of feeders; a feeder can start one transfer per tick on its half.
    look: pre-wake lookahead in ticks."""
    r=np.random.default_rng(seed)
    cap=banks/svc
    arr=np.zeros(T,int); on=False
    for t in range(T):
        if r.random()<0.02: on=not on
        arr[t]=r.poisson(cap*load*(1.6 if on else 0.4))
    p=np.ones(banks); p[0]+=skew*banks; p/=p.sum()
    q=[[] for _ in range(banks)]
    busy=[0]*banks; awake=[False]*banks; idle=[0]*banks; wk=[0]*banks
    lat=[]; aw=0; served=0
    h=0 if mode=='rows' else hop
    for t in range(T):
        for _ in range(arr[t]):
            if hit and r.random()<hit: lat.append(1); served+=1; continue
            q[r.choice(banks,p=p)].append(t)
        fut=arr[t:t+look].sum() if look else 0
        starts={}
        for b in range(banks):
            need=len(q[b])>0 or (look and fut>0)
            if need and not awake[b] and wk[b]==0: wk[b]=wake
            if wk[b]>0:
                wk[b]-=1
                if wk[b]==0: awake[b]=True
            if awake[b]: aw+=1
            if busy[b]>0: busy[b]-=1; continue
            if not awake[b]: continue
            if q[b]:
                if servers:
                    g=b*servers//banks
                    if starts.get(g,0)>=1: continue
                    starts[g]=1
                lat.append(t-q[b].pop(0)+svc+h); busy[b]=svc-1; served+=1; idle[b]=0
            else:
                idle[b]+=1
                if idle[b]>20: awake[b]=False
    lat=np.array(lat)
    return dict(mean=float(lat.mean()),p99=float(np.percentile(lat,99)),awake=aw/ (T*banks),done=served/arr.sum())

def jam_sim(policy,T=20000,load=0.85,buf=16,spare=0.25,seed=7,dcap=64):
    r=np.random.default_rng(seed); q=0.0; depot=0.0; drop=0.0; done=0.0; tot=0.0; on=False; delay=0.0; extra=0.0
    for t in range(T):
        if r.random()<0.01: on=not on
        a=r.poisson(load*(1.7 if on else 0.3)); tot+=a; q+=a
        out=min(q,1.0); q-=out; done+=out
        if policy=='divert' and q>buf/2:
            d=min(q,spare); q-=d; done+=d; extra+=d
        if policy=='recycle' and q>buf/2:
            d=max(0.0,min(q-buf/2,1.0,dcap-depot)); q-=d; depot+=d; extra+=d
        if policy=='recycle' and q<buf/4 and depot>0:
            d=min(depot,0.5); depot-=d; q+=d
        if policy=='dump' and q>buf/2:
            d=q-buf/2; q-=d; drop+=d
        if q>buf: drop+=q-buf; q=buf
        delay+=q
    return dict(drop=drop/tot,delay=delay/T,extra=extra/tot,held=depot/tot)

def compress_ratio():
    r=np.random.default_rng(1)
    txt=open(os.path.join(H,'model.py'),'rb').read()
    w=r.normal(0,1,200000).astype(np.float32).tobytes()
    return dict(text=len(txt)/len(zlib.compress(txt,6)),weights=len(w)/len(zlib.compress(w,6)))
