"""Crystal alone, HyperID alone, mixed; GEM and interconnect combinations; standalone vessel."""
import json, math, os, sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE,'common'))
from system import *
OUT={}
P=power(1)
OUT['power']={c:{k:(v*Q if k!='share' else v) for k,v in power(i).items} for i,c in enumerate(('worst','normal','best'))}
OUT['power_check_filed_normal']=dict(light=70.39, wired_fix=196.91, full=357.56)

# ---------- conduction ----------
G={}
G['bare gel 0.6 (reference only)']=R_face(0.02,0,0.6)
G['filed 1 mm graphite at 5 percent, 20 mm pitch']=R_face(0.020,1e-3,0.6,700)
G['same 5 percent graphite at 1 mm pitch']=R_face(1e-3,50e-6,0.6,1300)
G['GEM staged 17 um at 1.24 mm']=R_face(0.0012415,17e-6,0.6)
G['GEM 100 um at 1.12 mm, fits 1 mm modules']=R_face(0.00112,100e-6,0.6,700)
G['GEM 100 um at 3.2 mm, fits 3 mm units']=R_face(0.0032,100e-6,0.6,700)
G['baseline 100 um pad 6 W/mK']=(100e-6/6.0,0)
OUT['conduction']={k:dict(R_face=v[0], share=v[1], slab_K=rise(v[0],LD['slab_m2']), core_K=rise(v[0],LD['core_m2']),
    core_max_W=max_heat(v[0],LD['core_m2'])) for k,v in G.items}
OUT['cold_plate_sweep_core_K']={str(r):{k:rise(v[0],LD['core_m2'],rcp=r) for k,v in G.items} for r in (1e-5,2e-5,5e-5)}
OUT['gel_k_sweep_core_K']={str(k):rise(R_face(0.00112,100e-6,k,700)[0],LD['core_m2']) for k in (0.2,0.6,0.8)}

# ---------- circulation ----------
C={}
for f in ('FC40','oil'):
  for ln,a in (('slab',LD['slab_m2']),('core',LD['core_m2'])):
    for d in (2e-4,1e-3,3e-3):
      for b in (10,20,30):
        C[f'{f}|{ln}|{d*1e3:g}mm|{b}K']=best_flow(f,a,d,0.3,budget_K=b)
OUT['circulation']=C

# ---------- crystal stack ----------
def crystal_stack(area, heat, layers=4, gap=100e-6, fname='water', pump_eff=0.3, budget=10.0, seg=0.010):
    """Interlayer slot tunnels fed by the H-tree manifold in segments of length seg."""
    f=FL[fname]; Dh=2*gap; per=heat/layers
    h=7.54*f['k']/Dh
    film=per/area/2/h
    width=area/seg
    best=None
    for u in np.geomspace(0.005,5,300):
        Re=f['rho']*u*Dh/f['mu']; vol=u*gap*width
        dTf=per/(vol*f['rho']*f['cp'])
        dp=96/Re*(seg/Dh)*0.5*f['rho']*u*u
        pw=dp*vol*layers/pump_eff
        tot=film+dTf
        if tot<=budget and (best is None or pw<best['pump_W']):
            best=dict(rise_K=float(tot),film_K=film,fluid_K=float(dTf),pump_W=float(pw),dp_Pa=float(dp),Re=float(Re),flow_L_min=float(vol*layers*6e4))
    return best
OUT['crystal_stack']={f'{fn}|{n}L':crystal_stack(LD['core_m2'],Q,n,fname=fn) for fn in ('water','FC40') for n in (2,4,8)}

def plate_pump(heat=Q, dT=10.0, dp=20e3):
    f=FL['water']; vol=heat/(f['rho']*f['cp']*dT); return dp*vol/0.3
PP=plate_pump
OUT['cold_plate_pump_W']=PP

# ---------- architectures on the same metrics ----------
# Silicon: the B200 has about 1600 mm2 of logic per 1000 W. Active silicon thickness per layer 50 um.
SI_MM2_PER_W=CH['die_mm2']/CH['power_W']
def arch(name, eta, link_fJ, cross, pump_W, rise_K, body_L, si_capacity_mm2):
    c=compute(eta*Q, link_fJ, cross, extra_W=pump_W)
    need=c['compute_W']*SI_MM2_PER_W
    fill=min(1.0, si_capacity_mm2/need) if need>0 else 1
    c['TFLOPS']*=fill; c['TFLOPS_per_wall_W']*=fill
    c['memory_GB']=c['compute_W']*fill*GB_PER_W
    c.update(name=name, delivered_W=eta*Q, pump_W=pump_W, rise_K=rise_K, body_L=body_L, silicon_fill=fill,
             TFLOPS_per_L=c['TFLOPS']/body_L, GB_per_L=c['memory_GB']/body_L)
    return c

A=LD['core_m2']; V=A*H*1000; Amm2=A*1e6
cs=crystal_stack(A,Q,4,budget=10.5)
base_rise=rise(100e-6/6.0, A)+10
gem_rise=rise(G['GEM 100 um at 1.12 mm, fits 1 mm modules'][0], A)+10
mix_rise=rise(G['GEM 100 um at 3.2 mm, fits 3 mm units'][0], A)+10
fl1=best_flow('FC40',A,1e-3,0.3,budget_K=12)
pitch1=1e-3*(0.64/0.3)**(1/3)*1e3; pitch3=3e-3*(0.64/0.3)**(1/3)*1e3
# capacity: baseline one logic layer; crystal 4 layers; modules: 0.3 of volume, 5 percent of module volume is active silicon at 50 um
cap_base=Amm2; cap_cr=4*Amm2
cap_mod=0.3*A*H*0.05/50e-6*1e6
cap_mix=0.3*A*H*0.2/50e-6*1e6
rows=[]
for cross in (0.1,0.5,1.0):
    def add(*a): rows.append(arch(*a) | {'cross':cross})
    add('baseline 2.5D package', P['baseline'], 500, 1.0, PP, base_rise, V, cap_base)
    add('crystal alone', P['wired'], LK['hybrid_bond_fJ'], 1.0, cs['pump_W']+PP, cs['rise_K'], V, cap_cr)
    add('HyperID modules, fully wired, copper links, GEM graphite', P['wired'], 500+e_cu(pitch1), cross, PP, gem_rise, V, cap_mod)
    add('HyperID modules, fully wired, optical data links', P['wired'], 500+e_opt(pitch1), cross, PP, gem_rise, V, cap_mod)
    add('HyperID modules, filed 80 percent wired, optical data links', P['wired_fix'], 500+e_opt(pitch1), cross, PP, gem_rise, V, cap_mod)
    add('HyperID modules, light powered, circulated FC-40', P['light'], 500+e_opt(pitch1), cross, fl1['pump_W']+PP, fl1['rise_K'], V, cap_mod)
    for lab,hop in (('copper',e_cu(pitch3)),('optical',e_opt(pitch3))):
        eff=LK['hybrid_bond_fJ']+cross*hop
        add(f'mixed: small crystal units in gel, {lab} between units', P['wired'], eff, 1.0, PP, mix_rise, V, cap_mix)
OUT['architectures']=rows
# smallest body that holds the needed silicon
need=P['wired']*Q*SI_MM2_PER_W
OUT['min_body_mL']=dict(crystal_4_layers_200um_pitch=need/4*0.8/1000, modules_0p3_share_5pct_active=need*0.05/(0.3*0.05)/1000,
    mixed_0p3_share_20pct_active=need*0.05/(0.3*0.2)/1000)
OUT['pitches_mm']={'1mm':pitch1,'3mm':pitch3}
OUT['silicon_capacity_mm2']=dict(baseline=cap_base, crystal=cap_cr, modules=cap_mod, mixed=cap_mix, needed_at_full=P['wired']*Q*SI_MM2_PER_W)

# ---------- interconnect ----------
I={}
for d in (0.3,1.3,3.9,10,20,50,150):
    cu=e_cu(d); cpo=e_opt(d); the=e_opt(d,400); wl=e_wl(d)
    I[str(d)]=dict(copper=cu, cpo=cpo, assumed_400=the, wireless=wl, best_cpo=min(cu,cpo,wl), best_assumed=min(cu,the,wl))
OUT['links']=I
OUT['crossover_mm']={'cpo':next(x for x in np.arange(1,300,0.5) if e_opt(x)<e_cu(x)),
                     'assumed_400':next(x for x in np.arange(0.1,100,0.1) if e_opt(x,400)<e_cu(x)),
                     'wireless':next(x for x in np.arange(1,300,0.5) if e_wl(x)<e_cu(x))}
# compact negative-exponent payload: bits per value relative to FP16
OUT['compact_payload']={f'{b} bits vs 16':dict(energy_ratio=b/16, copper_fJ_per_value_at_10mm=e_cu(10)*b, fp16=e_cu(10)*16) for b in (6,8,12)}

# ---------- GEM combinations ----------
gem={}
for nm,eta in (('light',P['light']),('wired fix 80 percent',P['wired_fix']),('fully wired super cable',P['wired'])):
    gem[nm]=compute(eta*Q, 500+e_cu(pitch1), 0.5, extra_W=PP)
OUT['gem_with_hyperid']=gem
# GEM silicon hybrid: filed reading is gemstone/diamond/SiC/sapphire; the reading is gel
hy={}
for nm,k in (('silicon',148),('diamond',2000),('SiC',370),('sapphire',35),('gel 0.6',0.6),('gel 2',2.0)):
    hy[nm]=dict(k=k, core_K_100um=Q/A*100e-6/k)
OUT['gem_hybrid']=hy

# ---------- standalone vessel ----------
def vessel(fname, rpm, heat=Q, D=0.10, Hv=0.127, wall_t=1e-3, wall_k=1.4, jacket_h=5000, Np=0.5, nat_h=0.0):
    f=FL[fname]; N=rpm/60; Di=D/3
    Re=f['rho']*N*Di**2/f['mu']; Pr=f['mu']*f['cp']/f['k']
    Nu=0.36*Re**0.67*Pr**0.33
    hi=Nu*f['k']/D
    if nat_h: hi=(hi**3+nat_h**3)**(1/3)
    Aw=math.pi*D*Hv
    U=1/(1/hi+wall_t/wall_k+1/jacket_h)
    Pstir=Np*f['rho']*N**3*Di**5
    return dict(Re=Re, h_in=hi, U=U, rise_K=(heat+Pstir)/(U*Aw), stir_W=Pstir, max_W=(TLIM-TIN)*U*Aw)
def still(fname, heat=Q, D=0.10, Hv=0.127):
    f=FL[fname]; R=D/2; q=heat/(math.pi*R*R*Hv)
    return q*R*R/(4*f['k'])
def natural(fname, beta, heat=Q, D=0.10, Hv=0.127):
    """Still liquid with natural convection, Churchill-Chu vertical wall."""
    f=FL[fname]; Aw=math.pi*D*Hv; nu=f['mu']/f['rho']; al=f['k']/(f['rho']*f['cp']); Pr=nu/al
    dT=20.0
    for _ in range(60):
        Ra=9.81*beta*dT*Hv**3/(nu*al)
        Nu=(0.825+0.387*Ra**(1/6)/(1+(0.492/Pr)**(9/16))**(8/27))**2
        hi=Nu*f['k']/Hv; U=1/(1/hi+1e-3/1.4+1/5000)
        dT=0.5*dT+0.5*heat/(U*Aw)
    return dict(rise_K=dT, h_in=hi, Ra=Ra)
VS={}
for fn in ('FC40','oil'):
    VS[fn+' still conduction K']=still(fn)
    VS[fn+' still natural convection']=natural(fn, 1.2e-3 if fn=='FC40' else 7e-4)
    for rpm in (300,600,1200,2400):
        nh=VS[fn+' still natural convection']['h_in']
        VS[f'{fn} {rpm} rpm silica']=vessel(fn,rpm,nat_h=nh)
        VS[f'{fn} {rpm} rpm thin lined metal wall']=vessel(fn,rpm,wall_t=0.2e-3,wall_k=15,nat_h=nh)
OUT['vessel']=VS
eps0=8.854e-12
OUT['rf_W_per_L_1kVm']={f'{fn} {fr:g}':2*math.pi*fr*eps0*FL[fn]['eps']*FL[fn]['tand']*1e6/1000 for fn in FL for fr in (5.82e6,2.45e9) if not (fn=='water' and fr<1e9)}
# vessel as a computer against an immersion blade of the same power
vv=VS['FC40 1200 rpm silica']
OUT['vessel_compute']={
 'light powered modules':compute(P['light']*Q, 500+e_opt(pitch1), 0.5, extra_W=vv['stir_W']+PP),
 'wired modules':compute(P['wired']*Q, 500+e_cu(pitch1), 0.5, extra_W=vv['stir_W']+PP),
 'immersion blade baseline':compute(P['baseline']*Q, 500, 1.0, extra_W=PP)}
# three-tier mix applied to a spread of hop lengths across the core
hops=np.array([1.3,3,10,20,40,70]); wts=np.array([0.5,0.2,0.15,0.08,0.05,0.02])
def avg(fn): return float(sum(w*fn(h) for h,w in zip(hops,wts)))
OUT['three_tier_mix']={
 'copper only':avg(e_cu),
 'copper plus CPO':avg(lambda h:min(e_cu(h),e_opt(h))),
 'three tier with CPO and 2 pJ wireless':avg(lambda h:min(e_cu(h),e_opt(h),e_wl(h))),
 'three tier with assumed 400 fJ optics':avg(lambda h:min(e_cu(h),e_opt(h,400),e_wl(h)))}
OUT['three_tier_compute']={k:compute(P['wired']*Q,500+v,0.5,extra_W=PP)['TFLOPS'] for k,v in OUT['three_tier_mix'].items}
# gas medium
FL['air']=dict(rho=1.2,mu=1.8e-5,cp=1005,k=0.026); FL['helium']=dict(rho=0.164,mu=1.96e-5,cp=5193,k=0.15)
gas={}
for gname in ('air','helium'):
    gas[gname+' with graphite core K']=rise(R_face(0.00112,100e-6,FL[gname]['k'],700)[0],A)
    gas[gname+' with graphite slab K']=rise(R_face(0.00112,100e-6,FL[gname]['k'],700)[0],LD['slab_m2'])
    gas[gname+' circulated slab lengthwise']=best_flow(gname,LD['slab_m2'],1e-3,0.3,budget_K=30)
    # through-thickness flow: path length is the 10 mm layer
    f=FL[gname]; eps=0.7; d=1e-3; Sa=LD['slab_m2']
    u=Q/(f['rho']*f['cp']*25)/Sa
    dp=(150*f['mu']*(1-eps)**2*u/(eps**3*d**2)+1.75*f['rho']*(1-eps)*u*u/(eps**3*d))*H
    gas[gname+' through-thickness slab']=dict(flow_L_min=u*Sa*6e4, dp_Pa=dp, pump_W=dp*u*Sa/0.3)
OUT['gas']=gas
# light-weight carrier mass
OUT['carrier_mass_fraction']={str(rho):(0.7*rho)/(0.7*rho+0.3*2329) for rho in (1000,100,50,20)}
# medium-itself HyperID on the same 424 W budget, using device-level figures
med=json.load(open(os.path.join(HERE,'raw','media.json')))
mi={}
for r in med['D1_published']+med['D3']:
    mi[r['name']]=dict(TFLOPS_at_delivered=r['ops_per_J']*(P['wired']*Q-PP)/1e12, x_baseline=r['x_baseline_per_watt'])
mi['memristive chip reference']=dict(TFLOPS_at_delivered=28.63*(P['wired']*Q-PP), x_baseline=28.63e12/OPS_PER_J)
OUT['medium_itself_on_budget']=mi
json.dump(OUT, open(os.path.join(HERE,'raw','system.json'),'w'), indent=1, default=float)
for k,v in OUT['conduction'].items: print(k, {a:round(b,4) for a,b in v.items})
print(OUT['crystal_stack'])
for r in rows: print(r['cross'], r['name'], round(r['TFLOPS']), round(r['TFLOPS_per_wall_W'],2), round(r['memory_GB'],1), round(r['rise_K'],1), round(r['pump_W'],3))
print(OUT['crossover_mm']); print(I['1.3'], I['10'], I['50'])
for k,v in VS.items: print(k, v if isinstance(v,float) else {a:round(b,2) for a,b in v.items})
print(OUT['rf_W_per_L_1kVm'])
print({k:(round(v['rise_K'],1),round(v['pump_W'],3),v.get('unmet',False)) for k,v in C.items if 'core' in k})
print(OUT['gel_k_sweep_core_K'])
print(OUT['min_body_mL']); print(OUT['three_tier_mix'], OUT['three_tier_compute'])
print({k:round(v['TFLOPS']) for k,v in OUT['vessel_compute'].items})
print({k:round(v['TFLOPS']) for k,v in gem.items})
