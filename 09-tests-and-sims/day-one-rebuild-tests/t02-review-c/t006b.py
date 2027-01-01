from model import *
from collections import deque
R={}
def traffic(policy,T=12000,load=0.75,lanes=8,seed=3,look=8,shoulder=4,wake=8,preview='perfect',hi=16,lo=4):
    """Multi-lane path. Each packet prefers a lane; lanes can be shifted.
    Policies: hash (fixed lane), adaptive (least loaded), the (lights, slow signs, lookahead shift, priority)."""
    r=np.random.default_rng(seed)
    on=False; lam=np.zeros(T); hot=np.zeros(T,int); h=0
    for t in range(T):
        if r.random<0.01: on=not on
        if t%150==0: h=r.integers(lanes)
        lam[t]=load*lanes*(1.5 if on else 0.5); hot[t]=h
    arr=r.poisson(lam)
    q=[deque for _ in range(lanes+shoulder)]; pri=deque
    lat=[]; plat=[]; energy=0; sh=False; pend=-1; drop=0; buf=64
    for t in range(T):
        for _ in range(arr[t]):
            ln=hot[t] if r.random<0.3 else r.integers(lanes)
            if r.random<0.1: pri.append(t); continue
            if policy=='hash': q[ln].append(t)
            elif policy=='adaptive':
                q[min(range(lanes),key=lambda z:len(q[z]))].append(t)
            else:
                # lookahead: avoid the lane that is about to be hot
                fut=(hot[min(t+look,T-1)] if preview=='perfect' else hot[t]) if look else -1
                c=[len(q[i])+(1 if (i==fut and look>0 and len(q[i])>0) else 0) for i in range(lanes)]
                q[int(np.argmin(c))].append(t)
        tot=sum(len(x) for x in q)
        if policy=='the':
            ahead=(arr[t:t+look].sum if preview=='perfect' else arr[max(t-look,0):t].sum)-lanes*look if look else 0
            sig=tot+max(ahead,0)
            # side-to-side lane shifting
            for i in range(lanes):
                j=(i+1)%lanes
                if len(q[i])>len(q[j])+2: q[j].append(q[i].pop)
        else: sig=tot
        if not sh and pend<0 and sig>hi: pend=t+wake
        if pend>=0 and t>=pend: sh=True; pend=-1
        if sh and sig<lo: sh=False
        act=lanes+(shoulder if sh else 0)
        energy+=lanes+(shoulder if (sh or pend>=0) else 0.05*shoulder)
        slots=list(range(act))
        # priority carriers go first in every policy (standard priority queuing)
        while pri and slots: slots.pop; plat.append(t-pri.popleft)
        for i in slots:
            src=i if i<lanes else max(range(lanes),key=lambda z:len(q[z]))
            if q[src]: lat.append(t-q[src].popleft)
        for x in q[:lanes]:
            while len(x)>buf: x.pop; drop+=1
    lat=np.array(lat)
    return dict(mean=float(lat.mean),p99=float(np.percentile(lat,99)),pri=float(np.mean(plat)),energy=energy/len(lat),drop=drop/arr.sum)
R['traffic']={p:traffic(p) for p in ('hash','adaptive','the')}
R['traffic']['his_observed']=traffic('the',preview='past')
R['tuned']={p:{h:traffic(p,hi=h,lo=max(1,h//4),preview='past') for h in (4,6,8,10,12,16)} for p in ('adaptive','the')}
R['tuned_perfect']={h:traffic('the',hi=h,lo=max(1,h//4)) for h in (8,12,16,24)}
def at_energy(d,E):
    pts=sorted((v['energy'],v['mean']) for v in d.values); return float(np.interp(E,[p[0] for p in pts],[p[1] for p in pts]))
R['matched']={E:dict(adaptive=at_energy(R['tuned']['adaptive'],E),observed=at_energy(R['tuned']['the'],E),perfect=at_energy(R['tuned_perfect'],E)) for E in (1.95,2.0)}
R['traffic_look']={l:traffic('the',look=l)['mean'] for l in (0,1,4,8,16)}
R['traffic_load']={l:{p:traffic(p,load=l)['mean'] for p in ('adaptive','the')} for l in (0.5,0.9)}

# Traffic lights, stop signs and slow signs at a shared crossing
def crossing(mode,T=20000,load=0.8,seed=5):
    r=np.random.default_rng(seed); q=[deque,deque]; lat=[]; sw=0; cur=0; held=0
    for t in range(T):
        for s in (0,1):
            for _ in range(r.poisson(load/2)): q[s].append(t)
        o=1-cur; held+=1
        if mode=='stop': go=bool(q[o]) and (held>=2 or not q[cur])
        elif mode=='light': go=bool(q[o]) and (held>=8 or not q[cur])
        elif mode=='exhaust': go=bool(q[o]) and not q[cur]
        else: go=bool(q[o]) and (not q[cur] or len(q[o])>len(q[cur])+3)
        if go: cur=o; held=0; sw+=1; continue
        if q[cur]: lat.append(t-q[cur].popleft)
    return dict(mean=float(np.mean(lat)),p99=float(np.percentile(lat,99)),switches=sw)
R['crossing']={m:crossing(m) for m in ('stop','light','exhaust','slow')}

# Always-on monitors (helicopters): detect a failing lane sooner
def monitor(period,T=20000,seed=6):
    r=np.random.default_rng(seed); lost=0; faults=0; down=0; cost=0
    for t in range(T):
        if down==0 and r.random<0.001: down=1; faults+=1
        if t%period==0:
            cost+=1
            if down: down=0
        lost+=down
    return dict(lost=lost,checks=cost,faults=faults)
R['monitor']={p:monitor(p) for p in (1,10,100)}

# Serializer reorder: group real Qwen values so fewer bits toggle
q=qwen
def bits(x):
    u=np.asarray(x,np.float32).ravel.view(np.uint32)>>16
    return ((u[:,None]>>np.arange(16))&1).astype(np.int8)
def toggles(b): return float(np.abs(np.diff(b,axis=0)).mean)
ser={}
for k in ('L11_q_proj_x','L11_down_proj_w'):
    x=q[k].ravel[:8192]; b=bits(x)
    base=toggles(b)
    # reorder within windows of 16 by value; index overhead 4 bits per word
    w=x.reshape(-1,16); o=np.sort(w,axis=1).ravel; ro=toggles(bits(o))
    # reorder lanes: put the most active bit on the cheapest lane
    act=np.abs(np.diff(b,axis=0)).mean(0); cost=np.linspace(0.7,1.3,16)
    lane=float((np.sort(act)[::-1]*cost).sum/(act*cost[np.random.default_rng(0).permutation(16)]).sum)
    ser[k]=dict(base=base,reordered=ro,with_index=(ro*16+0.5*4)/16,lane_assign=lane)
R['serdes']=ser

# Converter resolution and codes on real activations
def quant(x,bitsn,nonuni=False):
    s=np.percentile(np.abs(x),99.9); y=np.clip(x/s,-1,1)
    L=2**(bitsn-1)-1
    if nonuni:
        mu=8; z=np.sign(y)*np.log1p(mu*np.abs(y))/np.log1p(mu); zq=np.round(z*L)/L
        yq=np.sign(zq)*np.expm1(np.abs(zq)*np.log1p(mu))/mu
    else: yq=np.round(y*L)/L
    return float(np.sqrt(np.mean((yq-y)**2))/np.sqrt(np.mean(y**2)))
def adcE(b): return I('adc_fJ')*2**b
conv={}
for k in sorted(q):
    if not k.endswith('_x'): continue
    x=q[k]
    need=next((b for b in range(3,11) if quant(x,b)<0.05),10)
    needn=next((b for b in range(3,11) if quant(x,b,True)<0.05),10)
    conv[k]=dict(bits=need,bits_shaped=needn,E=adcE(need),E_shaped=adcE(needn))
mx=max(v['bits'] for v in conv.values)
R['converter']=dict(per_layer=conv,fixed_bits=mx,fixed_E=adcE(mx),adaptive_E=float(np.mean([v['E'] for v in conv.values])),shaped_E=float(np.mean([v['E_shaped'] for v in conv.values])))
def enob(fin,tj): return (-20*math.log10(2*math.pi*fin*tj)-1.76)/6.02
R['jitter']={f'{tj}fs':enob(16e9,tj*1e-15) for tj in (25,50,100,200)}
# split ports: wider cable into several ports
R['ports']={n:dict(rate_GHz=16/n,enob=enob(16e9/n,100e-15)) for n in (1,2,4)}
# heat-assisted conversion: converter noise rises with temperature
R['heat_conv']={T:dict(noise=math.sqrt((T+273)/333),harvest=teg(T+273,293)) for T in (40,60,80)}
# capsule: a fading carrier that releases a held core. Modeled as a link whose swing is set by distance.
def swing_link(d,adaptive):
    need=0.5+0.5*min(1,d)
    s=need if adaptive else 1.0
    return (1.0+I('cu_pJb_m')*d)*(0.4+0.6*s*s)
R['capsule']={d:dict(fixed=swing_link(d,False),by_distance=swing_link(d,True)) for d in (0.05,0.2,0.5,1.0)}
# virtual cores as offset: an idle core's share lent to a busy one, total power fixed
def lend(T=1500,n=8):
    dem=np.array([workload(T,40+i)[2]*workload(T,40+i)[3] for i in range(n)]).T
    own=np.minimum(dem,0.8); pool=np.minimum(dem.sum(1),0.8*n)
    return dict(own=float(own.sum/dem.sum),lent=float(pool.sum/dem.sum))
R['virtual']=lend
save('006b',R); print(R['matched'],{h:(round(v['mean'],3),round(v['energy'],3)) for h,v in R['tuned_perfect'].items}); print({k:R[k] for k in ('traffic','traffic_look','traffic_load','crossing','serdes','capsule','virtual')})
