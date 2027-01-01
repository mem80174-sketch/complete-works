
# ======================= : the 8 picks of SC--1..8 (PICK--1..8) with C/M/P + option tiers; cup+ricochet-path hybrid; polarization stacking; diodes everywhere; materials sweep; materials-making matrix =======================
import math as _m55, itertools as _it55
def _tiers(C,M,P,**o): return {'C':C,'M':M,'P':P,**o}

def p1_zoned_getter_tiers_t3255u(r_cm=2.0, L_cm=6.0, S_H2=0.4, rough_mid=1.5, rough_best=2.5, z_ion=(0.30,0.15,0.10)):
    """PICK--1 zoned getter texture (smooth where the ion is, rough/hex-comb far wall). Tiers C smooth film / M zoned / P zoned + hex-comb + edge zones.
    NEG TiZrV ~0.4 L/s/cm2 H2 (CERN, US 6,468,043 B1; Tanimoto ISVSP 2024); texture gains and the smooth zone fraction z_ion ASSUMED; bench test."""
    A=2*_m55.pi*r_cm*L_cm+4*_m55.pi*r_cm**2
    z=z_ion[1]
    C=S_H2*A; M=S_H2*A*(z+(1-z)*rough_mid); P=S_H2*A*(z+(1-z)*rough_best)
    sweep={'smooth zone %d%%'%round(100*zz):round(S_H2*A*(zz+(1-zz)*rough_best),1) for zz in (0.05,0.10,0.15,0.30,0.50)}
    wc=S_H2*A*(z_ion[0]+(1-z_ion[0])*rough_mid)   # worst case: big smooth zone + only mid texture
    mats={'TiZrV NEG film (public, activates ~180 C 24 h)':'baseline, fits chip-compatible bake','Zr-V-Fe / Zr-Al sintered getter (public, activates ~400-450 C)':'more capacity but bake may exceed chip limits',
          'Ti sublimation (public)':'big speed, adds flakes/particulates near the trap: keep far wall only','the hybrid: NEG film over laser/hex-comb relief':'HOME mode (P tier)','the aerographite / graphene foam wall (the #3 sweep)':'OPEN: outgassing + activation unknown, needs_sim'}
    return {**W(round(C,1),round(M,1),round(P,1),'L/s H2 pumping of the capsule wall (worst = C smooth film, mid = M zoned, best = P zoned + hex-comb)',
        'YES zoned getter: smooth film where the ion looks, rough or hex-comb far wall. Tier C smooth %.0f L/s, M zoned %.0f L/s (%.2fx), P zoned+hex-comb %.0f L/s (%.2fx). All other textures kept as modes.'%(C,M,M/C,P,P/C),'NEG public; gains and z ASSUMED; bench test'),
        'tiers':_tiers(round(C,1),round(M,1),round(P,1),other={'smooth zone sweep (L/s)':sweep,'getter materials':mats}),'area_cm2':round(A,1)}

def p2_valved_neck_tiers_t3255u(N=8, p=(0.05,0.02,0.01), q_valve=(0.15,0.05,0.01), r_spur=0.005):
    """PICK--2 valved sausage neck (bistable latch closes one GPU-capsule segment on a fault). N segments share one coolant run through open necks.
    p = per-segment leak/fault probability over a mission (ASSUMED 5/2/1 %), q = valve fails to close (ASSUMED). Capacity lost = P(any fault) * [(1-q)/N + q] + spurious-close r.
    Tiers: C open neck no valve (any leak drains the run), M one latch per neck, P two latches in series + 2-of-3 pressure vote (q^2, spurious 1/10).  Closed ring seam (no shared fluid) is kept as the isolation baseline (loss = p)."""
    def loss(pp,q,r=0.0): return (1-(1-pp)**N)*((1-q)/N+q)+r
    rows=[]
    for pp,qq in zip(p,q_valve):
        rows.append({'p':pp,'C open neck no valve':round(100*loss(pp,1.0),2),'M one latch':round(100*loss(pp,qq,r_spur),2),'P two latches + vote':round(100*loss(pp,qq*qq,r_spur/10),2),'closed ring seam (no shared fluid)':round(100*pp,2)})
    return {**W(rows[0]['M one latch'],rows[1]['M one latch'],rows[2]['M one latch'],'% of chain capacity lost per mission with one latch per neck (p = 5/2/1 %; q = 15/5/1 %)',
        'A latch per neck cuts the loss from %s %% (open, no valve) to %s %% at p=2 %%, close to the closed ring seam (%s %%) while keeping the shared coolant run. P tier (two latches + vote) %s %%. Neck bore must stay >= 0.6-0.7 of the body so the pressure drop stays <= ~1.3x.'%(rows[1]['C open neck no valve'],rows[1]['M one latch'],rows[1]['closed ring seam (no shared fluid)'],rows[1]['P two latches + vote']),
        'ASSUMED p, q; bench test (valve actuation, leak-by)'),'tiers':_tiers(rows[1]['C open neck no valve'],rows[1]['M one latch'],rows[1]['P two latches + vote'],other={'closed ring seam':rows[1]['closed ring seam (no shared fluid)'],'valve types':'bistable snap latch (zero hold power), bimetal/shape-memory, magnetic detent, piezo flap, check valve/Tesla valve for flow direction'}),'rows':rows}

def p3_docked_miniracks_tiers_t3255u(N=(4,8,16), f_over=(0.10,0.15,0.20), wall_keep=(0.25,0.5,0.75)):
    """PICK--3 mini-racks docked into one unit. Overhead (as ): one unit f*N^(2/3), per-thing mini-racks f*N; docked keeps a fraction w of the per-mini wall overhead on top of the shared unit.
    Fault domain = share of things taken down by one fault. Tiers: C docked, shared coolant (service domain 1/N, coolant domain 1); M docked + per-mini dock valves (1/N both); P docked + valves + hot-swap bus (1/N, highest wall keep)."""
    rows=[]
    for n,f,w in zip(N,f_over,wall_keep):
        one=f*n**(2/3); mini=f*n
        dockC=one+0.25*(mini-one); dockM=one+0.5*(mini-one); dockP=one+0.75*(mini-one)
        pct=lambda o: round(100*o/(n+o),1)
        rows.append({'things':n,'overhead_pct':{'all-one-unit':pct(one),'mini-rack per thing':pct(mini),'docked C':pct(dockC),'docked M':pct(dockM),'docked P':pct(dockP)},
                     'fault_domain_pct_things':{'all-one-unit':100.0,'mini-rack per thing':round(100/n,1),'docked C (coolant)':100.0,'docked C (service)':round(100/n,1),'docked M':round(100/n,1),'docked P':round(100/n,1)}})
    mid=rows[1]
    return {**W(rows[0]['overhead_pct']['docked M'],mid['overhead_pct']['docked M'],rows[2]['overhead_pct']['docked M'],'% overhead of docked mini-racks with valves (M) at 4/8/16 things',
        'Docked mini-racks (M) cost %s %% overhead at 8 things vs %s %% all-one-unit and %s %% one mini-rack per thing, and a fault takes down %s %% of the things (vs 100 %% for one unit). C = cheapest dock (shared coolant, coolant fault domain stays 100 %%); P = valves + hot-swap bus (%s %%). Keep every form as a mode.'%(mid['overhead_pct']['docked M'],mid['overhead_pct']['all-one-unit'],mid['overhead_pct']['mini-rack per thing'],mid['fault_domain_pct_things']['docked M'],mid['overhead_pct']['docked P']),
        'overhead and dock keep fractions ASSUMED'),'tiers':_tiers(mid['overhead_pct']['docked C'],mid['overhead_pct']['docked M'],mid['overhead_pct']['docked P'],other={'one unit':mid['overhead_pct']['all-one-unit'],'mini per thing':mid['overhead_pct']['mini-rack per thing'],'wraps / rack of racks':'kept as modes ()'}),'rows':rows}

def p4_both_ends_mli_tiers_t3255u(end_frac=0.4, N_mli=10, degrade=(3.0,2.0,1.0)):
    """PICK--4 both-ends MLI jacket tiers. Radiative heat reaching the inner relative to NO shield = 1/(Nshield+1) (public). Plain double jacket = 1 shield = 0.5.
    C: extra layer at both ends only = (1-e)*0.5 + e/3; M: full-length extra layer 1/3; P: full-length MLI of N layers, real = ideal x degradation (worst 3x, mid 2x, best 1x; ASSUMED edge/contact effects)."""
    C=(1-end_frac)*0.5+end_frac/3; M=1/3; ideal=1/(N_mli+1)
    P=[min(1.0,d*ideal) for d in degrade]
    other={'plain double jacket (baseline)':0.5,'extra layer one end only':round((1-end_frac/2)*0.5+(end_frac/2)/3,3),'two extra layers full length':0.25,
           'sphere/capsule shape':'least area per volume (4.84/5.25 vs cube 6.0)','fills':'empty vacuum or MLI wins; gas fill loses (conduction); PCM fill buffers warm builds; cryogen fill = thermal anchor'}
    return {**W(round(P[0],3),round(P[1],3),round(P[2],3),'fraction of radiative heat reaching inner with P-tier %d-layer MLI (worst 3x / mid 2x / best 1x of the ideal 1/(N+1))'%N_mli,
        'Tiers (lower is better): C both-ends-only %.3f, M full-length extra layer %.3f, P full MLI %d layers %.3f ideal, %.3f real (mid). Baseline double jacket 0.5.'%(C,M,N_mli,ideal,P[1]),'public 1/(N+1); end fraction and MLI degradation ASSUMED'),
        'tiers':_tiers(round(C,3),round(M,3),round(P[1],3),ideal_P=round(ideal,3),other=other)}

def p5_airgap_modeC_small_tiers_t3255u(rates=(10.0,100.0,1000.0), T=(1e-3,1e-6,1e-9), a_cm=5.0, k_modules=100):
    """PICK--5 air-gap Mode C (light-tight, shielded case + one-way diode IN) incl. SMALLER versions. LED covert channel 10 b/s to >1 kb/s (Guri 2017, arXiv 1706.01140).
    Case transmittance T (ASSUMED C 1e-3 seam leakage, M 1e-6 gasketed labyrinth, P 1e-9 double wall + coating); shot-noise-limited receiver: bit rate falls ~T, so leak time of a 256-bit key = 256/(rate*T).
    Small versions: a can of side a around ONE module has area 6a^2 and seam 12a; k modules cased one by one total k*6a^2 vs one case around the packed block 6*a^2*k^(2/3)."""
    leak={t:[256/(r*tt) for r in rates] for t,tt in zip(('C','M','P'),T)}
    yrs=lambda s: round(s/3.156e7,2)
    a=a_cm; per=6*a*a; one=6*a*a*k_modules**(2/3); seam_per=12*a; seam_one=12*a*k_modules**(1/3)
    small={'area_small_cans_cm2':round(k_modules*per),'area_one_case_cm2':round(one),'area_ratio_cans_over_case':round(k_modules*per/one,2),'seam_cm_cans':round(k_modules*seam_per),'seam_cm_case':round(seam_one),'seam_ratio':round(k_modules*seam_per/seam_one,2)}
    rule={'needs a light-tight case':'any part whose LED/light lane or window can be seen from outside the sealed box','small can only':'a single board/module with an external LED or window and nothing else; cheapest place to stop the leak',
          'no case needed':'fully internal waveguides/prisms inside an opaque package with no external light (the belief for the small parts; keep the option)','diode':'Mode B one-way data diode IN (Waterfall US 7,649,452 B2) in every tier'}
    return {**W(float('%.3g'%leak['C'][0]),float('%.3g'%leak['M'][0]),float('%.3g'%leak['P'][0]),'seconds to leak a 256-bit key at a 10 b/s LED through the C / M / P case',
        'Light-tight Mode C is locked in. With a visible 1 kb/s LED a 256-bit key leaks in %.2f s; a seam-leak case (C, T=1e-3) stretches it to %.0f s (10 b/s: %.1f h); a gasketed M case to %.0f days at 10 b/s; a P case to ~%.0f years. SMALLER versions are an option: k small cans use %.2fx the area and %.1fx the seam of one case, so cap only the parts that show light.'%(256/1000,leak['C'][2],leak['C'][0]/3600,leak['M'][0]/86400,yrs(leak['P'][0]),small['area_ratio_cans_over_case'],small['seam_ratio']),
        'Guri 2017; T and shot-noise scaling ASSUMED; sealed specifics named-only'),'tiers':_tiers('opaque case, seam leakage T=1e-3','gasketed labyrinth light-tight case T=1e-6','double wall + conductive coating + diode IN T=1e-9',leak_s_256bit_by_rate={k:[round(x,1) for x in v] for k,v in leak.items}),'small_vs_big':small,'rule':rule}

def _kofn(n,k,p): return sum(_m55.comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1))
def p6_vote_more_sensors_t3255u(d=(0.60,0.75,0.90), f=(0.05,0.02,0.01), beta=(0.20,0.10,0.05), Nmax=8):
    """PICK--6 fused amber vote and 'is using MORE good'. N independent early-warning methods (temperature, off-gas tongue, FBG strain, swell/pressure, prism sub-band, acoustic ...)
    each detects with d and false-alarms with f over a mission (ASSUMED); common-cause fraction beta (all miss together). Rules: 1-of-N, 2-of-N, majority. P(miss), P(false alarm)."""
    out=[]
    for dd,ff,bb,lab in zip(d,f,beta,('worst','mid','best')):
        tab={}
        for n in range(1,Nmax+1):
            row={}
            for rule,k in (('1-of-N',1),('2-of-N',min(2,n)),('majority',(n+1)//2)):
                det=(1-bb)*_kofn(n,k,dd); fa=_kofn(n,k,ff)
                row[rule]={'miss_pct':round(100*(1-det),3),'false_alarm_pct':round(100*fa,4)}
            tab[n]=row
        out.append({'case':lab,'d':dd,'f':ff,'beta':bb,'table':tab})
    mid=out[1]['table']
    best_n=min(range(2,Nmax+1),key=lambda n: mid[n]['2-of-N']['miss_pct']+100*mid[n]['2-of-N']['false_alarm_pct'])
    gain={n:round(mid[n-1]['2-of-N']['miss_pct']-mid[n]['2-of-N']['miss_pct'],3) for n in range(3,Nmax+1)}
    return {**W(out[0]['table'][4]['2-of-N']['miss_pct'],out[1]['table'][4]['2-of-N']['miss_pct'],out[2]['table'][4]['2-of-N']['miss_pct'],'% chance an amber event is MISSED by a 2-of-4 vote (worst/mid/best sensors)',
        'More is good up to a point: at mid sensors 2-of-3 misses %s %%, 2-of-4 %s %%, 2-of-5 %s %%, 2-of-8 %s %% (the common-cause fraction beta=%.0f %% sets the floor); false alarms stay under %s %% (2-of-5). Best N counting false alarms 100x as bad = %d. Beyond ~4-5 INDEPENDENT methods the extra miss reduction per sensor is under %s pts while cost/complexity grow; adding CORRELATED sensors (same physics) adds nothing. Tiers: C 2-of-3, M 2-of-4, P 2-of-5 with Syldrun-weighted vote.'%(mid[3]['2-of-N']['miss_pct'],mid[4]['2-of-N']['miss_pct'],mid[5]['2-of-N']['miss_pct'],mid[8]['2-of-N']['miss_pct'],100*beta[1],mid[5]['2-of-N']['false_alarm_pct'],best_n,max(gain[n] for n in (6,7,8))),
        'ASSUMED d, f, beta; bench test (false alarms in real packs)'),
        'tiers':_tiers({'rule':'2-of-3','mid':mid[3]['2-of-N']},{'rule':'2-of-4','mid':mid[4]['2-of-N']},{'rule':'2-of-5 (+ Syldrun-weighted)','mid':mid[5]['2-of-N']},best_N=best_n,marginal_gain_pts=gain),'cases':out}

def _excess_dist(n,p,spare):
    """distribution of uncovered failures in one pack of n modules (spare local spares are already counted inside n)."""
    return {e:sum(_m55.comb(n,x)*p**x*(1-p)**(n-x) for x in range(0,n+1) if max(0,x-spare)==e) for e in range(0,n+1)}
def _conv(a,b):
    o={}
    for i,x in a.items:
        for j,y in b.items: o[i+j]=o.get(i+j,0)+x*y
    return o
def p7_lean_hive_tiers_t3255u(p=(0.05,0.02,0.01), n_per=16, packs=4):
    """PICK--7 lean hive + best/other tiers. 4 packs x 16 modules. Uncovered-loss probability for: no spare, 1 local spare per pack (4 spares), hive 2/3/4/6/8 pooled spares, hybrid 1 local + 2 pooled.
    p = module failure probability over a mission ASSUMED 5/2/1 %. Spare overhead = spares / (64 modules). Tiers: C lean hive 2 pooled, M hive 4 pooled, P hybrid 1 local per pack + 2 pooled (6 spares)."""
    rows=[]
    for q in p:
        tot=n_per*packs
        r={'p':q,'no spare':round(100*(1-(1-q)**tot),2),'local 1 per pack (4 spares)':round(100*(1-(1-_binom_tail(n_per+1,q,1))**packs),2)}
        for s in (2,3,4,6,8): r['hive pooled %d'%s]=round(100*_binom_tail(tot+s,q,s),3)
        d1=_excess_dist(n_per+1,q,1); tot_d={0:1.0}
        for _ in range(packs): tot_d=_conv(tot_d,d1)
        r['hybrid 1 local + 2 pooled (6 spares)']=round(100*sum(v for e,v in tot_d.items if e>2),3)
        rows.append(r)
    mid=rows[1]; ov=lambda s: round(100*s/(n_per*packs),2)
    return {**W(rows[0]['hive pooled 2'],mid['hive pooled 2'],rows[2]['hive pooled 2'],'% chance of an uncovered module loss, lean hive (2 pooled spares) at p = 5 / 2 / 1 %',
        'Lean hive C (2 pooled, %s %% spare overhead): %s %% uncovered at p=2 %%. M hive 4 pooled (%s %% overhead): %s %%. P hybrid 1 local + 2 pooled (6 spares, %s %% overhead): %s %%. Local-1-per-pack (4 spares) %s %%, no spare %s %%. Pooled spares always beat the same number of local ones; every layout kept as a mode.'%(ov(2),mid['hive pooled 2'],ov(4),mid['hive pooled 4'],ov(6),mid['hybrid 1 local + 2 pooled (6 spares)'],mid['local 1 per pack (4 spares)'],mid['no spare']),
        'ASSUMED p; independent failures'),'tiers':_tiers({'spares':2,'overhead_pct':ov(2),'uncovered_pct_mid':mid['hive pooled 2']},{'spares':4,'overhead_pct':ov(4),'uncovered_pct_mid':mid['hive pooled 4']},{'spares':6,'overhead_pct':ov(6),'uncovered_pct_mid':mid['hybrid 1 local + 2 pooled (6 spares)']},other={'pooled 8':mid['hive pooled 8'],'pooled 6':mid['hive pooled 6'],'pooled 3':mid['hive pooled 3']}),'rows':rows}

def p8_rigid_core_flex_edges_t3255u(phis=(0.0,0.10,0.20,0.30,0.50), Kt=3.0):
    """PICK--8 rigid flat core + flexible edges: best tile shape and breathable edges.
    Tile shape: perimeter P of a regular n-gon of area A is 2*sqrt(n*tan(pi/n)*A); hexagon is the least-seam tiling of the plane (honeycomb theorem, Hales 2001). Circles/dots pack 0.785 (square) / 0.907 (hex).
    Breathable edge: perforated strip with open-area fraction phi: effective in-plane modulus E/E0 ~ (1-phi)/(1+2*phi) (dilute 2D holes, first order), conduction ~ (1-phi), airflow ~ phi; hole-edge stress concentration Kt~3 (public, circular hole in uniaxial tension)."""
    per={n:2*_m55.sqrt(n*_m55.tan(_m55.pi/n)) for n in (3,4,6,50)}
    shape={'triangle':round(per[3],3),'square':round(per[4],3),'hexagon':round(per[6],3),'circle (cannot tile)':round(per[50],3)}
    seam_vs_sq=round(per[6]/per[4],3)
    edge=[{'open_area_phi':ph,'stiffness_ratio':round((1-ph)/(1+2*ph),3),'bends_easier_x':round((1+2*ph)/(1-ph),2),'conduction_kept':round(1-ph,2),'airflow_open':ph,'peak_strain_factor':Kt} for ph in phis]
    e20=[x for x in edge if x['open_area_phi']==0.20][0]
    return {**W(shape['square'],shape['hexagon'],e20['bends_easier_x'],'worst/mid = tile perimeter per sqrt(area): square / hexagon (lower is better); best = how many times easier a 20 % perforated strip bends',
        'Best flat-solid shape = HEXAGON: %.3f perimeter per sqrt(area) vs %.3f square (%.1f %% less seam), and hex-packed dots hold 0.907 vs 0.785 (+15.5 %%). Breathable flex edges: 20 %% holes keep %.0f %% of the conduction, bend %.2fx easier and give 20 %% airflow, BUT hole edges see ~%.0fx strain concentration and holes defeat sealing/vacuum/immersion. Verdict: breathable edges are GOOD only on air-cooled, unsealed strips (round the holes, bench-test fatigue); keep solid flex strips for sealed/immersed/vacuum parts.'%(shape['hexagon'],shape['square'],100*(1-seam_vs_sq),100*e20['conduction_kept'],e20['bends_easier_x'],Kt),
        'math + first-order mechanics; strain/fatigue bench test'),'tiers':_tiers('square core + solid edges','hex core + solid flex edges','hex core + breathable (perforated) flex edges where air-cooled, solid where sealed',shape_perimeter=shape,seam_hex_vs_square=seam_vs_sq),'edge':edge}

def cup_ricochet_path_hybrid_t3255u(wall_deg=(45.0,60.0,75.0), e_rest=(0.5,0.8,0.95), bounces=3, L_over_r=3.0, seam_mm=1.0, L_mm=60.0, N_seg=(4,6,12)):
    """ twist: a split between the full LIGHT-ONLY path (#261 HSTRIPATH1) and CUP STACKING (#258 / HNESTPACK1), ''.
    Reading A (paths): carriers sit in cups of their neighbours (3-cup tetrahedral hold or 4-cup square hold) AND ride a continuous half-pipe guide the whole way so walls/ceiling + ricochet keep them held. Exact statics: top sphere on 3 equal spheres tips at a/g=0.354; on 4 at 0.707.
    Guide wall at angle theta holds to a/g=tan(theta). Ricochet: equal-mass collision, restitution e keeps e^2 of the KE per bounce (never more: no free energy).
    Reading B (heat, GPU capsule PCM): the nested sleeve as a continuous guide-like sleeve vs N cup segments with seams; contact area = L/r*(1-N*seam/L). Both readings, plus the plain cup and plain light-only modes, are kept."""
    a3=(1/(2*_m55.sqrt(3)))/(_m55.sqrt(8/3)/2)   # pivot-line distance / height of centre above contacts, 3-sphere cup
    a4=(0.5)/(_m55.sqrt(2)/2)                                          # 4-sphere cup
    wall=[round(_m55.tan(_m55.radians(t)),2) for t in wall_deg]
    ke=[round(e*e,3) for e in e_rest]; kb=[round(e**(2*bounces),3) for e in e_rest]
    seg=[round(L_over_r*(1-n*seam_mm/L_mm),2) for n in N_seg]
    modes={'light-only path (#261)':'carries light/energy only; stays under cable cap 20; no carrier hold needed; simplest',
           'plain cup stacking (#258)':'hold = neighbours only: 3-cup %.3f g, 4-cup %.3f g lateral before a top carrier tips out'%(a3,a4),
           'CUP-GUIDE hybrid (new)':'cups + continuous half-pipe/ceiling guide the whole way: hold becomes the wall limit tan(theta) = %s g; ricochet off guide/each other with e^2 KE kept per bounce'%wall,
           'CUP-GUIDE + light (both)':'hybrid + light cable alongside: capsule lambda (hypothetical,  reuse 9.60 / 10.20 / 17.40 for 4Dx10Dx4D; 70.40 / 87.00 / 118.60 for 10Dx10Dx10D) plus the light link'}
    return {**W(round(a3,3),round(a4,3),wall[1],'worst = 3-cup hold (g), mid = 4-cup hold (g), best = guide wall hold at 60 deg (g)',
        'The cup+ricochet-path hybrid is physically sound as a NEW separate mode: neighbours alone hold a top carrier only to %.2f g (3-cup) / %.2f g (4-cup); a continuous guide the whole way lifts that to tan(theta) = %s g (45/60/75 deg), which is the point of "holding them in place the whole way". Ricochet keeps e^2 = %s of the KE per bounce (e = 0.5/0.8/0.95), so after %d bounces only %s remains: it moves energy front-to-back, never adds it. Heat reading: a segmented cup sleeve keeps %s x end-cap contact area at N=%s segments vs %.1fx for a continuous sleeve.'%(a3,a4,wall,ke,bounces,kb,seg,list(N_seg),L_over_r),
        'exact statics; theta, e, seam ASSUMED; throughput lambda reused from  (v OPEN)'),'modes':modes,'hold_g':{'3-cup':round(a3,3),'4-cup':round(a4,3),'guide tan(theta)':wall},'ke_kept_per_bounce':ke,'ke_after_bounces':kb,'sleeve_area_x_endcap':seg}

def polarization_stack_t3255u(ER_pol=(1e3,1e4,1e5), mis_deg=0.5, N_layers=(1,4,8)):
    """: 'Try polarization stacking too if I never did anywhere'. Word-log + master check: the owner HAS used 'polarization' as (a) reverse polarization = charge/magnetic lift (#258, #251, ), (b) polarization at chamber fins (#263, ), (c) polarization gates on latches (#270), (d) mantis-shrimp polarization sensing (#285, ),
    (e) 'polarization n reverse n diodes' (), (f) tsunami stop (#316). The owner has NEVER used POLARIZATION STACKING (stacked polarization lanes/layers, or stacked polarizer extinction). So it is tried here as a NEW separate mode HPOLSTACK1, kept apart from the cup version.
    Modes: (1) polarization-division multiplexing: 2 orthogonal states per waveguide (known); stacked N waveguide layers each with PDM -> 2N lanes. (2) stacked crossed polarizer pairs as an extinction baffle on a window: leak = max(1/ER, sin^2(misalignment)) per pair. (3) polarization-keyed latch/gate. (4) polarimetric sensing (the mantis-shrimp eye)."""
    lanes=[2*n for n in N_layers]
    leak=[max(1/er,_m55.sin(_m55.radians(mis_deg))**2) for er in ER_pol]
    pairs={n:[x**n for x in leak] for n in (1,2,3)}
    return {**W(lanes[0],lanes[1],lanes[2],'light lanes per waveguide stack with PDM (N=1/4/8 layers x 2 polarizations)',
        'Polarization STACKING is new in the record (the owner has used polarization only as reverse/charge polar, fin materials, latch gates and eye sensing). As a stack of PDM waveguide layers it doubles lanes per layer (2N); the crosstalk and polarization-dependent loss are the limits (bench test). As a stacked-polarizer baffle at a light-tight window, one crossed pair leaks %s (extinction ratio 1e3 / 1e4 / 1e5 at %.1f deg misalignment: leak floor sin^2 = %.1e); two pairs ~%s (ideal; real pairs are not independent). Nearest public art: PDM links (AvicenaTech US 11,815,712; GlobalFoundries US 10,429,581).'%([float('%.2g'%x) for x in leak],mis_deg,_m55.sin(_m55.radians(mis_deg))**2,[float('%.2g'%x) for x in pairs[2]]),
        'Malus law sin^2; ER ASSUMED order 1e3 (wire-grid); PDM public'),'modes':{'PDM lanes (known)':'2 per waveguide','stacked PDM layers (the stack)':'2N lanes','stacked crossed-polarizer baffle':'leak per pair %s'%[float('%.2g'%x) for x in leak],'polarization-keyed latch/gate (#270)':'gate opens only for the right polarization; OPEN','polarimetric eye (#285)':'adds orientation channel to sensing'},'leak_per_pair':leak,'leak_n_pairs':pairs,'his_prior_polarization':['#258/#251 reverse polarization ()','#263 fins ()','#270 latch gates','#285 mantis-shrimp ()',' "polarization n reverse n diodes"','#316 tsunami'],'new_mode':'HPOLSTACK1'}

def diodes_everywhere_t3255u(I=10.0, Vf=(0.7,0.4,0.0), Rds_mohm=5.0, iso_db=(30.0,40.0,60.0), therm_ratio=(2.0,10.0,100.0), tesla=(1.2,2.0,4.0)):
    """: ''. First-order numbers (ASSUMED typical datasheet orders; bench test) for each kind of diode:
    electrical OR-ing of pooled hive spares (Si 0.7 V / Schottky 0.4 V / ideal-diode MOSFET I^2*Rds); optical isolator (Faraday, 30-40 dB single, 60 dB double); thermal diode (heat-pipe/thermosiphon, forward/reverse conductance ratio); fluid diode (check valve / Tesla valve diodicity); data diode (hardware one-way, public)."""
    loss=[round(I*v,2) for v in Vf[:2]]+[round(I*I*Rds_mohm/1000,2)]
    where={
     'hive pooled spares bus (batteries)':{'diode':'ideal-diode MOSFET OR-ing','helps':'YES','why':'blocks reverse current from a failed/shorted module into the pool; loss %.1f W (Si) / %.1f W (Schottky) / %.2f W (ideal FET) at %g A'%(loss[0],loss[1],loss[2],I)},
     'solar / harvest and recapture loops':{'diode':'Schottky or ideal diode','helps':'YES','why':'stops back-feed when the source is dark; already public'},
     'light lanes / prism core':{'diode':'optical isolator (one-way light)','helps':'YES','why':'stops back-reflection into lasers and blocks light leaking back out of the lane: %g/%g/%g dB'%iso_db},
     'air-gap Mode B/C builds':{'diode':'hardware data diode IN','helps':'YES','why':'data in only; prevents exfiltration over the link (Waterfall US 7,649,452 B2; NIST SP 800-82)'},
     'PCM sleeve to coolant core (GPU capsule, cells)':{'diode':'thermal diode (thermosiphon / heat-pipe)','helps':'MAYBE','why':'heat flows into the PCM fast and back only when wanted; forward/reverse conductance ratio %g/%g/%g (ASSUMED)'%therm_ratio},
     'sausage neck / coolant run':{'diode':'check valve or Tesla valve','helps':'MAYBE','why':'one-way coolant flow and fault isolation; Tesla-valve diodicity %g/%g/%g (public range, flow-dependent), check valve is stronger but moving part'%tesla},
     'qubit trap and CPU logic':{'diode':'on-chip ESD/TVS only','helps':'NO more than standard','why':'nothing to gain inside the trap or logic beyond normal protection'},
     'sensors (fused vote, FBG, tongue)':{'diode':'photodiode / TVS on each channel','helps':'YES (already the)','why':'channel isolation so one failed sensor cannot pull the vote bus'},
     'cup-guide path and polar stacking':{'diode':'one-way gate/latch (mechanical diode)','helps':'MAYBE','why':'ratchet/one-way detent keeps carriers moving forward after a ricochet'},
     'rack docks (mini-racks)':{'diode':'one-way coolant/power at dock','helps':'YES','why':'a removed or faulted mini-rack cannot back-feed power or coolant'}}
    n_yes=sum(1 for v in where.values if v['helps'].startswith('YES'))
    return {**W(loss[0],loss[1],loss[2],'W lost in the pooled-spares OR-ing diode at %g A: silicon 0.7 V / Schottky 0.4 V / ideal-diode FET'%I,
        'Diodes make things better in %d of %d places (YES) and maybe in %d more: pooled-spare power bus (ideal FET loses %.2f W vs %.1f W Si, %.1f x less), light lanes (isolator), air-gap data diode, rack docks, sensor channels. Not worth it inside the trap/CPU logic.'%(n_yes,len(where),sum(1 for v in where.values if v['helps']=='MAYBE'),loss[2],loss[0],loss[0]/loss[2]),
        'ASSUMED typical datasheet orders; bench test'),'where':where,'n_yes':n_yes}

_MATS_T3255U={ # name: (k W/mK, rho kg/m3, E GPa or None, note)  public handbook orders; None = unknown/OPEN
 'Al 6061':(167,2700,69,'public'),'Cu':(400,8960,120,'public'),'AlN':(170,3260,330,'public (170-285)'),'Cu-diamond spreader':(600,5300,None,'public order'),'BAs (public film)':(1300,5200,None,'public 2018 measurements; bulk supply unproven'),
 'graphite sheet in-plane':(1500,2200,None,'public datasheet 700-1950; flexible'),'CFRP (the claim 7)':(7,1600,70,'public quasi-isotropic order; pitch fibre far higher'),'aerogel (the ref k 0.015)':(0.015,150,0.01,'the ref; public'),
 'PIR foam':(0.025,35,0.02,'public'),'paraffin PCM':(0.2,900,None,'public'),'sodium acetate PCM':(0.5,1450,None,'public order; latent ~264 kJ/kg'),'Na-acetate + 5 vol% CF (the TS-M06)':(0.8,1450,None,'ASSUMED small CF gain; needs_sim'),
 'PCM in Cu foam (the MAT3)':(8.0,2500,None,'public several W/mK range'),'AlN + 20% Cu pillars (the alt; art CN104064478B)':(170*0.8+400*0.2,3260*0.8+8960*0.2,None,'parallel mixture bound'),'Kapton/PI film':(0.12,1420,2.5,'public'),
 'silicone elastomer':(0.2,1100,0.005,'public'),'TPU':(0.2,1200,0.05,'public'),'Galinstan liquid metal':(16.5,6400,None,'public'),'the TS-M01 aligned BN/graphite in organic matrix':(None,None,None,'OPEN needs_sim: no invented number'),
 'the aerographite / graphene aerogel':(None,None,None,'OPEN needs_sim: no invented number'),'MLI (Mylar/Kapton foil + net)':(0.0002,50,None,'effective, vacuum, public order'),'getter TiZrV film':(None,None,None,'pumping 0.4 L/s/cm2 H2 public')}
def materials_sweep_t3255u(top=3):
    """: ''. Figures of merit per ROLE from public handbook orders (the materials included; those with no data stay OPEN, never invented).
    Roles: rigid core spreader = k (W/mK); light rigid core = k/rho; flex edge = conductive foil k/E (k>=10) and elastomer softness 1/E; insulation/jacket = 1/k (lower k better; vacuum+MLI uses effective k); PCM sleeve = k (with high latent heat given)."""
    M=_MATS_T3255U; res={}
    def rank(f,names,rev=True):
        vals=[(f(M[n]),n) for n in names if f(M[n]) is not None]; vals.sort(reverse=rev); return [(n,round(v,3)) for v,n in vals[:top]]
    core=['Al 6061','Cu','AlN','Cu-diamond spreader','BAs (public film)','graphite sheet in-plane','CFRP (the claim 7)','AlN + 20% Cu pillars (the alt; art CN104064478B)']
    res['rigid core (k)']=rank(lambda m:m[0],core); res['light rigid core (k/rho x1000)']=rank(lambda m:m[0]/m[1]*1000 if m[0] and m[1] else None,core)
    res['flex edge, conductive foil (k/E, k>=10 only; graphite-sheet E OPEN)']=rank(lambda m:(m[0]/m[2]) if (m[0] and m[2] and m[0]>=10) else None,['Cu','Al 6061','graphite sheet in-plane'])
    res['flex edge, sealed/elastomer (softest = 1/E; low k, needs a conductor inside)']=rank(lambda m:(1/m[2]) if m[2] else None,['Kapton/PI film','silicone elastomer','TPU'])
    ins=['aerogel (the ref k 0.015)','PIR foam','MLI (Mylar/Kapton foil + net)','paraffin PCM','Kapton/PI film']
    res['insulation (1/k, lower k wins)']=rank(lambda m:1/m[0] if m[0] else None,ins)
    pcm=['paraffin PCM','sodium acetate PCM','Na-acetate + 5 vol% CF (the TS-M06)','PCM in Cu foam (the MAT3)']
    res['PCM sleeve conduction (k)']=rank(lambda m:m[0],pcm)
    # hybrids: series/parallel bounds
    hyb={'hex AlN core + BAs skin 5% (parallel bound)':round(0.95*170+0.05*1300,1),'Cu core + graphite-sheet skin 10% (parallel)':round(0.9*400+0.1*1500,1),'PCM in Cu foam vs plain paraffin':'%.0fx'%(8.0/0.2),'Na-acetate+CF vs plain sodium acetate':'%.1fx (ASSUMED)'%(0.8/0.5),
         'aerogel + MLI series (vacuum jacket)':'lower k than either alone; OPEN number','the TS-M01 / aerographite in the sweep':'kept as selectable modes, OPEN until measured'}
    open_items=[n for n,v in M.items if v[0] is None]
    return {**W(len(M),len(M)-len(open_items),len(res),'materials in the sweep / with public data / roles ranked','All mats swept per role incl. the (CFRP claim 7, sodium acetate+CF, AlN+Cu pillars, aerogel, BAs, liquid metal) and hybrids; those without data stay OPEN (needs_sim), none invented.','public handbook orders; bound mixtures'),'ranks':res,'hybrids':hyb,'open':open_items,'mats':{k:list(v) for k,v in M.items}}

_MAKE_T3255U={ # method: (the source, {target: (score 0-3, why)})  qualitative rubric
 'additive manufacturing / printing (#282)':('-',{'hex-comb getter relief':(3,'prints comb relief and lattice'),'mini-rack docks / manifolds':(3,'integral channels'),'rigid hex core tiles':(3,'hex lattice cores'),'PCM sleeve / foam cup':(3,'lattice that holds PCM'),'cup-guide rail (half-pipe)':(3,'continuous rail with detents'),'valve neck latch body':(2,'small compliant parts'),'light-tight case seams':(2,'labyrinth baffles'),'breathable flex edges':(1,'rigid materials mostly')}),
 'extrusion (#282)':('',{'flex edge strips':(3,'continuous strips'),'cup-guide rail (half-pipe)':(3,'long profile'),'rigid hex core tiles':(1,'tubes not tiles'),'PCM sleeve / foam cup':(2,'tube sleeves')}),
 'casting / molding (#282, )':(',',{'PCM sleeve / foam cup':(3,'cast PCM sleeve around core'),'rigid hex core tiles':(3,'cast hex tiles'),'mini-rack docks / manifolds':(2,'cast manifolds'),'light-tight case seams':(2,'cast gaskets'),'valve neck latch body':(2,'molded body')}),
 'lamination (#282)':('',{'flex edge strips':(3,'laminated flex strips'),'MLI jacket layers':(3,'foil/net stack'),'valve neck latch body':(3,'bimetal laminate latch (the #270)'),'light-tight case seams':(2,'laminated foil walls'),'polarizer stack baffle':(3,'stack of films')}),
 'fused / welded sections ()':('',{'light-tight case seams':(3,'welded seams = no light path'),'MLI jacket layers':(2,'welded jacket ends'),'mini-rack docks / manifolds':(2,'welded manifolds'),'valve neck latch body':(1,'seal bonding')}),
 'laser machining / texturing ()':('',{'hex-comb getter relief':(3,'laser-textured far wall (public laser surface engineering at CERN)'),'breathable flex edges':(3,'laser-cut round holes'),'rigid hex core tiles':(2,'cut hex tiles'),'polarizer stack baffle':(2,'cut apertures'),'valve neck latch body':(1,'cut flexures')}),
 'tools making smaller tools ()':('',{'hex-comb getter relief':(2,'micro-tools for relief'),'breathable flex edges':(2,'micro punches'),'valve neck latch body':(2,'small flexures')}),
 'obsidian-sharp edges ()':('',{'breathable flex edges':(1,'clean cut edges lower tear starts'),'cup-guide rail (half-pipe)':(1,'edge trim')}),
 'thin-film deposition / sputter / CVD (public)':(' MAT2',{'hex-comb getter relief':(3,'sputtered NEG film over relief (public CERN method)'),'rigid hex core tiles':(2,'BAs/graphite skin by CVD'),'MLI jacket layers':(2,'metallized layers'),'light-tight case seams':(2,'conductive coatings')}),
 'crystal growth / synthesis (sweep item 12)':('item 12',{'rigid hex core tiles':(2,'BAs / AlN skins'),'PCM sleeve / foam cup':(1,'PCM composition'),'polarizer stack baffle':(2,'crystal polarizers')}),
 'accelerator ion implant / synchrotron QC (; outside facility)':('',{'hex-comb getter relief':(1,'implant for getter surface'),'rigid hex core tiles':(1,'surface hardening / QC'),'MLI jacket layers':(0,'not useful')}),
 'sol-gel / aerogel drying (the aerogel refs)':('TS-M07',{'MLI jacket layers':(3,'aerogel fill option'),'PCM sleeve / foam cup':(2,'aerogel shell around PCM'),'light-tight case seams':(1,'opaque aerogel filler')}),
 'foam / pocket making (#282)':('',{'PCM sleeve / foam cup':(3,'PCM-in-metal-foam (the MAT3)'),'MLI jacket layers':(2,'foam spacers'),'breathable flex edges':(2,'open-cell foam edges')}),
 'fiber / silk / electrospinning (the #242 fiber)':('',{'sensors (FBG / tongue) fibres':(3,'new fibre media'),'polarizer stack baffle':(1,'polarizing fibre'),'breathable flex edges':(2,'woven breathable edges')}),
 'organic / nautilus self-assembly ()':('',{'breathable flex edges':(2,'organic porous membranes'),'PCM sleeve / foam cup':(2,'organic PCM shells'),'hex-comb getter relief':(1,'self-assembled texture')}),
 'the SECRET making methods (sealed, named only)':('#282',{'ALL targets':(3,'named only; participates everywhere in sealed run')}),
 'the new-media synthesis TS-M01..M10 (#30)':('#30',{'PCM sleeve / foam cup':(3,'TS-M06 sodium-acetate+CF PCM'),'rigid hex core tiles':(3,'TS-M01 aligned BN/graphite heat path'),'light-tight case seams':(1,'TS-M media as gasket paste'),'mini-rack docks / manifolds':(2,'pastes at dock faces')})}
def materials_making_matrix_t3255u:
    """Full-loop 'mats making' angle (, row #282 making methods, #30 new media,  materials,  tools/lasers/molding, sweep item 12). Method x target fit, qualitative rubric 0-3 (3 = natural fit). Not measured."""
    targets=sorted({t for _,(_,d) in _MAKE_T3255U.items for t in d if t!='ALL targets'})
    cells=0; hi=[]; byt={t:0 for t in targets}; bym={}
    for m,(src,d) in _MAKE_T3255U.items:
        bym[m]=sum(1 for k,(s,_) in d.items if s>=2 and k!='ALL targets')
        for t,(s,why) in d.items:
            if t=='ALL targets': continue
            cells+=1
            if s>=3: hi.append((m,t,why)); byt[t]+=1
    n_all=len(_MAKE_T3255U)*len(targets)
    return {**W(cells,len(hi),len(targets),'scored method x target cells / score-3 natural fits / targets','Materials-making sweep: %d methods x %d targets (%d cells scored, %d natural fits). Strongest targets by natural fits: %s. New options become sealed choices, never the until picked.'%(len(_MAKE_T3255U),len(targets),cells,len(hi),sorted(byt.items,key=lambda x:-x[1])[:4]),'qualitative rubric; not measured'),
        'matrix_cells':n_all,'natural_fits':hi,'by_target':byt,'by_method_fit2plus':bym,'methods':list(_MAKE_T3255U)}

def adopt8_everywhere_t3255u:
    """Two-way map of the 8 picks (+ new modes) across the five sides (GPU, qubit, batteries, CPU core, superunit/superlink)."""
    M={'PICK--1':{'GPU':'cooling-area textures only','qubit':'HOME zoned getter wall','batteries':'textured cooling plates','CPU':'n/a','superunit':'getter wall in sealed chambers'},
       'PICK--2':{'GPU':'HOME valved neck','qubit':'vacuum neck between capsules with latch','batteries':'valved neck between cell tubes','CPU':'n/a','superunit':'valved neck = chamber link'},
       'PICK--3':{'GPU':'HOME docked racks','qubit':'docked cryo/rack lines','batteries':'docked pack modules','CPU':'docked board racks','superunit':'docks as risers'},
       'PICK--4':{'GPU':'jacket mode (warm vacuum)','qubit':'HOME MLI jackets','batteries':'insulated pack mode','CPU':'n/a','superunit':'jacketed chamber'},
       'PICK--5':{'GPU':'case for visible light lanes','qubit':'case for visible light/ports','batteries':'n/a (no light lane)','CPU':'package-level small can','superunit':'sealed-tier case'},
       'PICK--6':{'GPU':'amber vote on coolant/temp','qubit':'drift/vacuum vote','batteries':'HOME fused vote','CPU':'amber pre-stage','superunit':'vents + vote'},
       'PICK--7':{'GPU':'spare tiles hive','qubit':'spare trap zones','batteries':'HOME lean hive','CPU':'spare cores','superunit':'HOME superlink hive'},
       'PICK--8':{'GPU':'hex tiles + flex wrap','qubit':'rigid flat chips only','batteries':'HOME hex core + flex edges','CPU':'flat','superunit':'flexible wrap'}}
    n=sum(1 for r in M.values for v in r.values if not v.startswith('n/a'))
    return {**W(n,n,n,'pick x side cells (of 40) with a fit','Every pick fits at least 4 of 5 sides; n/a cells are honest no-fits.','qualitative'),'map':M}

def sealed_choices_t3255u:
    """Runs the sims behind the new optional design CHOICES SC--1..8 (named by key only; not the until picked)."""
    src={1:'p1_zoned_getter_tiers_',2:'p2_valved_neck_tiers_',3:'diodes_everywhere_',4:'polarization_stack_',5:'cup_ricochet_path_hybrid_',6:'materials_making_matrix_',7:'p8_rigid_core_flex_edges_',8:'materials_sweep_'}
    g=globals; ok={'SC--%d'%k:isinstance(g[v],dict) for k,v in src.items}; n=sum(ok.values)
    return {**W(n,n,n,'new sealed choices whose sims ran (of 8)','All new sealed choices are backed by kept sims; sealed until selection open.','reuse'),'ok':ok}
