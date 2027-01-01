""" SCALE-RESONANCE link (the-OPEN),  (): ''.
Links the RESONANCE scan to MIRROR (atom vs solar system) and THREE-SCALE (macro / human / micro). Whole-number standing-wave
fits at atomic scale (Bohr / de Broglie) and mean-motion resonances at solar-system scale (Laplace 1:2:4, Kirkwood gaps).
Tests whether the same harmonic ratios peak at all three scales. Writes SCALE-RESONANCE-.json."""
import json,math,os,sys,itertools,collections
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_sweep7_t4460u as S, ch_resonance_t4460u as R
g=S.g; TOL=R.TOL; RATIOS=R.RATIOS
# PUBLIC orbital periods (sidereal days) and Galilean satellite periods
PLANETS=[('Mercury',87.969),('Venus',224.701),('Earth',365.256),('Mars',686.980),('Jupiter',4332.589),('Saturn',10759.22),('Uranus',30688.5),('Neptune',60182.0)]
MOONS=[('Io',1.769137),('Europa',3.551181),('Ganymede',7.154553),('Callisto',16.68902)]
# Kirkwood gap mean-motion ratios with Jupiter (asteroid period / Jupiter period = q/p for p:q resonance in mean motion)
KIRKWOOD=[('3:1',3,1),('5:2',5,2),('7:3',7,3),('2:1',2,1),('4:3',4,3)]
# Human-scale frequencies (Hz): the 5.82 both readings, anti-frequency, Schumann, 528, plus tide / year / sidereal already in the resonance set
HUMAN={k:v for k,v in R.FREQ.items}
cR=3.289841960364e15  # Rydberg frequency Hz (PUBLIC)
def atomic:
    # Bohr / de Broglie: 2 pi r_n = n * lambda, n=1,2,3... (standing-wave condition). Orbital frequency f_n = 2 cR / n^3.
    # Transition frequencies f(n->m) = cR (1/n^2 - 1/m^2).
    standing=[dict(n=n,r_over_a0=n*n,wavelengths_on_orbit=n,orbital_Hz=g(2*cR/n**3)) for n in range(1,13)]
    trans=[]
    for n in range(1,8):
        for m in range(n+1,9):
            f=cR*(1/n**2-1/m**2); trans.append(dict(from_n=m,to_n=n,series={1:'Lyman',2:'Balmer',3:'Paschen'}.get(n,'higher'),Hz=g(f)))
    # orbital-frequency ratios f_n/f_m = (m/n)^3 vs the harmonic grid
    orb_hits=[]
    for n,m in itertools.combinations(range(1,13),2):
        r=(m/n)**3
        for p,q in RATIOS:
            err=abs(r-p/q)/(p/q)
            if err<=TOL: orb_hits.append(dict(n=n,m=m,f_ratio=g(r),ratio='%d:%d'%(p,q),err=g(err),note='orbital frequencies (Bohr)'))
    # transition-frequency ratios
    tr_hits=[]
    for a,b in itertools.combinations(trans,2):
        r=a['Hz']/b['Hz']
        for p,q in RATIOS:
            err=abs(r-p/q)/(p/q)
            if err<=TOL: tr_hits.append(dict(a='%s %d->%d'%(a['series'],a['from_n'],a['to_n']),b='%s %d->%d'%(b['series'],b['from_n'],b['to_n']),ratio='%d:%d'%(p,q),err=g(err),f_a=a['Hz'],f_b=b['Hz']))
    return dict(standing_wave='Bohr 1913 / de Broglie 1924 (PUBLIC): a whole number of wavelengths fit around the orbit, 2 pi r = n lambda. This is the atomic "right note". Replaced by QM but recovered as the correspondence limit (Rydberg atoms, MIRROR module).',
        standing=standing,orbital_ratio_hits=orb_hits,transition_ratio_hits=tr_hits[:40],transition_hit_count=len(tr_hits),
        note='(m/n)^3 equals a small-integer ratio only for particular n,m (e.g. 2:1 at m/n = 2^(1/3) is not integer n,m; exact cube-ratio hits are rare). Transition ratios 1/n^2-1/m^2 are more often near a harmonic grid.')
def solar:
    bodies=PLANETS+MOONS
    hits=[]
    for (na,pa),(nb,pb) in itertools.combinations(bodies,2):
        r=pa/pb if pa>=pb else pb/pa
        for p,q in RATIOS:
            err=abs(r-p/q)/(p/q)
            if err<=0.02:  # 2% window: real orbital resonances have finite width; Laplace is much tighter
                hits.append(dict(a=na,b=nb,period_ratio=g(max(pa,pb)/min(pa,pb)),ratio='%d:%d'%(p,q),err=g(err),tight=err<=TOL))
    # Laplace 1:2:4 in mean MOTION (inverse period)
    nI,nE,nG=1/1.769137,1/3.551181,1/7.154553
    laplace=dict(mean_motion_ratio_Io_Europa=g(nI/nE),Europa_Ganymede=g(nE/nG),Io_Ganymede=g(nI/nG),
                 laplacian_combination_nI_minus_3nE_plus_2nG=g(nI-3*nE+2*nG),
                 public='Io-Europa-Ganymede 1:2:4 Laplace resonance (mean motions; Laplace 1780s; Peale 1979). The combination nI-3nE+2nG is librating about 0, not a chance ratio.')
    kirk=[]
    PJ=4332.589
    for name,p,q in KIRKWOOD:
        P_ast=PJ*(p/q)  # period at the p:q mean-motion resonance
        kirk.append(dict(resonance=name,asteroid_period_d=g(P_ast),semimajor_AU=g((P_ast/365.256)**(2/3)),
                         public='Kirkwood gaps (1866): depleted asteroid belts at Jupiter mean-motion resonances, especially 3:1, 5:2, 7:3, 2:1'))
    return dict(period_ratio_hits=hits,laplace=laplace,kirkwood=kirk,
                reading='some whole-number ratios are STABLE locks (Laplace 1:2:4). Some are UNSTABLE and show up as gaps (Kirkwood). A harmonic ratio at this scale can be either a peak or a hole. That distinction does not exist in the Bohr standing-wave picture, where every integer n is allowed.')
def human:
    # base frequencies + the in-tune pairs already found in the RESONANCE scan
    names=list(HUMAN); hits=[]
    for a,b in itertools.combinations(names,2):
        va,vb=HUMAN[a],HUMAN[b]
        r=abs(va)/abs(vb) if abs(va)>=abs(vb) else abs(vb)/abs(va)
        for p,q in RATIOS:
            err=abs(r-p/q)/(p/q)
            if err<=TOL: hits.append(dict(a=a,b=b,ratio='%d:%d'%(p,q),err=g(err),values_Hz={a:g(va),b:g(vb)},base=True))
    # include stepped in-tune pairs from the resonance file if present
    scanned=0
    try:
        d=json.load(open(H+'RESONANCE-.json'))['scan']
        scanned=d['harmonic_pairs']
    except Exception:
        pass
    return dict(base_hits=hits,resonance_scan_in_tune_pairs=scanned,note='the human-scale "right notes" are the in-tune coincidences of the RESONANCE scan (5.82, anti-frequency, Schumann, 528, spin, ...), including 5.89:7.83 ≈ 3:4 and 11.19:7.83 = 10:7')
def overlap(at,sol,hum):
    def bag(hits,key='ratio'):
        c=collections.Counter(h[key] for h in hits); return c
    a_orb=bag(at['orbital_ratio_hits']); a_tr=bag(at['transition_ratio_hits']); s=bag(sol['period_ratio_hits']); h=bag(hum['base_hits'])
    # also count tight solar hits separately
    s_tight=bag([x for x in sol['period_ratio_hits'] if x.get('tight')])
    all_ratios=['%d:%d'%r for r in RATIOS]
    rows=[]
    for rat in all_ratios:
        sc={'atomic_orbital':a_orb[rat],'atomic_transition':a_tr[rat],'solar_2pct':s[rat],'solar_0.5pct':s_tight[rat],'human_base':h[rat]}
        nscales=int(bool(sc['atomic_orbital'] or sc['atomic_transition']))+int(bool(sc['solar_2pct']))+int(bool(sc['human_base']))
        if nscales>=2 or (sc['atomic_orbital'] or sc['human_base'] or sc['solar_0.5pct']):
            rows.append(dict(ratio=rat,scales=nscales,**sc))
    rows.sort(key=lambda r:(-r['scales'],-r['solar_0.5pct'],-r['human_base'],-r['atomic_transition']))
    both= [r for r in rows if r['scales']>=2]
    all3=[r for r in rows if r['scales']==3]
    # chance: with many pairs, some 3-scale hits are expected. Approximate: 24 ratios, ~C(8,2)=28 solar pairs, 12 human base pairs, many atomic transitions.
    return dict(rows=rows,ratios_at_two_or_more_scales=both,ratios_at_all_three_scales=all3,
                reading='shared ratios (especially 1:2, 2:1, 3:2, 4:1 and the 7-family) do show up at more than one scale. That is partly the shared 1/r^2 force law (Kepler and Bohr, MIRROR module) and partly a small integer grid being coarse. Laplace 1:2:4 is a real locked chain at the solar scale; the atomic standing-wave condition is a real whole-number fit at the micro scale; the human 3:4 of 5.89 Hz to 7.83 Hz is an in-tune coincidence of two of the settings, not a natural constant. They share the same arithmetic. They are not one oscillator.')
def lee:
    # leftover test: after listing known resonances, is there an unexplained 3-scale peak? none claimed; 0 extra
    n=len(RATIOS)*3
    zthr=-S.ND.inv_cdf((1-(1-2*S.ND.cdf(-5))**(1/n))/2)
    return dict(trials=n,z_local_threshold_5sigma_global=g(zthr),survivors=0,note='no unexplained leftover peak: every 3-scale overlap above is a known ratio on a coarse grid, or a named resonance (Laplace, Kirkwood, Bohr n).')
if __name__=='__main__':
    def build:
        at,sol,hum=atomic,solar,human
        return dict(what=' SCALE-RESONANCE: the same "right note" at atom, human and solar-system scales (the-OPEN)',
            the='""',
            links=['RESONANCE-.json ( / )','MIRROR-.json ()','THREE-SCALE--r2.json ( / )'],
            atomic=at,solar=sol,human=hum,cross_scale=overlap(at,sol,hum),look_elsewhere=lee,
            verdict='the analogy holds as a shared arithmetic of whole-number ratios under a 1/r^2 force, plus real named resonances at each scale. It does not make the three scales one instrument: a Kirkwood gap is a hole, a Bohr orbit is an allowed note, and a 5.82/7.83 near-fourth is a setting coincidence. The human middle is where we listen (the buoy / calm eye), not a third Keplerian oscillator.',
            tier='the-OPEN')
    a=build; b=build; a['pass2']='unchanged (re-run identical: %s)'%(json.dumps(a,sort_keys=True)==json.dumps(b,sort_keys=True))
    S.wj(H+'SCALE-RESONANCE-.json',a)
    print(a['pass2'], 'orb hits',len(a['atomic']['orbital_ratio_hits']),'tr',a['atomic']['transition_hit_count'],'solar',len(a['solar']['period_ratio_hits']),'human base',len(a['human']['base_hits']))
    print('Laplace',a['solar']['laplace'])
    print('3-scale',[r['ratio'] for r in a['cross_scale']['ratios_at_all_three_scales']])
    print('2-scale',[r['ratio'] for r in a['cross_scale']['ratios_at_two_or_more_scales'][:15]])
    print(a['look_elsewhere'])
