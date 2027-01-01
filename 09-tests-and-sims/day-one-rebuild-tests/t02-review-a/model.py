import json, math, os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
INP=json.load(open(os.path.join(H,'inputs.json')))
def I(k): return INP[k][0]
def save(name,obj):
    def d(o):
        if isinstance(o,np.floating): return float(o)
        if isinstance(o,np.integer): return int(o)
        if isinstance(o,np.bool_): return bool(o)
        if isinstance(o,np.ndarray): return o.tolist
        raise TypeError(type(o))
    json.dump(obj,open(os.path.join(H,'raw',name+'.json'),'w'),indent=1,default=d)
    return obj
def bisect(f,lo,hi,n=60):
    s=f(lo)>0
    if (f(hi)>0)==s: return None
    for _ in range(n):
        m=(lo+hi)/2
        if (f(m)>0)==s: lo=m
        else: hi=m
    return (lo+hi)/2

# ---------- traffic ----------
def bf16(x):
    u=np.ascontiguousarray(x,np.float32).view(np.uint32)>>16
    return ((u[...,None]>>np.arange(16))&1).astype(np.uint8)
def int8(x):
    q=np.round(x/np.abs(x).max*127).astype(np.int8).view(np.uint8)
    return ((q[...,None]>>np.arange(8))&1).astype(np.uint8)
def traffic:
    D=np.load(os.path.join(H,'raw','qwen_data.npz'))
    T={}
    for k in D:
        x=D[k].astype(np.float32)
        # stream in memory order: consecutive elements of a row
        s=x.reshape(-1)[:60000]
        T['bf16_'+k]=bf16(s); T['int8_'+k]=int8(s)
    r=np.random.default_rng(7); n=40000
    kv=r.normal(0,1,n)*np.where(r.random(n)<0.02,20,1)
    T['bf16_kv_synth']=bf16(kv)
    T['int32_indices']=((np.cumsum(r.integers(0,3,n))[:,None]>>np.arange(32))&1).astype(np.uint8)
    T['random']=r.integers(0,2,(n,16)).astype(np.uint8)
    return T
def stats(b):
    tr=(b[1:]!=b[:-1])
    ones=b.mean
    # DBI-AC per byte with flag bit
    g=b.reshape(b.shape[0],-1,8)
    prev=g[0].copy; tot=0; pf=np.zeros(g.shape[1],np.uint8)
    for i in range(1,len(g)):
        c=g[i]; ch=(c!=prev).sum(-1); inv=ch>4
        cur=np.where(inv[:,None],1-c,c).astype(np.uint8)
        tot+=(cur!=prev).sum+ (inv!=pf).sum; prev=cur; pf=inv.astype(np.uint8)
    dac=tot/((len(g)-1)*b.shape[1])
    o=g.sum(-1); ddc=(np.minimum(o,8-o)+(o>4)).mean/8
    # HoldGate with the flip: per 64-bit window choose change coding or plain coding, one flag
    f=b.reshape(-1); f=f[:len(f)//64*64].reshape(-1,64)
    t=(b[1:]!=b[:-1]).reshape(-1); t=t[:len(t)//64*64].reshape(-1,64)
    m=min(len(f),len(t)); ff=f[:m]; tt=t[:m]
    c1=tt.sum(1); c2=ff.sum(1); c3=64-c2
    best=np.minimum(np.minimum(c1,c2),c3)
    flip=(best+2).mean/64
    # per-lane polarity for OOK
    lane=b.mean(0); pol=np.minimum(lane,1-lane).mean
    # per-lane choice of change coding or polarity-set coding, chosen once per lane
    lc=tr.mean(0); lp=np.minimum(lane,1-lane)
    perlane=np.minimum(lc,lp).mean
    maj=np.maximum(ff.mean(1),1-ff.mean(1)).mean
    # value after a change: share of changes that land on the common value
    common=(lane>0.5).astype(np.uint8)
    after=b[1:][tr]; cc=np.broadcast_to(common,tr.shape)[tr]
    chg_common=(after==cc).mean if len(after) else 0.5
    return dict(change=float(tr.mean),ones=float(ones),dbi_ac=float(dac),dbi_dc=float(ddc),
                flip=float(flip),polarity=float(pol),perlane=float(perlane),majority=float(maj),change_to_common=float(chg_common))

# ---------- link ----------
def link(duty=0.5,rate=None,wpe=None,sens=None,loss=None,extra=0.0,tx=None,rx=None,serdes=None,tune=None,
         latch=0.0,dyn=None,cw=False,nrx=1,idle_rx=1.0,lanes=1.0,bps=1.0,ref=0.5,rxless=False,pdC=None,pdV=None,clk=0.03):
    """pJ per delivered bit. duty = pulses per symbol. dyn share of electronics follows duty relative to ref."""
    rate=rate or I('lane_Gbps'); wpe=wpe or I('wpe')
    sens=I('rx_sens') if sens is None else sens
    loss=I('loss') if loss is None else loss
    tx=I('tx') if tx is None else tx; rx=I('rx') if rx is None else rx
    if serdes is None: serdes=0.0 if rate<=8 else I('serdes')*math.log2(rate/8)/2
    tune=I('tune') if tune is None else tune
    dyn=I('dyn') if dyn is None else dyn
    sym=rate*1e9
    if rxless:
        C=(pdC or I('pd_C'))*1e-15; V=pdV or I('pd_V')
        e_opt=C*V/I('resp')          # joules of light per pulse
        p_rx=e_opt*sym
        rx=clk
    else:
        # sensitivity scales with rate: 10*log10(rate/32)
        p_rx=1e-3*10**((sens+10*math.log10(rate/32))/10)
    p_el=p_rx*10**((loss+extra+I('margin'))/10)/wpe
    laser=p_el/sym*1e12*(1.0 if cw else duty)
    act=(1-dyn)+dyn*duty/ref
    rxe=rx*(act+(nrx-1)*idle_rx)
    parts=dict(laser=laser,tx=tx*act,rx=rxe,serdes=serdes,tune=tune*1e-3/sym*1e12*lanes,latch=latch*1e-3)
    parts={k:(v if k=='serdes' else v/bps) for k,v in parts.items}
    parts['total']=sum(parts.values)
    return parts
def E(**k): return link(**k)['total']

def copper(mm):
    """Electrical energy per bit versus reach. UCIe-A 0.29 at 2 mm, UCIe-S 0.52 at 25 mm, about 5 pJ/bit at 1 m."""
    if mm<=2: return I('ucie_a')
    if mm<=25: return I('ucie_a')+(mm-2)*(I('ucie_s')-I('ucie_a'))/23
    return I('ucie_s')+(mm-25)*(5.0-I('ucie_s'))/975

# ---------- power ----------
CU=1.72e-8
def bus(P,V,A,L,feeds,n=36,rho=CU):
    """Two-conductor busbar with evenly spread loads. feeds = list of feed positions (0..1)."""
    It=P/V; x=(np.arange(n)+0.5)/n*L; il=It/n
    F=np.array(feeds)*L
    owner=np.abs(x[:,None]-F[None]).argmin(1)
    loss=0.0
    for j,f in enumerate(F):
        xs=x[owner==j]
        for side in (xs[xs<f],xs[xs>=f]):
            if len(side)==0: continue
            d=np.sort(np.abs(side-f)); seg=np.diff(np.concatenate([[0],d]))
            cur=il*np.arange(len(d),0,-1)
            loss+=np.sum(seg*cur**2)
    return 2*rho/(A*1e-6)*loss
def frustum_R(L,A1,A2,rho=CU):
    return rho*L/math.sqrt(A1*A2)   # exact for linear radius taper

# ---------- thermal ----------
def stack_rise(P,area,n,t_die=40e-6,k_bond=1.5,t_bond=10e-6):
    Rl=(t_die/130+t_bond/k_bond)/area
    return (P/n)*Rl*n*(n+1)/2
def teg(Th,Tc,ZT=1.0):
    m=math.sqrt(1+ZT); return max(0,1-Tc/Th)*(m-1)/(m+Tc/Th)

# ---------- wire ----------
def wire(w,t,s,L=2e-3,k=3.9,V=0.75,h=1e-6):
    # Sakurai-Tamaru capacitance
    e=8.854e-12*k
    Cg=e*(1.15*w/h+2.80*(t/h)**0.222)
    Cc=e*(0.03*w/h+0.83*t/h-0.07*(t/h)**0.222)*(s/h)**-1.34
    C=(Cg+2*Cc)*L; R=CU*L/(w*t)
    return dict(C_fF=C*1e15,R=R,delay_ps=0.38*R*C*1e12,E_fJ=0.5*C*V*V*1e15,pitch_um=(w+s)*1e6)

# ---------- traffic queue ----------
def arrivals(T,load,cap,seed=3,burst=1.6):
    r=np.random.default_rng(seed); st=np.zeros(T); s=0
    for t in range(T):
        if r.random<0.01: s^=1
        st[t]=s
    lam=np.where(st>0,burst,2-burst); lam=lam/lam.mean*load*cap
    return r.poisson(lam)
def queue(arr,base=8,extra=0,mode='fixed',wake=2,hi=8,lo=2,idle=0.05,look=0,buf=None,linger=4):
    """Discrete-time lane group. mode: fixed, always, shoulder, lpi, width (dynamic link width in steps of 2)."""
    from collections import deque
    q=deque; lat=[]; en=0.0; on=0; pend=None; drop=0; quiet=0; maxq=0
    tot=base+extra
    for t,a in enumerate(arr):
        for _ in range(a):
            if buf is not None and len(q)>=buf: drop+=1
            else: q.append(t)
        ql=len(q)
        ahead=int(arr[t+1:t+1+look].sum)-base*look if look else 0
        sig=ql+max(ahead,0)
        if mode=='fixed': c=base; en+=base
        elif mode=='always': c=tot; en+=tot
        elif mode=='shoulder':
            if on==0 and pend is None and sig>hi: pend=t+wake
            if pend is not None and t>=pend: on=extra; pend=None
            if on and sig<lo: on=0
            c=base+on; en+=base+(extra if (on or pend is not None) else extra*idle)
        elif mode in ('lpi','width'):
            step=1 if mode=='lpi' else 2
            want=min(tot,int(math.ceil(sig/step))*step)
            if want>on:
                if pend is None: pend=t+wake
                if t>=pend: on=want; pend=None
                quiet=0
            elif want<on:
                quiet+=1
                if quiet>linger: on=want; quiet=0
            c=on; act=max(on,want if pend is not None else 0)
            en+=act+(tot-act)*idle
        for _ in range(min(c,len(q))): lat.append(t-q.popleft)
        maxq=max(maxq,len(q))
    lat=np.array(lat)
    return dict(mean=float(lat.mean),p99=float(np.percentile(lat,99)),e=en/len(lat),drop=drop/arr.sum,maxq=maxq,served=len(lat))
