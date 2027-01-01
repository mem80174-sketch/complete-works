"""Shared GEM body system: one gel body carrying compute, storage and structure.
Metrics: temperature rise at the staged load, usable compute per wall watt, stored energy
and power per kg, impact force, and the cost of each partner."""
import json, math, os, sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from gelcell import cell
G=json.load(open(os.path.join(HERE,'inputs.json')))['gem']
OUT={}
Q=G['load_W']; A=G['area_m2']; FLUX=Q/A; RC=G['coolant_R']['value']
def R_layer(p,ts,kg,kp,H=0.01,phi=0.0,kmod=None):
    r=cell(p,ts,H,kg,kp,5.0,nx=40,ny=60,phi=phi,kmod=kmod)
    return r['Tmax']/((1-r['graphite_share'])*H/2)
def rise(R, flux=FLUX, rc=RC):
    # both faces cooled: each face sees half the footprint flux
    return (R+rc)*flux/2
OUT['validation']=dict(bare=R_layer(0.02,0,0.6,1500), closed=0.005/(2*0.6))
BASE_R=3.3e-5
staged=R_layer(1.24e-3,17e-6,0.6,1850)
best1=R_layer(1.12e-3,100e-6,0.6,700)
OUT['thermal']=dict(flux=FLUX, staged_R=staged, staged_K=rise(staged), best1_K=rise(best1), base_K=rise(BASE_R),
  staged_gel_only_K=staged*FLUX/2, filed_bare_K=rise(R_layer(0.02,0,0.6,1500)))
# at a denser load (datacenter-like 10 W/cm2)
OUT['thermal_dense']={k:rise(v,1e5,rc=2e-5) for k,v in (('staged',staged),('best1',best1),('base',BASE_R))}

# ---- new materials ----
def maxwell(km,kf,phi): return km*(2*km+kf+2*phi*(kf-km))/(2*km+kf-phi*(kf-km))
mats={}
for nm,k in (('slag-basalt ceramic',1.5),('alumina',30),('SiC',120),('aluminum nitride',170),('boron arsenide',1300),('diamond',2000)):
    kf=maxwell(0.6,k,0.3)
    mats[nm]=dict(filler30_k=kf, with_sheets_K=rise(R_layer(1.24e-3,17e-6,kf,1850)), sheet_replace_K=rise(R_layer(1.12e-3,100e-6,0.6,k)))
OUT['materials']=mats
# GEM plus new mat replacing silicon: continuous skeleton vs dispersed
OUT['silicon_replace']={f'{nm} skeleton {s}':s*k+(1-s)*0.6 for nm,k in (('SiC',120),('AlN',170),('diamond',2000)) for s in (0.1,0.3,0.5)}
OUT['silicon_replace_dispersed']={nm:maxwell(0.6,k,0.6) for nm,k in (('SiC',120),('diamond',2000))}

# ---- tamper potting ----
tp={}
for t in (50e-6,100e-6,500e-6):
    for k in (0.2,0.5,1.0,3.0):
        # module heat flux 1 W/cm2 through potting shell
        tp[f'{t*1e6:g}um k{k}']=1e4*t/k
OUT['tamper_shell_K_at_1Wcm2']=tp
OUT['tamper_window_K']=1e4*BASE_R
OUT['tamper_standby_days_CR2032']=0.22*3.0/ (5e-6) /24

# ---- flood empty seal ----
def fill_time(V, d, L, mu, dP):
    q=math.pi*(d/2)**4*dP/(8*mu*L); return V/q
fs={}
for mu in (0.01,0.1,0.465,2.0):
    for d in (0.005,0.01,0.02):
        fs[f'mu{mu} d{d*1000:g}mm']=fill_time(A*0.01,d,0.5,mu,50e3)
OUT['flood_fill_s']=fs
# yield stress gel needs a minimum pressure to flow
OUT['yield_min_dP_Pa']={f'{tau} Pa d{d*1000:g}':4*tau*0.5/d for tau in (1,10,100) for d in (0.005,0.01)}
# softening energy for thermal reversible gel
mass_gel=A*0.01*1000
OUT['soften_energy_kJ']={f'{dT} K':mass_gel*4000*dT/1000 for dT in (10,20,40)}
# shared manifold: N enclosures filled in parallel from one header
OUT['parallel_fill']={str(n):fill_time(A*0.01*n,0.02,1.0,0.465,50e3) for n in (1,4,16)}
# hex packing of containers
OUT['packing']=dict(hex=math.pi/(2*math.sqrt(3)), square_circles=math.pi/4)

# ---- power body ----
C=G['cells']
def size_store(P_avg, P_pk, hours, t_pulse, batt, fast=None, pack=1.3, eta=0.97, conv=0.5):
    b=C[batt]; E=P_avg*hours
    if fast is None:
        mb=max(E/b['Whkg'], P_pk/b.get('Wkg_max',b['Wkg']))
        return dict(kg=mb*pack, batt=mb, fast=0, conv=0)
    f=C[fast]
    mb=max(E/b['Whkg'], P_avg/b.get('Wkg_max',b['Wkg']))
    dP=P_pk-P_avg
    mf=max(dP*t_pulse/3600/f['Whkg'], dP/f['Wkg'])
    mc=conv*dP/1000
    return dict(kg=mb*pack+mf*1.2+mc, batt=mb, fast=mf, conv=mc)
pb={}
for ratio in (2,5,10):
    for tp_ in (0.1,1,10):
        for hrs in (0.25,1,4):
            key=f'x{ratio} {tp_}s {hrs}h'
            opts={'energy LFP':size_store(Q,Q*ratio,hrs,tp_,'LFP_energy'),
                  'power LFP':size_store(Q,Q*ratio,hrs,tp_,'LFP_power'),
                  'hybrid SC':size_store(Q,Q*ratio,hrs,tp_,'LFP_energy','SC'),
                  'hybrid LIC':size_store(Q,Q*ratio,hrs,tp_,'LFP_energy','LIC')}
            pb[key]={k:v['kg'] for k,v in opts.items()}
OUT['power_body_kg']=pb
OUT['power_body_conv_sweep']={f'conv{c} x{r} {h}h':dict(hybrid=size_store(Q,Q*r,h,1,'LFP_energy','LIC',conv=c)['kg'], best_single=min(size_store(Q,Q*r,h,1,'LFP_energy')['kg'],size_store(Q,Q*r,h,1,'LFP_power')['kg'])) for c in (0.0,0.1,0.5) for r in (3,5,10) for h in (0.5,1,2)}
# gel carrier mass penalty
OUT['gel_carrier']={str(s):dict(mass_factor=1/s, Whkg=C['LFP_energy']['Whkg']*s) for s in (0.5,0.7,0.85,0.95)}
# heat inside a gel power body: cell losses
def body_rise(P, eff_loss, H, kg, sheets=True):
    q=P*eff_loss/(A*H)
    if sheets:
        r=R_layer(5e-3,100e-6,kg,700,H=H); return r*q*H/2
    return q*(H/2)**2/(2*kg)
OUT['power_body_heat_K']={f'{P}W loss{l} H{H*1000:g} sheets{s}':body_rise(P,l,H,0.6,s) for P in (Q,Q*5) for l in (0.03,0.08) for H in (0.01,0.03) for s in (False,True)}

# ---- fuel mixes and super-battery ----
def mission(P, hours, kind, fc_Wkg=100, fc_eff=0.55, lhv=44e6/3600, tank=0.1):
    E=P*hours
    if kind=='LFP': return E/(C['LFP_energy']['Whkg']/1.3)
    if kind=='SOFC':
        fuel=E/fc_eff/lhv; return P/fc_Wkg + fuel*(1+tank)
    if kind=='diesel':
        fuel=E/0.35/(42.6e6/3600); return P/200 + fuel*(1+tank)
    if kind=='SOFC+hybrid':
        fuel=E/fc_eff/lhv; buf=size_store(P,P*3,0.1,1,'LFP_energy','LIC')['kg']; return P/fc_Wkg+fuel*(1+tank)+buf
fm={}
for wkg in (20,50,100,300):
    for h in (1,4,24,168):
        fm[f'fc{wkg}W/kg {h}h']={k:mission(Q,h,k,fc_Wkg=wkg) for k in ('LFP','SOFC','diesel','SOFC+hybrid')}
OUT['fuel_mix_kg']=fm
# crossover hours where SOFC beats LFP
xo={}
for wkg in (20,50,100,300):
    for h in np.linspace(0.1,500,5000):
        if mission(Q,h,'SOFC',fc_Wkg=wkg)<mission(Q,h,'LFP'): xo[wkg]=float(h); break
OUT['sofc_crossover_h']=xo
# super battery: aluminum-sulfur and aluminum-air, assumed ranges
sb={}
for als in (100,200,400):
    for ala in (400,800,1300):
        # 24 h mission, 10% reserve in Al-air
        E=Q*24
        m=Q/100 + 0.9*E/0.55/(44e6/3600)*1.1 + (Q*2)/als*0.25 + 0.1*E/ala
        sb[f'AlS{als} AlAir{ala}']=m
OUT['super_battery_24h_kg']=sb
# gel compatibility with hot stages
OUT['hot_stage_insulation_mm']={f'{Th}C k{k}':(Th-60)*k/50*1000 for Th in (110,700) for k in (0.02,0.04)}

# ---- gelled fuel ----
gf={}
for g in (0.01,0.03,0.05,0.08):
    gf[g]=dict(energy_density_loss=g)
OUT['gelled_fuel']=gf
# sensor module held in gelled fuel: Beris criterion
def tau_needed(R, drho): return (2/3)*0.143*R*drho*9.81
OUT['sensor_in_fuel_tau_Pa']={f'{R*1e3:g}mm':tau_needed(R,1500) for R in (0.5e-3,1e-3,5e-3)}
# pumping a yield-stress gel fuel through a line
def bingham_dp(tau, mu, d, L, u):
    return 4*tau*L/d*1.33 + 32*mu*L*u/d**2
OUT['gel_fuel_pump_kPa']={f'tau{t} d{d*1000:g}':bingham_dp(t,0.05,d,2.0,1.0)/1000 for t in (0,10,50,200) for d in (0.005,0.01,0.02)}
# leak: yield stress holds fuel in a crack
OUT['leak_hold_mm']={f'tau{t} head{h}m wall{w}mm':4*t*w/(800*9.81*h) for t in (10,50,200) for h in (0.1,0.5) for w in (2,10)}

# ---- manufacturing feedstock ----
mf={}
for nm,rho in (('silicone ink',1100),('ceramic slurry',2000),('metal paste',4000),('solder',8000)):
    for R in (0.1e-3,0.5e-3,2e-3):
        mf[f'{nm} {R*1e3:g}mm']=tau_needed(R,abs(rho-1000))
OUT['manufacturing_tau_Pa']=mf
# nozzle drag through yield stress bath
OUT['nozzle_force_mN']={str(t):t*math.pi*1e-3*0.02*1e3 for t in (1,10,100)}
# hardening a printed part in place: thermal set time
OUT['set_time_s']={f'{h*1000:g}mm':h*h/1.4e-7 for h in (1e-3,5e-3,10e-3)}

# ---- ceramic-hex panel ----
# GEM fill replacing part of the foam core
panel_base=29.71
ch={}
for frac in (0.05,0.1,0.25,0.5):
    for rho in (300,1000):
        add=0.04*frac*(rho-150)
        m=panel_base+add
        ch[f'{frac} rho{rho}']=dict(kg_m2=m, density=m/0.046, floats=m/0.046<1025)
OUT['ceramic_hex']=ch
OUT['ceramic_hex_max_fill_float']=(1025*0.046-panel_base)/(0.04*(1000-150))
# as enclosure wall: heat leaking through panel
OUT['enclosure_wall_W_m2']={str(dT):dT/0.423 for dT in (10,20,40)}
# compute carried in panel fill
OUT['panel_compute_W_m2']={str(f):f*0.04/0.01*FLUX for f in (0.05,0.1,0.25)}
# stiffness: sandwich bending stiffness D ~ E_f t_f d^2/2
def D_sand(d, Ef=70e9, tf=2e-3): return Ef*tf*d**2/2
OUT['panel_D_Nm']=D_sand(0.04)

# ---- body armor ----
def impact(m=5.0, v=4.4, stroke=0.02, shape='flat', k_soft=None):
    """Blunt impact. Return peak force for a given stopping stroke."""
    E=0.5*m*v*v
    if shape=='flat': return E/stroke
    if shape=='linear': return 2*E/stroke
    if shape=='graded': return 1.5*E/stroke
arm={}
for v in (2,4.4,8):
    E=0.5*5*v*v
    arm[f'{v} m/s']=dict(E_J=E, flat_N=impact(v=v), linear_N=impact(v=v,shape='linear'), graded_N=impact(v=v,shape='graded'))
OUT['armor_impact']=arm
# time available to stiffen
tim={}
for nm,v in (('fall',4.4),('thrown object',20),('fast fragment',300),('rifle',800)):
    for dist in (0.1,0.5,2.0):
        tim[f'{nm} {dist}m']=dist/v*1000
OUT['armor_warning_ms']=tim
# MR layer force capacity
OUT['mr_force_N']={f'{t}kPa {a}cm2':t*1e3*a*1e-4 for t in (20,50,80) for a in (25,100)}
# spread: hardened zone spreads load over larger area
OUT['spread_pressure_kPa']={f'{r}cm':impact()/ (math.pi*(r/100)**2)/1000 for r in (2,5,10)}
# trigger energy for MR coil
def mr_energy(vol, B=0.5, mu_r=5): return B**2/(2*4e-7*math.pi*mu_r)*vol
OUT['mr_trigger_J']={f'{a}cm2 x 5mm':mr_energy(a*1e-4*0.005) for a in (25,100,400)}
# mass of gel layer
OUT['armor_layer_kg_m2']={f'{t}mm rho{r}':t/1000*r for t in (2,5,10) for r in (1000,3000)}
# two-layer dynamic sim: hardened spreader + compliant backing
def sim_stack(k1,k2,m=5.0,v=4.4,m1=0.3,c=200.0,dt=2e-6,T=0.03):
    x0=x1=0.0; v0=v; v1=0.0; peak=0
    for _ in range(int(T/dt)):
        f1=max(0,k1*(x0-x1)+c*(v0-v1)); f2=max(0,k2*x1+c*v1)
        v0-=f1/m*dt; v1+=(f1-f2)/m1*dt; x0+=v0*dt; x1+=v1*dt; peak=max(peak,f2)
    return peak, x1
def stack_equal(ratio, stroke=0.02):
    # choose stiffness so total stopping stroke is equal; ratio = k1/k2
    lo,hi=1e3,1e8
    for _ in range(30):
        k2=math.sqrt(lo*hi); pk,s=sim2(k2*ratio,k2)
        if s>stroke: lo=k2
        else: hi=k2
    return pk
def sim2(k1,k2,m=5.0,v=4.4,m1=0.3,c=50.0,dt=4e-6,T=0.04):
    x0=x1=0.0; v0=v; v1=0.0; peak=0; smax=0
    for _ in range(int(T/dt)):
        f1=max(0,k1*(x0-x1)+c*(v0-v1)); f2=max(0,k2*x1+c*v1)
        v0-=f1/m*dt; v1+=(f1-f2)/m1*dt; x0+=v0*dt; x1+=v1*dt; peak=max(peak,f2); smax=max(smax,x0)
    return peak,smax
OUT['armor_stack_equal_stroke']={f'k1/k2={r}':stack_equal(r) for r in (0.1,0.3,1,3,10)}
# MR yield layer as a constant-force element plus backing
def mr_stack(Fy, k2=2e5, m=5.0, v=4.4, dt=4e-6, T=0.04):
    x=0.0; vel=v; peak=0
    for _ in range(int(T/dt)):
        f=Fy+k2*x if vel>0 else k2*x
        vel-=f/m*dt; x+=vel*dt; peak=max(peak,f)
        if vel<=0: break
    return peak,x
def mr_equal(F, stroke=0.02):
    lo,hi=1e2,1e8
    for _ in range(40):
        k=math.sqrt(lo*hi); pk,s=mr_stack(F,k)
        if s>stroke: lo=k
        else: hi=k
    return pk
OUT['mr_stack_equal_stroke']={f'Fy {F} N':mr_equal(F) for F in (0,200,500,800,1500,2000,2400)}

# ---- reuse ----
def teg(Th,Tc,ZT=1.0):
    s=math.sqrt(1+ZT); return (1-Tc/Th)*(s-1)/(s+Tc/Th)
OUT['reuse']=dict(teg_W=Q*teg(318,298), teg_eff=teg(318,298),
   light_leftover_W=Q*0.30*0.1*0.689,
   gel_recovered_kg=mass_gel*0.95)
# PCM heat body for bursts
OUT['pcm_burst_s']={f'{f} share':f*mass_gel*200e3/Q for f in (0.1,0.3,0.5)}

# ---- HoldGate and tensor engine in GEM ----
link_share=0.2
OUT['holdgate']={f'change {c}':Q*(1-link_share*(1-c)) for c in (0.2,0.5,0.8)}
OUT['tensor_lowbit']={f'{b} bit':Q*(0.5+0.5*(b/16)**1.5) for b in (4,8,16)}
# executed residual carry: 8-bit products accumulated, leftover carried
def carry_test(n=4096, bits=8, seed=0):
    r=np.random.default_rng(seed); x=r.normal(0,1,n)
    s=np.max(np.abs(x))/(2**(bits-1)-1)
    q=np.round(x/s)*s
    plain=0.0; carry=0.0; res=0.0
    for xi,qi in zip(x,q):
        plain+=qi; res+=xi-qi; carry+=qi
        while abs(res)>=s:
            st=math.copysign(s,res); carry+=st; res-=st
    return abs(plain-x.sum()), abs(carry+res-x.sum()), abs(carry-x.sum())
OUT['tensor_carry_err']=dict(zip(('plain8','carry_with_residual','carry_released'),carry_test()))
# security fallback planes in GEM
OUT['security_gem']={str(n):dict(extra_W=Q*0.011*n, rise_K=rise(staged,FLUX*(1+0.011*n))) for n in (1,3,6)}
# robot medical scans: torso compute
OUT['robot_torso']=dict(volume_L=A*0.01*1000, mass_kg=mass_gel, battery_kg_per_h=Q/(C['LFP_energy']['Whkg']/1.3))

# ---- combined GEM system ----
def gem_sys(cfg):
    R=staged; P=Q; eta=0.90
    if cfg.get('mats'): R=R_layer(1.24e-3,17e-6,maxwell(0.6,120,0.3),1850)
    if cfg.get('hold'): P*=1-link_share*0.5
    if cfg.get('tensor'): P*=0.5+0.5*(8/16)**1.5+0.02
    if cfg.get('sec'): P*=1.033
    if cfg.get('tamper'): R+=BASE_R
    wall=P/eta
    if cfg.get('reuse'): wall-=P*teg(318,298)
    store=size_store(wall,wall*5,1,1,'LFP_energy','LIC' if cfg.get('hybrid') else None)['kg']
    return dict(module_W=P, wall_W=wall, rise_K=rise(R,P/A), store_kg_1h=store)
steps=[('GEM alone',{}),('+ new mats',{'mats':1}),('+ HoldGate',{'mats':1,'hold':1}),('+ tensor engine',{'mats':1,'hold':1,'tensor':1}),
 ('+ security and tamper',{'mats':1,'hold':1,'tensor':1,'sec':1,'tamper':1}),('+ hybrid store',{'mats':1,'hold':1,'tensor':1,'sec':1,'tamper':1,'hybrid':1}),
 ('+ reuse',{'mats':1,'hold':1,'tensor':1,'sec':1,'tamper':1,'hybrid':1,'reuse':1})]
OUT['combined']={n:gem_sys(c) for n,c in steps}
# baseline board given the same standard low-bit math and clock gating
def base_sys():
    P=Q*(1-link_share*0.5)*(0.5+0.5*(8/16)**1.5)
    return dict(module_W=P, wall_W=P/0.9, rise_K=rise(BASE_R,P/A), store_kg_1h=min(size_store(P/0.9,P/0.9*5,1,1,'LFP_energy')['kg'],size_store(P/0.9,P/0.9*5,1,1,'LFP_power')['kg']))
OUT['baseline_same_math']=base_sys()
OUT['alone']={k:gem_sys({k:1}) for k in ('mats','hold','tensor','sec','tamper','hybrid','reuse')}
json.dump(OUT,open(os.path.join(HERE,'raw','gem.json'),'w'),indent=1,default=float)
print('done')
