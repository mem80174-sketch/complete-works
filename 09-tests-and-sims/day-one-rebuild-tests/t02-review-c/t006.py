from model import *
from collections import deque
R={}
F=np.linspace(0.4,1.0,13); FL=np.array([0.4,0.6,0.8,1.0,1.3,1.6])
INLET=I('inlet_C')
def Rth(fl): return 0.006+0.011/fl
def pump(fl): return 12*fl**3
LINK=14.4e12*3.0e-12  # 1.8 TB/s NVLink-class links at about 3 pJ/bit
def link_W(rate,need,mode):
    if mode=='fixed': return LINK
    if mode=='lpi': return LINK*(0.3+0.7*min(1.0,need+0.25))
    return LINK*(0.3+0.7*rate)

class Observer:
    def __init__(s): s.tab={}; s.tr={}; s.dur={}
    def fit(s,seed):
        ph,m,d,u=workload(1500,seed); r=np.random.default_rng(seed+99)
        age=0
        for t in range(len(ph)):
            age=age+1 if t and ph[t]==ph[t-1] else 0
            a=s.tab.setdefault(int(ph[t]),[0,0,0]); a[0]+=m[t]+r.normal(0,0.05); a[1]+=d[t]+r.normal(0,0.05); a[2]+=1
            if t and ph[t]!=ph[t-1]:
                k=int(ph[t-1]); s.tr.setdefault(k,np.zeros(4))[ph[t]]+=1
                s.dur.setdefault(k,[]).append(prev)
            prev=age+1
    def est(s,p):
        a=s.tab.get(p); return (0.5,1.0) if a is None else (a[0]/a[2],a[1]/a[2])
    def ahead(s,p,age,lag):
        ds=s.dur.get(p)
        if not ds or p not in s.tr: return p
        ds=np.array(ds); alive=(ds>age).sum
        if alive and ((ds>age)&(ds<=age+lag)).sum/alive>0.5: return int(s.tr[p].argmax)
        return p

def choose(m,d,T,u,feats,sla=0.95,gears=None):
    ff=(gears if gears is not None else F)[:,None]; fl=FL[None,:] if 'cool' in feats else np.array([[1.0]])
    idle=d<0.5
    gate=0.6 if (idle and 'gate' in feats) else 0.0
    util=u if not idle else 0.2
    p0=gpu_power(ff,T,util,gate); Tn=T+0.5*(INLET+p0*Rth(fl)-T)
    p=gpu_power(ff,Tn,util,gate)+pump(fl)
    w=gpu_perf(ff,m)
    ok=(Tn<80)&((w>=sla*min(d,1.0)) if not idle else True)
    sc=np.where(ok,p/np.maximum(w,1e-3) if not idle else p,1e9)
    i,j=np.unravel_index(np.argmin(sc),sc.shape)
    return float(ff[i,0]),float(fl[0,j]),gate

def run(policy,feats=,T=1500,seed=3,ob=None,ctrl_W=0.0,lag=3,gears=None,cap=1.0,linkmode='lpi',cset=(0.6,55)):
    ph,m,d,u=workload(T,seed); temp=60.0; E=W=0; miss=0; over=0; fl=1.0; ages=np.zeros(T,int)
    for t in range(1,T): ages[t]=ages[t-1]+1 if ph[t]==ph[t-1] else 0
    cache={}
    for t in range(T):
        k=max(t-lag,0); o=int(ph[k])
        if policy=='fixed': f,fl,g=1.0,1.0,0.0
        elif policy=='reactive':
            # standard utilization-driven DVFS: lower clock when utilization is low
            util_obs=1-0.5*m[k] if d[k]>0.5 else 0.2
            f=float(np.clip(0.5+0.55*util_obs,0.5,1.0)); g=0.6 if d[k]<0.5 else 0.0
        elif policy=='zeus':
            # learned per-phase clock from the same observer, cooling separate
            key=(o,round(temp),round(u[k],2))
            if key not in cache:
                me,de=ob.est(o); cache[key]=choose(me,de,temp,u[k],{'gate'})
            f,_,g=cache[key]
        elif policy=='jobcap':
            # learned per-job power cap (Zeus style) with idle gating
            f=cap if d[k]>0.5 else 0.5; g=0.6 if d[k]<0.5 else 0.0
        elif policy=='oracle':
            f,fl,g=choose(m[t],d[t],temp,u[t],feats,gears=gears)
        else:
            p=ob.ahead(o,ages[k],lag) if 'look' in feats else o
            key=(p,round(temp),round(u[k],2))
            if key not in cache:
                me,de=ob.est(p); cache[key]=choose(me,de,temp,u[k],feats,gears=gears)
            f,fl2,g=cache[key]
            if 'cool' in feats: fl=fl2
        if 'cool' not in feats and policy!='fixed':
            fl=float(np.clip(cset[0]+0.05*(temp-cset[1]),0.4,1.6))
        idle=d[t]<0.5; util=0.2 if idle else u[t]
        if not idle: g=0.0
        p=float(gpu_power(f,temp,util,g))
        temp+=0.2*(INLET+p*Rth(fl)-temp)
        need=0.2 if idle else 0.3+0.7*m[t]
        if linkmode=='coord':
            # lanes follow the measured link demand with one tick of delay and a margin
            kk=max(t-1,0); nk=0.2 if d[kk]<0.5 else 0.3+0.7*m[kk]
            rate=min(1.0,nk+0.1)
            lw=link_W(rate,need,'coord'); lim=min(1.0,rate/need)
        else: lw=link_W(1,need,linkmode); lim=1.0
        perf=float(gpu_perf(f,m[t]))*lim
        if temp>85: over+=1
        if not idle and perf<0.95*min(d[t],1)-1e-6: miss+=1
        E+=p+pump(fl)+lw+ctrl_W; W+=0 if idle else min(perf,d[t])
    return dict(work_per_kJ=W/E*1000,avg_W=E/T,work=W,miss=miss,over=over)

ob=Observer; curve=[]
ALL={'gate','cool','look'}
for ep in range(5):
    ob.fit(100+ep); curve.append(run('the',ALL,ob=ob,linkmode='coord')['work_per_kJ'])
R['learning_curve']=curve
R['fixed']=run('fixed',linkmode='fixed')
R['reactive']=run('reactive')
best_c=max(((a,b) for a in (0.4,0.7,1.0,1.3) for b in (50,55,60)),key=lambda c:run('zeus',ob=ob,cset=c)['work_per_kJ'])
caps={float(x):run('jobcap',cap=float(x),cset=best_c) for x in np.linspace(0.7,1.0,7)}
bc=max((x for x in caps if caps[x]['work']>=0.95*caps[1.0]['work']),key=lambda x:caps[x]['work_per_kJ'])
R['jobcap']=dict(caps[bc],cap=bc)
R['zeus_cooling']=best_c
R['zeus']=run('zeus',ob=ob,cset=best_c)
R['cool_only']=run('the',{'gate','cool'},ob=ob)
R['look_only']=run('the',{'gate','look'},ob=ob,cset=best_c)
R['link_only']=run('the',{'gate'},ob=ob,linkmode='coord',cset=best_c)
R['cool_look']=run('the',ALL,ob=ob)
R['the']=run('the',ALL,ob=ob,linkmode='coord')
R['oracle']=run('oracle',ALL,ob=ob,linkmode='coord')
base=R['zeus']['work_per_kJ']
R['gain']=R['the']['work_per_kJ']/base-1
R['breakeven_ctrl_W']=R['gain']*R['zeus']['avg_W']
R['ctrl_sweep']={c:run('the',ALL,ob=ob,linkmode='coord',ctrl_W=c)['work_per_kJ'] for c in (0,2,5,10,20)}
R['seeds']={s:dict(zeus=run('zeus',ob=ob,seed=s,cset=best_c)['work_per_kJ'],the=run('the',ALL,ob=ob,seed=s,linkmode='coord')['work_per_kJ'],reactive=run('reactive',seed=s)['work_per_kJ']) for s in (1,2,4)}
R['lag']={l:dict(zeus=run('zeus',ob=ob,lag=l,cset=best_c)['work_per_kJ'],the=run('the',ALL,ob=ob,lag=l,linkmode='coord')['work_per_kJ']) for l in (1,6,10)}
save('006',R)

# Brains 1 to 3: split the control work. One brain handles all functions serially; more brains cut decision delay.
R['brains']={}
for nb in (1,2,3):
    lagb=max(1,round(6/nb))
    r=run('the',ALL,ob=ob,linkmode='coord',lag=lagb,ctrl_W=1.0*nb)
    R['brains'][nb]=dict(lag=lagb,work_per_kJ=r['work_per_kJ'],miss=r['miss'])
# workers per function vs one shared observer: learning speed
R['workers']={}
for nw in (1,4):
    o2=Observer
    for ep in range(nw): o2.fit(200+ep)
    R['workers'][nw]=run('the',ALL,ob=o2,linkmode='coord')['work_per_kJ']

# Gear shifter throttle
R['gears']={n:run('the',ALL,ob=ob,linkmode='coord',gears=np.linspace(0.4,1.0,n))['work_per_kJ'] for n in (3,5,7,13)}

# Vending-machine metering across a rack of 18 trays with uneven demand
def vending(mode,T=1500,seed=8,n=18):
    r=np.random.default_rng(seed)
    dem=np.zeros((T,n))
    for i in range(n):
        ph,m,d,u=workload(T,seed+i); dem[:,i]=d*u
    budget=0.75*n
    if mode=='even':
        give=np.minimum(dem,budget/n)
    elif mode=='cap':
        # standard rack power capping: scale all down proportionally
        s=dem.sum(1); give=dem*np.minimum(1,budget/np.maximum(s,1e-9))[:,None]
    else:
        give=np.zeros_like(dem); store=0.0; cap=2.0
        for t in range(T):
            s=dem[t].sum; avail=budget+min(store,0.2*budget)
            if s<=budget:
                give[t]=dem[t]; store=min(cap,store+(budget-s)*0.95)
            else:
                tot=min(s,avail); give[t]=dem[t]*tot/s; store-=max(0,tot-budget)
    return dict(served=float(give.sum/dem.sum),peak=float(give.sum(1).max),supply_peak=float(min(give.sum(1).max,budget)))
R['vending']={m:vending(m) for m in ('even','cap','vend')}
# store size for the vending buffer: 0.2 of rack power for 1 s
R['vending_store_L']=0.2*I('rack_kW')/I('cap_kW_L')

# Controlled shunt and regulator: a bypass regulator vs switching regulator
def reg(kind,Vin=1.0,Vout=0.8,Iload=1000):
    if kind=='shunt': return (Vin-Vout)*Iload
    if kind=='linear': return (Vin-Vout)*Iload
    return Vout*Iload*(1/0.9-1)
R['regulator']={k:reg(k) for k in ('shunt','linear','switch')}
# pause by bypass: diverting flow around an idle unit
R['bypass']={frac:dict(pump_saved=1-(1-frac)**3) for frac in (0.1,0.3)}

# Pin array: reconfigure which of 16 units serve a skewed load
def pins(mode,T=4000,seed=4,n=16):
    r=np.random.default_rng(seed); q=np.zeros(n); wait=0; tot=0; hot=0
    for t in range(T):
        if t%200==0: hot=r.integers(n)
        p=np.ones(n); p[hot]=4; p/=p.sum
        a=r.poisson(p*0.7*n); q+=a; tot+=a.sum
        if mode=='fixed': capv=np.ones(n)
        elif mode=='balance':
            # standard work stealing: move excess to idle units
            capv=np.ones(n); ex=np.maximum(q-1,0); fr=np.maximum(1-q,0); mv=min(ex.sum,fr.sum)
            if mv>0: q=q-ex*mv/ex.sum+fr*mv/fr.sum
        else:
            # reconfigurable array: capacity follows the queue shape, total fixed
            capv=n*np.maximum(q,0.05)/np.maximum(q,0.05).sum
        q=np.maximum(q-capv,0); wait+=q.sum
    return wait/tot
R['pins']={m:pins(m) for m in ('fixed','balance','pins')}

# Clock: radial optical spokes with learned deskew vs electrical H-tree and resonant clock
Pclk=I('clock_share')*I('gpu_W')
glob=Pclk/3
def optical_clock(receivers,fJ=100,f=2e9,wpe=0.17,loss_dB=6):
    return receivers*fJ*1e-15*f*10**(loss_dB/10)/wpe
# optical replaces only the long trunk; local electrical fanout remains
R['clock']=dict(clock_W=Pclk,global_W=glob,resonant_global_W=glob*I('resonant_frac'),
  optical={n:optical_clock(n) for n in (64,1024,16384)},
  hybrid={tr:glob*(1-tr)+optical_clock(1024) for tr in (0.1,0.2,0.3)},
  skew_ps_per_mm=1.45e-3/3e8*1e12)
r=np.random.default_rng(1); off=r.normal(0,20,64); est=np.zeros(64); dk=[]
for i in range(8):
    est+=0.5*(off-est+r.normal(0,2,64)); dk.append(float(np.std(off-est)))
R['deskew_ps']=dk
# : leave idle units on for backfill work instead of gating
def idle_choice(backfill,wake_cost=0.05):
    gate=0.4*0.2*I('gpu_W')+wake_cost*I('gpu_W')
    on=float(gpu_power(0.5,60,0.5))
    return dict(gate_W=gate,on_W=on,useful_per_W=backfill*0.5/on)
R['idle_policy']={b:idle_choice(b) for b in (0.2,0.5,1.0)}
save('006',R)
print({k:(R[k]['work_per_kJ'] if isinstance(R[k],dict) and 'work_per_kJ' in R[k] else R[k]) for k in ('fixed','reactive','jobcap','zeus','cool_only','look_only','link_only','cool_look','the','oracle','gain','breakeven_ctrl_W','brains','workers','gears','vending','pins','clock','learning_curve','seeds','lag','zeus_cooling')})
print(R['the'],R['zeus'],R['cool_look'])
