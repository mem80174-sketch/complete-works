import json, math, os, itertools, csv
import numpy as np
from phys import *
from sched import seq, PHI, G
O={}
# ---- displacement instrument ----
def instrument(Pin=0.1, m=0.1, f=1e3, T=300, w=2e-3, loss=4e-4, sq=0.0, echo=True, mirror_ppm=10, L=0.05,
               recycle=0.0, trap=False, iso=1.0, lock=1.0, cmrr=1.0, eta=0.95, cap=2000, tech=1e-17, periodic=0.0):
    if echo:
        a=mirror_ppm*1e-6
        # choose input coupling so the cavity bandwidth matches the signal band
        Ft=c/(4*L*3*f)
        Ti=max(2*a,2*math.pi/Ft-2*a)
        F,pole,b=cavity(L,mirror_ppm,Ti)
    else:
        F,pole,b=1,1e12,1
    P=min(cap,Pin*b*(1+recycle))
    # damage limit 1 MW/cm2
    P=min(P,1e10*math.pi*w*w)
    d=disp(P=P,m=m,f=f,T=T,w=w,loss=loss,sq=sq,eta=eta,pole=pole,trap=trap)
    # technical noise: seismic-like and common-mode
    seis=1e-9/(f**2)*iso if f<1e4 else 0.0
    t=tech/cmrr
    tot=math.sqrt(d['total']**2+seis**2+t**2+periodic**2)/lock
    return dict(total=tot,P=P,pole=pole,**{k:v for k,v in d.items if k!='total'})
def tune(**kw):
    best=None
    for Pin in np.logspace(-6,1,36):
        r=instrument(Pin=Pin,**kw)
        if best is None or r['total']<best[0]['total']: best=(r,Pin)
    return best
base=dict(echo=True,mirror_ppm=10,T=300,loss=4e-4,sq=0,tech=1e-18,iso=1e-3,cmrr=1)
O['baseline_cavity']=tune(**base)
O['simple_michelson']=tune(**{**base,'echo':False})
# the echo version
the={**base,'mirror_ppm':1.6}
O['echo_supermirror']=tune(**the)
# baseline with same supermirror
O['baseline_supermirror']=tune(**the)
# feature sweeps
sw={}
for nm,ch in (('cryo 123K',dict(T=123)),('cryo 20K',dict(T=20)),('cryo 4K',dict(T=4)),('crystalline',dict(loss=4e-5)),
              ('squeeze 3.2',dict(sq=3.2)),('squeeze 10',dict(sq=10)),('trap',dict(trap=True)),('isolation',dict(iso=1e-5)),
              ('split path cmrr 100',dict(cmrr=100)),('recycle 0.5',dict(recycle=0.5)),('heavier 1kg',dict(m=1.0)),('beam 5mm',dict(w=5e-3))):
    sw[nm]=tune(**{**the,**ch})[0]['total']
O['features']=sw
# frequency sweep
O['freq']={str(f):tune(**{**the,'f':f})[0]['total'] for f in (10,100,1e3,1e4,1e5)}
# time to see 1 am coherent shift
def t_for(asd,x=1e-18): return (asd/x)**2
O['seconds_for_1am']={k:t_for(O[k][0]['total']) for k in ('baseline_cavity','simple_michelson','echo_supermirror')}

# ---- structure instrument ----
def structure(E=3e5,T=300,dose=1e5,stack=True,theta=math.pi,vib_f=1e13,lens=20e-12):
    q=scale(E,theta)
    m=28*1.6605e-27; w=2*math.pi*vib_f
    vib=math.sqrt(hb/(2*m*w)/math.tanh(hb*w/(2*kB*T)))
    if E<=1e6:
        # imaging in matter: lens/aberration, vibration, dose
        inst=lens if stack else 50e-12
        res=max(q,math.sqrt(inst**2+(2*vib)**2))
        # dose-limited resolution
        # Rose criterion SNR 5 at 10 percent contrast; dose in electrons per square angstrom
        res=max(res, 1e-10*5/(0.1*math.sqrt(dose)))
        return res
    return q
O['structure']={}
for E in (1e3,3e4,3e5,1e9,7.8e9,2e10,1e11):
    O['structure']['%g'%E]=structure(E)
O['structure_T']={str(T):structure(3e5,T=T) for T in (4,77,300)}
O['structure_dose']={str(d):structure(3e5,dose=d) for d in (1e2,1e3,1e4,1e5,1e6)}
O['structure_nostack']=structure(3e5,stack=False)

# ---- combined latest design search ----
# knobs: cooling, coating, squeeze, trap, isolation, split, recycle, timing, mass
grid=dict(T=[300,123,20,4],loss=[4e-4,4e-5],sq=[0,3.2,10],trap=[False,True],iso=[1e-3,1e-5],cmrr=[1,100],recycle=[0,0.5])
res=[]
keys=list(grid)
for vals in itertools.product(*[grid[k] for k in keys]):
    kw=dict(zip(keys,vals))
    r,Pin=tune(**{**the,**kw})
    # cost index: cooling wall power via Carnot fraction, squeeze hardware, etc.
    heat=r['P']*1e-6+1e-3
    cool=heat*(300-kw['T'])/kw['T']/0.1 if kw['T']<300 else 0
    cost=cool+(5 if kw['sq'] else 0)+(2 if kw['loss']<1e-4 else 0)+(1 if kw['trap'] else 0)+(1 if kw['iso']<1e-3 else 0)
    res.append(dict(kw=kw,asd=r['total'],Pin=float(Pin),cost=cost))
res.sort(key=lambda x:x['asd'])
O['search_n']=len(res)
O['search_top']=res[:8]
# pareto: cheapest within 2x of best
b0=res[0]['asd']
O['search_cheap']=min([x for x in res if x['asd']<2*b0],key=lambda x:x['cost'])
# same options given to baseline: identical physics, so the gain is from the public parts
O['combined']=res[0]

# timing applied to the probe: periodic interference rejection
TM=json.load(open(H+'/raw/timing.json'))
O['timing_noise_lock']=TM['split']['noise_lock']

# software optimizer for never-touch scheduling
def optimize(kind,M=16,iters=3000):
    ph=np.sort(seq(kind,M)%1)
    for i in range(iters):
        prev=np.roll(ph,1); nxt=np.roll(ph,-1); prev=prev.copy; nxt=nxt.copy; prev[0]-=1; nxt[-1]+=1
        ph=(0.5*ph+0.25*(prev+nxt))
    p=np.sort(ph%1); return float(np.min(np.diff(np.r_[p,p[0]+1])))*M
O['optimized_schedule']={k:optimize(k) for k in ('golden','vdc','random','chaos')}

# prior combos retested
prior=[
 ('Dec 6 rank 1 echo pull-up shift sensor',dict(mirror_ppm=1.6,sq=10,m=1.0,f=1e4,L=0.01,w=0.5e-3,tech=0,iso=0)),
 ('Dec 6 V5 echo with crystalline coating and 20 K',dict(mirror_ppm=1.6,sq=10,m=1.0,f=1e4,L=0.01,w=0.5e-3,T=20,loss=4e-5,tech=0,iso=0)),
 ('Dec 6 facility class echo',dict(mirror_ppm=1.6,sq=10,m=40,f=3e3,L=0.1,w=0.06,T=20,loss=4e-5,cap=239e3,tech=0,iso=0)),
 ('Dec 6 chip-scale in-mat echo',dict(mirror_ppm=100,m=1e-9,f=1e5,L=1e-3,w=1e-5,cap=0.1,tech=0,iso=0)),
 ('Dec 6 rank 1 plus 3 echo and enclosing stack',dict(mirror_ppm=1.6,sq=10,m=1.0/26,f=1e4,L=0.01,w=0.5e-3/5,tech=0,iso=0)),
 ('Dec 6 V5 with trapping',dict(mirror_ppm=1.6,sq=10,m=1.0,f=1e4,L=0.01,w=0.5e-3,T=20,loss=4e-5,trap=True,tech=0,iso=0)),
 ('Dec 6 V5 with LightGate recycling',dict(mirror_ppm=1.6,sq=10,m=1.0,f=1e4,L=0.01,w=0.5e-3,T=20,loss=4e-5,recycle=0.5,tech=0,iso=0)),
]
O['prior']={}
for nm,kw in prior:
    r,Pin=tune(**{**base,**kw})
    O['prior'][nm]=dict(asd=r['total'],one_year=r['total']/math.sqrt(3.156e7),P=r['P'],pole=r['pole'])
json.dump(O,open(H+'/raw/system.json','w'),indent=1,default=float)
print('ok')
