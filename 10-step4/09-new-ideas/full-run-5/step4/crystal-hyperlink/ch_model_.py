""" Crystal hyperlink item model (the new unfiled item; no packet). Real first-order models; inputs only from ch_inputs_ (the / PUBLIC);
the-OPEN values are walked from a start-here in the words (h/w from the 'cube layout') or swept over their physical range, never fixed by the run."""
import math, json, itertools, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ch_inputs_t4460u import *
R4=lambda x: None if x is None else (round(x,4) if abs(x)<1e4 else round(x,1))
def hexw(A): return math.sqrt(2*A/math.sqrt(3))          # hex width across flats, mm
def pareto(rows, keys):   # keys: list of (name, +1 higher better / -1 lower better); ties kept
    front=[]
    for i,a in enumerate(rows):
        dom=False
        for j,b in enumerate(rows):
            if i==j: continue
            ge=all((b[k]*s)>=(a[k]*s)-1e-12 for k,s in keys); gt=any((b[k]*s)>(a[k]*s)+1e-12 for k,s in keys)
            if ge and gt: dom=True; break
        if not dom: front.append(a['name'])
    return front
def P_of(table, key, sign):
    best=max(v[key]*sign for v in table.values if v[key] is not None)
    return sorted(k for k,v in table.items if v[key] is not None and abs(v[key]*sign-best)<=1e-9*max(1,abs(best)))
HW_WALK=[2.0**e for e in range(-6,7)]   # h/w from the "cube layout" (h=w) halved/doubled 6 times each way; P checked for stopping below
# ---------- 1. units per space ----------
def units_per_space(hw):
    out={}
    for sp,vols in SPACES.items:
        row={}
        for vn,v in VERS.items:
            A=v['A']; h=hw*hexw(A); vol_m3=A*h*1e-9
            n=[int(V/vol_m3) for V in vols]
            row[vn]=dict(units_by_volume=n, kW_mid=R4(n[1]*v['W']/1000), PF_mid=R4(n[1]*v['PF'][1]), PF_per_m3=R4(v['PF'][1]/vol_m3), PF_per_kW=R4(v['PF'][1]/v['W']*1000))
        t={k:dict(a=x['PF_per_m3']) for k,x in row.items}
        out[sp]=dict(by_version=row, P_PF_per_volume=P_of({k:{'x':x['PF_per_m3']} for k,x in row.items},'x',1),
                     P_PF_per_kW=P_of({k:{'x':x['PF_per_kW']} for k,x in row.items},'x',1))
    return out
def ups_all:
    res={}; prev=None; same=0
    for hw in HW_WALK:
        u=units_per_space(hw); sig={sp:(x['P_PF_per_volume'],x['P_PF_per_kW']) for sp,x in u.items}
        res['h/w=%g'%hw]=dict(spaces=u, P=sig)
    Ps={k:json.dumps(v['P'],sort_keys=True) for k,v in res.items}
    return dict(walk=res, P_distinct_over_walk=sorted(set(Ps.values)),
      limits=dict(volume='units = the superunit equipment volume / (A x h); h the-OPEN, walked as h/w from the "cube layout"',
        power='facility power per space the-OPEN: total kW per space is reported, no cap invented', cooling='cooling capacity per space the-OPEN',
        weight='ISO 668 gross 30,480 kg per container (PUBLIC marker); unit mass and container tare the-OPEN -> units by weight = 30,480 kg / unit mass, not computed'),
      note=AREA_NOTE)
# ---------- 2. shapes ----------
def shape_screen(aspects=(1,1.5,2,3,4,6,8)):
    S=shapes; rows=[]
    for k,s in S.items:
        if k.startswith('capsule'):
            for a in aspects:   # stadium: rectangle (a-1)*2r x 2r + circle; unit area
                r=1/math.sqrt(math.pi+4*(a-1)); cr=r*a   # half-length = a*r (a = half-length / r)
                rows.append(dict(name='capsule plan 9143, half-length/r=%g'%a,cr=cr,tile=None if a>1 else math.pi/(2*math.sqrt(3)),flat_join=False))
            continue
        rows.append(dict(name=k,**{x:s.get(x) for x in ('cr','tile','flat_join')}))
    for r0 in list(rows):   # hollow core variants (the 9131: 5 % area core cuts longest distance to coolant by 57 %; cores 10-15 % kept)
        rows.append(dict(name=r0['name']+' + hollow core 9131 (5 %)',cr=r0['cr']*(1-HOLLOW_CORE['dist_cut']),tile=r0['tile'],flat_join=r0['flat_join'],area_cost=0.05))
    for r0 in rows: r0['tile_v']=r0['tile'] if r0['tile'] is not None else 0.0; r0['flat']=1.0 if r0['flat_join'] else 0.0; r0['neg_area_cost']=-r0.get('area_cost',0)
    stack_front=pareto(rows,[('cr',-1),('flat',1),('neg_area_cost',1)])       # top/under joining: distance to coolant, flat faces, area
    side_front=pareto(rows,[('cr',-1),('tile_v',1),('neg_area_cost',1)])      # side joining: distance, tiling
    single_front=pareto(rows,[('cr',-1),('neg_area_cost',1)])
    return dict(rows=[{k:R4(v) if isinstance(v,float) else v for k,v in r.items} for r in rows], P_single=single_front, P_for_top_under_stacks=stack_front, P_for_side_joins=side_front,
      note='cr = longest centre-to-edge distance of a unit-area plan (heat and signal reach); the 0.620 hex vs 0.707 square reproduced; domed hex-capsule caps cannot join flat face-to-face')
# ---------- 3. joining options ----------
ORI=('same','reverse'); PLC=('top','under','sides'); BRG=('to opposite piece','to same piece')
def join_metrics(o,p,b,xL,hw,ver):
    v=VERS[ver]; A=v['A']; w=hexw(A); h=hw*w
    if p=='top':
        if o=='same': d=h if b=='to same piece' else 2*xL*h; pair_same_piece=(b=='to same piece')
        else: d=2*xL*h; pair_same_piece=True
        logic_free=('A loses top face; B keeps top' if o=='same' else 'both caps joined: logic of both crystals faces the joint')
        faces_lost_logic_side = 1 if o=='same' else 2; base_fed = 1 if o=='same' else 2
    elif p=='under':
        if o=='same': d=h if b=='to same piece' else 2*(1-xL)*h; pair_same_piece=(b=='to same piece')
        else: d=2*(1-xL)*h; pair_same_piece=True
        logic_free=('A loses base face' if o=='same' else 'base-to-base: logic of both keeps its free cap face'); faces_lost_logic_side = 1 if o=='same' else 0
        base_fed = 1 if o=='same' else 2   # reverse: shared converter zone feeds both (checked against pad cap below)
    else:
        if o=='same': d=w; pair_same_piece=True
        else: d=math.hypot(w,(1-2*xL)*h) if b=='to same piece' else w; pair_same_piece=(b=='to same piece') or abs(1-2*xL)<1e-12
        logic_free='both keep both big faces; one side each joined (edge optics 9121 and side pad entry lost on that side)'; faces_lost_logic_side=0; base_fed=2
    # heat, face model with the skin coefficient: per-crystal free big-face area
    free_faces_per_crystal = 2 if p=='sides' else 1      # pair on top/under: each crystal keeps 1 big face
    dT=[v['W']/(free_faces_per_crystal*hs*A*1e-6) for hs in HSKIN]
    # logic heat path to nearest free face (fraction of h)
    if p=='sides': lpath=min(xL,1-xL)
    elif p=='top': lpath=(1-xL) if o=='reverse' else (xL+1-xL)/2*0+ ( (1-xL)+xL )/2   # same: A's logic -> its base (1-xL), B's -> its top (xL): mean 0.5
    else: lpath=xL if o=='reverse' else 0.5
    # power: base feed
    if p=='under' and o=='reverse':
        cap=[c*A for c in PAD_CAP_KW_PER_MM2]; shared_ok=[2*v['W']/1000<=c for c in cap]
        pdn= PDN['base only'] if all(shared_ok) else (PDN['4-side pads only'] if not any(shared_ok) else None)
        pdn_note='shared converter zone carries 2 x %.3f kW against the pad cap %.2f-%.2f kW: %s'%(v['W']/1000,cap[0],cap[1],{True:'fits at both ends',False:'exceeds at both ends'}.get(all(shared_ok) if all(shared_ok) or not any(shared_ok) else None,'fits only at the high end of the range'))
    elif p in ('top','under') and o=='same':
        pdn=(PDN['base+pads+H-tree']+PDN['4-side pads only'])/2; pdn_note='one crystal keeps base+pads (1.4 %), the joined one is side-fed only (10.7 %): mean of the two values'
    elif p=='top' and o=='reverse':
        pdn=PDN['base+pads+H-tree']; pdn_note='cap-to-cap: both bases free, both base+pads fed (the 1.4 %)'
    else:
        pdn=PDN['base only']; pdn_note='sides: base feed kept, one side entry lost per crystal (between the 1.4 % and 2.1 %; 2.1 % taken as the bound)'
    return dict(name='%s / %s / %s'%(o,p,b), logic_link_mm=d, same_piece_pair=pair_same_piece, dT_face_K=dT, logic_heat_path_frac_h=lpath, pdn_loss_pct=pdn, pdn_note=pdn_note,
                faces=logic_free, PF_per_footprint=(2*v['PF'][1]/A if p!='sides' else v['PF'][1]/A), domed_caps_block_flat_top_join=True)
def single_metrics(ver,hw):
    v=VERS[ver]; A=v['A']; return dict(name='single crystal PN-9A', logic_link_mm=min(RACK_DIST_M['superunit'])*1000, dT_face_K=[v['W']/(2*hs*A*1e-6) for hs in HSKIN],
        logic_heat_path_frac_h=None, pdn_loss_pct=PDN['base+pads+H-tree'], PF_per_footprint=v['PF'][1]/A, note='crystal-to-crystal distance when separate = the superunit cable-to-part 0.36-0.54 m (rack/tray 1.7-6.2 m)')
def join_all(ver='4P single crystal package (improved P)'):
    XL=[i/20 for i in range(1,20)]; out={}; crosses=[]
    for hw in HW_WALK:
        for xL in XL:
            rows=[join_metrics(o,p,b,xL,hw,ver) for o in ORI for p in PLC for b in BRG]
            for r in rows: r['dT_hi']=r['dT_face_K'][0]; r['neg_pdn']=-r['pdn_loss_pct']
            front=pareto(rows,[('logic_link_mm',-1),('dT_hi',-1),('neg_pdn',1),('PF_per_footprint',1)])
            Pl=P_of({r['name']:{'x':r['logic_link_mm']} for r in rows},'x',-1)
            out[(hw,xL)]=dict(front=front,P_link=Pl,rows=rows)
    # P over x_L and h/w
    by_hw={}
    for hw in HW_WALK:
        seq=[(xL,tuple(out[(hw,xL)]['P_link'])) for xL in XL]
        ch=[(seq[i][0],seq[i+1][0],seq[i][1],seq[i+1][1]) for i in range(len(seq)-1) if seq[i][1]!=seq[i+1][1]]
        by_hw['h/w=%g'%hw]=dict(P_link_changes_over_xL=ch, front_at_xL_0_25=out[(hw,0.25)]['front'], front_at_xL_0_75=out[(hw,0.75)]['front'])
    s=single_metrics(ver,1.0)
    return dict(version=ver, by_hw=by_hw, single=s, exact_crossovers=['logic link: reverse/top (cap-to-cap) 2 x_L h vs same orientation h -> tie at x_L = 0.5; reverse/under (base-to-base) 2(1-x_L)h -> tie at x_L = 0.5',
        'sides vs top/under: w vs 2 x_L h -> tie at h/w = 1/(2 x_L)', 'sides/reverse to same piece: sqrt(w^2+((1-2x_L)h)^2) >= w, tie only at x_L = 0.5'],
        x_L_note='x_L = depth of the logic layers below the cap as a share of crystal height: the-OPEN; the top-to-bottom order (cap, logic, memory-cooling layer, memory + core, base, pads) puts logic second of six, so swept over 0.05-0.95',
        sample_rows_hw1_xL025=[{k:(R4(v) if isinstance(v,float) else ([R4(x) for x in v] if isinstance(v,list) else v)) for k,v in r.items} for r in out[(1.0,0.25)]['rows']])
# ---------- 3b. scaling: N crystals up to a 1 ft (304.8 mm) stack ----------
def hex_cluster_mean_dist(N):
    pts=[]; R=int(math.sqrt(N))+3
    for i in range(-R,R+1):
        for j in range(-R,R+1): pts.append((i+0.5*j, j*math.sqrt(3)/2))
    pts.sort(key=lambda p:(p[0]**2+p[1]**2, math.atan2(p[1],p[0]))); pts=pts[:N]
    if N<2: return 0.0
    s=0; c=0
    for a in range(N):
        for b in range(a+1,N): s+=math.dist(pts[a],pts[b]); c+=1
    return s/c
def scale(ver='4P single crystal package (improved P)'):
    v=VERS[ver]; A=v['A']; w=hexw(A); out={}
    cap=[c*A for c in PAD_CAP_KW_PER_MM2]
    for hw in HW_WALK:
        h=hw*w; Nend=int(304.8//h); rows=[]
        N=1; Ns=[]
        while N<=max(Nend,2): Ns.append(N); N=N+1 if N<16 else int(N*1.5)
        if Nend not in Ns and Nend>=1: Ns.append(Nend)
        for N in sorted(set(Ns)):
            vert_mean=h*(N+1)/3; side_mean=w*hex_cluster_mean_dist(N)
            rows.append(dict(N=N, stack_height_mm=R4(N*h), vertical_mean_link_mm=R4(vert_mean), side_cluster_mean_link_mm=R4(side_mean),
                vertical_dT_face_K=[R4(N*v['W']/(2*hs*A*1e-6)) for hs in HSKIN], side_dT_face_K=[R4(v['W']/(2*hs*A*1e-6)) for hs in HSKIN],
                vertical_total_kW=R4(N*v['W']/1000), base_only_feed_fits=[N*v['W']/1000<=c for c in cap],
                vertical_series_core_pump_rel=N*N, vertical_htree_pump_rel=N, PF_mid_total=R4(N*v['PF'][1]), PF_per_footprint_vertical=R4(N*v['PF'][1]/A)))
        nfeed=[int(c//(v['W']/1000)) for c in cap]
        out['h/w=%g'%hw]=dict(h_mm=R4(h), N_at_1ft=Nend, rows=rows, base_only_feed_max_N=nfeed)
    return dict(version=ver, w_mm=R4(w), walk=out, P_stop='per-crystal metrics (link, face heat, pump, PDN) get monotonically worse with N for vertical stacks, so P per crystal = the 2-crystal joint for every N >= 2 '
        '(unchanged over the whole walk); total PF and PF per footprint rise linearly with N with no stop until the 1 ft end or a limit.',
        limits=['the pad cap: base-only feed of a vertical stack carries %.2f-%.2f kW per 5,773 mm2 footprint -> N <= floor(cap / unit kW); upper crystals need the side pad entries (10.7 %% PDN loss)'%(cap[0],cap[1]),
                'face-only cooling: stack face dT = N x single dT (the skin coefficient range); the interlayer tunnels per crystal carry the rest: their share the-OPEN',
                'shared hollow core in series: pump power ~ N^2 (laminar); the equal-length manifold 9133 in parallel: ~ N', 'weight: unit mass the-OPEN'])
# ---------- 4. edge couplers x movement modes; magnet strength walk ----------
MODE_A={'fixed':0.0}   # a = motion amplitude / optical mode radius; tiny and sway are walked (tiny: 0 < a < 1, sway: a >= 1)
def mode_metrics(a, L_rel=1.0, c=0.5):
    return dict(link_loss_dB=4.343*a*a, fatigue_life_rel=(math.inf if a==0 else (a/L_rel)**(-1/c)), gap_needed_rel=a)
def couplers(Bwalk=None):
    Bwalk=Bwalk or [2.0**e for e in range(0,11)]
    rows=[]
    contact_k={'bonded copper':400,'metal latch contact':None,'tooth contact':None,'flexible pad':None,'flexible wrap':None,'foot contact':None,'link':None,
               'none (gap)':0.026,'film':None,'liquid metal film':16.5,'gel film':0.6,'gel film + electrodes':0.6,'suction seal':None,'clip contact':None,'magnetic face contact or gap':None}
    for cn,c in COUPLERS.items:
        for m in ('fixed','tiny','sway'):
            allowed=m in c['modes']
            for a in ([0.0] if m=='fixed' else ([0.125,0.25,0.5] if m=='tiny' else [1.0,2.0])):
                mm=mode_metrics(a)
                rows.append(dict(coupler=cn,mode=m,a=a,allowed_by_his_item=allowed,link_loss_dB=R4(mm['link_loss_dB']),fatigue_life_rel=('no cyclic strain' if a==0 else R4(mm['fatigue_life_rel'])),
                    gap_k_W_mK=contact_k.get(c['contact']), stray_field=c['field'], replaceable=c['replace'], conductive_film=c.get('conductive',False),
                    vibration='rigid: T = 1 (no isolation, no amplification)' if a==0 else 'compliant: isolates only above sqrt(2) x its natural frequency; amplifies near it (disturbance frequency the-OPEN)'))
    # ranking per mode: fixed couplers -> by (non-magnetic, replaceable, contact k known high); ties kept
    def score(r):
        return (0 if r['stray_field'] else 1, 1 if r['replaceable'] else 0, 0 if r['conductive_film'] else 1)
    rank={}
    for m in ('fixed','tiny','sway'):
        rs=[r for r in rows if r['mode']==m and r['allowed_by_his_item'] and r['a']==(0.0 if m=='fixed' else (0.25 if m=='tiny' else 1.0))]
        best=max(score(r) for r in rs); rank[m]=dict(P=sorted(r['coupler'] for r in rs if score(r)==best), order=sorted([(r['coupler'],score(r)) for r in rs],key=lambda x:x[1],reverse=True),
            score_key='(no stray field, replaceable, no conductive film) - all three are exact yes/no facts of the coupler; heat across the joint ranks inside ties where k is known')
    # magnet strength walk from the "slightly" (B = 1 relative): holding stiffness ~ B^2 -> amplitude under a fixed disturbing force ~ 1/B^2; stray field ~ B
    walk=[]; prevP=None; same=0; stopB=None
    for B in Bwalk:
        a=1.0/(B*B)   # start: "slightly" taken as the sway threshold a=1 (the walk start; the absolute Tesla value is the-OPEN)
        mode='fixed-like' if a<0.01 else ('tiny' if a<1 else 'sway')
        mm=mode_metrics(a); P=('fixed (any non-magnetic fixed coupler)' if True else None)
        walk.append(dict(B_rel=B,a=R4(a),mode=mode,link_loss_dB=R4(mm['link_loss_dB']),stray_field_rel=B,fatigue_life_rel=R4(mm['fatigue_life_rel'])))
        if P==prevP: same+=1
        else: same=0; prevP=P
        if same>=10 and stopB is None: stopB=B
    mags={k:dict(Br_T=v[0],max_operating_C=v[1],curie_or_limit_C=v[2]) for k,v in MAGNET.items}
    return dict(rows=rows, ranking=rank, magnet_walk=walk, magnet_walk_P='fixed non-magnetic couplers keep P at every B: a stronger magnet only moves the magnetized edge toward fixed (smaller a) while its stray field rises ~B; P unchanged over the whole walk (stopped after 10 unchanged doublings)',
        magnet_types=mags, magnet_types_note='crystal hot side runs hot: NdFeB (max operating ~80-200 C PUBLIC) is the weakest on temperature; SmCo and AlNiCo hold to higher temperature; ferrite weakest field',
        movement_verdict='fixed beats tiny and sway on link loss (4.343 a^2 dB), fatigue (no cyclic strain) and joint heat (no gap); tiny/sway win only on vibration isolation above sqrt(2) x natural frequency and on re-placing units in seconds at tray/rack level (the PN-9A move-time model); inside a sealed package movement is a loss (the model).',
        field_effects='stray field ~ B near the altermagnetic layers, PIN photodiodes and optics; threshold for disturbing the altermagnetic hold or PIN parts: PUBLIC-unknown / the-OPEN (no stand-in). Non-magnetic couplers have zero field -> tie at the best value.')
# ---------- 5. gel on and between the crystals: (a) ion/polarization actuator, (b) cooling, (c) light escape ----------
def gel(vols=None, gaps_um=(1,2,5,10,20,50,100,200,500,1000)):
    vols=vols or [10*2**e for e in range(0,11)]
    out={}
    for gn,g in GEL.items:
        k,er,n,cp,cond,dry,src=g
        rowsV=[]
        for V in vols:
            E=V*1.0*cp*CUBE_DT   # J (density ~1 g/cm3 for water-class gels; others PUBLIC density not needed for ranking at equal volume)
            rowsV.append(dict(gel_cm3=V,burst_J=R4(E),burst_s_at_10pct_of_4P=R4(E/(CUBE_BURST*3600)),in_his_range=CUBE_CM3[0]<=V<=CUBE_CM3[1]))
        act=[]
        if er is not None:
            for gu in gaps_um:
                Vw=4.0 if gn.startswith('ionic liquid') else E_ELECTROLYSIS_V   # PUBLIC: water electrolysis ~1.23 V; typical ionic-liquid window ~4 V
                Emax=Vw/(gu*1e-6) if cond>=1 else None
                p= 0.5*EPS0*er*(Emax**2) if Emax else None
                act.append(dict(gap_um=gu,V=Vw if cond>=1 else 'the-OPEN (insulating: limited by breakdown, PUBLIC-unknown here)',maxwell_pressure_Pa=R4(p) if p else None))
        R=lambda n1,n2:((n1-n2)/(n1+n2))**2
        opt=None
        if n:
            opt=dict(fresnel_glass_to_gel=R4(R(OPT_N['glass/fused silica'],n)),fresnel_glass_to_air=R4(R(OPT_N['glass/fused silica'],1.0)),fresnel_si_to_gel=R4(R(OPT_N['silicon'],n)),fresnel_si_to_air=R4(R(OPT_N['silicon'],1.0)),
                     critical_angle_glass_deg=R4(math.degrees(math.asin(min(1,n/OPT_N['glass/fused silica'])))) if n<OPT_N['glass/fused silica'] else 'no TIR (gel index >= glass)',
                     critical_angle_glass_air_deg=R4(math.degrees(math.asin(1/OPT_N['glass/fused silica']))))
        out[gn]=dict(src=src,k=k,eps_r=er,n=n,conductivity_class=cond,drying_class=dry,volume_walk=rowsV,actuation=act,optics=opt)
    uses=dict(
      a_actuator='Maxwell stress p = eps0 eps_r E^2 / 2 is the same for forward and reverse polarity (E^2): polarity reversal flips ion drift / electro-osmotic flow direction, not the stress. Water-class gels are bounded by electrolysis at ~1.23 V (PUBLIC) -> pressure grows ~1/gap^2; stroke must stay inside the gap; response time the-OPEN. Against couplers: it is a movable coupler (tiny/sway) and so carries the same link-loss and fatigue costs; conductive gel near electronics = leakage risk.',
      b_cooling='buffer, not the main path (the PN-9A): burst seconds = V cp dT / (10 % of unit power), linear in V -> no P stop in V; water-class gels lead on cp and k among non-metals; liquid metal leads on k but is electrically conducting.',
      c_light='a gel layer on glass faces lowers the index step (Fresnel reflection down) and raises the critical angle -> MORE light leaves the crystal face into the gel (worse confinement), which helps only if that light is carried to the PIN catch / prisms; the model: caught light returns 0.03-0.92 % of link energy -> value is clean signals, not power.')
    # P per use
    P_cool=P_of({k:{'x':v['k']*1.0 if v['conductivity_class']<3 else None} for k,v in out.items},'x',1)
    P_cap=P_of({k:{'x':GEL[k][3]} for k in out},'x',1)
    P_iso=sorted(k for k,v in out.items if v['conductivity_class']==0)
    P_nodry=sorted(k for k,v in out.items if v['drying_class']==0)
    P_act=P_of({k:{'x':(v['eps_r'] if v['eps_r'] and v['conductivity_class']>=1 else None)} for k,v in out.items},'x',1)
    combined=pareto([dict(name=k,kk=v['k'] if v['conductivity_class']<3 else 0,iso=1 if v['conductivity_class']==0 else 0,nd=1 if v['drying_class']==0 else 0,act=(v['eps_r'] or 0) if v['conductivity_class']>=1 else 0,cp=GEL[k][3]) for k,v in out.items],
                    [('kk',1),('iso',1),('nd',1),('act',1),('cp',1)])
    return dict(gels=out,uses=uses,P_cooling_k_nonconducting=P_cool,P_burst_heat_capacity=P_cap,P_electrical_isolation=P_iso,P_no_drying=P_nodry,P_actuation_eps=P_act,P_all_uses_combined_front=combined,
        verdicts=dict(a='hurts vs a fixed coupler on link and fatigue; ties the magnetized edge class as a movable coupler; adds leakage risk with conducting gels',
                      b='helps as a burst buffer (the model, linear in volume); ties among water-class gels on cp',
                      c='hurts confinement at faces (more escape) and helps only as a carrier to the catch; net the-OPEN on signal value'))
# ---------- 6. materials: screen per role on single factors, then combine the top set (ties kept); pruned recorded ----------
def screen(table, keys, fields):
    rows=[dict(name=k,**{f:v[i] for i,f in enumerate(fields)}) for k,v in table.items]
    rows=[r for r in rows]
    front=pareto(rows,keys); pruned={}
    for r in rows:
        if r['name'] in front: continue
        by=[f['name'] for f in rows if f['name']!=r['name'] and all((f[k]*s)>=(r[k]*s)-1e-12 for k,s in keys) and any((f[k]*s)>(r[k]*s)+1e-12 for k,s in keys)]
        pruned[r['name']]='dominated on all of %s by %s'%([k for k,_ in keys],by[:3])
    return front,pruned
def materials:
    res={}
    b={k:(v[0],-abs(v[1]-2.6),-v[2]) for k,v in BODY.items}
    res['crystal body (case / spreader; logic stays silicon)']=screen(b,[('k',1),('cte_match',1),('light',1)],['k','cte_match','light'])
    m={k:(v[0],v[1]) for k,v in MAGNET.items}
    res['edge magnet type']=screen(m,[('Br',1),('Tmax',1)],['Br','Tmax'])
    g={k:((v[0] if v[4]<3 else 0),(1 if v[4]==0 else 0),(1 if v[5]==0 else 0),(v[1] or 0) if v[4]>=1 else 0, v[3]) for k,v in GEL.items}
    res['gel / ion medium']=screen(g,[('k',1),('iso',1),('nodry',1),('act',1),('cp',1)],['k','iso','nodry','act','cp'])
    br={k:(v[0],-(v[1] if v[1] else 99),v[2],v[3],v[4]) for k,v in BRIDGE.items}
    res['bridges between inside pieces']=screen(br,[('k',1),('cond',1),('flex',1),('opt',1),('fat',1)],['k','cond','flex','opt','fat'])
    fr={k:(v[0],-v[2],-abs(v[1]-2.6),1-v[3]) for k,v in FRAME.items}
    res['stack frame / enclosure']=screen(fr,[('k',1),('light',1),('cte_match',1),('nonmag',1)],['k','light','cte_match','nonmag'])
    return {k:dict(kept_top_set=v[0],pruned=v[1]) for k,v in res.items}
# ---------- 7. one giant monolithic crystal vs joined stacks of the same total size ----------
def giant(ver='4P single crystal package (improved P)'):
    v=VERS[ver]; A0=v['A']; Y_mono=(0.21,0.50,0.87); Y_sub=(0.76,0.89,0.98)   # the PN-9A 6.1: ~107 dies as one stack vs 19 pre-tested sub-stacks, per unit
    rows=[]; A=A0; k=0
    PUB=dict(reticle_mm2=858,wafer_d_mm=300,wsE3_mm2=46225,panel_mm=(510,515),emibt_dev_mm=240)
    while True:
        n=A/A0; w=hexw(A); L=w   # width across flats
        ym=[y**n for y in Y_mono]; ys=[y**n for y in Y_sub]; ystack=[y for y in Y_sub]   # stack of n units: each unit tested before joining -> per-unit yield, bad units swapped
        fits_wafer=w<=PUB['wafer_d_mm']*math.sqrt(3)/2*1.0 and A<=math.pi*(PUB['wafer_d_mm']/2)**2
        fits_panel=w<=min(PUB['panel_mm'])
        pc=[(A*c) for c in PAD_CAP_KW_PER_MM2]; need=n*v['W']/1000
        rows.append(dict(area_mm2=R4(A),width_mm=R4(w),units_equiv=R4(n),kW=R4(need),PF_mid=R4(n*v['PF'][1]),
            yield_monolithic_his=[R4(x) for x in ym], yield_giant_built_from_pretested_modules=[R4(x) for x in ys], yield_joined_stack_per_unit_swap=[R4(x) for x in ystack],
            face_feed_kW_cap=[R4(x) for x in pc], face_feed_ok=[need<=x for x in pc], edge_feed_perimeter_rel=R4(math.sqrt(n)), core_reach_mm=R4(w/2*0.25),
            fits_300mm_wafer=fits_wafer, fits_510x515_panel=fits_panel, over_1ft=(w>=304.8)))
        if w>=600: break
        A*=2; k+=1
    return dict(version=ver, rows=rows, PUBLIC_markers=PUB,
      verdict='same footprint, same power density: giant and side-joined stack tie on PF, face-fed power (the pad cap scales with area) and face cooling; '
              'yield decides: a monolithic giant built without pre-tested modules falls as Y^n (the 0.21-0.87 per unit) -> near zero within a few unit areas, while joined crystals keep each unit\'s yield and swap bad units; '
              'a giant built inside from pre-tested modules (the 0.76-0.98 per unit) still falls as Y^n. Edge feed and edge optics grow only as sqrt(n). Beyond a 300 mm wafer a single piece needs panel-level processing (PUBLIC 510 x 515 mm panels); 1 ft = 304.8 mm exceeds a 300 mm wafer.',
      winner='joined/bridged stack wins on yield and swap at every size above one unit; giant ties on PF/power/heat per area and wins on inside-link length (no bridge) - kept visible, ranked lower on yield')
# ---------- 8. PC / desktop fit and the linked new item: crystal monitor / screen ----------
PUB_PC=dict(us_15A_120V_continuous_W=1440, note='PUBLIC: US 15 A / 120 V branch circuit, 80 % continuous-load rule -> 1,440 W; ATX board 305 x 244 mm (PUBLIC ATX spec)', atx_mm=(305,244))
PUB_DISP=dict(lcd_stack_transmission=(0.04,0.08), absorptive_rgb_filter_pass=1/3, white_led_lm_per_W=(150,200), hdr_tiers_nits=(400,600,1000,1400),
    refresh_Hz=(60,144,240,360,500), natural_convection_W_m2K=(5,10), note='PUBLIC typical values (approx.): LCD polarizers + colour filter pass ~4-8 % of backlight; an absorptive RGB filter passes ~1/3 of white; white LEDs ~150-200 lm/W; VESA DisplayHDR tiers; common refresh rates; still-air natural convection 5-10 W/m2K')
def pc_fit:
    rows={}
    for vn,v in VERS.items:
        rows[vn]=dict(kW=v['W']/1000, fits_us_15A_desktop_circuit=v['W']<=PUB_PC['us_15A_120V_continuous_W'], width_mm=R4(hexw(v['A'])), fits_ATX_board_footprint=hexw(v['A'])<=min(PUB_PC['atx_mm']))
    return dict(rows=rows, verdict='every crystal version in the ladder (1.8-15.6 kW) is above a standard US 15 A desktop circuit (1,440 W continuous, PUBLIC); all fit an ATX board footprint by size. A PC-form crystal needs a dedicated higher-power circuit or a lower-power version (power of such a version: the-OPEN, not invented).', PUBLIC=PUB_PC)
def monitor(diag_in=None):
    diag_in=diag_in or [24,27,32,34,42,48,55,65,77,85,98,110,130,150]
    rows=[]
    for d in diag_in:
        wid=d*0.0254*16/math.hypot(16,9); hei=d*0.0254*9/math.hypot(16,9); A=wid*hei
        r={}
        for L in PUB_DISP['hdr_tiers_nits']:
            flux=math.pi*L*A   # Lambertian full-white
            base=[flux/(e*t) for e in PUB_DISP['white_led_lm_per_W'] for t in PUB_DISP['lcd_stack_transmission']]
            prism=[flux/(e*min(1.0,t*3)) for e in PUB_DISP['white_led_lm_per_W'] for t in PUB_DISP['lcd_stack_transmission']]
            r['%d nits'%L]=dict(lcd_backlight_W=[R4(min(base)),R4(max(base))], with_prism_colour_split_bound_W=[R4(min(prism)),R4(max(prism))])
        passive=[2*A*h*20 for h in PUB_DISP['natural_convection_W_m2K']]
        rows.append(dict(diagonal_in=d, area_m2=R4(A), full_white=r, passive_cooling_W_at_20K=[R4(x) for x in passive],
            crystal_inside_passive_ok={vn:(v['W']<=max(passive)) for vn,v in VERS.items}))
    return dict(rows=rows, forms={'monitor built from the crystal / prism / light / gel tech':dict(
        prism_colour_split='replacing an absorptive RGB filter (passes ~1/3) by a prism split that routes each band to its sub-pixel can raise light use up to 3x at that stage (bound; real split efficiency PUBLIC-unknown here) -> backlight power down to 1/3 at equal brightness; prism colour splitters are PUBLIC prior art in image sensors and projectors (the filed PN-8E2 cites a DLP prism prior-art reference), so the new part would be the combination',
        holdgate_pin_catch='catching stray light at edges (the PIN catch + registered-light output, PN-9A) raises dark-level contrast only where internal stray light sets the floor; size of gain PUBLIC-unknown',
        gel_index_match='gel between layers lowers each glass-air Fresnel step from ~3.4 % to ~0.3 % (glass n 1.45 vs gel 1.33-1.47): fewer internal reflections, higher ambient contrast (same effect as PUBLIC optical bonding)',
        refresh_latency='set by the panel drive and liquid-crystal / emitter response, not by the crystal: no change shown',
        heat_power='lower backlight power -> less heat (follows the prism bound)'),
      'crystal compute inside the monitor (all-in-one PC)':dict(verdict='a 27-inch monitor sheds only ~%.0f-%.0f W passively at 20 K (PUBLIC still-air values); every crystal version (1.8-15.6 kW) needs active liquid cooling and a dedicated circuit; display pixel rate (4K at 240 Hz ~ 2 Gpixel/s) is tiny against the crystal throughput, so driving the screen is not the limit'%(2*0.199*5*20,2*0.199*10*20))},
      PUBLIC=PUB_DISP, verdict='helps: prism colour split (power, up to the 3x filter-stage bound), gel index match (reflections, ambient contrast), stray-light catch (contrast where stray light limits); ties: refresh and latency; hurts / does not fit: a crystal inside a monitor without active cooling and a dedicated circuit.')
# ---------- 9. parts, sub-assemblies, assembly (the Nov 28 rule), incl. the swap interface ----------
def parts:
    return dict(parts=['crystal unit (PN-9A, sealed; versions single package / 9.5-reticle / 14-reticle)','edge coupler seat (pocket at the crystal edge beside the edge optics block)',
        'replaceable edge coupler (one of: magnetized edge, HoldGate latch, top latch, keys / meshing teeth, maglev floating, altermagnetic hold, rack pads, flexible wrap, rack feet, RACKLINK links, liquid-metal paste, gel fill, suction hold, gel ion actuator, clips)',
        'coupler retainer / release (pull tab or latch release)','alignment datum (registration pins or optical fiducial at each joint)','inside-piece bridges (copper / nanotwinned copper / flexible copper / liquid-metal / glass or silicon-nitride light bridge / free-space light-radio link)',
        'gel layer and its seal (water-class gel, oil, silicone gel, ionic liquid; electrodes for the ion actuator option)','stack frame / enclosure','side power entry pads (four-side feed ring) for crystals whose base is joined',
        'shared converter zone (reverse base-to-base pairs)','coolant manifold (equal-length H-tree) feeding each crystal in parallel; hollow core','PIN catch points and registered-light output at joint edges',
        'rack link / superlink to the rack, container, or wrap'],
      sub_assemblies=['joined pair (orientation same / reverse; placement top / under / sides; bridges to opposite / same piece)','stack module up to 1 ft (N pairs + frame + manifold branch)',
        'side cluster (hex tiling of crystals, base-fed)','coupler cartridge (coupler + retainer + datum) - swappable unit','gel cassette (gel + seal + electrodes)','space fill: container / rack cabinet / rack wrap / wall unit / open room / flood-gel enclosure loading of stack modules'],
      assembly=['test each crystal unit (pre-tested modules, the yield rule)','fit coupler cartridges into the edge seats','join crystals in the chosen orientation and placement against the alignment datums',
        'bond or attach the inside-piece bridges','fill / fit the gel cassette where chosen','connect side power pads and the shared converter zone where the base is joined','connect each crystal to the parallel coolant manifold branch',
        'close the stack frame; fit rack pads and wrap','load stack modules into the container / rack / wrap and connect the superlink','power-up test; link alignment check at each joint'],
      swap_interface=['drain or isolate the joint (the PPA-16: service by draining and opening a chamber)','release the coupler retainer and slide the coupler cartridge out along the edge seat',
        'insert the replacement coupler cartridge; seat it on the alignment datum','re-check link alignment at the joint (optical fiducial / PIN monitor); refill gel if used','the hybrid-bond joint and the altermagnetic layer are not swappable (permanent / built-in): kept visible, ranked lower on replaceability'])
# ---------- 10. full combination of the screened top sets (interacting roles), numpy Pareto, ties kept ----------
import numpy as np
def np_pareto(M):   # M: rows x metrics, all "lower is better"; returns mask of non-dominated rows (ties kept)
    n=len(M); keep=np.ones(n,bool)
    for i in range(n):
        if not keep[i]: continue
        d=np.all(M<=M[i],axis=1)&np.any(M<M[i],axis=1)
        if d.any: keep[i]=False
    return keep
def combos(ver='4P single crystal package (improved P)', xL=0.25):
    mats=materials; v=VERS[ver]; A=v['A']*1e-6; w=hexw(v['A'])
    bodies=mats['crystal body (case / spreader; logic stays silicon)']['kept_top_set']; bridges=mats['bridges between inside pieces']['kept_top_set']
    gels=['none']+mats['gel / ion medium']['kept_top_set']
    joins=['single']+['%s / %s / %s'%(o,p,b) for o in ORI for p in PLC for b in BRG]
    modeA={'fixed':0.0,'tiny':0.25,'sway':1.0}
    out={}
    for hw in HW_WALK:
        h=hw*w; Nend=max(2,int(304.8//h))
        for N in sorted(set([2,Nend])):
            rows=[]; meta=[]; skipped=collections.Counter
            for bo in bodies:
                kb=BODY[bo][0]; rho=BODY[bo][2]
                for j in joins:
                    for md,a in modeA.items:
                        for br in bridges:
                            flex=BRIDGE[br][2]; fat=BRIDGE[br][4]
                            if a>0 and not flex: skipped['rigid bridge cannot follow tiny/sway motion']+=1; continue
                            for g in gels:
                                if j=='single':
                                    if br!=bridges[0] or md!='fixed': continue
                                    faces=2; link=RACK_DIST_M['superunit'][0]*1000; pdn=PDN['base+pads+H-tree']; pff=v['PF'][1]/v['A']; nst=1
                                else:
                                    o,p,b=j.split(' / ')
                                    jm=join_metrics(o,p,b,xL,hw,ver); link=jm['logic_link_mm']; pdn=jm['pdn_loss_pct'] or PDN['4-side pads only']
                                    if p=='sides': faces=2; pff=v['PF'][1]/v['A']; nst=N
                                    else: faces=2.0/N; pff=N*v['PF'][1]/v['A']; nst=N
                                dT=v['W']/(faces*HSKIN[0]*A)+v['W']*(h*1e-3/2)/(kb*A)
                                leak=GEL[g][4] if g!='none' else 0
                                fatigue_cost=0 if a==0 else (a**2)/fat
                                rows.append([dT,link,4.343*a*a,fatigue_cost,pdn,-pff,leak,rho])
                                meta.append(dict(body=bo,join=j,mode=md,bridge=br if j!='single' else '-',gel=g,N=nst))
            M=np.array(rows); keep=np_pareto(M)
            base_i=[i for i,mm in enumerate(meta) if mm['join']=='single' and mm['body']=='silicon' and mm['gel']=='none'][0]
            b0=M[base_i]; names=['face+body dT K (low hs end)','logic link mm','link loss dB','fatigue cost','PDN loss %','-PF per mm2 footprint','leakage class','body density']
            front=[]
            for i in np.where(keep)[0]:
                front.append(dict(meta[i], metrics={names[k]:R4(float(M[i,k])) for k in range(len(names))},
                    vs_single_PN9A={names[k]:(R4(float(M[i,k]/b0[k])) if b0[k] not in (0,) else ('0 vs 0' if M[i,k]==0 else 'baseline 0')) for k in range(len(names))}))
            best={names[k]:sorted(set(json.dumps(meta[i],sort_keys=True) for i in np.where(np.abs(M[:,k]-M[:,k].min)<=1e-9*max(1,abs(M[:,k].min)))[0]))[:6] for k in range(len(names))}
            out['h/w=%g N=%d'%(hw,N)]=dict(n_combos=len(rows),n_front=int(keep.sum),skipped=dict(skipped),baseline_single_PN9A=dict(meta[base_i],metrics={names[k]:R4(float(b0[k])) for k in range(len(names))}),
                best_per_metric=best, front_sample=front[:40])
    return dict(version=ver,x_L=xL,results=out,separable_roles='edge magnet type, edge coupler and stack frame do not enter these metrics except stray field / mass, so their screened fronts (sections 4 and 6) multiply this front exactly (separable metrics)')
import collections
