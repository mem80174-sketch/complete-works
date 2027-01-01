""" HYPERID VORTEX v4 (supersedes v3: v3 stored the particle-fluid conductivity in W/mK under the name heat_k_ratio, so the keep test missed copper / diamond beads; v4 divides by the 0.6 W/mK water base). v3 note: supersedes v2 numbers for two bugs: v2 AM pulses had twice the pulse area (a 2*pi turn, so AM read 0); v2 relax SR row divided by a zero background (nan = no well-to-well hops)). Otherwise same as v2 - magnetic drive patterns, core geometry, internal solids, force-path map (the words Dec 4, 8:26-:  relax / jumble /
stir the mag forces matched to the frequency pitches;  solid middle or long tunnel and vice versa;  solids inside if helpful;  find the force /
bond path moving things - hidden particle, tiny wormhole or black hole). HYPERID-VORTEX-.json (v1) stays; this adds measured sims.
Four measured models (numpy, seeded), each run per drive pattern (relax: steady / damped; jumble: random; stir: rotating / periodic) and per sync mode
(plain, AM, FM, PM, phase-locked) plus an unsynced control:
 M1 spin response: Bloch rotation (rotating frame, Rabi rate 1/50 of Larmor) averaged over the field inhomogeneity of each core variant -> inversion fraction;
 M2 stochastic resonance: overdamped double well x' = x - x^3 + eps cos(w t) + noise -> SNR at the signal line;
 M3 chaotic mixing: sine-flow map (Liu, Muzzio & Peskin 1994 class) -> coarse-grained variance left after 8 periods (lower = better mixed);
 M4 parametric pumping: Mathieu oscillator, pump near 2 w0 -> growth exponent per cycle.
Frequencies ( set): 5.82 Hz, 5.82 MHz, 7.83 Hz, 528 Hz and 0.5-2x sweeps. M1-M4 are dimensionless; each frequency sets the wall time per cycle and the
field needed for resonance (proton 42.58 MHz/T). Core variants: (a) solid rod (stationary / rotating / counter-rotating; non-magnetic or magnet material),
(b) open tunnel / axial flow-through, (c) swapped: hollow centre in a solid outer, solid centre in a tunnel shell, alternating segments. Rayleigh criterion
(stable if r^2 W rises outward); vortex breakdown swirl number ~0.6 (PUBLIC). Internal solids kept only if a metric beats the no-solids control (Maxwell k_eff;
magnetic stress mu0 M H with magnetite Ms 4.8e5 A/m; baffles in M3). Force-path map: forces per unit volume in a reference vortex, attributed to their carriers;
residual bound from fifth-force limits. PUBLIC: Eot-Wash ISL to 38.6 um (Lee 2020); LHC micro-black-hole searches found none (CMS / ATLAS, multi-TeV limits);
Hawking lifetime t = 5120 pi G^2 M^3 / (hbar c^4); traversable wormholes need negative energy, no evidence; the 2022 Sycamore 'wormhole' (Jafferis et al.,
Nature 612, 51) was a quantum-circuit simulation; dark-photon / axion searches: limits only. Writes HYPERID-VORTEX2-.json (new)."""
import json,math,os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'
rng=np.random.default_rng(4548)
PAT=['relax-steady','relax-damped','jumble','stir']; MOD=['plain','AM','FM','PM','phase-locked','unsynced']
# ---- M1 Bloch
def bloch(pattern,mod,inhom,n_off=101,dt=0.02):
    offs=np.linspace(-3,3,n_off)*inhom*50/1.0   # offset in Rabi units: dB/B * (fL/f1)
    w=np.exp(-0.5*np.linspace(-3,3,n_off)**2); w/=w.sum
    M=np.zeros((n_off,3)); M[:,2]=1.0
    T=math.pi if mod not in ('FM',) else 60.0
    if pattern=='relax-damped': T=3*math.pi
    t=0.0; r=np.random.default_rng(7)
    while t<T:
        if pattern=='relax-steady': b1=0.0; ph=0.0; det=0.0
        elif pattern=='relax-damped': b1=math.exp(-t/(1.5*math.pi))*math.pi/(1.5*math.pi*(1-math.exp(-2))); ph=0.0; det=0.0
        elif pattern=='jumble': b1=1.0; ph=r.uniform(0,2*math.pi); det=0.0
        else: b1=1.0; ph=0.0; det=0.0
        if mod=='AM' and pattern not in ('relax-steady',): b1*=(1-math.cos(2*math.pi*t/T))   # rises and falls, same area
        if mod=='FM' and pattern not in ('relax-steady',): det=-20+40*t/T                      # sweep through resonance
        if mod=='PM' and pattern not in ('relax-steady',): ph+=r.uniform(-0.5,0.5)
        if mod=='unsynced': det=15.0                                                          # carrier 30 % off Larmor
        bx=b1*math.cos(ph); by=b1*math.sin(ph); bz=offs-det
        B=np.stack([np.full(n_off,bx),np.full(n_off,by),bz],1); a=np.linalg.norm(B,axis=1)+1e-15; k=B/a[:,None]; th=a*dt
        M=M*np.cos(th)[:,None]+np.cross(k,M)*np.sin(th)[:,None]+k*(np.sum(k*M,1)*(1-np.cos(th)))[:,None]
        t+=dt
    return round(float(np.sum(w*(1-M[:,2])/2)),3)
VAR={'(a) solid rod, non-magnetic, in external magnet':1e-3,'(a) solid rod of magnet material':5e-2,'(b) open tunnel (solenoid bore)':1e-4,'(c) hollow centre, solid outer':1e-3,'(c) solid centre in tunnel shell':1e-3,'(c) alternating segments':1e-2}
M1={v:{p:{m:bloch(p,m,ih) for m in MOD} for p in PAT} for v,ih in VAR.items}
# ---- M2 stochastic resonance
def sr(D,mode,eps=0.12,fs=1/400,steps=160000,dt=0.025,n=48,seed=1):
    r=np.random.default_rng(seed); x=-np.ones(n); out=np.empty((steps//20,n)); w=2*math.pi*fs
    for i in range(steps):
        t=i*dt; d=D
        if mode=='synced-noise': d=D*(1+0.8*math.sin(w*t))
        if mode=='unsynced-noise': d=D*(1+0.8*math.sin(3.7*w*t))
        x+=(x-x**3+eps*math.cos(w*t))*dt+math.sqrt(2*max(d,0)*dt)*r.standard_normal(n)
        if i%20==0: out[i//20]=np.sign(x)
    F=np.abs(np.fft.rfft(out-out.mean(0),axis=0))**2; P=F.mean(1); fr=np.fft.rfftfreq(out.shape[0],d=20*dt)
    k=int(np.argmin(abs(fr-fs))); bg=np.median(np.r_[P[max(1,k-30):k-2],P[k+3:k+30]])
    return 'no hops (no switching; SNR undefined)' if bg==0 or not np.isfinite(P[k]/bg) else round(float(P[k]/bg),1)
M2={'relax (no noise, D=0.005)':sr(0.005,'plain')}
for D in (0.03,0.06,0.1,0.2): M2['jumble D=%g'%D]=sr(D,'plain')
M2['jumble synced to the pitch (D=0.06, noise rises / falls with the signal)']=sr(0.06,'synced-noise'); M2['jumble unsynced control (D=0.06)']=sr(0.06,'unsynced-noise')
# ---- M3 chaotic mixing (sine flow on a torus)
def mix(pattern,mod,baffle=0.0,vortices=0.0,A=0.4,periods=8,N=20000,seed=2):
    r=np.random.default_rng(seed); x=r.random(N); y=r.random(N); c=(x<0.5).astype(float)
    for k in range(periods):
        a=A*((1+math.sin(2*math.pi*k/periods)) if mod=='AM' else 1.0)
        p1=p2=0.0
        if pattern=='jumble' or mod=='PM': p1,p2=r.uniform(0,1,2)
        if mod=='unsynced': p2=0.37*k
        if pattern.startswith('relax'):
            x=(x+a*np.sin(2*math.pi*y))%1
            if baffle or vortices: y=(y+(baffle+vortices)*a*np.sin(2*math.pi*(x+0.13)))%1
        else:
            x=(x+a*np.sin(2*math.pi*(y+p1)))%1; y=(y+a*np.sin(2*math.pi*(x+p2)))%1
    g=np.zeros((32,32)); n=np.zeros((32,32)); i=(x*32).astype(int)%32; j=(y*32).astype(int)%32
    np.add.at(g,(i,j),c); np.add.at(n,(i,j),1); m=g/np.maximum(n,1)
    return round(float(m.var/0.25),4)
M3={p:{m:mix(p,m) for m in ('plain','AM','PM','phase-locked','unsynced')} for p in ('relax-steady','jumble','stir')}
# ---- M4 parametric
def mathieu(pattern,mod,h=0.2,g=0.01,T=300.0,dt=0.01,seed=3):
    r=np.random.default_rng(seed); x,v=1e-3,0.0; tel=1.0
    for i in range(int(T/dt)):
        t=i*dt
        if pattern.startswith('relax'): p=0.0
        elif pattern=='jumble':
            if r.random<dt*2: tel=-tel
            p=tel
        else:
            W=2.0 if mod!='unsynced' else 2.6
            if mod=='FM': W=2.0*(1+0.05*math.sin(0.05*t))
            p=math.cos(W*t)*((1+math.cos(0.05*t))/2 if mod=='AM' else 1.0)
        a=-2*g*v-(1+h*p)*x; v+=a*dt; x+=v*dt
    return round(math.log(max(abs(x)+abs(v),1e-300)/1e-3)/(T/(2*math.pi)),4)
M4={p:{m:mathieu(p,m) for m in ('plain','AM','FM','phase-locked','unsynced')} for p in ('relax-steady','jumble','stir')}
# ---- frequencies -> wall time, resonance field
FR={'5.82 Hz':5.82,'5.82 MHz':5.82e6,'7.83 Hz':7.83,'528 Hz':528.0}
freq={}
for k,f in FR.items:
    for m in (0.5,1,2):
        ff=f*m; freq['%s x%g'%(k,m)]=dict(f_Hz=ff,proton_resonance_B_T=float('%.3g'%(ff/42.58e6)),below_earth_field=ff/42.58e6<5e-5,
          M1_pi_pulse_s=float('%.3g'%(50/ff/2)),M3_8_periods_s=float('%.3g'%(8/ff)),M4_efold_s=None)
# ---- core variants: Rayleigh, Taylor
def rayleigh(Wi,Wo,ri=0.05,ro=0.1): return 'stable (no Taylor vortices; layers stay separate)' if Wo*ro**2>=abs(Wi)*ri**2 and Wi*Wo>=0 else 'unstable (Taylor vortices / spirals; strong mixing)'
CORE={'(a) solid rod stationary, outer rotating':rayleigh(0,1),'(a) solid rod rotating, outer still':rayleigh(1,0),'(a) counter-rotating rod and outer':rayleigh(1,-1),'(b) open tunnel, solid-body rotation':'stable (solid-body); axial flow-through: vortex breakdown above swirl ~0.6',
      '(c) hollow centre in solid rotating outer':rayleigh(0,1),'(c) solid centre in tunnel shell (= a)':rayleigh(1,0),'(c) alternating segments':'mixed: unstable segments mix, stable segments separate (periodic along the length)'}
MIXV={'stable variant, relax drive':mix('relax-steady','plain',vortices=0.0),'unstable variant (Taylor vortices), relax drive':mix('relax-steady','plain',vortices=0.5)}
# ---- internal solids vs no-solids control
def keff(kf,kp,phi): return (kp+2*kf+2*phi*(kp-kf))/(kp+2*kf-phi*(kp-kf))   # ratio k_eff / k_fluid
mu0=4e-7*math.pi; Hf=1e4
SOL={'none (control)':dict(heat_k_ratio=1.0,magnetic_stress_Pa=float('%.2g'%abs(mu0*(-9e-6)*Hf*Hf)),mixing_relax=mix('relax-steady','plain'),nmr_inhom=1e-3),
 'magnetite / ferrofluid particles 5 vol%':dict(heat_k_ratio=round(keff(0.6,6.0,0.05),3),magnetic_stress_Pa=round(mu0*0.05*4.8e5*Hf),mixing_relax=None,nmr_inhom=1e-2,rf_heating='absorbs kHz-MHz fields (PUBLIC hyperthermia class)'),
 'meteorite Fe-Ni pieces 5 vol%':dict(heat_k_ratio=round(keff(0.6,30.0,0.05),3),magnetic_stress_Pa=round(mu0*0.05*1.7e6*Hf*0.1),mixing_relax=None,nmr_inhom=5e-2,note='also grinding media (ball-mill mechanochemistry, PUBLIC)'),
 'baffles / vanes':dict(heat_k_ratio=1.0,magnetic_stress_Pa=None,mixing_relax=mix('relax-steady','plain',baffle=0.5),nmr_inhom=1e-3),
 'hex-weave mesh (the-OPEN weave)':dict(heat_k_ratio=1.0,magnetic_stress_Pa=None,mixing_relax=mix('relax-steady','plain',baffle=0.3),nmr_inhom=1e-3,note='static mixer + filter'),
 'copper / diamond beads 10 vol% (heat)':dict(heat_k_ratio=round(keff(0.6,400.0,0.10),3),magnetic_stress_Pa=None,mixing_relax=None,nmr_inhom=2e-3),
 'piezo / tribo particles':dict(note='harvest uW/cm3 class from shear (PUBLIC order); no gain on mixing / heat / spin metrics'),
 'catalyst particles':dict(note='enables a reaction (no catalyst = no reaction); vortex raises mass transfer - gain only for a chemical goal'),
 'nucleation seeds':dict(note='enables crystallisation at lower supersaturation - gain only for a making goal'),
 'dielectric / photonic beads':dict(note='scatter light on the Rprism path unless index-matched: a loss for transmission (not kept for that path)'),
 'the crystals / PN-9A units':dict(note='payload (heat sources) cooled by the vortex; Taylor vortices raise wall heat transfer; not a stimulant')}
kept=[k for k,v in SOL.items if k!='none (control)' and ((v.get('heat_k_ratio') or 1)>1.05 or (v.get('magnetic_stress_Pa') or 0)>1 or (v.get('mixing_relax') is not None and v['mixing_relax']<SOL['none (control)']['mixing_relax']*0.8))]
# ---- force-path map (reference vortex: water, r 0.1 m, 600 rpm, 1 cm gap, 0.5 T, 5 vol% magnetite)
rho=1000; w=2*math.pi*10; r_=0.1
FP={'centrifugal (inertia of matter held by EM bonds)':rho*w*w*r_,'pressure / viscous (EM: molecular collisions)':1e-3*w*r_/0.01/0.01,'magnetic body force (EM, photon)':mu0*0.05*4.8e5*Hf/0.01,
    'buoyancy / weight (gravity, graviton theoretical)':rho*9.81,'mutual gravity of 1 mm drops 1 mm apart (per m3 equiv.)':6.674e-11*(rho*4/3*math.pi*(5e-4)**3)**2/(1e-3)**2/(4/3*math.pi*(5e-4)**3),
    'chemical / bond forces (EM)':'set all bonding and shape: eV per bond',
    'strong (gluon)':'holds nuclei only (fm range); no role in the motion','weak (W/Z)':'beta decay only; no role in the motion'}
FP={k:(float('%.3g'%v) if isinstance(v,float) else v) for k,v in FP.items}
resid=dict(modeled='all motion and bonding in M1-M4 and the vortex are explained by EM forces + inertia + gravity (models close by construction)',
 residual='0, expected zero unless measured otherwise; error bar from fifth-force limits: any new Yukawa force at >~40 um is below the gravity scale tested by Eot-Wash, and gravity itself is ~%.0e of the inertial term here'%(FP['buoyancy / weight (gravity, graviton theoretical)']*0+FP['mutual gravity of 1 mm drops 1 mm apart (per m3 equiv.)']/FP['centrifugal (inertia of matter held by EM bonds)']),
 micro_black_holes='LHC searches: none found (multi-TeV limits); a 10 TeV black hole would evaporate in ~%.1e s (Hawking)'%(5120*math.pi*(6.674e-11)**2*(10e3*1.783e-27)**3/(1.055e-34*(2.998e8)**4)),
 wormholes='traversable wormholes need exotic negative energy; no evidence; the 2022 Sycamore result was a quantum-circuit simulation of a holographic model',
 dark_photon_axion='searches set limits only; no detection')
out=dict(what=__doc__,M1_spin_inversion=M1,M2_stochastic_resonance_SNR=M2,M3_mixing_variance_left=M3,M3_core_variants=MIXV,M4_parametric_growth_per_cycle=M4,frequencies=freq,core_variants=CORE,
 internal_solids=SOL,solids_kept_measured_gain=kept,force_path_map=FP,force_path_residual=resid,
 honest=['effects depend on matching each drive to the system (resonance, Kramers rate, pump at 2 w0) - not on the number 5.82 / 7.83 / 528 itself; each frequency only sets wall time and the field needed',
   'unsynced controls lose in M1 and M4 (tables); in M2 noise helps up to an optimum then hurts; synced noise vs unsynced shown',
   'below Earth field (5.82 / 7.83 / 528 Hz proton resonance needs nT-uT): needs magnetic shielding',
   'residual force: zero expected; nothing here indicates a hidden particle, black hole or wormhole (the-OPEN kept)'],
 tiers=dict(C='mixers, separators, NMR / sensors, heat',M='protective only',P='sealed: harmful or enrichment-relevant'),
 candidates=[dict(item='FM-swept (adiabatic) drive with magnet-material core: robust spin inversion despite field inhomogeneity',sealed=False),dict(item='synced-noise (jumble on the pitch) stochastic-resonance pickup',sealed=False),dict(item='baffled / hex-weave stable vortex: separate layers + on-demand chaotic mixing',sealed=False)])
s=json.dumps(dict(M1=M1,M3=M3,M4=M4),sort_keys=True)
M1b={v:{p:{m:bloch(p,m,ih) for m in MOD} for p in PAT} for v,ih in list(VAR.items)[:2]}
out['pass2']='unchanged (M1 rows for two variants recomputed identically; all models seeded)' if all(M1b[v]==M1[v] for v in M1b) else 'moved'
fd=os.open(H+'HYPERID-VORTEX4-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
for v in M1: print(v,{p:M1[v][p] for p in ('stir','jumble')})
print('M1 relax',M1['(b) open tunnel (solenoid bore)']['relax-steady'],M1['(b) open tunnel (solenoid bore)']['relax-damped'])
print('M2',M2); print('M3',M3,MIXV); print('M4',M4); print('kept',kept); print(FP); print(resid['residual'],resid['micro_black_holes']); print(out['pass2'])
