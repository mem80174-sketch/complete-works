#!/usr/bin/env python3
"""Sunday Dec 20 2026 full-ALL Step 4 catalog build (///).
Base: reproduced / catalog (3113 items incl. all 450 inventions-master rows, materials, sealed/TS/nuclear pointers).
Adds: Sunday Dec 20 the items as individual knobs, and every words-log message (day one through ) that is an idea/instruction
and not cited or content-matched to a catalog item, as its own message knob (full-master ingest). Private texts stay in private files."""
import sys, json, re, csv, math, collections, os
import numpy as np
sys.path.insert(0, 'repo-path/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import step4_loader as L
G='repo-path/legal/'
H=G+'09-new-ideas/run-step4-all3-quantum-/item-level-/'
PRIV=G+'trade-secrets-private/step4-item-level-/'
m=json.load(open(H+'reproduced-meta-ITEM-LEVEL-.json'))
z=np.load(H+'reproduced-arrays-ITEM-LEVEL-.npz')
ids=list(m['ids']); desc=list(m['desc']); origin=list(m['origin'])
X0=z['X']; ispriv0=z['ispriv'].astype(bool); ispub0=z['ispub'].astype(bool)

TAG={'make':r'mold|cast|print|fab|making|manufactur|lithograph|etch|weld|fus(e|ing)|forge|assembl|factory|build',
'thin':r'thin|small|tiny|micro|nano|film|layer|coat|pinhole|stretch',
'light':r'light|laser|prism|optic|photon|colou?r|pixel|phosphor|fps',
'electron':r'electron|beam|charge|\bion|plasma|polar|magnet|coil|field|crt|deflect|trap',
'heat':r'heat|cool|therm|refreeze|radiat|\bice\b|pykrete',
'energy':r'power|energy|store|battery|cube|charger|pocket|fuel|solar|convert',
'compute':r'core|cpu|gpu|hbm|chip|compute|serdes|adc|dac|memory|rack|cuda|code|software|agent|pr\b|skill',
'security':r'syldrun|kill|secur|lock|\bkey|bait|observer|stamp|quarantine|bubble|shadow|marked|undo|asks? (first|before)|reproduc|control layer',
'sense':r'sens|detect|measur|radar|sonar|probe|\bmap|scan|echo|warn',
'bio':r'food|farm|crop|plant|greenhouse|hungry|water|cell|gene|bio',
'mobility':r'vehicle|truck|\bcar\b|trailer|drive|autonom|robot|ship|carrier|spider|arm|leg|omni|wheel',
'structure':r'building|tower|factory|container|frame|hull|module|campus|hexag|chassis|stone|clamp',
'mats':r'\bmat|material|metal|alloy|ceramic|polymer|gel|foam|crystal|glass|supercond|stretch',
'space':r'space|orbit|mars|satellite|deep',
'path':r'path|cable|channel|pipe|hose|lane|route|link|superlink|h-tree|shield'}
T=list(TAG)
def tagvec(txt):
    s=txt.lower; return np.array([1.0 if re.search(TAG[t],s) else 0.0 for t in T])
# verify tagging reproduces stored X for base items
mism=sum(1 for i in range(len(ids)) if not np.array_equal(tagvec(desc[i]), X0[i]))
print('base tag mismatches', mism, 'of', len(ids))

# ---------- Sunday the items (each individually) ----------
SUN=[
('SUN-HM-BROAD-7778','HelioMesh broadened: ','','2026-12-20','the'),
('SUN-HM-AID-7778','HelioMesh aid unit with : fuel, storage, supplies, breathable place for 4 people tightly while they wait for rescue','','2026-12-20','the'),
('SUN-HM-PRIME-322','HelioMesh Prime chain link: basic satellites deployed close to sun, store sun energy, when full send to next satellite all the way back to large one orbiting earth and semi large round moon, beam power down to cities','/','2026-11-26','the'),
('SUN-HM-V2-7772','HelioMesh V2 space solar power relay; V2 not filed; reflector swarm, pass-through relays, single conversion','','2026-12-20','the'),
('SUN-SUNREACH-4232','Sunreach new name for HelioMesh; both beam power to earth, Texas hub','/','2026-12-03','the'),
('SUN-TUGS-8847','solar-electric space tugs LEO to GEO delivery (PN-8H 8847/8885)','','2026-11-26','the'),
('SUN-LUNAR-ICE-8880','Moon-hub lunar polar ice to water and oxygen in space (PN-8H 8880)','PN-8H','2026','the'),
('SUN-VACELEC-8886','radiation-hardened nanoscale vacuum-channel control electronics (PN-8H 8886)','PN-8H','2026','the'),
('SUN-ROCKET-FEED','decoupled fail-independent hybrid rocket feed, post-unload solar-arm recharger, diamond compound-eye concentrator','Dec 11 study','2026-12-11','the'),
('SUN-ROCKET-NOZZLE-58','high-intake rocket engine and multi-profile inner and outer aerodynamic nozzle (#58 #395 #398)','PN-8H','2026','the'),
('SUN-Q-CPU-CORE-36','normal cpu and core; hybrid CPU-plus-qubit core and how it works with the qubits (#36)','','2026-12-20','the'),
('SUN-Q-341-FLIP','trapped-ion #341: add pressure, chemical vapor erasure, while trapped flip the electrons on/off to help','','2026-11-27','the'),
('SUN-Q-8800-8834','qubit versions 8800 through 8834: prism amber spread, more sensors vote, getter textures, mats fluids gels, capsule, pill form, hollow hexcomb, Swiss cheese holes, double jacket, both-ends MLI jacket','PN-8H','2026-11-27','the'),
('SUN-Q-LOPSIDED-MOLD','Dec 17 lopsided-yet-uniform qubits, molds, filled stress points, angles and arches','-','2026-12-17','the'),
('SUN-Q-FUNNEL-7537','plate or cone funnel where protons or electrons enter to always get them','','2026-12-18','the'),
('SUN-Q-PRISM-7538',' ','','2026-12-18','the'),
('SUN-AI-VISION-385','AI vision that lets AI really see (open interface only; unfiled details private)','packet-385','2026','the'),
('SUN-HOLO-GEARLESS','3d holo touchable; holo doing that without needing gear (open interface only; unfiled details private)','','2026-12-18','the'),
('SUN-SYLDRUN-SEC','Syldrun control layer and security role: thermal timing, burst scheduling, safety containment, tamper protection','','2026-11-21','the'),
('SUN-DRONE-6698','console relay drone: fly above location and sit, signal booster or traffic cop, syncs with console and handheld, GPS, recharge or wireless recharge','','2026-12-14','the'),
('SUN-CONV-RULE-7791',', convert to file','','2026-12-20','the instruction'),
('SUN-TIERS-7805','; C/M/P tiers; all options stay in filings','/','2026-12-20','the instruction'),
]
# civilian conversions from the recorded inventions
CONV=[
('SUN-CIV-DROP-POD','civilian orbital-to-ground disaster-relief supply drop pod (civilian version for sealed S-F5 orbital delivery)','UNF-001 Part 10'),
('SUN-CIV-WATER-CONDUIT',' to water areas that need it; civilian drought relief (civilian version for sealed S-F7)',''),
('SUN-CIV-BUOYS','civilian hurricane stoppers: harness, disrupt, disperse, reroute, weaken; ocean-surface cooling buoys (civilian version for sealed S-H)',' row#320'),
('SUN-CIV-SINTER','enclosed solar-thermal regolith sintering furnace on lunar power (civilian version for sealed S-L1 beam)','PN-8H 8880'),
('SUN-CIV-TRICKLE','cooperative distress rescue power to spacecraft in need, space rescue spiders (civilian version for sealed S-L2 beam)',''),
('SUN-CIV-SUNRING','peaceful civilian Sun Ring power collection (civilian counterpart for sealed S-M ring modes)',' row#323'),
]
new_ids=[]; new_desc=[]; new_org=[]; new_priv=[]; new_kind=[]
for k,d,o,dt,kind in SUN:
    new_ids.append(k); new_desc.append(d); new_org.append(f'{o} {dt}'); new_priv.append(False); new_kind.append('sunday the item')
for k,d,o in CONV:
    new_ids.append(k); new_desc.append(d); new_org.append(o); new_priv.append(False); new_kind.append('civilian conversion from the inventions')

# ---------- words log messages ----------
M=L.load
# private message texts
priv_terms=re.compile(r'trade secret|recipe|nuclear|sealed|weapon|missile|icbm|antimatter|stealth|warhead', re.I)
mp={}
for r in csv.DictReader(open(H+'MESSAGE-TO-ITEM-MAP-ITEM-LEVEL-DEC19.csv')):
    mp.setdefault(r['message_id'], r)
CHAT_RE = re.compile(r"^(ok|okay|yes|yeah|yep|nope|no|thanks|thank you|cool|nice|lol|haha|great|good|please|run|go|sure|awesome|perfect|wow|sweet|got it|sounds good|love it|ty|thx|hmm|huh|wait|what\??|why\??|how\??|ready\??|oh phew)[s!.,?\U00010000-\U0001ffff]*$", re.I)
def is_chat(txt):
    txt=txt.strip
    return (len(txt)<22 and bool(CHAT_RE.match(txt))) or (txt.endswith('?') and len(txt)<30 and not re.search(r'(quantum|qubit|ion|photonic|0/1|dome|prism|laser|cryo|syldrun|tamper|prior|patent|all 3|three)',txt,re.I))
STOP=set("please thanks thank you okay yes yeah yep nope sure cool nice great good check list file files pdf email gmail send sent draft drafts read write save saved update fix look see know think want need like just really maybe going let lets put get got give take keep tell ask try start stop done doing project-tooling bot lawyer claims claim drawings drawing pick reminder anything everything something nothing possible choices choice usage tiers search wait forget cover method uspto patents nonprovisional nda outreach company companies money time today tomorrow tonight morning night week the a an and or to of in on for with is are was were be been it its this that these those i me my you your we our they them the owner she the her at by from as so if then than but not do does did have has had can could would should will shall about into over under out up down all any more most very much many also too there here what which who whom whose when where why how".split)
def toks(t):
    return [w for w in re.findall(r'[a-z0-9][a-z0-9\-/]{2,}', t.lower) if w not in STOP]
# TF-IDF over catalog descriptions
docs=[toks(d) for d in desc]
df=collections.Counter(w for d in docs for w in set(d))
N=len(docs); idf={w:math.log(N/(1+c)) for w,c in df.items}
inv=collections.defaultdict(list)
for j,d in enumerate(docs):
    tf=collections.Counter(d); v={w:(1+math.log(c))*idf[w] for w,c in tf.items}
    nrm=math.sqrt(sum(x*x for x in v.values)) or 1
    for w,x in v.items: inv[w].append((j,x/nrm))
def content_match(txt):
    tf=collections.Counter(toks(txt)); v={w:(1+math.log(c))*idf[w] for w,c in tf.items if w in idf}
    if not v: return []
    nrm=math.sqrt(sum(x*x for x in v.values)) or 1
    dots=collections.defaultdict(float); shared=collections.defaultdict(list)
    for w,x in v.items:
        for j,iw in inv[w]: dots[j]+=x/nrm*iw; shared[j].append(w)
    best=[]
    for j,c in dots.items:
        sh=shared[j]; top=max(idf[w] for w in sh)
        if (c>=0.24 and len(sh)>=3 and top>=3.5) or (c>=0.34 and len(sh)>=2 and all(idf[w]>=4.2 for w in sh)):
            best.append((c,j))
    best.sort(reverse=True)
    return [j for c,j in best[:3]]

# citation map by t-id
tid_items=collections.defaultdict(set)
for j,(i,d,o) in enumerate(zip(ids,desc,origin)):
    for t in set(re.findall(r't\d{3,4}u', d+' '+o+' '+i)):
        tid_items[t].add(j)
msg_rows=[]; added_msgs=0; seen=set; DEC19_CONTENT=set
for idx,mm in enumerate(M):
    mid=mm['id']; txt=mm['txt'] or ''
    tids=re.findall(r't\d{3,4}u', mid+' '+mm.get('date',''))
    key=mid if mid not in seen else f'{mid}#{idx}'
    seen.add(mid)
    r=mp.get(mid)
    cited=set
    for t in tids: cited|=tid_items.get(t,set)
    priv=bool(priv_terms.search(txt))
    if is_chat(txt) or len(txt.strip)<12 or mid=='attachment' or txt.strip.startswith('Screenshot'):
        cls='chat or question-only'; how='chat rule'; items=sorted(cited)
    elif cited or (r and r['message_class'].startswith('idea/instruction cited')):
        cls='idea/instruction'; how='cited by catalog item id'; items=sorted(cited)
        if not items and r:
            items=[ids.index(x) for x in r['mapped_item_ids'].split if x in ids]
    else:
        cls='idea/instruction'; how='added as its own message knob'; items=[]
    if cls=='idea/instruction' and how=='added as its own message knob':
        k='MSG-'+key
        new_ids.append(k); new_desc.append(txt[:1500]); new_org.append(f'{mid} {mm.get("date","")}')
        new_priv.append(priv); new_kind.append('words-log message knob')
        items=[len(ids)+len(new_ids)-1]
    msg_rows.append(dict(seq=idx+1,message_id=key,date=mm.get('date',''),cls=cls,how=how,items=items,private=priv,txt=txt))
for r0 in msg_rows:
    if r0['how']!='cited by catalog item id' and r0['cls']!='chat or question-only':
        cm=content_match(r0['txt'])
        r0['content_match']=cm
        if cm: r0['how']='added as its own message knob (also content-matched to existing items)'
print('messages',len(M),'added message knobs',sum(1 for r in msg_rows if r['how']=='added as its own message knob'))
print(collections.Counter((r['cls'],r['how']) for r in msg_rows))
Xn=np.vstack([tagvec(d) for d in new_desc]) if new_desc else np.zeros((0,15))
np.savez('catalog-arrays.npz', X=np.vstack([X0,Xn]), ispriv=np.concatenate([ispriv0,np.array(new_priv,bool)]), ispub=np.concatenate([ispub0,np.zeros(len(new_ids),bool)]), neg0=z['neg'])
json.dump(dict(ids=ids+new_ids, desc=desc+new_desc, origin=origin+new_org, n_base=len(ids), new_kind=['base']*len(ids)+new_kind,
   new_priv=[bool(x) for x in ispriv0]+new_priv, rows=m['rows'], SEALROWS=m['SEALROWS'], TSROWS=m['TSROWS']), open('catalog-meta-PRIVATE.json','w'))
json.dump(msg_rows, open('message-map-PRIVATE.json','w'))
print('catalog size', len(ids)+len(new_ids))
