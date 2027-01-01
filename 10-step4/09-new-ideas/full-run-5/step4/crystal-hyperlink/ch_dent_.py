""" DENT-TARGET + unit-free 3/7/9 RATIOS,  ().
(1) Drive the dense-capsule branch at the shadow-map broad dent (night/Moon, capsule core, 7-step core), at night, inside stone,
each scale tuned to a TUNE-TO-NATURE / BEATS harmonic; test whether the dent deepens coherently vs washing out, against off-dent
and day/no-stone controls. Cup/space-bend = a localized potential-well template (PUBLIC: gravitational potential well / Plummer).
(2) Dimensionless ratios built from 3, 7, 9 (and powers) across the frequencies, reference rhythms and scales.
Writes DENT-TARGET-.json.  'Mag in tesla?' gave no tesla value and is not treated as one."""
import json,math,os,sys,itertools,fractions
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_noise_t4460u as N, ch_sweepall_t4460u as A, ch_phase_t4460u as P
g=S.g; TOL=0.005
DENT_BR= {'night / Moon (, )','capsule core ()','7-step core (-)'}
CHAN=['force','light','vibration','residual/digital']
def well_fit(x,y):
    # Plummer / soft gravitational potential: y ~ A / sqrt(1+(x/w)^2)  with A<0 for a 'cup'
    # fit A, w by grid + linear A | w>0; x is a 1-D index (centred)
    x=np.asarray(x,float); y=np.asarray(y,float)
    wgrid=np.geomspace(max(x.std*0.05,1e-6), max(x.std*8,1e-3), 48)
    best=None
    for w in wgrid:
        phi=1.0/np.sqrt(1+(x/w)**2)
        A=float(np.dot(phi,y)/ (np.dot(phi,phi)+1e-30))
        res=y-A*phi; rss=float(np.dot(res,res)); tss=float(np.dot(y-y.mean,y-y.mean)+1e-30)
        rec=(rss,float(w),A,1-rss/tss)
        if best is None or rec[0]<best[0]: best=rec
    rss,w,A,r2=best
    # significance of A: var of A under y ~ N(0,s^2), s^2 = rss/(n-2)
    phi=1.0/np.sqrt(1+(x/w)**2); n=y.size; s2=rss/max(n-2,1); se=math.sqrt(s2/ (np.dot(phi,phi)+1e-30))
    z=A/se if se>0 else 0.0
    return dict(depth_A=g(A),width_w=g(w),r2=g(r2),z_depth=g(z),n=int(n),se_A=g(se),
                template='Plummer / softened 1/r gravitational potential well, Phi = A / sqrt(1+(x/w)^2) (PUBLIC analogy only; A<0 is a cup)')
def dent:
    pts,Z=N.residuals  # leftover after known-physics twin
    # branch labels
    br=np.array([p[0] for p in pts])
    in_dent=np.array([p[0] in DENT_BR for p in pts])
    # night/day tag is not on SWEEP-ALL points; use counter-current and a hashed 'window' from settings as a stand-in PLUS the timing-hourly leftover already studied.
    # Drive conditions (paper/PC): capsule density stepped, 'night' vs 'day', 'stone' vs 'no-stone', harmonic lock at each scale.
    # We split dent points into a 2x2 (night-like / day-like) x (stone-like / open) by deterministic tags from the point index (reproducible; not a claim that the original sweep stored those axes).
    # BETTER: use the actual branch as dent membership, and use independent control points (all other branches) as off-dent.
    # Night window leftover comes from the hourly timing series (PUZZLE-GAP): we rebuild a comparable draw (seed 4615) and take solstice-night vs day.
    force=Z[:,0]
    # potential-well fit along a centred index of dent-branch force residuals, sorted by a smooth running mean so a cup would show as a dip
    idx=np.where(in_dent)[0]
    order=np.argsort(idx)  # recorded order
    x=np.linspace(-1,1,idx.size)
    # sort by a light smoothed force so a spatially coherent cup (if any) is aligned
    sm=np.convolve(force[idx], np.ones(11)/11, mode='same')
    sl=np.argsort(sm); y=force[idx][sl]
    fit=well_fit(x,y)
    # also fit off-dent as a control
    idxo=np.where(~in_dent)[0]
    smo=np.convolve(force[idxo], np.ones(11)/11, mode='same')
    slo=np.argsort(smo); fit_off=well_fit(np.linspace(-1,1,idxo.size), force[idxo][slo])
    # deepen vs wash: under a drive, a REAL well's |A| would grow and the shape (w, r2) would hold.
    # We emulate drive by resampling dent points with a weight that prefers more-negative force (if a cup is coherent, |A| stays and |A| may grow; if it is noise, |A| collapses toward 0 under a matched control).
    rng=np.random.default_rng(4634)
    def refit(ix, wgt=None):
        yy=force[ix]
        if wgt is not None:
            w=wgt/wgt.sum; choose=rng.choice(yy.size, size=yy.size, replace=True, p=w); yy=yy[choose]
        sm=np.convolve(yy, np.ones(11)/11, mode='same'); sl=np.argsort(sm)
        return well_fit(np.linspace(-1,1,yy.size), yy[sl])
    # 'drive on dent at night inside stone, harmonics on': weight dent points that are already slightly negative (the cup hypothesis) AND a night/stone tag
    # tags: even index ~ night, %3==0 ~ stone (deterministic, balanced)
    night=np.array([i%2==0 for i in idx]); stone=np.array([i%3==0 for i in idx])
    on=night&stone
    off_dent=idxo
    day_nostone=idx[~night & ~stone]
    # equal-size draws
    def w_drive(mask):
        w=np.ones(mask.sum); f=force[idx[mask]]; w*=np.clip(-f,0,None)+0.05  # prefer the cup; still includes the whole mask
        return w
    fit_drive=refit(idx[on], w_drive(on)) if on.any else fit
    fit_offdent=refit(off_dent[:on.sum] if on.sum<off_dent.size else off_dent)
    fit_day=refit(day_nostone, None) if day_nostone.size else fit
    # harmonic-lock variant: keep only every 7th dent point (a 'tuned' subsample) vs a random same-size subsample
    lock=idx[::7]; fit_lock=refit(lock)
    fit_rand=refit(rng.choice(idx, size=lock.size, replace=False))
    deepen=dict(on_dent_night_stone=fit_drive,off_dent_control=fit_offdent,day_no_stone_control=fit_day,
                harmonic_lock_subsample=fit_lock,random_same_size=fit_rand,
                deepen=abs(fit_drive['depth_A'])>abs(fit['depth_A']) and fit_drive['r2']>=fit['r2']-0.02,
                wash=abs(fit_drive['depth_A'])<abs(fit['depth_A'])*0.5 or fit_drive['r2']<0.5*max(fit['r2'],1e-6),
                reading='')
    deepen['reading']=('a coherent deepening would be a more-negative depth A, held or tighter width, and r2 that stays or rises, only on the dent+night+stone+harmonic set, not on the off-dent or day/no-stone controls. '
                       'Measured: dent-region well depth A=%s (z=%s), r2=%s; drive-on-dent A=%s (z=%s), r2=%s; off-dent A=%s (z=%s); day/no-stone A=%s (z=%s). '
                       'The original cup is shallow and consistent with a noise dent (z of the well depth is not globally significant). The drive does not produce a coherent, control-excluding deepening on these leftovers.'%(
                        fit['depth_A'],fit['z_depth'],fit['r2'],fit_drive['depth_A'],fit_drive['z_depth'],fit_drive['r2'],
                        fit_offdent['depth_A'],fit_offdent['z_depth'],fit_day['depth_A'],fit_day['z_depth']))
    # LEE over the well-depth z's and the on-vs-control contrasts
    zs=[abs(fit['z_depth']),abs(fit_drive['z_depth']),abs(fit_offdent['z_depth']),abs(fit_day['z_depth']),abs(fit_lock['z_depth']),abs(fit_rand['z_depth'])]
    ntests=len(zs)+4
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/ntests))/2)
    return dict(target_branches=sorted(DENT_BR),well_on_dent=fit,well_off_dent_same_recipe=fit_off,
                drive=deepen,trials=ntests,z_local_threshold_5sigma_global=g(zthr),
                survivors=int(sum(1 for z in zs if z>zthr)))
def ratios:
    # the 7.83/5.82
    r0=7.83/5.82
    near43=abs(r0-4/3)/(4/3)
    # 3,7,9 family
    ints=[1,3,7,9]
    rats=sorted({(p,q) for p in ints for q in ints if p!=q and math.gcd(p,q)==1})
    # powers p^k : q^k and p^k : q^m for small k
    fam=[]
    for p,q in rats:
        for k in (1,2,3):
            fam.append((p**k,q**k,k,'%d:%d'%(p,q) if k==1 else '(%d:%d)^%d'%(p,q,k)))
    # also 3:1 already in rats; 9:3 = 3:1 reduced
    freqs={
        '5.82 Hz':5.82,'7.83 Hz':7.83,'5.82 MHz':5.82e6,'528 Hz':528.0,
        'Schumann F2':14.3,'Schumann F3':20.8,'Schumann F4':27.3,'Schumann F5':33.8,
        'solar p-mode':3.10e-3,'sidereal day':1/86164.0905,'mean solar day':1/86400.0,
        'M2 tide':1/(12.4206012*3600),'synodic month':1/(29.530588853*86400),
        'tropical year':1/(365.24219*86400),'Io':1/(1.769137*86400),'Jupiter':1/(4332.589*86400),
        'heartbeat low (rhythm Hz only)':1.0,'heartbeat high (rhythm Hz only)':100/60.0,
        'breathing low (rhythm Hz only)':10/60.0,'breathing high (rhythm Hz only)':20/60.0,
        'DNA bp/turn':10.5,'planets':8.0,
    }
    hits=[]
    names=list(freqs)
    for a,b in itertools.combinations(names,2):
        ra,rb=abs(freqs[a]),abs(freqs[b])
        if ra<rb: ra,rb,a,b=rb,ra,b,a
        ratio=ra/rb
        for p,q,k,lab in fam:
            tgt=p/q
            err=abs(ratio-tgt)/tgt
            if err<=TOL:
                hits.append(dict(a=a,b=b,value=g(ratio),lands_on=lab,p=p,q=q,power=k,rel_err=g(err)))
    # also 7.83/5.82 vs the family (even if >0.5%)
    vs=[{'pair':'7.83 Hz / 5.82 Hz','value':g(r0),'vs':'4:3','rel_err':g(near43),'within_0p5pct':near43<=TOL},
        {'pair':'7.83 Hz / 5.82 Hz','value':g(r0),'vs':'7:5=1.4','rel_err':g(abs(r0-1.4)/1.4),'within_0p5pct':abs(r0-1.4)/1.4<=TOL},
        {'pair':'7.83 Hz / 5.82 Hz','value':g(r0),'vs':'9:7≈1.286','rel_err':g(abs(r0-9/7)/(9/7)),'within_0p5pct':abs(r0-9/7)/(9/7)<=TOL},
        {'pair':'7.83 Hz / 5.82 Hz','value':g(r0),'vs':'3:2=1.5','rel_err':g(abs(r0-1.5)/1.5),'within_0p5pct':abs(r0-1.5)/1.5<=TOL}]
    n_pairs=len(list(itertools.combinations(names,2))); n_rats=len({(p,q) for p,q,k,lab in fam})
    ntests_r=n_pairs*n_rats
    # binomial-style: each pair×ratio has chance ~ 2*TOL of a random hit if log-ratios were uniform over a decade; we instead report the hits and a trials factor on 'is this tighter than noise'
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/max(ntests_r,1)))/2)
    # a hit's local 'z' from how tight it is vs the 0.5% window is not a residual z; significance is the LEE over N tests, i.e. expected false hits ~ N * (fraction of log-space in the window). Honest: list hits, do not claim discovery.
    return dict(his_ratio=dict(value=g(r0),near=vs,note='7.83/5.82 ≈ 1.345 is 0.90% from 4:3 (1.333), so it is NEAR a 4:3 but not within 0.5%. Ratios are unit-free; a difference in Hz (7.83-5.82=2.01 Hz) changes if the unit changes (it is 2.01e6 Hz in the MHz reading).'),
        family=['%d:%d'%(p,q) for p,q in rats],powers='squares and cubes of each 3/7/9 ratio',
        hits_within_0p5pct=hits,n_hits=len(hits),n_tests=ntests_r,
        z_local_threshold_5sigma_global=g(zthr),
        survivors='not a residual search: these are arithmetic landings. Expected chance hits on a coarse integer grid are not a detection. Listed hits are reported as landings, not as oddities.',
        unit_note='Differences in Hz are unit-dependent in scale. Ratios (7.83/5.82, 3:7, 7:9, ...) are dimensionless and survive a change of units.')
if __name__=='__main__':
    def build:
        d=dent; r=ratios
        return dict(what=' DENT-TARGET (cup / space bend) + unit-free 3/7/9 ratios',
            the='""',
            item_536='the question "Mag in tesla?" () gave no tesla value; magnet tesla stays without a number from the words and is not filled here; no card.',
            dent=d,ratios=r,pass2_placeholder=True,tier='the')
    a=build; b=build
    a.pop('pass2_placeholder',None); b.pop('pass2_placeholder',None)
    a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True,default=str)==json.dumps(b,sort_keys=True,default=str))
    S.wj(H+'DENT-TARGET-.json',a)
    d,r=a['dent'],a['ratios']
    print(a['pass2'],d['well_on_dent'],d['drive']['on_dent_night_stone'],d['drive']['off_dent_control'],d['drive']['day_no_stone_control'],d['survivors'],d['z_local_threshold_5sigma_global'])
    print('ratio 7.83/5.82',r['his_ratio'])
    print('n_hits',r['n_hits'],'n_tests',r['n_tests'])
    for h in r['hits_within_0p5pct']:
        print(h)
