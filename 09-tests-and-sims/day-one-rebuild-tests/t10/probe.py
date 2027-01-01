import json, math, os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
IN=json.load(open(H+'/inputs.json')); K=IN['constants']
hb,c,h,kB,qe,me,hc=K['hbar'],K['c'],K['h'],K['kB'],K['e'],K['me_eV'],K['hbarc_eVm']
T8=json.load(open(os.path.dirname(H)+'/t08a-review/raw/partners.json'))
rng=np.random.default_rng(43)
LAM=1064e-9
def save(name,d):
    json.dump(d,open(H+'/raw/'+name+'.json','w'),indent=1,default=float)

# ---------- shared physics ----------
def pc_of(E):  # electron kinetic energy eV -> momentum eV
    return math.sqrt(E*(E+2*me))
def wavelength(E): return 2*math.pi*hc/pc_of(E)
def scale(E,theta=math.pi):
    q=2*pc_of(E)*math.sin(theta/2); return hc/q
def energy_for(L,theta=math.pi):
    p=hc/(2*L*math.sin(theta/2)); return math.sqrt(p*p+me*me)-me

def shot(P,lam=LAM,eta=0.95,sq_db=0.0):
    # Michelson shot-noise displacement ASD, m/rtHz, P = power on the mirror
    return math.sqrt(hb*c*lam/(8*math.pi*eta*P))*10**(-sq_db/20)
def rpress(P,m,f,lam=LAM,sq_db=0.0):
    # radiation pressure back-action; phase squeezing raises it
    w=2*math.pi*f
    return math.sqrt(8*math.pi*hb*P/(lam*c))/(m*w*w)*10**(sq_db/20)
def sql(m,f): return math.sqrt(2*hb/(m*(2*math.pi*f)**2))
def coating(T=300,w=1e-3,f=1e3,loss=4e-4,d=1.0):
    # anchored aLIGO coating Brownian ~1e-20 m/rtHz at 100 Hz, 6 cm beam, 4e-4 loss
    return 1e-20*math.sqrt(T/300*loss/4e-4*d*100/f)*(0.06/w)
def suspension(T=300,m=0.1,f=1e3,f0=1.0,Q=1e6):
    w=2*math.pi*f; w0=2*math.pi*f0
    return math.sqrt(4*kB*T*w0*w0/(m*Q*w**5))
def disp(P=100,m=0.1,f=1e3,T=300,w=1e-3,loss=4e-4,sq=0.0,eta=0.95,pole=1e9,f0=1.0,Q=1e6,trap=False):
    s=shot(P,eta=eta,sq_db=sq)*math.sqrt(1+(f/pole)**2)
    r=rpress(P,m,f,sq_db=sq)
    th=coating(T,w,f,loss)
    su=0.0 if trap else suspension(T,m,f,f0,Q)
    tot=math.sqrt(s*s+r*r+th*th+su*su)
    return dict(total=tot,shot=s,rp=r,coat=th,susp=su)
def best_power(cap=2000,**kw):
    Ps=np.logspace(-4,math.log10(cap),120)
    v=[disp(P=P,**kw)['total'] for P in Ps]
    i=int(np.argmin(v)); return float(Ps[i]),float(v[i])
def cavity(L,loss_ppm=1.6,T_in=None):
    a=loss_ppm*1e-6
    Ti=T_in if T_in else a*2
    F=2*math.pi/(Ti+2*a)
    pole=c/(4*F*L)
    build=4*Ti/(Ti+2*a)**2
    return F,pole,build

# ---------- validation ----------
V={}
V['300keV_wavelength_pm']=wavelength(3e5)*1e12
V['sql_40kg_100Hz']=sql(40,100)
# LIGO-like: 239 kW arm, 40 kg, 1064 nm, 100 Hz, signal recycling changes pole; check order
lg=disp(P=239e3,m=40,f=150,w=0.06,eta=0.9,pole=400)
V['ligo_like_150Hz']=lg
V['ligo_published_order']=1e-23*4000
# QUEST-like 2e-19: infer power
P_q=hb*c*LAM/(8*math.pi*0.95*(2e-19)**2)
V['QUEST_implied_power_W']=P_q
V['t08a_shot_1mW_1Hz']=T8['probe_stack']['shot_noise_shift_m']['0.001 W 1 Hz']
V['my_shot_1mW_1550']=shot(1e-3,lam=1.55e-6,eta=1.0)
V['energy_for_1am_GeV']=energy_for(1e-18)/1e9
V['energy_for_1.6am_GeV']=energy_for(1.6e-18)/1e9
# energy conservation check on cavity
F,pole,b=cavity(0.1); V['cavity_0.1m']=dict(F=F,pole=pole,build=b)
assert 1.9<V['300keV_wavelength_pm']<2.0
assert abs(V['my_shot_1mW_1550']/V['t08a_shot_1mW_1Hz']-1)<0.01
assert abs(shot(10,eta=1)*rpress(10,1,100)*1*(2*math.pi*100)**2/hb-1)<1e-9
save('validation',V)

R={}
# ---------- V1 offset tracer ----------
def tracer(E,R0,theta_deg,n=20000,ang_noise=0.002):
    # electrons scatter off a charge distribution of rms radius R0 (Gaussian form factor)
    th=np.radians(theta_deg)
    p=pc_of(E)
    q=2*p*np.sin(th/2)
    x=q*R0/hc
    F2=np.exp(-(x**2)/3)
    # Mott-like angular weight
    wgt=1/np.sin(th/2)**4
    return F2, wgt
v1={}
for E in (3e5,1e9,7.8e9,2e10,1e11):
    row={}
    for a in (10,30,60,90,150,180):
        row[str(a)]=scale(E,math.radians(a))
    v1['%g eV'%E]=row
# reconstruction of a radius from measured angular distribution with Poisson counts
def fit_radius(E,R0,counts=1e5,angles=(20,40,60,90,120,150)):
    th=np.radians(np.array(angles,float)); p=pc_of(E)
    q=2*p*np.sin(th/2)
    def model(r):
        w=(1/np.sin(th/2)**4)*np.exp(-((q*r/hc)**2)/3); return w/w.sum()
    obs=rng.multinomial(int(counts),model(R0))
    grid=np.linspace(0,3*R0,301)
    ll=[np.sum(obs*np.log(model(g)+1e-300)) for g in grid]
    return float(grid[int(np.argmax(ll))])
fits={}
for E in (3e5,1e8,7.8e9,2e10,1e11):
    est=[fit_radius(E,1e-17) for _ in range(40)]
    fits['%g'%E]=dict(mean=float(np.mean(est)),sd=float(np.std(est)))
v1['fit_10am_radius']=fits
# back-tracing to source: vertex error from detector pitch and lever arm
def vertex(pitch=25e-6,lever=0.05,span=0.1):
    return pitch*math.sqrt(2)*lever/span
v1['vertex_error_m']=vertex()
# third hit: probability a third particle meets the collision region
def third(n_per_m3=1e22,sig=1e-29,l=0.1):  # beam density x cross section x overlap length
    return n_per_m3*sig*l
v1['third_hit_prob']={str(n):third(n) for n in (1e18,1e20,1e22)}
v1['third_hit_energy_gain']='total center-of-mass energy sets the scale; a third particle adds only its own energy'
# accelerator length at 100 MV/m and 100 GV/m
E1=energy_for(1e-18)
v1['accelerator_length_m']={'100 MV/m linac':E1/1e8,'40 GV/m plasma':E1/4e10}
save('v1_tracer',v1)

# ---------- V2 echo chamber ----------
v2={}
for L in (1e-3,0.01,0.1,1.0):
    for loss in (1.6,10,100):
        F,pole,b=cavity(L,loss)
        v2['L%g_loss%g'%(L,loss)]=dict(F=F,pole_Hz=pole,buildup=b,bounces=F/math.pi)
# light knot loops from checked LightGate data
lk={}
for k,d in T8['LightGate'].items():
    if '0.1 ns' in k:
        tau=d['hold_s']; pole=1/(4*math.pi*tau)
        lk[k]=dict(hold_s=tau,pole_Hz=pole)
v2['knot_loops']=lk
# prism color split: same total power split among n colors
v2['colors']={str(n):shot(100/n)/math.sqrt(n) for n in (1,2,4,8)}
# enclosing stack: fixed total mass and power split N ways
enc={}
for N in (1,6,26):
    one=disp(P=100/N,m=0.1/N,f=1e4,w=1e-3/math.sqrt(N))['total']
    enc[str(N)]=dict(one=one,combined=one/math.sqrt(N))
v2['enclosing_fixed_total']=enc
# cross correlation of N instruments at fixed total power
xc={}
for N in (2,4,8,26):
    s=shot(200/N)
    pairs=N*(N-1)/2
    # time to SNR 1 for a stochastic signal S
    S=1e-21
    t=(s/S)**4/pairs/1e7
    xc[str(N)]=t
v2['crosscorr_time_s_fixed_power']=xc
# after-image / pencil averaging with a drift floor
def avg(n,floor): return math.sqrt(1/n+floor**2)
v2['averaging']={str(n):avg(n,1e-3) for n in (10,1e3,1e6,1e8)}
save('v2_echo',v2)

# ---------- V3 HyperID fluid computer ----------
v3={}
dn=4e-4
for dT in (1e-3,1e-6,1e-9):
    v3['fluid_path_shift_1mm_%gK'%dT]=dn*dT*1e-3
v3['dT_for_1pm_over_1mm']=1e-12/(dn*1e-3)
v3['dT_for_1am_over_1mm']=1e-18/(dn*1e-3)
# electron range in matter: in-medium electrons
v3['in_medium_scale']={str(E):scale(E) for E in (1,10,100,1e3,1e4)}
# compute: reconstruction cost. Assume 1e6 flops per event
for nm,tf in (('HyperID wired',1591),('crystal',1654),('2.5D package',1606),('HyperID light powered',263)):
    v3['events_per_s_'+nm]=tf*1e12/1e6
# hybrid channels: inverse variance fusion
def fuse(snrs,corr=0.0):
    s=np.array(snrs,float)
    # correlated noise: effective variance of weighted mean
    C=np.full((len(s),len(s)),corr); np.fill_diagonal(C,1)
    w=np.linalg.solve(C,s); return float(math.sqrt(s@w))
ch={'mat':1.0,'eye':0.8,'ear':0.3,'tongue':0.05,'nose':0.05,'touch':0.1,'cells':0.05}
v3['fusion']={}
for corr in (0,0.3,0.7):
    v3['fusion'][str(corr)]=dict(mat=1.0,all=fuse(list(ch.values()),corr),eye_ear=fuse([1,0.8,0.3],corr))
# equal budget: split the same detector budget
v3['fusion_equal_budget']=fuse([1/math.sqrt(7)]*7)
# single cell / photosynthesis: biological response time
v3['bio']=dict(rod_response_s=0.1,cell_size_m=1e-6,quantum_yield_primary=0.95,silicon_QE=0.95)
# break-even: channel SNR needed to add 10%
v3['channel_snr_for_10pct']=math.sqrt(1.1**2-1)
save('v3_hyperid',v3)

# ---------- V4 pull-up and retrace ----------
v4={}
F,pole,b=cavity(0.01)
v4['bounces']=F/math.pi
v4['path_change_for_1am']=2*F/math.pi*1e-18
# lever: magnification G multiplies signal and input noise equally
def lever(G,sig=1e-15,inp=1e-15,readout=1e-12):
    return (G*sig)/math.sqrt((G*inp)**2+readout**2)
v4['lever_snr']={str(G):lever(G) for G in (1,10,100,1e3,1e4,1e6)}
# weak value: amplification with postselection
def weak(A,p): return A*math.sqrt(p)
v4['weak_value_net']={str(A):weak(A,1/A**2) for A in (10,100)}
# retrace and plot: 2D tomography of two points, blur set by probe
def tomo(sep,blur,views=60,n=48,noise=0.02):
    x=np.arange(n)-n/2; X,Y=np.meshgrid(x,x)
    img=np.exp(-((X-sep/2)**2+Y**2)/(2*blur**2))+np.exp(-((X+sep/2)**2+Y**2)/(2*blur**2))
    ang=np.linspace(0,np.pi,views,endpoint=False)
    rec=np.zeros_like(img)
    for a in ang:
        ca,sa=math.cos(a),math.sin(a)
        u=X*ca+Y*sa
        idx=np.clip((u+n).astype(int),0,2*n)
        proj=np.bincount(idx.ravel(),img.ravel(),2*n+1)
        proj=proj+rng.normal(0,noise*proj.max(),proj.shape)
        fr=np.fft.rfft(proj); ramp=np.arange(len(fr)); fr=fr*ramp
        fp=np.fft.irfft(fr,len(proj))
        rec+=fp[idx]
    mid=rec[n//2,n//2]; pk=rec[n//2].max()
    return float(1-mid/pk)
v4['tomo_dip']={ '%g/%g'%(s,b_):tomo(s,b_) for s,b_ in ((8,1),(4,1),(2,1),(1,1),(0.5,1))}
v4['crowther_views_10nm_0.1nm']=math.pi*100
save('v4_pullup',v4)

# ---------- V5 cone bridge ----------
v5={}
v5['tip_floor_m']={'tapered fiber NSOM':12e-9,'plasmon TERS':0.5e-9,'single atom STM/AFM':1e-10}
# brightness conservation in demagnifying layers
def demag(stages,M=0.1,src=1e-5,I0=1e-6):
    spot=src*M**stages; I=I0*(M**2)**stages
    return spot,I
v5['demag']={str(s):demag(s) for s in (1,2,3,4)}
# LightGate catch and refire of light that misses an aperture
def refire(stages,p,keep,tries=1):
    base=p**stages
    # per stage: missed light recaptured and refired
    per=p
    rem=1-p
    for _ in range(tries):
        rem*=keep; per+=rem*p; rem*=(1-p)
    return base,per**stages
lgk={k:d['kept_per_event'] for k,d in T8['LightGate'].items()}
v5['lightgate']={}
for k,kp in lgk.items():
    v5['lightgate'][k]=refire(3,0.75,kp)
v5['lightgate_passive_mirror']=refire(3,0.75,0.999)
# fan-out
v5['fanout']={str(N):dict(field=N,per_beam_share=1/N,same_spot_gain_fixed_total=1.0,same_spot_gain_N_times_dose=math.sqrt(N)) for N in (7,91,1024)}
# fired electron from the cone tip
v5['fired_from_tip']={str(E):scale(E) for E in (1e3,3e4,3e5)}
save('v5_cone',v5)

# ---------- V6 tags and braille ----------
v6={}
# localization precision of a tag
def loc(psf,N,bg=0.0,pix=0.0): return math.sqrt(psf**2/N+pix**2/(12*N)+8*math.pi*psf**4*bg/(max(pix,psf)**2*N**2))
v6['optical_tag_loc_m']={str(N):loc(250e-9,N) for N in (1e3,1e4,1e6)}
v6['electron_tag_loc_m']={str(N):loc(20e-12,N) for N in (1e2,1e4,1e6)}
v6['photons_for_1am_optical']=(250e-9/1e-18)**2
v6['electrons_for_1am_20pm']=(20e-12/1e-18)**2
# tag size: smallest tag is an atom
v6['smallest_tag_m']=1e-10
# braille stack: N layers of height d each
v6['layers_to_reach_1pm_from_1am']=1e6
# if each layer is a noisy reading, stacking is averaging
def stack(N,sig,noise,drift=0.0):
    return N*sig/math.sqrt(N*noise**2+(N*drift)**2)
v6['stack_snr']={str(N):stack(N,1e-18,1e-15) for N in (1e2,1e4,1e6)}
v6['stack_snr_drift']={str(N):stack(N,1e-18,1e-15,1e-18) for N in (1e2,1e4,1e6)}
# echo/radar at pico level: range resolution c/(2B)
v6['radar_range_res_m']={str(B):c/(2*B) for B in (1e9,1e12,1e15)}
v6['bandwidth_for_1pm_Hz']=c/2e-12
save('v6_tags',v6)

# ---------- V7 entanglement, insert, waves ----------
v7={}
for N in (2,10,100,1e6):
    v7['heisenberg_gain_%d'%N]=math.sqrt(N)
# realistic lossy entanglement
def ent_gain(N,eta):
    # GHZ-like survives with eta^N; phase sensitivity gain sqrt(N)
    return math.sqrt(N)*eta**(N/2)
v7['lossy_ghz']={str(N):ent_gain(N,0.99) for N in (2,10,100,1000)}
v7['squeeze_gain']={str(d):10**(d/20) for d in (3.2,6,10,15)}
# EPR: measuring position of one and momentum of the other does not beat uncertainty for the pair's own state beyond correlations
v7['epr_note']='correlations between entangled partners can be tighter than the uncertainty limit for the differences, but the sum of the two is still bounded'
# insert detector: track detector grain
v7['insert_grain_m']={'nuclear emulsion':1e-6,'CR-39 track':1e-6,'silicon pixel':25e-6,'atom-scale damage':1e-9}
# waves focusing
v7['focus_spot_m']={nm:l/2 for nm,l in (('radio 1 GHz',0.3),('microwave 10 GHz',0.03),('visible',5e-7),('X-ray 10 keV',1.24e-10))}
# strange metal: resistivity linear in T; no length resolution mechanism
v7['strange_metal']='no published mechanism maps attometer structure'
# low disturbance: measurement backaction tradeoff
v7['qnd']='quantum non-demolition reads one variable repeatedly; the conjugate variable is still disturbed'
save('v7_entangle',v7)

# ---------- V8 ceramic chip ----------
v8={}
def vib(m_amu=28,f=1e13,T=300):
    m=m_amu*1.6605e-27; w=2*math.pi*f
    x=hb*w/(kB*T)
    return math.sqrt(hb/(2*m*w)/math.tanh(x/2))
v8['atom_vibration_m']={str(T):vib(T=T) for T in (4,77,300,1000)}
v8['zero_point_m']=math.sqrt(hb/(2*28*1.6605e-27*2*math.pi*1e13))
# projector light pattern resolution
v8['projector_spot_m']=0.61*450e-9/0.5
# old TV cathode ray: electron beam
v8['crt_beam_m']=2e-4
# stacked shifted images: subpixel super-resolution cannot exceed the optical cutoff
def superres(nshift,cutoff=0.1,pix=8):
    n=256; x=np.arange(n)
    obj=(np.sin(2*np.pi*x/12)>0).astype(float)+(np.sin(2*np.pi*x/4)>0)
    fr=np.fft.rfftfreq(n)
    O=np.fft.rfft(obj); O[fr>cutoff]=0
    blurred=np.fft.irfft(O,n)
    acc=np.zeros(n); cnt=np.zeros(n)
    for s in range(nshift):
        idx=np.arange(s%pix,n,pix)
        acc[idx]+=blurred[idx]+rng.normal(0,0.01,len(idx)); cnt[idx]+=1
    ok=cnt>0
    rec=np.interp(x,x[ok],acc[ok]/cnt[ok])
    return float(np.sqrt(np.mean((rec-obj)**2)))
v8['shifted_stack_err']={str(s):superres(s) for s in (1,2,4,8)}
v8['shifted_stack_err_cutoff_0.3']={str(s):superres(s,cutoff=0.3,pix=4) for s in (1,2,4)}
# heat and cold reshaping: thermal expansion of a 50 nm SiN window
v8['window_expansion_per_K_m']=3e-6*50e-9
# invisible ink coating: photochromic or fluorescent layer, molecule sized
v8['coating_molecule_m']=1e-9
save('v8_ceramic',v8)

# ---------- as filed ----------
vf={}
vf['piezo_noise_m']=1e-11
vf['interferometer_shift']=disp(P=1e-3,m=0.01,f=100,w=1e-3)['total']
vf['afm_resolution_m']=1e-10
save('v_filed',vf)
print(json.dumps(V,default=float))
