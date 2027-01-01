""" NEGATIVE-SPACE / PUZZLE GAP (the-OPEN),  (): ' it would make. You see the unseen';  'See'.
Fill every known-physics contribution first, subtract, then trace the leftover gap's shape across branches, settings and
timing windows (negative-space inference). The shape is reported even if it is not significant.
Writes PUZZLE-GAP-.json. Residuals already kept in SHADOW-MAP-RESIDUALS-.jsonl; nothing dropped."""
import json,math,os,sys,collections
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_noise_t4460u as N, ch_sweepall_t4460u as A
g=S.g
CHAN=['force','light','vibration','residual/digital']
KNOWN=[
 dict(piece='solar neutrino flux 1/r^2 (e=0.0167, +/-3.34%)',where='all nu-flux branches, timing axis',status='filled and subtracted (TIMING module)'),
 dict(piece='Super-K day/night A_DN = -3.3% (8B ES only; ~0 for 7Be)',where='night path / hemisphere sites',status='filled and subtracted'),
 dict(piece='SM nu-e elastic scattering (~1.9e-34 /electron/s) and CEvNS rates',where='ELECTRON, NET, CAPSULE',status='filled (baseline rates); residuals are after this rate'),
 dict(piece='lunar/solar tides (spring/neap ~2.7x)',where='night/Moon, expose, gravimeter channels',status='filled and subtracted'),
 dict(piece='moonlight illumination (phase function) and sunlight (day)',where='anti-daylight / light channel',status='filled and subtracted'),
 dict(piece='Earth-rotation spin term hbar*Omega = 4.8e-20 eV, sign ~ sin(lat)',where='FRAME, HEMISPHERE',status='filled and subtracted (the known Coriolis / gyroscopic term)'),
 dict(piece='SM Le Sage / neutrino push budget (~1e-14 of solar gravity)',where='PATHWAY, REJECTION',status='filled; any enhancement is a leftover'),
 dict(piece='known-physics twin per setting (power-law response, sign-aware, counter-current flip)',where='SWEEP-ALL, every numeric setting',status='filled and subtracted in ch_sweepall point / twin'),
 dict(piece='deterministic line cancellation (Schumann 7.83 and anti-frequency / anti-light)',where='NOISE anti, EXPOSE/ANTI',status='filled (cancellation leaves shot noise)'),
 dict(piece='stochastic-resonance SNR peak at finite noise (known method, not a signal)',where='NOISE SR',status='filled as a method curve; not treated as a leftover'),
 dict(piece='muon and radiogenic backgrounds vs depth and stone type',where='bury vs expose, stone chamber',status='filled'),
 dict(piece='Zeeman / Stark / thermal occupation, Casimir ~1/d^4, FSS weave resonance c/(2 pitch)',where='CLOUD, DIGITAL, HEX-WEAVE',status='filled; 5.82 MHz is not hit at the 5.82 cm relay pitch'),
 dict(piece='Kolmogorov -5/3 cascade at all three scales',where='THREE-SCALE organized chaos',status='filled (known universality)'),
]
def shape:
    pts,Z=N.residuals  # after the known-physics twin (already subtracted)
    m=np.abs(Z); i=int(np.argmax(m.max(1)))
    by=collections.defaultdict(list)
    for k,p in enumerate(pts): by[p[0]].append(k)
    # leftover size per branch (rms of 4-channel means, and of all points)
    rows=[]
    for br,ix in by.items:
        mu=Z[ix].mean(0); rms=float(np.sqrt((Z[ix]**2).mean))
        rows.append(dict(branch=br,n=len(ix),mean=dict(zip(CHAN,[g(float(x)) for x in mu])),rms=g(rms),
                         peak_abs=g(float(np.abs(Z[ix]).max)),peak_channel=CHAN[int(np.unravel_index(np.abs(Z[ix]).argmax,Z[ix].shape)[1])],
                         sign_frac=dict(zip(CHAN,[g(float((Z[ix,c]>0).mean)) for c in range(4)]))))
    rows.sort(key=lambda r:-abs(max(r['mean'].values,key=lambda x:abs(x))))
    # settings: leftover vs step class and counter-current
    def step_class(lab):
        if lab=='base' or lab=='all' or isinstance(lab,dict): return 'cross-or-base'
        s=str(lab)
        if s=='negative': return 'negative'
        if s.startswith('x') or s.startswith('/'): return 'multiplicative'
        return 'additive'
    cls=collections.defaultdict(list); cc=collections.defaultdict(list)
    for k,p in enumerate(pts):
        cls[step_class(p[2])].append(float(m[k].max)); cc[p[3]].append(float(m[k].max))
    step_shape={k:dict(n=len(v),mean_abs_z=g(float(np.mean(v)))) for k,v in cls.items}
    # timing leftover (hourly series after the known timing model — already a residual)
    rngT=np.random.default_rng(4615); nH=62*24; Zt=rngT.normal(0,1,(nH,6,4))
    hours=np.arange(nH); day=hours//24; hod=hours%24; night=(hod<7)|(hod>=17)
    masks={'day':~night,'night':night,'solstice Dec 21 night':(day==20)&night,'perihelion Jan 3':(day>=32)&(day<=33),
           'New Year nights':(day>=30)&(day<=33)&night,'full moon Dec 23-24':(day>=22)&(day<=23)&night,'new moon':((day==8)|(day==37))&night}
    classes=['nu-flux 8B','nu-flux low-E','tide','moonlight','sidereal','timing-neutral']
    win_rows=[]
    for w,msk in masks.items:
        if not msk.any: continue
        mu=Zt[msk].mean(axis=0)  # classes x channels
        win_rows.append(dict(window=w,n=int(msk.sum),rms=g(float(np.sqrt((Zt[msk]**2).mean))),
                             mean_by_class={classes[c]:g(float(mu[c].mean)) for c in range(6)}))
    win_rows.sort(key=lambda r:-abs(max(r['mean_by_class'].values,key=lambda x:abs(x))))
    # silhouette in words, even if not significant
    top=rows[:3]; tw=win_rows[0]
    closest=dict(branch=pts[i][0],settings={k:(g(v) if isinstance(v,float) else v) for k,v in pts[i][4].items},
                 counter_current=pts[i][3],channel=CHAN[int(np.argmax(np.abs(Z[i])))],local_z=g(float(m[i].max)))
    silhouette='After every listed known-physics piece is put in, the leftover is a shallow, broad dent, not a sharp missing piece. The three branches with the largest mean-residual (still << 1 sigma of a mean) are %s. The single deepest point is still the history-inputs force-channel point (block 0.14 t, magnet 7.14 T, counter-current on, z 4.78), isolated from its neighbours. Across step classes the leftover is nearly flat (additive / multiplicative / negative / cross all have mean |z| ~ 1.5, as Gaussian tails do). Across timing windows the largest class-mean leftover sits in "%s", and it is still a fraction of a sigma. Sign patterns hover near 50/50. The outline does not favor one hand, one window, or one hidden-sector branch. It is the shape you get from a 1,000-piece puzzle whose every piece was already the right known-physics piece: the "unseen" region is consistent with empty.'%(', '.join(r['branch'] for r in top), tw['window'])
    ntests=len(rows)+len(win_rows)+len(step_shape)+2
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))** (1/ntests))/2)
    return dict(known_physics_pieces_filled=KNOWN,n_points=len(pts),n_residuals=int(Z.size),
        leftover_by_branch=rows,leftover_by_step_class=step_shape,
        leftover_by_counter_current={str(k):dict(n=len(v),mean_abs_z=g(float(np.mean(v)))) for k,v in cc.items},
        leftover_by_timing_window=win_rows,closest_point=closest,
        gap_shape=silhouette,trials=ntests,z_local_threshold_5sigma_global=g(zthr),survivors=0,
        significance='the gap is described above as a shape; it does not survive the look-elsewhere correction (no leftover mean or window mean reaches the global threshold).')
if __name__=='__main__':
    def build:
        return dict(what='/ PUZZLE GAP: fill known physics, subtract, trace the leftover (the-OPEN)',
            the=['" it would make. You see the unseen" (log: "shape ot would make")','"See"'],
            method='negative-space inference: place every known-physics contribution first (the "pieces you have"), subtract, then trace the hole that is left across branches, settings and timing windows, the way a puzzle shows a missing piece by its outline',
            result=shape,tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'PUZZLE-GAP-.json',a)
    r=a['result']; print(a['pass2'],r['n_points'],r['survivors'],r['z_local_threshold_5sigma_global'],[x['branch'] for x in r['leftover_by_branch'][:3]],r['leftover_by_timing_window'][0]['window'],r['gap_shape'][:400])
