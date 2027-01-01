import csv, os, json, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A='/workspace/legal/day-one-rebuild-2026-12-29/tests/all-things/'
items={i['id']:i for i in csv.DictReader(open(A+'ITEMS.csv'))}
Q=json.load(open('raw/combos.json'))['combos']
P=json.load(open('private/private_results.json'))
OWED={'001':'controller links for the feed','002':'cone intake at the pump inlet','003':'multi-lane paths in the controller','004':'distributed storage beside the motors',
'005':'frame carrying power and propellant','007':'sealed battery enclosure','008':'optical processor in the controller','009':'H-tree manifold for the cluster',
'012':'memory for valve trend logs','017':'crystal hyperlink in the controller','018':'LightGate in the concentrator','019':'air-gap computer as controller',
'022':'self-refilling coolant lanes','024':'shared memory for diagnostics','025':'potted controller cores','026':'vision for array and valve inspection',
'027':'tensor engine for diagnostics','029':'sandwiched lanes in the controller','030':'conical hub as feed manifold','031':'number format in the controller',
'032':'scaling format in the controller','033':'vein cooling in the chamber','034':'interconnect in the controller','035':'cryogenic computing near cold tanks',
'036':'quantum computing for mission planning','037':'photonic computing for mission planning','038':'qubit devices for mission planning',
'040':'display for operators','042':'levitation support for spinning parts','043':'probe sensing of valve seating','044':'timing signals between feeds',
'045':'prism-face spacer in the optics','047':'runtime for diagnostics','048':'runtime for diagnostics','049':'security hooks on the controller',
'050':'hardware path-cut on the controller','051':'undo for controller updates','052':'four-way sensing on valves','053':'sealed backup controller',
'054':'vault bridge for command keys','055':'security hardware on the controller','056':'security observer on the controller','057':'keyed admission of valve sensors',
'060':'factory building the feed','061':'carrier moving hardware on the ground','063':'spider add-ons serviced by the tug','064':'space robots serviced by the tug',
'066':'construction fleet at the launch site','068':'habitat resupplied by the tug','071':'ground power for launch site','072':'ground solar for launch site',
'073':'manufacturing of parts','076':'ground compute for the mission','077':'salt cooling of the battery','078':'waste heat use on the ground','079':'protection of feed lines',
'088':'gyro stabilization for array pointing','090':'inner-gyro layout inside the vehicle','092':'submarine-ship hybrid ideas from the earlier pairing',
'095':'vibration mounts on the pump','097':'space-based storm response carried by the tug','098':'relay carried by the tug','099':'gravity movers on the vehicle',
'113':'refinery products as fuel feedstock','114':'furnace making engine metals','115':'mineral feedstock for parts','117':'quick-click joints on the arms',
'119':'basalt rebar in the launch pad','121':'refinery fuel feedstock','123':'sandwich panel as array backing','125':'new mats across the rocket',
'134':'solar cell ideas on the array','135':'synthetic brain as controller','137':'protective vessel ideas','138':'antimatter confinement, conceptual',
'139':'signature skins on the vehicle','140':'military spider serviced by the tug','141':'small improvements on the bus','142':'device add-on catalog',
'143':'vehicle add-on catalog','144':'short idea lists','145':'cross-cutting mechanisms on the arms','174':'Mobius layout','175':'HyperID making method',
'176':'civilian fusion power, conceptual','181':'GEM craft ideas','182':'heat floor ideas','183':'private science notes','187':'space-unit retrieval'}
for k in range(146,173):
    kk='%03d'%k
    if kk not in P: OWED[kk]='material or making method for chamber, lens or battery'
GROUPS=[([39,41,128,185],'display and console products are not part of a rocket feed'),
([67,81,82,83,85],'civil construction is unrelated to the feed'),
([74,75,84,86,87],'building retrofits are unrelated to the feed'),
([80,96],'ground hazard sensing and barriers are unrelated to the feed'),
([89,91,93,94],'marine hardware is unrelated to the feed'),
([118,132,133,136],'cars, armor, oxygen kits and farms are unrelated to the feed'),
([129,130,131],'health devices are unrelated to the feed'),
([173,177,179,180,184],'private strategy and notes unrelated to the feed'),
([186],'creature-form combos, names only')]
G={}
for r,w in GROUPS:
    for n in r: G['%03d'%n]=w
G.update({'178':'name only','N3':'name only, excluded','N1':'movie app','N6':'toy idea'})
OWED['N4']='quantum chain link in the controller'
def nm(k):
    it=items[k]; s=it['name'] if it['private']!='yes' else 'private item '+k
    return s.replace('\u2014','-').replace('\u2013','-')
rows=[]; owed=[]; done=[]
for k in [k for k,v in items.items() if v['kind'] in ('dossier','candidate')]+['LEVER-REUSE','LEVER-MATS']:
    t = nm(k) if k in items else k
    if k=='102': v='n/a'
    elif k in Q: v='in: modeled, '+Q[k]['note']; done.append(['102','Hybrid rocket feed',k,t,'modeled','combos.py',Q[k]['note']])
    elif k in P: v='in: modeled, '+P[k]['note']; done.append(['102','Hybrid rocket feed',k,t,'modeled','private/private_model.py',P[k]['note']])
    elif k in OWED: v='in: not modeled yet, '+OWED[k]; owed.append(['102',k,'both',OWED[k],'screen'])
    else: v='out: '+G[k]
    rows.append([k,t,v])
for o in csv.DictReader(open(A+'COMBOS-OWED.csv')):
    if o['partner']=='102' and o['invention'] in Q:
        done.append([o['invention'],nm(o['invention']),'102','Hybrid rocket feed','modeled','combos.py','reverse pairing owed by an earlier batch'])
    elif o['partner']=='102' and o['invention'] not in OWED:
        owed.append([o['invention'],'102','partner adds to this invention','owed by an earlier batch','tests/all-things/COMBOS-OWED.csv'])
def W(f,h,rs):
    with open(f,'w',newline='') as fh:
        w=csv.writer(fh); w.writerow(h); w.writerows(rs)
W('combination-screen.csv',['n','title','for_102'],rows)
W('COMBOS-OWED.csv',['invention','partner','direction','why_relevant','source'],owed)
W('COMBOS-DONE.csv',['invention','invention_name','partner','partner_name','status','model','note'],done)
cnt=collections.Counter((i['mapped_dossier'] or i['parent'] or 'unmapped',i['kind']) for i in items.values() if i['kind'] not in ('dossier','candidate'))
out=[]
for (p,kd),c in sorted(cnt.items()):
    st='modeled through its parent' if p=='102' or p in Q or p in P else ('out with its parent' if p in G else 'owed')
    out.append([p,nm(p) if p in items else p,kd,c,st])
W('CATALOG-KNOBS.csv',['parent','parent_name','kind','count','status'],out)
print(len(done),len(owed))
