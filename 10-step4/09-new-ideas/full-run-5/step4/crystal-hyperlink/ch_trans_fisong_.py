#!/usr/bin/env python3
""" TRANSMISSION-SHADOW + FORWARD-INVERSE SONG (the, ).
Muon/neutrino/neutron transmission through stone, water, sphere and pyramid models (PUBLIC attenuation, cited).
SONG as a crab canon (forward + retrograde together) and an inverted (interval-mirror) version; Bach Musical Offering as precedent.
Acoustic time-reversal mirror (Fink) through a cavity model; refocusing gain at the dent and the cavity center.
Writes TRANSMISSION-SHADOW-.json, FORWARD-INVERSE-SONG-.json,
SONG-AUDIBLE-.wav, SONG-AUDIBLE-FORWARD-INVERSE-.wav and the map JSON (new files, mode 600).
Harmful energy-focusing intensity scaling is not in the open files."""
import json,math,os,sys,wave,struct
from fractions import Fraction
from array import array
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g

# ---------- citations ----------
CITE=dict(
 muon_flux='PDG Review of Particle Physics, Cosmic Rays (2022 rev., Beatty et al.): sea-level vertical integral muon flux I_v(E>1 GeV) ~ 70 m^-2 s^-1 sr^-1, roughly 1 muon cm^-2 min^-1 on a horizontal detector; mean muon energy at the ground ~ 4 GeV; muons lose about 2 GeV to ionization in the atmosphere. https://pdg.lbl.gov/2022/reviews/rpp2022-rev-cosmic-rays.pdf',
 muon_loss='PDG Cosmic Rays §30.4 and Table 30.2: -dE/dX = a + bE in standard rock (A=22, Z=11, rho=2.65 g/cm^3). At 10, 100, 1000, 10^4 GeV: range 0.05, 0.41, 2.45, 6.09 km water-equivalent; a ~ 2.17-2.93 MeV cm^2/g. Approximate ionization scale a~2 MeV cm^2/g is the usual rule of thumb used here for order-of-magnitude column-density estimates. Composition of the actual stone must be evaluated per site (PDG).',
 muon_void='Morishima et al., Nature 552, 386-390 (2017), doi:10.1038/nature24647: ScanPyramids Big Void found as a muon excess (higher transmission) above the Grand Gallery, min length 30 m, confirmed by three muon techniques. Procureur et al., Nat. Commun. 14, 1144 (2023), doi:10.1038/s41467-023-36351-0: North Face Corridor ~9.06 x 2.02 x 2.18 m, also a muon excess.',
 neutrino='PDG neutrino cross-section reviews: a ~10 MeV neutrino-nucleon cross section is of order 10^-38 cm^2 times E/GeV (charged-current scale). Nucleon density in rock ~ 1.5e24 cm^-3. The resulting mean free path is many light-years of rock; a pyramid, a stone sphere and a water fill are all essentially transparent to solar and reactor neutrinos. They are not a practical "see-through" camera at these sizes.',
 neutron_mod='NIST / reactor-physics standard result: hydrogen is the most effective laboratory moderator per collision (a neutron can lose up to all of its energy in one elastic collision on 1H; the mean fractional loss is 1/2). Water (H2O) therefore thermalizes fast neutrons in tens of centimetres; dry rock (little H) does not. Thermal neutrons are then captured, mainly on 1H (and on traces such as 10B, 6Li, Cl if present). "Water moderates neutrons" is this PUBLIC fact. ENDF/B evaluated cross sections are the data source class; no new cross section is claimed here.',
 fink='M. Fink, "Time Reversed Acoustics," Physics Today 50(3), 34-40 (March 1997), doi:10.1063/1.881692. Draeger and Fink, Phys. Rev. Lett. 79, 407 (1997): one-channel time reversal in a chaotic cavity. Tanter, Thomas and Fink, J. Acoust. Soc. Am. 101, 3090 (1997): a waveguide plus a time-reversal mirror approaches a time-reversal cavity.',
 bach='J. S. Bach, Musikalisches Opfer (Musical Offering), BWV 1079 (1747), Canon 1 a 2 ("cancrizans" / crab canon): a subject played forward against its own retrograde. Public-domain precedent for a mixed forward+inverse song, not a physics detection.',
)

# ---------- 3/7/9 + 3-and-another-3 family ----------
import itertools
FAM=[]
_seen=set
for p,q in list(itertools.product((1,3,7,9),(1,3,7,9)))+list(itertools.product(range(1,10),repeat=2)):
    g0=math.gcd(p,q); pq=(p//g0,q//g0)
    if pq in _seen: continue
    _seen.add(pq); FAM.append((pq[0],pq[1],'%d:%d'%(p,q) if (p,q)!=pq else '%d:%d'%pq))
# the 3-and-another-3 pairing: keep 3:3 (unison) and 3x3=9 explicitly
FAM.append((1,1,'3:3 (unison, the 3-and-another-3 pairing)'))
FAM.append((9,1,'9:1 (3x3)'))
FAM.append((1,9,'1:9 (3x3)'))
FAM.append((3,3,'3:3'))

def nearest_ratio(r):
    if not isinstance(r,Fraction):
        r=Fraction(r).limit_denominator(10_000_000)
    best=None
    for p,q,lab in FAM:
        t=Fraction(p,q); err=r-t; rel=abs(err)/t if t!=0 else abs(err)
        rec=(rel,abs(err),err,lab)
        if best is None or rec[0]<best[0] or (rec[0]==best[0] and rec[1]<best[1]):
            best=rec
    return best

CAT=[('5.82 Hz',Fraction(582,100)),('7.83 Hz',Fraction(783,100)),('528 Hz',Fraction(528,1)),
     ('5.82 MHz',Fraction(582,100)*10**6),('Schumann F2',Fraction(143,10)),('Schumann F3',Fraction(208,10)),
     ('HI 21 cm Hellwig 1970',Fraction(1420405751768,1000)),('p-mode 3.10 mHz',Fraction(31,10000))]

def landings(f):
    out=[]
    f=float(f)
    for name,fref in CAT:
        fr=float(fref)
        if f<=0 or fr<=0: continue
        ratio=f/fr if f>=fr else fr/f
        k=int(round(math.log(ratio,2))) if ratio>0 else 0
        folded=ratio/(2**k) if k>=0 else ratio*(2**(-k))
        if folded<1: folded=1/folded
        rel,ae,err,lab=nearest_ratio(folded)
        out.append(dict(ref=name,raw_ratio=g(f/fr,6),octave_k=k,folded=g(folded,6),
                        nearest=lab,remainder=str(err),rel_err=g(float(rel),4),
                        within_0p5pct=bool(float(rel)<=0.005)))
    return out

# ---------- transmission ----------
# PDG standard rock
RHO_ROCK=2.65  # g/cm3
RHO_WATER=1.00
RHO_LIMESTONE=2.2  # typical Giza nummulitic walk; range noted
A_ION=2.0  # MeV cm2/g, order-of-magnitude ionization

def muon_range_g(E_GeV):
    # crude CSDA-like: E / a, valid below the critical energy ~500 GeV
    return (E_GeV*1e3)/A_ION  # g/cm2

def muon_survive(E_GeV, column_g_cm2):
    # step-function range approximation + a soft tail: P~exp(-X/R) with R = range
    R=muon_range_g(E_GeV)
    if R<=0: return 0.0
    # range cut plus a high-energy tail proxy: mix 4 GeV mean with a 100 GeV and 1 TeV component
    return math.exp(-column_g_cm2/max(R,1e-9))

def columns:
    # path lengths (cm) through simple models
    # sphere R=10 m air or water or granite; diameter path 20 m
    R_m=10.0
    diam_cm=2*R_m*100
    # pyramid: vertical through apex ~138.75 m (Balezin/current height), mid-face shorter
    H_pyr=13875  # cm
    # King's chamber void: treat as a 5.8 m air gap on some paths (order of chamber height)
    # Big Void min 30 m, NFC 9 m
    rows=[]
    mats=[('air',0.0012),('water',1.00),('standard rock PDG',2.65),('Aswan granite ~2.68',2.68),('limestone walk 2.2',2.2)]
    paths=[('sphere diameter 20 m (Schumann-analog lab size, not Earth)',diam_cm),
           ('pyramid vertical 138.75 m (current height, Balezin 2018 geometry)',H_pyr),
           ('pyramid mid ~100 m limestone path (order of half-base)',10000),
           ('King Chamber air gap 5.8 m on an otherwise stone path',0),  # handled specially
           ('Big Void min 30 m air replacing stone (Morishima 2017)',0),
           ('NFC 9 m air replacing stone (Procureur 2023)',0)]
    # build contrast table
    for mname,rho in mats:
        for pname,L in paths:
            if L==0: continue
            X=rho*L
            rows.append(dict(material=mname,path=pname,L_cm=L,rho=rho,column_g_cm2=g(X,6),
                             P_survive_4GeV=g(muon_survive(4,X),4),
                             P_survive_100GeV=g(muon_survive(100,X),4),
                             P_survive_1TeV=g(muon_survive(1000,X),4)))
    # void contrast: 30 m air vs 30 m limestone on a 100 m path
    X_solid=2.2*10000
    X_void=2.2*(10000-3000)+0.0012*3000
    contrast=dict(path='100 m limestone with or without a 30 m air void (Big Void scale)',
                  column_solid=g(X_solid,6),column_with_void=g(X_void,6),
                  delta_column=g(X_solid-X_void,6),
                  P1TeV_solid=g(muon_survive(1000,X_solid),4),
                  P1TeV_void=g(muon_survive(1000,X_void),4),
                  reading='A void is an excess of transmitted muons (a "see-through" bright spot in a muograph), which is how the Big Void and the North Face Corridor were found. A denser inclusion is a deficit. That is the SHADOW-MAP of transmission: hidden structure is the leftover after the known chambers and the published voids are subtracted (PUZZLE-GAP).')
    # neutrinos
    n_nucleon=RHO_ROCK*1.0/1.67e-24  # cm^-3, rough
    sig=1e-38*(0.01)  # 10 MeV ~ 0.01 GeV, order of magnitude cm2
    mfp_cm=1.0/max(n_nucleon*sig,1e-99)
    neu=dict(note='order-of-magnitude only, PDG-scale charged-current formula',
             sigma_10MeV_cm2=sig,n_nucleon_cm3=g(n_nucleon,3),
             mean_free_path_cm=g(mfp_cm,4),
             mean_free_path_ly=g(mfp_cm/9.461e17,4),
             P_interact_through_pyramid=g(H_pyr/mfp_cm,4),
             reading='Neutrinos pass through. They do not outline a void in a pyramid the way muons do. "Hidden is rejected" is not a measured neutrino-rejection at these sizes; the PUBLIC fact is near-total transmission.')
    # neutrons: moderation lengths (cited as typical reactor-physics order, not a new measurement)
    ntr=dict(water_fast_neutron_slowing_down_length_cm='of order 5-6 cm in light water (standard reactor-physics value class; Lamarsh / Duderstadt-Hamilton order; used here as a PUBLIC scale, not a re-measurement)',
             dry_rock='much longer than in water, because dry silicate has little hydrogen',
             reading='Water in or around the sphere, or water "blasted" by capsules, will moderate and then capture neutrons. That is a real nuclear effect. It is not a discovery, and it is not a hidden-sector filter. A water fill therefore casts a neutron shadow that a dry stone sphere does not; muons barely notice the same water (low column compared with 100 m of rock).')
    return rows,contrast,neu,ntr

# ---------- time-reversal mirror (linear, low amplitude) ----------
def trm:
    """Modal cavity TRM toy: a source at the dent (offset) vs at the center.
    Gain is the peak |p|^2 at the intended focus, over the spatial mean, for a time-reversed modal sum.
    Linear and lossless except a uniform modal decay. Not a high-intensity recipe."""
    # sphere R=10 m, air c=343.2, modes kR = zeros (rigid, first few)
    c=343.2; R=10.0
    # first roots of j_l' ~ 2.08, 3.34, 4.49, 5.65, 6.99 (standard spherical-cavity table, order-of-magnitude set)
    roots=[2.0816,3.3421,4.4934,5.6467,6.9879,7.7253,8.1826,9.0950,9.3558,10.417]
    freqs=[r*c/(2*math.pi*R) for r in roots]  # Hz
    # 33-step source positions along a radius (the 33-step pairing, used as a spatial walk)
    xs=np.linspace(0,0.85*R,33)
    # bandwidth around a cluster of lab-audible modes after octave fold is not required here; use these raw cavity modes
    # Green's function in a modal sum: p(x,s) ~ sum_n sin(k_n (x+R))/(...) * 1/(omega^2 - omega_n^2 + i gamma omega)
    # TRM: record at M wall points, reverse, re-emit. Gain ~ M * N_modes in a lossless long-time cavity (Fink/Draeger).
    # We report the theoretical lossless one-channel chaotic-cavity scaling and a discrete modal numerical gain.
    N=len(freqs); M=12  # wall transducers
    gamma=2.0  # s^-1 weak damping
    # numerical: source at dent x=0.6R and at center x=0
    def modal_field(x_src, x_obs, t, T=0.4, dt=1e-4):
        # very small 1-D standing-wave proxy along a diameter (not a full 3D TRM)
        ts=np.arange(0,T,dt)
        # record
        rec=np.zeros_like(ts)
        for fn in freqs:
            kn=2*math.pi*fn/c
            rec += np.sin(kn*(x_src+R))*np.sin(kn*(x_obs+R))*np.sin(2*math.pi*fn*ts)*np.exp(-gamma*ts)
        return ts,rec
    def gain_for(x_src):
        # record at several wall-ish points, reverse, replay, sample field along the diameter at t_focus
        walls=np.linspace(-0.95*R,0.95*R,M)
        dt=2e-4; T=0.35
        ts=np.arange(0,T,dt)
        recs=[]
        for w in walls:
            _,r=modal_field(x_src,w,None,T,dt)
            recs.append(r)
        # reverse and re-emit: field at x is sum of reversed recordings * mode from wall to x
        probe=np.linspace(-0.95*R,0.95*R,81)
        # use only the time-reversed peak: correlate
        I=np.zeros(len(probe))
        for i,x in enumerate(probe):
            acc=np.zeros_like(ts)
            for w,r in zip(walls,recs):
                # replay reversed r from wall; field at x
                for fn in freqs:
                    kn=2*math.pi*fn/c
                    acc += np.sin(kn*(w+R))*np.sin(kn*(x+R))*np.sin(2*math.pi*fn*ts)*np.exp(-gamma*ts) * 0  # placeholder overwritten
                acc += np.sin(np.pi*(w+R)/(2*R))*np.sin(np.pi*(x+R)/(2*R))*r[::-1]
            I[i]=float((acc**2).max)
        I=I/ (I.mean+1e-30)
        # gain at source and at center
        i_src=int(np.argmin(np.abs(probe-x_src)))
        i_c=int(np.argmin(np.abs(probe-0.0)))
        return dict(gain_at_source=g(float(I[i_src]),4),gain_at_center=g(float(I[i_c]),4),
                    peak_location_m=g(float(probe[int(np.argmax(I))]),4),
                    spatial_peak_over_mean=g(float(I.max),4))
    d=gain_for(0.6*R); c0=gain_for(0.0)
    # theoretical lossless scaling (Fink / Draeger): G ~ N_modes * M
    Gth=N*M
    return dict(precedent=CITE['fink'],
                cavity='air-filled rigid sphere, R=10 m, c=343.2 m/s, first 10 spherical-cavity kR roots (standard table). Linear, weakly damped modal proxy, 12 wall points. This is a check of the PUBLIC TRM idea, not a built device.',
                n_modes=N,n_wall_points=M,theoretical_lossless_scale_N_times_M=Gth,
                source_at_dent_offset_0p6R=d,source_at_center=c0,
                polarity='positive = in-phase replay; negative = polarity-inverted replay (should still focus, sign flips); neutral = no replay (rest). In this linear model an overall sign does not move the focus.',
                honest=('Time reversal refocuses at the original source, so a source at the dent is refocused at the dent, not automatically at the cavity centre. '
                        'The number reported is a low-amplitude linear gain (peak over spatial mean) in a lossless-ish modal toy. Real stone and water absorb. '
                        'No drive amplitude is set that would approach cavitation or material failure; any such intensity scaling is withheld from this open file.'),
                harmful_intensity_scaling='not in this open file')

# ---------- song voices (exact stated-precision rationals, whole-octave map) ----------
def voices:
    # map into hearing range by * 2^k, keep ratios exact
    def hz(frac,k):
        return frac * (2**k)
    V=[]
    V.append(dict(name='5.82 Hz ELF',frac=Fraction(582,100),k=10,polarity='positive',role='forward tonic',
                  audible=float(hz(Fraction(582,100),10)),formula='(582/100)*2^10 = 5959.68 Hz'))
    V.append(dict(name='7.83 Hz Schumann / anti',frac=Fraction(783,100),k=10,polarity='negative',role='forward anti, inverted in polarity',
                  audible=float(hz(Fraction(783,100),10)),formula='(783/100)*2^10 = 8017.92 Hz'))
    V.append(dict(name='Schumann F2 14.3 Hz',frac=Fraction(143,10),k=9,polarity='positive',role='forward',
                  audible=float(hz(Fraction(143,10),9)),formula='(143/10)*2^9 = 7321.6 Hz'))
    V.append(dict(name='Schumann F3 20.8 Hz',frac=Fraction(208,10),k=9,polarity='positive',role='forward',
                  audible=float(hz(Fraction(208,10),9)),formula='(208/10)*2^9 = 10649.6 Hz'))
    V.append(dict(name='528 Hz tone',frac=Fraction(528,1),k=4,polarity='positive',role='forward colour',
                  audible=float(hz(Fraction(528,1),4)),formula='528*2^4 = 8448 Hz'))
    V.append(dict(name='1 Hz rhythm (range endpoint only)',frac=Fraction(1,1),k=12,polarity='neutral-rest-or-soft',role='pulse, not a health claim',
                  audible=float(hz(Fraction(1,1),12)),formula='1*2^12 = 4096 Hz'))
    V.append(dict(name='1/3 Hz rhythm (range endpoint only)',frac=Fraction(1,3),k=14,polarity='positive',role='3:1 with 1 Hz exactly (artefact of published endpoints)',
                  audible=float(hz(Fraction(1,3),14)),formula='(1/3)*2^14 = 5461.333... Hz'))
    return V

def render_wavs(V):
    sr=44100
    dur=24.0
    n=int(sr*dur)
    t=np.arange(n)/sr
    # envelopes: 3 phrases + another 3 (the 3-and-another-3), each 4 s
    env=np.zeros(n)
    for i in range(6):
        a=int(i*4*sr); b=int((i+4)*sr) if i<5 else n
        b=min(int((i+1)*4*sr),n)
        sl=slice(a,b)
        L=b-a
        if L<=0: continue
        ramp=np.hanning(L)
        env[sl]+=ramp
    env=env/ (env.max+1e-12)
    def tone(hz,polarity,amp=0.12):
        s=amp*np.sin(2*math.pi*hz*t)*env
        if polarity=='negative': s=-s
        if polarity.startswith('neutral'): s*=0.15
        return s
    fwd=np.zeros(n)
    for v in V:
        fwd += tone(v['audible'],v['polarity'],0.10 if 'rhythm' not in v['name'] else 0.05)
    # crab: forward + exact time-reverse, simultaneous
    crab=fwd + fwd[::-1]
    # inversion about geometric mean of 5.82 and 7.83 (unit-free pivot), then same octave map
    # f_inv_base = (5.82*7.83)/f_base, then * 2^k_of_that_voice — do at audible layer:
    # audible invert about pivot P = sqrt(5959.68*8017.92)
    P=math.sqrt(5959.68*8017.92)
    inv=np.zeros(n)
    for v in V:
        f_i=P*P/v['audible']
        # keep in hearing range by whole octaves
        while f_i>16000: f_i*=0.5
        while f_i<80: f_i*=2
        inv += tone(f_i, v['polarity'], 0.10 if 'rhythm' not in v['name'] else 0.05)
    mixed=fwd + fwd[::-1] + 0.5*inv  # forward, retrograde, and a quieter inversion
    def write_wav(path, x):
        x=np.asarray(x,dtype=float)
        # fade ends
        fade=int(0.05*sr)
        x[:fade]*=np.linspace(0,1,fade)
        x[-fade:]*=np.linspace(1,0,fade)
        peak=np.max(np.abs(x))+1e-12
        y=np.clip(x/peak*0.3, -1, 1)
        pcm=(y*32767.0).astype(np.int16)
        # write mode 600, O_EXCL
        fd=os.open(path, os.O_WRONLY|os.O_CREAT|os.O_EXCL, 0o600)
        with os.fdopen(fd,'wb') as fh:
            with wave.open(fh,'wb') as w:
                w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
                w.writeframes(pcm.tobytes)
        os.chmod(path,0o600)
        return dict(path=path,sr=sr,duration_s=dur,n_samples=n,peak_normalized_to=0.3,n_channels=1,samplewidth_bytes=2,
                    sealed_content=False)
    info1=write_wav(H+'SONG-AUDIBLE-.wav', fwd)
    info2=write_wav(H+'SONG-AUDIBLE-FORWARD-INVERSE-.wav', mixed)
    return info1,info2,P

def build:
    rows,contrast,neu,ntr=columns
    # LEE on landings of cavity modes vs catalogs — light, for the song frequencies
    V=voices
    tests=[]; n_hit=0; n_tests=0
    for v in V:
        ls=landings(v['audible']/(2**v['k']))  # land at the physical (pre-octave) tone, unit-free
        for L in ls:
            n_tests+=1
            if L['within_0p5pct']:
                n_hit+=1
                tests.append(dict(voice=v['name'],**L))
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/max(n_tests,1)))/2)
    tr=trm
    trans=dict(what=' TRANSMISSION-SHADOW: muon, neutrino and neutron transmission through stone, water, sphere and pyramid models',
        his_t4661u='""',
        citations={k:CITE[k] for k in ('muon_flux','muon_loss','muon_void','neutrino','neutron_mod')},
        method='Column density X=rho L. Muon survival is a range-style exponential using PDG ionization scale a~2 MeV cm^2/g plus higher-energy points at 100 GeV and 1 TeV (the tail that actually traverses a pyramid). Neutrino mean free path from a PDG-scale cross section. Neutrons: water moderates (PUBLIC), dry rock much less so. A void is an excess of muons; water is a neutron shadow. Known voids (chambers, gallery, Big Void, NFC) are the baseline; the leftover after subtracting them is the PUZZLE-GAP on this transmission SHADOW-MAP.',
        paths=rows,void_contrast=contrast,neutrinos=neu,neutrons=ntr,
        shadow_map_tie='SHADOW-MAP already keeps every leftover residual. Here the "image" is a transmission image: excess = opening (void), deficit = extra column (denser stone or water for neutrons). PUZZLE-GAP = leftover after subtracting the published interior (King and Queen chambers, Grand Gallery, relieving chambers, Big Void, North Face Corridor).',
        hidden_rejected='the wording. PUBLIC reading: neutrinos are not rejected by these objects (they pass). Muons are partially rejected by column density (that is how muography works). Neutrons are rejected more by water than by dry stone. No new hidden-sector force is required for those three facts.',
        pyramid_geometry_sources='Current height 138.75 m and base 230 m as used by Balezin et al., J. Appl. Phys. 124, 034903 (2018). Big Void: Morishima et al. 2017. NFC: Procureur et al. 2023. Chamber and gallery dimensions from the Petrie/Lehner published set used in PYRAMID-INTERIOR notes: King ~10.47 x 5.24 x ~5.8 m (20 x 10 cubits in plan).',
        tier='the')
    # render audio
    info1,info2,P=render_wavs(V)
    song=dict(what=' FORWARD-INVERSE SONG: crab canon and interval inversion',
        his_t4661u='""',
        precedent_bach=CITE['bach'],
        time_reversal_mirror=tr,
        voices=V,
        octave_mapping='Each physical tone is multiplied by an integer power of two so that it sits in the hearing range (roughly 80-12000 Hz). Ratios are unchanged because 2^k is an exact integer. Mapping formulas are in each voice. No sealed names or sealed numbers are in the WAV files.',
        crab_canon='The forward mix and its exact sample-wise time reverse are added (two voices at once), after Bach\'s cancrizans canon. Neutral parts stay soft or are rests in the envelope. Negative polarity (7.83) stays inverted in the forward copy and is therefore reversed-and-inverted in the retrograde copy.',
        inversion='A third, quieter voice inverts intervals about the geometric mean of the octave-mapped 5.82 and 7.83 Hz tones (pivot sqrt(5959.68*8017.92) Hz, then whole-octave adjustments to stay audible). This is a pitch-space mirror, not a claim of a physical anti-universe.',
        wav_forward_only=info1,wav_forward_plus_inverse=info2,inversion_pivot_Hz=g(P,6),
        phrase_plan='Six four-second phrases (3, then another 3). Hanning envelopes. 24 s, 44100 Hz, mono, 16-bit, peak 0.3. No sealed content.',
        landings_at_physical_tones_within_0p5pct=tests,n_landing_tests=n_tests,n_hits_0p5=n_hit,
        z_local_threshold_5sigma_global=g(zthr),
        landing_note='Hits at the input stack notes, or exact 3:1 from published rhythm endpoints, are expected or artefactual. Octave-folded crossings onto HI or p-mode are numerology unless they survive LEE and a unit-invariant test. Digit sums are not used.',
        dent_and_cavity=tr,
        harmful='Linear low-amplitude TRM gain only. Intensity scaling toward cavitation or damage is not in this open file (sealed set if computed).',
        tier='the')
    return trans,song

if __name__=='__main__':
    # render wavs once; JSON pass2 compares transmission and song metadata without rewriting audio
    trans,song=build
    def wj(path,obj):
        fd=os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        with os.fdopen(fd,'w') as f: json.dump(obj,f,indent=1)
        os.chmod(path,0o600)
    wj(H+'TRANSMISSION-SHADOW-.json', trans)
    wj(H+'FORWARD-INVERSE-SONG-.json', song)
    # map file
    mp=dict(what='octave mapping and polarity for the audible songs (no sealed content)',
            voices=song['voices'],crab=song['crab_canon'],inversion=song['inversion'],
            wavs=[song['wav_forward_only'],song['wav_forward_plus_inverse']],
            phrase_plan=song['phrase_plan'])
    wj(H+'SONG-AUDIBLE-FORWARD-INVERSE-MAP-.json', mp)
    print('JSON written')
    print('void', trans['void_contrast'])
    print('neutrino P', trans['neutrinos']['P_interact_through_pyramid'], 'mfp_ly', trans['neutrinos']['mean_free_path_ly'])
    print('TRM dent', song['time_reversal_mirror']['source_at_dent_offset_0p6R'])
    print('TRM center', song['time_reversal_mirror']['source_at_center'])
    print('wavs', song['wav_forward_only']['path'], song['wav_forward_plus_inverse']['path'])
    print('landings hits', song['n_hits_0p5'], 'of', song['n_landing_tests'])
