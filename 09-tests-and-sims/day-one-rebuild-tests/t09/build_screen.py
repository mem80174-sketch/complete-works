import csv, os, re, json, collections
H=os.path.dirname(os.path.abspath(__file__)); AT=os.path.join(os.path.dirname(H),'all-things')
items=list(csv.DictReader(open(AT+'/ITEMS.csv'))); links=list(csv.DictReader(open(AT+'/LINKS.csv')))
byid={i['id']:i for i in items}
def clean(n): return re.sub(r'\s*\(#[^)]*\)','',n)
L=collections.defaultdict(set)
for l in links:
    for a,b in ((l['item'],l['partner']),(l['partner'],l['item'])):
        if a in ('040','128'): L[(a,b)].add(l['link_type'])
M40={
'001':'HoldGate change-only display link','006':'control layer saving on the display core','008':'color optical core lanes for the 240 Hz link',
'010':'super cable and dual DC inlet loss','011':'crystal unit as the display core','014':'HyperID all-in-one as the display core',
'015':'standalone HyperID vessel in the chin','016':'GEM carrier in the display core','017':'crystal hyperlink in the display core',
'018':'LightGate hold time against a frame','021':'split cell Carnot limit at display temperature','023':'boron arsenide spreader on the core',
'025':'tamper potting heat penalty','026':'change-only streaming from AI vision','034':'three-tier interconnect gain in the core',
'039':'hex console driving a separately cooled screen','046':'Syldrun control layer on the display core','047':'Cuda replacement break-even for 4K frame rates',
'095':'wall texture in the chimney','104':'ground engine powering displays','111':'battery mass for portable use',
'123':'ceramic-hex sandwich as the back skin','128':'interactive holo beside the display','142':'prism pixel splitting on panel power',
'145':'folding screen from the screens and lenses idea','027':'tensor engine share for display driving','LEVER-REUSE':'stray light recovery and thermoelectric reuse'}
M128={
'006':'control layer on holo timing','008':'multi-color laser points','010':'super cable feed loss','011':'crystal unit for trap phasing',
'014':'HyperID medium as held pixels','015':'standalone HyperID vessel as holo compute and coolant','016':'GEM carrier at the holo base',
'018':'LightGate buffer for holo timing','026':'AI vision hand tracking latency','034':'three-tier interconnect in holo compute',
'038':'Paul trap stability for charged particles','039':'console rendering load for the holo','040':'all-in-one display as the holo background',
'046':'Syldrun control layer on holo timing','084':'noise drop from laser filler duty','104':'ground engine powering holos',
'111':'battery mass for a portable holo','130':'medical scan resolution on the holo','131':'anatomy sensing of draft on held particles',
'142':'fading capsule with dots as afterglow','185':'periodic table atoms shown','N6':'floating droplet hold field',
'027':'tensor engine share for holo rendering','041':'holo power load on the floating console dock','LEVER-REUSE':'recovery of lost retroreflector light'}
OW={
'002':'cone intake could feed the outside supply','003':'multi-lane package paths in the core','004':'storage plane for the all-in-one',
'005':'material regions for the frame','007':'sealed enclosure for a liquid-cooled core','009':'H-tree superlink in the core',
'012':'extra memory stick heat in the core','013':'liquid fin block for the core radiator','019':'air-gap entry for offline mode',
'020':'chaos cooling paths in the vein stack','022':'self-refilling coolant lanes in the vein stack','024':'shared memory pool for the core',
'027':'tensor engine math in the core, owed from an earlier batch','028':'overflow lanes on the core bus','029':'sandwiched lanes in the core',
'030':'X-hub layout in the core','031':'underlanes in the core','032':'compact number formats for rendering','033':'roots and Flashpoints in the core',
'041':'floating console screen mounting','042':'levitation core support','043':'golden-ratio timing for fans or traps',
'045':'prism-face spacer to keep prism faces clean','048':'hybrid runtime for rendering','049':'security overhead on the core',
'050':'path-cut for offline mode','051':'undo for firmware updates','052':'four-way sensing for tamper and touch','053':'sealed backup containers',
'054':'vault bridge for data transfer','055':'security hardware in the core','056':'learning observer on the network','057':'keyed admission for accessories',
'058':'common control firmware for fans and actuators','060':'spider factory could build parts','076':'Dataplex could host cloud rendering',
'077':'salt cooling for a heat store','080':'detector network could share the display','081':'hex capsule geometry for the frame',
'083':'tube track magnetic guidance shares levitation physics','086':'civilian twins could include this device','088':'gyro stabilization',
'098':'see-through relay for streaming','099':'gravity movers for split fold counterweight','100':'HelioMesh power area',
'102':'independent dual feed as backup inlet','103':'engine coolant channel ideas for the cooling stack','106':'shared materials from the same filing bundle',
'112':'interlock joint for the stand or arms','116':'super-battery for portable use','117':'quick-click hub for swappable cores',
'118':'airflow shaping for the chimney','119':'basalt fiber for the frame','120':'Hexformer for the outside supply','122':'ceramic panels for the frame',
'124':'shielding for the core','125':'new mats used elsewhere in the frame','126':'fuel cell power for off-grid use','129':'Elder Freedom could use the display',
'134':'night-vision solar for portable power','135':'synthetic brain as a compute option','141':'small improvements catalog not yet checked one by one',
'143':'building and vehicle add-ons not yet checked','144':'short idea lists not yet checked','070':'lightweight hull construction for the frame',
'N4':'quantum chain link has no display role tested yet','038':'trapped-ion devices named alongside the device family',
'084':'noise reshaping for the chin fans','130':'medical scans shown on the display','131':'anatomy sensing for viewer tracking',
'185':'periodic table shown on the display','N6':'floating droplet toy as a display idea'}
OUT={
'035':'4 K cooling cannot fit a desktop display','036':'trapped-ion machine is a lab instrument','037':'photonic quantum computer is a lab instrument',
'044':'musical instrument with no display function','061':'large carrier robot, no display interface','062':'space robot, no display interface',
'063':'spider add-ons are robot tools','064':'space robots, no display interface','065':'grappler arms for spacecraft','066':'construction machinery',
'067':'concrete forming','068':'space habitat','069':'ice building module','071':'water supply system','072':'solar space system','073':'space manufacturing',
'074':'building steam heating','075':'building water retrofits','078':'waste processing plant','079':'pipe protection','082':'city plan','085':'water tunnels',
'087':'hazmat handling','089':'ship wave control','090':'ship stabilization at ship scale','091':'sea-salt processing','092':'submarine hull','093':'underwater barge',
'094':'cargo ship hull','096':'coastal barrier','097':'storm barrier','101':'orbital sun ring','105':'rocket catcher','107':'spacecraft pods','108':'drop pods',
'109':'orbital waste routing','110':'mission plans','113':'coal refining','114':'steel making','115':'mineral refining','121':'oil refining',
'132':'body armor','133':'oxygen kits','136':'farming','N1':'movie app with no display hardware role','N3':'weapon item kept as a name only'}
for k in M40:
    if k not in M128 and k!='128': OW.setdefault(k, clean(byid[k]['name'])+': modeled on the display, not rerun for the holo')
POUT={'127':'nuclear plant scale','137':'field fortification scale','138':'antimatter trap is a lab system','140':'military robot','176':'fusion plant scale',
'178':'weapon item kept as a name only','184':'economic models','187':'space retrieval','173':'factory strategy, not hardware','177':'element changing has no display role'}
PMOD={'160':'trap-and-hold making shares the electrostatic hold','170':'new semiconductor break-even in the core','139':'display skin power density','LEVER-MATS':'the materials need a connected skeleton'}
pub=[];prv=[];owed=[];powed=[]
for i in items:
    if i['kind'] not in ('dossier','candidate'): continue
    n=i['id']; nm=clean(i['name']); pv=i['private']=='yes'
    row=dict(n=n,title=nm)
    for inv,M in (('040',M40),('128',M128)):
        src=', '.join(sorted(L.get((inv,n),[]))) or 'full day-one set'
        if n==inv: row['for_'+inv]='in: self'; continue
        if pv:
            if n in PMOD: row['for_'+inv]='in: modeled, '+PMOD[n]
            elif n in POUT and not (L.get((inv,n),set)-{'standing_lever'}): row['for_'+inv]='out: '+POUT[n]
            else:
                why=f'{nm} could change top-tier materials or controls'
                row['for_'+inv]='in: not modeled yet, '+why
                powed.append(dict(invention=inv,partner=n,direction='both',why_relevant=why,source=src))
            continue
        if n in M: row['for_'+inv]='in: modeled, '+M[n]
        elif n in OUT and not (L.get((inv,n),set)-{'standing_lever'}): row['for_'+inv]='out: '+OUT[n]
        else:
            why=OW.get(n) or OUT.get(n) or f'{nm} linked to this invention'
            row['for_'+inv]='in: not modeled yet, '+why
            owed.append(dict(invention=inv,partner=n,direction='both',why_relevant=why,source=src))
    (prv if pv else pub).append(row)
pub.append(dict(n='LEVER-REUSE',title='Recapture and reuse loops',for_040='in: modeled, '+M40['LEVER-REUSE'],for_128='in: modeled, '+M128['LEVER-REUSE']))
prv.append(dict(n='LEVER-MATS',title='The materials',for_040='in: modeled, '+PMOD['LEVER-MATS'],for_128='in: modeled, '+PMOD['LEVER-MATS']))
def w(fn,rows):
    with open(H+'/'+fn,'w',newline='') as f:
        c=csv.DictWriter(f,fieldnames=list(rows[0])); c.writeheader; c.writerows(rows)
w('combination-screen.csv',pub); w('private/combination-screen-private.csv',prv)
w('COMBOS-OWED.csv',owed); w('private/COMBOS-OWED-PRIVATE.csv',powed)
done=[]
for inv,M in (('040',M40),('128',M128)):
    for n,why in M.items:
        done.append(dict(invention=inv,invention_name=clean(byid[inv]['name']),partner=n,partner_name=clean(byid[n]['name']) if n in byid else n,status='modeled',model='partners.py',note=why))
w('COMBOS-DONE.csv',done)
w('private/COMBOS-DONE-PRIVATE.csv',[dict(invention=i,partner=n,model='private/private_model.py',note=v) for i in ('040','128') for n,v in PMOD.items])
g=collections.Counter
for i in items:
    if i['kind'] in ('dossier','candidate'): continue
    g[(i['mapped_dossier'] or i['parent'] or 'unmapped',i['kind'],i['private'])]+=1
st={r['n']:r['for_040'] for r in pub+prv}
gr=[];gp=[]
for (p,k,pv),c in sorted(g.items):
    s=st.get(p,'in: not modeled yet')
    status='out with parent' if s.startswith('out') else 'owed'
    (gp if pv=='yes' else gr).append(dict(parent=p,parent_name=clean(byid[p]['name']) if p in byid else p,kind=k,count=c,status=status))
w('catalog-and-knob-review.csv',gr); w('private/catalog-and-knob-screen-private.csv',gp)
used={'B10_TIER2_LASER_PRISM_OPT','B10_3D_CUBE','P6_GEM_SILICON_HYBRID'}
lk=[]
for r in csv.DictReader(open(os.path.dirname(H)+'/t05b/later-knobs.csv')):
    d=r['description'].lower
    rel=any(x in d for x in ('ceramic','mat','thermal','cool','control','security','interconnect','cube','gpu','cuda','laser','prism','light','optic'))
    lk.append(dict(knob=r['knob'],source=r['source'],status='modeled in partners.py' if r['knob'] in used else ('owed: core, shell or optics' if rel else 'owed: not checked for display or holo use')))
w('private/later-knobs-screen.csv',lk)
print(len(done),len(owed),len(powed),sum(r['for_040'].startswith('out') for r in pub),sum(r['status'].startswith('modeled') for r in lk))
