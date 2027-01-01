# Test 52 (): loop sizing sets for the per-color coil cluster. Rough first estimate.
import sys, json, math, itertools
import numpy as np
sys.path.insert(0,'../sims'); import q68_physics as P
phi=(1+5**0.5)/2; K=7; F=3000          # finesse 3000 ~ Puckett 2021 (3005), same as Test 49
# ---------- Frame A: Test 49 scorer, unchanged (baseline must reproduce 131) ----------
def shared49(ratios, F=F, nres=2000):
    L=np.array(ratios); cnt=0
    for i in range(len(L)):
        for j in range(i+1,len(L)):
            fi=np.arange(1,nres)/L[i]; fj=np.arange(1,int(nres*L[j]/L[i]))/L[j]
            lw=(1/L[i])/F
            idx=np.searchsorted(fj,fi); idx=np.clip(idx,1,len(fj)-1)
            d=np.minimum(abs(fj[idx]-fi),abs(fj[idx-1]-fi)); cnt+=int((d<lw).sum)
    return cnt
def combs_A(r, nres=2000):
    r=np.array(r,float); top=(nres-1)/r[0]
    return [np.arange(1,int(top*x)+1)/x for x in r]
def nearest_d(sorted_f, q):
    idx=np.clip(np.searchsorted(sorted_f,q),1,len(sorted_f)-1)
    return np.minimum(abs(sorted_f[idx]-q),abs(sorted_f[idx-1]-q))
def multi_metrics(combs, r, rng, nfwm=200000, band_mask=None):
    """pairwise, 3-loop, 4-loop coincidences (anchor-based, one-linewidth window, lw_k = FSR_k/F)
    and four-wave-mixing products (degenerate 2fa-fb and non-degenerate fa+fb-fc from different loops)
    landing within a linewidth of a resonance of another loop. band_mask(k,f) -> bool marks where loop k
    is high-Q (per-color walls); None = high-Q everywhere (TIR-guided)."""
    r=np.asarray(r,float); lw=1/(r*F); n=len(combs)
    live=[c if band_mask is None else c[band_mask(k,c)] for k,c in enumerate(combs)]
    hit=[]; pair=0
    for i in range(n):
        if len(live[i])==0: hit.append(np.zeros((0,n),bool)); continue
        M=np.zeros((len(live[i]),n),bool); M[:,i]=True
        for j in range(n):
            if j==i or len(live[j])<2: continue
            M[:,j]=nearest_d(live[j],live[i])<(lw[i]+lw[j])/2
        hit.append(M)
        pair+=int(M[:,i+1:].sum)
    deg=[h.sum(1) for h in hit if len(h)]
    allk=np.concatenate(deg) if deg else np.zeros(0)
    tri=int(round((allk>=3).sum/3)); quad=int(round((allk>=4).sum/4))
    # FWM sampling
    def onother(fp, excl):
        ok=np.zeros(len(fp),bool)
        for c in range(n):
            if len(live[c])<2: continue
            m=np.array([c not in e for e in excl])
            d=nearest_d(live[c],fp); ok|=m&(d<lw[c]/2)
        return ok
    idxs=[k for k in range(n) if len(live[k])>0]
    def sample(deg):
        a=rng.choice(idxs,nfwm); b=rng.choice(idxs,nfwm); c=rng.choice(idxs,nfwm)
        good=(a!=b)&((a!=c)&(b!=c) if not deg else True)
        a,b,c=a[good],b[good],c[good]
        fa=np.array([rng.choice(live[x]) for x in a[:20000]]); fb=np.array([rng.choice(live[x]) for x in b[:20000]])
        if deg:
            fp=2*fa-fb; ex=[(x,y) for x,y in zip(a[:20000],b[:20000])]
        else:
            fc=np.array([rng.choice(live[x]) for x in c[:20000]]); fp=fa+fb-fc; ex=[(x,y,z) for x,y,z in zip(a[:20000],b[:20000],c[:20000])]
        return float(onother(fp,ex).mean)
    return {'pair':pair,'tri':tri,'quad':quad,'fwm_deg_rate':sample(True),'fwm_nd_rate':sample(False)}
# ---------- sets ----------
GOL7=[0,1,4,10,18,23,25]            # optimal Golomb ruler, 7 marks (public, e.g. Robinson 1979 / OEIS A003022)
PR=[2,3,5,7,11,13,17]
def noble(prefix):   # continued fraction [prefix..., 1,1,1,...] -> noble number
    x=phi
    for a in reversed(prefix): x=a+1/x
    return x
NOB=sorted({round(noble(p),12) for p in ([1],[1,2],[1,3],[2],[1,2,2],[1,4],[1,3,2],[2,2],[1,2,3])})[:K]
def golomb(eps): return [1+g*eps for g in GOL7]
def gold_golomb(a): return [phi**(g*a) for g in GOL7]
SETS={
 'identical':[1.0]*K,
 'plain integer steps':[1+i for i in range(K)],
 'Fibonacci':[1,2,3,5,8,13,21],
 'golden-ratio steps (the, baseline)':[phi**i for i in range(K)],
 'Golomb-ruler lengths (eps=0.02)':golomb(0.02),
 'sqrt of distinct primes':[math.sqrt(p/2) for p in PR],
 'noble numbers':NOB,
 'golden-scaled Golomb (phi^(g/4))':gold_golomb(0.25),
}
WALL_SETS=['golden-ratio steps (the, baseline)','sqrt of distinct primes']   # '+ per-color walls' hybrids, frame B
# ---------- Frame B: realistic visible band, per-color loops, fab tolerance, thermal gradient ----------
NG=2.061; L0=1e-3                       # SiN strip group index (Open-Photonics Table 38.2), 1 mm reference loop
fu=lambda lam: NG*L0/lam                # frequency in units of the 1 mm loop FSR
F_RED,F_BLUE=fu(700e-9),fu(400e-9)
CENT=np.linspace(F_RED,F_BLUE,K)
WALL_BW={'gel (1.35/1.50)':P.bragg_bw(1.35,1.50),'SiO2/Si3N4 (1.45/2.0)':P.bragg_bw(1.45,2.0),'SiO2/TiO2 (1.45/2.4)':P.bragg_bw(1.45,2.4)}
def norm(r): r=np.array(r,float); return r*K/r.sum        # same total coil length for every set (fair footprint)
def combs_B(r, delta):
    out=[]
    for x,d in zip(r,delta):
        s=x*(1+d)                                            # per-loop optical-length scale error
        m0=math.ceil(F_RED*s); m1=math.floor(F_BLUE*s)
        out.append(np.arange(m0,m1+1)/s)
    return out
def wall_mask(bw):
    def f(k,c): return abs(c-CENT[k])<=bw*CENT[k]/2
    return f
# tolerance sources (relative optical-length error per loop, sigma):
#  SiN strip dn_eff/dW = 1.05e-4 /nm, n_g 2.061 (Open-Photonics ch.38 Table 38.2, femwell)
#  worst: wafer-scale width sigma 28 nm (Opt. Express, doi 10.1364/oe.489164, SiN rings)
#  mid:   chip-to-chip < 2 nm; best: within-chip < 0.6 nm (193 nm litho, cited in Open-Photonics ch.38)
SENS=1.05e-4/NG
TOL={'worst (28 nm width sigma)':28*SENS,'mid (2 nm)':2*SENS,'best (0.6 nm, within one chip)':0.6*SENS}
# thermal gradient across the cluster (no measured value for the mat -> swept, needs_measurement)
DNDT=2.45e-5
GRAD={'1 K':1.0,'0.1 K':0.1,'0.01 K':0.01}
# lock: each loop's monitor-PIN / Syldrun lock holds its reference resonance within 0.5 linewidth (Test 8 / learning-pass criterion)
def lock_sigma: return 0.5/(F*0.5*(F_RED+F_BLUE))
def run_B(r, sigma, rng, mask=None, trials=6):
    acc=[]
    for t in range(trials):
        d=rng.normal(0,sigma,K) if sigma>0 else np.zeros(K)
        acc.append(multi_metrics(combs_B(r,d),r,rng,nfwm=60000,band_mask=mask))
    return {k:float(np.mean([a[k] for a in acc])) for k in acc[0]}
def random_floor(r, rng, mask=None):     # fully randomized placement (what fab tolerance does without a lock)
    return run_B(r, 1e-2, rng, mask, trials=6)
def cost(r):
    r=np.array(r,float); rn=norm(r)
    return {'distinct_coil_designs':len(set(np.round(r,9))),'size_spread_max_over_min':round(float(r.max/r.min),2),
            'total_length_if_smallest_is_1':round(float((r/r.min).sum),1),'largest_coil_at_equal_total_length':round(float(rn.max),2),
            'smallest_coil_at_equal_total_length':round(float(rn.min),3)}
def score(m): return m['pair']+3*m['tri']+10*m['quad']
if __name__=='__main__':
    rng=np.random.default_rng(41); OUT={'frameA':{},'frameB':{},'improve':[],'cost':{},'tests':[]}
    # Frame A
    for nm,r in SETS.items:
        m=multi_metrics(combs_A(r),r,rng); m['shared49']=shared49(r); OUT['frameA'][nm]=m; OUT['cost'][nm]=cost(r)
        print('A',nm,m,flush=True)
    # ---- improvement loop (Frame A design score + Frame B locked check), start from the golden steps ----
    best_nm='golden-ratio steps (the, baseline)'; best=SETS[best_nm]; bs=OUT['frameA'][best_nm]; bsc=score(bs)
    cands=[('golden steps phi^(a k)',lambda a:[phi**(a*k) for k in range(K)],[0.25,0.5,0.75,1.25,1.5]),
           ('golden-scaled Golomb phi^(a g)',gold_golomb,[0.05,0.1,0.15,0.2,0.3,0.4]),
           ('Golomb eps',golomb,[0.005,0.01,0.03,0.05,0.1,0.2]),
           ('sqrt primes scaled',lambda a:[(p/2)**a for p in PR],[0.25,0.75,1.0,1.5]),
           ('noble^a',lambda a:list(np.array(NOB)**a),[0.5,2,3,4])]
    it=0
    for fam,fn,grid in cands:
        for a in grid:
            r=fn(a); m=multi_metrics(combs_A(r),r,rng,nfwm=40000); m['shared49']=shared49(r); sc=score(m); it+=1
            OUT['improve'].append({'iter':it,'family':fam,'param':a,'score':sc,**{k:m[k] for k in ('pair','tri','quad','shared49')},'spread':cost(r)['size_spread_max_over_min']})
            if sc<bsc: best,bs,bsc,best_nm=r,m,sc,'%s a=%g'%(fam,a)
            print('I',fam,a,sc,m['shared49'],flush=True)
    # local coordinate walk on the best (keep spread <= golden's 17.94)
    cur=list(best); cs=bsc
    for p in range(3):
        moved=False
        for k in range(1,K):
            for f in (0.97,0.99,1.01,1.03):
                t=list(cur); t[k]*=f
                if max(t)/min(t)>phi**6+1e-9: continue
                m=multi_metrics(combs_A(t),t,rng,nfwm=20000); m['shared49']=shared49(t); sc=score(m); it+=1
                if sc<cs: cur,cs,moved=t,sc,True
        OUT['improve'].append({'iter':it,'family':'coordinate walk pass %d'%(p+1),'param':[round(x,5) for x in cur],'score':cs})
        print('W',p,cs,flush=True)
        if not moved: break
    if cs<bsc:
        best=cur; best_nm=best_nm+' + coordinate walk'
    SETS['improve-loop find: '+best_nm]=best
    m=multi_metrics(combs_A(best),best,rng); m['shared49']=shared49(best); OUT['frameA']['improve-loop find: '+best_nm]=m; OUT['cost']['improve-loop find: '+best_nm]=cost(best)
    OUT['best_ratios']=[float(x) for x in best]
    # ---- Frame B test loop: tolerance x lock x walls, worst/mid/best ----
    for nm,r in SETS.items:
        rn=norm(r); row={}
        row['design (no error)']=run_B(rn,0,rng,trials=1)
        for tn,s in TOL.items: row['fab '+tn+', no lock']=run_B(rn,s,rng,trials=4)
        row['fab any, locked (0.5 linewidth)']=run_B(rn,lock_sigma,rng,trials=4)
        for gn,g in GRAD.items: row['locked + gradient '+gn]=run_B(rn,math.hypot(lock_sigma,DNDT*g/NG),rng,trials=3)
        OUT['frameB'][nm]=row; print('B',nm,{k:v['pair'] for k,v in row.items},flush=True)
    OUT['frameB_walls']={}
    for nm in WALL_SETS+['identical','improve-loop find: '+best_nm]:
        rn=norm(SETS[nm]); OUT['frameB_walls'][nm]={}
        for wn,bw in WALL_BW.items:
            OUT['frameB_walls'][nm][wn]={'design':run_B(rn,0,rng,mask=wall_mask(bw),trials=1),
                                         'locked':run_B(rn,lock_sigma,rng,mask=wall_mask(bw),trials=3),
                                         'fab mid no lock':run_B(rn,TOL['mid (2 nm)'],rng,mask=wall_mask(bw),trials=3)}
        print('W',nm,{w:v['locked']['pair'] for w,v in OUT['frameB_walls'][nm].items},flush=True)
    OUT['meta']={'F':F,'K':K,'NG':NG,'band_units':[F_RED,F_BLUE],'TOL_sigma':TOL,'lock_sigma':lock_sigma,'wall_bw':WALL_BW,
                 'shift_in_linewidths_mid_tol':TOL['mid (2 nm)']*F*0.5*(F_RED+F_BLUE)}
    json.dump(OUT,open('sizing_results.json','w'),indent=1,default=float)
    print('DONE')
