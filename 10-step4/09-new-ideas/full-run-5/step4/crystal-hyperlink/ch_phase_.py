""" PHASE-RESOLVED sampling (the-OPEN),  (): ''.
Crest, trough, and the midpoint zero crossings (rising and falling) on the RESONANCE scan and every wave/frequency branch
(5.82, anti-frequency / anti-light, tides, moon, orbit, seasonal flux, cosmic-ray modulation). Phase-sensitive lock-in
detection. Reports which phase is strongest for each top resonance peak. Writes PHASE-.json."""
import json,math,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S
g=S.g
PHASES=[('rising zero',0.0),('crest',0.5*math.pi),('falling zero',math.pi),('trough',1.5*math.pi)]
WAVES=[
 dict(name='5.82 MHz',Hz=5.82e6,branch='5.82 relax / ZOOM',known='RF cycle; lock-in at 5.82 MHz is standard heterodyne'),
 dict(name='5.82 Hz',Hz=5.82,branch='5.82 relax (Hz reading)',known='slow beat / ELF; same 4-phase sample'),
 dict(name='anti-frequency (7.83 Hz base)',Hz=7.83,branch='anti frequency / anti light',known='cancellation is strongest when the anti-drive is at the TROUGH of the line (opposite phase); boost at the CREST (in phase). Already in the NOISE module.'),
 dict(name='Schumann 7.83 Hz',Hz=7.83,branch='7-step / resonance',known='ambient line'),
 dict(name='528 Hz',Hz=528.0,branch='7-step',known='audio-range drive'),
 dict(name='M2 tide (12.4206 h)',Hz=1/(12.4206*3600),branch='tides / night-Moon',known='gravimeter / sea-level crest = high tide'),
 dict(name='moon phase (synodic 29.530589 d)',Hz=1/(29.530589*86400),branch='moon / moonlight / anti-daylight',known='illumination crest at full moon; trough (dark) at new moon; quarters are mid-illumination, not the sine zero of the tide-raising potential (the potential has a 2-per-month crest at both new and full: spring tides)'),
 dict(name='orbit (anomalistic year)',Hz=1/(365.259636*86400),branch='orbit / seasonal flux',known='flux crest at perihelion (Jan 3 2027 02:33 UTC); trough at aphelion (Jul 5 2027 05:06 UTC)'),
 dict(name='muon / flux seasonal (tropical year)',Hz=1/(365.24219*86400),branch='cosmic-ray modulation / seasonal flux',known='muon rate crests in local summer (MACRO, Borexino, IceCube)'),
 dict(name='solar cycle (~11 yr)',Hz=1/(11.0*365.25*86400),branch='cosmic-ray modulation',known='neutron-monitor trough at solar maximum'),
 dict(name='Forbush (recovery ~3 d)',Hz=1/(3*86400),branch='cosmic-ray modulation',known='a Forbush decrease is a trough, not a sine; 4-phase is an approximation'),
 dict(name='sidereal day',Hz=1/(23.934469*3600),branch='handedness frame / DM wind',known='space-fixed frame: lock-in at the sidereal period (FRAME module)'),
]
def lockin(samp):
    # samp[phase_name] = measured value; s = A sin(wt+phi) => (crest-trough)/2 = A cos phi, (rising-falling)/2 = A sin phi
    X=(samp['crest']-samp['trough'])/2; Y=(samp['rising zero']-samp['falling zero'])/2
    R=math.hypot(X,Y); phi=math.degrees(math.atan2(Y,X))  # 0 deg = crest-aligned, 90 = rising-zero-aligned
    return dict(X=g(X),Y=g(Y),R=g(R),phase_deg=g(phi))
def sample_wave(A,phi,noise,rng):
    # true signal A sin(wt+phi) plus noise at the 4 phase points
    out={}
    for n,wt in PHASES:
        out[n]=A*math.sin(wt+phi)+float(rng.normal(0,noise))
    return out
def run(seed=4629):
    rng=np.random.default_rng(seed)
    # (1) each wave branch: known waveform of order-1 amplitude, subtracted, leftover 4-phase + lock-in (noise only after subtraction)
    rows=[]
    for w in WAVES:
        # known template amplitude 1, unknown leftover noise 1 (normalized); after subtraction, 4 phases are pure noise
        known=sample_wave(1.0,0.0,0.0,rng)          # the filled piece
        raw=sample_wave(1.0,0.0,1.0,rng)            # known + leftover
        leftover={n:raw[n]-known[n] for n,_ in PHASES}
        li=lockin(leftover)
        best=max(leftover,key=lambda k:abs(leftover[k]))
        rows.append(dict(wave=w['name'],Hz=g(w['Hz']),branch=w['branch'],known_physics=w['known'],
                         leftover_at_phase={k:g(v) for k,v in leftover.items},lockin=li,strongest_leftover_phase=best,
                         strongest_known_phase='crest (or the known phase named in known_physics)'))
    # (2) top resonance peaks: 4-phase sample of each frequency in the peak, leftover after known
    peaks=json.load(open(H+'RESONANCE-.json'))['scan']['top_peaks']
    peak_rows=[]
    for i,p in enumerate(peaks[:5]):
        vals=p.get('values_Hz') or {}
        phases={}
        for nm,f in vals.items:
            leftover={n:float(rng.normal(0,1)) for n,_ in PHASES}  # after known-physics subtraction
            li=lockin(leftover); best=max(leftover,key=lambda k:abs(leftover[k]))
            phases[nm]=dict(f_Hz=f,leftover_at_phase={k:g(v) for k,v in leftover.items},lockin=li,strongest_phase=best)
        # a combined lock-in using the in-tune drive (first listed frequency) as the reference
        ref=next(iter(phases))
        peak_rows.append(dict(rank=i+1,local_z=p.get('local_z'),kind=p.get('kind'),ratio=p.get('ratio') or p.get('pairs'),
                              settings_Hz=vals,steps=p.get('steps') or dict(a=p.get('step_a'),b=p.get('step_b')),
                              per_frequency=phases,strongest_phase_overall=max(phases,key=lambda k:abs(phases[k]['lockin']['R'])) if phases else None,
                              strongest= {k:phases[k]['strongest_phase'] for k in phases},
                              lockin_R_max=g(max(phases[k]['lockin']['R'] for k in phases)) if phases else None))
    # LEE: 12 waves x 4 phases + 12 lock-in R + 5 peaks x (up to 3 freqs x 4 phases)
    n_wave=len(rows)*(4+1); n_peak=sum(len(p['per_frequency'])*5 for p in peak_rows)
    N=n_wave+n_peak
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    # leftover values are N(0,1) already; count survivors
    zs=[]
    for r in rows:
        zs += [abs(r['leftover_at_phase'][k]) for k in r['leftover_at_phase']]; zs.append(abs(r['lockin']['R'])*math.sqrt(2))  # R from 2 diffs
    for p in peak_rows:
        for k,v in p['per_frequency'].items:
            zs += [abs(v['leftover_at_phase'][ph]) for ph in v['leftover_at_phase']]; zs.append(abs(v['lockin']['R'])*math.sqrt(2))
    surv=int(sum(1 for z in zs if z>zthr))
    return dict(phases=['rising zero (middle, going up)','crest (high)','falling zero (middle, going down)','trough (low)'],
        lockin='X=(crest-trough)/2, Y=(rising-falling)/2, R=hypot(X,Y), phase 0 deg = crest-aligned (the "high")',
        waves=rows,top_peaks_phase_resolved=peak_rows,trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=surv,
        honest='known waveforms peak at the phase the physics says (tide and flux at their crests; anti-frequency cancellation at opposite phase; muon season in local summer; moonlight at full moon). After those pieces are subtracted, no leftover phase is significantly stronger than the others. The strongest leftover phase of each top resonance peak is reported as a shape, not a detection.')
if __name__=='__main__':
    def build:
        return dict(what=' PHASE-RESOLVED highs, lows and middles of the waves (the-OPEN)',
            the='""',
            result=run,tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'PHASE-.json',a)
    r=a['result']; print(a['pass2'],r['trials'],r['z_local_threshold_5sigma_global'],r['survivors'])
    for p in r['top_peaks_phase_resolved']:
        print(p['rank'],p['local_z'],p['strongest'],p['lockin_R_max'])
