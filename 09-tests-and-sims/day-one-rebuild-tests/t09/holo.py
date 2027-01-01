import math, numpy as np
from common import I, save, bisect
O={}
c=343.0; rho=1.2; mu=1.8e-5; g=9.81; eps0=8.854e-12
def pitch(f): return c/f/2

# validation
O['validate']=dict(pixie_pitch_mm=340/40000/2*1000, pixie_published=4.25,
  arcmin_mm_at_1m=math.radians(1/60)*1000, filed_arcmin=0.2909,
  airr_5050_max=0.5*0.5)

def voxels(N,v,hz,f,accel=None):
    p=pitch(f)
    # path per frame; reversal costs if acceleration limited
    path=v/hz
    if accel:
        # time to reverse direction once per stroke of length L
        L=0.05; tr=2*v/accel
        path*= L/(L+v*tr)
    return N*path/p

def gorkov_force(P,f,r,rhop=30,cp=900):
    k=2*math.pi*f/c; V=4/3*math.pi*r**3
    f1=1-(rho*c*c)/(rhop*cp*cp); f2=2*(rhop-rho)/(2*rhop+rho)
    phi=f1/3+f2/2
    return 4*math.pi*r**3*k*(P**2/(4*rho*c*c))*phi*1.0

# acoustic
ac={}
for f in (40e3,80e3,120e3):
    r=min(I['capsule_d_mm']/2000, 0.4*pitch(f)/2)
    m=4/3*math.pi*r**3*I['capsule_rho']
    F=gorkov_force(2000,f,r)
    a=F/m
    ac[int(f)]=dict(pitch_mm=pitch(f)*1000, bead_mm=2*r*1000, force_over_weight=F/(m*g), accel=a,
        vox_per_zone_30=voxels(25,I['scan_mps'],30,f), vox_accel=voxels(25,I['scan_mps'],30,f,a),
        absorption_dB_m={40e3:1.32,80e3:2.61,120e3:4.04}[f])
O['acoustic']=ac

# brightness of a lit capsule
def lum(lm, area_proj, d, albedo=0.8):
    E=lm/area_proj  # lux
    return albedo*E/math.pi, E

def scene_brightness(N,vox,lm,side=0.25,d=1.5e-3,eff=1.0,albedo=0.8,tracked=False):
    duty=N/max(vox,N)
    if tracked:
        # light steered onto each capsule; 30 percent of source light lands on capsules
        spot=max(d,1e-3)
        Acap=N*math.pi*(spot/2)**2
        E=0.3*lm/Acap
        L=albedo*E/math.pi
    else:
        L,_=lum(lm,side*side,d,albedo)
    return L*duty*eff

# afterglow: energy conserving redistribution
def afterglow(tau,hz=30,move=0.0,p=4.3e-3):
    T=1/hz; t=np.linspace(0,T,2000,endpoint=False)
    if tau<=0: return dict(ripple=1.0,smear_vox=0.0)
    x=np.exp(-t/tau)/(1-math.exp(-T/tau))
    x/=x.mean()
    return dict(ripple=float((x.max()-x.min())/x.max()), smear_vox=move*tau/p, energy=float(x.mean()))
O['afterglow']={str(t):afterglow(t,30,I['scan_mps']) for t in (1e-4,1e-3,5e-3,2e-2)}

# AIRR
def airr_blur(elem,dist=0.2,lam=550e-9):
    return 2.44*lam/elem*dist
O['airr']=dict(blur_mm={str(e):airr_blur(e)*1000 for e in (5e-5,2e-4,4e-4,1e-3)},
  eff_plain=0.167, eff_p=I['airr_eff'])

# laser filler
def laser(duty, voxels_target=1000, hz=30):
    rate=min(voxels_target*hz*duty, I['plasma_max_s'])
    P=rate*I['plasma_uJ']*1e-6
    return dict(rate=rate,P=P,per_frame=rate/hz,x_class1=P/I['class1_W_1045'],
      pulse_x=I['plasma_uJ']*1e-6/I['class1_J_1045'],
      wall_W=P/0.02)  # femtosecond laser wall-plug about 2 percent
O['laser']={str(d):laser(d) for d in (0.5,0.1,0.01)}

# magnetic
chi=-4.5e-4; mu0=4e-7*math.pi
O['diamag']=dict(BdB_needed=2200*g*mu0/abs(chi), lift_ratio_at_25=abs(chi)*25/mu0/(2200*g))

# electrostatic
def particle(d,rhop,sig=None):
    sig=sig or I['charge_C_m2']; r=d/2
    m=4/3*math.pi*r**3*rhop; q=sig*4*math.pi*r*r
    return r,m,q
def E_hold(d,rhop,wind=0.0,sig=None):
    r,m,q=particle(d,rhop,sig)
    F=m*g+6*math.pi*mu*r*wind
    return F/q
def drift_speed(d,rhop,E,sig=None):
    r,m,q=particle(d,rhop,sig)
    # balance electric force and drag (Schiller-Naumann)
    F=q*E
    def drag(v):
        Re=rho*v*d/mu; return 6*math.pi*mu*r*v*(1+0.15*Re**0.687)
    return bisect(lambda v: drag(v)-F,1e-6,500)
es={}
for d in (5e-5,2e-4,5e-4,1.5e-3):
    for rh in (30,1000):
        E=E_hold(d,rh,0.2)
        es[f'{d*1e6:.0f}um_{rh}']=dict(E_hold=E, V_across_25cm=E*0.25, speed_at_1e5=drift_speed(d,rh,1e5),
            speed_at_1e6=drift_speed(d,rh,1e6), q=particle(d,rh)[2])
O['electro']=es

# Earnshaw: a static quadrupole cannot confine in all directions; Paul trap or feedback needed
def paul(d,rhop,V,r0,f):
    r,m,q=particle(d,rhop); w=2*math.pi*f
    qm=4*q*V/(m*r0**2*w**2)
    drag=6*math.pi*mu*r/m
    return dict(q_param=qm, stable=qm<0.908, damping_per_cycle=drag/f, depth_eV=q*V*qm/8/1.6e-19)
O['paul']={f'{f}Hz':paul(2e-4,30,2000,0.01,f) for f in (50,200,1000,10000)}

# independent control: electrodes needed per independently held particle
# Each particle needs 3 field components controlled. Solve a small inverse problem.
def electrode_capacity(n_el, n_p, seed=1):
    rng=np.random.default_rng(seed)
    # electrodes on a sphere
    k=np.arange(n_el)+0.5; ph=np.arccos(1-2*k/n_el); th=np.pi*(1+5**0.5)*k
    Epos=0.15*np.stack([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)],1)
    P=rng.uniform(-0.05,0.05,(n_p,3))
    A=np.zeros((3*n_p,n_el))
    for i,p in enumerate(P):
        dv=p-Epos; rr=np.linalg.norm(dv,axis=1)
        A[3*i:3*i+3]=(dv/rr[:,None]**3).T
    target=rng.normal(size=3*n_p)
    s=np.linalg.svd(A,compute_uv=False)
    rank=int((s>s[0]*1e-3).sum())
    return dict(rank=rank, needed=3*n_p, ok=rank>=3*n_p)
O['electrode_rank']={f'{e}el_{p}p':electrode_capacity(e,p) for e in (4,8,16,64,256) for p in (1,2,4,8,16)}

# touch safety of field
def touch(V,R_series,n=1,C=20e-12):
    i=V/R_series
    return dict(uA=i*1e6, stored_mJ=0.5*C*V*V*1e3/n, safe=i*1e6<=I['touch_uA'])
O['touch']={f'{V}V_{R:.0e}_{n}':touch(V,R,n) for V in (1e3,5e3,2e4) for R in (1e7,1e8,1e9) for n in (1,16)}

# ambient ions
def ions(n_cm3,wind,area=0.0625):
    flux=n_cm3*1e6*wind*area*1.6e-19
    return flux
q200=particle(2e-4,30)[2]
O['ambient']=dict(fair_weather_A=I['air_current_Am2']*0.0625, ion_flux_A_indoor=ions(1000,0.1), ion_flux_A_windy=ions(1000,3),
   charge_of_1000_particles=1000*q200, seconds_to_charge_1000_windy=1000*q200/ions(1000,3),
   field_ratio=100/E_hold(2e-4,30,0.2))

# dust shell: charged dust deflected by outer field
def dust_deflect(d=10e-6,E=5e4,L=0.05,v=0.2):
    r,m,q=particle(d,2000,1e-6)
    vd=q*E/(6*math.pi*mu*r)
    return dict(v_drift=vd, shift_mm=vd*L/v*1000)
O['dust']=dust_deflect()

# haptics
def haptic(P_rms=1000,area=math.pi*(0.00425)**2):
    Iac=P_rms**2/(rho*c); return 2*Iac/c*area*1000
P16=math.sqrt(16/haptic(1.0,math.pi*0.01**2))
O['haptic']=dict(mN_at_150dB=haptic(2e-5*10**(150/20)), published=I['haptic_mN'], fingertip_threshold_mN=1.0,
  P_for_16mN_20mm=P16, dB_for_16mN=20*math.log10(P16/2e-5))
def drag(d,v):
    Re=rho*v*d/mu; return 6*math.pi*mu*d/2*v*(1+0.15*Re**0.687)
O['drag']={str(f):dict(drag_over_force=drag(ac[f]['bead_mm']/1000,3.75)/gorkov_force(2000,f,ac[f]['bead_mm']/2000),
   vmax=bisect(lambda v:drag(ac[f]['bead_mm']/1000,v)-gorkov_force(2000,f,ac[f]['bead_mm']/2000),1e-3,100)) for f in ac}

# registration
O['registration']=dict(limit_1m=math.radians(1/60)*1000, limit_05m=math.radians(1/60)*500,
  open_loop_mm=2.556, closed_loop_mm=0.036, blur_04mm=airr_blur(4e-4)*1000,
  skew_mm=I['scan_mps']*25e-6*1000)

# versions
def system(name,zones,f,hz=30,caps=None,airr=True,lm=300,laser_duty=0.0,static=False,hapt=True,sectors=1,bg=False,v=None):
    caps=caps or I['caps_per_zone']; v=v or I['scan_mps']
    N=zones*caps
    vx=voxels(N,v,hz,f)
    L=laser(laser_duty,hz=hz) if laser_duty else dict(per_frame=0,wall_W=0,x_class1=0)
    eff=I['airr_eff'] if airr else 1.0
    d=ac[int(f)]['bead_mm']/1000
    B=scene_brightness(caps,vx/zones,lm,0.25,d,eff)
    Bt=scene_brightness(caps,vx/zones,lm,0.25,d,eff,tracked=True)
    emit=zones*I['emitters_per_zone']
    W=emit*I['emitter_W']+zones*lm/10+L['wall_W']+(25 if hapt else 0)+40+(2 if static else 0)
    view=min(360,I['airr_view_deg']*sectors) if airr else 360
    return dict(name=name,caps=N,voxels=vx+L['per_frame'],nits=B,nits_tracked=Bt,per_view=(vx+L['per_frame'])/sectors,W=W,view=view,emitters=emit,
      vs_voxon=(vx+L['per_frame'])/I['Voxon_VX2']['vox'], laser=L, bg_px=(1920*1080 if bg else 0))

V={}
V['v1_projected']=dict(name='projected holoscreen',voxels=1920*1080,nits=1000*I['airr_eff'],W=60,view=90,
   note='flat aerial image from a panel through a retroreflector; no true depth')
V['v2_single']=system('single trap shell',1,40e3,laser_duty=0.1,hapt=False)
for z in (3,4,5,6,7):
    V[f'v3_cluster{z}']=system(f'{z} zone cluster',z,40e3,laser_duty=0.1,hapt=False,sectors=min(z,4))
for f in (40e3,80e3,120e3):
    V[f'v5_filed_{int(f/1e3)}']=system(f'filed sealed {int(f/1e3)} kHz',5,f,laser_duty=0.1,bg=True)
V['v5_led']=system('filed LED mode',5,80e3,bg=True)

# static version
RANK_CAP=electrode_capacity(256,16)['rank']//3
O['rank_cap']=RANK_CAP
def static_sys(n_units=4,el_per_unit=16,d=2e-4,rhop=30,E=1e5,hz=30,side=0.25,lm=600,cells=1):
    nel=n_units*el_per_unit
    # independently steered particles limited by the rank of the field matrix in each cell
    indep=max(1,min(nel//3,RANK_CAP*cells))
    sp=drift_speed(d,rhop,E)
    p=max(d,1e-3)
    vx=indep*sp/hz/p
    # cloud reading: many particles held as a sheet, not individually steered
    cloud=int((side/0.002)**2)
    B=scene_brightness(indep,vx,lm,side,d)
    Bt=scene_brightness(indep,vx,lm,side,d,tracked=True)
    Lc,_=lum(lm,side*side,d)
    Vneed=E*side/round(cells**(1/3)) if cells>1 else E*side
    return dict(electrodes=nel,indep=indep,speed=sp,voxels=vx,nits=B,nits_tracked=Bt,cloud_nits=Lc,V=Vneed,cloud=cloud,
      W=lm/10+40+25+2+0.05*nel, touch=touch(Vneed,Vneed/(I['touch_uA']*1e-6)))
V['v4_static4']=static_sys(4)
V['v4_static8']=static_sys(8,32)
V['v4_static_cells']=static_sys(8,64,cells=16)

# combined: static assist adds force to acoustic traps
def combined(f=80e3,zones=5,E=1e5):
    base=system('combined',zones,f,laser_duty=0.1,static=True,bg=True)
    d=ac[int(f)]['bead_mm']/1000
    r,m,q=particle(d,30)
    Fa=gorkov_force(2000,f,r); Fe=q*E
    gain=1+Fe/Fa
    v=min(O['drag'][str(int(f))]['vmax']*math.sqrt(gain),I['scan_mps']*math.sqrt(gain))
    vx=voxels(base['caps'],v,30,f)+base['laser']['per_frame']
    base.update(force_gain=gain,speed=v,voxels=vx,vs_voxon=vx/8e6,nits=scene_brightness(25,vx/zones,300,0.25,d,I['airr_eff']),nits_tracked=scene_brightness(25,vx/zones,300,0.25,d,I['airr_eff'],tracked=True),per_view=vx)
    return base
V['v6_combined']=combined()
O['versions']=V

# sweeps
sw={}
for caps in (10,25,100,276):
    for hz in (10,30,60):
        for f in (40e3,80e3,120e3):
            sw[f'{caps}_{hz}_{int(f/1e3)}']=voxels(5*caps,I['scan_mps'],hz,f)
O['sweep']=sw
O['dense']=dict(voxels=voxels(5*276,I['scan_mps'],30,120e3), emitters=5*276*512/25, W=5*276*512/25*I['emitter_W'])
# break-even capsules to match Voxon and a 1080p-like count
def need(target,f=120e3,hz=30,v=3.75): return target/(v/hz/pitch(f))
O['breakeven']=dict(caps_voxon=need(8e6), caps_100k=need(1e5), emitters_voxon=need(8e6)*512/25,
   W_voxon=need(8e6)*512/25*I['emitter_W'], caps_per_emitter_needed=8e6/(5*512)/(3.75/30/pitch(120e3)))
# FlexiVol
fx=I['FlexiVol']; O['flexivol']=dict(binary_vox_per_vol=fx['px']*fx['patterns_s']/fx['hz'], color_est=fx['px']*fx['patterns_s']/fx['hz']/24)
lg=I['LookingGlass16']; O['lookingglass']=dict(px_per_view=lg['px']/lg['views'])
# spin sweep option
O['spin_sweep']=dict(voxels=I['Voxon_VX2']['vox'], note='a spinning swept screen is the Voxon approach; needs enclosure or elastic strips')
# search best
best=None; cands=[]
for z in (3,4,5,6,7):
  for f in (40e3,80e3,120e3):
    for st in (False,True):
      for ld in (0,0.01,0.1):
        s=system('c',z,f,laser_duty=ld,static=st,bg=True)
        if st:
            d=ac[int(f)]['bead_mm']/1000; r,m,q=particle(d,30)
            gn=1+q*1e5/gorkov_force(2000,f,r); v=min(O['drag'][str(int(f))]['vmax']*math.sqrt(gn),3.75*math.sqrt(gn))
            s['voxels']=voxels(s['caps'],v,30,f)+s['laser']['per_frame']
        s.update(z=z,f=f,st=st,ld=ld); cands.append(s)
cands.sort(key=lambda s:-s['voxels']/s['W'])
O['search_top']=[{k:s[k] for k in ('z','f','st','ld','voxels','W')} for s in cands[:5]]
O['search_max']=max(({k:s[k] for k in ('z','f','st','ld','voxels','W')} for s in cands),key=lambda s:s['voxels'])
# room contrast
def contrast(L,lux=300,refl=0.2):
    bgL=lux*refl/math.pi; return (L+bgL)/bgL
def lm_needed(N,vox,d,target=300,eff=0.419,tracked=True):
    b=scene_brightness(N,vox,1.0,0.25,d,eff,tracked=tracked); return target/b
O['lm_for_300']={}
for f in (40e3,80e3,120e3):
    vx=voxels(25,3.75,30,f); d=ac[int(f)]['bead_mm']/1000
    O['lm_for_300'][int(f/1e3)]=dict(tracked=lm_needed(25,vx,d),flood_klm=round(lm_needed(25,vx,d,tracked=False)/1000,1))
O['contrast']={k:contrast(v['nits']) for k,v in V.items()}
save('holo',O)
