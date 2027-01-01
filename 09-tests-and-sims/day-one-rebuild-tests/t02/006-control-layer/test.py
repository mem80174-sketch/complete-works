import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','common'))
from model import *
MEM=np.array([0.2,0.8,0.5]); DEM=np.array([1.0,0.9,0.3])
def workload(T=2000,seed=11):
    # repeating training-step pattern with noise: compute, communicate, compute, idle
    r=rng(seed); pat=[0,0,1,0,1,2]; ph=np.zeros(T,int); t=0; i=0
    while t<T:
        n=int(r.integers(15,30)); s=pat[i%len(pat)] if r.random()>0.15 else int(r.integers(0,3))
        ph[t:t+n]=s; t+=n; i+=1
    return ph
F=np.linspace(0.5,1.0,11); FL=np.linspace(0.3,1.5,13)
def perf(f,m): return (1-m)*f+m*np.minimum(1,f/0.7)
def power(f,T):
    v=0.6+0.4*f; return 1000*(0.85*v*v*f+0.15*np.exp((np.minimum(T,120)-60)/30))
def pump(fl): return 20*fl**3
def Rth(fl): return 0.012+0.02/fl
def best(m,d,temp,sla=0.95):
    ff=F[:,None]; fl=FL[None,:]
    p0=power(ff,temp)*max(d,0.3); tn=temp+0.2*(35+p0*Rth(fl)-temp)
    p=power(ff,tn)*max(d,0.3)+pump(fl)
    w=perf(ff,m)*d
    ok=(perf(ff,m)>=sla)&(tn<82) if d>0.5 else (tn<82)&(ff>=0)
    sc=np.where(ok,w/p,-1)
    i,j=np.unravel_index(np.argmax(sc),sc.shape); return F[i],FL[j]
def run(policy,T=2000,seed=11,model=None,ctrl_W=0.0,lag=3):
    ph=workload(T,seed); temp=60.0; E=0; W=0; over=0; miss=0
    age=0
    for t in range(T):
        age=age+1 if t and ph[t]==ph[t-1] else 0
        s=ph[t]
        if policy=='fixed': f,fl=1.0,1.0
        elif policy=='dvfs':
            o=ph[max(t-lag,0)]; f,fl=best(MEM[o],DEM[o],temp)
        elif policy=='oracle': f,fl=best(MEM[s],DEM[s],temp)
        elif policy=='learned':
            o=ph[max(t-lag,0)]
            # age of observed phase
            a=0; k=max(t-lag,0)
            while k-a>0 and ph[k-a-1]==o: a+=1
            pr=model.predict(o,a,lag); f,fl=best(MEM[pr],DEM[pr],temp)
        p=power(f,temp)*max(DEM[s],0.3); temp+=0.2*(35+p*Rth(fl)-temp)
        if temp>85: over+=1
        if DEM[s]>0.5 and perf(f,MEM[s])<0.95-1e-9: miss+=1
        E+=p+pump(fl)+ctrl_W; W+=perf(f,MEM[s])*DEM[s]
    return dict(work_per_kJ=float(W/E*1000),energy_kJ=float(E/1000),work=float(W),over=over,sla_miss=miss)
class Observer:
    def __init__(s): s.c={}
    def fit(s,ph,lag=3):
        age=0
        for t in range(len(ph)-lag):
            age=age+1 if t and ph[t]==ph[t-1] else 0
            k=(ph[t],min(age//3,12)); s.c.setdefault(k,np.zeros(3))[ph[t+lag]]+=1
    def predict(s,o,a,lag):
        v=s.c.get((o,min(a//3,12))); return o if v is None else int(v.argmax())
res={}
res['fixed']=run('fixed'); res['dvfs']=run('dvfs'); res['oracle']=run('oracle')
ob=Observer(); curve=[]
for ep in range(5):
    ob.fit(workload(2000,100+ep)); curve.append(run('learned',model=ob)['work_per_kJ'])
res['learning_curve']=curve; res['learned']=run('learned',model=ob)
avgP=res['dvfs']['energy_kJ']*1000/2000
res['learned_gain']=res['learned']['work_per_kJ']/res['dvfs']['work_per_kJ']-1
res['oracle_gain']=res['oracle']['work_per_kJ']/res['dvfs']['work_per_kJ']-1
res['breakeven_ctrl_W']=res['learned_gain']*avgP; res['oracle_breakeven_ctrl_W']=res['oracle_gain']*avgP
res['ctrl_sweep']={c:run('learned',model=ob,ctrl_W=c)['work_per_kJ'] for c in (0,1,5,10,20)}
res['seeds']={s:dict(dvfs=run('dvfs',seed=s)['work_per_kJ'],learned=run('learned',seed=s,model=ob)['work_per_kJ'],oracle=run('oracle',seed=s)['work_per_kJ']) for s in (1,2,3)}
res['lag_sweep']={l:dict(dvfs=run('dvfs',lag=l)['work_per_kJ'],oracle=res['oracle']['work_per_kJ']) for l in (1,3,10)}
# traffic lookahead
res['traffic']={la:lane_sim(T=10000,load=0.7,shoulder=4,wake=10,lookahead=la) for la in (0,5,10,20)}
res['traffic_lpi']=lane_sim(T=10000,load=0.7,shoulder=4,wake=10,policy='lpi')
# priority preemption
def prio(preempt,T=20000,seed=5):
    r=rng(seed); from collections import deque
    hi=deque(); lo=deque(); lh=[]; ll=[]
    for t in range(T):
        for _ in range(r.poisson(0.8)): hi.append(t)
        for _ in range(r.poisson(6.4)): lo.append(t)
        c=8
        if preempt:
            while c and hi: lh.append(t-hi.popleft()); c-=1
            while c and lo: ll.append(t-lo.popleft()); c-=1
        else:
            while c and (hi or lo):
                if hi and (not lo or hi[0]<=lo[0]): lh.append(t-hi.popleft())
                else: ll.append(t-lo.popleft())
                c-=1
    return dict(hi=float(np.mean(lh)),lo=float(np.mean(ll)))
res['priority']=dict(fifo=prio(False),preempt=prio(True))
# metering: pay per need = power gating idle blocks
res['metering']=dict(idle_share=float(np.mean(workload()==2)))
# converter resolution: ADC energy scales with 2^bits (Walden)
res['adc']={b:dict(rel_energy=2**(b-8)) for b in (6,8,10,12)}
# clock: jitter-limited ENOB
def enob(fin,tj): return (-20*math.log10(2*math.pi*fin*tj)-1.76)/6.02
res['clock']={f'{tj}fs':enob(16e9,tj*1e-15) for tj in (50,100,200)}
save('006',res)
