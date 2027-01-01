import csv, json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
O=json.load(open('private/words_raw.json'))
K={
'':('sealed vacuum-kept water reserve at HQ or manufacturing with backup generator, for the water plan','water.py jacket and headspace cases; partners.py 085'),
'':('reserve can be shipped out','water.py ship'),
'':('non-microbial lining so clean water stays safe','water.py lining kill break-even; system.py water_search'),
'':('standard government decon practice, better if no added cost','water.py decon baseline and combined'),
'':('cellular breakdown with cleaners and vortex bath','water.py decon vortex and enzyme'),
'':('ions for decontamination','water.py decon ions'),
'':('decon needs tests and sims','water.py decon'),
'':('decon may be first-time words','water.py decon'),
'':('carrier flies desalination pack with new engines or batteries','partners.py 061, 086, 103'),
'':('canal-lock section doors','partners.py 085 sections'),
'':('master flush','partners.py 085 gravity flush'),
'':('surface points for flush','partners.py 085'),
'':('nose and eye sensors','partners.py 008'),
'':('sensors on every item they apply to','partners.py 008'),
'':('water plan and space water','partners.py 085, 109'),
'':('original water plan with storage, desalination and transport facility','system.py water_combined'),
'':('improve water plan with all the inventions','partners.py 087 set'),
'':('flood water filtered to drink','partners.py 075'),
'':('ocean tunnel to crater-sea city','partners.py 082'),
'':('reusable power for data centers and cities','wellspring.py'),
'':('fix every compute bottleneck','wellspring.py; partners.py 001'),
'':('deep water-filled holes for cooling','partners.py 142'),
'':('space power packs','partners.py 072'),
'':('as much power as possible','partners.py 072, 100'),
'':('keep older versions','wellspring.py versions'),
'':('pykrete mats for cooling','partners.py 069'),
'':('two-store pack and waste heat to food farm','wellspring.py two_store; partners.py 136'),
'':('campus as bridge while waiting for grid and heat reuse','wellspring.py time value'),
'':('battery-to-grid on power supply and DC unit; cooling at hottest spots','partners.py 145; wellspring.py later_cooling'),
'':('the build order','wellspring.py build_order'),
'':('factory-made test-chosen cooling loop, possibly breathable, run by Syldrun','partners.py 125, 143, 046'),
'':('Wellspring with Dataplex and fast building','partners.py 076, 067'),
'logB-5201':('LFP now, sodium-ion next','wellspring.py two_store'),
'':('freezer-style cooling enhanced with the items','partners.py 069'),
'':('heating and cooling gels, liquids, gases','partners.py 016, 125'),
'':('safer heat and cool materials','partners.py 125'),
'':('counter agents for heat','partners.py 125'),
'':('pykrete and new mats encasing','partners.py 069'),
'':('containers as freezers','partners.py 007'),
'':('outside power sources','partners.py 100, 126'),
'':('vault cooling and flood water power','partners.py 075'),
'':('HelioMesh and Sunreach beam power','partners.py 072, 100'),
'':('Sunreach and HelioMesh','partners.py 072, 100'),
'':('Syldrun in every test','partners.py 046'),
'':('engine, battery, fuel tech','partners.py 103, 104, 111, 116, 126'),
'':('engine, battery, fuel tech','partners.py 103, 104, 111, 116, 126'),
'':('canals and locks','partners.py 085'),
'card@11923':('campus build order choice','wellspring.py build_order'),
'':('campus build order choice','wellspring.py build_order'),
'card@11573':('ground desalination','partners.py 085'),
'card@11604':('water swaps, surplus power desalination','partners.py 085'),
'':('scale from smallest to largest','water.py units_sweep'),
'':('combine both ways','partners.py both directions'),
'':('include all inventions including qubits','partners.py 035'),
'':('C M P tiers','wellspring.py versions'),
'':('water choices 129 to 136','partners.py 085'),
'':('units carry supply and recharge','partners.py 111, 126'),
'':('standard methods if needed','wellspring.py baselines'),
'':('gravity plus nearby waste place','partners.py 099, 078'),
'':('data under existing places','partners.py 076'),
'':('pipes for the city center','partners.py 079'),
'':('all-in-one wraps inside a container for data centers','partners.py 007, 011'),
'':('data center city with steel plants','owed: steel furnace pairing'),
'':('retired the analysis drafts','water.py retired_TW16'),
}
rules=[
 (r'vacuum','vacuum use','water.py vacuum_sweep'),
 (r'desal|drink|water','water supply','partners.py 085'),
 (r'pykrete|ice','ice cooling','partners.py 069'),
 (r'cool|heat|thermal','cooling and heat','wellspring.py cooling'),
 (r'batter|power|energy|solar|grid','power and storage','wellspring.py dispatch'),
 (r'farm|food|greenhouse','farm heat reuse','partners.py 136'),
 (r'dataplex|shelter|underground|buried','Dataplex and shelter','partners.py 076'),
 (r'syldrun|control','control layer','partners.py 046'),
 (r'build|construct|factory','building','partners.py 067'),
 (r'mat|material|gel','materials','partners.py 125'),
 (r'combo|combin|all my|everything|improve','combine all the inventions','partners.py and system.py search'),
 (r'tier|option|version','keep tiers and options','wellspring.py and water.py versions'),
]
rows=[]
for o in O:
    i=o['id']; t=o['text']
    if i in K: idea,where=K[i]
    elif o['cat']=='chat only': idea,where='chat','not modeled: chat only'
    elif o['cat']=='card answer' and t.strip in ('sent','approved'): idea,where='approval card','not modeled: approval or send card'
    else:
        idea=where=None
        for pat,a,b in rules:
            if re.search(pat,t,re.I): idea,where=a,b; break
        if idea is None:
            if o['cat']=='instruction': idea,where='process instruction','not modeled: process or status instruction'
            elif o['why']=='session': idea,where='neighboring message on another item','not modeled: neighboring message about '+re.sub(r'\s*\(#[^)]*\)','',o['inv'].split(';')[0])[:60]
            else: idea,where='design note','owed: not separately modeled'
    rows.append(dict(id=i,idea=idea,where_modeled_or_why_not=where,source=o['why'],time_pt=o['time']))
with open('WORDS-USED.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader; w.writerows(rows)
print(len(rows),sum(r['where_modeled_or_why_not'].startswith('owed') for r in rows))
