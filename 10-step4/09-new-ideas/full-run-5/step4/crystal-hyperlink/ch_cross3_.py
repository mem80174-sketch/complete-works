""": everything vs everything for the Crystal hyperlink options (the adds: joins, magnet edges / replaceable coupler with fixed-tiny-sway,
gel on and between crystals, all materials, giant crystal, crystal monitor, metamaterial faces/lattices, per-part role crystals,
centred-sun layout, catch along the wave and at the centre source). Exhaustive product of the screened option sets (every combo is scored,
none sampled); interactions computed from the models already run in this folder. Inputs: the values, the walks, SWEEPs and PUBLIC markers only.
the-OPEN values are carried as worst/best bands; the Pareto front and the win/tie/lose count use the worst case and the best case is reported beside it.
Writes CRYSTAL-HYPERLINK-CROSS3-.json (new file; supersedes CROSS2: adds the orb source family (full 4 pi / hemisphere as sketched / none) x laser-or-light, limits each coupler to the modes the words give it, fixes the pair-interaction test). No packet."""
import json,itertools,math,os,sys,collections,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,H)
import ch_inputs_t4460u as I
J=json.load(open(H+'CRYSTAL-HYPERLINK-.json')); D=json.load(open(H+'CRYSTAL-HYPERLINK-DISAGG-.json'))
S=json.load(open(H+'CRYSTAL-HYPERLINK-SUN-.json')); A=json.load(open(H+'CRYSTAL-HYPERLINK-ADD-.json'))
INF=1e9
# ---------------- option sets (screened top sets from the earlier sections; pruned sets carried with their reasons)
g95=J['giant_vs_stack']['9.5-reticle crystal']['rows']; r2=[r for r in g95 if r['units_equiv']==2.0][0]
y_mid_unit=r2['yield_joined_stack_per_unit_swap'][1]
ARR={ # silicon per good system relative to the single unit (mid yields, the), PDN loss %, memory path class (1 in-crystal; 0.73 the coarser-path marker), swap class, inter-crystal joint (0/1)
 'single PN-9A crystal':dict(sil=1.0,pdn=1.4,mem=1.0,swap=1,joint=0,role=0,xu=(1.0,1.0)),
 'joined stack of whole crystals (2 units, top/under or side, the shapes)':dict(sil=1.0,pdn=1.4,mem=1.0,swap=1,joint=1,role=0,xu=(0.73,1.0)),
 'giant monolithic crystal (2 units of area)':dict(sil=round(y_mid_unit/r2['yield_monolithic_his'][1],4),pdn=1.4,mem=1.0,swap=0,joint=0,role=0,xu=(1.0,1.0)),
 'giant built from pre-tested modules (2 units)':dict(sil=round(y_mid_unit/r2['yield_giant_built_from_pretested_modules'][1],4),pdn=1.4,mem=1.0,swap=0,joint=0,role=0,xu=(1.0,1.0)),
 'role crystals joined (HBM face-to-face, converter under GPU)':dict(sil=D['yields_equal_shares']['pre-tested sub-stacks (19)'][1] if isinstance(D['yields_equal_shares']['pre-tested sub-stacks (19)'],list) else 0.911,pdn=2.1,mem=1.0,swap=1,joint=1,role=1,xu=(1.0,1.0)),
 'separate role crystals (metamaterial / superlink links)':dict(sil=0.911,pdn=21.3,mem=0.73,swap=2,joint=1,role=1,xu=(0.73,1.0))}
ARR['role crystals joined (HBM face-to-face, converter under GPU)']['sil']=0.911
CPL_T={'HoldGate latch':dict(repl=1,stray=0),'magnetized edge (replaceable)':dict(repl=1,stray=1),'flexible wrap':dict(repl=1,stray=0),'gel fill as coupler':dict(repl=1,stray=0)}
crow={(r['coupler'],r['mode'],r['a']):r for r in J['couplers']['rows']}
MODE={'fixed':(0.0,0.0,INF,0),'tiny':(0.125,crow[('HoldGate latch','tiny',0.125)]['link_loss_dB'],crow[('HoldGate latch','tiny',0.125)]['fatigue_life_rel'],1),
      'sway':(1.0,crow[('HoldGate latch','sway',1.0)]['link_loss_dB'],crow[('HoldGate latch','sway',1.0)]['fatigue_life_rel'],2)}   # a (mode radii), link dB, fatigue rel, isolation class
GELS={'none':None}; GELS.update({k:I.GEL[k] for k in J['materials']['gel / ion medium']['kept_top_set']})
gel_rows=J['gel']['gels']
def burst_s(k):
    if k=='none': return 0.0
    w=[r for r in gel_rows[k]['volume_walk'] if r['gel_cm3']==40] if 'volume_walk' in gel_rows[k] else []
    if w: return w[0]['burst_s_at_10pct_of_4P']
    k_,eps,n,cp,cc,dr,src=I.GEL[k]; return round(40*cp*1.0*20/(0.1*3600),4)   # same burst rule as the gel section (40 cm3, dT 20 K at 10 % of 4P) if the row is missing
BODY={k:I.BODY[k] for k in J['materials']['crystal body (case / spreader; logic stays silicon)']['kept_top_set']}
EG={'silicon':1.12,'diamond CVD (the-named)':5.47,'silicon carbide (the-named)':3.26,'boron arsenide (the-named)':1.82,'glass / fused silica':9.0,'aluminium (the-named)':0.0,'cubic boron nitride (PUBLIC)':6.4}  # PUBLIC band gaps (eV); 0 = metal
BRG={k:I.BRIDGE[k] for k in J['materials']['bridges between inside pieces']['kept_top_set']}
ORBJ=json.load(open(H+'CRYSTAL-HYPERLINK-ORB-.json'))
def _orbrow(kind):
    rr=[r for r in ORBJ['surround'] if r.get('surround','').startswith(kind) and r['rack'].startswith('19') and r['part'].startswith('4P') and r['h_over_w']==1.0 and r['orb_d_mm']==1]
    return rr[0]
_of=_orbrow('full'); _oh=_orbrow('hemi')
ORB={'no orb (each crystal its own edge / hub source)':dict(open=0.0,cap=1.0,src=_of['parts'],pack=1.0,orb=0),
     'orb, full surround 4 pi (19-inch rack, the capsule-room reflectors)':dict(open=_of['open_solid_angle_share'],cap=_of['with_his_reflectors']['capsule room']['1.0'],src=1,pack=_of['part_volume_share_of_cell'],orb=1),
     'orb, hemisphere on the rack face (as sketched)':dict(open=_oh['open_solid_angle_share'],cap=_oh['with_his_reflectors']['capsule room']['1.0'],src=1,pack=_oh['part_volume_share_of_cell'],orb=1)}
EMIT=['laser','light (LED / lamp)']
META=['none','photonic (Bragg) faces','thermal lattice body','phononic lattice body']
LAY=S['layouts_single_crystal']['N=12 r=0.50 R_in']; pk={round(p['part_pitch_over_w'],2):p for p in S['packing']}
LAYOUT={'edge direct':dict(skew=LAY['edge_direct']['skew_ps'],path=LAY['edge_direct']['path_mm_mean'],dens=1.0),
        'edge equal-length':dict(skew=LAY['edge_equal_length']['skew_ps'],path=LAY['edge_equal_length']['path_mm'],dens=1.0),
        'centred sun (hub at centre, parts in rings)':dict(skew=LAY['centered']['skew_ps'],path=LAY['centered']['path_mm'],dens=pk[0.1]['ring_over_hex'])}
cs=S['catch_summary_a0_3_R0_99']
def pick(case,pl,R):
    rows=cs[case][pl]; r=[x for x in rows if abs(x[0]-R)<1e-9] or rows; return r[-1]
tol=S['tolerance']; TOLMIN=min(r['position_tolerance_10pct_nm'] for r in tol); TOLMAX=max(r['position_tolerance_10pct_nm'] for r in tol)
CATCH={ # parts capture, centre capture, position tolerance needed (nm; INF = none needed)
 'direct path (no mirrors)':dict(parts=pick('along-wave only','incoherent (direct / no placement)',0.0)[2],centre=0.0,tol=INF,coh=0),
 'along the wave (antinode at the bounce)':dict(parts=pick('along-wave only','antinode (best bounce spot)',0.99)[2],centre=0.0,tol=TOLMIN,coh=1,inc=pick('along-wave only','incoherent (direct / no placement)',0.99)[2]),
 'centre-source catch only':dict(parts=pick('centre-catch only','incoherent (direct / no placement)',0.0)[2],centre=pick('centre-catch only','incoherent (direct / no placement)',0.0)[3],tol=INF,coh=0),
 'both (along the wave + centre)':dict(parts=pick('both','antinode (best bounce spot)',0.99)[2],centre=pick('both','antinode (best bounce spot)',0.99)[3],tol=TOLMIN,coh=1,inc=pick('both','incoherent (direct / no placement)',0.99)[2],inc_c=pick('both','incoherent (direct / no placement)',0.99)[3])}
MON={'monitor separate from the crystal PC':dict(passive=1,boxes=2),'all-in-one: crystal inside the monitor':dict(passive=0,boxes=1)}
mon_pass=J['crystal_monitor_item']
# ---------------- computed interactions
def fres(n1,n2): return ((n1-n2)/(n1+n2))**2
def stopband(n1,n2): return (4/math.pi)*math.asin(abs(n1-n2)/(n1+n2))   # PUBLIC quarter-wave stack relative stop-band width
from itertools import permutations
def ring_hops:   # light hub takes the centre site: the 5 roles go on the 6-site hex ring; hops along the ring (best assignment, exact)
    best=None
    for p in permutations(range(6),5):
        d=[min(abs(p[i]-p[j]),6-abs(p[i]-p[j])) for i in range(5) for j in range(i+1,5)]
        m=sum(d)/len(d); best=m if best is None else min(best,m)
    return round(best,4)
HOPS_GPU_CENTRE=D['arrangements']['arrangements'][[k for k in D['arrangements']['arrangements'] if k.startswith('GPU centre, 1 each')][0]]['mean_hops_between_roles']
HOPS_RING=ring_hops
METRICS=[('silicon per good system (rel. single)',-1),('PDN loss %',-1),('memory path class',1),('inter-unit path class (0.73 the coarser-path marker = worst for the-OPEN link rate)',1),('swap class',1),('inter-crystal link loss dB',-1),('fatigue life rel.',1),
 ('vibration isolation class',1),('stray field (0 none)',-1),('gel burst seconds (40 cm3, 10 % of 4P)',1),('gel conductivity class at contacts',-1),('body k W/mK (after lattice)',1),
 ('body CTE mismatch to Si',-1),('optical: body transparent at 1310/1550 (0/1)',1),('face confinement (Fresnel R or stop-band class)',1),('gap crossing transmission',1),('bridge k W/mK',1),
 ('bridge fatigue class',1),('bridge conductance rel. Cu (0 optical)',1),('bridge optical (0/1)',1),('bridge flexible (0/1)',1),('contactless link (0/1)',1),('skew ps',-1),('path mm',-1),('site density rel. hex',1),('role mean hops',-1),('capture at parts',1),('capture at centre',1),('position window nm',1),('monitor passive-cooling ok',1),('boxes',-1),('open solid-angle share (containment)',-1),('rack-level delivery capture',1),('orb shell exit transmission',1),('sources per cell',-1),('part volume share of the cell',1),('coherent (laser) 0/1',1)]
HISMODES={'HoldGate latch':('fixed','tiny'),'magnetized edge (replaceable)':('fixed','tiny','sway'),'flexible wrap':('tiny','sway'),'gel fill as coupler':('tiny','sway')}   # from the coupler words (COUPLERS table)
def score(arr,ct,mode,gel,body,brg,meta,lay,cat,mon,orb,emit,case='worst'):
    a=ARR[arr]; c=CPL_T[ct]; ma,dB,fat,iso=MODE[mode]; notes=[]; inv=None
    if a['joint'] and mode not in HISMODES[ct]: inv='mode not in the words for this coupler'
    if not a['joint'] and (mode!='fixed' or ct!='HoldGate latch'): inv='no inter-crystal joint in this arrangement: coupler and movement mode do not apply (same as the fixed latch at rack level)'
    if ct=='gel fill as coupler' and gel=='none': inv='gel-fill coupler needs a gel'
    if not a['joint']: dB,fat,iso=0.0,INF,0
    gk=GELS[gel]; bk,bcte,brho,_=BODY[body]; Eg=EG[body]
    kb=bk; 
    if meta=='thermal lattice body': kb=bk*max(r['k_eff_over_solid'] for r in A['metamaterial']['thermal_lattice_body']['rows'] if r['solid_fraction']<1)
    transp=1 if (Eg==0 and False) or (Eg>0 and 1240/Eg<1310) else 0
    nb=I.OPT_N['silicon'] if body.startswith('silicon (') else I.OPT_N['glass/fused silica'] if body.startswith('glass') else None
    ng=gk[2] if gk else 1.0
    # face confinement: Bragg faces -> stop-band class with the medium outside (gel fill lowers the contrast); plain -> Fresnel R
    n_in=I.OPT_N['silicon']
    if meta=='photonic (Bragg) faces': conf=1+stopband(n_in,ng)
    else: conf=fres(n_in,ng)
    # gap crossing (free-space link through the gel or air): 2 faces of glass-class optics
    T=(1-fres(1.45,ng))**2 if I.BRIDGE[brg][3]==1 and brg.startswith('free') else 1.0
    if brg.startswith('free') and not transp and body.startswith('aluminium'): inv='free-space link through an opaque metal body'
    leak=(gk[4] if gk else 0) if (I.BRIDGE[brg][1] is not None) else 0
    # movement x antinode: window is tens of nm; tiny movement amplitude in nm is the-OPEN (band: worst = incoherent), sway (>= 1 mode radius) loses the antinode
    C=dict(CATCH[cat]); 
    if C['coh'] and a['joint'] and mode!='fixed':
        if mode=='sway' or case=='worst': C['parts']=C['inc']; C['centre']=C.get('inc_c',C['centre']); notes.append('antinode gain lost to movement (%s)'%mode)
    O=ORB[orb]
    if lay!='centred sun (hub at centre, parts in rings)' and not O['orb'] and cat.startswith(('centre','both')): inv='a centre-source catch needs the centred-sun hub or the orb'
    if emit.startswith('light') and C['coh']: C['parts']=C['inc']; C['centre']=C.get('inc_c',C['centre'])   # incoherent light: no antinode gain
    if not O['orb'] and emit.startswith('light') and BASE_EMIT_ONLY: pass
    ng_orb=gk[2] if gk else 1.0
    orbT=(1-fres(1.45,ng_orb)) if O['orb'] else 1.0   # orb shell glass exit into gel or air
    L=LAYOUT[lay]; hops=(HOPS_RING if (lay.startswith('centred') or O['orb']) else HOPS_GPU_CENTRE) if a['role'] else 0.0
    M=MON[mon]; stray=(c['stray'] if case=='worst' else 0) if a['joint'] else 0
    xu=a['xu'][0 if case=='worst' else 1]
    iso2=iso+((1 if case=='best' else 0) if meta=='phononic lattice body' else 0)
    if meta=='phononic lattice body': kb=bk*max(r['k_eff_over_solid'] for r in A['metamaterial']['thermal_lattice_body']['rows'] if r['solid_fraction']<1)
    bt=I.BRIDGE[brg]
    v=[a['sil'],a['pdn'],a['mem'],xu,a['swap']+(1 if (a['joint'] and c['repl'] and a['swap']==1 and a['role']) else 0),dB,fat,iso2,stray,burst_s(gel),leak,kb,abs(bcte-2.6),transp,conf,T,
       bt[0],bt[4],(0.0 if bt[1] is None else round(1/bt[1],4)),bt[3],bt[2],(1 if brg.startswith('free') else 0),L['skew'],L['path'],L['dens'],hops,C['parts'],C['centre'],C['tol'],M['passive'],M['boxes'],O['open'],O['cap'],orbT,O['src'],O['pack'],(1 if emit=='laser' else 0)]
    return v,inv,notes
BASE_EMIT_ONLY=False
FAM=[('arrangement',list(ARR)),('coupler',list(CPL_T)),('mode',list(MODE)),('gel',list(GELS)),('body',list(BODY)),('bridge',list(BRG)),('metamaterial',META),('layout',list(LAYOUT)),('catch',list(CATCH)),('monitor',list(MON)),('orb source',list(ORB)),('emitter',EMIT)]
BASE=('single PN-9A crystal','HoldGate latch','fixed','lightly gelled water','silicon','flexible copper ribbon (PUBLIC)','none','edge direct','direct path (no mirrors)','monitor separate from the crystal PC','no orb (each crystal its own edge / hub source)','laser')
def pareto(U):
    Z=np.where(np.isfinite(U),U,np.sign(U)*1e12); o=np.argsort(-Z.sum(1),kind='stable'); F=np.empty((0,U.shape[1])); keep=np.zeros(len(U),bool)
    for i in o:
        z=Z[i]
        if len(F) and ((F>=z).all(1)&(F>z).any(1)).any: continue
        keep[i]=True; F=np.vstack([F,z])
    return keep
def run(case):
    combos=[]; V=[]; invalid=collections.Counter; inv_ex={}
    for c in itertools.product(*[o for _,o in FAM]):
        v,inv,_=score(*c,case=case)
        if inv: invalid[inv]+=1; inv_ex.setdefault(inv,c); continue
        combos.append(c); V.append(v)
    V=np.array(V,float); sgn=np.array([s for _,s in METRICS],float); X=V*sgn
    b=np.array(score(*BASE,case=case)[0],float)*sgn
    better=(X>b+1e-12).any(1); worse=(X<b-1e-12).any(1)
    cls=np.where(better&~worse,'win',np.where(worse&~better,'lose',np.where(~better&~worse,'tie','trade')))
    # Pareto front over unique vectors
    U,inv_idx=np.unique(X,axis=0,return_inverse=True); inv_idx=inv_idx.ravel; keep=pareto(U)
    front=keep[inv_idx]
    return combos,V,X,cls,front,invalid,inv_ex,U,keep
out={'what':'every combo of the screened option sets, scored on %d computed metrics; baseline = %s'%(len(METRICS),' | '.join(BASE)),'metrics':METRICS,'families':{f:o for f,o in FAM},
 'interactions_computed':{'movement x antinode catch':'position window %.1f-%.1f nm (PUBLIC bands, the media) vs movement; sway >= 1 mode radius loses the antinode; tiny = the-OPEN amplitude (worst = incoherent)'%(TOLMIN,TOLMAX),
   'gel x Bragg faces':{g:round(stopband(3.48,(I.GEL[g][2] if g!='none' else 1.0)),4) for g in GELS},'gel x plain faces (Fresnel R, Si to medium)':{g:round(fres(3.48,(I.GEL[g][2] if g!='none' else 1.0)),4) for g in GELS},
   'gel x free-space gap (2 glass faces, transmission)':{g:round((1-fres(1.45,(I.GEL[g][2] if g!='none' else 1.0)))**2,5) for g in GELS},
   'role crystals x centred hub':{'GPU at centre (no hub)':HOPS_GPU_CENTRE,'hub at centre, roles on the ring (best assignment, exact)':HOPS_RING},
   'thermal lattice':'k_eff <= phi/3 of the solid (computed earlier): conduction always loses','conducting gel x metal bridges':'gel conductivity class counted at exposed metal bridges (leakage risk); optical bridges 0',
   'magnet x PIN / altermagnetic':'stray field flagged; disturbing threshold the-OPEN / PUBLIC-unknown (no stand-in)','monitor all-in-one':'crystal power (>= 3600 W) vs passive monitor cooling (%s)'%str(mon_pass.get('verdict',''))[:160]}}
for case in ('worst','best'):
    combos,V,X,cls,front,invalid,inv_ex,U,keep=run(case)
    cnt=collections.Counter(cls.tolist)
    fam_on_front={f:collections.Counter(c[i] for c,fr in zip(combos,front) if fr) for i,(f,_) in enumerate(FAM)}
    pruned_opts={f:[o for o in opts if fam_on_front[f][o]==0] for f,opts in FAM}
    # per option: win/tie/lose/trade of every combo holding it vs the baseline
    CA=np.array(combos,dtype=object)
    per={f:{o:dict(collections.Counter(cls[CA[:,i]==o].tolist)) for o in opts} for i,(f,opts) in enumerate(FAM)}
    wins=[combos[k] for k in np.where(cls=='win')[0]]
    # dominant wins: wins not dominated by another win
    W=X[cls=='win']; Wc=[combos[k] for k in np.where(cls=='win')[0]]
    Wu,wi=np.unique(W,axis=0,return_inverse=True); wi=wi.ravel; wk=pareto(Wu)
    best_w=[Wc[k] for k in range(len(Wc)) if wk[wi[k]]]
    groups=collections.defaultdict(list)
    for k in range(len(Wc)):
        if wk[wi[k]]: groups[tuple(Wu[wi[k]])].append(Wc[k])
    out[case]={'combos_scored':len(combos),'invalid_pruned':dict(invalid),'invalid_examples':{k:list(v) for k,v in inv_ex.items},'vs_baseline':dict(cnt),'unique_vectors':int(len(U)),'pareto_unique':int(keep.sum),'pareto_combos':int(front.sum),
      'options_on_front':{f:dict(v) for f,v in fam_on_front.items},'options_never_on_front (pruned, dominated in every combo)':pruned_opts,'per_option_vs_baseline':per,
      'undominated_wins':{'n_vectors':len(groups),'tie_groups':[{'metrics':dict(zip([m for m,_ in METRICS],[round(float(x*s),4) for x,(m,s) in zip(g,METRICS)])),'n_tied_combos':len(cs_),'examples':[list(c) for c in cs_[:6]]} for g,cs_ in list(groups.items)[:40]]}}
    print(case,len(combos),dict(cnt),'front',int(front.sum),'undominated wins',len(groups),flush=True)
# candidates: combos whose win needs an interaction (not a single-option swap): exact test = the combo wins but none of its single-option swaps from the baseline wins on that metric alone
bvec=np.array(score(*BASE)[0],float)
cands=[]
def single_swaps(c): return [tuple(c[j] if j==i else BASE[j] for j in range(len(BASE))) for i in range(len(BASE)) if c[i]!=BASE[i]]
SYN=[('free-space link bridge','gel between crystals','index-matched gap: transmission across two glass faces rises from %.4f (air) to %.4f (oil) / %.4f (water gel)'%((1-fres(1.45,1))**2,(1-fres(1.45,1.47))**2,(1-fres(1.45,1.333))**2),'the gel 6.4 + the RACKLINK free-space link'),
 ('centred sun','centre-source catch + monitor all-in-one','light caught back at the centre hub is the registered-light output the PIN catch already names; at the centre it sits next to the monitor feed','the PIN catch / registered-light output + crystal monitor'),
 ('role crystals joined','replaceable coupler','swap one role crystal without opening a permanent bond: swap class 1 -> 2 while memory path stays in-crystal class','the per-part crystals + replaceable magnet/latch coupler'),
 ('fixed coupler','antinode catch at the mirror face','fixed joints keep the tens-of-nm window; the antinode gain (%.4f vs %.4f at the parts) only survives with the fixed mode'%(CATCH['along the wave (antinode at the bounce)']['parts'],CATCH['along the wave (antinode at the bounce)']['inc']),'the holdgate / latch + catch at the bounce'),
 ('Bragg faces','insulating gel (oil / silicone)','gel outside the Bragg face narrows the stop band from %.4f (air) to %.4f (silicone) / %.4f (oil): confinement and gel cooling trade, so the pair is a trade not a win'%(stopband(3.48,1),stopband(3.48,1.40),stopband(3.48,1.47)),'the room/trap shapes + gel 6.4'),
 ('magnet edge','sway mode','isolation class 2 but link %.3f dB and fatigue %.2f rel: wins only where vibration isolation is worth the link loss (disturbance spectrum the-OPEN)'%(MODE['sway'][1],MODE['sway'][2]),'the magnetized movable edges')]
out['interaction_pairs_scored']=[dict(a=a,b=b,computed=c,his_words=w) for a,b,c,w in SYN]
out['candidate_items_no_packet']=[
 {'name':'index-matched gel gap for the crystal-to-crystal light link','from':'the gel on/between crystals + the free-space / RACKLINK light link','computed':SYN[0][2],'filed_check':'gel 6.4 and free-space links are in PN-9A / RACKLINK; the pairing as an index-matching gap was not found by name in the display/metamaterial searches (words log not searched)','status':'candidate, open'},
 {'name':'centre-hub light catch feeding the monitor','from':'the centred sun + catch at the centre + crystal monitor','computed':'centre capture %.4f of the light with both catches vs 0 without the hub (a 0.3, R 0.99 sweep point)'%CATCH['both (along the wave + centre)']['centre'],'filed_check':'PN-9A registered-light output 9285 and PPA-17 output monitor 360 exist; the hub-centred pairing is new by name here','status':'candidate, open (value of caught light the-OPEN; the model values it for clean signals, 0.03-0.92 % energy back)'},
 {'name':'role crystals on a replaceable coupler','from':'the per-part crystals + replaceable coupler','computed':SYN[2][2],'filed_check':'per-part crystals are the new words; swap interface computed in parts section','status':'candidate, open'},
 {'name':'antinode catch at the mirror face with fixed joints','from':'the catch along the wave + holdgate latch','computed':SYN[3][2]+'; window %.1f-%.1f nm'%(TOLMIN,TOLMAX),'filed_check':'PN-9A PIN catch / reflector room values exist; standing-wave placement not found by name in filed text searches','status':'candidate, open'},
 {'name':'hub-at-centre role cluster (light hub in the centre, role crystals on the ring)','from':'the centred sun + the per-part crystals','computed':'mean hops %.4f (hub at centre) vs %.4f (GPU at centre): loses on hops, wins on equal light paths (skew 0)'%(HOPS_RING,HOPS_GPU_CENTRE),'filed_check':'new by name here','status':'candidate, open (trade, not a win)'}]
def cls_of(v,b,sg):
    X=np.array(v)*sg; B=np.array(b)*sg; bt=(X>B+1e-12); wr=(X<B-1e-12)
    return 'win' if bt.any and not wr.any else 'lose' if wr.any and not bt.any else 'tie' if not bt.any and not wr.any else 'trade'
sg=np.array([s_ for _,s_ in METRICS],float)
for case in ('worst','best'):
    bv=score(*BASE,case=case)[0]; one={}; pairs=[]
    opts=[(i,o) for i,(f,os_) in enumerate(FAM) for o in os_ if o!=BASE[i]]
    for i,o in opts:
        c=list(BASE); c[i]=o; v,inv,_=score(*c,case=case)
        X=np.array(v)*sg; B=np.array(bv)*sg
        one[(i,o)]=(v,inv)
    for (i,o),(j,q) in itertools.combinations(opts,2):
        if i==j: continue
        c=list(BASE); c[i]=o; c[j]=q; v,inv,_=score(*c,case=case)
        if inv: pairs.append(dict(a=o,b=q,invalid=inv)); continue
        va,ia=one[(i,o)]; vb,ib=one[(j,q)]
        if ia or ib:   # a single swap is invalid alone (e.g. centre catch without the hub) - the pair makes it valid: that is an enabling interaction
            pairs.append(dict(a=o,b=q,vs_baseline=cls_of(v,bv,sg),enabling=True)); continue
        pred=[y+z-b_ for y,z,b_ in zip(va,vb,bv)]
        inter=[METRICS[k][0] for k in range(len(METRICS)) if abs(v[k]-pred[k])>1e-9*max(1,abs(v[k])) and not (abs(v[k])>=INF/10 or abs(pred[k])>=INF/10)]
        pairs.append(dict(a=o,b=q,vs_baseline=cls_of(v,bv,sg),interaction_on=inter,interaction_delta={METRICS[k][0]:round(v[k]-pred[k],5) for k in range(len(METRICS)) if METRICS[k][0] in inter}))
    out['pairs_'+case]={'one_at_a_time':{'%s = %s'%(FAM[i][0],o):(dict(invalid=inv) if inv else cls_of(v,bv,sg)) for (i,o),(v,inv) in one.items},
      'pairs':pairs,'counts':dict(collections.Counter(p.get('vs_baseline','invalid') for p in pairs)),'n_interacting':sum(1 for p in pairs if p.get('interaction_on') or p.get('enabling'))}
    print(case,'pairs',len(pairs),out['pairs_'+case]['counts'],'interacting',out['pairs_'+case]['n_interacting'],flush=True)
# pass 2: the whole scoring is re-run from scratch and must give the same counts
c2=run('worst')
out['pass2']={'result':'unchanged' if dict(collections.Counter(c2[3].tolist))==out['worst']['vs_baseline'] and int(c2[4].sum)==out['worst']['pareto_combos'] else 'moved','what':'full re-run of every combo (worst case) - counts and front size compared'}
fd=os.open(H+'CRYSTAL-HYPERLINK-CROSS3-.json',os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600); os.write(fd,json.dumps(out,indent=0,default=str).encode); os.close(fd)
print('pass2',out['pass2']['result'])
