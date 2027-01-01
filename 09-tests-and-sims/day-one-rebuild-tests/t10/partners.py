import json, math, os
import numpy as np
from phys import *
from sched import seq, PHI, G
TM=json.load(open(H+'/raw/timing.json'))
P={}
r=np.random.default_rng(5)
def gap(p):
    s=np.sort(np.asarray(p)%1); return float(np.min(np.diff(np.r_[s,s[0]+1])))*len(s)
# 001 HoldGate: store then release at clog points. Queue simulation
def queue(hold,load=0.8,n=20000):
    arr=np.cumsum(r.exponential(1/load,n)); t=0; lost=0; wait=0
    for a in arr:
        if a<t:
            if not hold: lost+=1; continue
            wait+=t-a
        t=max(t,a)+1
    return lost/n, wait/n
P['001']=dict(no_hold=queue(False),hold=queue(True))
# 002 cone intake: etendue of a cone concentrator
P['002']={str(a):1/math.sin(math.radians(a))**2 for a in (10,30,60)}
# 006/046 control layer: cavity lock with learning
def lockrun(g,seed,n=3000,drift=0.05,noise=0.05):
    q=np.random.default_rng(seed); x=0.0; u=0.0; inl=0
    for i in range(n):
        x+=q.normal(0,drift)
        e=x-u+q.normal(0,noise)
        u+=g*e
        inl+=abs(x-u)<0.1
    return inl/n
def learn():
    g=0.05; hist=[]; best=(0,g)
    for p in range(12):
        cand=min(1.0,g*1.4) if p%2==0 else g
        s=lockrun(cand,p)
        if s>=best[0]-0.01: best=(s,cand); g=cand
        hist.append(s)
    return g,hist
gl,hist=learn()
P['006']=dict(slow=lockrun(0.05,99),learned=lockrun(gl,99),learned_gain=gl,tuned_pid=max(lockrun(g,99) for g in np.linspace(0.1,1,10)))
P['046']=dict(learning_curve=hist)
# 008 color-coded core: colors share power; color channels as parallel probes
P['008']=dict(shot_1color=shot(100),shot_8colors_same_total=shot(100/8)/math.sqrt(8),shot_8colors_8x=shot(800))
# 011 crystal unit compute
P['011']=dict(tflops=1654,vs_package=1654/1606)
# 014 015 HyperID
P['014']=dict(wired=1591/1606,light=263/1606,dT_for_1pm=1e-12/(4e-4*1e-3))
P['015']=dict(vortex_rise_K=31,still_rise_K=56,path_shift_per_mm_at_31K=4e-4*31*1e-3)
# 016 GEM: gel as vibration damping layer
def damp(f,f0=20,zeta=0.1):
    x=f/f0; return math.sqrt((1+(2*zeta*x)**2)/((1-x*x)**2+(2*zeta*x)**2))
P['016']={str(z):damp(1000,20,z) for z in (0.05,0.2,0.5)}
# 017 crystal hyperlink stack
P['017']=dict(units=8,tflops=8*1654)
# 018 LightGate
P['018']={k:v['kept_per_event'] for k,v in T8['LightGate'].items()}
# 019 air gap: split reference readout
P['019']=dict(tap_1pct_dB=-10*math.log10(0.99),ref_snr=0.1)
# 020 chaos cooling: temperature stability
P['020']=dict(fc40_before=22.0,fc40_after=20.8,drift_ratio=20.8/22.0)
# 013 liquid cooling
P['013']=dict(dT_needed_1pm_1mm_fluid=2.5e-6)
# 023 BA seed: thermal gradient
P['023']=dict(k_BAs=1300,k_Cu=400,gradient_ratio=400/1300)
# 026 AI vision: 3+ eyes triangulation
def tri(n,s=1e-6): return s/math.sqrt(n)
P['026']={str(n):tri(n) for n in (2,3,6,12)}
# change-only recording
P['026']['change_only_saving_at_10pct_activity']=0.9
# 035 4K
P['035']=dict(coat_300=coating(300),coat_4=coating(4))
# 036 038 trapped ion sensing: force sensitivity
def ion_force(m=40*1.66e-27,w=2*math.pi*1e6,t=1.0,T2=1e-3):
    # force noise of a single ion: zero-point momentum per coherence time, averaged over t
    return math.sqrt(m*hb*w/2)/T2/math.sqrt(t/T2)
P['036']=dict(force_N=ion_force())
P['038']=dict(force_N=ion_force(w=2*math.pi*1e5))
# 037 photonic quantum: squeezing
P['037']=dict(gain_10dB=10**0.5,gain_3dB=10**0.16)
# 039 040 041 console fans golden spacing
def beats(sp):
    f=np.array(sp); d=np.abs(f[:,None]-f[None]); d=d[np.triu_indices(len(f),1)]
    return float(d.min())
P['039']=dict(equal=beats([1500]*6),golden=beats([1500*(1+0.05*((i*G)%1)) for i in range(6)]),even=beats([1500*(1+0.05*i/6) for i in range(6)]))
P['040']=dict(branch_single_gap_ps=TM['split']['branch_ident']['golden'][2],pair_sum_gap_ps=TM['split']['branch_ident']['golden'][0])
P['041']=dict(fan_beat_golden=P['039']['golden'],fan_beat_even=P['039']['even'])
# 042 levitation
P['042']=dict(susp_1kHz=suspension(f=1e3),susp_10Hz=suspension(f=10))
# 044 split path
P['044']=TM['split']['dual_path']
# 045 prism face spacer: stray light
P['045']=dict(stray_1e3_phase_noise_m=LAM/(4*math.pi)*1e-3)
# 047 048 runtime
P['047']={str(s):1606e6*s for s in (1.0,1.1,1.5)}
P['048']=dict(events_per_s_at_1p2x=1606*1.2e6)
# 052 four way sensing
P['052']=dict(fusion_4_equal=2.0)
# 055 security verifier
P['055']=dict(golden_predictable=TM['predictable']['golden'],keyed=TM['predictable']['keyed golden'])
# 057 keyed admission
P['057']=dict(chaos_predictable=TM['predictable']['chaos'],golden=TM['predictable']['golden'])
# 076 dataplex cancellation
P['076']=TM['split']['cancel']['golden']
P['079']=dict(golden=TM['split']['cancel']['golden']['mean_dB'],best=TM['split']['cancel_best_ratio'])
P['080']=dict(dual=TM['split']['dual_path'])
P['084']=dict(golden=TM['split']['cancel']['golden']['mean_dB'],equal=TM['split']['cancel']['equal']['mean_dB'])
P['089']=TM['split']['rows']
P['092']=dict(rows_golden=TM['split']['rows']['golden'])
P['093']=dict(rows_golden=TM['split']['rows']['golden'])
P['094']=dict(rows_golden=TM['split']['rows']['golden'])
P['096']=dict(tsunami_wavelength_m=math.sqrt(9.81*4000)*1200,half_wave_m=math.sqrt(9.81*4000)*600)
P['088']={str(f):damp(f,1.0,0.05) for f in (10,100,1000)}
P['095']=dict(transmissibility=damp(100,2,0.1))
# 131 anatomy
P['131']=dict(fusion_independent=1.32)
v3=json.load(open(H+'/raw/v3_hyperid.json')); P['131']=v3['fusion']['0']
# 142 catalog: fading capsule timing
P['142']=dict(capsule_timing_gap=gap(seq('golden',16)))
# 145 old TV
P['145']=dict(crt_spot_m=2e-4,electron_microscope_m=2e-11)
# 029 banks
def bank(kind,n=16,N=20000):
    a=np.arange(N)*16
    if kind=='mod': b=a%n
    elif kind=='golden': b=((a*0x9E3779B1)&0xffffffff)>>28
    else: b=a%17
    cnt=np.bincount(b); return int(cnt.max())
P['029']={k:bank(k) for k in ('mod','golden','prime')}
# 114 furnace shape
def iq(e):
    # prolate spheroid isoperimetric quotient
    a=e; b=1
    ecc=math.sqrt(1-1/e**2)
    S=2*math.pi*b*b*(1+a/(b*ecc)*math.asin(ecc)); V=4/3*math.pi*a*b*b
    return 36*math.pi*V*V/S**3
P['114']=dict(golden=iq(PHI),sphere=1.0)

# power: engine, battery, fuel
P['103']=dict(isolation_needed_for_1am=1e-18/1e-5)
P['104']=dict(vib_at_100Hz_engine=1e-6, needed_isolation=1e-18/1e-6)
P['111']=dict(ripple_reduction='capacitor smoothing of supply ripple')
def ripple(C,I=1,f=1e5): return I/(C*f)
P['111']=dict(ripple_1mF=ripple(1e-3),ripple_1F=ripple(1))
P['LEVER-REUSE']=dict(recycle_input_saving=1-1/1.5)
P['128']=dict(trap_timing_gap=gap(seq('golden',32)))
# Bell pair: local outcome statistics independent of the remote setting
bits=r.integers(0,2,100000); remote=r.integers(0,2,100000)
P['N4']=dict(p1_remote0=float(bits[remote==0].mean()),p1_remote1=float(bits[remote==1].mean()))
P['122']=dict(expansion_50nm_per_K=5e-6*50e-9)
P['123']=dict(frame_expansion_0p1m_per_mK=5e-6*0.1*1e-3)
P['112']=dict(joint_stiffness_ratio_needed='n/a')
del P['112']
P['021']=dict(carnot_at_310K=1-300/310)
P['027']=dict(carry='carry keeps accumulated totals from drifting')
# carry accumulation
x=np.full(100000,0.3); acc=0; err=0
for v in x[:1000]:
    y=v+err; q=round(y); err=y-q; acc+=q
P['027']=dict(naive=sum(round(v) for v in x[:1000]),carry=acc,true=300)
P['003']=dict(lanes_gap_golden=gap(seq('golden',8)),even=1.0)
json.dump(P,open(H+'/raw/partners.json','w'),indent=1,default=float)
print(len(P))
