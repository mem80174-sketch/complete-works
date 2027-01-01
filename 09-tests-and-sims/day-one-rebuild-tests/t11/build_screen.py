import csv, os, re, json, collections
H=os.path.dirname(os.path.abspath(__file__)); AT=os.path.join(os.path.dirname(H),'all-things')
items=list(csv.DictReader(open(AT+'/ITEMS.csv'))); links=list(csv.DictReader(open(AT+'/LINKS.csv')))
byid={i['id']:i for i in items}
clean=lambda n: re.sub(r'\s*\(#[^)]*\)','',n)
P=json.load(open(H+'/raw/partners.json')); PP=json.load(open(H+'/private/private_results.json'))
NAMES={'087':'Water reserve and decontamination','071':'Wellspring'}
def links_for(n):
    L=collections.defaultdict(set)
    for l in links:
        if l['item']==n: L[l['partner']].add(l['link_type'])
        if l['partner']==n: L[l['item']].add(l['link_type'])
    return L
# water reserve
OW87={'007':'sealed enclosure logic for the vessel','060':'spider factory builds vessels','066':'construction fleet installs the reserve','067':'concrete pads for the vessels',
'068':'service vehicle delivers water','073':'reserve at a Swiftforge factory site','074':'steam retrofit buildings as users','077':'condensate from salt cooling','081':'reserve under domes',
'083':'tube track delivery','084':'noise walls around the generator','088':'stabilizing shipped containers','089':'wave counter on sea delivery','090':'inner-gyro ship delivery',
'093x':'','096':'wave power for the fill','101':'Sun Ring power','107':'spacecraft pod water store','110':'Moon and Mars water stores','112':'interlocking vessel sections',
'113':'coal refinery site water','114':'steel furnace site water','115':'mineral refinery site water','117':'wheel hub on delivery trailers','118':'efficient delivery vehicle',
'119':'basalt rebar concrete tanks','120':'transformer feed to the reserve','121':'refinery site water','123':'sandwich vessel wall','124':'shielding for shelter water',
'129':'elder care water supply','133':'filtered air for vents','141':'low-loss diodes on backup feed','142':'catalog water and gravity circulation items','143':'catalog water and decon items',
'144':'catalog storage and desalination items','145':'cross-cutting sealing ideas','052':'four-way sensing of water quality','026':'vision inspection of vessels','043':'probe sensing of contaminants',
'055':'security on the reserve controller','056':'learning observer on water sensors','057':'keyed sensor admission','058':'safety firmware','049':'security fallback','053':'sealed backup containers',
'054':'vault bridge','064':'space robot water handling','062':'space spider water handling','065':'grappler handling of containers','098':'relay for remote reserves','072':'space power for the fill',
'N6':'droplet physics','001':'controller compute','002':'power intake','009':'shared power and coolant network','010':'supply cable','013':'cooling of stored water','020':'cooling paths',
'021':'split cells on generator exhaust','023':'thermal materials','025':'tamper protection','047':'control software','048':'control software','003':'controller signals','004':'data storage',
'005':'controller rack','012':'memory','017':'controller compute','018':'controller compute','019':'air-gapped controller','022':'data flow','024':'data storage','027':'controller compute',
'028':'data flow','029':'data flow','030':'controller hub','031':'controller compute','032':'controller compute','033':'controller network','034':'controller interconnect','035':'controller compute',
'036':'controller compute','037':'controller compute','038':'controller compute','044':'signal','045':'optics','050':'controller wrap','051':'undo for logs','095':'vibration mount for pumps',
'105':'launch site water','106':'materials','128':'display of status','130':'medical water','131':'sensing','132':'armor materials','134':'night sensing','135':'controller','185':'display','N4':'link'}
OUT87={'039':'game console has no water storage role','040':'display device','041':'floating console','042':'levitation core','044':'acoustic signal device','045':'optical spacer',
'128':'holographic display','132':'body armor','185':'periodic table display','N1':'movie app','N3':'weapon item kept as a name only','035':'4 K computer is not a reserve controller',
'036':'quantum computer','037':'photonic quantum computer','038':'qubit devices','N4':'quantum link','134':'night-vision device','131':'anatomy sensing','130':'medical scanning',
'105':'rocket catcher','106':'rocket nozzle','117':'wheel hub','118':'car shaping','084':'noise walls','088':'gyro stabilization','089':'ship wave counter','095':'wall textures',
'065':'spacecraft grappler','064':'space robots','062':'space spider','023':'boron arsenide seed','050':'crystal wrap','018':'LightGate optical switch','017':'crystal hyperlink',
'012':'memory stick','005':'rack frame','004':'rack-edge storage','003':'signal paths','022':'self-refilling lanes','024':'shared memory','027':'tensor engine','028':'overflow lane',
'029':'sandwiched lanes','030':'3D hub','031':'underlanes','032':'number scaling','033':'roots and veins','034':'interconnect','051':'temp-cloud undo','054':'vault bridge',
'047':'GPU software','048':'GPU runtime','135':'synthetic brain','001':'memory package','002':'package intake','009':'compute superlink','010':'super cable','019':'air-gap computer',
'020':'chip cooling paths','013':'chip fin block','021':'split cells','025':'potted cores','049':'security hooks','055':'security hardware','056':'security observer','057':'sensor admission',
'058':'control firmware','053':'backup data containers','043':'probe stack','026':'AI vision','101':'far-future sun ring','072':'space solar packs','098':'see-through relay','N6':'droplet data toy',
'107':'spacecraft pods','110':'mission plans','124':'radiation shielding','129':'elder care service','133':'home oxygen kits','113':'coal refinery','114':'steel furnace','115':'mineral refinery','121':'oil refinery'}
OW71={'003':'campus compute signals','004':'campus storage','005':'campus racks','012':'campus memory','017':'campus compute','018':'campus compute','019':'secure campus compute',
'022':'campus data flow','023':'chip thermal materials','024':'campus memory','025':'tamper protection on the grid controller','026':'vision for site monitoring','027':'campus compute',
'028':'campus data flow','029':'campus compute','030':'campus hub','031':'campus compute','032':'campus compute','033':'campus network','034':'campus interconnect','036':'quantum tenant',
'037':'quantum tenant','038':'quantum tenant','049':'campus security','050':'campus compute wrap','051':'campus undo','052':'campus sensing','053':'campus backup','054':'campus vault',
'055':'campus security','056':'campus security observer','057':'campus sensor admission','058':'campus safety firmware','060':'spider factory builds the campus','061':'carrier delivers blocks',
'063':'spider add-ons for build and geothermal','066':'construction fleet builds the campus','079':'pipe protection on the loop','081':'domes over greenhouses','083':'tube track to campus',
'084':'noise walls around the campus','088':'stabilization','091':'sea-salt power','092':'ship-borne compute','093':'barge tunnel links','094':'cargo hull delivery','095':'vibration mounts',
'096':'wave power','098':'relay links','101':'Sun Ring power','112':'interlocking block frames','113':'coal refinery byproducts for campus materials','114':'steel plant beside the data center city',
'115':'mineral refinery battery materials','119':'basalt rebar pads','121':'refinery site power','123':'sandwich panels','124':'shielding','128':'operations display','129':'community services',
'133':'air kits','135':'synthetic brain tenant','N4':'quantum link','N6':'droplet','062':'space compute','064':'space compute','065':'grappler','089':'wave','090':'ship','105':'launch','106':'nozzle',
'107':'pods','108':'drop pods','109':'space waste','110':'missions','117':'wheel','118':'car','130':'medical','131':'anatomy','132':'armor','134':'night solar','185':'table','039':'console','040':'display','041':'console','042':'levitation','043':'probe','044':'trumpet','045':'spacer'}
OUT71={'039':'game console','040':'display device','041':'floating console','042':'levitation core','043':'probe stack','044':'acoustic device','045':'optical spacer','065':'spacecraft grappler',
'088':'gyro stabilization','089':'ship wave counter','090':'inner-gyro ship','105':'rocket catcher','106':'rocket nozzle','107':'spacecraft pods','108':'drop pods','110':'Moon and Mars plans',
'117':'wheel hub','118':'car shaping','130':'medical scans','131':'anatomy sensing','132':'body armor','185':'periodic table display','N3':'weapon item kept as a name only','N6':'droplet data toy',
'128':'holographic display','129':'elder care service','133':'home oxygen kits','134':'night-vision solar','064':'space robots','062':'space spider','109':'space waste routing','092':'submarine-ship','093':'barge tunnel'}
PO={'178':'weapon item kept as a name only','184':'economic models','186':'creature-form combos','187':'space retrieval','181':'helium craft','174':'Mobius maps','138':'antimatter trap','139':'signature skins','140':'military robot','179':'sealed option cards','183':'science notes','177':'element-changing ideas'}
pub=[];prv=[];owed=[];powed=[];done=[];pdone=[]
Ls={n:links_for(n) for n in NAMES}
for i in items:
    if i['kind'] not in ('dossier','candidate'): continue
    n=i['id']; nm=clean(i['name']); pv=i['private']=='yes'
    row=dict(n=n,title=nm)
    for inv in NAMES:
        src=', '.join(sorted(Ls[inv].get(n,[]))) or 'full day-one set'
        linked=Ls[inv].get(n,set)-{'standing_lever'}
        if n==inv: v='in: self'
        elif pv:
            if n in PP[inv]:
                v='in: modeled, '+PP[inv][n]['note']; pdone.append(dict(invention=inv,partner=n,model='private/private_model.py',note=PP[inv][n]['note']))
            elif n in PO and not linked: v='out: '+PO[n]
            else:
                why=nm+(': possible lining or vessel material' if inv=='087' else ': possible campus material or power source')
                v='in: not modeled yet, '+why; powed.append(dict(invention=inv,partner=n,direction='both',why_relevant=why,source=src))
        elif n in P[inv]:
            v='in: modeled, '+P[inv][n]['note']; done.append(dict(invention=inv,invention_name=NAMES[inv],partner=n,partner_name=nm,status='modeled',model='partners.py '+inv+' '+n,note=P[inv][n]['note']))
        else:
            OUT,OW=(OUT87,OW87) if inv=='087' else (OUT71,OW71)
            if n in OUT and not linked: v='out: '+OUT[n]
            else:
                why=OW.get(n) or OUT.get(n) or nm
                v='in: not modeled yet, '+why; owed.append(dict(invention=inv,partner=n,direction='both',why_relevant=why,source=src))
        row['for_'+inv]=v
    (prv if pv else pub).append(row)
r=dict(n='LEVER-REUSE',title='Recapture and reuse loops'); q=dict(n='LEVER-MATS',title='The materials')
for inv in NAMES:
    r['for_'+inv]='in: modeled, '+P[inv]['LEVER-REUSE']['note']; q['for_'+inv]='in: modeled, '+PP[inv]['LEVER-MATS']['note']
    done.append(dict(invention=inv,invention_name=NAMES[inv],partner='LEVER-REUSE',partner_name='Recapture and reuse loops',status='modeled',model='partners.py',note=P[inv]['LEVER-REUSE']['note']))
    pdone.append(dict(invention=inv,partner='LEVER-MATS',model='private/private_model.py',note=PP[inv]['LEVER-MATS']['note']))
pub.append(r); prv.append(q)
def w(fn,rows):
    with open(H+'/'+fn,'w',newline='') as f:
        c=csv.DictWriter(f,fieldnames=list(rows[0])); c.writeheader; c.writerows(rows)
w('combination-screen.csv',pub); w('private/combination-screen-private.csv',prv); w('COMBOS-OWED.csv',owed); w('private/COMBOS-OWED-PRIVATE.csv',powed)
w('COMBOS-DONE.csv',done); w('private/COMBOS-DONE-PRIVATE.csv',pdone)
# catalog items and knobs that bear on these systems
USED={'142-i051':'partners.py 071 142','142-i060':'partners.py 099','143-i002':'partners.py 071 145','143-i004':'partners.py 071 145','143-i009':'partners.py 087 085',
'143-i023':'water.py decon','143-i030':'partners.py 075','143-i031':'partners.py 087 008','143-i059':'partners.py 075','144-i132':'wellspring.py two_store','PICK186':'wellspring.py two_store',
'144-i170':'partners.py 069','144-i176':'partners.py 085','144-i185':'partners.py 085','PICK131':'partners.py 071 085','PICK160':'partners.py 071 085','PICK197':'wellspring.py build_order',
'HSPILL2':'retest.py combos','HSPILL4':'partners.py 069','HSPILL6':'partners.py 071 068','HSPILL7':'retest.py combos','HSPILL1':'partners.py 136','141-s06':'partners.py 071 141','PICK157':'partners.py 087 108'}
cr=[];cp=[]
pat=re.compile(r'water|desal|campus|PPA-4|wellspring|decon|tank|vacuum|microb|potable|two-store|iron-air|sodium|pykrete|breathab|sweat|greenhouse|farm|grid|heat export|district|battery|solar',re.I)
for i in items:
    if i['kind'] in ('dossier','candidate'): continue
    if i['id'] in USED: st='modeled in '+USED[i['id']]
    elif pat.search(i['name']): st='owed'
    else: continue
    (cp if i['private']=='yes' else cr).append(dict(id=i['id'],kind=i['kind'],parent=i['mapped_dossier'] or i['parent'],name=i['name'][:100],status=st))
w('catalog-and-knob-review.csv',cr)
if cp: w('private/catalog-and-knob-screen-private.csv',cp)
lk=[]
for r in csv.DictReader(open(os.path.dirname(H)+'/t05b/later-knobs.csv')):
    d=r['description'].lower
    rel=any(x in d for x in ('cool','thermal','heat','power','energy','batter','water','ceramic','control','campus','data center'))
    lk.append(dict(knob=r['knob'],source=r['source'],status='owed: power, cooling or control' if rel else 'owed: not checked for campus use'))
w('private/later-knobs-screen.csv',lk)
print(len(done),len(owed),len(pdone),len(powed),len(cr),sum(c['status']!='owed' for c in cr))
