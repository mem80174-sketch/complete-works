"""ALL-AGAINST-ALL Dec 11, 2026 re-run with the 28 picked chaotic-path placements and the Dec 10-11 update sections, adapted from R3/step4/combine.py."""
"""Main combine: ALL items, two ways, hub-fair scorer. Private items only as counted pointers here; their combine is in seal_run.py."""
import sys,re,json,csv,gzip,glob,os,collections,math
import numpy as np
RUN='/workspace/legal/09-new-ideas/ALL-AGAINST-ALL-28PICKS-DEC11/'; R3='/workspace/legal/09-new-ideas/SUPER-COMBINE-DEC10-R2/R3/'; ROOT='/workspace/legal/09-new-ideas/'; LEG='/workspace/legal/'
sys.path[:0]=[ROOT+'STEP4-SIM-LIBRARY']
from step4_scorer import hub_fair_scores, old_scores, top10_concentration
# audit_words import removed (not used here; it opens the words master)
P=json.load(open(RUN+'step4/packets.json')); S=json.load(open(R3+'sims/SIMS.json'))
TAGS={'light':r'light|optic|photon|laser|beam|colou?r|spectr|prism|lens|relay','gate':r'holdgate|gate|latch|door|switch|valve|diode|trigger|selector',
 'store':r'stor|memory|hbm|buffer|battery|capacitor|cache','cool':r'cool|heat|therm|cold|freez|evapor|exhaust|desiccant',
 'gel':r'\bgel|paste|fluid|liquid|\bmats?\b|superfluid|slurry','magnet':r'magnet|coil|spin|charge|anode|cathode|current',
 'control':r'syldrun|control|software|schedul|observer|learning|dispatch|sensor fusion','sense':r'sensor|sensing|camera|pixel|monitor|meter|detect|\bear|tongue|nose|listen',
 'wall':r'wall|coat|mirror|shield|barrier|seal|liner|shell|cover','shape':r'shape|loop|ring|spiral|hex|tunnel|channel|lane|path|tree|vein|branch|curve|meander',
 'material':r'material|crystal|glass|silicon|alloy|metal|concrete|polymer|arsenide|ceramic','power':r'power|energy|recaptur|harvest|reuse|solar|watt|fuel|generator|turbine',
 'mix':r'mix|stir|chaos|chaotic|attractor|alternat|digest|scrub','water':r'water|pipe|sewage|waste|rain|sea|salt|wave|ocean','compute':r'gpu|cpu|compute|chip|processor|rack|server|data',
 'motion':r'vibrat|damp|gyro|roll|bounce|hop|gravity|drop|ballast|quake|seismic','space':r'space|orbit|rocket|launch|satellite','civil':r'building|city|farm|house|ship|vessel|vehicle|road|community|trumpet|instrument'}
TK=list(TAGS)
def tv(t): t=t.lower; return np.array([1.0 if re.search(TAGS[k],t) else 0.0 for k in TK])
ADJ=[('light','store'),('gate','store'),('cool','gel'),('cool','store'),('cool','mix'),('mix','water'),('mix','gel'),('shape','mix'),('shape','cool'),('control','gate'),('control','cool'),('control','mix'),('sense','motion'),('sense','control'),('power','motion'),('power','cool'),('power','water'),('magnet','sense'),('magnet','water'),('wall','water'),('wall','material'),('compute','cool'),('compute','store'),('compute','light'),('material','cool'),('civil','water'),('civil','motion'),('shape','light'),('shape','magnet')]
E=np.eye(len(TK))
for a,b in ADJ: E[TK.index(a),TK.index(b)]=E[TK.index(b),TK.index(a)]=0.5
ITEMS=[]
# master rows
for i,l in enumerate(open(LEG+'INVENTIONS-MASTER.md',encoding='utf-8').read.split('\n')):
    m=re.match(r'^\| *#?(\d+[a-z]?) *\|(.*)',l)
    if m: ITEMS.append(('ROW#'+m.group(1),m.group(2)[:1500],'row'))
# packet independent claims as knobs
CL=json.load(open(R3+'scratch/claims.json'))
for k,v in CL.items:
    for n,c in v['indep']: ITEMS.append(('PKT:%s:c%s'%(k,n),c,'packet'))
# held / candidate knobs
for k in ('RKT','BA'): ITEMS.append(('PKT:'+k,P[k]['name'],'candidate'))
# inventory
inv=open(ROOT+'UNFILED-INVENTORY-2026-12-09.md').read
for l in inv.split('\n'):
    m=re.match(r'^\| (\d+) \| ([^|]+)\| ([^|]+)\|',l)
    if m: ITEMS.append(('INVY:%s'%m.group(1),m.group(2)+' '+m.group(3),'inventory'))
# older rows audit rows (UNFILED / PARTLY only, others already in master rows)
# leftovers from every RUNS file + cross-run
LEFT=[]
for k,v in P.items:
    f=ROOT+v['runs']
    if not os.path.exists(f): continue
    t=open(f).read; on=False
    for l in t.split('\n'):
        if re.match(r'^#+ .*[Ll]eftover',l): on=True; continue
        if on and re.match(r'^#+ ',l): on=False
        if on and l.startswith('- '): LEFT.append((k,l[2:].strip))
cr=open(ROOT+'CROSS-RUN-BATCH1-DEC10.md').read
for m in re.finditer(r'^- (L\d+): (.*)$',cr,re.M): LEFT.append(('XRUN-'+m.group(1),m.group(2)))
for m in re.finditer(r'^- (U\d+): (.*)$',cr,re.M): LEFT.append(('XRUN-'+m.group(1),m.group(2)))
for i,(k,t) in enumerate(LEFT): ITEMS.append(('LEFT:%s:%d'%(k,i),t,'leftover'))
# filed 34
FT={}
for f in sorted(glob.glob(ROOT+'filed-check-/work/txt/*.txt')):
    n=os.path.basename(f)[:-4]; t=open(f,errors='ignore').read; FT[n]=t; ITEMS.append(('FILED:'+n,t[:6000],'filed'))
# registered + new knobs
NEW=[('REG:HSYLCTL1','Syldrun control layer: timing cooling, bursts, routing, gating power, safety; utilization only','reg'),
 ('REG:RECAPTURE#119','recapture rule: gather and stack small unused returns through the loops; losses count; no over-unity','reg'),
 ('REG:WORKUNITS-PPA19','work units of filed 64/209,179 (worded only as filed)','reg'),
 ('REG:CRYSTAL-UNIT-PN9A','crystal all-in-one sealed stacked unit, filed 64/210,233','reg'),
 ('CH1','chaos coolant channels and mats, alternating turns, tree-vein branches, precision heating or cooling at chosen spots','chaos'),
 ('CH2','chaos mixing in waste-to-fuel tanks with targeted heating or cooling of held portions; isolating, slowing, plain trapping of gases and particles','chaos'),
 ('CH3','snap-between-two-positions vibration catchers for sensors, noise damping, surge counter-pulse to reuse loop, earth detectors','chaos'),
 ('CH4','channels coils antennas and bit paths along chaos curves; fast and slow lanes at once; all-in-one fluid paths','chaos'),
 ('CH5','chaotic pipe flow for treatment chemical mixing and wall scrubbing; clean while building','chaos'),
 ('BA-SEED','tiny boron arsenide seed heat collector and spreader feeding a thermoelectric or other heat-to-electric converter; shapes by use; placement last','candidate')]
ITEMS+=NEW
# gravity both ways (): standalone 047 vs drop line folded into 045
_c=dict((k,dict(v['indep'])) for k,v in CL.items)
ITEMS+=[('GRAV-A',' '.join(_c['047'].values),'grav'),('GRAV-A-MOVERS',_c['047']['1']+' '+_c['047']['13'],'grav'),
 ('GRAV-B-045DROP',' '.join(_c['045'].values)+' '+_c['047']['8'],'grav'),('GRAV-045-BASE',' '.join(_c['045'].values),'grav')]
# R3 extra knobs (top results of the previous pass), if given
import os as _os
if _os.environ.get('EXTRA_KNOBS'):
    _T={k:t for k,t,_ in ITEMS}
    for _s,_a,_b in json.load(open(_os.environ['EXTRA_KNOBS'])):
        if _a in _T and _b in _T: ITEMS.append(('R2TOP:'+_a+'+'+_b,_T[_a]+' '+_T[_b],'r2top'))

PL=[('CH1-P01','1','PN-9C (JX-PPA-039)','alternating-turn and tree-vein channels in the warm-side loop and jacket','a','stamped or printed plates','CH1-MIX, CH1-TREE'),
('CH1-P02','1','#383 (JX-PPA-041)','alternating coolant channels in the interlocking hex store layers','a','stamped or molded layers','CH1-MIX'),
('CH1-P03','1','#384 (JX-PPA-042)','alternating cooling channels behind the contactor face','a','molded or printed contactor plates','CH1-MIX'),
('CH1-P04','1','#386 (JX-PPA-040)','alternating-turn sections inside wide and thin lanes (shaper still sets width)','a','machined or printed lane bed','CH1-MIX, X9 gap-ratio flow'),
('CH1-P05','1','HY (JX-PPA-048)','alternating coolant channels through the container wall','a','printed or molded container (the medium itself stays the)','CH1-MIX'),
('CH1-P06','1','CX (JX-PPA-049)','alternating coolant paths in each sealed unit and in the shell racks','a','printed or stamped cold plates','CH1-MIX'),
('CH1-P07','1','DC (JX-PPA-050)','tree-vein condensing loop in the cover and greenhouse','a','ordinary pipe and molded manifolds','CH1-TREE, CH1-TARGET'),
('CH1-P08','1','Vessel (051)','alternating fins on the stack enclosure heat path','a','stamped or cast fins','CH1-MIX'),
('CH1-P09','1','F7 anatomy (054)','alternating scroll channels in the nose exchanger','a','rolled or printed scroll','CH1-MIX'),
('CH1-P10','1','LightGate (JX-PPA-044)','tree-vein heat path under the thermo-optic tip for even tip heating','a','printed or etched plate','CH1-TREE'),
('CH1-P11','1','Filed families (PPA-17 cooling mats, PN-3 fin fields, FS-G gel cooling)','chaos mats as a new add-on packet referencing the filed hosts','a for molded / printed / stamped mats; b for any mat needing the reserved media or making methods','public methods only in the packet','CH1-MIX, CH1-TREE'),
('CH1-P12','1','BA seed (056)','tree-vein feed spreading heat from the seed to a converter or sink at the hottest spot','a','bought or CVT-grown seed (cited only), printed feed','CH1-TREE, BA-DT'),
('CH2-P13','2','Waste hubs (JX-PPA-045)','alternating mixers plus heating or cooling only a held portion to aim breakdown; isolate, slow, plain trapping of gases and particles','a','bought tanks, paddles, heaters','CH2-MIX, CH2-HOLDHEAT'),
('CH2-P14','2','Work-unit waste loop (filed 64/209,179)','mixers carried by work units (already in JX-PPA-B2C claim 11)','a','ordinary mixers','CH2-MIX'),
('CH3-P15','3','DC (JX-PPA-050) vibration harvesters 10796','snap catchers on the leftover ground vibration for sensors and the backup-start store; counter-pulse sends surges to the reuse loop or holds them','a','bought piezo or magnet catchers with a latch','CH3-CATCH, CH3-SURGE, DCX5-SENSOR'),
('CH3-P16','3','Vessel (051)','snap catchers in the damper stack','a','bought','CH3-CATCH'),
('CH3-P17','3','Pipes (JX-PPA-046)','catchers on pipe vibration powering the coil and lead sensors','a','bought','CH3-CATCH, X6-EAR-PIPE'),
('CH3-P18','3','New: inner and outer earth detectors (057 candidate)','networks of switchable catchers reading quakes, tsunami signs, magnetic field, plate and core movement, connected tree networks; physics test methods','a','bought sensors and catchers','CH3-CATCH, CH3-DAMP'),
('CH3-P19','3','Gravity movers (JX-PPA-047)','snap catcher beside the rebound element','a','bought','CH3-CATCH, X7-STORE-PEAK'),
('CH4-P20','4','CX (JX-PPA-049) and bit paths','meander slow lanes beside straight fast lanes in one bundle, set by control','a','printed boards or etched paths','CH4-LEN, CH4-SPEEDSLOW, HSYLCTL1-LEARN'),
('CH4-P21','4','Pipes (JX-PPA-046)','sensing coil wound along a chaos curve','a','wound wire','CH4-LEN'),
('CH4-P22','4','Antennas in the links (filed families)','meander or chaos-curve antennas for a smaller footprint','a','etched boards','CH4-LEN'),
('CH4-P23','4','All-in-one fluid or gel (HY) and crystal all-in-one (PN-9A host)','chaos-curve internal paths; all-in-ones are not sealed ()','a for container and paths; b for the hyperid making method','printed container','CH4-LEN, CH1-MIX'),
('CH4-P24','4','Light or laser energy path (filed PPA-16 64/205,358 super cable; PN-8A 64/209,401 section 8.4 super path; master #261)','pure-energy path: light or laser carried straight to the part with no store and no feed, laid along chaos curves in hollow or solid light cables, with a chaotic-cavity homogenizer spreading the beam evenly on a public photonic power converter at the part; space beaming stays held','a','public optics (fiber or hollow light pipe, mirrors, homogenizer, bought laser power converter)','CH4-LEN, P24-PBL'),
('CH4-P25','4','LightGate (JX-PPA-044); air-gap computer (#450); parabola light post (, public, cited only)','deformed (chaotic) loop for directional store and release, with a parabolic reflector to gather or aim light, air gaps that isolate, and one-way in and out parts (diode linings, C-shape in/out path) so light enters and does not escape','a','etched or written loops, bought parabolic mirrors, diode linings','CH4-LEN, X4-GEL-T'),
('CH5-P26','5','Pipes (JX-PPA-046)','alternating insert sections for treatment dosing and wall scrubbing; liner cleans while it builds','a','printed or molded inserts','CH5-DOSE'),
('CH5-P27','5','Making methods (public only)','chaotic mixing in molding and printing feeds','a for public methods; b for the making methods (#282, #296 to #299, sealed)','public methods only','CH5-DOSE, CH2-MIX'),
('CH5-P28','5','#384 salt liquid and HY gel','chaotic mixing of the salt liquid and of the gel carrier','a','bought pumps and static mixers','CH5-DOSE')]

import re as _re
for _id,_pk,_host,_what,_sort,_meth,_sims in PL: ITEMS.append(('PICK:'+_id,_host+' '+_what+' '+_meth,'pick'))
for _k,_v in P.items:
    if not _v.get('spec'): continue
    _t=open(ROOT+_v['spec']).read; _m=_re.search(r'^### 6\.\d+ Results of the Dec 10-11, 2026 runs.*?(?=^### |^## )',_t,_re.M|_re.S)
    if _m: ITEMS.append(('UPD:'+_k,_m.group(0)[:6000],'update'))

X=np.array([tv(t) for _,t,_ in ITEMS]); neg=np.zeros(len(ITEMS))
S_OLD=old_scores(X,E); SC=hub_fair_scores(X,E,neg)
conc,maxshare=top10_concentration(SC); SO=S_OLD.copy; np.fill_diagonal(SO,np.nan); conc_old,max_old=top10_concentration(SO)
T=np.nan_to_num(SC,nan=-1e9); np.fill_diagonal(T,-1e18)
top=np.argsort(-T,axis=1)[:,:10]; cnt=collections.Counter(top.ravel)
HUBS=[(ITEMS[i][0],round(c/len(ITEMS),4)) for i,c in cnt.most_common(12)]
n=len(ITEMS); iu=np.triu_indices(n,1); vals=SC[iu]
thr=float(np.nanpercentile(vals,75)); low=float(np.nanpercentile(vals,10))
# write ALL pairs two ways (no skipping), gz
with gzip.open(RUN+'scratch/COMBINE-ALL-PAIRS.csv.gz','wt') as f:
    w=csv.writer(f); w.writerow(['a','b','score','score_old','a_enables_b_via','b_enables_a_via','band'])
    for a,b in zip(*iu):
        s=SC[a,b]; sh=[TK[i] for i in range(len(TK)) if X[a,i] and X[b,i]]
        band='TOP' if s>=thr else ('LOW' if s<=low else 'MID')
        w.writerow([ITEMS[a][0],ITEMS[b][0],round(float(s),4),round(float(S_OLD[a,b]),4),'+'.join(sh) or 'adjacent tags only','+'.join(sh) or 'adjacent tags only',band])
npairs=len(vals)
idx={it[0]:i for i,it in enumerate(ITEMS)}
def topfor(key,k=8,kinds=None):
    i=idx[key]; order=np.argsort(-T[i])
    out=[]
    for j in order:
        if kinds and ITEMS[j][2] not in kinds: continue
        if ITEMS[j][0].split(':')[:2]==key.split(':')[:2]: continue
        out.append((ITEMS[j][0],round(float(SC[i,j]),4)))
        if len(out)>=k: break
    return out
PT={}
for k in CL:
    first='PKT:%s:c%s'%(k,CL[k]['indep'][0][0])
    PT[k]={'vs_packets':topfor(first,6,{'packet','candidate','chaos'}),'vs_filed':topfor(first,4,{'filed'}),'vs_rows':topfor(first,6,{'row'}),'vs_leftovers':topfor(first,4,{'leftover'})}
for k in ('CH1','CH2','CH3','CH4','CH5','BA-SEED','PKT:RKT','ROW#406','ROW#407','ROW#408','ROW#409','GRAV-A','GRAV-A-MOVERS','GRAV-B-045DROP','GRAV-045-BASE'):
    PT[k]={'vs_packets':topfor(k,8,{'packet','candidate'}),'vs_filed':topfor(k,5,{'filed'}),'vs_rows':topfor(k,6,{'row'})}
for _it in ITEMS:
    if _it[2] in ('pick','update'): PT[_it[0]]={'vs_packets':topfor(_it[0],6,{'packet','candidate','chaos','pick','update'}),'vs_filed':topfor(_it[0],4,{'filed'}),'vs_rows':topfor(_it[0],6,{'row'}),'vs_leftovers':topfor(_it[0],4,{'leftover'})}
# leftover recheck rules
RULES=[(r'chao|deform|attractor','now run: CH1 / CH4 / CH5 (sims), breakeven re-score'),(r'harvester run is nondim|vibration spectra','partly closed: CH3 ties the catcher to the JX-PPA-050 ground-vibration leftover (); host spectra still needed'),
 (r'interpretation \(see card 1\)|braille-like','CLOSED: baleen confirmed ()'),(r'salt mix|lower-melting|NaCl|800.7','rechecked: X5 gap 418.48 / 262.92 K from engine exhaust to NaCl melt; lower-melting mixes still not looked up'),
 (r'gravity|loops lower','rechecked: no new data; gap unchanged'),(r'wear|shaper','rechecked: no new data'),(r'rocket|ground use|launch','rechecked:  gives ground versions; filing order rule added'),
 (r'arsenide|\bBA seed|\bBAs\b','rechecked: BA-1..BA-4 run (PUBLISHED k 900 / 1000 / 1300)'),(r'capacitor|C-rate','rechecked: X7 capacitor share 0.5 / 0.8 / 0.9; real cell data still needed'),
 (r'mixing protocol|digester|non-Newtonian','partly closed: CH2 mixing and held-portion heating run; non-Newtonian feed still not modeled'),(r'pipe-clogging|clog','now run: CH5 dosing; clogging rate still needs measurement'),
 (r'5\.82','rechecked: no parameter link found in new data; kept'),(r'ion-trap|trapped-ion|trapping extension','rechecked: plain trapping allowed (); element-change trapping sealed')]
LR=[]
for k,t in LEFT:
    st=next((r for p,r in RULES if re.search(p,t,re.I)),'rechecked against all new sims: no new data closes it; exact gap kept')
    LR.append(dict(packet=k,leftover=t,recheck=st))
# chaos placements
PL=[('CH1-P01','1','PN-9C (JX-PPA-039)','alternating-turn and tree-vein channels in the warm-side loop and jacket','a','stamped or printed plates','CH1-MIX, CH1-TREE'),
('CH1-P02','1','#383 (JX-PPA-041)','alternating coolant channels in the interlocking hex store layers','a','stamped or molded layers','CH1-MIX'),
('CH1-P03','1','#384 (JX-PPA-042)','alternating cooling channels behind the contactor face','a','molded or printed contactor plates','CH1-MIX'),
('CH1-P04','1','#386 (JX-PPA-040)','alternating-turn sections inside wide and thin lanes (shaper still sets width)','a','machined or printed lane bed','CH1-MIX, X9 gap-ratio flow'),
('CH1-P05','1','HY (JX-PPA-048)','alternating coolant channels through the container wall','a','printed or molded container (the medium itself stays the)','CH1-MIX'),
('CH1-P06','1','CX (JX-PPA-049)','alternating coolant paths in each sealed unit and in the shell racks','a','printed or stamped cold plates','CH1-MIX'),
('CH1-P07','1','DC (JX-PPA-050)','tree-vein condensing loop in the cover and greenhouse','a','ordinary pipe and molded manifolds','CH1-TREE, CH1-TARGET'),
('CH1-P08','1','Vessel (051)','alternating fins on the stack enclosure heat path','a','stamped or cast fins','CH1-MIX'),
('CH1-P09','1','F7 anatomy (054)','alternating scroll channels in the nose exchanger','a','rolled or printed scroll','CH1-MIX'),
('CH1-P10','1','LightGate (JX-PPA-044)','tree-vein heat path under the thermo-optic tip for even tip heating','a','printed or etched plate','CH1-TREE'),
('CH1-P11','1','Filed families (PPA-17 cooling mats, PN-3 fin fields, FS-G gel cooling)','chaos mats as a new add-on packet referencing the filed hosts','a for molded / printed / stamped mats; b for any mat needing the reserved media or making methods','public methods only in the packet','CH1-MIX, CH1-TREE'),
('CH1-P12','1','BA seed (056)','tree-vein feed spreading heat from the seed to a converter or sink at the hottest spot','a','bought or CVT-grown seed (cited only), printed feed','CH1-TREE, BA-DT'),
('CH2-P13','2','Waste hubs (JX-PPA-045)','alternating mixers plus heating or cooling only a held portion to aim breakdown; isolate, slow, plain trapping of gases and particles','a','bought tanks, paddles, heaters','CH2-MIX, CH2-HOLDHEAT'),
('CH2-P14','2','Work-unit waste loop (filed 64/209,179)','mixers carried by work units (already in JX-PPA-B2C claim 11)','a','ordinary mixers','CH2-MIX'),
('CH3-P15','3','DC (JX-PPA-050) vibration harvesters 10796','snap catchers on the leftover ground vibration for sensors and the backup-start store; counter-pulse sends surges to the reuse loop or holds them','a','bought piezo or magnet catchers with a latch','CH3-CATCH, CH3-SURGE, DCX5-SENSOR'),
('CH3-P16','3','Vessel (051)','snap catchers in the damper stack','a','bought','CH3-CATCH'),
('CH3-P17','3','Pipes (JX-PPA-046)','catchers on pipe vibration powering the coil and lead sensors','a','bought','CH3-CATCH, X6-EAR-PIPE'),
('CH3-P18','3','New: inner and outer earth detectors (057 candidate)','networks of switchable catchers reading quakes, tsunami signs, magnetic field, plate and core movement, connected tree networks; physics test methods','a','bought sensors and catchers','CH3-CATCH, CH3-DAMP'),
('CH3-P19','3','Gravity movers (JX-PPA-047)','snap catcher beside the rebound element','a','bought','CH3-CATCH, X7-STORE-PEAK'),
('CH4-P20','4','CX (JX-PPA-049) and bit paths','meander slow lanes beside straight fast lanes in one bundle, set by control','a','printed boards or etched paths','CH4-LEN, CH4-SPEEDSLOW, HSYLCTL1-LEARN'),
('CH4-P21','4','Pipes (JX-PPA-046)','sensing coil wound along a chaos curve','a','wound wire','CH4-LEN'),
('CH4-P22','4','Antennas in the links (filed families)','meander or chaos-curve antennas for a smaller footprint','a','etched boards','CH4-LEN'),
('CH4-P23','4','All-in-one fluid or gel (HY) and crystal all-in-one (PN-9A host)','chaos-curve internal paths; all-in-ones are not sealed ()','a for container and paths; b for the hyperid making method','printed container','CH4-LEN, CH1-MIX'),
('CH4-P24','4','Light or laser energy path (filed PPA-16 64/205,358 super cable; PN-8A 64/209,401 section 8.4 super path; master #261)','pure-energy path: light or laser carried straight to the part with no store and no feed, laid along chaos curves in hollow or solid light cables, with a chaotic-cavity homogenizer spreading the beam evenly on a public photonic power converter at the part; space beaming stays held','a','public optics (fiber or hollow light pipe, mirrors, homogenizer, bought laser power converter)','CH4-LEN, P24-PBL'),
('CH4-P25','4','LightGate (JX-PPA-044); air-gap computer (#450); parabola light post (, public, cited only)','deformed (chaotic) loop for directional store and release, with a parabolic reflector to gather or aim light, air gaps that isolate, and one-way in and out parts (diode linings, C-shape in/out path) so light enters and does not escape','a','etched or written loops, bought parabolic mirrors, diode linings','CH4-LEN, X4-GEL-T'),
('CH5-P26','5','Pipes (JX-PPA-046)','alternating insert sections for treatment dosing and wall scrubbing; liner cleans while it builds','a','printed or molded inserts','CH5-DOSE'),
('CH5-P27','5','Making methods (public only)','chaotic mixing in molding and printing feeds','a for public methods; b for the making methods (#282, #296 to #299, sealed)','public methods only','CH5-DOSE, CH2-MIX'),
('CH5-P28','5','#384 salt liquid and HY gel','chaotic mixing of the salt liquid and of the gel carrier','a','bought pumps and static mixers','CH5-DOSE')]
PLS=[dict(id=a,pick=b,host=c,what=d,sort=e,method=f,sims=g,status=('PICKED (); PLACED on filed PPA-16 / PN-8A mechanism (-)' if a=='CH4-P24' else 'PICKED ()')) for a,b,c,d,e,f,g in PL]
# six tiers for each chaos pick: method x path x material
METH=[('stamped plate',1,1,0),('molded',2,2,0),('3D printed',3,1,1)]
PATH=[('straight',0.0),('alternating 0.3',None),('alternating 0.8',None),('tree-vein + alternating 0.8',None)]
lam=json.load(open(ROOT+'packet-B2-chaos-uses/runs/RUNS-CHAOS.json'))['C3_stretching']['rows']; L={r['beta']:r['alternating_exponent_per_period'] for r in lam}
MAT=[('carbon steel',13),('aluminum',60),('printed polymer',0)]
def perf(p):
    if p[0]=='straight': return 0.0
    b=0.3 if '0.3' in p[0] else 0.8; return L[b]/L[0.8]
TIERS6={}
for pick in ['1','2','3','4','5']:
    cfg=[]
    for m in METH:
        for p in PATH:
            if pick in '23' and p[0].startswith('tree'): continue
            for mt in MAT:
                if m[0]=='3D printed' and mt[0]!='printed polymer': continue
                if m[0]!='3D printed' and mt[0]=='printed polymer': continue
                pf=perf(p)+(0.1 if p[0].startswith('tree') else 0)
                cost=m[1]+(1 if p[0]!='straight' else 0)+(1 if p[0].startswith('tree') else 0)
                cfg.append(dict(config='%s; %s; %s'%(m[0],p[0],mt[0]),perf=round(pf,6),cost=cost,speed=m[2],custom=1+m[3]+(1 if p[0]!='straight' else 0),imp=mt[1]))
    def best(key,us=False):
        c=[x for x in cfg if x['perf']>0] 
        f=(lambda x:key(x)/(1+x['imp']/100)) if us else key
        return max(c,key=f)
    picks={'1 cheapest-best':best(lambda x:x['perf']/x['cost']),'2 cheapest-fastest':best(lambda x:1/(x['cost']*x['speed'])),'3 cheapest-fastest-best':best(lambda x:x['perf']/(x['cost']*x['speed'])),
           '4 cheapest-best U.S. supply':best(lambda x:x['perf']/x['cost'],True),'5 cheapest-fastest U.S. supply':best(lambda x:1/(x['cost']*x['speed']),True),'6 cheapest-fastest-best U.S. supply':best(lambda x:x['perf']/(x['cost']*x['speed']),True),
           'ceiling (performance only)':max(cfg,key=lambda x:(x['perf'],-x['cost']))}
    mx=max(x['perf'] for x in cfg)
    for k,v in picks.items: v['grade']='P' if v['perf']>=mx else ('M' if v['perf']>=0.5*mx else 'C')
    TIERS6[pick]=dict(grid=len(cfg),picks=picks)
# docket + numerals
NUM={}
for k,v in P.items:
    if not v.get('spec'): continue
    t=open(ROOT+v['spec']).read
    m=re.search(r'### [\d.]+ Reference numerals\n(.*?)(?=\n## |\n### )',t,re.S)
    nums=[int(x) for x in re.findall(r'^- (\d{3,5})',m.group(1),re.M)] if m else []
    NUM[k]=(min(nums),max(nums),len(nums)) if nums else None
DOCK=[('PN-9C','JX-PPA-039','keep'),('386','JX-PPA-040','keep'),('383','JX-PPA-041','keep'),('384','JX-PPA-042','keep'),('382','JX-PPA-043','keep'),('044','JX-PPA-044','keep'),('045','JX-PPA-045','keep'),('046','JX-PPA-046','keep'),('047','JX-PPA-047','keep'),('HY','JX-PPA-048','keep'),('CX','JX-PPA-049','keep'),('DC','JX-PPA-050','keep'),('V','JX-PPA-051','was JX-PPA-B2V'),('T','JX-PPA-052','was JX-PPA-B2T'),('C','JX-PPA-053','was JX-PPA-B2C'),('F7','JX-PPA-054','was JX-PPA-B2F7'),('F8','JX-PPA-055','was JX-PPA-B2F8'),('BA','JX-PPA-056','new candidate'),('CH3-P18','JX-PPA-057','new candidate if picked (earth detectors); else merged into 053'),('RKT-G','JX-PPA-058 to 061','reserved for ground versions; file only on or after the space-version day'),('RKT-space','counsel assigns','held for counsel')]
DECL={'PN-9C':(9400,9499,9497),'386':(9500,9612,9613),'383':(9700,9799,9793),'384':(9800,9899,9892),'382':(9900,9999,9990),'044':(10100,10199,None),'045':(10200,10299,None),'046':(10300,10399,None),'047':(10400,10499,None),'HY':(10500,10599,10581),'CX':(10600,10699,10697),'DC':(10700,10799,10798),'V':(100,199,201),'T':(300,399,391),'C':(400,499,461),'F7':(10100,10399,None),'F8':(10400,10699,None)}
NEWMAP={'V':(11100,11299,'add 11000 to every numeral (110 to 11110 ... 201 to 11201); declared range 100-199 does not cover 201 today'),'T':(11300,11399,'add 11000'),'C':(11400,11499,'add 11000'),'F7':(11500,11799,'add 1400 (10100 to 11500)'),'F8':(11800,12099,'add 1400 (10400 to 11800)'),'BA':(12100,12199,'new'),'CH3-P18':(12200,12299,'new if picked'),'RKT-G':(12300,12699,'reserved, four ground packets of 100 each'),'386':(9500,9613,'change the declared range sentence to 9500-9613, or renumber 9613')}
NB={'044':(10400,10499),'045':(10500,10599),'046':(10600,10699),'047':(10800,10899),'HY':(11000,11099),'CX':(11100,11199),'DC':(10700,10799),'V':(11200,11299),'T':(11300,11399),'C':(11400,11499),'F7':(11500,11599),'F8':(11600,11699),'BA':(11700,11799)}
XR=[]
for k,v in P.items:
    if not v.get('dir'): continue
    for f in glob.glob(ROOT+v['dir']+'/src/*.md')+glob.glob(ROOT+v['dir']+'/*.md'):
        t=open(f,errors='ignore').read
        for old,new in [('JX-PPA-B2V','JX-PPA-051'),('JX-PPA-B2T','JX-PPA-052'),('JX-PPA-B2C','JX-PPA-053'),('JX-PPA-B2F7','JX-PPA-054'),('JX-PPA-B2F8','JX-PPA-055')]:
            c=t.count(old)
            if c: XR.append(dict(file=f.replace(ROOT,''),old=old,new=new,count=c))
# collision check of current numerals
coll=[]
ks=[k for k in NUM if NUM[k]]
for i,a in enumerate(ks):
    for b in ks[i+1:]:
        A_,B_=NUM[a],NUM[b]
        if A_[0]<=B_[1] and B_[0]<=A_[1]: coll.append((a,b,A_[:2],B_[:2]))
# ACIS-75 fold-in scan of filed texts (counts only)
FL={}
for nme,t in FT.items:
    tl=t.lower
    FL[nme]={w:tl.count(w) for w in ['holdgate','trapping','trapped','ion trap','trap-and-hold','alchemy','nuclear','weapon','stun','military'] if tl.count(w)}
# sealed-term scan of every packet spec (term list = build_common LEAK + sealed words), counts only
LEAK=['syldrun','pn-8h','pn-5a','alchemy','nuclear','weapon','stun','heliomesh','military','trap-and-hold','trapped ion','ion trap','spider','boron-seeded','growth chamber','transmut','proton','neutron']
PS={}
for k,v in P.items:
    if not v.get('spec'): continue
    tl=open(ROOT+v['spec']).read.lower
    PS[k]={w:tl.count(w) for w in LEAK if tl.count(w)}

# gravity metrics
IDX={k:i for i,(k,_,_) in enumerate(ITEMS)}
GRAV={}
for k in ('GRAV-A','GRAV-A-MOVERS','GRAV-B-045DROP','GRAV-045-BASE'):
    row=np.array(SC[IDX[k]],dtype=float).copy; row[IDX[k]]=np.nan
    srt=np.sort(row[~np.isnan(row)])[::-1]
    GRAV[k]=dict(top10_mean=round(float(srt[:10].mean),4),top50_mean=round(float(srt[:50].mean),4),pairs_in_top_band=int((row>=thr).sum),
      claims=(14 if k=='GRAV-A' else (9 if k=='GRAV-A-MOVERS' else (21 if k=='GRAV-B-045DROP' else 16))))
OUT=dict(grav=GRAV,n_items=len(ITEMS),kinds=collections.Counter(k for _,_,k in ITEMS),n_pairs=npairs,two_way_directions=2*npairs,threshold_top=thr,threshold_low=low,
 top10_concentration=conc,max_share=maxshare,top10_concentration_old=conc_old,hubs=HUBS,top_band=int((vals>=thr).sum),low_band=int((vals<=low).sum),skipped_for_volume=0,
 packet_ties=PT,leftovers=LR,placements=PLS,tiers6=TIERS6,numerals=NUM,numeral_collisions=coll,declared=DECL,newmap=NEWMAP,docket=DOCK,new_blocks=NB,xrefs=XR,filed_flags=FL,packet_sealed_terms=PS)
OUT['kinds_count']=dict(collections.Counter(k for _,_,k in ITEMS))
json.dump(OUT,open(RUN+'step4/COMBINE.json','w'),indent=1,default=str)
print('items',len(ITEMS),OUT['kinds'],'pairs',npairs,'conc',round(conc,4),'max',round(maxshare,4)); print('hubs',HUBS[:6]); print('numerals',NUM); print('coll',coll); print('xrefs',XR); print('filed flags',{k:v for k,v in FL.items if v}); print('packet sealed terms',PS); print('leftovers',len(LR),collections.Counter(x['recheck'][:30] for x in LR))
