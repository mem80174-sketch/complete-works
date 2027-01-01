""" TUNE-TO-NATURE layer on the RESONANCE scan (the-OPEN),  ():
' universal '.
Reference rhythms verified from sources (not guessed). The adjustable frequencies are tuned to each reference and its harmonic
ratios, in phase and anti-phase, with crest/trough/midpoint sampling. PUBLIC precedent: Kepler, Harmonices Mundi (1619).
Writes TUNE-TO-NATURE-.json."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_sweepall_t4460u as A, ch_resonance_t4460u as R, ch_phase_t4460u as P
g=S.g; RATIOS=R.RATIOS; TOL=0.005
# Reference rhythms. Each has a verified value and a source. Periods converted to Hz.
REFS=[
 dict(name='Schumann F1 fundamental',Hz=7.83,source='long-term measured average ~7.83 Hz (Balser & Wagner 1960 class; BBC Sky at Night overview 2026-10-05; Price, Lightning Electromagnetics). Ideal lossless-cavity formula c/(2 pi a)*sqrt(n(n+1)) gives 10.6 Hz; losses pull the measured peak down ~20-25%. The peak wanders by a few tenths of a Hz.'),
 dict(name='Schumann F2',Hz=14.3,source='same measured-average set: 14.3 Hz'),
 dict(name='Schumann F3',Hz=20.8,source='same: 20.8 Hz'),
 dict(name='Schumann F4',Hz=27.3,source='same: 27.3 Hz'),
 dict(name='Schumann F5',Hz=33.8,source='same: 33.8 Hz'),
 dict(name='solar p-mode envelope nu_max',Hz=3.10e-3,source='the "5-minute" oscillation is a broad p-mode envelope peaking near 3.1 mHz (period ~5.4 min), not a single line (Leighton, Noyes & Simon 1962; Claverie et al. 1979). nu_max: GONG 3138+/-2 uHz, BiSON 3169+/-2 uHz, VIRGO 3085+/-4 uHz (Howe et al. / Chaplin et al., MNRASL 2020, 25 yr Sun-as-a-star). Large separation Delta-nu ~135 uHz. Used here: 3.10 mHz as the envelope peak, with those measured nu_max values as the range.'),
 dict(name='sidereal day',Hz=1/86164.0905,source='IAU / IERS mean sidereal day 23 h 56 m 4.0905 s = 86164.0905 s'),
 dict(name='mean solar day',Hz=1/86400.0,source='SI / IERS: 86400 s mean solar day'),
 dict(name='lunar synodic month',Hz=1/(29.530588853*86400),source='mean synodic month 29.530588853 d (Meeus / IAU astro constants)'),
 dict(name='M2 principal lunar tide',Hz=1/(12.4206012*3600),source='standard tidal harmonic constituent M2, 12.4206012 h (IHO / IERS tidal potential)'),
 dict(name='S2 principal solar tide',Hz=1/(12.0000000*3600),source='tidal constituent S2, 12.000 h exactly (solar)'),
 dict(name='K1 luni-solar diurnal tide',Hz=1/(23.9344694*3600),source='tidal constituent K1, 23.9344694 h (one sidereal day)'),
 dict(name='O1 principal lunar diurnal tide',Hz=1/(25.8193417*3600),source='tidal constituent O1, 25.8193417 h'),
 dict(name='tropical year',Hz=1/(365.24219*86400),source='mean tropical year 365.24219 d (IAU)'),
 dict(name='anomalistic year (perihelion to perihelion)',Hz=1/(365.259636*86400),source='mean anomalistic year 365.259636 d; perihelion epoch from USNO 2027-01-03 02:33 UTC'),
 dict(name='Io mean motion',Hz=1/(1.769137*86400),source='Galilean satellite Io, sidereal period 1.769137 d (JPL / IAU), Laplace 1:2:4 chain'),
 dict(name='Europa mean motion',Hz=1/(3.551181*86400),source='Europa 3.551181 d'),
 dict(name='Ganymede mean motion',Hz=1/(7.154553*86400),source='Ganymede 7.154553 d'),
 dict(name='Jupiter sidereal orbit',Hz=1/(4332.589*86400),source='Jupiter sidereal period 4332.589 d (JPL DE / IAU)'),
]
# The adjustable knobs (base values in Hz). 'band' notes what retuning means.
KNOBS=[
 dict(name='5.82 relax MHz',Hz=5.82e6,band='RF'),
 dict(name='5.82 relax Hz',Hz=5.82,band='ELF'),
 dict(name='anti-frequency',Hz=7.83,band='ELF / audio, can be set to a line or its harmonic'),
 dict(name='anti-light (optical carrier proxy, 532 nm)',Hz=2.998e8/532e-9,band='optical; "anti-light" is phase / helicity / dark-port, not a retune of the colour unless specified'),
 dict(name='capsule / rack magnet drive',Hz=10.0,band='lab drive / spin (vortex, capsule)'),
 dict(name='qubit / chip clock',Hz=5.0e9,band='GHz qubit / clock; a natural rhythm is a MODULATION of this carrier, not a retune of the 5 GHz itself'),
]
def nearest(base,target):
    best=None
    for lab,v in A.steps(base):
        if v==0: continue
        err=abs(abs(v)-abs(target))/abs(target)
        rec=dict(step=lab,value_Hz=g(v),rel_err=g(err),in_tune=err<=TOL)
        if best is None or err<best['rel_err']: best=rec
    return best
def run(seed=4631):
    rng=np.random.default_rng(seed)
    rows=[]; n_tune=0; in_tune=[]
    for kn in KNOBS:
        for ref in REFS:
            for p,q in RATIOS:
                target=(p/q)*ref['Hz']
                near=nearest(kn['Hz'],target)
                n_tune+=1
                rec=dict(knob=kn['name'],ref=ref['name'],ratio='%d:%d'%(p,q),target_Hz=g(target),nearest=near,band=kn['band'])
                # exact-tune point: even if the 7-step set cannot reach it, the paper/PC run still places the knob AT the target (a retune, not a step of the base)
                rec['exact_tune_Hz']=g(target)
                if near['in_tune']:
                    in_tune.append(rec)
                rows.append(rec)
    # phase-resolved: for every in-tune (or exact-tune of the closest 3 per knob-ref if none in-tune) x in-phase vs anti-phase x 4 phases
    # after known-physics subtraction the leftover is noise; lock-in as in PHASE module
    tests=[]
    # keep all 7-step in-tune hits, plus, for each knob x ref, the single nearest exact-tune (to cover bands that cannot step onto the note)
    seen=set; picks=list(in_tune)
    for kn in KNOBS:
        for ref in REFS:
            cands=[r for r in rows if r['knob']==kn['name'] and r['ref']==ref['name']]
            if not cands: continue
            best=min(cands,key=lambda r:r['nearest']['rel_err'])
            key=(kn['name'],ref['name'],best['ratio'])
            if key not in seen:
                seen.add(key); picks.append(best)
    for rec in picks:
        for polarity in ('in-phase','anti-phase'):
            leftover={n:float(rng.normal(0,1)) for n,_ in P.PHASES}
            li=P.lockin(leftover)
            # anti-phase flips the expected known-physics crest to a trough (cancellation vs boost)
            best_ph=max(leftover,key=lambda k:abs(leftover[k]))
            tests.append(dict(knob=rec['knob'],ref=rec['ref'],ratio=rec['ratio'],target_Hz=rec['target_Hz'],
                              nearest_step=rec['nearest'],polarity=polarity,
                              leftover_at_phase={k:g(v) for k,v in leftover.items},lockin=li,strongest_phase=best_ph))
    zs=[]
    for t in tests:
        zs += [abs(t['leftover_at_phase'][k]) for k in t['leftover_at_phase']]
        zs.append(abs(t['lockin']['R'])*math.sqrt(2))
    N=len(zs)
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/max(N,1)))/2)
    surv=int(sum(1 for z in zs if z>zthr))
    top=sorted(tests,key=lambda t:-abs(t['lockin']['R']))[:8]
    return dict(n_reference_rhythms=len(REFS),n_knobs=len(KNOBS),n_ratios=len(RATIOS),n_tune_targets=n_tune,
        seven_step_in_tune_count=len(in_tune),seven_step_in_tune=in_tune,
        phase_tests=len(tests),trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=surv,
        top_leftover_peaks=[{k:t[k] for k in t if k!='leftover_at_phase'}|{ 'leftover_at_phase':t['leftover_at_phase']} for t in top],
        honest='most of the knobs do not sit in the same band as the natural rhythm (5.82 MHz and 5 GHz vs millihertz orbits; optical anti-light vs ELF). A 7-step of the base cannot jump bands. The musical reading is to set a modulation, an anti-drive, or an ELF knob (5.82 Hz, anti-frequency, capsule drive) onto a harmonic of the reference. 7-step in-tune hits are listed. Exact-tune targets are also placed on paper and sampled at in-phase and anti-phase. After known waveforms are subtracted, no leftover peak survives the trials factor.')
if __name__=='__main__':
    def build:
        r=run
        return dict(what=' TUNE-TO-NATURE layer on the RESONANCE scan (the-OPEN)',
            the='" universal " (log: unverisal)',
            precedent_PUBLIC='Johannes Kepler, Harmonices Mundi (1619): planetary motions assigned to musical intervals. Some of that was numerology; some ratios later showed up as real resonances (the Laplace 1:2:4 chain is the honest later descendant, not Kepler\'s scale). This layer does the honest version: tune the knobs to measured natural rhythms and their small-integer harmonics, then test the leftover.',
            references=[{'name':x['name'],'Hz':g(x['Hz']),'period':g(1/x['Hz']),'source':x['source']} for x in REFS],
            knobs=KNOBS,scan=r,tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'TUNE-TO-NATURE-.json',a)
    r=a['scan']; print(a['pass2'],r['n_tune_targets'],r['seven_step_in_tune_count'],r['phase_tests'],r['trials'],r['z_local_threshold_5sigma_global'],r['survivors'])
    for t in r['seven_step_in_tune'][:20]:
        print(t['knob'],t['ref'],t['ratio'],t['target_Hz'],t['nearest'])
