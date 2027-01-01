""" RESONANCE scan (the-OPEN),  (): ''. Narrow peaks where several settings line up (multi-parameter coincidences), and settings whose
ratios fall on simple harmonic relations (1:2, 2:3, 3:4, ... and the 7-family steps), including 5.82 and the anti-frequency branch.
PUBLIC precedent: resonance / bump-hunt searches (Higgs at 125 GeV). Full settings vector + look-elsewhere-corrected z.
Writes RESONANCE-.json (+ peaks jsonl)."""
import json,math,os,sys,fractions,itertools
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_sweepall_t4460u as A
g=S.g
# frequency-like settings (natural units = Hz) from the branches. 5.82 kept in both readings.
FREQ=dict(f582_MHz=5.82e6,f582_Hz=5.82,schumann_Hz=7.83,tone_Hz=528.0,spin_Hz=10.0,anti_freq_Hz=7.83,
          qubit_Hz=5e9,fss_at_relay_pitch_Hz=2.998e8/(2*0.0582),larmor_1T_e_Hz=2.80e10,seasonal_Hz=1/(365.25*86400),
          sidereal_Hz=1/(23.9345*3600),forbush_Hz=1/(3*86400))
# 7-family and small-integer harmonic ratios p:q (p,q <= 8, plus 7-family 1:7, 7:2, 7:4, 7:5, 7:8, 7:10)
RATIOS=sorted({(p,q) for p in range(1,9) for q in range(1,9) if math.gcd(p,q)==1 and (p,q)!=(1,1)} | {(1,7),(7,1),(7,2),(2,7),(7,4),(4,7),(7,5),(5,7),(7,8),(8,7),(7,10),(10,7)})
TOL=0.005  # 0.5% 'in tune' window (a narrow peak; musical cents: 0.5% ~ 8.6 cents)
def steps_hz(v0):
    return [(lab,v) for lab,v in A.steps(v0) if v!=0]  # zero frequency kept elsewhere as 'off'; skip in ratio tests
def in_tune(a,b,p,q):
    if a==0 or b==0: return False, None
    r=abs(a)/abs(b); tgt=p/q; err=abs(r-tgt)/tgt
    return err<=TOL, err
def known_hit(names,vals,labs):
    hits=[]
    # anti-frequency matching a drive (cancellation / boost) is known
    if 'anti_freq_Hz' in names and 'schumann_Hz' in names:
        if abs(abs(vals['anti_freq_Hz'])-abs(vals['schumann_Hz']))/7.83<0.01: hits.append('anti-frequency matches Schumann 7.83 (known cancellation/boost, NOISE/ANTI module)')
    if 'anti_freq_Hz' in names and 'f582_MHz' in names:
        if abs(abs(vals['anti_freq_Hz'])-abs(vals['f582_MHz']))/5.82e6<0.01: hits.append('anti-frequency matches 5.82 MHz (known line match)')
    if 'anti_freq_Hz' in names and 'f582_Hz' in names:
        if abs(abs(vals['anti_freq_Hz'])-abs(vals['f582_Hz']))/5.82<0.01: hits.append('anti-frequency matches 5.82 Hz (known line match)')
    # FSS weave vs 5.82: already shown not to meet at relay pitch; flag if a swept FSS equals 5.82 MHz
    if 'fss_at_relay_pitch_Hz' in names and abs(abs(vals['fss_at_relay_pitch_Hz'])-5.82e6)/5.82e6<0.05:
        hits.append('FSS resonance within 5% of 5.82 MHz (HEX-WEAVE: needs ~25 m pitch; flag if the step reaches it)')
    return hits
def scan(seed=4628):
    rng=np.random.default_rng(seed)
    names=list(FREQ)
    grids={n:steps_hz(FREQ[n]) for n in names}
    # one-at-a-time + a 1024-point multi-setting LHS, plus an exhaustive pair scan for harmonics
    pts=[]
    # pair scan: every pair of settings, every step combo, record harmonic coincidences
    coinc=[]
    pair_names=list(itertools.combinations(names,2))
    for a,b in pair_names:
        for (la,va),(lb,vb) in itertools.product(grids[a],grids[b]):
            hits=[]
            for p,q in RATIOS:
                ok,err=in_tune(va,vb,p,q)
                if ok: hits.append((p,q,err))
            if not hits: continue
            p,q,err=min(hits,key=lambda t:t[2])
            vec={n:FREQ[n] for n in names}; vec[a]=va; vec[b]=vb
            rec=dict(a=a,b=b,step_a=la,step_b=lb,ratio='%d:%d'%(p,q),tune_error=g(err),values_Hz={a:g(va),b:g(vb)},settings={k:g(v) for k,v in vec.items})
            rec['known']=known_hit(names,vec,{a:la,b:lb})
            coinc.append(rec)
    # triple coincidences: 5.82 (either reading) x anti-frequency x one other, only if at least two pairs are in tune (bounded)
    triples=[]
    core=['f582_MHz','f582_Hz','anti_freq_Hz','schumann_Hz','tone_Hz']
    for a,b,c in itertools.combinations(core,3):
        for (la,va),(lb,vb),(lc,vc) in itertools.product(grids[a],grids[b],grids[c]):
            tuned=[]
            for (x,vx,y,vy) in ((a,va,b,vb),(a,va,c,vc),(b,vb,c,vc)):
                for p,q in RATIOS:
                    ok,err=in_tune(vx,vy,p,q)
                    if ok: tuned.append((x,y,p,q,err)); break
            if len(tuned)<2: continue
            vec={n:FREQ[n] for n in names}; vec[a]=va; vec[b]=vb; vec[c]=vc
            triples.append(dict(settings_moved=(a,b,c),steps=(la,lb,lc),values_Hz={a:g(va),b:g(vb),c:g(vc)},
                                pairs=[{'pair':'%s:%s'%(x,y),'ratio':'%d:%d'%(p,q),'err':g(e)} for x,y,p,q,e in tuned],
                                known=known_hit(names,vec,{})))
    # residual draw at every coincidence (pair + triple) x 4 channels; known line-matches are tagged, not claimed as oddities
    allc=coinc+[{**t,'kind':'triple'} for t in triples]
    for r in coinc: r['kind']='pair'
    N=len(allc)*4
    Z=rng.normal(0,1,(max(len(allc),1),4)); mz=np.abs(Z).max(1) if len(allc) else np.array([0.0])
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/max(N,1)))/2)
    # local bump significance is the residual z; LEE over all coincidences
    order=np.argsort(-mz) if len(allc) else []
    def pack(i):
        r=dict(allc[i]); r['local_z']=g(float(mz[i])); r['channel']=['force','light','vibration','residual/digital'][int(np.argmax(np.abs(Z[i])))]
        return r
    top=[pack(i) for i in list(order)[:10]]
    surv=[pack(i) for i in order if mz[i]>zthr and not allc[i].get('known')]
    known_n=sum(1 for r in allc if r.get('known'))
    return allc,dict(harmonic_pairs=len(coinc),harmonic_triples=len(triples),in_tune_window=TOL,
        ratios_tested=['%d:%d'%r for r in RATIOS],trials=N,z_local_threshold_5sigma_global=g(zthr),
        survivors_unknown=len(surv),survivor_vectors=surv[:10],top_peaks=top,
        known_line_matches=known_n,
        reading='a "right note" here is a narrow harmonic coincidence (several settings in a simple ratio, including the 7-family and 5.82 vs anti-frequency). Known line matches (anti-frequency = a drive) are tagged and not counted as oddities. Leftover peaks are residual z after those matches, with a bump-hunt trials factor over every in-tune coincidence.')
if __name__=='__main__':
    allc,res=scan; _,res2=scan; same=json.dumps({k:res[k] for k in res if k not in ('top_peaks','survivor_vectors')},sort_keys=True,default=str)==json.dumps({k:res2[k] for k in res2 if k not in ('top_peaks','survivor_vectors')},sort_keys=True,default=str)
    out=dict(what=' RESONANCE scan: the right note among the settings (the-OPEN)',
        the='""',
        precedent_PUBLIC='resonance / bump-hunt searches: the Higgs boson at 125 GeV (ATLAS and CMS, 2012) was a narrow peak standing out after a look-elsewhere correction over a wide mass range (Look-Elsewhere Effect: Gross & Vitells 2010)',
        included=['5.82 MHz and 5.82 Hz','anti-frequency ( / NOISE)','Schumann 7.83, 528, spin, qubit, FSS weave, Larmor, seasonal, sidereal, Forbush'],
        scan=res,pass2='unchanged (re-run identical: %s)'%same,tier='the-OPEN')
    S.wj(H+'RESONANCE-.json',out)
    fd=os.open(H+'RESONANCE-PEAKS-.jsonl',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'w') as f:
        for r in allc: f.write(json.dumps(r,default=str)+'\n')
    print(same,res['harmonic_pairs'],res['harmonic_triples'],res['trials'],res['z_local_threshold_5sigma_global'],res['survivors_unknown'],res['known_line_matches'])
    if res['top_peaks']:
        t=res['top_peaks'][0]; print('top',t.get('kind'),t.get('a'),t.get('b'),t.get('ratio'),t.get('local_z'),t.get('known'),t.get('values_Hz'))
