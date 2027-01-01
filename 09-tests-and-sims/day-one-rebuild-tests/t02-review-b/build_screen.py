import csv, os, json, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A='/workspace/legal/day-one-rebuild-2026-12-29/tests/all-things/'
items={i['id']:i for i in csv.DictReader(open(A+'ITEMS.csv'))}
links=list(csv.DictReader(open(A+'LINKS.csv')))
N=['004','005']
PI=json.load(open('raw/partners_by_invention.json')); Q=json.load(open('raw/partners.json'))
PRIV={'059':'sealed control layer check overhead','170':'new semiconductor converter efficiency needed','171':'room temperature superconductor saving','172':'low-cost conductor sweep','LEVER-MATS':'conductor and storage property sweeps'}
rec=collections.defaultdict(set)
for l in links:
    if l['item'] in N and l['standing_lever']!='yes' and l['link_type'] in ('works_with','his_message','dossier_names','message_map_tag'):
        rec[l['item']].add(l['partner'])
OWED={'009':'balanced tree from the store','011':'crystal unit as compute region','012':'plug-in memory sticks in the store','013':'fin block on the frame heat path',
'019':'air-gap computer as a rack host','020':'chaos cooling in rail channels','022':'self-refilling lanes for store feed','026':'vision for service inspection',
'027':'tensor engine as compute load','029':'sandwiched lanes in the frame path','031':'number format changes stored bits','032':'scaling format changes stored bits',
'035':'cryogenic rack sharing cooling with superconductors','036':'quantum rack light guide','038':'qubit devices in a rack','039':'console as host','040':'display as host',
'041':'floating console as host','042':'levitation support for trays','044':'split path timing','045':'prism-face spacer in the light guide','047':'runtime traffic to the store',
'048':'runtime traffic to the store','049':'security hooks on store links','050':'hardware path-cut on the frame','053':'sealed backup containers','055':'security hardware on the rack',
'058':'safety module on the bus','060':'spider factory making frames','068':'rack storage inside a habitat','071':'site water and power','073':'manufacturing of frames',
'077':'salt cooling on the coolant loop','078':'waste heat and energy hub','084':'noise damping walls','099':'gravity movers in the coolant loop','100':'node storage in HelioMesh',
'102':'engine feed channels as rail coolant channels','103':'engine cooling channels in the frame','112':'interlocking layers for sections','117':'quick-click joints',
'119':'basalt rebar frame','122':'ceramic panel insulation','123':'ceramic-hex sandwich frame','125':'new mats in the frame','127':'civilian nuclear site power, conceptual',
'141':'small improvements','143':'fewer parts on the rack','144':'docked mini-racks and honeycomb modules','145':'cross-cutting mechanisms','174':'Mobius layout',
'175':'HyperID making method sets storage density','176':'civilian fusion site power, conceptual','182':'heat floor under the rack','183':'private science notes','N4':'quantum chain link'}
for k in range(146,170): OWED['%03d'%k]='material or making method could change storage, conductor or cooling properties'
GROUPS=[
([51,52,54,56,57],'software protection layers run above the rack hardware'),
([61,62,63,64,65,66],'robots and construction fleets sit outside the rack'),
([67,70,74,75,79],'building and hull works sit outside the rack'),
([80,81,82,83,85],'civil works and sites sit outside the rack'),
([86,87,88,89,90,91,92],'ship and stabilization systems sit outside the rack'),
([93,94,96,97,98],'marine and disaster structures sit outside the rack'),
([101,105,106,107,108,109,110],'space hardware and missions sit outside the rack'),
([113,114,115,118,121,124],'industrial and vehicle hardware sits outside the rack'),
([128,129,130,131,132,133],'personal and health devices sit outside the rack'),
([134,135,136,185],'other standalone devices'),
([137,138,139,140],'protective and confinement systems kept apart'),
([173,177,179,180,181],'private standalone items unrelated to the rack'),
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
        elif k in Q or k in OWED or k in rec[inv]:
            why=OWED.get(k) or (Q[k]['note'] if k in Q else 'recorded partner')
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
done.append(['034',nm('034'),'004',nm('004'),'modeled','combos.py partners_by_invention','reverse pairing owed by an earlier batch'])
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
    st='modeled through its parent' if any(p in PI[i] for i in N) or p in PRIV else ('owed' if p in OWED or p in Q or p=='unmapped' else 'out with its parent')
    out.append([p,nm(p) if p in items else p,kd,c,st])
W('CATALOG-KNOBS.csv',['parent','parent_name','kind','count','status'],out)
print(len(done),len(owed))
