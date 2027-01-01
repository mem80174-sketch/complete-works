import json, math, os
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__))
INP=json.load(open(os.path.join(HERE,'inputs.json')))
def I(g,k): return INP[g][k][0]
def rng(seed=1): return np.random.default_rng(seed)
def save(name,obj):
    p=os.path.join(HERE,'..','raw',name+'.json')
    def d(o):
        if isinstance(o,(np.floating,)): return float(o)
        if isinstance(o,(np.integer,)): return int(o)
        if isinstance(o,np.ndarray): return o.tolist()
        raise TypeError(type(o))
    json.dump(obj,open(p,'w'),indent=1,default=d)
    return obj

# ---------- traffic ----------
def bf16_bits(x):
    u=np.asarray(x,np.float32).view(np.uint32)>>16
    return ((u[:,None]>>np.arange(16))&1).astype(np.uint8)
def fp8_bits(x):
    x=np.asarray(x,np.float32)
    s=(x<0).astype(np.int32); a=np.abs(x)
    e=np.clip(np.floor(np.log2(np.maximum(a,1e-9)))+7,0,15).astype(np.int32)
    m=np.clip(((a/2.0**(e-7))-1)*8,0,7).astype(np.int32)
    v=(s<<7)|(e<<4)|m; v[a<2**-7]=0
    return ((v[:,None]>>np.arange(8))&1).astype(np.uint8)
def traffic(n=40000):
    r=rng(7)
    w=r.normal(0,0.02,n)
    act=np.maximum(r.normal(-0.3,1,n),0)
    kv=r.normal(0,1,n)*np.where(r.random(n)<0.02,20,1)
    t={}
    t['bf16_weights']=bf16_bits(w)
    t['bf16_activations']=bf16_bits(act)
    t['bf16_kv_cache']=bf16_bits(kv)
    t['fp8_weights']=fp8_bits(w*50)
    t['int32_indices']=((np.cumsum(r.integers(0,3,n))[:,None]>>np.arange(32))&1).astype(np.uint8)
    t['random_bits']=r.integers(0,2,(n,16)).astype(np.uint8)
    t['zero_pages']=np.zeros((n,16),np.uint8)
    return t
def dbi_ac(b):
    # AC data bus inversion per 8-bit group: invert if more than 4 transitions
    g=b.shape[1]//8; out=np.zeros((b.shape[0],b.shape[1]+g),np.uint8)
    prev=np.zeros((g,8),np.uint8)
    for i in range(b.shape[0]):
        cur=b[i].reshape(g,8)
        inv=(cur!=prev).sum(1)>4
        cur=np.where(inv[:,None],1-cur,cur).astype(np.uint8)
        out[i,:b.shape[1]]=cur.reshape(-1); out[i,b.shape[1]:]=inv
        prev=cur
    return out
def dbi_dc(b):
    g=b.shape[1]//8; c=b.reshape(b.shape[0],g,8)
    inv=c.sum(2)>4
    c=np.where(inv[:,:,None],1-c,c).astype(np.uint8)
    return np.concatenate([c.reshape(b.shape[0],-1),inv.astype(np.uint8)],1)
def activity(b):
    tr=(b[1:]!=b[:-1]).mean()
    ones=b.mean()
    return float(tr),float(ones)

# ---------- optical link ----------
def opt_link(duty=1.0, extra_dB=0.0, lanes_per_bit=1.0, bits_per_sym=1.0, rate=None, wpe=None, sens=None, loss=None,
             tx=None, rx=None, serdes=None, tune=None, latch_fJ=0.0, shared_cw=True, extra_rx=0):
    """Energy per delivered bit in pJ. duty = fraction of symbols that emit light.
    shared_cw: a continuous laser sized for the peak; duty does not reduce it.
    Otherwise a directly modulated source whose output follows duty."""
    rate=rate or I('optics','lane_Gbps'); wpe=wpe or I('optics','wpe')
    sens=I('optics','rx_sens_dBm') if sens is None else sens
    loss=I('optics','loss_dB') if loss is None else loss
    tx=I('optics','tx_pJb') if tx is None else tx; rx=I('optics','rx_pJb') if rx is None else rx
    serdes=I('optics','serdes_pJb') if serdes is None else serdes; tune=I('optics','tune_mW') if tune is None else tune
    p_rx=1e-3*10**(sens/10)
    p_opt=p_rx*10**((loss+extra_dB+I('optics','margin_dB'))/10)
    p_el=p_opt/wpe
    sym=rate*1e9
    laser=p_el/sym*1e12*(1.0 if shared_cw else duty)
    tun=tune*1e-3/sym*1e12*lanes_per_bit
    parts=dict(laser=laser,tx=tx,rx=rx*(1+extra_rx),serdes=serdes,tune=tun,latch=latch_fJ*1e-3)
    parts={k:v/bits_per_sym for k,v in parts.items()}
    parts['total']=sum(parts.values())
    return parts

def bisect(f,lo,hi,n=60):
    flo=f(lo)
    for _ in range(n):
        m=(lo+hi)/2
        if (f(m)>0)==(flo>0): lo=m
        else: hi=m
    return (lo+hi)/2

# ---------- busbar ----------
def bus_loss(P,V,A_mm2,L,rho=None,feeds='end',nload=18,store=None):
    """Two-conductor busbar. Loads spread evenly along L. Returns I^2R loss in W.
    feeds: 'end' one feed at bottom, 'both' feeds at both ends, 'mid' feed at middle."""
    rho=rho or I('power','cu_rho'); A=A_mm2*1e-6
    Itot=P/V; x=(np.arange(nload)+0.5)/nload*L; il=np.full(nload,Itot/nload)
    if feeds=='end':
        edges=np.concatenate([[0],x]); cur=Itot-np.concatenate([[0],np.cumsum(il)[:-1]])
        return 2*rho/A*np.sum(np.diff(edges)*cur**2)
    if feeds=='both':
        # symmetric: each half fed from its own end
        return 2*bus_loss(P/2,V,A_mm2,L/2,rho,'end',nload//2)
    if feeds=='mid':
        return 2*bus_loss(P/2,V,A_mm2,L/2,rho,'end',nload//2)
    raise ValueError(feeds)

def taper_R(rho,L,A1,A2,n=2000):
    """Resistance of a linearly tapered round conductor from area A1 to A2."""
    r1,r2=math.sqrt(A1/math.pi),math.sqrt(A2/math.pi)
    r=np.linspace(r1,r2,n); return rho*np.mean(1/(math.pi*r**2))*L

# ---------- thermal ----------
def carnot(Th,Tc): return max(0.0,1-Tc/Th)
def teg_eff(Th,Tc,ZT):
    m=math.sqrt(1+ZT); return carnot(Th,Tc)*(m-1)/(m+Tc/Th)
def stack_rise(P,area,n,t_die=40e-6,k_bond=1.5,t_bond=10e-6,k_si=130.0):
    """Peak rise over the cooled face for n dies each dissipating P/n, cooled from one face."""
    Rl=(t_die/k_si+t_bond/k_bond)/area
    # heat from die i passes through i layers
    return sum((P/n)*(i+1)*Rl for i in range(n))

def channel_h(k,rho,cp,nu,v,D,L):
    Re=v*D/nu; Pr=nu*rho*cp/k
    if Re<2300:
        Gz=D/L*Re*Pr; Nu=3.66+0.0668*Gz/(1+0.04*Gz**(2/3)); f=64/Re
    else:
        f=(0.79*math.log(Re)-1.64)**-2; Nu=(f/8)*(Re-1000)*Pr/(1+12.7*math.sqrt(f/8)*(Pr**(2/3)-1))
    dp=f*L/D*0.5*rho*v*v
    return Nu*k/D,dp,Re

WATER=dict(k=0.62,rho=994,cp=4180,nu=0.73e-6)
def OIL(): return dict(k=I('thermal','oil_k'),rho=I('thermal','oil_rho'),cp=I('thermal','oil_cp'),nu=I('thermal','oil_nu'))

# ---------- queue ----------
def lane_sim(T=20000,load=0.7,base=8,shoulder=0,wake=0,hi=16,lo=4,seed=3,burst=True,policy='shoulder',lookahead=0,idle_frac=0.05):
    """Discrete-time multi-lane link. Returns latency stats and energy in lane-ticks."""
    r=rng(seed); cap=base
    if burst:
        st=np.zeros(T); s=0
        for t in range(T):
            if r.random()<0.01: s=1-s
            st[t]=s
        lam=np.where(st>0,1.6,0.4); lam=lam/lam.mean()*load*cap
    else: lam=np.full(T,load*cap)
    arr=r.poisson(lam)
    from collections import deque
    q=deque(); lat=[]; energy=0.0; on=False; pend=-1; maxq=0
    for t in range(T):
        for _ in range(arr[t]): q.append(t)
        ql=len(q)
        if policy=='shoulder' and shoulder:
            ahead=arr[t:t+lookahead].sum()-cap*lookahead if lookahead else 0
            sig=ql+max(ahead,0)
            if not on and pend<0 and sig>hi: pend=t+wake
            if pend>=0 and t>=pend: on=True; pend=-1
            if on and sig<lo: on=False
            c=cap+(shoulder if on else 0)
            energy+=cap+(shoulder if (on or pend>=0) else shoulder*idle_frac)
        elif policy=='always':
            c=cap+shoulder; energy+=c
        elif policy=='lpi':
            # standard low-power idle on every lane: lanes wake after 'wake' ticks and linger before sleeping
            want=min(cap+shoulder,ql)
            if want>on:
                if pend<0: pend=t+wake
                if t>=pend: on=want; pend=-1
            elif want<on:
                if ql==0: on=max(want,0)
            c=int(on)
            energy+=max(c,want if pend>=0 else 0)+(cap+shoulder-max(c,want if pend>=0 else 0))*idle_frac
        else:
            c=cap; energy+=cap
        for _ in range(min(c,len(q))): lat.append(t-q.popleft())
        maxq=max(maxq,len(q))
    lat=np.array(lat)
    return dict(mean=float(lat.mean()),p99=float(np.percentile(lat,99)),energy_per_pkt=energy/len(lat),served=len(lat),arrived=int(arr.sum()),maxq=maxq)
