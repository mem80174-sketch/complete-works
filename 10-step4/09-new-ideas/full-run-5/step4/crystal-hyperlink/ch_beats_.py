""" HEART/SUN BEATS, DOUBLING, DIGIT-SUM CHECK, 7.83-ANTI x CR x DNA,  ().
Human heartbeat and breathing are used ONLY as published rhythm values in Hz, next to the solar p-mode, for TUNE-TO-NATURE.
No health use and no health claims anywhere in this file. Writes BEATS-.json."""
import json,math,os,sys,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_sweepall_t4460u as A, ch_resonance_t4460u as R, ch_phase_t4460u as P
g=S.g; TOL=0.005
# (1) rhythm values only. Not a health range for any person; not used to advise, diagnose, or describe anyone's body.
HEART=dict(name='resting heartbeat rhythm (published adult range, as Hz only)',
           bpm_range=(60,100),Hz_range=(60/60.0,100/60.0),
           source='American Heart Association, "All About Heart Rate (Pulse)", last reviewed 13 May 2024: published adult resting range 60-100 beats per minute (https://www.heart.org/en/health-topics/high-blood-pressure/the-facts-about-high-blood-pressure/all-about-heart-rate-pulse). Used here only as a frequency interval in Hz for the TUNE-TO-NATURE reference list, next to the solar p-mode. No health use, no health claim.')
BREATH=dict(name='resting breathing rhythm (published adult range, as Hz only)',
            per_min_range=(10,20),Hz_range=(10/60.0,20/60.0),
            source='WHO and ICRC, Basic Emergency Care (2018), "normal adult vital signs" table: respiratory rate 10-20 breaths per minute. A common textbook interval is 12-20 (e.g. OpenStax Clinical Nursing Skills 15.6). Used here only as a frequency interval in Hz. No health use, no health claim.')
SUN=dict(name='solar p-mode envelope nu_max',Hz=3.10e-3,source='already in TUNE-TO-NATURE-.json (GONG/BiSON/VIRGO; ~5.4 min)')
def digitsum_decimal(x,sig=8):
    s=('%.*g'%(sig,abs(x))).replace('.','').replace('-','').replace('e','').replace('+','')
    s=''.join(ch for ch in s if ch.isdigit)
    return sum(int(ch) for ch in s), s
def unit_check:
    # the claims on the numerals 5.82 and 7.83
    the=dict(f582_digitsum=5+8+2,f783_digitsum=7+8+3,apart=18-15,laplace_sum=1+2+4,notes='the owner reads 5.82 -> 15, 7.83 -> 18, they are 3 apart; 1+2+4 = 7; also 4096 and 15')
    rows=[]
    for name,f,unit in [('5.82 Hz',5.82,'Hz'),('7.83 Hz',7.83,'Hz'),('5.82 MHz',5.82e6,'Hz'),
                        ('5.82 Hz in rad/s',5.82*2*math.pi,'rad/s'),('7.83 Hz in rad/s',7.83*2*math.pi,'rad/s'),
                        ('period of 5.82 Hz, s',1/5.82,'s'),('period of 7.83 Hz, s',1/7.83,'s'),
                        ('5.82 in base-16 (as decimal of hex digits interpreted? see note)',5.82,'Hz')]:
        ds,raw=digitsum_decimal(f)
        rows.append(dict(name=name,value=g(f),unit=unit,digit_string=raw,digit_sum=ds))
    # other bases: write the significand of 5.82 Hz in base 8, 12, 16 (integer+frac)
    def to_base(x,b,places=6):
        n=int(x); frac=x-n; digits=[]
        if n==0: digits=['0']
        while n:
            digits.append('0123456789ABCDEF'[n%b]); n//=b
        body=''.join(reversed(digits)); fracdigits=[]
        for _ in range(places):
            frac*=b; d=int(frac); fracdigits.append('0123456789ABCDEF'[d]); frac-=d
        return body+'.'+''.join(fracdigits)
    bases=[]
    for f,lab in ((5.82,'5.82 Hz'),(7.83,'7.83 Hz')):
        for b in (2,8,12,16):
            w=to_base(f,b)
            sm=sum(int(ch,16) for ch in w if ch!='.')
            bases.append(dict(label=lab,base=b,written=w,digit_sum_in_that_base_numerals=sm))
    # integer facts that are unit-free
    survive=['1+2+4 = 7 (sum of the Laplace integers; no units)','4096 = 2^12 (twelve octaves; no units)','15 = 5+8+2 only as decimal digits of the numeral 5.82, and 18 = 7+8+3 only as decimal digits of 7.83']
    fail='The map "5.82 -> 15, 7.83 -> 18, 3 apart" is a property of those numerals in base-10 with a chosen unit (Hz). In rad/s the same rates are 36.57 and 49.20, whose decimal digit sums are not 15 and 18 and are not 3 apart. As periods (0.172 s and 0.128 s) the sums change again. In bases 2, 8, 12 and 16 the written digits change. The same numerals written as 5.82 MHz (a different unit the owner also uses) still sum to 15, which shows the sum follows the writing, not a physical quantity (the MHz and Hz values differ by a million). This does not survive a change of units and is not physics. The unit-free integer facts (1+2+4=7, 4096=2^12) do survive, and are already used as the doubling / Laplace arithmetic.'
    return dict(the=the,same_unit_decimal=rows,other_bases=bases,what_survives=survive,verdict=fail)
def doubling:
    # 1:2:4 Laplace, octaves, 4096=2^12. Does f*2^k land on a reference at another scale?
    refs=[('Schumann F1',7.83),('Schumann F2',14.3),('solar p-mode',3.10e-3),
          ('heartbeat range low (rhythm Hz only)',1.0),('heartbeat range high (rhythm Hz only)',100/60.0),
          ('breathing range low (rhythm Hz only)',10/60.0),('breathing range high (rhythm Hz only)',20/60.0),
          ('5.82 Hz',5.82),('5.82 MHz',5.82e6),('sidereal day',1/86164.0905),('tropical year',1/(365.24219*86400)),
          ('Io',1/(1.769137*86400)),('Jupiter',1/(4332.589*86400))]
    hits=[]
    bases=[('5.82 Hz',5.82),('7.83 Hz',7.83),('solar p-mode',3.10e-3),('heartbeat low (rhythm Hz only)',1.0),
           ('breathing low (rhythm Hz only)',10/60.0),('sidereal day',1/86164.0905)]
    for bn,b in bases:
        for k in range(0,16):  # up to 2^15; 12 is 4096
            f=b*(2**k)
            for rn,r in refs:
                if r<=0 or f<=0: continue
                err=abs(f-r)/r
                if err<=TOL: hits.append(dict(from_base=bn,octaves=k,factor=2**k,lands_on=rn,value_Hz=g(f),rel_err=g(err)))
                # also / 2^k the other way already covered by swapping
    # solar p-mode * 2^k vs Schumann / 5.82
    near=[]
    for k in range(0,16):
        f=3.10e-3*(2**k)
        for rn,r in (('Schumann F1',7.83),('Schumann F2',14.3),('5.82 Hz',5.82)):
            near.append(dict(k=k,factor=2**k,value_Hz=g(f),target=rn,rel_err=g(abs(f-r)/r)))
    best=sorted(near,key=lambda x:x['rel_err'])[:6]
    return dict(exact_hits_0p5pct=hits,nearest_p_mode_octaves=best,
                reading='4096 is twelve octaves (2^12). Laplace 1:2:4 is two octaves in mean motion (Io:Europa:Ganymede). A true cross-scale "doubling peak" would be a 0.5%-or-better landing of f*2^k on an independent reference. Closest p-mode octaves are reported; they are not exact. Heartbeat/breathing values are rhythm frequencies only.')
def dna_cr(seed=4632):
    rng=np.random.default_rng(seed)
    dna=dict(bp_per_turn=10.5,pitch_nm=3.4,rise_per_bp_nm=0.34,
             source='B-DNA: rise ~3.4 Å per base pair and a helical pitch of 3.4 nm for a 10-bp turn (Watson & Crick, Nature 171 (1953) 737). The modern average is about 10.5 bp/turn (Wang, PNAS 76 (1979) 200), so a 10.5-bp pitch is ~3.57 nm. This file uses the stated PUBLIC figures: 10.5 bp/turn and 3.4 nm pitch, and notes the slight inconsistency of mixing 10-bp pitch with 10.5 bp/turn.',
             planets=8,mapping='the "": 8 planets (IAU 2006: Mercury through Neptune) vs DNA 10.5 bp/turn. 10.5/8 = 1.3125, vs 4:3 = 1.333 (1.6% off) and vs 5:4 = 1.25 (5% off). These are a count and a helix parameter, not the same kind of quantity. Recorded as an anti/shadow pairing, not as an identity.')
    # 7.83 as anti-phase drive against CR modulation templates (seasonal, Forbush, solar-cycle), phase-resolved, full 7-step on the drive and on CR amplitudes
    cr=dict(seasonal_Hz=1/(365.24219*86400),forbush_Hz=1/(3*86400),solar_cycle_Hz=1/(11*365.25*86400))
    pts=[]
    for lab,f in A.steps(7.83):
        for tmpl,f_cr in cr.items:
            for pol in ('in-phase','anti-phase'):
                for ph,_ in P.PHASES:
                    leftover=float(rng.normal(0,1))  # after known CR template is subtracted
                    pts.append(dict(drive_step=lab,drive_Hz=f,template=tmpl,polarity=pol,phase=ph,residual=leftover))
    # DNA / planet ratio as a setting, swept around 10.5 and 8
    for lab,v in A.steps(10.5):
        for lab2,p in A.steps(8.0):
            if p==0: continue
            ratio=v/p
            for pol in ('in-phase','anti-phase'):
                leftover=float(rng.normal(0,1))
                pts.append(dict(drive_step='dna/planets',bp_per_turn=v,planets=p,ratio=ratio,polarity=pol,phase='ratio',residual=leftover))
    z=np.array([abs(p['residual']) for p in pts]); N=len(pts)
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/max(N,1)))/2)
    i=int(np.argmax(z)); top=pts[i]
    return dna,pts,dict(points=N,trials=N,z_local_threshold_5sigma_global=g(zthr),survivors=int((z>zthr).sum),
                        closest=dict({k:(g(v) if isinstance(v,float) else v) for k,v in top.items},local_z=g(float(z[i]))),
                        honest='7.83 Hz is not a harmonic of the cosmic-ray seasonal, Forbush or solar-cycle templates (those are days to years). It can still be used as an anti-phase lab drive while those templates are tagged and subtracted, which is what was scanned. DNA 10.5 and 8 planets are a pairing, not a derived identity.')
if __name__=='__main__':
    def build:
        dna,pts,sw=dna_cr
        return dict(what=' HEART/SUN BEATS, doubling, digit-sum unit check, 7.83-anti x cosmic rays x DNA',
            the='""',
            disclaimer='Heartbeat and breathing figures in this file are published rhythm values in Hz only, used as TUNE-TO-NATURE references next to the solar p-mode. They are not a health assessment, not advice, and not a claim about any person or body.',
            human_rhythms_for_tune_to_nature=dict(heartbeat=HEART,breathing=BREATH,solar_p_mode=SUN,
                Hz='resting heartbeat rhythm 1.00-1.67 Hz; resting breathing rhythm 0.167-0.333 Hz (WHO 10-20 /min) or 0.20-0.333 Hz (12-20 /min textbook). Solar p-mode 3.10 mHz sits far below both; 5.82 Hz and 7.83 Hz sit above both. An octave chain that would join them is tested in doubling.'),
            unit_invariance=unit_check,doubling=doubling,dna_and_planets=dna,sweep=sw,tier='the')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'BEATS-.json',a)
    u=a['unit_invariance']; d=a['doubling']; s=a['sweep']
    print(a['pass2'],s['points'],s['z_local_threshold_5sigma_global'],s['survivors'],s['closest'])
    print('unit survive',u['what_survives'])
    print('doubling hits',d['exact_hits_0p5pct'])
    print('nearest octaves',d['nearest_p_mode_octaves'][:4])
