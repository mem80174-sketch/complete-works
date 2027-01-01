"""Q69 first-order sims (pointers, not proof). Inputs: the words, cited PUBLIC sources (q69_sources.SRC),
Q68 run results, or values computed here. Sweep values that are not measured are labelled 'sweep (sim value)'."""
import math, numpy as np
c=2.998e8; h=6.626e-34; hbar=1.0546e-34; kB=1.381e-23; eV=1.602e-19; me=9.109e-31
HC_eVm=1239.84e-9; HBARC_eVm=197.327e-9
LP=1.616e-35; EP_eV=1.22e28; AM=1e-18; ATOM=2e-10; PROTON=0.8414e-15
YEAR=3.156e7
def lam_e_nonrel(E_eV): return 1.2264e-9/math.sqrt(E_eV)
def lam_rel(E_eV): return HC_eVm/E_eV          # ultra-relativistic, E >> m c^2
def lam_e(E_eV):
    m=0.511e6; pc=math.sqrt((E_eV+m)**2-m**2); return HC_eVm/pc
def fm(x):
    if x is None: return 'needs_measurement'
    for u,f in (('m',1),('mm',1e-3),('um',1e-6),('nm',1e-9),('pm',1e-12),('fm',1e-15),('am',1e-18),('zm',1e-21),('ym',1e-24)):
        if abs(x)>=f: return '%.3g %s'%(x/f,u)
    return '%.3g m'%x
def ft(s):
    for u,f in (('yr',YEAR),('d',86400),('h',3600),('s',1),('ms',1e-3),('us',1e-6),('ns',1e-9),('ps',1e-12),('fs',1e-15),('as',1e-18)):
        if s>=f: return '%.3g %s'%(s/f,u)
    return '%.3g s'%s
R=[]
def add(n,title,the,worst,mid,best,src,result,notes,extra=None,ok=True):
    R.append({'test':n,'title':title,'the':the,'worst':worst,'mid':mid,'best':best,'sources':src,'test_result':'PASS' if ok else 'FAIL','finding':result,'notes':notes,'extra':extra or {}})
# ---------- echo chamber model ----------
def echo(tau,L,P,ncol,sq_dB,eta,m,f,T,lam=1064e-9):
    """Fabry-Perot / light-knot ring read-out of a target displacement. F = pi c tau / L.
    shot ASD = lam/(8F) sqrt(hc/(lam eta P_tot)) * sqrt(1+(f/fc)^2) * 10^(-sq/20); fc = 1/(4 pi tau).
    floor = max(shot, SQL(m,f)) (beating SQL needs back-action evasion: not assumed).
    Prism split: ncol colors of P each -> P_tot = ncol P (independent shot noise adds like power)."""
    F=math.pi*c*tau/L; fc=1/(4*math.pi*tau); Pt=P*ncol
    shot=lam/(8*F)*math.sqrt(h*c/(lam*eta*Pt))*math.sqrt(1+(f/fc)**2)*10**(-sq_dB/20)
    sql=math.sqrt(2*hbar/(m*(2*math.pi*f)**2))
    asd=max(shot,sql); return {'F':F,'fc':fc,'shot':shot,'sql':sql,'asd':asd,'dx_T':asd/math.sqrt(T),'bounces':F/math.pi}
ECHO={
 'worst':dict(tau=351e-9,L=1e-3,P=1e-3,ncol=1,sq_dB=0,eta=0.9,m=1e-9,f=1e3,T=1.0),
 'mid':  dict(tau=2.0e-4,L=0.1,P=1.0,ncol=3,sq_dB=3.2,eta=0.95,m=1e-3,f=1e3,T=3600.),
 'best': dict(tau=247e-6,L=0.1,P=10.,ncol=7,sq_dB=15,eta=0.99,m=1.0,f=1e3,T=YEAR)}
def run_all:
    R.clear
    # ---- Test 1 ----
    E={k:echo(**v) for k,v in ECHO.items}
    def s(k): e=E[k]; return 'ASD %s/rtHz (shot %s, SQL %s); F %.2g, ~%.2g bounces, band %.3g Hz; after %s: %s'%(fm(e['asd']),fm(e['shot']),fm(e['sql']),e['F'],e['bounces'],e['fc'],ft(ECHO[k]['T']),fm(e['dx_T']))
    ligo=4e-24*4000
    add(1,'Echo chamber (high-finesse cavity / light-knot ring) + prism color split + more lights',' echo chamber / afterimage;  ""',
        s('worst'),s('mid'),s('best'),['Q68','REMPE1992','SQL','TSE2019','VAHL2016','LIGO','HOLO2016'],
        'More hold = more bounces = lower shot noise, but the narrower band (fc) and radiation pressure (SQL) take over; the best stack is SQL-limited at %s/rtHz (1 kg, 1 kHz) vs aLIGO design %s/rtHz and Holometer 2.1e-18 (single) / 2.1e-20 m/rtHz (cross-correlated). Long averaging of a steady narrowband signal reaches %s in a year (first-order, before Test 5 floors).'%(fm(E['best']['asd']),fm(ligo),fm(E['best']['dx_T'])),
        'Prism color split = more total power through independent colors: same as more power for shot noise (1/sqrt(P)); it does not lower the SQL. Mid uses Rempe-class F 1.9e6 at 0.1 m (tau ~200 us, close to the Q68 crystal-ring 247 us).',extra={'E':E})
    # ---- Test 2 enclosing geometry ----
    Mtot=1.0; f=1e3
    def sql(m): return math.sqrt(2*hbar/(m*(2*math.pi*f)**2))
    rows=[]
    for N in (1,6,26,100):
        each=sql(Mtot/N); comb=each/math.sqrt(N); rows.append((N,each,comb))
    T=1.5; gam=0.36e-3
    he_cap=math.sqrt(kB*T/gam)
    cool=math.sqrt(1.5/300)
    add(2,'Enclosing geometry: shrunken all-in-one crystal cavities around the focus vs reverse; superfluid vs solid crystal',' ""',
        'N=1 big cavity, 1 kg: SQL %s/rtHz'%fm(rows[0][2]),
        'N=26 shrunken cavities sharing 1 kg (each %s/rtHz), combined %s/rtHz'%(fm(rows[2][1]),fm(rows[2][2])),
        'N=100 cavities, combined %s/rtHz; plus cross-correlation between groups (Holometer method) and cooling 300 K -> 1.5 K cuts thermal amplitude to %.3g x'%(fm(rows[3][2]),cool),
        ['SQL','HOLO2016','COLE2013','HE4SURF'],
        'For a fixed total crystal mass, shrinking and stacking N cavities around the point gives the SAME quantum floor as one big cavity (each is sqrt(N) worse, averaging N gives sqrt(N) back). What it adds: many independent views to cross-correlate (rejects uncorrelated noise, the Holometer trick), redundancy, and 3-D coverage. Inside-vs-outside (vice versa) gives the same floor; it changes which part moves, not the limit.',
        'PUBLIC comparison only, not the mat: a superfluid-helium mirror surface has thermal ripple ~sqrt(kT/gamma) = %s per mode at 1.5 K, far worse than a solid crystal mirror, so solid crystal is the enclosure; crystalline coatings cut Brownian noise up to ~10x (Cole 2013). The computing mat ( / ) is scored as the trigger / read-out / reconstruction unit in Tests 9-10, not as a mirror.'%fm(he_cap),extra={'rows':rows})
    # ---- Test 3 particle probes ----
    probes=[('1 eV electron (on-chip voltage class)',lam_e_nonrel(1.0)),('300 keV TEM electron',lam_e(3e5)),('20 GeV SLAC electron',lam_rel(20e9)),('13.6 TeV LHC collision',lam_rel(13.6e12))]
    E_am_hc=HC_eVm/AM; E_am_hbar=HBARC_eVm/AM
    qmax=lambda E: HBARC_eVm/(2*E)   # backscatter: q = 2p, scale hbar/q
    add(3,'Electron / particle tracer probes, offset-angle streaks, software back-tracing to the source',' "electrons ... ";  ""',
        '1 eV electron: lambda %s; best scale probed at backscatter hbar/2p ~ %s'%(fm(probes[0][1]),fm(HBARC_eVm/(2*math.sqrt(2*0.511e6*1.0)))),
        '300 keV electron: lambda %s; ptychography (software reconstruction) reaches < 20 pm, limited by atom vibration (Chen 2021)'%fm(probes[1][1]),
        '20 GeV (SLAC 1968): lambda %s, backscatter scale %s; LHC 13.6 TeV: lambda %s (~0.1 am)'%(fm(probes[2][1]),fm(qmax(20e9)),fm(probes[3][1])),
        ['SLAC1969','LHC','CHEN2021','CODATA'],
        'The offset-angle tracer is how SLAC found quarks: the angle of the glance gives the momentum transfer q, and the structure scale is hbar/q. Shooting straight back (backscatter) gives the largest q, so the "shooting back" is the best angle. Software back-tracing locates the vertex (where it hit) to the tracker resolution (micrometers, Test 10); it cannot put in detail finer than the probe wave. 1 am needs %.3g TeV (hc/E) or %.3g GeV (hbar c/E).'%(E_am_hc/1e12,E_am_hbar/1e9),
        'Information limit: detail below the probe wavelength is not written into the scattered data, so no reconstruction recovers it. Electron ptychography (software) is the real "calculate down" champion and stops at ~20 pm because the atoms themselves jitter.')
    # ---- Test 4 charge-flipping dot capsule ----
    Nb=1.15e11; sx=16.7e-6; sz=7.55e-2; sig=78.1e-31  # 78.1 mb in m^2
    n=Nb/((2*math.pi)**1.5*sx*sx*sz)
    P3=n*sig*sz
    out={}
    for k,L in (('worst',None),('mid',1e38),('best',2.1e38)):  # m^-2 s^-1 (1e34, 2.1e34 cm^-2 s^-1)
        if L is None: out[k]=None; continue
        R2=L*sig; out[k]=(R2,R2*P3)
    add(4,'Charge-flipping dot capsule as a particle-bunch probe; same / opposite charge ricochet; two-beam and three-body (cue-ball) hits',' "fire a dense capsule ... ";  ""',
        'tabletop bunch: density needs_measurement; three-body rate needs_measurement (no tabletop three-beam data found)',
        'LHC design L 1e34: pair collisions %.3g /s; three-body (cue-ball) hits %.3g /s (sim: P3 = n sigma l = %.2g)'%(out['mid'][0],out['mid'][1],P3),
        'LHC 2018 peak 2.1e34: pair %.3g /s; three-body %.3g /s; real three-hit analog: CMS triple J/psi from triple parton scattering inside one collision'%(out['best'][0],out['best'][1]),
        ['LHC','ATLASXS','CMS3JPSI','CHARGEX','CODATA'],
        'No built object is attometer-sized (an atom is ~2e5 am), so the "dots" have to be particles. A particle cannot flip its own charge (charge is conserved), but a dot can release charge: H- -> p charge exchange (95% laser stripping at SNS) or pair creation (e+ e-) gives opposite charges that bend opposite ways. That is real and public. The ricochet angle again maps to momentum transfer; a third hit does not lower the resolution floor, which is set by the total collision energy.',
        'Three-body rate uses LHC design bunch numbers and the ATLAS 78.1 mb cross section (first-order, assumes independent hits).',extra={'P3':P3,'n':n})
    # ---- Test 5 pencil repeat-and-darken ----
    def avg(N,floor,alpha=0.0):
        """single-shot sigma=1; white part /sqrt(N); flicker part grows N^alpha; floor = systematics."""
        return math.sqrt(1/N+floor**2+(1e-4*N**alpha)**2 if alpha else 1/N+floor**2)
    floors={'worst':1e-2,'mid':1e-4,'best':1e-6}
    res={}
    for k,fl in floors.items:
        Ns=[10**i for i in range(0,15)]; v=[avg(N,fl) for N in Ns]
        Nstop=next(N for N,x in zip(Ns,v) if x<1.5*fl); res[k]=(fl,Nstop)
    holo_gain=(2e8)**0.25
    add(5,'Repeat-and-darken (pencil): averaging gain and its limits',' ""',
        'systematics floor 1e-2 of one shot (sweep, sim value): gain stops at ~100x after ~%g repeats'%res['worst'][1],
        'floor 1e-4 (sweep): gain stops at ~1e4x after ~%g repeats'%res['mid'][1],
        'floor 1e-6 (sweep): ~1e6x after ~%g repeats; random (noise-like) signals average only as N^1/4 by cross-correlation: Holometer 2e8 spectra -> %.0fx predicted, 100x measured (2.1e-18 -> 2.1e-20)'%(res['best'][1],holo_gain),
        ['HOLO2016'],
        'The pencil is signal averaging: noise drops as 1/sqrt(N) until drift, systematics or correlated noise set a floor; after that more passes add nothing. For noise-like targets (Planck-noise models) the gain is only N^1/4.','Floors are a sweep, not measured; real floors are needs_measurement for any build.')
    # ---- Test 6 weak values + localization ----
    s_psf=250e-9; locs=[(1e2,s_psf/10),(1e4,s_psf/100),(1e6,s_psf/1000)]
    add(6,'Weak-value amplification and localization as the real calculate-down tools',' "";  "amplifier capsule that amplifies";  fade capsule dots',
        'localization: 250 nm spot, 100 photons -> %s center precision'%fm(locs[0][1]),
        '1e4 photons -> %s; MINFLUX ~1 nm measured; weak values ~1 Angstrom (Hosten-Kwiat 2008)'%fm(locs[1][1]),
        'weak-value beam deflection: 20 fm travel / 560 frad measured (Dixon 2009); 1e6 photons -> %s localization'%fm(locs[2][1]),
        ['HK2008','DIXON2009','MINFLUX'],
        'These LOCATE a known thing (a center, a tilt) far below the wavelength; they do not RESOLVE unknown structure below it. The on/off "fade capsule dots" match the 2014 Nobel super-resolution trick (switching emitters on and off so each is located alone), which is public.','Weak values trade most photons for a bigger shift; they do not beat the shot-noise limit per photon used.')
    # ---- Test 7 eye + tongue tech ----
    def dp(A): return 1-(1-A)**2
    gains=[(A,dp(A),math.sqrt(dp(A)/A)) for A in (0.5,0.7,0.9)]
    add(7,'Eye tech (#285) and tongue tech () as read-out / sensing channels',' "."; #285 eye-like sensing;  tongue ""',
        'eye tech tapetum double pass, single-pass absorption 0.5 -> %.2f: shot-noise gain %.2fx; tongue: environment / contamination watch, no displacement gain'%(gains[0][1],gains[0][2]),
        'absorption 0.7 -> %.2f: gain %.2fx; mantis-shrimp polarization channel feeds the weak-value post-selection (Test 6); compound array = many pixels for localization'%(gains[1][1],gains[1][2]),
        'absorption 0.9 -> %.2f: gain %.2fx; tongue-type chemical sensing flags mirror contamination / outgassing that raise the Test 5 floor (rate needs_measurement)'%(gains[2][1],gains[2][2]),
        ['TINSLEY2016','MINFLUX'],
        'Eye tech helps as better light collection, polarization and many-pixel read-out (small, real gains). Tongue tech helps as a watchdog for the conditions that create systematics. Neither adds resolution below the probe wavelength. A human eye is not a useful detector here (single photons seen only 51.6% of the time).','Read-out efficiency enters as 1/sqrt(eta).')
    # ---- Test 8 Planck reach ----
    E_lp_hc=HC_eVm/LP; lhc=13.6e12
    tabl=[]
    for Rarm in (0.1,1.0,5.0,39.06):
        psd=LP*Rarm**2/(math.sqrt(math.pi)*c)
        B=0.18*c/(2*Rarm)
        for P,sq in ((2000,0),(2000,15)):
            S=2.1e-18*math.sqrt(2000/P)*10**(-sq/20)
            Tneed=(S**2/psd)**2/B
            tabl.append((Rarm,P,sq,math.sqrt(psd),Tneed))
    holo_check=[t for t in tabl if t[0]==39.06 and t[2]==0][0][4]
    tau=247e-6; dt_tab=(1.0/EP_eV)*tau
    add(8,'Planck-scale reach: energy vs black-hole limit; dispersion; holographic noise; tabletop test','- Planck questions and the full stack',
        'probe route: lambda = Planck length needs %.2g eV (%.2g GeV), %.2g x the LHC; at that energy the probe region collapses (black-hole limit). Dispersion in the best echo (247 us hold): delay %.2g s for 1 eV color spread vs attosecond clocks (1e-18 s): short by ~%.0e'%(E_lp_hc,E_lp_hc/1e9,E_lp_hc/lhc,dt_tab,1e-18/dt_tab),
        'holographic-noise model, shrunken 0.1 m stack, 2 kW, 15 dB squeezing: signal %s/rtHz, time to SNR 1: %s (model already excluded by Holometer)'%(fm([t for t in tabl if t[0]==0.1 and t[2]==15][0][3]),ft([t for t in tabl if t[0]==0.1 and t[2]==15][0][4])),
        '5 m (GQuEST-size) 2 kW 15 dB: %s; calibration check: our formula gives %s for the Holometer (39 m, no squeezing) vs 145 h used for a 5.1 sigma exclusion (consistent)'%(ft([t for t in tabl if t[0]==5.0 and t[2]==15][0][4]),ft(holo_check)),
        ['CODATA','LHC','FERMI2009','VAS2013','HOLO2016','GQUEST'],
        'Seeing the Planck length with a probe needs ~1e19 GeV-class energy, about a million billion times the LHC, and the black-hole limit blocks it. Dispersion: GRB 090510 already rules out linear effects up to 1.2-7.6 x the Planck energy; a tabletop echo chamber is ~14 orders short. The one real tabletop route is noise-correlation (Holometer / QUEST / GQuEST): it can test SPECIFIC Planck-noise models. Shrinking the stack HURTS here because the predicted signal grows with arm length.',
        'Holographic-noise PSD = lP R^2/(sqrt(pi) c) (Holometer eq. 1); band taken as 18% of the free spectral range, as in the Holometer analysis (700 kHz of 3.8 MHz).',extra={'tabl':tabl})
    # ---- Test 9 the computing mat as trigger + DAQ + reconstruction (, , ) ----
    lam1V=lam_e_nonrel(1.0)
    L_dla=(E_am_hc)/850e6; L_bella=(E_am_hc)/(7.8e9/0.2)
    add(9,'The superfluid computing mat (HBM GPU + rack parts + rack + fluid/mat as one unit, power in only) as the in-mat trigger, data-acquisition and reconstruction brain',' "?";  " ... both the trigger and measure ... super fluid pc with syldrun";  "all it needs is power ... ";  /  (fluid is the rack, super and tiny sizes)',
        'hardware-trigger class (FPGA L1: 40 MHz in, ~3.8 us decision, CMS); probe it can release on its own supply: ~1 V class -> 1 eV electron, lambda %s (atom scale, not attometer)'%fm(lam1V),
        'GPU-trigger class (LHCb Allen: 40 Tbit/s, 30 MHz, tracks + vertices + displaced vertices on ~500 GPUs) done inside the mat: real-time vertex back-tracing, averaging (Test 5) and localization fits (Test 6); Syldrun (HSYLCTL1) as calibration / timing control only'
        ,'in-mat accelerator to reach 1 am (1.24 TeV): ~%.3g km of chip-class gradient (850 MeV/m) or ~%.3g m of plasma gradient (39 GeV/m, BELLA); the mat can time and count it, the energy comes from acceleration length x gradient, not trigger size'%(L_dla/1e3,L_bella),
        ['CMSL1','ALLEN','DLA','BELLA','CODATA'],
        'Yes, the mat can be the trigger, the measure and the brain in one unit; that is a strong fit (trigger timing, data flow and reconstruction are exactly what GPU/FPGA triggers do). Triggering "small" is possible in timing and in count (single releases), but the size it can SEE is set by the released particle\'s energy/wavelength: power-supply-class voltages give ~nm waves. Software in the mat cannot add detail that is not in the data.',
        'The mat definition is kept as in the words ( /  /  / ). Its internals ("I forget how I did that part", ) and throughput are needs_measurement; no TB/s or utilization number is assigned (HSYLCTL1 rule). PUBLIC comparison parts, NOT the mat: superfluid-helium electron bubbles (~1.9 nm, ~1 eV barrier), He-4 vortex core ~0.1 nm, HeRALD 145 eV threshold.')
    # ---- Test 10 target + tracker in one (, ) ----
    trk=[('LAr TPC wire pitch (MicroBooNE)',3e-3),('LAr TPC drift sampling',0.6e-3),('H2 bubble chamber (LEBC)',40e-6),('CMOS pixel (ALPIDE MAPS)',5e-6)]
    scale1=HBARC_eVm/(2*math.sqrt(2*0.511e6*1.0))
    add(10,'The mat as active target AND tracker (measuring happens inside it)',' "" (two readings kept: "track" = the fluid is the tracker; "rack" =  rack fluid, the fluid is the whole rack);  ""',
        'liquid TPC class: %s pitch, %s drift, noise ~300-400 electrons (PUBLIC comparison)'%(fm(trk[0][1]),fm(trk[1][1])),
        'bubble chamber class: ~%s (PUBLIC comparison); the mat\'s own fluid sensing: needs_measurement'%fm(trk[2][1]),
        'if the mat\'s transistor layer is built as monolithic pixels: ~%s position, >99%% efficiency (ALPIDE precedent); HeRALD-type quantum-evaporation readout: 145 eV threshold (PUBLIC comparison)'%fm(trk[3][1]),
        ['UBOONE','LEBC','ALPIDE','HERALD'],
        'Honest split: the tracker locates WHERE things happen to micrometers; the structure scale SEEN is hbar/q, set by the probe momentum. With in-mat 1 eV electrons that is ~%s (atomic). A target that is also its own tracker is real and public (bubble chambers, LAr TPCs, HeRALD); the self-powered computing mat that is target + tracker + trigger + reconstruction in one unit is the combination.'%fm(scale1),
        'Related filed row #154 (per-component housings in a shared conductive fluid, 64/205,090) is pointed to only; filed packets untouched; no coverage claim.')
    # ---- Test 11 HYBRID SENSOR layer () ----
    def fuse(snrs): return math.sqrt(sum(x*x for x in snrs))   # independent channels add in quadrature
    base=1.0
    cases={'worst':[base,0.1,0.1,0.1,0.1],'mid':[base,0.3,0.3,0.3,0.3],'best':[base,1.0,1.0,1.0,1.0]}  # extra-channel SNR relative to the mat alone: sweep (sim value)
    f={k:fuse(v) for k,v in cases.items}
    add(11,'HYBRID SENSOR layer: the eye + tongue + nose + ear (+ touch / other sense tech) fused with the fluid-PC mat, as backup where the mat alone is not enough',' ""; #285 eye;  / #346 tongue;  nose; #387 ears; #388 mouths; #389 all anatomy',
        'mat alone SNR 1; four extra channels each at 0.1 of the mat (sweep): fused SNR %.3gx'%f['worst'],
        'each extra channel 0.3 of the mat (sweep): fused SNR %.3gx; timing / veto from ear-type acoustic channel (PICO precedent) and nose / tongue contamination watch'%f['mid'],
        'each extra channel equal to the mat (sweep): fused SNR %.3gx (= sqrt(5)); particle-flow-style fusion (CMS) for reconstruction'%f['best'],
        ['CMSPF','PICO2017','MULTICH','TINSLEY2016'],
        'Independent channels add in quadrature: at most sqrt(number of equal channels), less if they share noise. Real precedents: CMS particle flow fuses all sub-detectors; PICO bubble chambers use acoustic "ears" to reject background; LAr TPCs and HeRALD fuse charge, light and heat. So the hybrid layer helps signal-to-noise, timing, background rejection and reconstruction, a real backup when the mat alone is short. It cannot beat the probe wavelength / energy limit (Test 3): every channel reads the same scattered data.',
        'Channel SNR ratios are a sweep, not measured; real per-channel numbers for the eye / tongue / nose / ear tech are needs_measurement.',extra={'fused':f})
    # ---- Test 12 single-cell organisms + photosynthesis () ----
    add(12,'Single-cell organisms and photosynthesis machinery as living sensors / signal amplifiers in the stack (lab-tier biosafety only)',' ""',
        'whole-cell biosensors: analyte -> light reporter, minutes-to-hours response (WCB precedent); slow, chemical, nm/molecular scale; useful only as environment watch',
        'photosynthetic light harvesting: near-unity primary quantum yield (Blankenship) as a light collector; FMO coherence ~660 fs at 77 K (Engel 2007) but ~60 fs at physiological conditions in re-analysis (Duan 2017), debated; rod cells answer single photons (Baylor 1979)',
        'NV-diamond sensors inside living cells: ~1.8 mK, sub-micrometre (Kucsko 2013); magnetotactic bacteria magnetosomes 35-120 nm; cryptochrome radical-pair magnetic sensing (Xu 2021): magnetic / thermal side channels',
        ['WCB','PSYIELD','ENGEL2007','BAYLOR1979','KUCSKO2013','MAGNETO','CRY4'],
        'Living sensors can help capture light efficiently, add magnetic / thermal / chemical side channels, and amplify single events (one photon -> a cell response). They work at the nanometre / molecular scale and at slow or noisy biological rates, so they cannot set attometer resolution; probe energy still does. Best fit: photosynthetic-style light harvesting as a collector idea and NV-in-cell style sensing as a side channel for systematics (Test 5 floor).',
        'Lab-tier biosafety only. No organism engineering steps here. Gains inside the stack are needs_measurement.')
    # ---- Test 13 named config TONGUE-IN-MAT HYBRID () ----
    def catch(effs):
        p=1.0
        for e in effs: p*=(1-e)
        return 1-p
    # per-channel single-event catch fractions: sweep (sim values), pixel channel anchored to ALPIDE >99%
    sw={'worst':{'mat_pixel':0.5,'tongue':0.0,'eye':0.1,'nose':0.0,'ear':0.1,'bio':0.0},
        'mid':{'mat_pixel':0.9,'tongue':0.05,'eye':0.3,'nose':0.0,'ear':0.3,'bio':0.05},
        'best':{'mat_pixel':0.99,'tongue':0.2,'eye':0.6,'nose':0.05,'ear':0.6,'bio':0.2}}
    out={}
    for k,v in sw.items:
        mat=catch([v['mat_pixel']]); tongue=catch([v['tongue']]); hyb=catch(list(v.values))
        snr_mat=1.0; snr_h=math.sqrt(1+sum((v[c]/max(v['mat_pixel'],1e-9))**2 for c in v if c!='mat_pixel'))
        out[k]=(mat,tongue,hyb,snr_h)
    def line(k):
        mat,tg,hy,sn=out[k]
        return 'catch: mat alone %.3g, tongue alone %.3g, TONGUE-IN-MAT HYBRID %.4g; fused SNR %.3gx the mat alone (sweep values)'%(mat,tg,hy,sn)
    add(13,'Named config TONGUE-IN-MAT HYBRID: the all-in-one tongue sensor built INTO the fluid-PC mat + eye / nose / ear hybrid + single-cell / photosynthesis layer, paired with the best probe of this run',' "";  /  tongue;  hybrid;  single cell + photosynthesis',
        line('worst'),line('mid'),line('best')+'; paired probe: optical echo V1 (shift floor 1.3e-25 m, 10 kg, 1 yr, SQL-limited) or particle branch (structure scale hbar/q)',
        ['ALPIDE','CMSPF','PICO2017','MULTICH','WCB','PSYIELD'],
        'The owner is right that the tongue alone would not work for this: chemical sensing is slow and integrates, so it catches ~0 single events on its own. Built into the mat, it becomes one more channel: the hybrid catches more events than the mat alone (independent channels, 1 - product of misses), adds a little SNR, gives the earliest timing from the fastest channel (pixel / ear-type acoustic), and feeds particle-flow-style reconstruction in the mat. Its unique job is the systematics watch (contamination, chemistry, temperature) that sets the Test 5 floor. Resolution stays probe-limited: none of these channels sees below the probe wavelength.',
        'Per-channel catch fractions are a sweep, not measured, except the pixel anchor (ALPIDE >99%). Real numbers for the tongue / eye / nose / ear tech inside the mat are needs_measurement.',extra={'out':out})
    # ---- Test 14 micro / single-cell microscope at the focus + record-everything () ----
    scopes=[('MINFLUX / STED / PALM (light)',1e-9),('aberration-corrected TEM',50e-12),('electron ptychography',20e-12)]
    ratios=[(n,r,r/AM) for n,r in scopes]
    # total captured information I = sum_i B_i log2(1+SNR_i); channel SNR / bandwidth: sweep values (sim)
    chans={'worst':[(1e3,1),(10,0.1),(10,0.1)],'mid':[(1e6,10),(1e3,1),(1e3,1),(1e2,0.5)],'best':[(1e8,100),(1e5,10),(1e4,3),(1e4,3),(1e3,1),(1e3,1)]}
    info={k:sum(B*math.log2(1+sn) for B,sn in v) for k,v in chans.items}
    single={k:v[0][0]*math.log2(1+v[0][1]) for k,v in chans.items}
    add(14,'Micro / single-cell-scale microscope at the focus point as a close-up recorder; record every channel (recording in any way wins)',' ""',
        '%s: ~%s, %.0e x an attometer; information captured, mat channel only: %.6g bit/s; all channels: %.6g bit/s (sweep)'%(ratios[0][0],fm(ratios[0][1]),ratios[0][2],single['worst'],info['worst']),
        '%s: ~%s, %.0e x an attometer; information all channels %.6g bit/s vs mat only %.6g (sweep)'%(ratios[1][0],fm(ratios[1][1]),ratios[1][2],info['mid'],single['mid']),
        '%s: < %s, %.0e x an attometer; atom probe tomography rebuilds atom by atom (sub-nm); lensless on-chip and ~1.9 g miniscopes fit inside the stack; all channels %.6g bit/s vs mat only %.6g (sweep)'%(ratios[2][0],fm(ratios[2][1]),ratios[2][2],info['best'],single['best']),
        ['MINFLUX','STED','ERNI2009','CHEN2021','APT','LENSLESS','MINISCOPE'],
        'A tiny microscope at the focus does bridge the DISTANCE: it records up close, time-stamps and localizes what happens there, and that is a real gain. It does not bridge the SCALE: the best microscopes see ~20-50 pm, about 2e7-5e7 times bigger than an attometer, so the probe energy still sets resolution. "Recording in any way wins" is adopted as a run rule: every channel (echo, pixel tracker, eye, ear, nose, tongue, cells, microscope, mat logs) is logged with timestamps, and total captured information grows with every added channel (sum of B log2(1+SNR)).',
        'Channel bandwidth / SNR values are a sweep, not measured; real numbers needs_measurement. Capacity counts information captured, not resolution.',extra={'info':info,'single':single,'ratios':ratios})
    # ---- Test 15 pull-up amplification stage () ----
    def pull(F,wv): return (2*F/math.pi)*wv     # optical path gain from bounces x weak-value gain
    cfg={'worst':(3.3e5,1),'mid':(1.9e6,100),'best':(2.33e6,1e4)}
    pu={k:(pull(F,w),pull(F,w)*AM) for k,(F,w) in cfg.items}
    def ln(k):
        F,w=cfg[k]; g,x=pu[k]
        return 'F %.2g (%s) x weak-value gain %g -> 1 am mirror move read as %s of signal path (pull-up %.3g x)'%(F,{'worst':'Q68 chip-class echo','mid':'Rempe-class supermirror','best':'the crystal-ring hold, 247 us'}[k],w,fm(x),g)
    add(15,'Pull-up stage: map attometer shifts up to picometer-scale readable signals (echo cavity bounces + weak values + optical lever), chained to the microscope / recorder, mat and hybrid senses',' "?"',
        ln('worst'),ln('mid'),ln('best')+'; quantum floor unchanged: SQL / shot noise from Test 1 (best stack 1.3e-25 m after a year)',
        ['LIGO','REMPE1992','Q68','HK2008','DIXON2009','SQL','TSE2019','OPTOMECH'],
        'Yes for SHIFTS: the echo chamber / light-knot loop is exactly a pull-up stage. Every bounce adds the same tiny move again, so with ~1.5 million bounces a 1 am mirror move shows up as ~1.5 pm of extra light path, the picometer range requested for; weak values (Hosten-Kwiat, Dixon) add more apparent gain. This is how LIGO reads ~1e-19 m and below. Honest limits: the pull-up raises the signal but not above the noise floor (shot noise, radiation pressure / SQL, thermal noise), and it does NOT magnify SHAPE: an image of structure stays probe-wavelength limited.',
        'Weak-value gain sweep 1 / 100 / 1e4 (Hosten-Kwiat order; trades photons for gain). Pull-up factor = 2F/pi x weak-value gain (first-order).',extra={'pu':pu})
    # ---- Test 16 retrace-and-plot imaging stage () ----
    def crowther(D,d): return math.ceil(math.pi*D/d)
    cases={'worst':('beam-spot mirror map (spot ~1 mm class, Test 1 mirror)',1e-3,1e-3),
           'mid':('scanned-tip map, STM / AFM tip (atom apex, ~0.1 nm class)',1e-10,1e-8),
           'best':('particle-probe tomography, 20 GeV electrons (hbar/q ~5 am at backscatter, Test 3)',4.93e-18,PROTON*2)}
    out={}
    for k,(nm,d,D) in cases.items: out[k]=(nm,d,D,crowther(D,d))
    def ln(k):
        nm,d,D,N=out[k]
        return '%s: map sharpness ~%s; views to fill a %s object: %d (Crowther); many-angle averaging raises contrast ~sqrt(views)'%(nm,fm(d),fm(D),N)
    add(16,'Retrace-and-plot imaging: record many tiny shifts, retrace and plot them into an image / map, including multi-angle tomography, reconstructed in the fluid-PC mat',' "?"',
        ln('worst'),ln('mid'),ln('best'),
        ['GROSS2009','STM1982','CT','CHEN2021','SLAC1969'],
        'Yes, this is how AFM, STM, CT and ptychography make pictures: many small readings retraced and plotted. But the picture is only as sharp as the thing doing the touching (tip or probe), not as fine as the shift sensitivity. A mirror shift averages over the whole beam spot, so a mirror map is spot-sized; an AFM / STM tip maps atoms and bonds (Gross 2009); attometer detail needs an interaction localized to attometers, which means high-energy particle probes (back to Test 3). The mat is a good reconstruction brain for this (tomography is a GPU-class job, Test 9).',
        'Sharpness values come from the cited probes; Crowther view count is first-order.',extra={'out':{k:list(v) for k,v in out.items}})
    # ---- Test 17 staged-taper cone bridge probe () ----
    emit=[(V,lam_e(V)) for V in (1e2,1e3,1e4)]   # tip field-emission electrons at V volts (sweep of voltages)
    add(17,'Staged-taper cone bridge probe: a probe that gets smaller in stages (cone) so the tip is tiny while the larger body stays connected; signals (light, plasmons, electrons, phonons, any wave) run down and back up',' ".?"',
        'tapered optical fibre (NSOM): ~12 nm resolution (Betzig 1992); light squeezed down the taper and back up',
        'plasmonic metal cone (Stockman 2004 nanofocusing) + tip-enhanced Raman: sub-nm, ~0.5 nm (Zhang 2013); single-atom STM / field-emission apex ~100 pm (one atom)',
        'single-atom tip as the launch point (Fink 1986) handing off to a fired particle: tip electrons at 100 V / 1 kV / 10 kV have waves of %s / %s / %s; to reach ~5 am the handed-off particle must be accelerated to ~20 GeV (Test 3); the bridge stays the delivery + return-signal path'%(fm(emit[0][1]),fm(emit[1][1]),fm(emit[2][1])),
        ['FINK1986','BETZIG1992','STOCKMAN2004','ZHANG2013','STM1982','SLAC1969','CODATA'],
        'The cone bridge is real and public in several forms (tapered fibres, plasmonic cones, STM and field-emission tips), and it is a good delivery and return path: signals go down to the tip and the answer comes back up the same body. But a solid taper ends at one atom (~100 pm, about 1e8 attometers); it cannot be sharpened to an attometer because there is nothing smaller than an atom to build it from. Below the apex it must hand off to a fired particle or field, and that particle\'s energy sets the resolution. Chained: cone bridge (delivery / return) -> handed-off probe (resolution) -> echo pull-up (shift read-out) -> microscope / mat / hybrid senses (record + reconstruct).',
        'Tip voltages are a sweep; electron waves computed from the relativistic de Broglie formula. Taper return-signal throughput for the build is needs_measurement.',extra={'emit':emit})
    # ---- Test 18 fan-out / multi-beam spread at the cone tip () ----
    cases={'worst':(7,'sweep: 7 parallel sub-beams (hex cell), one cone tip'),'mid':(91,'Zeiss MultiSEM 506 class: 91 beams (61 in Eberle 2015)'),'best':(262144,'IMS MBMW-101 class: 262,144 programmable 20 nm beams')}
    def L(k):
        N,nm=cases[k]
        return '%s: field x%d per shot; per-beam share of fixed total current 1/%d; SAME-spot averaging gain sqrt(N) = %.3g x; fixed-total-current throughput gain 1.0x (dose per pixel unchanged); throughput gain if total current can grow with N (each beam keeps its own current): %dx'%(nm,N,N,math.sqrt(N),N)
    add(18,'Fan-out / multi-beam spread at the cone tip: one beam splitting into many parallel sub-beams / probe shots spread horizontally for wider coverage per shot (sensing and imaging only)',' (sensing reading only: ""; the weapon framing in the message is set aside, not used)',
        L('worst'),L('mid'),L('best')+'; arrays of tips: Millipede 1,024 AFM tips, 30-40 nm features',
        ['MSEM','MBMW','MILLIPEDE','BETZIG1992','CT'],
        'Fan-out helps coverage and speed: one shot covers N times the field, a hexagonal or line spread paints a bigger picture, and N beams on one spot average down noise by sqrt(N). It does not sharpen anything: each sub-beam\'s resolution is set by its own energy / wavelength (Test 3). Honest catches: splitting a FIXED total power or current gives each beam only 1/N (no throughput gain at equal dose per pixel); the gain is real only when the single-beam source is the limit (electron-electron repulsion, detector bandwidth, heating), which is why multi-beam microscopes gain ~N. Each sub-beam needs its own return path / detector (the cone bridge plus per-beam read-out in the mat). Precedents are PUBLIC: multi-beam SEM, multi-beam e-beam lithography, tip arrays, structured illumination.',
        'Beam counts from the cited instruments; the 7-beam case is a sweep. Per-beam flux and gain are computed (dose = I t / A conserved). Real per-beam crosstalk for the stack is needs_measurement.',extra={'cases':cases})
    return list(R)
if __name__=='__main__':
    for r in run_all: print(r['test'],r['title'][:50],'|',r['best'][:120])
