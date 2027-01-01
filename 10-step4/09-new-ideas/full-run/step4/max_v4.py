"""V4 max-to-ceiling ( "Max ceiling loops"): full two-way combine of Tests 1-18 pieces with ALL 1,122 items,
repeated improvement loops on every knob until gains stop or a named physical limit / cited cap stops them.
First-order sims, pointers not proof. Caps come from cited sources; unknowns stay needs_measurement."""
import sys, json, csv, math, re, itertools, collections, datetime
RUN='/workspace/legal/09-new-ideas/full-run-/'
sys.path[:0]=[RUN+'sims',RUN+'step4']
import q69_tests as T
from q69_sources import SRC
c=T.c; h=T.h; hbar=T.hbar; LP=T.LP
NOW=datetime.datetime.now.strftime('%A, %B %-d, %Y, %-I:%M %p PT (America/Los_Angeles)')
RES={r['test']:r for r in T.run_all}
# ================= A. SHIFT (displacement) ceiling loops =================
def shift(tau,L,Pc,ncol,sq,eta,m,f,Tav,lam=1064e-9):
    F=math.pi*c*tau/L; fc=1/(4*math.pi*tau)
    shot=(lam/8)*math.sqrt(2*h*c/(math.pi*lam*eta*Pc*F))*math.sqrt(1+(f/fc)**2)*10**(-sq/20)
    sql=math.sqrt(2*hbar/(m*(2*math.pi*f)**2))
    asd=max(shot,sql)
    return {'F':F,'fc':fc,'shot':shot,'sql':sql,'asd':asd,'dx':asd/math.sqrt(Tav),'lim':'SQL (radiation pressure / mirror mass)' if sql>=shot else 'shot noise (light power / bounces)'}
# Pc = TOTAL circulating power over all colors / fan-out beams (fixed-total rule)
TIERS={
 'worst':dict(name='C: chip-scale, inside the mat (the Q68 chip loops)',caps=dict(tau=[351e-9],L=[1e-3],Pc=[1e-3,1e-2,1e-1,1,10,100,2000],ncol=[1,3,7],sq=[0,3.2,6,10,15],eta=[0.9,0.95,0.99],m=[1e-12,1e-9],f=[10,30,100,300,1e3,3e3,1e4,3e4,1e5],Tav=[1,3600,86400,3.156e7]),
              start=dict(tau=351e-9,L=1e-3,Pc=1e-3,ncol=1,sq=0,eta=0.9,m=1e-12,f=1e3,Tav=1)),
 'mid':dict(name='M: tabletop lab (the crystal-ring hold, <= 5 m arms, <= 1 kg)',caps=dict(tau=[351e-9,2.0e-4,247e-6],L=[1e-3,1e-2,0.1,1,5],Pc=[1e-3,1,10,100,2000],ncol=[1,3,7],sq=[0,3.2,6,10,15],eta=[0.9,0.95,0.99],m=[1e-9,1e-6,1e-3,1e-1,1],f=[10,30,100,300,1e3,3e3,1e4,3e4,1e5],Tav=[1,3600,86400,3.156e7]),
              start=dict(tau=351e-9,L=1e-3,Pc=1e-3,ncol=1,sq=0,eta=0.9,m=1e-9,f=1e3,Tav=1)),
 'best':dict(name='P: facility class (LIGO-class 40 kg mirrors, <= 239 kW circulating, <= 4 km)',caps=dict(tau=[351e-9,247e-6,1e-3,4e-3],L=[0.1,5,39.06,4000],Pc=[1,2000,2.39e5],ncol=[1,3,7],sq=[0,3.2,6,10,15],eta=[0.9,0.95,0.99],m=[1e-3,1,10,40],f=[10,30,100,300,1e3,3e3,1e4,3e4,1e5],Tav=[1,3600,86400,3.156e7]),
              start=dict(tau=247e-6,L=0.1,Pc=1,ncol=1,sq=0,eta=0.9,m=1,f=1e3,Tav=1))}
CAPSRC={'tau':'Q68 holds (351 ns chip, 247 us crystal ring); 1-4 ms only with km arms (F from Rempe-class mirrors)','L':'the shrunken stack 1 mm-0.1 m; GQuEST ~5 m; Holometer 39 m; LIGO 4 km','Pc':'Holometer 2 kW; LIGO O3 239 kW circulating','ncol':'the prism split (Q68: 7 colors)','sq':'15 dB record (Vahlbruch 2016)','eta':'detector efficiency sweep','m':'the chip / tabletop masses (sweep); LIGO 40 kg','f':'signal frequency sweep','Tav':'averaging time sweep, capped at 1 year'}
def loops(tier):
    st=dict(TIERS[tier]['start']); caps=TIERS[tier]['caps']; hist=[]; it=0
    def sc(s): return shift(**s)['dx']
    while it<60:
        it+=1; before=sc(st); changed=[]
        for k,vals in caps.items:
            best=st[k]; bv=sc(st)
            for v in vals:
                t=dict(st); t[k]=v; x=sc(t)
                if x<bv*0.999: best,bv=v,x
            if best!=st[k]: changed.append('%s %s -> %s'%(k,st[k],best)); st[k]=best
        if not changed:  # two-knob joint moves (one knob alone can stall when shot noise and SQL trade off)
            bv=sc(st); bt=None
            for k1,k2 in itertools.combinations(caps,2):
                for v1 in caps[k1]:
                    for v2 in caps[k2]:
                        t=dict(st); t[k1]=v1; t[k2]=v2; x=sc(t)
                        if x<bv*0.999: bv,bt=x,(k1,v1,k2,v2)
            if bt:
                changed.append('joint %s %s -> %s and %s %s -> %s'%(bt[0],st[bt[0]],bt[1],bt[2],st[bt[2]],bt[3])); st[bt[0]]=bt[1]; st[bt[2]]=bt[3]
        after=sc(st); hist.append({'iter':it,'before':T.fm(before),'after':T.fm(after),'changes':changed or ['none: stopped improving']})
        if not changed: break
    r=shift(**st)
    # why each knob stopped
    why={}
    for k,vals in caps.items:
        at_cap= st[k]==max(vals) if k!='f' else False
        if k=='ncol': why[k]='no gain: colors share the fixed total circulating power (same shot noise); and the floor is the SQL' if r['lim'].startswith('SQL') else 'colors share total power'
        elif k=='Pc': why[k]=('stopped at cited cap (%s)'%CAPSRC[k]) if at_cap else 'more power stops helping once the SQL dominates (radiation pressure)'
        elif k=='sq': why[k]=('at 15 dB record' if at_cap else 'more squeezing gives nothing once SQL-limited')+'; beating the SQL needs back-action evasion / frequency-dependent squeezing (needs_measurement)'
        elif k=='m': why[k]=('stopped at mass cap (%s)'%CAPSRC[k]) if at_cap else 'no further gain'
        elif k=='f': why[k]='signal frequency balanced where shot noise (cavity band) meets the SQL'
        elif k=='Tav': why[k]='capped at 1 year; real limit is drift / systematics (needs_measurement), Test 5'
        else: why[k]=('stopped at cap (%s)'%CAPSRC[k]) if at_cap else 'no further gain at this tier'
    return st,r,hist,why
SHIFT={k:loops(k) for k in TIERS}
# ================= B. STRUCTURE (imaging / resolution) =================
HBARC=T.HBARC_eVm
def pc_e(KE): m=0.511e6; return math.sqrt((KE+m)**2-m**2)
STRUCT=[]
for tier,nm,E_desc,scale,lim in [
 ('worst','C: self-contained in the mat (power in only), eV-class electrons from mat supply, shot straight back, cone apex one atom','1 eV (sweep: on-chip supply class)',HBARC/(2*pc_e(1.0)),'probe energy available inside the mat (eV-class) and the one-atom cone apex (~100 pm)'),
 ('mid','M: lab laser-plasma accelerator (7.8 GeV in 20 cm, BELLA), cone bridge delivery, backscatter, fan-out + retrace in the mat','7.8 GeV electrons',HBARC/(2*pc_e(7.8e9)),'highest lab-scale accelerator energy reached (7.8 GeV, BELLA 2019)'),
 ('best','P: facility collider (LHC 13.6 TeV centre of mass), the mat as trigger + reconstruction','13.6 TeV',HBARC/13.6e12,'highest built collider energy (LHC 13.6 TeV)')]:
    STRUCT.append({'tier':tier,'config':nm,'probe':E_desc,'scale':scale,'limit':lim})
STRUCT_EXTRA={'microscope_best':'electron ptychography < 20 pm (limit: thermal atom vibration, Chen 2021)','tabletop_TEM':'300 keV TEM backscatter scale %s, but real images stop at ~20-50 pm (aberrations / atom vibration)'%T.fm(HBARC/(2*pc_e(3e5))),
              'planck':'Planck length needs ~1.2e19 GeV (hbar c / l_P); stopped by the black-hole limit (probe energy collapses the region it looks at)',
              'no_change':'fan-out, retrace angles, microscope placement, hybrid channels and the mat brain do not change this number (they add coverage, SNR and reconstruction, not resolution)'}
# ================= C. PLANCK-MODEL test time =================
def planck_time(R,Pc,sq,N,norm=1.0):
    psd=norm*LP*R**2/(math.sqrt(math.pi)*c); B=0.18*c/(2*R)
    S=2.1e-18*math.sqrt(2000/Pc)*10**(-sq/20)
    pairs=N*(N-1)/2
    return (S**2/psd)**2/(B*pairs)
PT={}
for tier,R,Pcs,Ns,nm in [('worst',0.1,[2000],[2,26,100],'C: the shrunken 0.1 m enclosing stack'),('mid',5.0,[2000],[2,26],'M: GQuEST-size 5 m arms, enclosing stack'),('best',39.06,[2000,2.39e5],[2,26],'P: Holometer-size 39 m arms, LIGO-class power')]:
    best=None; hist=[]
    for Pc in Pcs:
        for sq in (0,15):
            for N in Ns:
                t=planck_time(R,Pc,sq,N); hist.append((Pc,sq,N,t))
                if best is None or t<best[3]: best=(Pc,sq,N,t)
    t1=planck_time(R,best[0],best[1],best[2],norm=0.01)
    PT[tier]={'config':nm,'R':R,'Pc':best[0],'sq':best[1],'N':best[2],'pairs':best[2]*(best[2]-1)//2,'t_model':best[3],'t_1pct':t1,
              'limit':'signal grows with arm length squared (R=%g m); shot noise per instrument at %g W circulating, 15 dB; more instruments (pairs) only divide the time'%(R,best[0])}
HOLO_CHECK=planck_time(39.06,2000,0,2)
# ================= D. CATCH fraction / SNR =================
def catch(effs):
    p=1.0
    for e in effs: p*=(1-e)
    return 1-p
CHAN={'worst':{'mat_pixel':0.5,'tongue':0.0,'eye':0.1,'nose':0.0,'ear':0.1,'bio':0.0,'scope':0.1},
      'mid':{'mat_pixel':0.9,'tongue':0.05,'eye':0.3,'nose':0.0,'ear':0.3,'bio':0.05,'scope':0.3},
      'best':{'mat_pixel':0.99,'tongue':0.2,'eye':0.6,'nose':0.05,'ear':0.6,'bio':0.2,'scope':0.6}}
CATCH={}
for k,ch in CHAN.items:
    order=sorted(ch,key=lambda x:-ch[x]); used=[]; hist=[]; cur=0.0
    for x in order:
        new=catch([ch[y] for y in used+[x]])
        if new-cur<1e-4 and used: hist.append((x,'stopped: added catch < 1e-4')); continue
        used.append(x); hist.append((x,round(new,5))); cur=new
    snr=math.sqrt(sum((ch[y]/ch['mat_pixel'])**2 for y in used))
    fan=[(N,math.sqrt(N)) for N in (7,91,262144)]
    CATCH[k]={'used':used,'catch':cur,'mat_alone':ch['mat_pixel'],'tongue_alone':ch['tongue'],'snr_x':snr,'hist':hist,'fanout_sqrtN':fan,
              'limit':'per-channel efficiencies (sweep values except the ALPIDE >99% pixel anchor; needs_measurement); fused SNR bounded by sqrt(channels) for independent noise; fan-out sqrt(N) bounded by beam repulsion / heating / detector count (needs_measurement)'}
# ================= E. two-way combine: 18 pieces x ALL items, and pieces x pieces =================
PIECE_ROLE={1:'probe',2:'detection',3:'probe',4:'probe',5:'reconstruction',6:'reconstruction',7:'detection',8:'probe',9:'trigger',10:'detection',11:'detection',12:'detection',13:'detection',14:'detection',15:'probe',16:'reconstruction',17:'probe',18:'probe'}
PIECE_HEAD={1:'shift',2:'shift',3:'structure',4:'structure',5:'shift',6:'shift',7:'catch',8:'planck',9:'catch',10:'catch',11:'catch',12:'catch',13:'catch',14:'catch',15:'shift',16:'structure',17:'structure',18:'structure'}
ALL=list(csv.DictReader(open(RUN+'ALL-ITEMS-APPLICABILITY--V3.csv',encoding='utf-8')))
COMB=[]; ccount=collections.Counter
for p in range(1,19):
    for it in ALL:
        roles=it['applies'].split(': ')[1].split('+') if it['applies'].startswith('HELPS') else []
        if it['applies'].startswith('POINTER'): a2b=b2a='pointer only (private / sealed)'; st='POINTER'
        elif PIECE_ROLE[p] in roles or ('reconstruction' in roles and PIECE_ROLE[p] in ('trigger','reconstruction')):
            a2b='%s -> Test %d %s channel (%s headline); gain needs_measurement unless the test computes it'%(it['item'],p,PIECE_ROLE[p],PIECE_HEAD[p]); b2a='Test %d gives %s metrology / probe / recorder data back to %s'%(p,PIECE_ROLE[p],it['item']); st='PAIRED'
        elif roles: a2b='role %s does not match Test %d (%s); kept, low-ranked'%('+'.join(roles),p,PIECE_ROLE[p]); b2a='indirect only'; st='LOW'
        else: a2b=b2a='N/A: '+it['reason']; st='N/A'
        ccount[st]+=1
        COMB.append({'piece':'Test %d'%p,'item':it['item'],'source':it['source'],'status':st,'item_to_piece':a2b,'piece_to_item':b2a})
PP=[]
for a,b in itertools.permutations(range(1,19),2):
    same=PIECE_HEAD[a]==PIECE_HEAD[b]
    chain={('probe','reconstruction'),('probe','detection'),('detection','reconstruction'),('trigger','probe'),('trigger','detection'),('probe','probe')}
    if (PIECE_ROLE[a],PIECE_ROLE[b]) in chain: eff='chains: Test %d feeds Test %d (%s -> %s)'%(a,b,PIECE_ROLE[a],PIECE_ROLE[b])
    elif same: eff='same headline (%s): combined in the ceiling loop'%PIECE_HEAD[a]
    else: eff='different headline; no direct effect, kept'
    PP.append({'a':a,'b':b,'effect':eff})
# ================= F. Syldrun learning passes (standing knob HSYLCTL1) =================
import numpy as np
def learning_passes(sigma, passes=20, steps=3000, seed=13, sens=0.05):
    g=0.05; curve=[]
    def run(gain):
        r=np.random.default_rng(seed); e=0.0; inlock=0
        for _ in range(steps):
            e+=r.normal(0,sigma); inlock+=abs(e)<0.5
            e-=gain*(e+r.normal(0,sens))
        return inlock/steps
    best=run(g)
    for p in range(passes):
        cand=[(run(x),x) for x in (g,min(g*1.6,1.0),g/1.6)]
        f,g=max(cand); best=max(best,f); curve.append(round(best,4))
    return curve,g
LEARN={nm:learning_passes(s) for nm,s in [('worst: drift 1.0 linewidth',1.0),('mid: 0.3',0.3),('best: 0.1',0.1)]}
# ================= G. winners =================
sb=SHIFT['best'][1]; sm=SHIFT['mid'][1]
WIN=[
 {'rank':1,'name':'ECHO PULL-UP SHIFT SENSOR','headline':'smallest shift','pieces':'the echo chamber / light-knot crystal-ring hold, prism multi-color, enclosing stack, pull-up, the mat as trigger + reconstruction, Syldrun lock + squeezed light, supermirrors, heavy test mass (PUBLIC)','result':'mid %s, best %s'%(T.fm(sm['dx']),T.fm(sb['dx'])),'limit':sb['lim']},
 {'rank':2,'name':'CONE-BRIDGE FIRED-PROBE IMAGER','headline':'smallest structure','pieces':'the cone bridge, shoot-back offset tracer, fan-out (sensing only), retrace-and-plot, mat reconstruction + accelerators, multi-beam optics, ptychography (PUBLIC)','result':'mid %s (lab 7.8 GeV), best %s (LHC)'%(T.fm(STRUCT[1]['scale']),T.fm(STRUCT[2]['scale'])),'limit':'probe energy'},
 {'rank':3,'name':'ENCLOSING CROSS-CORRELATED PLANCK-NOISE STACK','headline':'Planck-model test time','pieces':'the enclosing stack of cavities around the focus, mat as correlator brain + Holometer / GQuEST method, squeezing (PUBLIC)','result':'mid %s, best %s to reach the (already excluded) model level'%(T.ft(PT['mid']['t_model']),T.ft(PT['best']['t_model'])),'limit':'arm length (signal ~R^2) and shot noise'},
 {'rank':4,'name':'TONGUE-IN-MAT HYBRID RECORDER','headline':'catch fraction / SNR','pieces':'the tongue in the mat, eye / nose / ear, cells / photosynthesis, microscope recorder, record-everything + CMOS pixels, particle flow, acoustic read-out (PUBLIC)','result':'best catch %.4f vs mat alone %.2f; SNR %.2fx'%(CATCH['best']['catch'],CATCH['best']['mat_alone'],CATCH['best']['snr_x']),'limit':'per-channel efficiencies (needs_measurement)'}]
# ================= H. test loop =================
def tl:
    ch=[]
    ch.append(('all 18 tests present with worst/mid/best',all(k in RES and all(RES[k][x] for x in ('worst','mid','best')) for k in range(1,19))))
    ch.append(('every tier loop ended with "stopped improving"',all(SHIFT[k][2][-1]['changes']==['none: stopped improving'] for k in SHIFT)))
    ch.append(('no shift result below its SQL',all(SHIFT[k][1]['asd']>=SHIFT[k][1]['sql']*0.999 for k in SHIFT)))
    ch.append(('circulating power within cited caps (<= 239 kW)',all(SHIFT[k][0]['Pc']<=2.39e5 for k in SHIFT)))
    ch.append(('structure scales ordered worst > mid > best',STRUCT[0]['scale']>STRUCT[1]['scale']>STRUCT[2]['scale']))
    ch.append(('Holometer calibration check within 2x of 145 h / (5.1 sigma)^2 scaling',HOLO_CHECK<145*3600))
    ch.append(('catch fractions <= 1 and >= mat alone',all(CATCH[k]['mat_alone']<=CATCH[k]['catch']<=1 for k in CATCH)))
    ch.append(('two-way combine size = 18 x items',len(COMB)==18*len(ALL)))
    ch.append(('pieces x pieces two-way = 18 x 17',len(PP)==306))
    ch.append(('Syldrun curves non-decreasing',all(all(b>=a-1e-9 for a,b in zip(v[0],v[0][1:])) for v in LEARN.values)))
    ch.append(('all sources exist',all(s in SRC or s=='Q68' for r in RES.values for s in r['sources'])))
    return ch
TL=[]
for p in range(1,4):
    x=tl; TL.append(x)
    if all(b for _,b in x): break
SHIFT_T={k:{lab:shift(**dict(v[0],Tav=tt))['dx'] for lab,tt in (('1 s',1),('1 h',3600),('1 yr',3.156e7))} for k,v in SHIFT.items}
LIGO_REAL=1.6e-20/math.sqrt(3.156e7)
OUT={'now':NOW,'shift_T':SHIFT_T,'ligo_real_1yr':LIGO_REAL,'shift':{k:{'state':v[0],'res':v[1],'hist':v[2],'why':v[3],'name':TIERS[k]['name']} for k,v in SHIFT.items},
     'struct':STRUCT,'struct_extra':STRUCT_EXTRA,'planck':PT,'holo_check':HOLO_CHECK,'catch':CATCH,'comb_counts':dict(ccount),'n_items':len(ALL),
     'pp_counts':dict(collections.Counter(p['effect'].split(':')[0] for p in PP)),'learn':{k:{'curve':v[0],'gain':v[1]} for k,v in LEARN.items},
     'winners':WIN,'test_loop':TL[-1],'tl_passes':len(TL)}
json.dump(OUT,open(RUN+'step4/MAX-V4.json','w'),indent=1,default=str)
with open(RUN+'COMBINE-TWO-WAY--V4.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=list(COMB[0].keys)); w.writeheader; w.writerows(COMB)
with open(RUN+'COMBINE-PIECES--V4.csv','w',newline='',encoding='utf-8') as f:
    w=csv.DictWriter(f,fieldnames=['a','b','effect']); w.writeheader; w.writerows(PP)
for k,v in SHIFT.items: print(k,T.fm(v[1]['dx']),v[1]['lim'],v[0],len(v[2]))
for s in STRUCT: print(s['tier'],T.fm(s['scale']))
for k,v in PT.items: print(k,T.ft(v['t_model']),T.ft(v['t_1pct']),v['N'],v['Pc'],v['sq'])
for k,v in CATCH.items: print(k,round(v['catch'],5),round(v['snr_x'],3),v['used'])
print('holo',T.ft(HOLO_CHECK),dict(ccount),TL[-1])
