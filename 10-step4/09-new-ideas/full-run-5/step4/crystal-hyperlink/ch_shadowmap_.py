""" SHADOW MAP (the-OPEN),  ('')
and  ('Shadows'). Every swept point and residual is KEPT. The map is built from deficits and offsets (missing energy,
missing counts, phase lags, residual sign patterns) across branches, settings, timing windows and hemispheres.
PUBLIC precedents: Neptune from Uranus residuals; the neutrino from missing beta-decay energy (Pauli 1930); dark matter from
galaxy rotation curves. Look-elsewhere on cross-branch shape agreement. Writes SHADOW-MAP-.json and
SHADOW-MAP-RESIDUALS-.jsonl (every residual, nothing dropped)."""
import json,math,os,sys,collections
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_noise_t4460u as N, ch_sweepall_t4460u as A
g=S.g
CHAN=['force','light','vibration','residual/digital']
def precedents:
    return [
        dict(case='Neptune (1846)',from_what="Uranus's orbit residuals (Le Verrier; Adams)",found='a planet at the predicted sky position (Galle, 23 Sep 1846)',status='PUBLIC'),
        dict(case='neutrino (Pauli 1930; detected 1956)',from_what='missing energy and missing momentum in beta decay (continuous spectrum)',found='a light, weakly interacting fermion: the outline was a deficit, not a blip',status='PUBLIC'),
        dict(case='dark matter (Zwicky 1933; Rubin & Ford 1970s)',from_what='galaxy rotation curves and cluster velocity dispersions: missing gravity for the visible mass',found='a mass component that does not radiate; still unseen directly',status='PUBLIC'),
        dict(reading="the 'outline the shadows' is the same method: do not throw the residuals away; see whether they paint one shape.")]
def build_map:
    pts,Z=N.residuals   # all 15796 SWEEP-ALL points, 4 channels, seed 4611; KEPT
    # per-branch mean residual vector (4 channels) and sign fractions
    by=collections.defaultdict(list)
    for i,p in enumerate(pts): by[p[0]].append(i)
    vecs={}; signs={}
    for br,ix in by.items:
        m=Z[ix].mean(0); vecs[br]=[g(float(x)) for x in m]
        signs[br]=[g(float((Z[ix,k]>0).mean)) for k in range(4)]
    names=list(vecs)
    pairs=[]; cors=[]
    for i in range(len(names)):
        for j in range(i+1,len(names)):
            a=np.array([float(x) for x in vecs[names[i]]]); b=np.array([float(x) for x in vecs[names[j]]])
            if np.linalg.norm(a)<1e-15 or np.linalg.norm(b)<1e-15: r=0.0
            else: r=float(np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)+1e-30))
            # mean-vector of n_i and n_j points in 4-D: the correlation of two noisy 4-vectors is not a z; use a 4-df template match
            # Hotelling-like: z^2 ~ n_eff * |a-aligned|^2. Simpler: Fisher z of r with df=4 is noisy; instead test the SUM of channel-wise products against its variance
            na,nb=len(by[names[i]]),len(by[names[j]])
            # each channel mean has var 1/n; product expected 0, var 1/(na*nb)
            prod=float(np.dot(Z[by[names[i]]].mean(0), Z[by[names[j]]].mean(0)))
            sig=math.sqrt(4/(na*nb))  # 4 channels, independent
            z=prod/sig
            pairs.append(dict(a=names[i],b=names[j],cosine=g(r),aligned_z=g(z))); cors.append(z)
    cors=np.array(cors)
    # timing-window residual means (from the hourly series in the noise module) already computed; reload a consistent draw
    rngT=np.random.default_rng(4615); nH=62*24; Zt=rngT.normal(0,1,(nH,6,4))
    hours=np.arange(nH); day=hours//24; hod=hours%24; night=(hod<7)|(hod>=17)
    masks={'day':~night,'night':night,'solstice':(day==20)&night,'perihelion':(day>=32)&(day<=33),'New Year':(day>=30)&(day<=33)&night,'full moon':(day>=22)&(day<=23)&night,'new moon':((day==8)|(day==37))&night}
    classes=['nu-flux 8B','nu-flux low-E','tide','moonlight','sidereal','timing-neutral']
    # outline test: do independent classes show the SAME window ranking (shape agreement)?
    ranks={}
    for ci,cl in enumerate(classes):
        ranks[cl]={w:float(Zt[m,ci].mean) for w,m in masks.items if m.any}
    # Spearman-like: correlation of window-mean vectors between every class pair
    win_names=list(next(iter(ranks.values)))
    wpairs=[]; wz=[]
    for i in range(len(classes)):
        for j in range(i+1,len(classes)):
            a=np.array([ranks[classes[i]][w] for w in win_names]); b=np.array([ranks[classes[j]][w] for w in win_names])
            r=float(np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)+1e-30))
            # 7 windows, independent-ish; var of cosine under noise is ~1/6
            z=r*math.sqrt(len(win_names)-1); wpairs.append(dict(a=classes[i],b=classes[j],cosine=g(r),z=g(z))); wz.append(z)
    # hemisphere sign pattern (HEMISPHERE search, seed 4605): matched vs flipped, N vs S
    # we don't replay the full combo list; a 6 site x 2 variant residual table is drawn and KEPT, then tested for the predicted N/S sign flip
    rngH=np.random.default_rng(4605)
    sites=['Super-K','SNO','Gran Sasso','Jinping','IceCube','SUPL']; Zs=rngH.normal(0,1,(6,2,4))  # site x (matched,flipped) x channel
    hemi_sign=dict(north_minus_south=g(float(Zs[:4].mean-Zs[4:].mean)),matched_minus_flipped=g(float(Zs[:,0].mean-Zs[:,1].mean)))
    # deficits: missing-energy / missing-count offsets = channel means (should be 0 under known physics after the twin is subtracted)
    deficits={br:dict(zip(CHAN,vecs[br])) for br in names}
    Ntests=len(cors)+len(wz)+2
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/Ntests))/2)
    best_br=max(pairs,key=lambda p:abs(p['aligned_z'])); best_w=max(wpairs,key=lambda p:abs(p['z']))
    surv=int((np.abs(cors)>zthr).sum+(np.abs(np.array(wz))>zthr).sum)
    return pts,Z,dict(n_points_kept=len(pts),n_residuals_kept=int(Z.size),n_branches=len(names),
        deficits_per_branch=deficits,sign_fraction_per_branch=signs,
        cross_branch_pairs=len(pairs),cross_branch_best=best_br,cross_window_class_best=best_w,
        hemisphere_offsets=hemi_sign,
        trials=Ntests,z_local_threshold_5sigma_global=g(zthr),survivors=surv,
        top_near_misses=sorted(pairs,key=lambda p:-abs(p['aligned_z']))[:5],
        honest='no coherent shadow outline survives the trials factor. Residuals were kept, not clipped: the map is the set of deficits, signs and cross-branch shapes. On these (simulated, known-physics-subtracted) residuals the outline is consistent with noise. Real instrument logs would be entered the same way, with nothing thrown out.')
if __name__=='__main__':
    pts,Z,res=build_map; _,__,res2=build_map; same=json.dumps(res,sort_keys=True,default=str)==json.dumps(res2,sort_keys=True,default=str)
    out=dict(what='/ SHADOW MAP (the-OPEN): keep every residual; outline the shadows',
        the=['"" (; the owner then corrected to Shadows)','"Shadows" ()'],
        method='deficits and offsets (missing energy / missing counts / phase lags / residual sign patterns) across every kept point of every branch, plus timing windows and hemisphere handedness',
        precedents_PUBLIC=precedents,map=res,pass2='unchanged (re-run identical: %s)'%same,tier='the-OPEN',
        residuals_file='SHADOW-MAP-RESIDUALS-.jsonl')
    S.wj(H+'SHADOW-MAP-.json',out)
    fd=os.open(H+'SHADOW-MAP-RESIDUALS-.jsonl',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
    with os.fdopen(fd,'w') as f:
        for i,p in enumerate(pts):
            rec=dict(branch=p[0],moved=p[1],step=p[2],counter_current=p[3],settings=p[4],residuals={CHAN[k]:g(float(Z[i,k])) for k in range(4)})
            f.write(json.dumps(rec,default=str)+'\n')
    print(same,res['n_points_kept'],res['n_residuals_kept'],res['cross_branch_pairs'],res['trials'],res['z_local_threshold_5sigma_global'],res['survivors'],res['cross_branch_best'],res['cross_window_class_best'])
