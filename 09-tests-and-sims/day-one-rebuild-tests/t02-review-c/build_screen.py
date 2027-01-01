import csv, os, json, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A='/workspace/legal/day-one-rebuild-2026-12-29/tests/all-things/'
items={i['id']:i for i in csv.DictReader(open(A+'ITEMS.csv'))}
links=list(csv.DictReader(open(A+'LINKS.csv')))
N=['006','007']
PI=json.load(open('raw/partners_by_invention.json')); Q=json.load(open('raw/partners.json'))
PRIV={'059':'sealed control layer overhead budget','127':'civilian nuclear site power, conceptual','146':'new medium conductivity needed','LEVER-MATS':'medium and housing material sweeps'}
rec=collections.defaultdict(set)
for l in links:
    if l['item'] in N and l['standing_lever']!='yes' and l['link_type'] in ('works_with','his_message','dossier_names','message_map_tag'):
        rec[l['item']].add(l['partner'])
OWED7={'002':'cone intake at the wall feed','004':'edge storage inside the container','012':'memory sticks in unit positions','018':'LightGate timing between housings',
'019':'air-gap computer as a host','022':'self-refilling coolant lanes','026':'vision for service inspection','027':'tensor engine as compute load','028':'overflow lanes between housings',
'029':'sandwiched lanes between housings','030':'3D conical hub in the packed container','031':'number format changes stored bits','032':'scaling format changes stored bits',
'034':'three-tier interconnect between housings','035':'cryogenic enclosure','036':'quantum enclosure','037':'photonic modules in the container','038':'qubit devices in housings',
'039':'console as host','040':'display as host','041':'floating console as host','042':'levitation support for floating housings','043':'timing between housings','044':'split path timing',
'045':'prism-face spacer between housings','047':'runtime traffic','048':'runtime traffic','049':'security hooks','050':'hardware path-cut','053':'sealed backup containers',
'055':'security hardware','058':'safety module on the loop','060':'factory making enclosures','068':'habitat computing','072':'solar supply','073':'manufacturing','077':'salt cooling',
'078':'waste heat hub','079':'pipe protection on the loop','081':'hex capsule domes','084':'noise damping walls','085':'canal locks','087':'sealed water reserve','091':'sea-salt fluid',
'093':'flood cells','095':'wall textures and vibration mounts','100':'node enclosures','112':'interlocking layers','117':'quick-click joints','119':'basalt rebar frame',
'120':'hexformer conversion','122':'ceramic panels','123':'ceramic-hex sandwich','125':'new mats','137':'protective vessel','141':'rack wraps','143':'building add-ons',
'144':'docked mini-racks','145':'cross-cutting mechanisms','174':'Mobius layout','175':'HyperID making method sets medium properties','176':'civilian fusion site power, conceptual',
'182':'heat floor','183':'private science notes','N4':'quantum chain link'}
for k in range(147,173): OWED7['%03d'%k]='material or making method could change medium or housing properties'
GROUPS=[
([51,52,54,56,57],'software protection layers run above the enclosure'),
([61,62,63,64,65,66],'robots and construction fleets sit outside the enclosure'),
([67,70,74,75],'building and hull works sit outside the enclosure'),
([80,82,83,86],'civil works sit outside the enclosure'),
([88,89,90,94],'ship stabilization and hulls sit outside the enclosure'),
([96,97,98],'disaster structures sit outside the enclosure'),
([101,105,106,107,108,109,110],'space hardware and missions sit outside the enclosure'),
([113,114,115,118,121,124],'industrial and vehicle hardware sits outside the enclosure'),
([128,129,130,131,132,133],'personal and health devices sit outside the enclosure'),
([134,135,136,185],'other standalone devices'),
([138,139,140],'protective and confinement systems kept apart'),
([173,177,179,180,181],'private standalone items unrelated to the enclosure'),
([184,186,187],'other private standalone items'),
]
G={}
for r,why in GROUPS:
    for n in r: G['%03d'%n]=why
G.update({'178':'name only','N3':'name only, excluded','N1':'movie app','N6':'toy idea'})
def nm(k):
    it=items[k]; s=it['name'] if it['private']!='yes' else 'private item '+k
    return s.replace('\u2014','-').replace('\u2013','-')
rows=[]; owed=[]; done=[]
for k in [k for k,v in items.items() if v['kind'] in ('dossier','candidate')]:
    row={'n':k,'title':nm(k)}
    for inv in N:
        if k==inv: v='n/a'
        elif k in PI[inv]:
            note=Q[k]['note']; v='in: modeled, '+note; done.append([inv,nm(inv),k,nm(k),'modeled','combos.py partners_by_invention',note])
        elif k in PRIV:
            v='in: modeled, '+PRIV[k]; done.append([inv,nm(inv),k,nm(k),'modeled','private/private_model.py',PRIV[k]])
        elif k in ('178','N3'): v='out: '+G[k]
        elif inv=='006' or k in Q or k in OWED7 or k in rec[inv]:
            if inv=='006': why='control layer running '+nm(k)
            else: why=OWED7.get(k) or (Q[k]['note'] if k in Q else 'recorded partner')
            v='in: not modeled yet, '+why
            owed.append([inv,k,'both',why,'tests/all-things/LINKS.csv' if k in rec[inv] else 'screen'])
        else: v='out: '+G[k]
        row['for_'+inv]=v
    rows.append(row)
for lv in ('LEVER-REUSE','LEVER-MATS'):
    row={'n':lv,'title':lv}
    for inv in N:
        why=Q[lv]['note'] if lv in Q else PRIV[lv]
        row['for_'+inv]='in: modeled, '+why; done.append([inv,nm(inv),lv,lv,'modeled','combos.py' if lv in Q else 'private/private_model.py',why])
    rows.append(row)
done.append(['022',nm('022'),'006',nm('006'),'modeled','combos.py partners_by_invention','reverse pairing owed by an earlier batch'])
done.append(['016',nm('016'),'007',nm('007'),'modeled','combos.py partners_by_invention','reverse pairing owed by an earlier batch'])
def W(f,h,rs):
    with open(f,'w',newline='') as fh:
        w=csv.writer(fh); w.writerow(h); w.writerows(rs)
with open('combination-screen.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['n','title']+['for_'+i for i in N]); w.writeheader(); w.writerows(rows)
W('COMBOS-OWED.csv',['invention','partner','direction','why_relevant','source'],owed)
W('COMBOS-DONE.csv',['invention','invention_name','partner','partner_name','status','model','note'],done)
cnt=collections.Counter((i['mapped_dossier'] or i['parent'] or 'unmapped',i['kind']) for i in items.values() if i['kind'] not in ('dossier','candidate'))
out=[]
for (p,kd),c in sorted(cnt.items()):
    st='modeled through its parent' if p in N or any(p in PI[i] for i in N) or p in PRIV else 'owed'
    out.append([p,nm(p) if p in items else p,kd,c,st])
W('CATALOG-KNOBS.csv',['parent','parent_name','kind','count','status'],out)
print(len(done),len(owed))
