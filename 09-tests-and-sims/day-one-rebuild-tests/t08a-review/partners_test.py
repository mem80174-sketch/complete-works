"""Named partners modeled with the HyperID system."""
import json, math, os, sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE,'common'))
from system import *
OUT={}
P=power(1); A=LD['core_m2']; c0=2.998e8
rng=np.random.default_rng(7)

# ---- LightGate: optical buffer between modules ----
lg={}
for nm,loss_dB_m,n in (('gel loop 0.23 dB/cm',23,1.35),('gel loop 2.4 dB/cm',240,1.35),('silicon nitride 0.123 dB/m',0.123,1.9),('fiber 0.2 dB/km',2e-4,1.47)):
    alpha=loss_dB_m/4.343; tau=1/(alpha*c0/n)
    for sw in (100e-12,3e-9):
        kept=math.exp(-sw/tau)*(10**(-1.3/10))**2
        lg[f'{nm}, switch {sw*1e9:g} ns']=dict(hold_s=tau, kept_per_event=kept, bits_held_at_50Gbps=tau*50e9)
OUT['LightGate']=lg
# recapture of stray light: LightGate holds and redirects light that missed modules
lc=IN['light_chain']; i=1
at_mod=Q*lc['ACDC'][i]*lc['driver'][i]*lc['emitter'][i]*lc['wall'][i]*math.exp(-lc['att'][i]*lc['path_m'])
missed=at_mod*(1-lc['capture'][i])
OUT['LightGate_recapture_W']={k:missed*v['kept_per_event']*lc['capture'][i]*lc['pv'][i]*lc['conv'][i] for k,v in lg.items()}

# ---- Probe stack and golden-ratio timing ----
def collisions(ratio, N=100000, w=0.01, jitter=0.0):
    k=np.arange(N)
    ph=(k*ratio + (rng.normal(0,jitter,N) if jitter else 0))%1.0
    d=np.minimum(ph,1-ph)
    return float(np.mean(d<w))
gt={}
for nm,r in (('golden',(1+5**0.5)/2),('root 2',2**0.5),('3/2',1.5),('8/5',1.6)):
    gt[nm]=collisions(r)
gt['random jitter']=float(np.mean(np.minimum(x:=rng.random(100000),1-x)<0.01))
# many neighbours: peak simultaneous pulses
def peak(sched, M=16, T=20000, slots=50):
    cnt=np.zeros(T*slots,dtype=np.int16)
    for m in range(M):
        t=sched(m,T)
        idx=(t*slots).astype(int)%(T*slots)
        np.add.at(cnt,idx,1)
    return int(cnt.max()), float(np.mean(cnt>1))
g=(1+5**0.5)/2
gt['16 routes golden phase']=peak(lambda m,T: np.arange(T)+(m*g)%1, T=5000)
gt['16 routes evenly spaced phase']=peak(lambda m,T: np.arange(T)+m/16, T=5000)
gt['16 routes random phase']=peak(lambda m,T: np.arange(T)+rng.random(), T=5000)
# routes added one at a time without knowing the final count: smallest gap after each addition
def mingap(seq):
    out=[]
    for n in range(2,len(seq)+1):
        s=np.sort(np.array(seq[:n])%1); out.append(np.min(np.diff(np.r_[s,s[0]+1]))*n)
    return float(min(out))
def vdc(i):
    r=0.0; f=0.5
    while i: r+=f*(i&1); i>>=1; f/=2
    return r
gt['growing set worst gap x count']={'golden':mingap([m*g for m in range(32)]), 'fixed 1/32 steps':mingap([m/32 for m in range(32)]), 'bit reversed':mingap([vdc(m) for m in range(32)]), 'random':mingap(list(rng.random(32)))}
OUT['golden_ratio_timing']=gt
# split-path reference tap
OUT['split_path_tap']={str(t):dict(main_loss_dB=-10*math.log10(1-t), ref_dB=10*math.log10(t)) for t in (0.001,0.01,0.05)}
# probe inside the medium: smallest resolvable feature and smallest measurable shift
lam=1.55e-6
probe={}
for P_W in (1e-6,1e-3):
    for bw in (1,1e3,1e6):
        nph=P_W/(6.626e-34*c0/lam)/bw
        probe[f'{P_W:g} W {bw:g} Hz']=lam/(4*math.pi*math.sqrt(nph))
# thermal index noise in a fluid path
f=FL['FC40']
OUT['probe_stack']=dict(diffraction_limit_m=lam/2/1.3, shot_noise_shift_m=probe,
    thermal_path_noise_note='fluid index drifts about 4e-4 per K for fluorocarbons (assumed class value)',
    path_shift_per_mK_over_1mm=4e-4*1e-3*1e-3,
    attometer_m=1e-18)

# ---- Air-gap computer ----
ag={}
for nm,iso,il in (('single stage isolator',40,0.4),('dual stage isolator',60,0.6)):
    trap=-10*math.log10(0.02**3)
    ag[nm]=dict(reverse_isolation_dB=iso+trap, insertion_loss_dB=il, extra_link_energy_share=10**(il/10)-1)
ag['baffle tube 5 diameters dB']=31.99*5
# sealing the vessel: heat leaves through a closed coolant loop
ag['sealed vessel coolant loop']='closed loop through the wall; pump as cold plate'
OUT['air_gap']=ag

# ---- Self-refilling lanes ----
def lane(gap, heat, dp, L=0.01, area=A, n_index=1.0, fname='FC40', wet=2.0):
    """Finned lanes fed in 10 mm segments on both faces. wet = wetted area per footprint."""
    f=FL[fname]; Dh=2*gap; W=2*area/L
    u=dp*gap**2/(12*f['mu']*L)
    if n_index!=1.0: u*=(gap/0.2e-3)**(1/n_index-1)
    vol=u*gap*W*0.5; h=7.54*f['k']/Dh
    return dict(flow=vol, rise=heat/(2*area*wet)/h+heat/(vol*f['rho']*f['cp']), pump=dp*vol/0.3)
ln={}
for nm,ni in (('FC-40',1.0),('shear-thinning gel n 0.5',0.5)):
    thin=lane(0.1e-3,Q,5000,n_index=ni); wide=lane(0.4e-3,Q,5000,n_index=ni)
    ln[nm]=dict(thin=thin, wide=wide, flow_ratio=wide['flow']/thin['flow'])
def lane_power_for(gap, heat, target=30.0):
    lo,hi=1e-2,1e7
    for _ in range(70):
        mid=(lo*hi)**0.5
        if lane(gap,heat,mid)['rise']>target: lo=mid
        else: hi=mid
    return lane(gap,heat,hi)['pump']
loads=[100,200,424,800]; gaps=(0.05e-3,0.1e-3,0.15e-3,0.2e-3)
fixed={g:sum(lane_power_for(g,l) for l in loads)/len(loads) for g in gaps}
sw=sum(min(lane_power_for(g,l) for g in gaps) for l in loads)/len(loads)
ln['even varying load mean pump W']=dict(fixed={str(k):v for k,v in fixed.items()}, switched=sw)
def zone_power(hot_ratio, mode):
    zs=[1,1,1,hot_ratio]; tot=sum(zs); hs=[Q*z/tot for z in zs]
    def zp(g,h): return lane_power_for(g,h*4)/4
    if mode=='uniform': return min(4*zp(g,max(hs)) for g in gaps)
    if mode=='valve':
        g=min(gaps,key=lambda g: zp(g,max(hs))); return sum(zp(g,h) for h in hs)
    return sum(min(zp(g,h) for g in gaps) for h in hs)
ln['moving hot spot pump W']={str(r):dict(uniform=zone_power(r,'uniform'), zone_valve=zone_power(r,'valve'), switched=zone_power(r,'sw')) for r in (1.5,2,3)}
OUT['self_refilling_lanes']=ln

# ---- Chaos cooling ----
def channel(gain_h=1.0, gain_f=1.0, length=1.0, fname='water', Dh=0.3e-3, pump_W=0.5):
    """Wall channels at equal pumping power. Returns the temperature rise."""
    f=FL[fname]; L=0.02*length; area=A
    def run(u):
        Re=f['rho']*u*Dh/f['mu']; Pr=f['mu']*f['cp']/f['k']
        Nu=max(4.36, 0.023*Re**0.8*Pr**0.4 if Re>2300 else 0)*gain_h
        fr=(64/Re if Re<2300 else 0.316/Re**0.25)*gain_f
        h=Nu*f['k']/Dh; vol=u*Dh*(2*area/0.02)*0.5
        r=Q/(2*area*3)/h + Q/(vol*f['rho']*f['cp'])
        return r, fr*(L/Dh)*0.5*f['rho']*u*u*vol/0.3, Re
    lo,hi=1e-4,50.0
    for _ in range(80):
        m=(lo*hi)**0.5
        if run(m)[1]>pump_W: hi=m
        else: lo=m
    r,p,Re=run(lo); return dict(rise_K=r, Re=Re)
ch={}
for fn in ('water','FC40'):
    ch[fn+' straight']=channel(fname=fn)
    for gh,gf in ((1.13,1.13),(1.27,1.27),(1.27,1.1),(1.5,1.2),(1.27,1.6)):
        ch[f'{fn} heat x{gh} friction x{gf}']=channel(gh,gf,1.09,fname=fn)
OUT['chaos_cooling']=ch
OUT['chaos_curve_data_path']={str(x):dict(extra_fJ=e_cu(10*x)-e_cu(10)) for x in (1.024,1.09,1.46)}

# ---- 4 K quantum computer ----
cry=IN['cryo']
q4={}
cap=cry['small_capacity_W']
for nm,E in (('RSFQ 8-bit op',1e-15),('AQFP 8-bit adder',12e-18),('CMOS at 4 K, B200-class',1/OPS_PER_J)):
    q4[nm]=dict(ops_per_s_in_1p5W=cap/E, TFLOPS_per_wall_W=(1/E)/cry['small_W_per_W']/1e12)
q4['cooler W per W']=cry['small_W_per_W']
q4['filed cooler W per W']=2200/1.5
q4['fluid state at 4 K']='fluorocarbons, oils and water gels are frozen solid; only helium stays liquid'
q4['helium-4 liquid range K']='below 4.2 K at 1 atm; superfluid below 2.17 K'
# color binning: sort emitters by measured color and pair neighbours in the sorted list
em=rng.normal(0,1,4096)
rand_gap=np.abs(em[0::2]-em[1::2]).mean()
srt=np.sort(em); sorted_gap=np.abs(srt[0::2]-srt[1::2]).mean()
q4['color bin pairing']=dict(random_pair_gap_sigma=float(rand_gap), sorted_pair_gap_sigma=float(sorted_gap))
q4['tag decisions per s at 1 mW, RSFQ']=1e-3/1e-15
OUT['4K_quantum']=q4

# ---- Syldrun control layer ----
def syldrun(ctrl_W=2.0, mode='lookahead', steps=20000, noise=0.0, timeout=20):
    """Power gating and thermal scheduling across 16 module groups.
    Reactive baseline: groups idle at 10 percent power and gate after a timeout; pump follows temperature.
    Lookahead: gates groups ahead of idle periods and pre-cools before bursts."""
    r=np.random.default_rng(3); n2=np.random.default_rng(9)
    G=16; t_=np.arange(steps)
    base=0.5+0.4*np.sin(t_/500)
    load=np.clip(base[:,None]+r.normal(0,0.2,(steps,G)),0,1)
    active=load>0.3
    work=0.0; energy=0.0; T=50.0; idle_t=np.zeros(G); maxT=0
    for t in range(steps):
        a=active[t]; l=np.where(a,load[t],0)
        idle_t=np.where(a,0,idle_t+1)
        if mode=='lookahead':
            nxt=active[t:t+20].mean(0)
            if noise: nxt=np.clip(nxt+n2.normal(0,noise,G),0,1)
            on=a|(nxt>0.5)
            fut=base[t:t+100].mean()
            pump=1.0 if (fut>0.7 or T>75) else 0.3
        else:
            on=a|(idle_t<timeout)
            pump=1.0 if T>75 else 0.3
        lim=1.0 if T<85 else 0.7
        done=l*lim
        Pw=Q/G*np.sum(np.where(on,0.1+0.9*done,0.01))
        T+=0.01*(Pw/Q*100-(T-25)*(0.5+0.5*pump)); maxT=max(maxT,T)
        work+=done.sum(); energy+=Pw+pump*5+(ctrl_W if mode=='lookahead' else 0)
    return dict(work=work/steps/G, energy_per_work=energy/work, max_T=maxT)
sy={'reactive timeout 20':syldrun(mode='reactive'), 'reactive timeout 2':syldrun(mode='reactive',timeout=2)}
for cw in (0.5,2,5,10): sy[f'lookahead {cw} W']=syldrun(cw)
sy['lookahead 2 W, 30 percent forecast error']=syldrun(2,noise=0.3)
OUT['Syldrun_control']=sy

# ---- other partners ----
oth={}
# super cable: fully wired
oth['super cable']=dict(delivered_W=P['wired']*Q, vs_filed_fix_W=(P['wired']-P['wired_fix'])*Q)
# recapture
hot,cold=70+273.15,40+273.15; zt=1.0
eta_te=(1-cold/hot)*(math.sqrt(1+zt)-1)/(math.sqrt(1+zt)+cold/hot)
emit_heat=Q*lc['ACDC'][i]*lc['driver'][i]*(1-lc['emitter'][i])
oth['recapture']=dict(te_eff=eta_te, te_W=emit_heat*0.5*eta_te, light_W=missed*0.5*lc['pv'][i]*lc['conv'][i])
# HoldGate: fire only on change
oth['HoldGate']={f'change rate {c}':e_opt(1.3)*(0.5+0.5*c) for c in (0.2,0.5,0.8)}
# tamper potting on modules
oth['tamper potting']={f'{t*1e6:g} um at {k} W/mK':Q/A/(6*0.3*H/1e-3)*t/k for t in (20e-6,100e-6) for k in (0.2,1.0,3.0)}
# flood empty seal: gravity circulation head
oth['flood empty seal gravity']=dict(head_Pa=FL['FC40']['rho']*9.81*1.2e-3*10*0.1)
# four-mode: storage-only vs compute-only fill
# memory-only fill: HBM3E about 24 GB per stack at roughly 15 W (assumed class value)
oth['four mode']={f'compute share {s}':dict(TFLOPS=compute(P['wired']*Q*s,500,1)['TFLOPS'], memory_GB=P['wired']*Q*s*GB_PER_W+P['wired']*Q*(1-s)*24/15) for s in (0.25,0.5,1.0)}
# crystal hyperlink: bridged stack of crystal units
oth['crystal hyperlink']={f'{d} mm bridge':compute(P['wired']*Q, LK['hybrid_bond_fJ']+0.5*e_cu(d), 1.0, extra_W=0.68)['TFLOPS'] for d in (2,5,20)}
# battery: ride-through
oth['battery ride-through Wh for 1 min']=Q/60
# engine and fuel: waste heat cannot drive them usefully
oth['waste heat Carnot 60C to 25C']=1-298.15/333.15
# console and display loads
oth['loads']=dict(display_W_m2=Q/LD['slab_m2'], console_W_m2=Q/A)
# H-tree superlink: equal-length feed vs ladder manifold maldistribution
# ladder manifold: branch flows fall off along the header when header resistance is a share of branch resistance
def ladder(share, n=16):
    R=np.zeros(n); R[-1]=1.0
    for j in range(n-2,-1,-1): R[j]=1/(1+1/(R[j+1]+share/n))
    fl=[]; p=1.0
    for j in range(n):
        fl.append(p); p-=p*share/n/ (R[j+1]+share/n) if j<n-1 else 0
    fl=np.array(fl); return float(fl.min()/fl.mean())
oth['H-tree superlink']={f'ladder header share {s}':dict(weakest_branch_vs_mean=ladder(s), h_tree=1.0) for s in (0.1,0.5,1.0)}
# Color-coded optical core: wavelength count
oth['color-coded optical core']={f'{n} colors':dict(Gbps_per_guide=n*50) for n in (8,32,256)}
# security hooks: overhead of a fallback plane
oth['security hooks']={f'fallback plane share {s}':compute(P['wired']*Q*(1-s),500,1)['TFLOPS'] for s in (0.01,0.05,0.1)}
# engine / fuel: supplying the 424 W from an engine-generator
oth['engine and fuel supply']=dict(fuel_W_at_35pct=Q/0.35, note='same supply need as the baseline at equal wall power')
OUT['others']=oth
json.dump(OUT, open(os.path.join(HERE,'raw','partners.json'),'w'), indent=1, default=float)
for k,v in OUT.items(): print(k, json.dumps(v, default=float)[:900])
