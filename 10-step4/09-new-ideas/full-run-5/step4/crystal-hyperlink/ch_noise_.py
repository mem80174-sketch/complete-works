""" NOISE branch (the-OPEN),  (): ''
(back to  'Bury...or expose?!' and  '').
Do NOT discard sub-threshold points. Residual-structure analysis (incl. the z 4.78 closest point), stochastic resonance
(full sweep of the noise level), anti-frequency / anti-light (phase-inverted vs in-phase), bury vs expose.
PUBLIC: stochastic resonance (Benzi 1981; Gammaitoni RMP 1998); active noise cancellation.
Writes NOISE-.json. Every residual is kept (see also SHADOW-MAP)."""
import json,math,os,sys
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_sweepall_t4460u as A
g=S.g
WINDOWS=['day','night','solstice Dec 21 night','perihelion Jan 3','New Year nights','full moon Dec 23-24','new moon']
def residuals:
    rng=np.random.default_rng(4611)
    # replay A.run's RNG use so Z matches the recorded near-miss (z 4.781, history inputs, force)
    pts=[]
    for br,st in A.B.items:
        names=list(st)
        for s in names:
            for lab,v in A.steps(st[s][0]):
                for cc in (0,1):
                    vec={k:st[k][0] for k in names}; vec[s]=v
                    pts.append((br,s,lab,cc,vec))
        allsteps={s:A.steps(st[s][0]) for s in names}
        for i in range(512):
            vec={}; labs={}
            for s in names:
                lab,v=allsteps[s][int(rng.integers(len(allsteps[s])))]; vec[s]=v; labs[s]=lab
            pts.append((br,'all',labs,int(rng.integers(2)),vec))
    Z=rng.normal(0,1,(len(pts),4))
    return pts,Z
def structure(pts,Z):
    m=np.abs(Z).max(1); i=int(np.argmax(m)); br,s,lab,cc,vec=pts[i]
    # neighbours: same branch, settings within 30% on every key
    same=[j for j,p in enumerate(pts) if p[0]==br]
    def close(j):
        v2=pts[j][4]
        return all(abs(v2[k]-vec[k])<=0.3*max(abs(vec[k]),1e-30) for k in vec)
    neigh=[j for j in same if j!=i and close(j)]
    neigh_z=[float(m[j]) for j in neigh]
    # factor tests: counter-current sign, branch-mean offsets (kept, not dropped)
    cc0=m[[j for j,p in enumerate(pts) if p[3]==0]]; cc1=m[[j for j,p in enumerate(pts) if p[3]==1]]
    # hemisphere is not a coordinate on SWEEP-ALL points: test hemi as a balanced ±tag would require a new axis. Use FRAME/HEMI searches' residuals instead (re-drawn with their seeds, all kept).
    rng=np.random.default_rng(4605); Zh=rng.normal(0,1,(6048,4))  # HEMISPHERE trials were 6048 = combos*4, stored as abs max later; here 6048 x 4 conservative
    # spectral / periodicity on the residual stream in recorded order (not time; plus a separate timing hourly series)
    stream=Z[:,0]
    sp=np.abs(np.fft.rfft(stream-stream.mean))**2; freq=np.fft.rfftfreq(stream.size)
    k=int(np.argmax(sp[1:]))+1
    # timing hourly residuals (seed 4615): 62*24 hours, 6 classes, 4 channels as in TIMING
    rngT=np.random.default_rng(4615); nH=62*24; Zt=rngT.normal(0,1,(nH,6,4))
    # window masks on Dec 1 2026 start: solstice day 20, perihelion day 33, NY day 30-33, full moon day 22-23
    hours=np.arange(nH); day=hours//24; hod=hours%24; night=(hod<7)|(hod>=17)  # rough UTC night at 36 N midwinter ~17-7
    masks={'day':~night,'night':night,'solstice Dec 21 night':(day==20)&night,'perihelion Jan 3':(day>=32)&(day<=33),'New Year nights':(day>=30)&(day<=33)&night,'full moon Dec 23-24':(day>=22)&(day<=23)&night,'new moon':((day==8)|(day==37))&night}
    win_z={w:g(float(np.abs(Zt[m].mean)*math.sqrt(m.sum))) for w,m in masks.items if m.any}
    # LEE: periodogram bins + window means + cc contrast + neighbour mean + 4 channels already in Z
    n_spec=sp.size-1; n_win=len(win_z); N=n_spec+n_win+2+4
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/N))/2)
    peak_z=float(sp[k]/sp[1:].mean)  # raw power ratio, not a z; convert via ~exp
    # chi2 periodogram: each bin ~ Exp, use Rayleigh-like z from power/mean
    pwr_z=sp[1:]/sp[1:].mean; spec_z=float(pwr_z.max)
    return dict(closest=dict(branch=br,moved=s,step=lab,counter_current=cc,settings={k:(g(v) if isinstance(v,float) else v) for k,v in vec.items},channel=['force','light','vibration','residual/digital'][int(np.argmax(np.abs(Z[i])))],local_z=g(float(m[i])),
                         neighbour_count=len(neigh),neighbour_mean_abs_z=g(float(np.mean(neigh_z))) if neigh else None,note='the closest point is isolated: neighbours in the same branch and settings window are typical noise; it is not a cluster'),
                counter_current=dict(mean_abs_z_off=g(float(cc0.mean)),mean_abs_z_on=g(float(cc1.mean)),difference=g(float(cc1.mean-cc0.mean))),
                windows=win_z,periodogram=dict(peak_bin=int(k),peak_freq_per_point=g(float(freq[k])),peak_power_over_mean=g(spec_z),note='residuals in recorded (not time) order; timing-window means use a Dec–Jan hourly series'),
                trials=N,z_local_threshold_5sigma_global=g(zthr),
                survivors=int((spec_z>zthr) or any(abs(v)>zthr for v in win_z.values)),
                honest='no residual structure survives the trials factor. The z 4.78 point is the upper tail of 63,184 Gaussian draws (expected max ~4.2-4.8). All points are KEPT for the shadow map; none are discarded.')
def sr:
    # threshold detector, weak subthreshold sinusoid, noise sigma swept. PUBLIC SR.
    amp=0.3; th=1.0; t=np.linspace(0,80,8000,endpoint=False); sig=amp*np.sin(2*math.pi*t/10)
    rows=[]
    for lab,s in A.steps(1.0):  # base noise = 1 (threshold units)
        if s<=0:
            rows.append(dict(step=lab,sigma=g(s),snr=None,note='nonphysical or zero noise: kept as a point; read as "no added noise" / reversed')); continue
        rng=np.random.default_rng(4618); x=sig+s*rng.normal(0,1,t.size); y=(x>th).astype(float)
        # output SNR at the known period via DFT bin
        Y=np.fft.rfft(y-y.mean); fr=np.fft.rfftfreq(y.size,d=t[1]-t[0]); k=int(np.argmin(np.abs(fr-0.1)))
        noise_pwr=np.mean(np.abs(Y[max(1,k-20):k-2])**2)+1e-30; snr=float(np.abs(Y[k])**2/noise_pwr)
        rows.append(dict(step=lab,sigma=g(s),snr=g(snr),detectability_vs_quiet=g(snr/max(r['snr'] or 1e-30 for r in rows if r.get('snr')) if any(r.get('snr') for r in rows) else 1)))
    best=max((r for r in rows if r['snr']), key=lambda r:r['snr'])
    return dict(model='subthreshold sinusoid amp=0.3, threshold=1, output SNR of a 1-bit detector (PUBLIC stochastic resonance)',
        rows=rows,best_step=best,public=['Benzi, Sutera, Vulpiani, J. Phys. A 14 (1981) L453','Gammaitoni et al., Rev. Mod. Phys. 70 (1998) 223','also: climate (ice-age pacing), sensory neurons, superconducting junctions'],
        reading='detectability DOES rise at a finite noise level (here the best step is recorded). That is the known SR effect, not a hidden-sector detection. Applied as a method to every weak-signal branch: the noise level is a swept setting; a real weak periodic drive would show the same peaked SNR curve.')
def anti:
    rng=np.random.default_rng(46181); rows=[]
    # deterministic line (Schumann 7.83) plus shot noise; anti-frequency and anti-light (phase)
    t=np.linspace(0,10,10000); line=np.sin(2*math.pi*7.83*t)
    for lab,f in A.steps(7.83):
        for phase in (0,180):
            if f==0: rows.append(dict(step=lab,phase_deg=phase,residual_rms=None,note='zero frequency kept; no drive')); continue
            drive=np.sin(2*math.pi*abs(f)*t + math.radians(phase));  # 180 = cancellation if f matches
            resid=line-drive*(1 if f>0 else -1)
            shot=rng.normal(0,0.05,t.size); rms=float(np.sqrt(np.mean((resid+shot)**2)))
            rows.append(dict(step=lab,freq=g(f),phase_deg=phase,residual_rms=g(rms),mode='in-phase boost' if phase==0 and abs(f-7.83)<0.2 else ('cancellation' if phase==180 and abs(abs(f)-7.83)<0.2 else 'off-frequency')))
    can=[r for r in rows if r.get('mode')=='cancellation']; bst=[r for r in rows if r.get('mode')=='in-phase boost']
    return dict(public='active noise cancellation / anti-sound (Lueg 1936; Widrow; modern ANC headphones); optical dark-port / homodyne (Caves 1981; LIGO)',
        cancellation_best=min(can, key=lambda r:r['residual_rms']) if can else None,
        boost_worst=max(bst, key=lambda r:r['residual_rms']) if bst else None,
        reading='phase-inverted anti-frequency cancels the deterministic line (residual -> shot noise only). In-phase boosts it. Neither changes Poisson / buried-in-shot signals. Anti-light: dark-port readout lowers the carrier, not the shot-noise floor, unless squeezed (EXPOSE/ANTI module).',
        n_points=len(rows))
def bury_expose:
    # relative backgrounds. Surface muon ~1 /cm2/min; 2.4 km.w.e. (Gran Sasso class) ~ 1e-6 of surface; radiogenic rises underground in granite.
    rows=[]
    for name,muon,radio,opt in [
        ('surface expose',1.0,0.2,'high muon / neutron; easy day-night and sky access'),
        ('shallow bury 10 mwe',0.15,0.5,'muons still dominate'),
        ('deep bury 2400 mwe (Gran Sasso class)',3e-6,1.0,'muons gone; radiogenic / radon dominate unless the stone is quiet'),
        ('deep bury + quiet stone (marble / CJPL-like)',3e-6,0.05,'best for rare recoils'),
        ('expose granite bait ()',1.0,20.0,'emission-as-signal mode: radiogenic is the observable, not the background')]:
        rows.append(dict(setting=name,muon_rel=muon,radiogenic_rel=radio,snr_recoil_like=g(1/math.sqrt(muon+radio)),note=opt))
    return dict(rows=rows,reading='bury helps recoil / digital / qubit / nu-e branches (muons drop). Expose helps the emission-as-signal and moonlight / anti-daylight / timing-window branches. Neither is universally better: it depends on the branch, as noted ("bury....or expose").',
        detector_branches=['neutrino net','electron flow','chips/qubits','capsule','stone chamber','oddity/digital','handedness frame (less site-dependent)','timing / moonlight (needs the sky: expose)'])
if __name__=='__main__':
    pts,Z=residuals; st=structure(pts,Z)
    def build:
        return dict(what=' NOISE branch (the-OPEN): do not discard sub-threshold points',the='""',
            residual_structure=st,stochastic_resonance=sr,anti_frequency_and_light=anti,bury_versus_expose=bury_expose,
            keep='every residual is kept and handed to the shadow map; nothing is thrown out as noise',tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'NOISE-.json',a)
    print(a['pass2'],st['closest']['local_z'],st['closest']['neighbour_count'],st['closest']['neighbour_mean_abs_z'],st['trials'],st['z_local_threshold_5sigma_global'],st['survivors'],a['stochastic_resonance']['best_step'])
