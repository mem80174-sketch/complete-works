import json, csv, re, os
H=os.path.dirname(os.path.abspath(__file__))
W=json.load(open(H+'/private/words_raw.json'))
D=open('/workspace/legal/day-one-rebuild-2026-12-29/dossiers/039-hex-game-console.md').read+open('/workspace/legal/day-one-rebuild-2026-12-29/dossiers/041-floating-console.md').read
acc={}
for m in re.finditer(r'### (\S+) \|[^\n]*\n((?:(?!###).)*)',D,re.S):
    a=re.search(r"optional proposals? accepted: (.*)",m.group(2))
    if a: acc[m.group(1)]=a.group(1)
rules=[
 (r'levitat|float|hover|diamagnet|maglev|anti grav','levitation and floating support','float_model.py'),
 (r'drone','relay drone','ecosystem.py drone; float_model.py accessories'),
 (r'flip|fold','flip and fold screens','float_model.py accessories; partners.py 040'),
 (r'starlink|satellite|s link|mesh|ground net|phone','satellite, phone and ground mesh','ecosystem.py satlink and mesh'),
 (r'ray trac|tracing|4k|frame|graphics|performance|pc killer|desktop fight|compute','graphics performance','versions.py graphics; partners.py 008'),
 (r'tandem|boost|overclock','PC tandem boost','versions.py tandem'),
 (r'cartridge|bay|slot|pocket|strap|shutter|bulge|atm card|gravity|spring|piston|m\.2|nvme|storage','cartridges, bays and storage','ecosystem.py cartridges'),
 (r'holster|arm strap','forearm holsters','ecosystem.py controllers holster'),
 (r'keyboard|\bkb\b|mouse|kick ?stand','split keyboard and mouse','ecosystem.py keyboard; retest.py keyboard_mu'),
 (r'controller|stick|button|trigger|trig|bumper|grip|thumb|tank|morph|lefty|lefties|pinky|skirt|mound','controllers','ecosystem.py controllers'),
 (r'handheld|companion|screen|monitor|display|projection|holo','screens and projection','ecosystem.py screens; partners.py 040, 128'),
 (r'cable|dc\b|power supply|freed|free space','outside DC supply and super cable','versions.py power; partners.py 010'),
 (r'fan|vent|airflow|cool|heat|fin|dust|louver|noise|quiet','cooling, fans, dust and noise','versions.py bodies, layouts, fan_timing, dust'),
 (r'hex|diamond|shape|slope|incline|taper|150|145|shell|ripple|riblet|vertices|base','console shape','versions.py shells; retest.py'),
 (r'weight|heavy|light','weight','versions.py mass; retest.py ribbed'),
 (r'tamper|resin|pott|erase|security|secure','tamper and security','partners.py 025, 049'),
 (r'hyperid|crystal|gem|gel','crystal, HyperID and GEM','partners.py top_tier_compute'),
 (r'holdgate|lightgate|diode|cleaner','HoldGate, LightGate and energy cleaning','partners.py 001, 018, LEVER-REUSE'),
 (r'golden|fib|chaos','golden ratio, Fibonacci and chaos','partners.py 043, 020'),
 (r'actuator','actuators','ecosystem.py eject_J'),
 (r'\bold\b|legacy|converter|troph|save|memor','legacy converters and saves','ecosystem.py legacy, library'),
 (r'offline|online|account|library|game only|game stuff','offline-first and game-only modes','ecosystem.py library'),
 (r'charg|jack|port|speaker','charging and ports','ecosystem.py charge_eff'),
 (r'\bmats?\b|material','materials','partners.py 122, 123'),
 (r'syldrun','Syldrun control layer','partners.py 006'),
 (r'engine|battery|fuel|reuse','engine, battery, fuel and reuse','partners.py 102-126, LEVER-REUSE'),
 (r'tier|teir|secret','tier split','versions.py retail; partners.py top_tier_compute'),
]
special={'':('use the best combo','search.py'),'':('whole ecosystem','ecosystem.py'),'':('mesh improves with more users','ecosystem.py mesh'),
 '':('inverted slot kept','ecosystem.py bays inverted'),'':('game-only mode approval','ecosystem.py library'),
 '':('mesh approval','ecosystem.py mesh'),'':('mesh approval','ecosystem.py mesh'),'':('accepted console proposals','ecosystem.py'),'':('keyboard symbols for another app','not modeled: about another invention'),
 'card@2747':('safety switch for a laser controller','not modeled: about another invention'),
 'card@11722':('spider hover drops','not modeled: about another invention'),
 '':('historical levitation speculation','not modeled: no physical mechanism given'),
 '':('sound and levitation speculation','not modeled: no physical mechanism given'),
 '':('tube track','not modeled: about another invention'),
 '':('flying craft idea','float_model.py diamagnetic and fluid; craft itself is private'),
 '':('controller colors and markings','not modeled: appearance choice'),
 '':('controller markings','not modeled: appearance choice'),'':('controller colors','not modeled: appearance choice'),
 '':('controller colors','not modeled: appearance choice'),'':('controller colors','not modeled: appearance choice'),
 '':('controller colors','not modeled: appearance choice'),'':('controller colors','not modeled: appearance choice'),
 '':('controller colors','not modeled: appearance choice'),'':('controller colors','not modeled: appearance choice'),
 '':('licensing to Valve','not modeled: business choice'),'':('bundles','not modeled: sales packaging'),
 '':('a la carte bundles','not modeled: sales packaging'),'':('a la carte bundles','not modeled: sales packaging'),
 '':('no separate PC','not modeled: business choice'),'':('drawing scope','not modeled: patent process'),
 '':('design control','not modeled: licensing choice'),'':('contract design rights','not modeled: licensing choice'),
 '':('docket name','not modeled: filing process'),'':('test polyhedra on other inventions','COMBOS-OWED: polyhedra on other inventions'),
 '':('apply all the principles to the shape','search.py; partners.py'),
 '':('Syldrun in every test','partners.py 006'),'':('standalone and tie-ins','combination-screen.csv'),
 '':('engine, battery, fuel, reuse','partners.py 102-126, LEVER-REUSE'),'':('engine, battery, fuel','partners.py 102-126'),
 '':('include sealed and unfiled','combination-screen.csv'),'':('tiers','search.py tiers'),'':('Tier P','partners.py top_tier_compute'),
 '':('bundle 10 and 11 materials and HelioMesh','partners.py 122, 123, 100; private later-knob list'),
 '':('parts and tiers','search.py tiers'),'':('hex shape with controllers, drones, flip screens','search.py combined; float_model.py accessories'),
 '':('shield excluded from floating console','search.py tiers exclude shield'),
 '':('own GPU and HBM','partners.py 008'),'':('noise reshaping','partners.py 084'),
 '':('HoldGate and LightGate','partners.py 001, 018'),'':('stray diodes and energy cleaners','partners.py 018, LEVER-REUSE'),
 '':('golden, chaos, Fibonacci','partners.py 043, 020'),'':('adjustable grips and interlock','ecosystem.py controllers fit; partners.py 112'),
 '':('fan timing','versions.py fan_timing, top_flow'),'':('positive overflow','versions.py top_flow'),
 '':('dual DC inlets','versions.py power dual_inlet'),'':('actuators','ecosystem.py eject_J'),
 '':('diamagnetic levitation','float_model.py diamagnetic'),
 '':('larger cartridge fit','ecosystem.py cartridges'),'':('cartridges used as storage','versions.py power storage_fill'),
 '':('split screen','partners.py 040'),'':('screen wobble','retest.py screen_tip_N; float_model.py accessories'),
 '':('snap-in joint','ecosystem.py controllers tank_morph'),'':('hybrid console PC','versions.py tandem; search.py'),
 '':('comparison with high class PC','versions.py graphics'),
 '':('separate console and screen cooling','partners.py 040'),'':('separate console and screen cooling','partners.py 040'),
}
priv_ids=set
import csv as c2
for i in c2.DictReader(open('/workspace/legal/day-one-rebuild-2026-12-29/tests/all-things/ITEMS.csv')):
    if i['kind']=='dossier' and i['private']=='yes': priv_ids.add(int(i['id']))
pub=[];prv=[]
for o in W:
    tags=[int(x) for x in re.findall(r'(?:^|; )(\d+) ',o['inv'])]
    t=o['text']; tl=(t+' '+o['note']).lower
    if o['id'] in special: idea,where=special[o['id']]
    elif o['cat'].startswith('chat'): idea,where='chat','not modeled: chat only'
    elif o['note'] in ('outreach','filing','catch-up filing','filing checklist','filing records','disclosure','pinned post','usage','security') or o['id'].startswith('card@') and o['id']!='card@30673':
        idea,where=o['note'] or 'card answer','not modeled: filing, outreach or process'
    elif o['note'] in ('curve and backplate','center stand','stand designs','wave link','more holes','spreader head','frayed ends','drop LP4E','restore gas') or o['note'].startswith('cone and honeycomb') or o['id'] in ('',''):
        idea,where=o['note'] or 'display option','not modeled: display-only detail belongs to the display test'
    elif o['id']=='card@30673': idea,where='relay drone drawing kept','ecosystem.py drone'
    elif o['why']=='session' and not set(tags)&{39,40,41,42,10,11,14,16,25}: idea,where=o['note'] or 'neighboring message','not modeled: about another invention'
    elif o['cat']=='instruction' and len(t)<90 and o['id'] not in acc: idea,where=o['note'] or 'process instruction','not modeled: process or status'
    elif t.startswith('http') or t.startswith('['): idea,where=o['note'] or 'shared post','not modeled: shared link only'
    else:
        hits=[(a,b) for p,a,b in rules if re.search(p,tl)]
        if hits:
            idea='; '.join(a for a,_ in hits[:3]); where='; '.join(dict.fromkeys(b for _,b in hits[:3]))
            if tags==[40] or (40 in tags and 39 not in tags and 41 not in tags and not re.search('console',tl)):
                where='partners.py 040 (display partner); display-only detail belongs to the display test'
        elif o['id'] in acc: idea,where=acc[o['id']],'versions.py or ecosystem.py'
        else: idea,where=o['note'] or 'approval or follow-up','not modeled: approval or follow-up without new design content'
    if o['id'] in acc: idea+=' | accepted: '+acc[o['id']]
    row=dict(id=o['id'],idea=idea,where_modeled_or_why_not=where,source=o['why'],time_pt=o['time'])
    (prv if set(tags)&priv_ids and not set(tags)&{39,41} else pub).append(row)
for fn,rows in (('WORDS-USED.csv',pub),('private/WORDS-USED-PRIVATE.csv',prv)):
    with open(H+'/'+fn,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader; w.writerows(rows)
n=sum(not r['where_modeled_or_why_not'].startswith('not') for r in pub+prv)
print(len(pub),len(prv),'modeled',n)
