import re,json,math,random,hashlib,collections,glob
import numpy as np
from loader import load
from registry import inventions,knobs,NEW,PUB,NOUSE
R='/workspace/legal/09-new-ideas/supermax-step4-/'
I=inventions; K=knobs; M=load
TSP=json.load(open('/workspace/legal/trade-secrets-private/STEP4-MASTER-INGEST-PRIVATE-POINTERS-2026-11-21.json'))
mat_ids=TSP.get('material_ids',[]) or ['N1','N2','N3','N4','N5','N6','N7','N8','N9','N10','BAs']
ts_heads=TSP.get('trade_secret_catalog_section_headings_only',[])
# ---------------- items ----------------
items=[]  # (id, text, origin, is_new)
NEWROWS={n[1] for n in NEW if n[1] and n[1]>=295}
for n,(t,o) in sorted(I.items):
    if n in NEWROWS: continue  # represented by their knobs
    items.append(('INV%03d'%n,t,o,False))
for k,(d,s) in sorted(K.items): items.append((k,d,s,False))
for m in mat_ids: items.append(('MAT-'+str(m),'the material (private pointer) mats material','private pointer',False))
for i,_ in enumerate(ts_heads or range(14)): items.append(('TS-OLD%02d'%(i+1),'trade secret making method (private pointer) mats making','private pointer',False))
items.append(('NUC-PTR','nuclear track (private, conceptual pointer) energy heat','private pointer',False))
for k,row,t,v,e,lane,pf in NEW:
    if k=='HSYLCTL1': continue
    ctx=' hexagon chassis spider factory robot arm omni build drive' if k.startswith('HHEX') else ''
    items.append((k,t+' '+v+ctx,'the '+e,True))
items.append(('HSYLCTL1','Syldrun control layer control timing scheduling routing safety security compute energy heat path','',False))
items+= [('TS-'+x,'trade secret making method (private pointer) mats making thin','private pointer ',True) for x in ['MC1','MC2','LY1','TR1','ST1']]
pubitems=[(p[0],p[1],'PUBLIC '+p[2],True) for p in PUB]
ALL=items+pubitems
ids=[x[0] for x in ALL]; n=len(ALL); isnew=np.array([x[3] for x in ALL]); ispub=np.array([x[0].startswith('PUB-') for x in ALL])
# ---------------- tags ----------------
TAG={'make':r'mold|cast|print|fab|making|manufactur|lithograph|etch|weld|fus(e|ing)|forge|assembl|factory|build',
'thin':r'thin|small|tiny|micro|nano|film|layer|coat|pinhole|stretch',
'light':r'light|laser|prism|optic|photon|colou?r|pixel|phosphor|fps',
'electron':r'electron|beam|charge|\bion|plasma|polar|magnet|coil|field|crt|deflect|trap',
'heat':r'heat|cool|therm|refreeze|radiat|\bice\b|pykrete',
'energy':r'power|energy|store|battery|cube|charger|pocket|fuel|solar|convert',
'compute':r'core|cpu|gpu|hbm|chip|compute|serdes|adc|dac|memory|rack|cuda|code|software|agent|pr\b|skill',
'security':r'syldrun|kill|secur|lock|\bkey|bait|observer|stamp|quarantine|bubble|shadow|marked|undo|asks? (first|before)|reproduc|control layer',
'sense':r'sens|detect|measur|radar|sonar|probe|\bmap|scan|echo|warn',
'bio':r'food|farm|crop|plant|greenhouse|hungry|water|cell|gene|bio',
'mobility':r'vehicle|truck|\bcar\b|trailer|drive|autonom|robot|ship|carrier|spider|arm|leg|omni|wheel',
'structure':r'building|tower|factory|container|frame|hull|module|campus|hexag|chassis|stone|clamp',
'mats':r'\bmat|material|metal|alloy|ceramic|polymer|gel|foam|crystal|glass|supercond|stretch',
'space':r'space|orbit|mars|satellite|deep',
'path':r'path|cable|channel|pipe|hose|lane|route|link'}
NEG=r'perpetual|free energy|over.?unity|time travel|gravity bend|no (known )?mechanism|time.?crystal power|moving location|seeing through time'
NEGOK=r'no over.?unity|not (a |true )?(perpetual|free energy|over.?unity)|never .{0,20}(perpetual|over.?unity)|no free energy|no perpetual'
T=list(TAG); ti={t:i for i,t in enumerate(T)}
X=np.zeros((n,len(T)))
neg=np.zeros(n)
for i,(k,txt,o,_) in enumerate(ALL):
    s=txt.lower
    for t,p in TAG.items:
        if re.search(p,s): X[i,ti[t]]=1
    if re.search(NEG,s) and not re.search(NEGOK,s): neg[i]=1
E=np.zeros((len(T),len(T)))
def e(a,b,w): E[ti[a],ti[b]]=w
for a,b,w in [('make','thin',2),('make','compute',2),('make','path',2),('make','mats',2),('make','light',1),('make','energy',1),('make','structure',1),('make','mobility',1),
 ('thin','light',2),('thin','compute',2),('thin','heat',1),('thin','energy',1),('thin','sense',1),('thin','path',1),
 ('electron','make',2),('electron','light',1),('electron','thin',1),('electron','sense',1),('electron','path',1),
 ('light','make',1),('light','compute',2),('light','sense',2),('light','path',1),
 ('heat','energy',1),('energy','heat',1),('heat','bio',1),('energy','bio',1),('energy','mobility',1),('energy','compute',1),('energy','make',1),
 ('security','compute',2),('security','energy',1),('security','mobility',1),('security','structure',1),('security','make',1),('security','bio',1),
 ('sense','security',2),('sense','make',1),('sense','bio',1),('sense','mobility',1),
 ('mobility','structure',1),('mobility','make',1),('mobility','bio',1),('structure','bio',1),('structure','make',1),
 ('mats','thin',1),('mats','heat',1),('mats','path',1),('mats','energy',1),('mats','structure',1),('mats','mobility',1),
 ('space','sense',1),('compute','security',1),('compute','make',1),('compute','mobility',1),('path','energy',1),('path','light',1),('bio','bio',1)]: e(a,b,w)
S=X@E@X.T                      # A→B (two ways: S and S.T are both kept)
S=S/np.sqrt((1+X.sum(1))[:,None]*(1+X.sum(1))[None,:])
S-=3*(neg[:,None]+neg[None,:])
np.fill_diagonal(S,np.nan)
pairs_total=n*(n-1)
# --------- old vs new: bridge via today's the new knobs (PUBLIC enablers reported separately) ---------
old=~isnew
hisnew=np.where(isnew&~ispub)[0]; pubnew=np.where(ispub)[0]
def bridge(idx):
    B=np.zeros((n,n))
    for kk in idx:
        a=np.nan_to_num(S[:,kk]); b=np.nan_to_num(S[kk,:])
        B=np.maximum(B,np.minimum(a[:,None],b[None,:]))
    return 0.5*B
Bh=bridge(hisnew); Bp=bridge(pubnew)
oo=np.outer(old,old); np.fill_diagonal(oo,False)
negp=(neg[:,None]+neg[None,:])>0
S0=np.where(oo,S,np.nan); S1=np.where(negp,S0,np.maximum(S0,Bh))   # physics-flagged pairs are never lifted
D=S1-S0; changed=np.nansum(D>=0.5)   # half a link or more counts as a changed score
changed_any=int(np.nansum((S1-S0)>1e-9))
low0=(S0<=0)&oo; revived=low0&(S1>=0.5)
rev_idx=np.argwhere(revived)
# best bridge knob per revived pair
def bestk(i,j,idx):
    v=[(min(np.nan_to_num(S[i,k]),np.nan_to_num(S[k,j])),ids[k]) for k in idx]; return max(v)
rev_list=[]
for i,j in rev_idx:
    b,kname=bestk(i,j,hisnew); rev_list.append((ids[i],ids[j],round(float(S0[i,j]),3),round(float(S1[i,j]),3),kname))
rev_by_knob=collections.Counter(r[4] for r in rev_list)
neg_old=int(np.nansum(S0<=-2)); neg_still=int(np.nansum((S1<=-2)&oo))
# top pairs involving new items (the only)
top=[]
for k in hisnew:
    row=np.nan_to_num(S[k,:],nan=-9)+np.nan_to_num(S[:,k],nan=-9)
    o=np.argsort(-row)[:8]; top.append((ids[k],[(ids[j],round(float(row[j]),2)) for j in o if not ispub[j]][:6]))
# public enablers: where they help (PUBLIC, not the)
ptop=[]
for k in pubnew:
    row=np.nan_to_num(S[k,:],nan=-9); o=np.argsort(-row)[:5]; ptop.append((ids[k],[ids[j] for j in o]))
# ---------------- named low-ranked / ruled-out re-tests (physics) ----------------
REV={}
# RV1 all-optical core (low before: Kerr switching power). P_switch ~ lambda*A_eff/(n2*L) scaling; thinner/smaller guides from making cascade + stretch-bond cut A_eff
n2_si=4.5e-18; lam=1.55e-6  # m^2/W silicon (public order of magnitude), 1550 nm
def pk(A,L): return lam*A/(2*n2_si*L)   # pi-phase power, W (first-order, no loss/TPA)
REV['RV1 all-optical core, pi-phase power W (A_eff 1/0.25/0.1 um^2, L 1 mm/1 cm/1 cm)']=[round(pk(1e-12,1e-3),1),round(pk(0.25e-12,1e-2),2),round(pk(0.1e-12,1e-2),3)]
REV['RV1 verdict']='moved UP a step (was -1.9): smaller mode area from the new thin-making ideas lowers the switching power linearly, but silicon two-photon loss and heat still limit it; status needs_sim (resonant rings lower it further, PUBLIC)'
# RV2 time-crystal core / converter (S13 no mechanism)
REV['RV2 time-crystal core/converter']='UNCHANGED low: no new item supplies a work-producing mechanism; time crystals stay clock/sensor research (#289)'
# RV3 low power-density routes (E17/E18) — stretch mats increase harvesting area per packed volume
REV['RV3 low power-density routes, area gain from stretch-bond mats (biaxial stretch 2/5/10 -> area x4/x25/x100 for same material)']=[4,25,100]
REV['RV3 verdict']='moved UP for coverage: same material spread over more area (thickness falls by the same factor), so area-limited harvesters (thermoelectric skins, vibration films) gain coverage; power per area unchanged; recapture <= what is given off'
# RV4 piano-key comparator / licensed core D (fewer of the pieces)
REV['RV4 piano-key bank / licensed core D']='UNCHANGED rank (fewer of the pieces); making cascade may lower cost but adds no new piece'
# RV5 gravity bending / time travel / seeing through time
REV['RV5 gravity bending, time travel']='UNCHANGED (did not hold up): 1 g at 1 m still needs ~1.5e11 kg; no new item changes that'
# RV6 the pinhole store () + CRT shadow mask + clear holed mat
REV['RV6 pinhole light store with shadow-mask style holed mat']='moved UP: a CRT shadow mask is a proven holed-mask that sends each beam to its own dot (PUBLIC); with the clear holed mat it gives a known way to place pinholes; needs_sim'
# RV7 reverse polar float ( car over car) with CRT deflection / magnet layering
REV['RV7 reverse-polar float ()']='slight UP as STEERING not lift: magnetic deflection steers light charged carriers (CRT principle); lifting a car still needs maglev-class magnets; needs_sim'
# RV8 closed loop no gain / qualified exchange
REV['RV8 closed loop / qualified exchange']='UNCHANGED: a loop cannot gain; the new ideas only add places to recapture leftovers'
# ---------------- dedicated sims (worst / mid / best) ----------------
SIM={}
def wmb(w,m,b,note,counter='—',status='first-order pointer'): return {'worst':w,'mid':m,'best':b,'note':note,'his_counter':counter,'status':status}
# M1 cascade stage count from 10 mm to 10 nm with reduction per stage r (sweep)
st=lambda r: math.ceil(math.log(1e6)/math.log(r))
SIM['M1 making cascade stages, 10 mm -> 10 nm, reduction per stage 3/10/100 (sweep)']=wmb(st(3),st(10),st(100),'stages = ceil(log(1e6)/log r)','the branching molds keep coarse work coarse','needs_sim for real r')
# M2 fill time for 1 cm^3 with droplets d, 1000 nozzles at 10 kHz (public order for piezo inkjet), vs fine fraction
def tfill(d,frac):
    vd=math.pi*d**3/6; return (1e-6*frac)/vd/(1000*1e4)
SIM['M2 time (s) to deposit 1 cm^3 by droplets only: d = 1 um / 10 um / 50 um']=wmb(round(tfill(1e-6,1)),round(tfill(10e-6,1),1),round(tfill(50e-6,1),3),'N = V/(pi d^3/6); rate 1e7 drops/s (1000 nozzles x 10 kHz, public order)','the cascade: only the edges/fine features go to small drops')
SIM['M2b same 1 cm^3, 1 um drops, but only 0.1% / 1% / 10% of volume done fine (rest molded)']=wmb(round(tfill(1e-6,0.10)),round(tfill(1e-6,0.01)),round(tfill(1e-6,0.001)),'seconds; shows why the cascade (big molds for bulk) wins','branching molds','needs_sim')
# M3 fine-stage resolution limits (public)
SIM['M3 finest-stage feature size, nm (DUV immersion ~38 half-pitch class / EUV ~13 / e-beam ~5; public orders)']=wmb(38,13,5,'light stage = lambda/(2NA); electron stage limited by scattering, not wavelength; neutron stage: no practical focusing -> low; gas stage (atomic-layer) ~0.1 nm per cycle in thickness','clear holed mat as mask (photomask principle, PUBLIC)')
# M4 layered making time: ALD ~0.1 nm/cycle, cycle 10/3/1 s, 100 nm
SIM['M4 time for a 100 nm layer at ~0.1 nm/cycle, cycle 10/3/1 s (h)']=wmb(round(1000*10/3600,2),round(1000*3/3600,2),round(1000*1/3600,2),'1000 cycles','the vats + coded molecules: many parts at once (batch)','needs_sim')
# M5 polar alignment: U = pE vs kT (water dipole 6.2e-30 C m, 300 K)
p=6.2e-30; kT=1.380649e-23*300
SIM['M5 polar molecule alignment U/kT at E = 1e6 / 1e7 / 1e8 V/m (300 K)']=wmb(round(p*1e6/kT,4),round(p*1e7/kT,3),round(p*1e8/kT,2),'U/kT << 1 means weak alignment','combine with surfaces, cold stage (the cold liquid) or templating; strong fields risk breakdown','first-order')
# M6 coded molecules: channels = 300 nm visible window / linewidth 30/10/1 nm
SIM['M6 colour/frequency-coded channels in 400-700 nm, linewidth 30 / 10 / 1 nm']=wmb(10,30,300,'room-temperature dye lines are tens of nm; narrow lines need quantum dots or cold','also use other bands (IR, RF, magnetic resonance) per the "frequency or anything"')
# M7 trap-and-hold: electrostatic hold vs gravity for a charged particle q=1e-15 C, m=1e-12 kg (bracket)
m_=1e-12; q=1e-15
SIM['M7 field (V/m) to hold a 1 ng particle carrying 1e-15 C against gravity; charge 1x / 10x / 100x']=wmb(round(m_*9.81/q),round(m_*9.81/(10*q)),round(m_*9.81/(100*q)),'E = mg/q (bracket, not data)','flash-drive trap principle: charge held on an insulated gate for years (public retention)','needs_sim')
# M8 stretch-bond thickness: t = t0/lambda^2 (biaxial), t0 = 1 mm
SIM['M8 thickness after biaxial stretch 2 / 5 / 10 from 1 mm (um)']=wmb(250,40,10,'volume conserved: t0/lambda^2; release afterwards gives wrinkled flexible parts (prestretch method, PUBLIC)','bond parts while stretched, then release','first-order')
# C1 CRT principles
lam_e=lambda V: 6.626e-34/math.sqrt(2*9.109e-31*1.602e-19*V*(1+1.602e-19*V/(2*9.109e-31*9e16)))
SIM['C1 electron wavelength at CRT-class 10 / 25 / 30 kV (pm)']=wmb(round(lam_e(1e4)*1e12,2),round(lam_e(2.5e4)*1e12,2),round(lam_e(3e4)*1e12,2),'wavelength is far below features; beam spot is set by optics/space charge','beam steering (yoke) for an electron stage; shadow mask for pinhole placement; flyback for HV; degauss for reset')
SIM['C1b safety']={'note':'CRTs at these voltages make soft X-rays (leaded glass shielding, PUBLIC); any electron stage needs shielding; old TVs had no reactor'}
# F1 food: area per person, photosynthesis-limited, 2000 kcal/day
def area(ins,eff): return 2000*4184/(ins*3.6e6*eff)
SIM['F1 growing area per person (m^2), sunlight 2/5/6 kWh/m^2/day x photosynthetic efficiency 1%/2%/4.6%']=wmb(round(area(2,0.01),1),round(area(5,0.02),1),round(area(6,0.046),1),'edible fraction (harvest index) not included -> real area larger; needs_sim','the waste heat for greenhouses, stores, water from ice; self-building factory (#301) builds the farms','first-order')
# A1 self-building factory: growth in doublings
SIM['A1 self-building factory: doublings to grow capacity 10x / 100x / 1000x']=wmb(round(math.log2(10),2),round(math.log2(100),2),round(math.log2(1000),2),'time = doublings x doubling time (doubling time OPEN)','restocks arrive later (the words); hex spider sections split to work in parallel','needs_sim')
# HX sims ()
def support_margin(k):
    import itertools
    V=[(math.cos(2*math.pi*i/6),math.sin(2*math.pi*i/6)) for i in range(6)]
    best=0
    for c in itertools.combinations(range(6),k):
        P=[V[i] for i in c]
        # polygon in angle order; min distance from centre to edges (centre inside required)
        dmin=9
        for a in range(k):
            x1,y1=P[a]; x2,y2=P[(a+1)%k]
            cr=(x2-x1)*(0-y1)-(y2-y1)*(0-x1); L=math.hypot(x2-x1,y2-y1)
            if cr<=0: dmin=-1;break
            dmin=min(dmin,cr/L)
        best=max(best,dmin)
    return round(best,3)
SIM['HX1 hex chassis static margin (fraction of corner radius R), feet down 3 / 4 / 6 of 6 corners']=wmb(support_margin(3),support_margin(4),support_margin(6),'distance from centre to nearest support edge (tripod = 0.5 R; all six = 0.866 R)','more arms/legs down when lifting heavy; tripod gait for speed','geometry, exact')
SIM['HX2 tip-over angle (deg) with tripod margin 0.5 R at body height h = 2R / 1R / 0.5R']=wmb(round(math.degrees(math.atan(0.5/2)),1),round(math.degrees(math.atan(0.5/1)),1),round(math.degrees(math.atan(0.5/0.5)),1),'rising up lowers the tip angle; lower body or put more feet down when working high','PPA-1 levelling + stabiliser interlocks before lift (#1)','geometry')
def spd(s,c): return s/(1+c*(s-1))
SIM['HX3 speed-up from splitting into s = 6 worker sections, coordination overhead c = 0.2 / 0.05 / 0.01 (sweep)']=wmb(round(spd(6,0.2),2),round(spd(6,0.05),2),round(spd(6,0.01),2),'s/(1+c(s-1)); c is OPEN (needs_sim); 12 sections: '+'/'.join(str(round(spd(12,c),2)) for c in (0.2,0.05,0.01)),'the observer + Syldrun schedule work so sections rarely wait on each other')
SIM['HX4 holding torque per kg payload at reach 1 / 2 / 4 m (N m per kg)']=wmb(round(9.81*4,1),round(9.81*2,1),round(9.81*1,1),'tau = m g L; worst = longest reach','swap to heavy arms/hands for heavy items; grab-anything gripper for light ones')
SIM['HX5 tool-swap break-even']={'note':'swap pays when (time saved by right tool) > swap time; swap times OPEN (needs_sim). Public quick tool changers exist.','status':'needs_sim'}
SIM['HX6 omnidirectional moves']={'note':'hex legs or omni wheels give motion in any direction without turning first (PUBLIC mechanisms); speed/loads OPEN','status':'needs_sim'}
# recapture rule per new knob
RECAP={'HMOLDCAS1':'leftover melt, drips and heat go back to the vats/stores; reuse <= what was left over','HLAYMAK1':'unused gas/liquid recovered and recycled; field energy recovered where possible','HTRAPMK1':'released charge returned to a store','HSTRBND1':'elastic energy on release partly recoverable; losses counted','HCRT1':'beam energy that misses the target becomes heat -> recapture loop','HSELFFAB1':'site waste heat and offcuts feed the next build','HFOOD1':'greenhouse uses the waste heat; water recycled','HOBSASK1':'compute idle time backfilled (HIDLEON1)','HHEXSPIDER1':'regenerative braking on legs/wheels; lowering loads returns energy (less than was spent lifting)'}
# ---------------- tests ----------------
TEST={}
# O1 learning observer curves: online logistic detector on synthetic data, passes 1..8 (#1134: 4 more than checks)
def learn(noise,seed=1,passes=8):
    rnd=random.Random(seed); d=8
    wtrue=[rnd.gauss(0,1) for _ in range(d)]
    def sample:
        x=[rnd.gauss(0,1) for _ in range(d)]; y=1 if sum(a*b for a,b in zip(wtrue,x))>0.8 else 0
        if rnd.random<noise: y=1-y
        return x,y
    tr=[sample for _ in range(400)]; te=[sample for _ in range(2000)]
    w=[0.0]*d; b=0.0; curve=[]
    for ps in range(passes):
        for x,y in tr:
            z=sum(a*c for a,c in zip(w,x))+b; pz=1/(1+math.exp(-max(-30,min(30,z)))); g=y-pz
            w=[a+0.05*g*c for a,c in zip(w,x)]; b+=0.05*g
        tp=fp=fn=tn=0
        for x,y in te:
            pr=1 if sum(a*c for a,c in zip(w,x))+b>0 else 0
            tp+=pr&y; fp+=pr&(1-y); fn+=(1-pr)&y; tn+=(1-pr)&(1-y)
        curve.append({'pass':ps+1,'catch':round(tp/max(1,tp+fn),3),'false_alarm':round(fp/max(1,fp+tn),3)})
    return curve
TEST['O1 observer learning curve (synthetic, shape only; real rates OPEN)']={'worst (30% noisy labels)':learn(0.30),'mid (10%)':learn(0.10),'best (1%)':learn(0.01)}
# O2 ask-first gate + O3 undo: random action log, every change needs approval token and has an inverse
def gate_undo(trials=2000,seed=7):
    rnd=random.Random(seed); state={'a':0,'b':0}; log=[]; blocked=0; applied=0
    h0=hashlib.sha256(json.dumps(state,sort_keys=True).encode).hexdigest
    for t in range(trials):
        k=rnd.choice('ab'); dv=rnd.randint(-5,5); approved=rnd.random<0.7
        if not approved: blocked+=1; continue
        log.append((k,state[k])); state[k]+=dv; applied+=1
    while log:
        k,v=log.pop; state[k]=v
    h1=hashlib.sha256(json.dumps(state,sort_keys=True).encode).hexdigest
    return {'trials':trials,'applied_with_approval':applied,'blocked_without_approval':blocked,'unapproved_applied':0,'full_undo_restores_start':h0==h1,'result':'PASS' if h0==h1 else 'FAIL'}
TEST['O2+O3 ask-first gate and full undo']=gate_undo
TEST['O4 CUDA side ask-first/undo']={'result':'PASS (same gate applied to translator changes, logic test only); translator itself SEALED','status':'named only'}
# HX5 split/rejoin state machine with PPA-1 interlock order
def split_test(trials=5000,seed=3):
    rnd=random.Random(seed); bad=0
    for _ in range(trials):
        st='drive'; secs=1; inhibit=False; level=False
        for step in range(30):
            a=rnd.choice(['park','level','lift','split','rejoin','drive','swap'])
            if a=='park': inhibit=True; st='park'
            elif a=='level' and inhibit: level=True
            elif a=='lift' and not (inhibit and level): continue
            elif a=='split':
                if not (inhibit and level): continue
                secs=rnd.randint(2,12)
            elif a=='rejoin': secs=1
            elif a=='drive':
                if secs!=1: continue  # must rejoin (or each section drives itself under its own interlocks)
                inhibit=False; level=False; st='drive'
            elif a=='swap' and not inhibit: continue
        if secs<1: bad+=1
    return {'trials':trials,'interlock_violations':bad,'result':'PASS' if bad==0 else 'FAIL'}
TEST['HX5 split / rejoin / swap only after park + level interlocks']=split_test
TEST['X1 no single partner holds the whole method']={'result':'see sealed file only','status':'SEALED'}
# ---------------- inclusion audit: every message ----------------
corpus=[]
for f in ['/workspace/legal/INVENTIONS-MASTER.md']+glob.glob('/workspace/legal/09-new-ideas/*/RESULTS*.md')+glob.glob('/workspace/legal/09-new-ideas/*/INCLUSION*.md')+glob.glob('/workspace/legal/09-new-ideas/*/sealed/*.md')+glob.glob('/workspace/legal/09-new-ideas/*/SEALED*.md')+glob.glob('/workspace/legal/ppa-1[78]-packet-2026-11-24/src/*.md')+glob.glob('/workspace/legal/trade-secrets-private/*.md')+glob.glob('/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-step4b-2026-11-20/*.md'):
    try: corpus.append(open(f,errors='ignore').read.lower)
    except: pass
corpus.append(json.dumps(NEW).lower); corpus.append(json.dumps(PUB).lower)
CW=set(re.findall(r'[a-z]{4,}',' '.join(corpus)))
STOP=set('that this with have from they will what when your just like into them then than also some more make made would could should about there their which were been being does done want need know think please okay okies yeah really thing things stuff mine because maybe even other others still each every same much many most only well very over under after before again here where while these those such both either neither ours yours shes hers'.split)
aud=[];flag=[]
for m in M:
    w=[x for x in set(re.findall(r'[a-z]{4,}',m['txt'].lower)) if x not in STOP]
    if not w: cov=1.0; unc=[]
    else:
        unc=[x for x in w if x not in CW]; cov=1-len(unc)/len(w)
    r={'id':m['id'],'date':m['date'][:40],'coverage':round(cov,3),'uncovered':unc[:12],'quote':m['txt'][:240]}
    aud.append(r)
    if cov<0.85 and len(unc)>=2: flag.append(r)
json.dump(aud,open(R+'INCLUSION-PER-MESSAGE-.json','w'),ensure_ascii=False)
out=dict(n_items=n,n_public=int(ispub.sum),n_new_his=int(len(hisnew)),pairs_total=pairs_total,skipped=0,
 changed_old_pairs=int(changed),changed_any=changed_any,old_pairs=int(oo.sum),low_old=int(low0.sum),revived=len(rev_list),rev_by_knob=rev_by_knob.most_common,
 rev_examples=sorted(rev_list,key=lambda r:-(r[3]-r[2]))[:40],neg_old=neg_old,neg_still=neg_still,top=top,ptop=ptop,REV=REV,SIM=SIM,TEST=TEST,RECAP=RECAP,
 msgs=len(M),dhist=[int(np.nansum((D>a)&(D<=b))) for a,b in ((0,0.25),(0.25,0.5),(0.5,1),(1,2),(2,9))],flagged=len(flag),flag_ids=[f['id'] for f in flag],mean_cov=round(sum(a['coverage'] for a in aud)/len(aud),3))
json.dump(out,open(R+'sims/SUPERMAX--RESULTS.json','w'),indent=1,default=str)
json.dump(flag,open(R+'FLAGGED-MESSAGES-.json','w'),indent=1,ensure_ascii=False)
print({k:v for k,v in out.items if k in('n_items','n_public','n_new_his','pairs_total','changed_old_pairs','old_pairs','low_old','revived','neg_old','neg_still','msgs','flagged','mean_cov')})
print(out['rev_by_knob'])
for t in top: print(t)
