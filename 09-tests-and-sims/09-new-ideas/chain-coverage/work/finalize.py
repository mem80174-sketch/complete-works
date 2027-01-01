import json,re,collections
from overrides import OV
APPNO={'PPA-1':'64/204,907','PPA-2':'64/204,951','PPA-3':'64/204,976','PPA-4':'64/204,991','PPA-5':'64/205,008','PPA-6':'64/205,021','PPA-FS-A':'64/205,038','PPA-FS-B':'64/205,050','PPA-FS-C':'64/205,061','PPA-FS-D':'64/205,065','PPA-FS-E':'64/205,075','PPA-FS-F':'64/205,084','PPA-FS-G':'64/205,090','PPA-14':'64/205,094','PPA-15':'64/205,101','PPA-16':'64/205,358','PPA-17':'64/206,028','PPA-18':'64/206,175','PPA-20C':'64/209,170','PPA-19':'64/209,179','PPA-20A':'64/209,196','PPA-20B':'64/209,206','PN-4':'64/209,213','PN-3':'64/209,221','PN-6':'64/209,228','PPA-20D':'64/209,236','PN-7':'64/209,246'}
L=json.load(open('ledger.json'))
byid={e['id']:e for e in L}
for e in L:
    if e['kind']=='ROW' and e.get('row') in OV:
        st,app,q=OV[e['row']]
        e['status']={'FILED':'FILED','GENERAL':'GENERAL','GAP':'GAP','SEALED':'SEALED','NOT-A-PRODUCT':'NOT-A-PRODUCT'}[st]
        e['review']='manual ( grep check)'
        if app: e['match']={'app':app,'appno':APPNO.get(app,''),'quote':q,'score':None}
        elif st in('GAP','SEALED','NOT-A-PRODUCT'): e['match']={'app':'','appno':'','quote':q,'score':None}
    else:
        e.setdefault('review','auto term-match (counsel to confirm)')
# versions inherit SEALED/NOT-A-PRODUCT? no; but a version whose only parents are sealed rows stays as is.
# known chain links from COVERAGE-RACK-SUPERLINK- and -
K=[
 ('K1','Rack feet and rack pads (the rack pieces, feet, pads) as their own rack accessory, every C/M/P mode','"?"',' (P08), '),
 ('K2','Wrap covering the feet, pads, rack pieces and the whole rack (and rack contents in containers or walls), "or most of what you could"','(same message) "?"',' (P08), '),
 ('K3','Almost-closed stacked pipe/tunnel with a top vent strip or slot to vent heat (lesser mode between the half-pipe/open-top stack and the closed pipe)','"."',', Nov 28, 2026 (logged )'),
 ('K4',', applied to the GPU / instruction set / rack unit (fewer parts like HBM, GPU, CPU on the rack)','". ... . ... ."',' Q5, '),
 ('K5','No-light case and smaller versions of the light-only path / cup-stack split (for small parts), with diodes where they help','"."',', Nov 27-28, 2026 (logged )'),
 ('K6','Capsule-shaped shipping container named as a container shape (today only "other best-fit" in FS-G); 5-cup group named in a claim (spec already has ?"',', Nov 30, 2026, evening PT'),
 ('K7','Tiny-piece safety nets: catch, collect and predict pieces about to drop or fall off; packing more number into a single space','"."',' Q2, '),
]
for kid,name,w,src in K:
    st='GAP'
    q=''
    if kid=='K6': st='GENERAL'; q='FS-G: sphere and "other best-fit" shapes; PPA-16 [0022]-[0023], FIG. 4 name the 5-cup group'
    L.append({'id':kid,'kind':'CHAIN-LINK','name':name,'words':w,'words_src':src,'status':st,'match':{'app':'PPA-FS-G / PPA-16' if kid=='K6' else '','appno':'','quote':q,'score':None},'chosen':'COVERAGE-RACK-SUPERLINK- check; - follow-up; combine  knobs HSTACKCUP1 / light-only #261' ,'weight':40,'review':'manual ( memo + )'})
# market position for every chain member
for e in L:
    e.setdefault('market',[])
tiers=json.load(open('/workspace/legal/09-new-ideas/run-full-phase1-/step4/TIERS-ALL-ITEMS-.json'))
pos={'C':'just under / equal to today\'s market (floor)','M':'equal to / a bit over today\'s market','P':'above today\'s market (best)'}
json.dump(L,open('ledger-final.json','w'),indent=0)
c=collections.Counter(e['status'].split(' (')[0].split(' —')[0] for e in L)
print(len(L),c)
print(collections.Counter((e['kind'],e['status'].split(' (')[0][:14]) for e in L))
