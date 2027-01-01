import csv, os, re, json, collections
H=os.path.dirname(os.path.abspath(__file__)); AT=os.path.join(os.path.dirname(H),'all-things')
items=list(csv.DictReader(open(AT+'/ITEMS.csv'))); links=list(csv.DictReader(open(AT+'/LINKS.csv')))
byid={i['id']:i for i in items}
def clean(n): return re.sub(r'\s*\(#[^)]*\)','',n)
L=collections.defaultdict(set)
for l in links:
    for a,b in ((l['item'],l['partner']),(l['partner'],l['item'])):
        if a in ('039','041'): L[(a,b)].add(l['link_type'])
M39={
'001':'HoldGate change-only memory link saving','006':'predictive fan control at equal peak temperature','008':'own GPU and HBM break-even for 60 fps ray tracing',
'010':'super cable regulator efficiency and controller mini cable','011':'crystal unit in the top-tier core','012':'extra memory stick heat budget',
'013':'liquid fin block with radiator in the console','014':'HyperID modules in the top-tier core','015':'standalone HyperID vessel with vortex in the core',
'016':'GEM carrier in the top-tier core','017':'bridged crystal units follow the crystal result','018':'LightGate stray light recovery on the display',
'020':'chaos cooling enhancement with friction cost','021':'split cell recovery from console heat','023':'boron arsenide spreader resistance',
'024':'shared memory pool bandwidth for tandem','025':'tamper potting heat penalty','026':'change-only streaming to the companion screen',
'034':'copper versus optical hops on the console board','040':'two-sided display and separate cooling','041':'floating version of the hex console',
'042':'fluid levitation support','043':'golden and Fibonacci fan speed spacing','046':'Syldrun control layer fan control','047':'runtime gain on ray tracing',
'048':'hybrid runtime gain on ray tracing','049':'security overhead on frame rate','084':'Helmholtz resonator for fan blade tone',
'095':'textured fins with friction cost','100':'HelioMesh power area for a console','102':'independent dual feed','103':'engine-style coolant channel capacity',
'104':'ground engine generator for off-grid console','111':'battery and capacitor for handheld and ride-through','112':'interlock joint heat resistance',
'116':'super-battery break-even in the handheld','122':'ceramic shell mass and stiffness','123':'ceramic sandwich shell mass','125':'materials applied to the shell',
'126':'fuel cell versus battery for off-grid play','128':'holographic voxel data rate','LEVER-REUSE':'thermoelectric recovery from console heat'}
M41={
'006':'feedforward hover control','010':'super cable feed to the dock','011':'crystal core in the floating top tier','013':'liquid loop inside the floating console',
'014':'HyperID core in the floating top tier','015':'HyperID vessel in the floating core','016':'GEM carrier in the floating core','025':'potting heat on the floating core',
'039':'hex console body floated','040':'flip screen on the floating body','042':'levitation core fluid and field support','046':'Syldrun hover control',
'088':'gyro momentum against accessory torque','095':'textured fins in the floating body','099':'ballast to rebalance accessories','100':'HelioMesh power area',
'102':'dual feed to the dock','103':'coolant channel capacity','104':'ground engine for off-grid dock','111':'capacitor soft-land store',
'116':'super-battery in the dock','122':'ceramic shell mass','123':'sandwich shell mass','125':'materials and non-solid substances in each tier',
'126':'fuel cell for off-grid dock','LEVER-REUSE':'recovery from console heat'}
THIN39={'017':'crystal hyperlink between crystal units was not modeled separately','048':'hybrid GPU runtime was not modeled separately from the Cuda replacement',
'125':'new mats used elsewhere were not modeled beyond the ceramic shell cases','103':'engine coolant channel was only a capacity estimate','047':'Cuda replacement gain was only a typed multiplier',
'049':'security overhead was only a typed share','021':'split cell recovery was only a typed share','102':'dual feed was only the dual DC inlet'}
THIN41={'046':'Syldrun hover control was not modeled separately from feedforward','010':'super cable feed to the dock not modeled','013':'liquid loop mass on the floating body not modeled',
'025':'potting on the floating body not modeled','095':'textured fins on the floating body not modeled','102':'dual feed to the dock not modeled','103':'engine coolant channel not modeled for the dock',
'104':'ground engine for the dock not modeled','116':'super-battery in the dock not modeled','123':'sandwich shell on the floating body not modeled','125':'new mats used elsewhere not modeled for the floating body',
'126':'fuel cell for the dock not modeled','LEVER-REUSE':'heat recovery on the floating body not modeled','011':'crystal core not rerun on the floating body','014':'HyperID core not rerun on the floating body',
'015':'HyperID vessel not rerun on the floating body','016':'GEM carrier not rerun on the floating body'}
for k in THIN39: M39.pop(k)
for k in THIN41: M41.pop(k)
OW={
'002':'cone intake could feed the console power inlet','003':'multi-lane package paths inside the top-tier core','004':'rack-edge storage idea for the console storage plane',
'005':'material regions for the console frame','007':'sealed enclosure for liquid-cooled console tiers','009':'H-tree superlink inside the top-tier core',
'019':'air-gap entry for the offline mode','022':'self-refilling coolant lanes in a liquid console','027':'tensor engine math in the top-tier GPU',
'028':'overflow lanes on the console bus','029':'sandwiched lanes in the top-tier core','030':'X-hub layout in the top-tier core','031':'underlanes in the top-tier core',
'032':'compact number formats for rendering math','033':'roots and Flashpoints in the top-tier core','038':'named alongside the device family; no console role tested yet',
'045':'prism-face spacer in optical links of the top tier','050':'path-cut for the offline switch','051':'undo for console updates','052':'four-way sensing for tamper and pose',
'053':'sealed backup containers for saves','054':'vault bridge for save transfer','055':'security hardware in the console','056':'learning observer on the console network',
'057':'keyed admission for controllers and drone','058':'common control firmware for fans and actuators','060':'spider factory could build console parts',
'076':'Dataplex could host console cloud services','077':'salt cooling for a console heat store','080':'detector network could use the console ground mesh',
'083':'tube track magnetic guidance shares levitation physics','086':'civilian twins card included the relay drone','098':'see-through relay for the console mesh',
'106':'filed in the same bundle as the floating console; shared materials not checked','117':'quick-click hub for controller and dock latches',
'118':'car shaping airflow ideas for the shell','119':'basalt fiber for the shell','120':'Hexformer for the outside supply','124':'shielding kept in the dock only',
'129':'Elder Freedom could use the companion screen and holsters','131':'anatomy sensing in the controller grips','134':'night-vision solar on the relay drone',
'141':'small improvements catalog not yet checked for console parts','142':'device add-on catalog items not yet checked one by one',
'143':'building and vehicle add-ons not yet checked for console parts','144':'short idea lists not yet checked for console parts',
'145':'old-TV mechanisms for the display and legacy converters','185':'periodic table could run as a console app','N6':'floating droplet toy shares levitation ideas',
'070':'lightweight hull construction for the shell','081':'hex capsule geometry for the shell','135':'synthetic brain as a top-tier compute option',
'N4':'quantum chain link has no console role tested yet'}
OUT={
'035':'4 K cooling cannot fit a home console','036':'trapped-ion machine is a lab instrument','037':'photonic quantum computer is a lab instrument',
'044':'musical instrument with no console function','061':'large carrier robot, no console interface','062':'space robot, no console interface',
'063':'spider add-ons are robot tools','064':'space robots, no console interface','065':'grappler arms for spacecraft','066':'construction machinery',
'067':'concrete forming','068':'space habitat','069':'ice building module','071':'water supply system','072':'solar space system','073':'space manufacturing',
'074':'building steam heating','075':'building water retrofits','078':'waste processing plant','079':'pipe protection','082':'city plan','085':'water tunnels',
'087':'hazmat handling','089':'ship wave control','090':'ship stabilization at ship scale','091':'sea-salt processing','092':'submarine hull','093':'underwater barge',
'094':'cargo ship hull','096':'coastal barrier','097':'storm barrier','101':'orbital sun ring','105':'rocket catcher','107':'spacecraft pods','108':'drop pods',
'109':'orbital waste routing','110':'mission plans','113':'coal refining','114':'steel making','115':'mineral refining','121':'oil refining',
'130':'medical scanning','132':'body armor','133':'oxygen kits','136':'farming','N1':'movie app with no console hardware role','N3':'weapon item kept as a name only'}
for k in ('001','008','012','017','018','020','021','023','024','026','034','043','047','048','049','084','112','128'):
    OW.setdefault(k, clean(byid[k]['name'])+': modeled on the hex console, not rerun for the floating body')
OW.setdefault('088','gyro stabilization for the handheld'); OW.setdefault('099','gravity movers for cartridge handling')
POUT={'127':'nuclear plant scale','137':'field fortification scale','138':'antimatter trap is a lab system','140':'military robot','176':'fusion plant scale',
'178':'weapon item kept as a name only','184':'economic models','187':'space retrieval','173':'factory strategy, not hardware','177':'element changing has no console role'}
PMOD={'LEVER-MATS':'break-even conductivity for the materials in the shell','171':'superconducting levitation cooler cost',
'172':'low-cost conductor in the DC cable','168':'diamond-replacement spreader','181':'buoyant volume a floating craft would need'}
pub=[];prv=[];owed=[];powed=[]
for i in items:
    if i['kind'] not in ('dossier','candidate'): continue
    n=i['id']; nm=clean(i['name']); pv=i['private']=='yes'
    row=dict(n=n,title=nm)
    for inv,M in (('039',M39),('041',M41)):
        src=', '.join(sorted(L.get((inv,n),[]))) or 'full day-one set'
        if n==inv: row['for_'+inv]='in: self'; continue
        if pv:
            if n in PMOD: row['for_'+inv]='in: modeled, '+PMOD[n]
            elif n in POUT: row['for_'+inv]='out: '+POUT[n]
            else:
                why=f'{nm} could change top-tier console materials or controls'
                row['for_'+inv]='in: not modeled yet, '+why
                powed.append(dict(invention=inv,partner=n,direction='both',why_relevant=why,source=src))
            continue
        if n in M: row['for_'+inv]='in: modeled, '+M[n]
        elif n in OUT and not (L.get((inv,n),set)-{'standing_lever'}): row['for_'+inv]='out: '+OUT[n]
        else:
            why=(THIN39 if inv=='039' else THIN41).get(n) or OW.get(n) or OUT.get(n) or f'{nm} linked to this console'
            row['for_'+inv]='in: not modeled yet, '+why
            owed.append(dict(invention=inv,partner=n,direction='both',why_relevant=why,source=src))
    (prv if pv else pub).append(row)
pub.append(dict(n='LEVER-REUSE',title='Recapture and reuse loops',for_039='in: modeled, '+M39['LEVER-REUSE'],for_041='in: not modeled yet, '+THIN41['LEVER-REUSE']))
owed.append(dict(invention='041',partner='LEVER-REUSE',direction='both',why_relevant=THIN41['LEVER-REUSE'],source='standing_lever'))
prv.append(dict(n='LEVER-MATS',title='The materials',for_039='in: modeled, '+PMOD['LEVER-MATS'],for_041='in: modeled, '+PMOD['LEVER-MATS']))
owed.append(dict(invention='039',partner='polyhedra on other inventions',direction='console->others',why_relevant='requested to test the console shape ideas on the other inventions',source=''))
def w(fn,rows):
    with open(H+'/'+fn,'w',newline='') as f:
        c=csv.DictWriter(f,fieldnames=list(rows[0])); c.writeheader; c.writerows(rows)
w('combination-screen.csv',pub); w('private/combination-screen-private.csv',prv)
w('COMBOS-OWED.csv',owed); w('private/COMBOS-OWED-PRIVATE.csv',powed)
done=[]
for inv,M in (('039',M39),('041',M41)):
    for n,why in M.items:
        done.append(dict(invention=inv,invention_name=clean(byid[inv]['name']),partner=n,partner_name=clean(byid[n]['name']) if n in byid else n,status='modeled',model=('search.py' if n in('039','041') else 'float_model.py' if (inv=='041' and n in ('006','040','042')) else 'partners.py'),note=why))
w('COMBOS-DONE.csv',done)
w('private/COMBOS-DONE-PRIVATE.csv',[dict(invention=i,partner=n,model='private/private_model.py',note=v) for i in ('039','041') for n,v in PMOD.items])
# catalog, knobs, picks, materials grouped
g=collections.Counter
for i in items:
    if i['kind'] in ('dossier','candidate'): continue
    g[(i['mapped_dossier'] or i['parent'] or 'unmapped',i['kind'],i['private'])]+=1
st={r['n']:r['for_039'] for r in pub+prv}
gr=[];gp=[]
for (p,k,pv),c in sorted(g.items):
    s=st.get(p,'in: not modeled yet')
    status='out with parent' if s.startswith('out') else 'owed'
    (gp if pv=='yes' else gr).append(dict(parent=p,parent_name=clean(byid[p]['name']) if p in byid else p,kind=k,count=c,status=status))
w('catalog-and-knob-review.csv',gr); w('private/catalog-and-knob-screen-private.csv',gp)
lk=[]
for r in csv.DictReader(open(os.path.dirname(H)+'/t05b/later-knobs.csv')):
    d=r['description'].lower
    rel=any(x in d for x in ('ceramic','mat','thermal','cool','levit','console','control','security','interconnect','cube','gpu','cuda'))
    lk.append(dict(knob=r['knob'],source=r['source'],status='owed: top-tier core or shell' if rel else 'owed: not checked for console use'))
w('private/later-knobs-screen.csv',lk)
print(len(done),len(owed),len(powed),sum(r['for_039'].startswith('out') for r in pub),len(lk))
