import csv, os, json, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A='/workspace/legal/day-one-rebuild-2026-12-29/tests/all-things/'
items={i['id']:i for i in csv.DictReader(open(A+'ITEMS.csv'))}
links=list(csv.DictReader(open(A+'LINKS.csv')))
N=['001','002','003']
PI=json.load(open('raw/partners_by_invention.json')); Q=json.load(open('raw/partners.json'))
rec=collections.defaultdict(set)
for l in links:
    if l['item'] in N and l['standing_lever']!='yes' and l['link_type'] in ('works_with','his_message','dossier_names','message_map_tag'):
        rec[l['item']].add(l['partner'])
OWED={'017':'crystal hyperlink optical path','025':'tamper protection on the package','031':'underlane number format changes traffic','032':'scaling format changes traffic',
'033':'roots and veins routing','039':'console as host','040':'display as host','041':'device as host','043':'golden-ratio timing on paths','044':'two-note split path',
'045':'prism-face spacer optics','047':'runtime traffic','048':'runtime traffic','049':'security hooks on links','059':'sealed control layer',
'069':'ice module cooling','071':'water system for cooling','072':'solar supply','073':'manufacturing','100':'HelioMesh compute links',
'120':'power conversion','141':'small improvements','144':'short idea list','145':'cross-cutting ideas','174':'Mobius layout','183':'private notes'}
for k in range(146,173): OWED['%03d'%k]='material or making method could change conductor, waveguide or cooling properties'
OWED['175']='HyperID making method sets HyperID properties'
GROUPS=[
(range(50,54),'software protection layers run above the link'),
(range(54,59),'security hardware and firmware sit above the link'),
(range(60,67),'robots and construction fleets sit outside the package'),
([67,68,70],'building and hull structures sit outside the package'),
([74,75,77,78,79],'building heating, water and waste systems sit outside the rack'),
(range(80,86),'civil works and sites sit outside the rack'),
([86,87,88,89,90,91,92],'ship and stabilization systems sit outside the rack'),
([93,94,95,96,97,98,99],'marine and disaster structures sit outside the rack'),
([101,105,106,107,108,109,110],'space hardware and missions sit outside the rack'),
([112,113,114,115,117,118,119],'industrial and vehicle hardware sits outside the rack'),
([121,122,123,124,125,128,129],'process and home devices sit outside the rack'),
([130,131,132,133,134,135,136],'health and personal devices sit outside the rack'),
([137,138,139,140,143,42,127],'protective, nuclear and standalone systems kept apart'),
([173,176,177,179,180,181,182],'private standalone items unrelated to the package'),
([184,185,186,187],'other private standalone items'),
]
G={}
for r,why in GROUPS:
    for n in r: G['%03d'%n]=why
G.update({'178':'name only','N3':'name only, excluded','N1':'movie app','N6':'toy idea'})
OWED['N4']='quantum chain link'
OWED.update({'060':'spider factory could make thinner stack shapes','089':'wave counter named with HoldGate','121':'refinery shares a tagged message','131':'anatomy sensing names HoldGate','127':'civilian nuclear as site power, conceptual','182':'heat floor names HoldGate'})
ids=[k for k,v in items.items() if v['kind'] in ('dossier','candidate')]
rows=[]; owed=[]; done=[]
def nm(k):
    it=items[k]; s=it['name'] if it['private']!='yes' else 'private item '+k
    return s.replace('\u2014','-').replace('\u2013','-')
for k in ids:
    row={'n':k,'title':nm(k)}
    for inv in N:
        if k==inv: v='n/a'
        elif k in PI[inv]:
            note=Q[k]['note']; v='in: modeled, '+note
            done.append([inv,nm(inv),k,nm(k),'modeled','combos.py partners_by_invention',note])
        elif k in Q or k in OWED or k in rec[inv]:
            why=OWED.get(k) or (Q[k]['note'] if k in Q else 'recorded partner')
            v='in: not modeled yet, '+why
            owed.append([inv,k,'both',why,'tests/all-things/LINKS.csv' if k in rec[inv] else 'screen'])
        else: v='out: '+G[k]
        row['for_'+inv]=v
    rows.append(row)
for lv,why,m in (('LEVER-REUSE','light and heat recapture','combos.py'),('LEVER-MATS','conductor and waveguide property sweeps','private/private_model.py')):
    row={'n':lv,'title':lv}
    for inv in N:
        row['for_'+inv]='in: modeled, '+why; done.append([inv,nm(inv),lv,lv,'modeled',m,why])
    rows.append(row)
# earlier owed pairings in the other direction
for a,b in (('013','001'),('016','001'),('034','003')):
    done.append([a,nm(a),b,nm(b),'modeled','combos.py partners_by_invention','reverse pairing owed by an earlier batch'])
with open('combination-screen.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['n','title']+['for_'+i for i in N]); w.writeheader(); w.writerows(rows)
with open('COMBOS-OWED.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['invention','partner','direction','why_relevant','source']); w.writerows(owed)
with open('COMBOS-DONE.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['invention','invention_name','partner','partner_name','status','model','note']); w.writerows(done)
# catalog items, knobs, picks, materials
cnt=collections.Counter((i['mapped_dossier'] or i['parent'] or 'unmapped',i['kind']) for i in items.values() if i['kind'] not in ('dossier','candidate'))
with open('CATALOG-KNOBS.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['parent','parent_name','kind','count','status'])
    for (p,kd),c in sorted(cnt.items()):
        st='modeled through its parent' if any(p in PI[i] for i in N) else ('owed' if p in OWED or p in Q or p=='unmapped' else 'out with its parent')
        w.writerow([p,nm(p) if p in items else p,kd,c,st])
print(len(done),len(owed))
