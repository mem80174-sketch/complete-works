import csv, os, re, json, collections
H=os.path.dirname(os.path.abspath(__file__)); AT=os.path.join(os.path.dirname(H),'all-things')
items=list(csv.DictReader(open(AT+'/ITEMS.csv'))); links=list(csv.DictReader(open(AT+'/LINKS.csv')))
byid={i['id']:i for i in items}
clean=lambda n: re.sub(r'\s*\(#[^)]*\)','',n)
L=collections.defaultdict(set)
for l in links:
    if l['item']=='043': L[l['partner']].add(l['link_type'])
    if l['partner']=='043': L[l['item']].add(l['link_type'])
P=json.load(open(H+'/raw/partners.json'))
M={
'001':'HoldGate store and release at clog points','002':'cone intake concentration limit','003':'golden timing across signal lanes',
'006':'control layer learning to hold the cavity lock','008':'color channels sharing probe light','011':'crystal unit reconstruction rate',
'013':'temperature stability needed for picometer readout','014':'HyperID as trigger and measurer','015':'standalone HyperID heat and drift',
'016':'GEM as a vibration damping layer','017':'crystal hyperlink stack reconstruction rate','018':'LightGate catch and refire',
'019':'split reference readout in the air-gap entry','020':'chaos cooling drift','021':'split cell limit at bench temperature',
'023':'boron arsenide thermal gradient','026':'three or more eyes and change-only recording','027':'carry for accumulated readings',
'029':'golden banking','035':'4 K coating noise','036':'trapped ion force sensing','037':'photonic squeezing','038':'ion device force sensing',
'039':'golden fan spacing','040':'golden branch delays in the display','041':'golden fan spacing on the floating console','042':'levitation removes suspension noise',
'044':'long and short split path','045':'prism face spacer stray light','046':'Syldrun control layer learning curve','047':'runtime speedup on reconstruction',
'048':'hybrid runtime on reconstruction','052':'four-way sensing fusion','055':'golden integrity check predictability','057':'keyed chaotic admission',
'076':'split-path cancellation in the Dataplex','079':'pipe cancellation pairs','080':'dual-path sensing in the earth detector network',
'084':'cancellation in noise walls','088':'gyro stabilization isolation','089':'golden wave row spacing','092':'wave rows for the submarine-ship',
'093':'wave rows at the barge tunnel','094':'wave rows for the cargo hull','095':'vibration mount isolation','096':'tsunami half wavelength',
'103':'engine vibration isolation needed','104':'ground engine vibration isolation needed','111':'capacitor smoothing of supply ripple','114':'golden ovoid furnace shape','122':'ceramic chip expansion',
'123':'ceramic frame expansion','128':'golden timing for holo traps','131':'anatomy sensing fusion','142':'fading capsule timing','145':'old-TV cathode ray spot',
'N4':'quantum chain link signaling','LEVER-REUSE':'light recycling input saving'}
assert set(M)==set(P), set(M)^set(P)
OW={
'004':'edge storage for recorded channels','005':'rack frame stiffness','007':'sealed enclosure for vacuum optics','009':'equal-length clock spokes',
'010':'super cable supply noise','012':'memory for recorded data','022':'self-refilling lanes for data flow','024':'shared memory for reconstruction',
'025':'potted core heat','028':'overflow lane for bursts','030':'3D hub routing','031':'underlane rounding','032':'number scaling in reconstruction',
'033':'root and vein spreading','034':'interconnect to the recorder','049':'security fallback on the recorder','050':'crystal wrap shielding',
'051':'undo for recorded runs','053':'backup containers for data','054':'vault bridge','056':'learning observer on sensor streams','058':'safety firmware',
'060':'factory making of probe parts','070':'lightweight frame','077':'salt cooling for thermal stability','081':'dome enclosure','086':'civilian twins in the same filing part',
'090':'inner gyro stabilization','098':'see-through relay','100':'HelioMesh sensing network','102':'engine feed timing','104':'ground engine power',
'112':'interlocking frame','116':'super-battery supply','119':'golden braid rebar','120':'transformer supply noise','124':'radiation shielding for high energy beams',
'125':'new mats in the frame','126':'fuel cell supply','130':'medical scan imaging','134':'low light sensing','135':'synthetic brain reconstruction',
'141':'small improvements catalog','143':'building and vehicle add-ons','144':'short idea lists','185':'periodic table as a display of findings',
'063':'spider add-on tools','073':'manufacturing of parts','083':'tube track','085':'water tunnel sensing','087':'hazmat sensing','099':'gravity movers',
'132':'armor sensing','136':'photosynthesis link to farms','N6':'floating droplet','106':'nozzle material','071':'water system sensing','072':'solar power',
'078':'waste energy supply','091':'sea-salt processing','097':'storm barrier waves','101':'sun ring','105':'catcher','107':'spacecraft pods','108':'drop pods',
'109':'space routing','110':'mission plans','113':'coal refining','115':'mineral refining','117':'wheel hub','118':'car shaping','121':'oil refining',
'129':'elder care','133':'oxygen kits','061':'carrier robot','062':'space robot','064':'space robots','065':'grappler','066':'construction','067':'concrete',
'068':'habitat','069':'ice module','074':'steam heating','075':'water retrofits','082':'city plan','N1':'movie app','N3':'weapon name only'}
OUT={
'061':'large carrier robot has no bench sensing role','062':'space robot has no bench sensing role','064':'space robots have no bench sensing role',
'065':'spacecraft grappler arms','066':'construction machinery','067':'concrete forming','068':'space habitat','069':'ice building module',
'074':'building steam heating','075':'building water retrofits','082':'city plan','097':'storm barrier at weather scale','101':'orbital sun ring',
'105':'rocket catcher','107':'spacecraft pods','108':'drop pods','109':'orbital waste routing','110':'mission plans','113':'coal refining plant',
'115':'mineral refining plant','117':'wheel hub','118':'car body shaping','121':'oil refining plant','129':'elder care service','133':'oxygen kits',
'N1':'movie app','N3':'weapon item kept as a name only','091':'sea-salt processing','071':'water supply system','072':'solar space system',
'078':'waste processing plant','106':'rocket nozzle','083':'tube track transport','073':'space manufacturing','063':'robot tool add-ons','136':'farming'}
PM={'059':'keyed golden integrity checks','174':'Mobius timing','183':'mass and other-wave sensing','LEVER-MATS':'coating loss break-even'}
PO={'127':'nuclear plant scale','137':'field fortification','140':'military robot','173':'factory strategy','178':'weapon item kept as a name only','184':'economic models','186':'creature-form combos','187':'space retrieval','181':'craft','176':'fusion plant scale'}
pub=[];prv=[];owed=[];powed=[]
for i in items:
    if i['kind'] not in ('dossier','candidate'): continue
    n=i['id']; nm=clean(i['name']); pv=i['private']=='yes'
    src=', '.join(sorted(L.get(n,[]))) or 'full day-one set'
    linked=L.get(n,set)-{'standing_lever'}
    if n=='043': v='in: self'
    elif pv:
        if n in PM: v='in: modeled, '+PM[n]
        elif n in PO and not linked: v='out: '+PO[n]
        else:
            why=nm+': possible top-tier material or method for the probe'
            v='in: not modeled yet, '+why; powed.append(dict(invention='043',partner=n,direction='both',why_relevant=why,source=src))
    elif n in M: v='in: modeled, '+M[n]
    elif n in OUT and not linked: v='out: '+OUT[n]
    else:
        why=OW[n]; v='in: not modeled yet, '+why; owed.append(dict(invention='043',partner=n,direction='both',why_relevant=why,source=src))
    (prv if pv else pub).append(dict(n=n,title=nm,for_043=v))
pub.append(dict(n='LEVER-REUSE',title='Recapture and reuse loops',for_043='in: modeled, '+M['LEVER-REUSE']))
prv.append(dict(n='LEVER-MATS',title='The materials',for_043='in: modeled, '+PM['LEVER-MATS']))
def w(fn,rows):
    with open(H+'/'+fn,'w',newline='') as f:
        c=csv.DictWriter(f,fieldnames=list(rows[0])); c.writeheader; c.writerows(rows)
w('combination-screen.csv',pub); w('private/combination-screen-private.csv',prv); w('COMBOS-OWED.csv',owed); w('private/COMBOS-OWED-PRIVATE.csv',powed)
w('COMBOS-DONE.csv',[dict(invention='043',invention_name='Probe stack and golden-ratio timing',partner=n,partner_name=clean(byid[n]['name']) if n in byid else n,status='modeled',model='partners.py '+n,note=v) for n,v in M.items])
w('private/COMBOS-DONE-PRIVATE.csv',[dict(invention='043',partner=n,model='private/private_model.py',note=v) for n,v in PM.items])
st={r['n']:r['for_043'] for r in pub+prv}
g=collections.Counter
for i in items:
    if i['kind'] in ('dossier','candidate'): continue
    g[(i['mapped_dossier'] or i['parent'] or 'unmapped',i['kind'],i['private'])]+=1
gr=[];gp=[]
for (p,k,pv),c in sorted(g.items):
    s=st.get(p,'in')
    status='out with parent' if s.startswith('out') else ('modeled in probe.py v4_pullup' if p=='043' else 'owed')
    (gp if pv=='yes' else gr).append(dict(parent=p,parent_name=clean(byid[p]['name']) if p in byid else p,kind=k,count=c,status=status))
w('catalog-and-knob-review.csv',gr); w('private/catalog-and-knob-screen-private.csv',gp)
used={'B10_PRIME_MOBIUS_PACK':'partners.py 029; retest.py chunks','B10_COLLATZ_FOLD':'retest.py chunks','B10_HG_CARRY':'partners.py 027','P7_SYL_CONTROL_LAYER':'partners.py 006',
'B10_TIER2_LASER_PRISM_OPT':'partners.py 008','B10_4MOD_EM_WDM_OPTICAL':'partners.py 052','HOILSHAP26':'partners.py 114','P5_CERAMIC_EDGE_FRAME':'partners.py 123','B11_CERAMIC_THERMAL_FRAME':'partners.py 123'}
lk=[]
for r in csv.DictReader(open(os.path.dirname(H)+'/t05b/later-knobs.csv')):
    d=r['description'].lower
    rel=any(x in d for x in ('golden','fib','chaos','mobius','prime','timing','sens','prism','light','optic','ceramic','cool','thermal','noise','vibr'))
    lk.append(dict(knob=r['knob'],source=r['source'],status='modeled in '+used[r['knob']] if r['knob'] in used else ('owed: optics, sensing, ceramic or timing' if rel else 'owed: not checked for probe use')))
w('private/later-knobs-screen.csv',lk)
print(len(M),len(owed),len(powed),sum(r['for_043'].startswith('out') for r in pub))
