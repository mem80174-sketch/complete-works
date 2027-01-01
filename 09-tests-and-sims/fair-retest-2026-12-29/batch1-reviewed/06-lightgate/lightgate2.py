import numpy as np, json, math, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
c=299792458.
tq=lambda Q,l:Q/(2*math.pi*c/l)
tl=lambda dbm,n:n/((dbm/4.342944819)*c)
media={'L0_fiber_0.2dBkm':tl(0.2e-3,1.468),'L1_Si3N4':tq(4.22e8,1570e-9),'L2_glass':tl(0.29,1.46),'L3_gel':tl(23,1.35),'L4_CaF2':tq(3e11,1550e-9)}
R={'tau_ns':{k:v*1e9 for k,v in media.items()}}
# Fiber loop with a coupler: splice/coupler loss per round trip dominates. 0.1 dB per round trip on 100 m.
for Lc in (10,100,1000):
    Tr=Lc*1.468/c; a=0.1/4.342944819+Lc*0.2e-3/4.342944819
    R[f'fiber_loop_{Lc}m_with_0.1dB_coupler_ns']=Tr/a*1e9
sw=10**(-1.3/10)
ret={}
for k,t in media.items():
    for d in (1e-9,1e-7,1e-5,1e-4):
        v=math.exp(-d/t)*sw*sw
        ret[f'{k}_{d*1e9:g}ns']=dict(shared_tip=v,per_loop_switch=v)
R['retained']=ret
# switch time penalty 3 ns
R['kept_during_3ns_switch']={k:math.exp(-3e-9/t) for k,t in media.items()}
# Stored versions: storage time is the material's own
R['stored_s']={'afterglow_gel':5*3600,'Pr_YSO':40,'Eu_YSO':52.9*60,'Er_silica':10e-3}
# Golden ratio sizing: count coincident resonances among 7 loops in a band
def shared(Ls,band=0.02,tol=1e-5):
    # resonances at integer/L
    res=[]
    for i,L in enumerate(Ls):
        f0=1.0; lo,hi=f0*(1-band/2),f0*(1+band/2)
        m=np.arange(math.ceil(lo*L),math.floor(hi*L)+1)/L
        res.append(m)
    cnt=0
    for i in range(len(res)):
        for j in range(i+1,len(res)):
            a,b=res[i],res[j]
            idx=np.searchsorted(b,a)
            for off in (0,-1):
                k=np.clip(idx+off,0,len(b)-1)
                cnt+=int((np.abs(b[k]-a)<tol).sum())
    return cnt
L0=2000.; phi=(1+5**0.5)/2; rng=np.random.default_rng(0)
sets={'equal':[L0]*7,'integer':[L0*(i+1) for i in range(7)],'fib':[L0*f for f in (1,2,3,5,8,13,21)],
 'golden':[L0*phi**i for i in range(7)],'golden_quarter':[L0*phi**(i/4) for i in range(7)],
 'sqrt2':[L0*2**(i/2) for i in range(7)],'prime':[L0*p/101 for p in (101,103,107,109,113,127,131)]}
R['shared_resonances']={k:shared(v) for k,v in sets.items()}
# normalized by number of resonances
R['resonance_count']={k:int(sum(L*0.02 for L in v)) for k,v in sets.items()}
rnd=[shared(list(L0*rng.uniform(1,2,7))) for _ in range(20)]
R['random_1to2']=dict(mean=float(np.mean(rnd)),min=int(min(rnd)))
# fabrication error 1e-4
R['golden_quarter_with_1e-4_error']=float(np.mean([shared([L*(1+rng.normal(0,1e-4)) for L in sets['golden_quarter']]) for _ in range(10)]))
R['equal_with_1e-4_error']=float(np.mean([shared([L*(1+rng.normal(0,1e-4)) for L in sets['equal']]) for _ in range(10)]))
json.dump(R,open('results.json','w'),indent=1)
print({k:v for k,v in R.items() if k!='retained'})
print({k:round(v['shared_tip'],4) for k,v in ret.items()})
