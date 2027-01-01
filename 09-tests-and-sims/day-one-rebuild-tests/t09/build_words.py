import json, csv, re, os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(os.path.dirname(H))
W=json.load(open(H+'/private/words_raw.json'))
D=open(R+'/dossiers/040-all-in-one-display.md').read+open(R+'/dossiers/128-interactive-holo.md').read
acc={}
for m in re.finditer(r'### (\S+) \|[^\n]*\n((?:(?!###|\n## ).)*)',D,re.S):
    body=' '.join(l for l in m.group(2).splitlines if l and not l.startswith('>'))
    if body: acc[m.group(1)]=body[:300]
S={
'':('crystal monitor','display.py place, media; partners.py 011'),
'':('projected 3D holoscreen as nice as a screen','holo.py v1_projected'),
'':('thick opaque vibrant 3D holoscreen','holo.py versions; partners.py 026'),
'':('screen and desktop for both all-in-ones','display.py combined; partners.py 006'),
'':('stretch crystal or HyperID into a screen','display.py media; partners.py 011, 014'),
'':('four compute placements','display.py place'),
'':('largest monitor sizes','display.py chimney 75'),
'':('tamper potting','partners.py 025'),'':('tamper sensors','partners.py 025'),'':('tamper required','partners.py 025'),
'':('cables, reuse, AC/DC for power loss','partners.py 010, 014, LEVER-REUSE'),
'':('do not mix HyperID and crystal if worse','partners.py 014'),
'':('light-power options','partners.py 014'),'':('light-power options','partners.py 014'),
'':('prism optic cable','partners.py 010'),'':('frayed ends','partners.py 010'),'':('fan spread and click-ins','partners.py 010'),
'':('drop superconducting chamber','not modeled: dropped by project'),'':('build chain','partners.py 010'),'':('cable claims','partners.py 010'),
'':('layered stack and vein trees','display.py stack, channels, media'),
'':('fan split','partners.py 010'),'':('double-sided screen','display.py chimney'),'':('joint','partners.py 010'),
'':('shared monitor','display.py chimney'),'':('insulation blocking light or data','display.py ins'),
'':('two visual layers per side','display.py stack N2'),'':('vein width and gas','display.py channels, media'),
'':('center-cooled stack','display.py stack center'),'':('broader vein range','display.py channels'),
'':('small crystal units in gel','partners.py 014'),
'':('DC outside','display.py dc'),'':('screen uses console DC','display.py dc'),'':('remove heat from screen','display.py dc'),
'':('three-way network switch','not modeled: software mode'),
'':('stand ideas','display.py stand'),'':('video on cable','display.py link'),'':('dual DC','display.py dc'),
'':('ports and volume','not modeled: standard ports'),
'':('flat vs curved','display.py curve, stand'),'':('ports in stand','display.py stand'),
'':('double concave wedge projection','display.py wedge'),'':('projection combos','display.py wedge, diffuser'),
'':('best curve','display.py curve'),'':('optional diffuser','display.py diffuser'),'':('mirrored is main','display.py curve'),
'':('single-sided with backplate','display.py single_chimney'),'':('800R and adjustable curve','display.py curve'),
'':('pinhole diffuser','display.py diffuser'),'':('honeycomb diffuser','display.py diffuser'),
'':('center stand','display.py stand'),'':('hybrid diffuser','display.py diffuser'),'':('retractable legs','display.py stand legs'),
'':('hex stand','display.py stand hex'),'':('low steps','display.py stand hex_rise'),'':('lowest stand','display.py stand'),'':('stepped','display.py stand hex'),
'':('screen weight','display.py mass_sweep, search'),'':('true 4K','display.py gfx, link'),'':('companion screens','not modeled: console accessory tested in t08'),
'':('separate console and screen','display.py combined'),'':('4K 1000 nit 120-240 Hz','display.py link, peak_load'),
'':('spread layers','display.py chimney, texture'),'':('HoldGate and LightGate','partners.py 001, 018'),
'':('stray diodes and energy cleaners','display.py recover, teg'),'':('answers in filed and sealed','partners.py'),
'':('more holes','display.py chimney holes'),'':('heat strip','display.py chimney strip'),
'':('split fold','display.py split'),'':('three-way flip','display.py split'),'':('half wings','display.py split'),
'':('wobble','display.py wobble'),'':('gas restored','display.py media gas'),
'':('ray tracing','display.py gfx'),'':('carry ray tracing','display.py gfx; partners.py 047'),
'':('dome holoscreen','holo.py v2_single'),'':('retroreflectors, traps, laser filler, spin sweep','holo.py v2_single, laser, spin_sweep'),
'':('interactive real holo','holo.py versions'),'':('projectors and prism spheres','holo.py v2_single, lm_for_300'),
'':('eye ear nose','partners.py 131'),'':('combine with proposals','holo.py versions'),
'':('fading capsule afterglow','holo.py afterglow'),'':('3-6 spheres around hub','holo.py v3_cluster'),
'':('magnetic polarity grip','holo.py diamag'),'':('pyrolytic graphite shell','holo.py diamag'),
'':('many laser colors, black and white','holo.py laser'),'':('white plasma hue','holo.py laser'),
'':('senses with holo','partners.py 026, 131'),'':('replay and medical holo','partners.py 130'),
'':('snowflake six plus one','holo.py v3_cluster7'),
'':('static electricity','holo.py electro'),'':('static for holo','holo.py electro'),
'':('static screen and dust shell','holo.py v4_static, dust'),'':('harmless field','holo.py touch'),
'':('layered safety field','holo.py touch'),'':('grounded rod and compute','partners.py 011, 014, 016'),
'':('compute tie-in','partners.py 011, 014'),'':('HyperID and crystal, GEM optional','partners.py 011, 014, 016'),
'':('free air charge','holo.py ambient'),'':('picture','holo.py ambient'),'':('windy outdoors','holo.py ambient, electro'),
'':('adaptive brain','partners.py 006'),'':('main works alone','holo.py v4_static'),
'':('MRI projection','partners.py 130'),'':('3D scan projection','partners.py 130'),
'':('LED for holo','holo.py v5_led'),'':('other circuit parts','not modeled: generic circuit parts'),'':('for lots','not modeled: generic'),'':('all the things','combination-screen.csv'),
'':('does holo work','holo.py versions'),'':('eye safety pass','holo.py laser'),'':('touch ability','holo.py haptic'),'':('interactive touch','holo.py haptic'),
'':('FlexiVol comparison','holo.py flexivol'),'':('touchable 3D holo','holo.py flexivol'),
'':('HubWorld comparison','not modeled: camera perception model, not a display'),'':('holo without gear','holo.py versions'),
'':('charged light droplet toy','holo.py electro'),'':('for fun','not modeled: project said it is for fun'),
'':('fan timing','partners.py 043'),'':('optional materials','partners.py 123'),
'':('pixels anywhere with prism','partners.py 142'),'':('spreading pixels','partners.py 142'),'':('pixels spread','partners.py 142'),
'':('fade capsules with dots','holo.py afterglow'),'':('better screens and folding','display.py split'),
'':('diode lining','display.py recover'),'':('cleaner','display.py teg'),'':('reuse cleaners','display.py teg'),
'':('old-TV mechanisms','partners.py 145'),'':('old-TV uses','partners.py 145'),
'':('engine battery fuel reuse','partners.py 104, 111, LEVER-REUSE'),'':('engine battery fuel','partners.py 104, 111'),
 '':('rubber heat limit','display.py stack panel temperature'),
'':('split screen approval','display.py split'),'':('wobble margin approval','display.py wobble'),
'':('snowflake post','holo.py v3_cluster7'),'':('medical scan precision','partners.py 130'),
'':('AI vision check','partners.py 026'),'':('Step 4 should include all things','PRIOR-TESTS.csv; combination-screen.csv'),
'':('whether inventions solve the port problem','display.py dc, link'),
'':('Syldrun in every test','partners.py 006'),
}
rules=[(r'holo','holo','holo.py versions'),(r'stand|base|leg','stand','display.py stand'),(r'curve|concave','curve','display.py curve'),
 (r'diffus|pinhole|cone','diffuser','display.py diffuser'),(r'project','projection','display.py wedge'),
 (r'chimney|spread|hole','chimney','display.py chimney'),(r'vein|layer|stack|cool','layer stack','display.py stack'),
 (r'cable|\bdc\b|power','power and cable','display.py dc'),(r'weight|pound','weight','display.py mass_sweep'),
 (r'4k|ray trac|refresh|hz','picture and speed','display.py gfx, link'),(r'tamper|resin','tamper','partners.py 025'),
 (r'hyperid|crystal|gem|gel','crystal, HyperID, GEM','partners.py 011, 014, 016'),
 (r'capsule','capsules','holo.py afterglow'),(r'pixel|prism','pixels and prisms','partners.py 142'),
 (r'lightgate|holdgate|diode|cleaner|stray','light recovery','partners.py 001, 018, LEVER-REUSE'),
 (r'screen|monitor|display|\btv\b','display','display.py combined')]
priv=set(int(i['id']) for i in csv.DictReader(open(R+'/tests/all-things/ITEMS.csv')) if i['kind']=='dossier' and i['private']=='yes')
pub=[];prv=[]
for o in W:
    tags=[int(x) for x in re.findall(r'(?:^|; )(\d+) ',o['inv'])]
    t=o['text']; tl=(t+' '+o['note']+' '+acc.get(o['id'],'')).lower
    if o['id'] in S: idea,where=S[o['id']]
    elif o['why']=='sibling' and not re.search(r'screen|monitor|display|holo|\btv\b|weight|4k|ray trac',tl):
        idea,where=o['note'] or 'console message','not modeled: console-only, tested in t08'
    elif o['cat'].startswith('chat'): idea,where='chat','not modeled: chat only'
    elif o['note'] in ('outreach','filing','disclosure','prior art','usage') or (o['id'].startswith('card@')):
        idea,where=o['note'] or 'card answer','not modeled: filing, outreach or process'
    elif t.startswith('http') or t.startswith('['): idea,where=o['note'] or 'shared post','not modeled: shared link or screenshot only'
    elif o['why'] in ('session','keyword') and not set(tags)&{40,128,39,41,10,11,14,16,25}:
        idea,where=o['note'] or 'neighboring or keyword message','not modeled: about another invention'
    else:
        hits=[(a,b) for p,a,b in rules if re.search(p,tl)]
        if hits and (o['why']!='earlier idea' or re.search(r'capsule|pixel|prism|lightgate|holdgate|diode|cleaner|stray',tl)):
            idea='; '.join(a for a,_ in hits[:2]); where='; '.join(dict.fromkeys(b for _,b in hits[:2]))
        else: idea,where=o['note'] or 'approval or follow-up','not modeled: approval, status or follow-up without new design content'
    if o['id'] in acc: idea+=' | note: '+acc[o['id']]
    row=dict(id=o['id'],idea=idea.replace('\u2014','-').replace('\u2013','-'),where_modeled_or_why_not=where,source=o['why'],time_pt=o['time'])
    (prv if set(tags)&priv and not set(tags)&{40,128} else pub).append(row)
for fn,rows in (('WORDS-USED.csv',pub),('private/WORDS-USED-PRIVATE.csv',prv)):
    with open(H+'/'+fn,'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader; w.writerows(rows)
print(len(pub),len(prv),sum(not r['where_modeled_or_why_not'].startswith('not') for r in pub+prv))
