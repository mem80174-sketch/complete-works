import json, math, os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
INP=json.load(open(os.path.join(H,'inputs.json')))
def I(k): return INP[k][0]
CU=1.72e-8
def save(n,o):
    json.dump(o,open(os.path.join(H,'raw',n+'.json'),'w'),indent=1,default=lambda x: x.item() if hasattr(x,'item') else (x.tolist() if hasattr(x,'tolist') else str(x)))
def load(n): return json.load(open(os.path.join(H,'raw',n+'.json')))
def bisect(f,lo,hi,n=50):
    flo=f(lo)
    for _ in range(n):
        m=(lo+hi)/2; fm=f(m)
        if (fm>0)==(flo>0): lo,flo=m,fm
        else: hi=m
    return (lo+hi)/2
def qwen():
    d=np.load(os.path.join(H,'raw','qwen_data.npz')); return {k:d[k] for k in d.files}
WATER=dict(k=0.62,rho=994,cp=4180,nu=0.73e-6)
OIL=dict(k=I('oil_k'),rho=I('oil_rho'),cp=I('oil_cp'),nu=I('oil_nu'))
LM=dict(k=16.5,rho=6440,cp=296,nu=3.7e-7)
AIR=dict(k=0.026,rho=1.2,cp=1005,nu=1.5e-5)
def channel(fl,v,D,L):
    Re=max(v*D/fl['nu'],1e-6); Pr=fl['nu']*fl['rho']*fl['cp']/fl['k']
    if Pr<0.1:
        Pe=Re*Pr; Nu=5+0.025*Pe**0.8
        f=64/Re if Re<2300 else (0.79*math.log(Re)-1.64)**-2
    elif Re<2300:
        Gz=D/L*Re*Pr; Nu=3.66+0.0668*Gz/(1+0.04*Gz**(2/3)); f=64/Re
    else:
        f=(0.79*math.log(Re)-1.64)**-2
        Nu=(f/8)*(Re-1000)*Pr/(1+12.7*math.sqrt(f/8)*(Pr**(2/3)-1))
    return Nu*fl['k']/D, f*L/D*0.5*fl['rho']*v*v, Re
def teg(Th,Tc,ZT=None):
    m=math.sqrt(1+(ZT or I('ZT'))); return max(0,1-Tc/Th)*(m-1)/(m+Tc/Th)
def bus(P,src,V=None,A=None,L=2.0,n=18):
    V=V or I('bus_V'); A=(A or I('bus_mm2'))*1e-6; It=P/V
    x=np.linspace(0,L,401); cur=np.zeros_like(x)
    for s,w in src: cur[x>=s]+=It*w
    for l in (np.arange(n)+0.5)/n*L: cur[x>=l]-=It/n
    return 2*CU/A*np.sum(cur[:-1]**2)*L/400
def link_pJb(d): return min(1.0+I('cu_pJb_m')*d, I('cpo_pJb'))

# ---------- GPU power and performance ----------
def volt(f): return 0.55+0.45*f
def gpu_power(f,T,util=1.0,gate=0.0,Pmax=None):
    Pmax=Pmax or I('gpu_W')
    dyn=0.8*Pmax*volt(f)**2*f*(0.25+0.75*util)
    leak=0.2*Pmax*np.exp((np.minimum(T,110)-60)/50)*(1-gate)
    return dyn+leak
def gpu_perf(f,m):
    # m: share of time bound by memory; memory-bound part saturates at 0.7
    return (1-m)*f+m*np.minimum(1.0,f/0.7)

def workload(T=1500,seed=3):
    """Phase sequence of an AI training step. Activity of each phase comes from real Qwen activations."""
    q=qwen(); r=np.random.default_rng(seed)
    acts=[np.abs(q[k]) for k in sorted(q) if k.endswith('_x')]
    act=np.array([float((a>0.1*a.mean()).mean()) for a in acts])
    act=0.5+0.5*(act-act.min())/(act.max()-act.min()+1e-9)
    pat=[0,1,0,1,2,3]
    mem=np.array([0.15,0.75,0.4,0.9]); dem=np.array([1.0,0.95,0.8,0.2])
    ph=np.zeros(T,int); u=np.zeros(T); t=0; i=0
    while t<T:
        n=int(r.integers(12,30)); s=pat[i%len(pat)] if r.random()>0.1 else int(r.integers(0,4))
        ph[t:t+n]=s; u[t:t+n]=act[r.integers(len(act))]; t+=n; i+=1
    return ph,mem[ph],dem[ph],u
