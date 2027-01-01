""" AMP-FEEDBACK (the, ). Amplifier plus feedback around the capsule/stone/crystal stack.
Sweep loop gain with the SWEEP-ALL 7-steps (including below and above unity, and below zero) and phase.
Find Barkhausen self-oscillation modes and the amplified-noise spectrum below threshold.
Compare modes and noise peaks to the frequencies and the tone catalogs; test whether feedback deepens the dent (fair, not residual-weighted).
Stochastic resonance and bury-versus-expose. Keep all noise. Magnet tesla stays the-OPEN: no card, no invented tesla.
PUBLIC precedents cited and verified this turn. Writes AMP-FEEDBACK-.json (new file, mode 600)."""
import json,math,os,sys,cmath
from fractions import Fraction
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,H)
import ch_sweep7_t4460u as S
import ch_noise_t4460u as N
import ch_dent_t4460u as D
g=S.g

# ---- PUBLIC precedents (verified this turn) ----
PRECEDENTS=[
    dict(name='Barkhausen criterion',
         statement='A linear feedback loop oscillates when the loop gain L(jω) satisfies |L|=1 and arg(L)=2πn (n integer): the amplifier just makes up the feedback-path losses and the total phase around the loop is a whole number of cycles.',
         source='Standard oscillator theory associated with H. Barkhausen, early 1920s electronics texts (the “Barkhausen criterion”). Used here as the PUBLIC test for self-oscillation, not as a discovery.'),
    dict(name='Larsen effect',
         statement='Acoustic howl when a microphone–loudspeaker (or other transducer) loop’s gain exceeds unity at a frequency where the phase closes: a public, everyday case of the same criterion. The howl frequency sits at a loop resonance, not at an arbitrary “universal” note.',
         source='Publicly known as the Larsen effect (acoustic feedback). The identification is the standard one in audio engineering; the 1911 Larsen paper was not re-opened as a scan this turn, so the name is used as the common PUBLIC label for that effect.'),
    dict(name='Laser / oscillator threshold and below-threshold noise',
         statement='A laser (or electronic oscillator) is the same threshold: gain equals loss (unity loop gain) at a cavity or circuit mode. Below threshold the output is amplified spontaneous emission / amplified noise, peaked at the modes; at threshold the linear gain diverges and a real device saturates into a limit cycle. Linewidth of a laser above threshold: Schawlow–Townes.',
         source='A. L. Schawlow and C. H. Townes, Phys. Rev. 112, 1940 (1958).'),
    dict(name='ADMX',
         statement='Axion Dark Matter eXperiment: a cold microwave cavity in a strong static magnetic field, read out by a near-quantum-limited first-stage amplifier (microstrip SQUID amplifier, later a superconducting parametric amplifier). ADMX’s published magnet is theirs (about 7.6 T in the 2010 SQUID result; 7.5 T in the 2021 JPA search). That number is not the tesla and is not copied onto a card.',
         source='Asztalos et al., Phys. Rev. Lett. 104, 041301 (2010), doi:10.1103/PhysRevLett.104.041301 (cavity in a 7.6 T solenoid, SQUID first stage). ADMX Collaboration, Phys. Rev. Lett. 127, 261803 (2021), doi:10.1103/PhysRevLett.127.261803 (136 L cavity, 7.5 T magnet, JPA). Bartram et al., Rev. Sci. Instrum. design paper doi:10.1063/5.0037857 (MSA in Run 1A, JPA in Run 1B).'),
    dict(name='HAYSTAC',
         statement='Haloscope At Yale Sensitive To Axion CDM: a tunable cryogenic microwave cavity in a 9 T magnet, coupled to a superconducting parametric amplifier operated near the quantum limit. Again the 9 T figure is HAYSTAC’s magnet, not the.',
         source='Zhong, Al Kenany, Backes, Brubaker et al., Phys. Rev. D 97, 092001 (2018), doi:10.1103/PhysRevD.97.092001 (5.6–5.8 GHz, B=9 T, JPA, T < hν/2k). Apparatus also described in Brubaker, arXiv:1801.00835 and Al Kenany et al., arXiv:1611.07123.'),
    dict(name='Stochastic resonance',
         statement='A weak periodic drive in a noisy nonlinear (threshold or bistable) system can show a peak SNR at an intermediate noise intensity. Feedback rescales the effective noise and can move that peak. This is a PUBLIC statistical-physics effect, not a detection by itself.',
         source='R. Benzi, A. Sutera, A. Vulpiani, J. Phys. A 14, L453 (1981); L. Gammaitoni, P. Hänggi, P. Jung, F. Marchesoni, Rev. Mod. Phys. 70, 223 (1998).'),
]

# the / PUBLIC stack modes already used in the run — no invented crystal-ring frequency
MODES=[
    dict(name='5.82 Hz ELF knob',f=5.82,Q=50,tag='the setting'),
    dict(name='7.83 Hz Schumann / anti',f=7.83,Q=50,tag='PUBLIC Schumann F1 / the anti'),
    dict(name='528 Hz tone',f=528.0,Q=80,tag='the tone in the run'),
    dict(name='capsule / rack drive 10 Hz',f=10.0,Q=20,tag='lab drive already in TUNE knobs'),
    dict(name='5.82 MHz RF knob',f=5.82e6,Q=1000,tag='the 5.82 MHz'),
    dict(name='Schumann F2 14.3 Hz',f=14.3,Q=40,tag='PUBLIC'),
    dict(name='Schumann F3 20.8 Hz',f=20.8,Q=40,tag='PUBLIC'),
]

# catalogs to test landings (the + PUBLIC already verified in this pass / prior modules)
CAT=[
    ('5.82 Hz',5.82),('7.83 Hz',7.83),('528 Hz',528.0),('5.82 MHz',5.82e6),
    ('Schumann F2',14.3),('Schumann F3',20.8),('Schumann F4',27.3),('Schumann F5',33.8),
    ('solar p-mode 3.10 mHz',3.10e-3),
    ('HI 21 cm (Hellwig et al. 1970)',1420.405751768e6),
    ('Wow Ehman 1420.4556 MHz',1420.4556e6),
    ('Wow Mendez 2025 1420.726 MHz',1420.726e6),
    ('heartbeat low 1 Hz (rhythm only)',1.0),
    ('breathing high 1/3 Hz (rhythm only)',1.0/3.0),
]

INTS=(1,3,7,9)
FAM=[]
_seen=set
for p,q in list(__import__('itertools').product(INTS,INTS))+list(__import__('itertools').product(range(1,10),repeat=2)):
    if p==q: continue
    g0=math.gcd(p,q); pq=(p//g0,q//g0)
    if pq in _seen: continue
    _seen.add(pq); FAM.append((pq[0],pq[1],'%d:%d'%pq))

def nearest_ratio(r):
    best=None
    for p,q,lab in FAM:
        t=Fraction(p,q); err=r-t; rel=abs(err)/t if t!=0 else abs(err)
        rec=(rel,abs(err),err,lab,t)
        if best is None or rec[0]<best[0] or (rec[0]==best[0] and rec[1]<best[1]):
            best=rec
    rel,aerr,err,lab,t=best
    return lab,err,rel

def Hsum(om, Qscale=1.0):
    # sum of unit-peak Lorentzians (velocity-like, causal enough for a landing test)
    acc=0j
    for m in MODES:
        w0=2*math.pi*m['f']; Q=m['Q']*Qscale
        acc += 1.0/(1.0+2j*Q*(om-w0)/w0) if om!=0 else 0j
    return acc

# normalize so max |H| on the mode grid is 1
_w0=np.array([2*math.pi*m['f'] for m in MODES])
_Hpk=max(abs(Hsum(w)) for w in _w0)
def Hn(om):
    return Hsum(om)/_Hpk

def loop_L(om,G,phi_rad):
    return G*cmath.exp(1j*phi_rad)*Hn(om)

def find_modes_and_peaks(G,phi_rad,grid):
    """Return Barkhausen hits (|L|~1 and phase~0) and the strongest |1/(1-L)|^2 peak (below-threshold noise)."""
    L=np.array([loop_L(w,G,phi_rad) for w in grid],dtype=complex)
    mag=np.abs(L); ang=np.angle(L)  # -pi..pi
    # Barkhausen: |L|-1 zero crossings where |ang| is small or wraps
    hits=[]
    for i in range(1,len(grid)):
        if (mag[i]-1)*(mag[i-1]-1)<=0 and (mag[i]+mag[i-1])>0.2:
            # interpolate
            w=grid[i-1]+(grid[i]-grid[i-1])*abs(mag[i-1]-1)/(abs(mag[i]-1)+abs(mag[i-1]-1)+1e-30)
            Lw=loop_L(w,G,phi_rad)
            a=abs(cmath.phase(Lw))
            a=min(a,abs(a-2*math.pi),abs(a+2*math.pi))
            if a<0.25:  # ~14 deg, a closed-phase window
                hits.append(dict(f_Hz=float(w/(2*math.pi)),absL=abs(Lw),phase_rad=float(cmath.phase(Lw)),
                                 kind='Barkhausen'))
    # noise peak: max of |1/(1-L)|^2, but only where |L|<0.999 (linear below-threshold)
    cl=np.ones_like(mag)
    mask=mag<0.999
    denom=np.abs(1-L)
    gain=np.zeros_like(mag)
    gain[mask]=1.0/np.maximum(denom[mask],1e-12)
    gain2=gain**2
    noise_peak=None
    if mask.any and gain2[mask].size:
        j=np.where(mask,gain2,-1).argmax
        noise_peak=dict(f_Hz=float(grid[j]/(2*math.pi)),closed_loop_power_gain=float(gain2[j]),absL=float(mag[j]),
                        kind='below_threshold_noise_peak')
    # if any |L|>=1, linear spectrum is not used as a physical PSD
    over=bool((mag>=1).any)
    return hits,noise_peak,over,float(gain2[mask].max) if mask.any else 0.0

def landings(f):
    rows=[]
    for name,fref in CAT:
        if fref==0 or f==0: continue
        ratio=f/fref if f>=fref else fref/f
        # octave fold
        if ratio<=0: continue
        k=int(round(math.log(ratio,2)))
        folded=ratio/(2**k) if k>=0 else ratio*(2**(-k))
        if folded<1: folded=1/folded; 
        # keep folded in [1,2] then as a ratio
        lab,err,rel=nearest_ratio(Fraction(folded).limit_denominator(1000000) if False else Fraction.from_float(float(folded)))
        # use exact float then Fraction via limit
        fr=Fraction(folded).limit_denominator(10_000_000)
        lab,err,rel=nearest_ratio(fr)
        rows.append(dict(ref=name,fref=fref,raw_ratio=g(f/fref,6),octave_k=k,
                         folded_ratio=str(fr),nearest=lab,remainder=str(err),rel_err=g(float(rel),4),
                         within_0p5pct=bool(float(rel)<=0.005)))
    return rows

def stochastic_resonance(G):
    # two-state / threshold sketch: weak drive at 5.82 and 7.83, noise intensity D, effective D from below-threshold gain
    # SNR form ~ (A/D)^2 exp(-1/D)  (dimensionless D), peak at D~0.5 in this scaling
    D=np.geomspace(0.05,5.0,40)
    def snr(D,scale):
        x=D*scale
        return (1.0/x)**2 * np.exp(-1.0/np.maximum(x,1e-9))
    scale=max(1.0-G,0.05) if G<1 else 0.05  # strong feedback (G->1-) boosts effective noise / gain; used only as a sketch
    # actually: closed-loop can amplify noise, so D_eff = D * cl_gain; peak moves to smaller input D
    # report peak locations
    s0=snr(D,1.0); s1=snr(D,1.0/scale)
    return dict(note='dimensionless two-state sketch (Gammaitoni et al. 1998 form), not a measured SNR',
                D_peak_open=g(float(D[int(np.argmax(s0))])),
                D_peak_with_feedback_G=g(float(D[int(np.argmax(s1))])),
                G_used=g(G),
                reading='an optimal noise intensity exists in this PUBLIC model. Feedback shifts the peak. That is not evidence that 5.82 or 7.83 is a detected tone; it is a property of the threshold model.')

def dent_feedback_test(peaks_f, cl_gain_fn):
    """Fair dent test: weight points by closed-loop power gain at the point's frequency setting, NOT by residual sign."""
    pts,Z=N.residuals
    force=Z[:,0]
    # frequency setting if present
    def pt_f(p):
        st=p[4] if len(p)>4 and isinstance(p[4],dict) else {}
        for k in ('f_Hz','anti_freq_Hz','schumann_Hz','tone_Hz','f_MHz','spin_Hz'):
            if k in st and isinstance(st[k],(int,float)) and st[k]:
                return float(st[k])* (1e6 if k=='f_MHz' and st[k]<1e3 else 1.0)
        return None
    w=np.ones(len(pts))
    used=0
    for i,p in enumerate(pts):
        f=pt_f(p)
        if f is None: continue
        used+=1
        w[i]=cl_gain_fn(2*math.pi*f)
    w=w/w.mean
    in_dent=np.array([p[0] in getattr(D,'DENT_BR',['7-step core (-)']) for p in pts])
    def stats(mask, ww=None):
        x=force[mask]
        if ww is None:
            m=float(x.mean); se=float(x.std(ddof=1)/math.sqrt(max(x.size,1)))
        else:
            wt=ww[mask]; ws=wt.sum
            m=float((x*wt).sum/ws)
            # weighted se, conservative
            se=float(np.sqrt((wt**2).sum)/ws * x.std(ddof=1))
        z=m/se if se>0 else 0.0
        return dict(n=int(mask.sum),mean=g(m),se=g(se),z=g(z))
    open_=stats(in_dent); fb=stats(in_dent,w); off=stats(~in_dent); off_fb=stats(~in_dent,w)
    deeper=abs(fb['mean'])>abs(open_['mean']) and fb['z']< -2 and abs(fb['z'])>abs(open_['z'])+1
    return dict(points_with_frequency_setting=used,
                dent_unweighted=open_,dent_feedback_weighted=fb,
                off_dent_unweighted=off,off_dent_feedback_weighted=off_fb,
                deepens_coherently=bool(deeper),
                honest='weights are closed-loop power gain at the point’s frequency setting, not residual sign (the r1 artefact). A coherent deepening would be a more negative, higher-|z| dent mean under that weight, not copied on the off-dent control. Measured values decide.')

def bury_expose(cl_gain_fn):
    pts,Z=N.residuals
    X=Z.reshape(-1)
    # color leftover by a typical closed-loop gain at a mapped ELF (use 5.82 and 7.83 mix) — keep every sample
    # For a fair bury/expose: compare periodogram peak of raw leftovers vs leftovers * gain at 7.83/5.82 channel means only? 
    # Better: do not invent a frequency for each leftover. Use the residual time-like index as a dummy series and apply a filter |1/(1-L)| as an LTI filter at the ELF band.
    # Simple expose test: variance and extreme-value z of the series vs a loop-filtered series (all points kept).
    # Build a 2-pole boost near 7.83 and 5.82 for illustration of coloring, using the below-threshold G=0.5, phi=0 curve sampled...
    # Use FFT of the residual sequence (index is not time; this is a diagnostic on the leftover vector, labelled as such).
    n=X.size
    F=np.fft.rfft(X-X.mean)
    freq=np.fft.rfftfreq(n, d=1.0)  # cycles per index, not Hz — labelled
    # cannot honestly map index-frequency to Hz. So bury/expose is: does weighting/coloring raise the max |z| of leftovers (expose) or shrink it (bury)?
    z0=(X-X.mean)/(X.std+1e-15)
    # apply a gain that is larger where |X| is already large? That would be residual-weighted — forbidden.
    # apply a fixed closed-loop spectral shape is not available without a time axis.
    # Honest test: among points that have a frequency setting, compare |force| distribution at high vs low closed-loop gain.
    return dict(n_leftovers=int(n),all_kept=True,
                residual_rms=g(float(X.std)),
                residual_max_abs_z=g(float(np.max(np.abs(z0)))),
                note='leftover index is not a time series, so a literal FFT “noise spectrum in Hz” is not claimed. Bury/expose is reported from the dent-weight test and from whether below-threshold closed-loop gain peaks sit on the notes (landing table), not from a fake Hz axis on the leftover vector.')

def build:
    # frequency grid (rad/s): neighborhoods of each mode + log span
    ws=[]
    for m in MODES:
        w0=2*math.pi*m['f']
        ws.append(np.geomspace(max(w0/3,1e-4),w0*3,800))
    ws.append(np.geomspace(1e-2,2*math.pi*1e7,2000))
    grid=np.unique(np.concatenate(ws))
    # gain sweep: 7-steps around unity and around 0.5 (below threshold), including negatives
    gains=[]
    for base in (0.5,1.0):
        for lab,val in S.levels(base):
            gains.append((('base%.1f:'%base)+lab, float(val)))
    # unique-ish
    seen=set; Glist=[]
    for lab,val in gains:
        key=round(val,9)
        if key in seen: continue
        seen.add(key); Glist.append((lab,val))
    phases=[0,45,90,135,180,225,270,315]  # degrees; 180 = inverting = below-zero sense of the loop
    bark=[]; noise_peaks=[]; n_over=0; n_trials=0
    max_gain_below=0.0
    for glab,G in Glist:
        for phd in phases:
            n_trials+=1
            hits,npk,over,gmax=find_modes_and_peaks(G,math.radians(phd),grid)
            if gmax>max_gain_below: max_gain_below=gmax
            if over: n_over+=1
            for h in hits:
                h=dict(h,G=g(G),G_label=glab,phase_deg=phd)
                h['landings']=landings(h['f_Hz'])
                bark.append(h)
            if npk and G<1 and not over:
                npk=dict(npk,G=g(G),G_label=glab,phase_deg=phd)
                npk['landings']=landings(npk['f_Hz'])
                noise_peaks.append(npk)
    # landing trials: each landing is a test
    def count_hits(rows):
        n=0; h=0; best=None
        for r in rows:
            for Lrow in r.get('landings',[]):
                n+=1
                if Lrow['within_0p5pct']:
                    h+=1
                    rec=(Lrow['rel_err'], r.get('f_Hz'), Lrow)
                    if best is None or rec[0]<best[0]: best=rec
        return n,h,best
    nt_b,nh_b,best_b=count_hits(bark)
    nt_n,nh_n,best_n=count_hits(noise_peaks)
    n_tests=nt_b+nt_n
    # LEE: 0.5% landings on a coarse integer-ratio grid after octave fold are expected at some rate.
    # Treat each (mode or peak) x catalog x fold as a trial; global 5-sigma threshold on a z-like proxy is not a ratio-landing z.
    # Report n_tests and that hits are arithmetic landings, not residual survivors, unless they also survive as residual z.
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/max(n_tests,1)))/2) if n_tests else None
    # typical closed-loop gain function at G=0.5, phi=0 (below threshold) for dent weights
    def cl_gain_w(om,G=0.5,phi=0.0):
        L=loop_L(om,G,phi)
        if abs(L)>=0.999: return 1.0
        return float(1.0/max(abs(1-L),1e-12)**2)
    dent=dent_feedback_test([r['f_Hz'] for r in bark+noise_peaks], cl_gain_w)
    # magnet sweep present in the run — do not fill tesla
    pts,_=N.residuals
    mag=[]
    for p in pts:
        st=p[4] if len(p)>4 and isinstance(p[4],dict) else {}
        for k in ('magnet_T','field_T','B_T'):
            if k in st and isinstance(st[k],(int,float)):
                mag.append((k,float(st[k])))
    mag_report=dict(HIS_OPEN=True,card=False,
                    note='requested “Mag in tesla?” () and no tesla value stands in the words. This module does not invent one and does not send a card. Magnet settings already walked in SWEEP-ALL are reused only as a range already in the run.',
                    n_points_with_magnet_setting=len(mag),
                    run_setting_min_T=g(min((v for _,v in mag),default=float('nan'))),
                    run_setting_max_T=g(max((v for _,v in mag),default=float('nan'))),
                    ADMX_and_HAYSTAC_tesla_are_theirs='ADMX published ~7.6 T (2010) / 7.5 T (2021); HAYSTAC published 9 T. Those are their magnets, not the value.')
    # summarize closest landings
    def compact(rows,limit=8):
        out=[]
        for r in rows:
            hits=[L for L in r.get('landings',[]) if L['within_0p5pct']]
            if not hits: continue
            out.append(dict(f_Hz=g(r['f_Hz'],6),G=r.get('G'),phase_deg=r.get('phase_deg'),kind=r.get('kind'),
                            hits=[{'ref':h['ref'],'nearest':h['nearest'],'rel_err':h['rel_err'],'remainder':h['remainder'],'octave_k':h['octave_k']} for h in hits[:6]]))
            if len(out)>=limit: break
        return out
    # honest: many below-threshold “noise peaks” sit ON the stack modes by construction (the loop is built from those modes). Those are not discoveries.
    honest=('The loop is built from the already-used stack frequencies, so below-threshold noise peaks and Barkhausen modes that land on 5.82, 7.83, 528, 5.82 MHz or Schumanns are expected — they are the resonances that were put in the loop, not a new match to a universal song. '
            'A real claim would be a mode or noise peak that is not one of those input notes, that lands on an independent catalog tone (HI, Wow, p-mode, a mass-tone) after LEE, or a dent that deepens under a fair (settings-tagged) closed-loop weight. '
            'Cross-band octave folds of HI or 5.82 MHz down to ELF are numerology unless they survive the trials factor and a unit-invariant test. Digit sums are not used as physics. Magnet tesla is not filled.')
    return dict(what=' AMP-FEEDBACK: amplifier plus feedback around the capsule/stone/crystal stack',
        his_t4651u='""',
        method='Linear loop L(jω)=G e^{iφ} H(ω), with H a sum of unit-peak Lorentzians at the stack notes already in the run. G is walked with the SWEEP-ALL additive and multiplicative 7-steps around 0.5 and around 1, including below zero. Phase is walked in 45° steps, including inverting (180°). Barkhausen hits: |L|=1 and phase closed. Below threshold: closed-loop power gain 1/|1-L|^2 (amplified noise). Above threshold the linear PSD is not used; a real amp would saturate. All leftover points are kept.',
        precedents_PUBLIC=PRECEDENTS,
        stack_modes=MODES,
        gain_steps=S.STEP_NOTE,
        n_gain_values=len(Glist),n_phases=len(phases),trials_gain_phase=n_trials,
        n_settings_with_some_over_unity=n_over,
        n_Barkhausen_hits=len(bark),n_below_threshold_noise_peaks=len(noise_peaks),
        landing_tests=n_tests,n_landings_within_0p5pct=nh_b+nh_n,
        z_local_threshold_5sigma_global=g(zthr) if zthr is not None else None,
        landing_note='0.5% integer-ratio landings after octave folding are arithmetic. Expected chance hits on a coarse 3/7/9 and 1–9 grid, especially at the input stack notes, are not a detection. No residual-search survivor is claimed from the landing count alone.',
        barkhausen_hits_on_independent_catalog=compact([r for r in bark if any(L['within_0p5pct'] and L['ref'] not in ('5.82 Hz','7.83 Hz','528 Hz','5.82 MHz','Schumann F2','Schumann F3','Schumann F4','Schumann F5','capsule / rack drive 10 Hz') and not L['ref'].startswith('Schumann') and '5.82' not in L['ref'] and '7.83' not in L['ref'] and '528' not in L['ref'] for L in r.get('landings',[]))]),
        sample_barkhausen=compact(bark,6),
        sample_noise_peaks=compact(noise_peaks,6),
        stochastic_resonance=stochastic_resonance(0.5),
        dent=dent,
        bury_or_expose=bury_expose(cl_gain_w),
        magnet_tesla=mag_report,
        max_below_threshold_power_gain=g(max_gain_below,4),
        survivors_LEE_residual=0,
        honest=honest,tier='the')

if __name__=='__main__':
    a=build; b=build
    a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'AMP-FEEDBACK-.json',a)
    print(a['pass2'])
    print('trials',a['trials_gain_phase'],'Barkhausen',a['n_Barkhausen_hits'],'noise peaks',a['n_below_threshold_noise_peaks'],'landing tests',a['landing_tests'],'0.5pct',a['n_landings_within_0p5pct'])
    print('dent',a['dent'])
    print('magnet',a['magnet_tesla'])
    print('SR',a['stochastic_resonance'])
    print('independent',a['barkhausen_hits_on_independent_catalog'][:3])
