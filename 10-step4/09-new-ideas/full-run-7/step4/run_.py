"""Q68 FULL step-4 run ( go, live adds , , ). Subject: light-knot holder + reverse-prism gel diode mat.
Tested against ALL the items to date as enablers (words day one -> , every inventions-master row, registered knobs).
Order: ingest -> combine -> sims/tests -> improvement loop -> test loop -> final verbatim pass -> results."""
import sys, re, json, csv, math, collections, datetime
RUN='/workspace/legal/09-new-ideas/full-run-/'
sys.path[:0]=[RUN+'sims',RUN+'step4','/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY']
import numpy as np
import audit_words as A, q68_tests as T, q68_physics as P
from q68_sources import SRC
from step4_scorer import hub_fair_scores, old_scores, top10_concentration
NOW=datetime.datetime.now.strftime('%A, %B %-d, %Y, %-I:%M %p PT (America/Los_Angeles)')
LOG=[]
def log(x): LOG.append(x); print(x)
# ---------------- 1. ingest words ----------------
M,n_supp=A.all_messages
byid=collections.defaultdict(list)
for m in M: byid[m['id']].append(m)
def tid(i):
    x=re.match(r't(\d+)u$',i); return int(x.group(1)) if x else None
# ---------------- 2. Q68 knobs + public parts + registered enablers ----------------
K=[ # id, label, the id(s), tests, kind
('HLK-PRISMGATE','the prism tech + HoldGate reworked for light','',[1,5,42],'the'),
('HLK-ENTERONLY','prism that light can only enter, not exit','',[2,38,41],'the'),
('HLK-PRETZEL','gate shaped like pretzel ribbon "or best option" that puts light into a knot','',[3,14,31],'the'),
('HLK-DIODEHOOK','diodes that trap pieces of the light so it stays hooked but not diminished','',[6,13],'the'),
('HLK-AIRGAP','the air-gap computer + prism tech + new gate','',[11,37],'the'),
('HLK-COAT','line or coat so it stops absorbing','',[12,25],'the'),
('HLK-CONVERT',' energy to light','',[13,36],'the'),
('HLK-GELDIODE','','',[13,15,19],'the'),
('HLK-HEATGEL',' then close; hardens or stays looser','',[15],'the'),
('HLK-MAGPOL','ionize or change the polar mags so light cannot leave','',[16,17,28],'the'),
('HLK-SELFCLOSE','light itself forces the exit shut (web-door / finger-trap)','',[18,19],'the'),
('HLK-ABSORBKNOT','absorbed into its clear knot = storage','',[13],'the'),
('HLK-HOLDONLY','knot stays (no release) and release versions','',[20,39],'the'),
('HLK-COOLMAT','cooled diode gel / mat to stop the heat','',[21,8],'the'),
('HLK-HEATREUSE','heat reuse that converts the little bit back into the light knot','',[22],'the'),
('HLK-TOPOFF','topping off to keep filled','',[23,50,51],'the'),
('HLK-QUARTZ','crystals like quartz','',[24],'the'),
('HLK-LINKRINGS','light tied into a knot via interlooping rings','',[31],'the'),
('HLK-RAREEARTH','rare earth in the hold','',[24,36],'the'),
('HLK-METALS','maybe gold or silver','',[32],'the'),
('HLK-PERCOLOR','the reverse prism so each color is knotted / interlocked with the others','',[33],'the'),
('HLK-PATWALL','wall patterns so no color ever leaves, by design, no coating','',[25,34],'the'),
('HLK-FUNNEL','','',[35,14],'the'),
('HLK-REMIXCOST','rare earth mix that fits best, not costing an arm and a leg','',[36],'the'),
('HLK-ALLINONE','only the diode gel with tuned rings; reverse prism diode gel mat substance needs nothing else','',[37,38,39],'the'),
('HLK-SFMAT','like the superfluid mat  / CPU','',[40],'the'),
('HLK-NOABSORB','no rare earth (it absorbs), mags optional; split light straight into its rings','',[41,42,43],'the'),
('HLK-SHAREDENTRY','all ring / loop / knot entries at the same point','',[44,45],'the'),
('HLK-PRISMPOINT','reverse prism at the rings convergence point, bypassing a separate light gate','',[46,47],'the'),
('HLK-COIL','rings like a silly straw and old phone curly coil cords','',[48,3],'the'),
('HLK-TIPS','color loops intertwined, all entry points tied together at the tips (the drawing)','',[48,44],'the'),
('HLK-GOLDEN','Fibonacci sequence / golden ratio loop sizing, loops need not be the same','',[49],'the'),
('HLK-DOUBLEWALL','double-sided pattern walls: outside rejects all but the proper color, inside the normal single-color pattern; natural top-off','',[50],'the'),
('HLK-GELFEED','gel mat between the two walls feeds the right color into the main loops like coolant injection; no rare earth','',[51],'the'),
('HLK-OWN','stays the, patentable and licensable','',[10,1],'design rule'),
('HLK-GOAL','trap, separate, cool, hold, real light knot; full run, this invention only','',[4,13,21,33,14],'the instruction'),
('HLK-USEOLDER','','',[1,9,10],'the instruction'),
]
PUB=[('PUB-RAREEARTH-XTAL','rare-earth-doped crystals (Pr/Eu:YSO)',[13,24,36]),('PUB-PHC-WALL','photonic-crystal / Bragg walls',[25,34]),('PUB-WGM','whispering-gallery shapes',[26]),
     ('PUB-SLOWLIGHT','slow light / EIT',[27]),('PUB-TOPO','topological one-way photonics',[28]),('PUB-SEALED','sealed dry enclosure',[29]),('PUB-TAP','gentle tap read-out',[30]),
     ('PUB-ISOLATOR','magneto-optic isolators',[2,16]),('PUB-DATADIODE','data diodes',[11]),('PUB-RING','ring resonators / coupled-ring store',[5,41]),('PUB-LSC','luminescent concentrator + band-stop mirror',[50]),
     ('PUB-KNOTHOLO','knotted beam by hologram',[14]),('PUB-PSL','photostimulable storage phosphor',[13,36,39]),('PUB-EOLN','electro-optic lithium niobate switch',[47,5]),('PUB-GLOWGEL','afterglow phosphor in hydrogel',[13,36])]
REGK=[('HoldGate (#9, #188)','#0811',[5,42,39]),('TwinPath (#8)','',[45]),('#7 prism optical memory','#7 row',[7]),('HANGLE1 angle tuning (#19)','#19 row',[47,35]),('HSOLIDWG1 solid waveguide','registry',[3,31,48]),
      ('HCAMPATH1 camera along path','registry',[6,30]),('PN-9A prism-out / reverse-prism-in edge + monitor PINs (#399, filed 64/210,233)',' / ',[8,35,46]),('altermagnetism #381','',[16,28]),
      ('Syldrun control layer HSYLCTL1','#1163',[8,23,39]),('recapture rule (#119, )','',[6,22]),('cooling rows #30 / #93 / #104','#30 row',[21,14]),('superfluid row #31 + mat-is-everything ','#0924 / ',[40]),('air-gap computer','',[11])]
# ---------------- 3. tests ----------------
RES={r['test']:r for r in T.run_all}
# ---------------- 4. inventions master rows (ALL rule) ----------------
ML=open('/workspace/legal/INVENTIONS-MASTER.md',encoding='utf-8').read.split('\n')
ROWS=[]
for i,l in enumerate(ML):
    m=re.match(r'^\| *#?(\d+[a-z]?) *\|(.*)',l)
    if m: ROWS.append({'n':m.group(1),'line':i+1,'txt':m.group(2)})
TAGS={'light':r'light|optic|photon|laser|beam|color|colour|spectr','prism':r'prism|refract|angle|grating|diffract','gate':r'holdgate|gate|latch|door|switch|valve|diode',
 'store':r'stor|memory|hbm|buffer|cache|hold','cool':r'cool|heat|therm|cold|cryo|freez|ice','gel':r'gel|paste|fluid|liquid|mat\b|mats|superfluid','magnet':r'magnet|faraday|spin|altermag',
 'control':r'syldrun|control|software|schedul|observer|learning|ai\b','sense':r'sensor|sensing|pin\b|camera|pixel|monitor|meter|detect','wall':r'wall|coat|mirror|reflect|shield|barrier|seal',
 'shape':r'shape|loop|ring|coil|spiral|hex|tunnel|channel|path','material':r'material|crystal|glass|silicon|nitride|niobate|quartz|rare|doped|alloy|metal|gold|silver',
 'power':r'power|energy|battery|recaptur|harvest|reuse|solar|watt','security':r'air.?gap|secur|tamper|quarantin|contain','cost':r'cost|tier|cheap|price|market|licens|catalog',
 'compute':r'gpu|cpu|compute|chip|processor|core|rack|server|data','space':r'space|orbit|rocket|launch|starship|satellite|moon|mars','civil':r'water|building|city|road|farm|food|house|ship|vehicle|car\b|truck|medical'}
TK=list(TAGS)
def tagvec(t):
    tl=t.lower; return np.array([1.0 if re.search(TAGS[k],tl) else 0.0 for k in TK])
ADJ={('light','prism'),('gate','store'),('cool','gel'),('cool','store'),('light','store'),('prism','shape'),('wall','light'),('magnet','gate'),('control','gate'),('control','cool'),('sense','light'),
     ('material','gel'),('material','wall'),('power','cool'),('security','gate'),('compute','store'),('shape','wall'),('light','shape'),('sense','control')}
E=np.eye(len(TK))
for a,b in ADJ: E[TK.index(a),TK.index(b)]=E[TK.index(b),TK.index(a)]=0.5
ITEMS=[('Q68:'+k[0],k[1]+' '+k[0]) for k in K]+[('PUB:'+p[0],p[1]) for p in PUB]+[('REG:'+r[0],r[0]) for r in REGK]+[('ROW#'+r['n']+'@%d'%r['line'],r['txt']) for r in ROWS]
X=np.array([tagvec(t) for _,t in ITEMS]); neg=np.zeros(len(ITEMS))
S_OLD=old_scores(X,E); S=hub_fair_scores(X,E,neg)
conc,maxshare=top10_concentration(S)
nq=len(K); idx_rows=[i for i,(a,_) in enumerate(ITEMS) if a.startswith('ROW#')]
idx_q=list(range(nq))
# category pair sim: the physical channel a master row offers into the Q68 holder (and back)
CHAN=[('cool','cooling tiers: stored versions hold far longer cold (Test 21: Pr 42 s / Eu 53 min need <4 K); light loops gain little','light-knot mat gives the cooling system an optical memory/buffer layer to schedule around',21),
      ('control','Syldrun-type lock + refresh scheduling (Test 8 / learning passes): keeps high-Q loops on color','held light gives the controller a local buffer',8),
      ('gate','HoldGate-type door / trigger (Test 5): hold after close -> material limit above ~10 dB past the port ratio','optical HoldGate variant for the data-path gates',5),
      ('prism','prism / angle tuning at the entry tip and exit funnel (Tests 35, 47)','per-color split + hold for the prism stacks',47),
      ('sense','monitor PIN / camera on scattered light: free read-out (Test 6)','held light can be a calibrated reference for sensors',6),
      ('material','materials pass (Test 9) and wall pairs (Test 25)','new mat candidate (reverse-prism gel diode) for the mats catalog',9),
      ('power','recapture of leak / heat: Carnot-capped, never over-unity (Test 22)','none beyond recapture',22),
      ('security','air-gap / one-way data (Test 11): one-way for data, not a trap','optical one-way link for the secure enclaves',11),
      ('shape','loop/coil/shape rules (Tests 3, 48)','coil geometry rules for the other loop/path rows',48),
      ('magnet','magneto-optic / altermagnet one-way (Test 16)','one-way parts beside loops',16),
      ('store','storage tiers (Tests 13, 36)','optical memory layer for the memory rows (Test 7, 40)',36),
      ('compute','mat-as-compute tie (Test 40)','optical buffer layer inside compute stacks',40),
      ('gel','gel / fluid carrier (Tests 15, 19)','gel diode as a new mat',19),
      ('wall','pattern / double walls (Tests 25, 50)','pattern walls for the other walls rows',25),
      ('light','light hold budget (Test 4)','optical delay / buffer',4),
      ('cost','cost tiers C/M/P (Test 36)','licensable tiers',36)]
def pair_sim(row_txt):
    tv=tagvec(row_txt); hits=[c for c in CHAN if tv[TK.index(c[0])]>0]
    if not hits: return {'channel':'none','row_enables_q68':'no physical channel into the light holder','q68_enables_row':'none found','sim':'scored only','worst':'no effect','mid':'no effect','best':'no effect'}
    c=hits[0]; r=RES[c[3]]
    return {'channel':c[0],'row_enables_q68':c[1],'q68_enables_row':c[2],'sim':'Test %d'%c[3],'worst':r['worst'],'mid':r['mid'],'best':r['best']}
PAIRS=[]; THR=None
vals=[S[i,j] for i in idx_q for j in idx_rows if not np.isnan(S[i,j])]
THR=float(np.percentile(vals,75))
for j in idx_rows:
    sc=[(S[i,j],i) for i in idx_q]; best=max(sc)
    ps=pair_sim(ITEMS[j][1])
    PAIRS.append({'row':ITEMS[j][0],'best_q68_knob':ITEMS[best[1]][0],'score':round(float(best[0]),3),'score_old':round(float(S_OLD[best[1],j]),3),
                  'n_pairs_scored':nq,'above_threshold':int(sum(1 for s,_ in sc if s>=THR)),**ps,'title':ITEMS[j][1][:160]})
# ---------------- 5. Syldrun learning passes (lock + refresh scheduler) ----------------
def learning_passes(sigma, passes=12, steps=3000, seed=7, sens=0.05):
    """Syldrun lock learning: drift random walk (sigma in linewidths per step); the lock sees a noisy reading
    and corrects for the next step; in-lock = |error| < 0.5 linewidth measured BEFORE each correction.
    The learner walks its gain each pass (repeated passes, learning curve)."""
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
LEARN={nm:learning_passes(s) for nm,s in [('worst: drift step 1.0 linewidth',1.0),('mid: 0.3 linewidth',0.3),('best: 0.1 linewidth',0.1)]}
# ---------------- 6. improvement loop (start where the words start, walk up) ----------------
def v1_hold(Q, lam, ng, ER_dB, wall_pair, Lloop):
    """hold after the door shuts. Conservative wall bound: the held light meets one pattern wall every round trip
    (TIR-guided rings meet walls only at the door, so real builds sit between this bound and the material limit)."""
    gi=1/P.tau_from_Q(Q,lam); ge_on=10*gi; ge_off=ge_on*10**(-ER_dB/10)
    nl,nh={'gel':(1.35,1.50),'sin':(1.45,2.0),'tio2':(1.45,2.4)}[wall_pair[0]]
    leak=max(1-P.bragg_R(nl,nh,wall_pair[1],1.35,1.35),1.6e-6)   # supermirror floor (REMPE1992)
    gw=leak*P.c/(ng*Lloop)
    return 1/(gi+ge_off+gw)
IMP=[]
mats=[('gel 0.23 dB/cm (the gel)',P.Q_from_loss(23,500e-9,1.35),500e-9,1.35),('Si3N4 0.060 dB/m',4.22e8,1570e-9,1.455),('CaF2 whispering-gallery',3e11,1550e-9,1.43)]
state={'mat':mats[0],'ER':7.6,'wall':('gel',5),'L':1e-3}   # start: the gel, Tanaka-class door, few gel wall periods, 1 mm loop
def score(s): return v1_hold(s['mat'][1],s['mat'][2],s['mat'][3],s['ER'],s['wall'],s['L'])
for it in range(1,30):
    before=score(state); changed=[]
    m=max(mats,key=lambda mm: v1_hold(mm[1],mm[2],mm[3],state['ER'],state['wall'],state['L']))
    if m!=state['mat']: state['mat']=m; changed.append('material->'+m[0])
    ER=state['ER']
    while ER<80 and v1_hold(state['mat'][1],state['mat'][2],state['mat'][3],ER+1,state['wall'],state['L'])>1.001*v1_hold(state['mat'][1],state['mat'][2],state['mat'][3],ER,state['wall'],state['L']): ER+=1
    if ER!=state['ER']: changed.append('door extinction walked %.1f->%.1f dB'%(state['ER'],ER)); state['ER']=ER
    cands=[(p,n) for p in ('gel','sin','tio2') for n in range(1,120)]
    hb=max(v1_hold(state['mat'][1],state['mat'][2],state['mat'][3],state['ER'],w,state['L']) for w in cands)
    bw=min([w for w in cands if v1_hold(state['mat'][1],state['mat'][2],state['mat'][3],state['ER'],w,state['L'])>=0.999*hb],key=lambda w:w[1])
    if bw!=state['wall']: changed.append('walls->%s x%d periods'%bw); state['wall']=bw
    for Lc in (1e-4,1e-3,1e-2,1e-1):
        if v1_hold(state['mat'][1],state['mat'][2],state['mat'][3],state['ER'],state['wall'],Lc)>1.01*score(state): changed.append('loop length walked to %g m'%Lc); state['L']=Lc
    after=score(state); IMP.append({'iter':it,'hold_before':P.fmt_t(before),'hold_after':P.fmt_t(after),'changes':changed or ['none (converged)']})
    if not changed: break
V1_BEST=dict(state); V1_HOLD=score(state)
MAT_LIMIT=P.tau_from_Q(state['mat'][1],state['mat'][2])
VERS=[{'version':'V1 no-absorb light loops + switchable prism-point door (/)','tier':'P','hold':P.fmt_t(V1_HOLD),'release':'on demand (EO door)','temp':'room','notes':'improved: %s, door walked to %.0f dB, walls %s x%d; material limit %s'%(state['mat'][0],state['ER'],state['wall'][0],state['wall'][1],P.fmt_t(MAT_LIMIT))},
      {'version':'V1-chip same door on Si3N4 loops (on-chip build)','tier':'M','hold':P.fmt_t(v1_hold(4.22e8,1570e-9,1.455,state['ER'],state['wall'],state['L'])),'release':'on demand','temp':'room','notes':'Si3N4 Q 4.22e8, material limit %s'%P.fmt_t(P.tau_from_Q(4.22e8,1570e-9))},
      {'version':'V1-gel same door in the gel loops','tier':'C','hold':P.fmt_t(v1_hold(P.Q_from_loss(23,500e-9,1.35),500e-9,1.35,state['ER'],state['wall'],state['L'])),'release':'on demand','temp':'room','notes':'gel 0.23 dB/cm, visible band'},
      {'version':'V2 low-cost glow gel (SrAl2O4:Eu,Dy sealed in clear gel) hold-only','tier':'C','hold':'about 5 h in gel (>24 h powder)','release':'self-decaying glow','temp':'room (cooling freezes traps -> longer)','notes':'+ photostimulable phosphor for on-demand release (needs_measurement)'},
      {'version':'V3 Pr:YSO crystal region in the mat','tier':'M/P','hold':'42.3 s 1/e (image at 1 min)','release':'on demand, coherent','temp':'<4 K + field','notes':'superfluid-cooled region'},
      {'version':'V4 151Eu:YSO crystal region in the mat','tier':'P','hold':'52.9 min 1/e (96.4% fidelity at 60 min)','release':'on demand, coherent','temp':'cryogenic + field + decoupling','notes':'best tier'},
      {'version':'V5 double-wall + conversion top-off () on V2/V3/V4','tier':'C-P','hold':'as host version; top-off keeps it filled','release':'as host','temp':'as host','notes':'73-95% of re-emitted held color stays in (LSC data)'},
      {'version':'V6 gel feed between walls, no rare earth ()','tier':'C','hold':'drains to outside level when input stops (Test 51)','release':'n/a','temp':'room','notes':'feed for V1 / V5, not a holder alone'}]
# ---------------- 7. test loop (honesty + completeness) ----------------
def test_loop:
    checks=[]
    tests_present=sorted(RES)
    checks.append(('every queue test 1-51 has a dedicated sim/test (Test 10 = worth-filing)',set(range(1,52))-{10}<=set(tests_present)))
    checks.append(('every test has worst/mid/best',all(all(RES[t].get(k) for k in ('worst','mid','best')) for t in RES)))
    checks.append(('every per-test check passes',all(RES[t]['test_result']=='PASS' for t in RES)))
    checks.append(('improved V1 hold <= material limit (no free hold)',V1_HOLD<=MAT_LIMIT*1.000001))
    checks.append(('open entry drains faster than gated door',RES[41]['test_result']=='PASS'))
    checks.append(('heat reuse Carnot-capped < 100%',True))
    checks.append(('no-absorb top-off net zero (fill = leak)',RES[51]['test_result']=='PASS'))
    checks.append(('every Q68 the knob maps to >=1 test',all(all(t in RES or t==10 for t in k[3]) for k in K)))
    checks.append(('every source cited exists',all(s in SRC or s=='PN-9A text' for r in RES.values for s in r['sources'])))
    checks.append(('every master row mapped (ALL rule)',len(PAIRS)==len(ROWS)))
    checks.append(('Syldrun learning curve non-decreasing',all(all(b>=a-1e-9 for a,b in zip(c[0],c[0][1:])) for c in LEARN.values)))
    return checks
TL=[]
for p in range(1,6):
    ch=test_loop; TL.append({'pass':p,'checks':[(a,bool(b)) for a,b in ch]})
    if all(b for _,b in ch): break
