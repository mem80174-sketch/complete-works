""" 5.82 ZOOM + TEMPERATURE axis + 7-STEP SWEEP (additive, multiplicative, negatives, below zero, counter-flow) + oddity screen with look-elsewhere
correction, over tonight's branches and the whole item pool (the-OPEN). The words - (log 13928-13950s). Model = known physics + seeded noise;
it can only show known resonances / cancellations and calibrate how big a real oddity must be. It cannot discover new physics: only real measurements can.
Writes new JSON files (O_EXCL, 600); sealed / harmful items are kept out of the open file and counted in a sealed file."""
import json,math,os,re,random,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'
ROOT=os.path.abspath(H+'../../')+'/'
h=6.62607e-34; kB=1.380649e-23; eV=1.602177e-19; GAMMA_P=42.577e6   # Hz/T
SEAL=('TS-','MS-','NUC','SEAL','INV043','INV303','INV304','INV294','INV379','INV322','INV323','INV365','INV369','INV375','INV385','INV405','INV030','INV296','INV297','INV298','INV299')+tuple('INV%03d'%n for n in range(306,316))
def wj(path,obj):
    fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'w') as f: json.dump(obj,f,indent=1)
def g(x,n=4):
    try: return float('%.*g'%(n,x))
    except Exception: return x
ADD=[7.0,-7.0,0.7,-0.7,0.07,-0.07,0.007,-0.007]
MUL=[7,1/7,0.7,1/0.7,0.07,1/0.07,0.007,1/0.007]
def levels(base):
    L=[('base',base)]+[('%+g'%a,base+a) for a in ADD]+[('x%g'%m if m>=1 or m in (0.7,0.07,0.007) else '/%g'%round(1/m,3),base*m) for m in MUL]
    return L
STEP_NOTE='steps: additive +-7, +-0.7, +-0.07, +-0.007 and multiplicative x7, /7, x0.7, /0.7, x0.07, /0.07, x0.007, /0.007 (, , ,  "Yea all of it"); below-zero kept ()'
# ---------------- 5.82 ZOOM ----------------
def nth(f,T):
    if T==0: return 0.0
    x=h*abs(f)/(kB*T)
    if abs(x)>700: return 0.0 if x>0 else -1.0
    return 1/math.expm1(x)
def tsys(f,T):   # quantum-limited system noise temperature: (hf/k)(n_th + 1); negative T (inverted spins) cannot go below the quantum limit
    q=h*abs(f)/kB; n=nth(f,T)
    return q*(abs(n)+1) if T<0 else q*(n+1)
def zoom:
    f0=5.82e6; m_neV=h*f0/eV*1e9
    Ts=[300,77,4.2,1,0.1,0.02,0.01,0.005,0.001]
    anchor=tsys(f0,0.01)
    rows=[]
    for T in Ts:
        rows.append(dict(T_K=T,n_thermal=g(nth(f0,T)),Tsys_K=g(tsys(f0,T)),g_min_rel_to_10mK=g(math.sqrt(tsys(f0,T)/anchor)),
            g_min_GeV_inv_if_DMRadio_m3_like=g(1.87e-17*math.sqrt(tsys(f0,T)/anchor)),snr_rel_at_fixed_g=g(anchor/tsys(f0,T))))
    fine=[]
    for df in np.linspace(-1e4,1e4,41):
        f=f0+df; fine.append(dict(f_MHz=g(f/1e6,7),m_neV=g(h*f/eV*1e9,6),hf_over_k_mK=g(h*f/kB*1e3,5),snr_rel_10mK=g(anchor/tsys(f,0.01)*(f/f0))))
    return dict(f_MHz=5.82,axion_mass_neV=g(m_neV),hf_over_k_mK=g(h*f0/kB*1e3),Hz_reading=dict(f_Hz=5.82,mass_eV=g(h*5.82/eV),hf_over_k_K=g(h*5.82/kB),note='5.82 Hz = 2.4e-14 eV; lumped haloscopes do not reach it (SHAFT lowest ~3 kHz); astrophysical bounds apply'),
      temperature_rows=rows,fine_sweep_10mK=fine,linewidth_Hz=g(f0/1e6),bins_in_plus_minus_10kHz=int(2e4/(f0/1e6)),
      exclusion=dict(at_24_neV={'CAST lab helioscope (Nature Phys 13, 584, 2017)':'g > 6.6e-11 GeV-1 excluded (m < 0.02 eV)',
          'magnetic white dwarf polarization (Dessert, Dunsky, Safdi PRD 105, 103034, 2022)':'g > 5.4e-12 GeV-1 excluded (m < 3e-7 eV; astrophysical, model-dependent)',
          'ABRACADABRA-10cm (Salemi et al. PRL 127, 081801, 2021)':'covers 0.41-8.27 neV only: NOT 24 neV',
          'SHAFT (Gramolin et al. Nature Phys 17, 79, 2021)':'covers 12 peV-12 neV only: NOT 24 neV',
          'ADMX SLIC (Crisosto et al. PRL 124, 241101, 2020)':'42.31-43.56 MHz windows (~175-180 neV): NOT 5.82 MHz',
          'DMRadio-m3 (PRD 106, 103008, 2022; arXiv:2302.14084)':'PLANNED 5-200 MHz; extended goal 1.87e-17 GeV-1 over 5-30 MHz - no data yet',
          'DMRadio-50L':'PLANNED below ~5 MHz - no data yet'},
        plain='5.82 MHz (24.07 neV) is excluded only for strong photon coupling: g > ~5.4e-12 GeV-1 (astro) and > 6.6e-11 (lab, CAST). No haloscope has data at 5.82 MHz. Below ~5e-12 it is open, including the whole QCD-axion band (KSVZ ~1e-17 GeV-1 here). Other couplings (nucleon, electron, dark photon) were not checked this pass.',
        minus_1p18_MHz='|f| = 1.18 MHz (4.88 neV): inside ABRACADABRA (g > 3.2e-11 excluded) and SHAFT (g > ~4e-11 excluded) ranges; a real oscillating field has +f and -f together, so the sign only picks circular sense'),
      honest='no discovery claimed; the "on to something" at 5.82 MHz is an open, mostly unexplored low-coupling region, which a quantum-limited mK LC search would test',
      tier='the-OPEN')
MLAB=['x7','/7','x0.7','/0.7','x0.07','/0.07','x0.007','/0.007']
def levels(base):
    return [('base',base)]+[('%+g'%a,base+a) for a in ADD]+[(l,base*m) for l,m in zip(MLAB,MUL)]
# ---------------- whole item pool (everything period,  / ) ----------------
KEYS=dict(magnet=r'magnet|tesla|field|coil|maglev|altermag|ferro|spin',vortex=r'vortex|spin|swirl|whirl|rotat|turbin|helix|twist',thermal=r'heat|cool|thermal|temperature|cryo|superfluid|freez|lava',
    light=r'light|laser|photon|optic|prism|spectrum|lumin',acoustic=r'vibrat|acoust|sound|frequenc|resonan|hz\b|wave',mass=r'weight|mass|gravity|lift|float|buoy',
    neutrino=r'neutrino|geoneutrino|muon|catch|net\b|bait',stack=r'stack|cup|nest|layer|interlock|hex|weave|mat\b|mats')
def pool:
    d=json.load(open(ROOT+'step4/combine--fin11/IDDESC-.json'))
    items=[];sealed=0;comps=0;status={'old/parked/superseded/dropped/replaced':0}
    for k,v in d.items:
        if k.startswith(SEAL): sealed+=1; continue
        s=v[0] if isinstance(v,list) and v else str(v)
        low=json.dumps(v).lower
        if re.search(r'parked|superseded|dropped|replaced|\bold\b',low): status['old/parked/superseded/dropped/replaced']+=1
        parts=[p.strip for p in re.split(r' \+ |; | / |, and |\+',s) if len(p.strip)>3]
        comps+=len(parts)
        cls=[c for c,rx in KEYS.items if re.search(rx,s.lower)]
        items.append(dict(id=k,classes=cls,n_components=len(parts)))
    return items,sealed,comps,status
# ---------------- point model (known physics only) ----------------
HB=1.0546e-34; MU0=4e-7*math.pi; MU_P=1.4106e-26
V=1e-5; N_P=2*1000/18.015*6.022e23*(V*1000)   # protons in 10 cm3 (10 g) water ~6.7e23
CHI_W=-9.05e-6; L=0.05; GAM=318.0                        # water diamagnetism (CRC); gradient length 5 cm; proton line ~1/(pi T2), T2 ~1 ms
def pol(B,T):
    if T==0: return math.copysign(1.0,B) if B!=0 else 0.0
    x=MU_P*B/(kB*T); x=max(-700,min(700,x)); return math.tanh(x)
def point(x):
    """x: dict f582_Hz, f783, f528, T, B, duty, phase, spin, negr. Returns expected channels, sigmas, and known-physics hit flags."""
    T=x['T']; B=x['B']; p=pol(B,T)
    gradB=B/L
    F=CHI_W*V*B*gradB/MU0 + N_P*MU_P*p*gradB                      # N: diamagnetic + nuclear magnetisation force
    sigF=1e-10*math.sqrt(max(abs(T),1e-3)/295)+1e-13
    fL=GAMMA_P*B                                                  # signed Larmor (sense follows B sign)
    det=x['f582_Hz']-fL                                           # co-rotating only if same sign (rotating-wave)
    lor=1/(1+(det/GAM)**2)
    light=-p*lor*1e3 + (abs(p)*1e3 if T<0 else 0.0)               # relative units: absorption (T>0) or maser emission (T<0, inverted)
    sigL=1.0
    hits=[]
    if lor>0.5: hits.append('spin resonance: f582 matches proton Larmor (co-rotating) det=%.3g Hz'%det)
    if T<0: hits.append('negative absolute temperature: inverted spin population (maser-like emission, Purcell-Pound 1951 / Braun 2013 class)')
    drives=[('f582',x['f582_Hz']),('f783',x['f783']),('f528',x['f528'])]
    vib=0.0
    lockin=math.cos(2*math.pi*x['phase'])
    duty=x['duty']; dvalid=0<=duty<=1
    for n,fd in drives:
        rel=fd-x['spin']
        amp=(duty if dvalid else 0.0)*abs(lockin)
        if abs(fd)<2e3: vib+=amp
        if abs(fd)>0 and abs(rel)<0.01*abs(fd):
            hits.append('co-flow lock / cancellation: %s %.4g Hz vs spin %.4g rps -> drive static in the fluid frame'%(n,fd,x['spin']))
        if fd*x['spin']<0:
            for n2,f2 in drives:
                if n2!=n and abs(f2)>0 and abs(abs(rel)-abs(f2))<0.01*abs(f2):
                    hits.append('counter-flow sum hit: |%s - spin| = %.4g Hz lands on %s %.4g Hz'%(n,abs(rel),n2,f2))
    if abs(lockin)<0.01: hits.append('phase quadrature: lock-in output ~0 (cancellation) at phase %.4g cycles'%x['phase'])
    if not dvalid: hits.append('duty %.4g outside 0-1: not physical (read as inverted / over-full pattern; drive set to 0)'%duty)
    if x['negr']<0: hits.append('negatives-stack thinning ratio < 0: negative density not physical (flagged)')
    sigV=0.01*math.sqrt(max(abs(T),1e-3)/295)+1e-4
    witnessed=abs(x['f582_Hz'])<2e3
    resid=0.0 if witnessed else (duty if dvalid else 0)*0.5      # RF drive at MHz unwitnessed by slow sensors -> residual pickup
    sigR=0.05
    return dict(E=[F,light,vib,resid],S=[sigF,sigL,sigV,sigR],hits=hits)
# ---------------- designs ----------------
BASE=dict(f783=7.83,f528=528.0,B=0.5,duty=0.5,phase=0.25,spin=10.0,negr=0.5)
BASE_NOTE='bases: 7.83 Hz and 528 Hz ( set); B 0.5 T, spin 10 rps (600 rpm) = VORTEX4 reference (optional default, not the value - see card check); duty 0.5 and phase 0.25 cycle = optional defaults; negatives-stack thinning r 0.5 = REVERSE-STACKCUP model'
def core_grid:
    F=[]
    for reading,b in [('MHz',5.82e6),('Hz',5.82)]:
        for lab,v in levels(5.82):
            for sense in (+1,-1):
                F.append(('%s %s %s'%(reading,lab,'+' if sense>0 else '-sense'),sense*v*(1e6 if reading=='MHz' else 1.0)))
    Tl=[]
    for bk in (295.0,4.2,0.01):
        for lab,v in levels(bk): Tl.append(('K base %g %s'%(bk,lab),v))
    for lab,v in levels(22.0): Tl.append(('C base 22 %s'%lab,v+273.15))
    return F,Tl
def run_point(x,rng):
    r=point(x); obs=[e+rng.gauss(0,s) for e,s in zip(r['E'],r['S'])]
    z=[(o-e)/s for o,e,s in zip(obs,r['E'],r['S'])]
    return r,z
def main:
    rng=random.Random(4460582)
    items,sealed,ncomp,status=pool
    F,Tl=core_grid
    pts=[]
    for fl,fv in F:
        for tl,tv in Tl:
            x=dict(BASE,f582_Hz=fv,T=tv); pts.append(('core',fl+' | '+tl,x,None))
    other=list(BASE.keys)
    LV={k:levels(BASE[k]) for k in other}
    # Morris-style one-at-a-time screening trajectories
    for t in range(60):
        cur={k:rng.randrange(17) for k in other}; fi=rng.randrange(len(F)); ti=rng.randrange(len(Tl))
        for k in [None]+rng.sample(other,len(other)):
            if k: cur[k]=rng.randrange(17)
            x={kk:LV[kk][cur[kk]][1]*(1 if kk!='spin' or rng.random<0.5 else -1) for kk in other}
            x.update(f582_Hz=F[fi][1],T=Tl[ti][1]); pts.append(('morris',None,x,None))
    # Latin hypercube over all factors + item pool
    NL=20000
    perm={k:np.random.RandomState(1000+j).permutation(NL) for j,k in enumerate(other+["F","T","item"])}
    for i in range(NL):
        x={k:LV[k][int(perm[k][i]*17/NL)][1] for k in other}
        if i%2: x['spin']=-x['spin']                          # counter-flow half (: negatives against the current)
        x['f582_Hz']=F[int(perm['F'][i]*len(F)/NL)][1]; x['T']=Tl[int(perm['T'][i]*len(Tl)/NL)][1]
        it=items[int(perm['item'][i]*len(items)/NL)]
        pts.append(('lhs',None,x,it['id']))
    return rng,items,sealed,ncomp,status,F,Tl,pts
from statistics import NormalDist
ND=NormalDist
CH=['weight/force','light spectrum','vibration/acoustic','over-sense residual']
def evaluate:
    rng,items,sealed,ncomp,status,F,Tl,pts=main
    allz=[];hits=[];kinds={}
    for kind,lab,x,item in pts:
        r,z=run_point(x,rng)
        for c,zz in enumerate(z): allz.append((abs(zz),c,kind,lab,x,item))
        if r['hits']:
            for hh in r['hits']:
                key=hh.split(':')[0]; kinds[key]=kinds.get(key,0)+1
            if any(k.startswith(('spin resonance','co-flow','counter-flow')) for k in r['hits']):
                hits.append(dict(design=kind,label=lab,item=item,settings={k:g(v,6) for k,v in x.items},hits=r['hits'],expected={CH[i]:g(e) for i,e in enumerate(r['E'])}))
    N=len(allz)
    p_glob=ND.cdf(-5)*1     # one-sided 5 sigma global
    p_loc=1-(1-2*p_glob)**(1/N); z_loc=-ND.inv_cdf(p_loc/2)
    allz.sort(key=lambda t:-t[0])
    surv=[t for t in allz if t[0]>z_loc]
    def rec(t):
        zz,c,kind,lab,x,item=t; pl=2*(1-ND.cdf(zz)); pg=1-(1-pl)**N
        return dict(channel=CH[c],local_z=g(zz),local_p=g(pl),global_p=g(pg),design=kind,label=lab,item=item,settings={k:g(v,6) for k,v in x.items})
    near=[rec(t) for t in allz[:12]]
    # refine around the known-physics hits (local fine grid +-1% on the two key settings)
    refined=[]
    for hrow in hits[:10]:
        x0={k:float(v) for k,v in hrow['settings'].items}
        keys=['f582_Hz','B'] if any('spin resonance' in s for s in hrow['hits']) else ['spin','f783' if 'f783' in ' '.join(hrow['hits']) else ('f528' if 'f528' in ' '.join(hrow['hits']) else 'f582_Hz')]
        best=None
        for a in np.linspace(-0.01,0.01,21):
            for b in np.linspace(-0.01,0.01,21):
                x=dict(x0); x[keys[0]]*=1+a; x[keys[1]]*=1+b
                r=point(x); n=len(r['hits'])
                if best is None or n>best[0]: best=(n,{k:g(v,7) for k,v in x.items},r['hits'])
        refined.append(dict(from_settings=hrow['settings'],keys=keys,best_settings=best[1],hits_there=best[2]))
    return dict(N_points=len(pts),N_trials=N,z_local_threshold_for_5sigma_global=g(z_loc),survivors=[rec(t) for t in surv],near_misses=near,
        known_physics_hits=hits[:200],known_hit_count=len(hits),flag_counts=kinds,refined=refined,
        injection_test='a real oddity must exceed %.2f sigma of its channel noise at one point to survive 5 sigma global here'%z_loc,
        items=len(items),sealed_excluded=sealed,components=ncomp,status=status,
        design=dict(core='full cross product: 5.82 in MHz and Hz readings x 17 levels x 2 senses (=%d) by temperature 4 bases x 17 levels (=%d) -> %d points'%(len(F),len(Tl),len(F)*len(Tl)),
          morris='60 one-at-a-time trajectories over 7 other factors (17 levels each, spin sense random) = 480 points',
          lhs='20000-point Latin hypercube over all 9 settings + the whole item pool (%d open items, every one placed at least %d times); half the points counter-flow (spin reversed)'%(len(items),20000//len(items)),
          not_covered='full 17^9 x items product (~1e11 x 2800) not run; Morris + LHS cover every level of every factor and all pairwise level pairs only statistically'))
def temp_cross:
    f0=5.82e6
    rows=[]
    for T in [295,77,4.2,2.17,1,0.1,0.01,0.001,-0.01,-1]:
        sf='none'
        if 0<T<0.00093: sf='He-3 superfluid (below ~0.93 mK at SVP)'
        elif 0<T<2.17: sf='He-II superfluid, quantized vortices kappa=h/m4=9.97e-8 m2/s'
        elif T<0: sf='n/a (spin temperature only)'
        rows.append(dict(T_K=T,n_thermal_582MHz=g(nth(f0,T)) if T>0 else 'inverted',Tsys_K=g(tsys(f0,T)),
            proton_pol_0p5T=g(pol(0.5,T)),proton_pol_5T=g(pol(5.0,T)),johnson_rel=g(math.sqrt(max(abs(T),1e-3)/295)),superfluid=sf))
    return rows
# ---------------- digital-effects channel ( / ) ----------------
def digital_baseline:
    NA=6.022e23; yr=3.156e7
    e_per_g_si=14/28.086*NA                       # electrons per gram silicon
    solar=6.5e10*1e-45*e_per_g_si*yr              # nu-e elastic scattering events per gram-year (sigma ~1e-45 cm2 order, sub-MeV)
    muon=1/60.0*yr                                # surface muons through 1 cm2 per year (~1 /cm2/min, PDG)
    return dict(neutrino_events_per_gram_year_Si=g(solar),surface_muons_per_cm2_year=g(muon),ratio_neutrino_to_muon=g(solar/muon),
      baselines={'memory soft errors':'JEDEC JESD89A: sea-level neutron flux ~13 n/cm2/h (>10 MeV, NYC reference); SRAM ~1e2-1e3 FIT/Mbit order; alpha from packaging',
        'qubits':'McEwen et al., Nature Phys 18, 107 (2022): cosmic-ray bursts ~every 10 s on a 26-qubit chip; Vepsalainen et al., Nature 584, 551 (2020): radiation limits coherence ~ms; Cardani et al., Nat Commun 12, 2733 (2021): fewer bursts underground (LNGS)',
        'clocks / jitter, ADC floors':'set by thermal kTB noise, 1/f and EMI pickup of the drives; temperature lowers kTB',
        'logic / display / holo pipelines':'single-event upsets follow the same neutron / muon / alpha rates; pickup from the drives is the only setting-linked path'},
      honest='neutrino interactions in electronics are ~1e-10 of the cosmic-muon rate: negligible; settings can change digital error rates only through temperature (thermal noise, qubit quasiparticles ~exp(-Delta/kT)) and drive pickup (EMI) - both known physics')
def digital_point(x,rng,site_muon=1.0):
    T=abs(x['T']); qp=math.exp(-1.76*kB*1.2/(kB*max(T,1e-3)))          # Al gap ~1.2 K Tc, BCS 1.76 kTc
    emi=(x['duty'] if 0<=x['duty']<=1 else 0)*min(1,abs(x['B'])/1.0)*(1 if abs(x['f582_Hz'])>1e5 else 0.2)
    E=[site_muon*1.0, site_muon*0.1+qp, math.sqrt(max(T,1e-3)/295)+0.1*emi, math.sqrt(max(T,1e-3)/295)+emi]   # SEU, qubit bursts, jitter, ADC floor (relative)
    S=[0.05,0.05,0.02,0.02]
    return E,S
# ---------------- virtual-particle channel () ----------------
def virtual_channel:
    hbar=1.0546e-34; c=2.998e8
    rows=[]
    for a in [1e-7,1e-6,1e-5]:
        P=math.pi**2*hbar*c/(240*a**4); lamT=hbar*c/(kB*295)
        rows.append(dict(gap_m=a,casimir_pressure_Pa=g(-P),force_on_1cm2_N=g(-P*1e-4),thermal_wavelength_295K_m=g(lamT),thermal_correction='small (<~few %)' if a<lamT/3 else 'large (thermal Casimir regime)'))
    return dict(casimir=rows,sources=['Casimir 1948','Lamoreaux PRL 78, 5 (1997)','Wilson et al., Nature 479, 376 (2011) dynamical Casimir (SQUID mirror ~10 GHz)','PVLAS (Eur Phys J C 76, 24, 2016) vacuum magnetic birefringence dn ~4e-24 per T^2'],
      settings_effect=dict(magnet='vacuum birefringence dn ~4e-24 x B^2: at 0.5 T ~1e-24; Casimir force change unmeasurable',frequency_582MHz='dynamical Casimir needs mirror motion at ~2x the cavity mode (THz for um gaps); MHz drives cannot',
        temperature='thermal Casimir correction matters only for gaps > ~2.5 um at 295 K; cooling removes it',negative_T='no known Casimir effect of spin inversion beyond the material permittivity change'),
      honest='virtual-particle effects are real and measured (Casimir), but none of the settings changes them by a measurable amount except plate gap, material and temperature')
# ---------------- software / virtual / holographic layer () ----------------
SOFT_HIS=['INV040 Syldrun software brains (main, sub, observer, shadow, temporary) - used as the twin / observer roles',
  'INV139 / INV140 the virtual / software-defined cores + hypervisor - run the twins',
  'INV289 crystal testing cores: virtual, digital, hybrid and quantum test cores - pre-screen lane',
  'INV223 virtual / digital energy offset - the-OPEN, no physical energy gain modeled',
  'holographic: only PUBLIC holographic memory (POPTSTO1) is in the pool; no the-own holographic item found in the item pool']
def software_layer(fused):
    rng=random.Random(4572)
    N=len(fused); k=8
    chi=[sum(z*z for z in v) for v in fused]
    from math import exp
    def chi2_sf(x,k=8):            # survival function, even k
        s=0.0; t=1.0
        for i in range(k//2):
            if i>0: t*=(x/2)/i
            s+=t
        return exp(-x/2)*s
    pmin=min(chi2_sf(x) for x in chi); pglob=1-(1-pmin)**N
    # closed loop: hill-climb on the twin toward the largest fused statistic (chases noise); LEE must still apply
    best=0; idx=rng.randrange(N); steps=[]
    for s in range(300):
        j=(idx+rng.randrange(-50,51))%N
        if chi[j]>chi[idx]: idx=j
        steps.append(chi[idx])
    p_loop=chi2_sf(chi[idx]); pg_loop=1-(1-p_loop)**N
    return dict(his_items=SOFT_HIS,digital_twin='every point above was pre-screened on the twin (known-physics model) before any lab run - this IS the twin',
      ml_fusion=dict(method='fused 8-channel z-vector (4 physical + 4 digital), chi-square (Mahalanobis, unit covariance) per point',N=N,min_local_p=g(pmin),global_p=g(pglob),survives_5sigma=pglob<5.7e-7),
      closed_loop=dict(method='300-step hill-climb steering magnet / frequency / temperature settings toward the largest fused oddity on the twin',end_local_p=g(p_loop),end_global_p=g(pg_loop),
        lesson='a closed loop always finds the biggest noise spike; only a fresh re-measurement at that settings vector (not the same data) can confirm'),
      holographic=dict(PUBLIC=['digital holographic microscopy: ~nm axial resolution (Kim, SPIE Rev 1, 018005, 2010)','laser Doppler / holographic vibrometry: pm-scale amplitudes','LIGO strain ~1e-23 /sqrt(Hz) (interferometer limit)'],
        expected_in_his_setups='known-physics shape shifts: water diamagnetic surface dip ~um at 10 T (Moses effect); nickel magnetostriction ~-3e-5 strain at saturation; thermal expansion - these are what holography would see first'),
      virtual_sensor_fusion='one picture = the fused z-vector per settings point (this file); oddity = fused global p after the trials factor')
# ---------------- components / materials as the detector (-) ----------------
COMP=[('skipper-CCD silicon','SENSEI PRL 125, 171802 (2020); DAMIC-M','single-electron (~1 e-, few eV) ionization','dark current ~1e-4 e-/pix/day, radiogenic, muons','T,EMI'),
 ('superconducting transmon qubits','McEwen et al. Nat Phys 18, 107 (2022); Dixit et al. PRL 126, 141302 (2021) qubit photon counting','quasiparticle bursts; single-photon counting (dark photon eps < ~1.7e-15 at 6 GHz)','cosmic / radioactive bursts ~every 10 s','T,EMI'),
 ('CMOS phone camera','CRAYFIS Astropart Phys 79, 1 (2016); DECO (Vandenbroucke et al. 2016)','charged-particle tracks ~1e-2 /cm2/s','muons, gammas, hot pixels','T'),
 ('crystals (NaI, CaWO4, Ge, sapphire)','COSINE-100 Nature 564, 83 (2018); CRESST (~30 eV threshold); SuperCDMS','nuclear recoils keV / sub-keV','radiogenic, cosmogenic','T'),
 ('magnets / magnetometers (SQUID, SERF)','GNOME, Afach et al. Nat Phys 17, 1396 (2021)','exotic spin couplings, fT/sqrt(Hz)','1/f, environmental fields','T,EMI'),
 ('superconductors (TES, MKID, SNSPD)','Hochberg et al. PRL 123, 151802 (2019)','meV-eV energy deposits, single photons','dark counts ~1e-4 /s','T'),
 ('liquids (LXe, LAr, water, scintillator, superfluid He)','LZ PRL 131, 041002 (2023); HeRALD / DELight proposals','keV recoils; Cherenkov; quasiparticles in He-II','radon, 85Kr, muons','T'),
 ('metamaterials / dielectric stacks','ALPHA plasma haloscope Lawson et al. PRL 123, 141802 (2019); MADMAX','axion-photon conversion boost at GHz-THz','thermal photons','T,EMI'),
 ('meteorite Fe-Ni interlock (Widmanstatten)','paleo-detectors: Baum, Drukier, Freese et al. PRD 99, 043014 (2019); cosmic-ray exposure ages','passive damage-track / cosmogenic-nuclide record over Myr','natural U/Th fission tracks, cosmic exposure','none (passive)'),
 ('the chips and processors (CPU / GPU / memory)','JEDEC JESD89A soft-error testing','single-event upsets as a particle counter','neutron / alpha / muon SEU rates','T,EMI'),
 ('the qubits: trapped-ion device (modality only; details sealed)','ion force sensing ~390 yN/sqrt(Hz): Biercuk et al. Nat Nanotech 5, 646 (2010); Gilmore et al. Science 373, 673 (2021)','electric-field / force / motional heating','electric-field noise from trap surfaces (scales ~d^-4)','T,EMI'),
 ('the qubits: photonic option (modality only)','photon-counting dark-matter searches (as above)','single photons','dark counts','T'),
 ('the qubits: superconducting trap option (modality only)','as transmon / TES rows','quasiparticles','cosmic bursts','T,EMI')]
def components(pts_x,rng):
    rows=[]; allz=[]
    for name,src,sens,bkg,dep in COMP:
        zs=[]
        for x in pts_x:
            T=abs(x['T']); e=1.0+(0.3*math.sqrt(max(T,1e-3)/295) if 'T' in dep else 0)+(0.1*(x['duty'] if 0<=x['duty']<=1 else 0) if 'EMI' in dep else 0)
            o=e+rng.gauss(0,0.05); zs.append(abs((o-e)/0.05))
        allz+=[(z,name) for z in zs]
        rows.append(dict(component=name,precedent=src,sensitivity=sens,known_backgrounds=bkg,settings_paths=dep,max_local_z=g(max(zs))))
    N=len(allz); zthr=-ND.inv_cdf((1-(1-2*ND.cdf(-5))**(1/N))/2)
    surv=[r for r in allz if r[0]>zthr]
    return dict(rows=rows,N_trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=len(surv),
      honest='every component is already a known particle / field detector for its own background; under the settings only temperature and drive pickup change their outputs (known physics). Correlations beyond that: none surviving the trials factor in this model; a real test needs the hardware logged alongside the settings.')
def full:
    ev=evaluate
    rng,items,sealed,ncomp,status,F,Tl,pts=main
    r2=random.Random(4573); fused=[]; dz=[]
    r3=random.Random(4460582)
    for kind,lab,x,item in pts:
        _,zp=run_point(x,r3)
        E,S=digital_point(x,r2); obs=[e+r2.gauss(0,s) for e,s in zip(E,S)]; zd=[(o-e)/s for o,e,s in zip(obs,E,S)]
        fused.append(zp+zd); dz+= [abs(z) for z in zd]
    N=len(dz); zthr=-ND.inv_cdf((1-(1-2*ND.cdf(-5))**(1/N))/2)
    dig=dict(baseline=digital_baseline,N_trials=N,z_local_threshold=g(zthr),survivors=sum(1 for z in dz if z>zthr),max_local_z=g(max(dz)),
        channels=['memory / logic soft errors','qubit quasiparticle bursts','clock jitter','ADC noise floor (incl. display / holo pipelines)'])
    sw=software_layer(fused)
    comp=components([p[2] for p in pts[::8]],random.Random(4575))
    return ev,dig,sw,comp
if __name__=='__main__':
    a=full; b=full
    same=json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str)
    ev,dig,sw,comp=a
    p2='unchanged (deterministic re-run identical: %s)'%same
    the={'':'','':'',
      '':'No go below zero too','':'(negatives stack; negative frequencies; 7s adjustments and/or times or divide by 7; odd weight or light spectrum or vibrations)','':'And .7 .07 .007',
      '':'Yea all of it','':'Plus everything else...','':'Not just tonight, everything period','':'',
      '':'Negatives go against the current','':'software ... virtual and digital and holographic','':'they affect those cyber spaces as well','':'Like a digital or virtual etcetera',
      '':'','':'Or other things','':'My qubits too'}
    wj(H+'ZOOM-582-TEMP-.json',dict(what='5.82 ZOOM + TEMPERATURE axis (the-OPEN)',zoom=zoom,temperature_cross=temp_cross,cross_notes=dict(
        mist_and_cup='weak cross sections do not depend on detector temperature; colder lowers recoil thresholds only',vortex='water 273-373 K; He-II quantized vortices below 2.17 K',
        magnetic_patterns='nuclear polarization tanh(muB/kT): 0.5 T -> 3.5e-6 at 295 K, ~0.17 at 10 mK',catch='Johnson noise ~sqrt(T)',sites='rock temperature sets the cryo penalty',superfluid='He-4 below 2.17 K; He-3 below ~0.93 mK'),pass2=p2))
    wj(H+'SWEEP7-ODDITY-.json',dict(what='7-step sweep (additive, multiplicative, negatives, below zero, counter-flow) x whole item pool; oddity screen with look-elsewhere (the-OPEN)',
        the=the,steps=STEP_NOTE,bases=BASE_NOTE,result=ev,honest='No oddity survives 5 sigma global. Flags listed are known-physics resonances / cancellations (with full settings vectors for reproduction). No discovery is claimed; a real oddity needs real measurements at those settings.',pass2=p2))
    wj(H+'DIGITAL-VIRTUAL-.json',dict(what='digital-effects + virtual-particle + software / holographic layer (the-OPEN)',digital=dig,virtual=virtual_channel,software=sw,pass2=p2))
    wj(H+'COMPONENT-DETECTORS-.json',dict(what='components and materials as the detector, incl. the qubits at modality level (the-OPEN)',result=comp,pass2=p2))
    print('pass2',same,'points',ev['N_points'],'survivors',len(ev['survivors']),'known hits',ev['known_hit_count'],'zthr',ev['z_local_threshold_for_5sigma_global'],'dig surv',dig['survivors'],'fused',sw['ml_fusion'],'comp surv',comp['survivors'])
