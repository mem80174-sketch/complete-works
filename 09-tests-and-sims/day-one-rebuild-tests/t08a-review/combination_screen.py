"""Two-way combination screen of the full day-one set for the HyperID tests."""
import csv, os, collections, re
HERE=os.path.dirname(os.path.abspath(__file__))
AT=os.path.join(os.path.dirname(HERE),'all-things')
items=list(csv.DictReader(open(os.path.join(AT,'ITEMS.csv'))))
links=list(csv.DictReader(open(os.path.join(AT,'LINKS.csv'))))
byid={i['id']:i for i in items}
L=collections.defaultdict(set)
for l in links:
    if l['item'] in ('014','015'): L[l['partner']].add(l['link_type'])
    if l['partner'] in ('014','015'): L[l['item']].add(l['link_type'])
MOD={
'001':'HoldGate: fire-on-change link energy','006':'Control layer: lookahead gating and cooling','007':'Flood, empty and seal: gravity circulation head',
'008':'Color-coded optical core: wavelength channels','009':'H-tree superlink: segment feed of crystal tunnels','010':'Super cable: fully wired power',
'011':'Crystal unit: alone and mixed','016':'GEM: graphite carrier and hybrid','017':'Crystal hyperlink: bridged units',
'018':'LightGate: optical buffer and recapture','019':'Air-gap computer: one-way entry','020':'Chaos cooling: alternating-turn channels and curved paths',
'022':'Self-refilling lanes: switched coolant lanes','024':'Four-mode computing: compute and memory fill','025':'Tamper-protected potted cores: coat resistance',
'032':'Tiny negative-exponent scaling: compact payload','034':'Three-tier interconnect: per-hop choice','035':'4 K quantum computer: cold-stage budget and color pairing',
'039':'Hex game console: core load','040':'All-in-one display: slab load','043':'Probe stack and golden-ratio timing','046':'Syldrun control layer',
'049':'Security hooks: fallback plane overhead','002':'Cone intake: superconducting intake','003':'Multi-lane signal paths: shorter routes','004':'Rack-edge storage: avoided cable loss',
'005':'Material regions: vessel wall choice','013':'Liquid cooling fin block: external cooler','021':'Heat-activated split cells: waste heat bound',
'023':'Tiny BA seed: hot spot spreading','112':'Meteorite-style interlocking layers: joint resistance','111':'Battery tech: ride-through energy','126':'Fuel and energy tech: fuel input',
'LEVER-REUSE':'Recapture and reuse loops'}
import json
PRIVMOD=json.load(open(os.path.join(HERE,'private','modeled.json')))
REOPEN={'012':'memory stick could be a memory module class in the container','051':'key-theft undo could protect the HyperID controller',
'053':'clean software libraries for the HyperID controller','054':'transfer platform could carry HyperID data across an air gap',
'098':'see-through relay is tied to the medium in the same filing','100':'HelioMesh could supply power to HyperID sites',
'102':'standing engine lever','103':'standing engine lever: HyperID control inside the engine','124':'radiation shielding could protect HyperID modules in space',
}
REOPEN.update(json.load(open(os.path.join(HERE,'private','reopen.json'))))
old={}
for fn in ('combination-screen.csv','private/combination-screen-private.csv'):
    p=os.path.join(os.path.dirname(HERE),'t08a',fn)
    for r in csv.DictReader(open(p)): old[r['n']]=r
pub=[];priv=[];owed=[];powed=[]
def clean(n): return re.sub(r'\s*\(#[^)]*\)','',n)
for i in items:
    if i['kind']!='dossier' or i['id'] in ('014','015'): continue
    n=i['id']; name=clean(i['name']); private=i['private']=='yes'
    src=', '.join(sorted(L.get(n,[])))
    o=old.get(n,{})
    if n in MOD or n in PRIVMOD:
        st='modeled'; why=MOD.get(n) or PRIVMOD[n]; d='both'
    elif i['weapon_excluded']=='yes':
        st='out'; why='weapon or weapons-adjacent item kept as a name only'; d=''
    elif o.get('status') in ('owed','modeled','in') or (L.get(n,set)-{'standing_lever'}):
        st='owed'; why=o.get('reason') or f'linked to HyperIDs by {src}'; d=o.get('direction') or 'both'
        if o.get('status') in ('modeled','in'): why=f'{name}: linked partner not rerun here'
        if 'no computing medium role' in why: why=f'{name}: recorded link ({src}) to HyperIDs not yet examined'
    elif n in REOPEN:
        st='owed'; why=REOPEN[n]; d='both'
    elif o.get('status')=='out':
        st='out'; why=o['reason']; d=''
    else:
        st='owed'; why=f'{name}: not yet screened for a HyperID interaction'; d='both'
    row=dict(n=n,name=name,status=st,direction=d,reason=why,source=src or 'full day-one set')
    (priv if private else pub).append(row)
    if st=='owed': (powed if private else owed).append(dict(invention='HyperIDs',partner=name,direction=d,why_relevant=why,source=src or 'full day-one set'))
for n,w in (('LEVER-REUSE',MOD['LEVER-REUSE']),):
    pub.append(dict(n=n,name='Recapture and reuse loops',status='modeled',direction='partner->HyperID',reason=w,source='standing lever'))
priv.append(dict(n='LEVER-MATS',name='The materials',status='modeled',direction='partner->HyperID',reason=PRIVMOD['LEVER-MATS'],source='standing lever'))
# catalog items, knobs, picks, materials, candidates: grouped by parent dossier
groups=collections.Counter; gstat={}
for i in items:
    if i['kind']=='dossier': continue
    par=i['mapped_dossier'] or i['parent'] or 'unmapped'
    groups[(par,i['kind'],i['private'])]+=1
st_of={r['n']:r['status'] for r in pub+priv}
grows=[]; gpriv=[]
for (par,kind,pv),c in sorted(groups.items):
    s=st_of.get(par,'owed' if par in ('014','015','unmapped') else 'owed')
    if par in ('014','015'): s='in model scope'
    elif s=='modeled': s='owed'
    row=dict(parent=par,parent_name=clean(byid[par]['name']) if par in byid else par,kind=kind,count=c,status=s)
    (gpriv if pv=='yes' else grows).append(row)
def w(fn,rows):
    with open(os.path.join(HERE,fn),'w',newline='') as f:
        cw=csv.DictWriter(f,fieldnames=list(rows[0].keys)); cw.writeheader; cw.writerows(rows)
done=[]
for r in csv.DictReader(open(os.path.join(AT,'COMBOS-OWED.csv'))):
    if r['partner'] in ('014','015') and r['invention'] in MOD:
        done.append(dict(earlier_batch=r['batch'],invention=clean(r['invention_name']),partner=clean(r['partner_name']),modeled_as=MOD[r['invention']]))
w('COMBOS-DONE.csv',done)
w('combination-screen.csv',pub); w('COMBOS-OWED.csv',owed); w('private/combination-screen-private.csv',priv); w('private/COMBOS-OWED-private.csv',powed)
w('catalog-and-knob-screen.csv',grows); w('private/catalog-and-knob-screen-private.csv',gpriv)
print(collections.Counter(r['status'] for r in pub), collections.Counter(r['status'] for r in priv))
print(sum(r['count'] for r in grows+gpriv), collections.Counter(r['status'] for r in grows+gpriv))
print([r['name'] for r in pub+priv if 'not yet screened' in r['reason']])
