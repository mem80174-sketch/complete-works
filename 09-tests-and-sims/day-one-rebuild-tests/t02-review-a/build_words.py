import csv,json,re,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W=json.load(open('private/words_raw.json'))
MAN={'':('holding values','.py holdgate'),'':('color per layer','.py tower colors'),'':('bit width','.py tower sizes'),
'logB-4094':('links everywhere','.py tower'),'':('gate one step early','.py addons early_gate'),'':('paired HoldGates','.py addons double_holdgate'),
'':('graphite wrap thickness','private/private_model.py'),'':('better electronics','.py tower breakeven_electronics'),'':('filters between entry and exit','.py addons converter_pair'),
'':('magnets','.py addons magnetic_support'),'':('pump','.py thermal'),'':('vacuum','not modeled yet: vacuum and space settings'),'':('climates','not modeled yet: climate settings'),
'':('swiveling teeth','not modeled yet: mechanical teeth')}
RULES=[
(r'capsule|fade|serdes|\bdac\b|\badc\b|\bcad\b','capsule carriers and converters','.py capsule_hybrid, pam'),
(r'cup|ricoch|4 cars|cars on top|stack them','cup packing and ricochet','.py packing; best_combos'),
(r'hold ?gate|latch|store.*top|don.t always fire|puls','HoldGate and pulsed firing','.py holdgate'),
(r'twin ?path|split path|short path|long path|longer path|shorter path|bounce','TwinPath short and long paths','.py twinpath'),
(r'quad path|6 path|8 path','four to eight paths','.py multipath'),
(r'cone|funnel|nozzle','cone intake and nozzles','.py power_cone, opt_detector'),
(r'revolv|rotat|spin|conveyer|conveyor','indexing release','.py revolver_buffer'),
(r'open side|giant door|fuse|regulator|meter','open side and regulator','.py open_side, regulator'),
(r'door|intake','feed and energy door','.py feed_door'),
(r'supercond|supers?\b|semis?\b|silver|gold','conductor and semiconductor placement','.py hts; .py loss_map'),
(r'jam|traffic|shoulder|emergency|ramp|half ?pipe|circle|throttle','congestion handling','.py congestion, circles, ramp, halfpipe'),
(r'branch|tree|vein|web|depot|trunk','branching fabric','.py branching'),
(r'store|cache|buffer|warehouse','stores on the path','.py second_store, store_at_node'),
(r'lane|route|road|path','lane geometry and routing','.py geometry, branching'),
(r'cable|wire|pipe|wireless|radio|fiber|beam','media by distance','.py media, wireless, freespace'),
(r'prism|lens|mirror|reflect|coat|angle','prisms, lenses and coatings','.py addons'),
(r'laser|light|optic','optical link','.py tower'),
(r'cool|heat|thermal|temp','cooling and heat reuse','.py thermal, addons'),
(r'convert|recapt|reuse|recycl|divert|harvest','converters and recapture','.py addons; combos.py LEVER-REUSE'),
(r'power|energy|battery|fuel','power supply','combos.py power levers'),
(r'syldrun|styldrun|control|timing|clock','control and timing','combos.py 006, 046'),
(r'tier|commercial|military|private|bits|stack|tower|hbm|gpu|chip','tiers, widths and stacks','.py tower tiers, sizes'),
(r'hyperid|gem|gel','HyperIDs and GEM','combos.py 014, 015, 016'),
(r'quantum|qubit','quantum hosts','combos.py 035 to 038'),
(r'shape|hex|honeycomb|material|mats','shapes and materials','private/private_model.py; .py geometry'),
]
out=[]; c=collections.Counter()
for w in W:
    t=w['text']; tags=set(re.findall(r'(?:^|; )(\d+) ',w['inv']))
    if w['id'] in MAN: idea,where=MAN[w['id']]
    elif tags & {'178'}: idea,where='excluded item','name only'; 
    else:
        hit=[(i,m) for p,i,m in RULES if re.search(p,t,re.I)]
        design=w['cat'] in ('design change/fix','invention idea','card answer')
        if w['cat']=='chat only': idea,where='chat','not modeled: chat only'
        elif hit and (design or w['why'] in ('tagged','dossier')):
            idea='; '.join(h[0] for h in hit[:3]); where='; '.join(h[1] for h in hit[:3])
            if not design: where='instruction on this topic; '+hit[0][1]
        elif not design: idea,where='instruction','not modeled: process or scheduling instruction'
        elif w['why'] in ('sibling','session','keyword'): idea,where='other invention','not modeled: about another invention'
        else: idea,where='general design direction','not modeled: general direction to combine or optimize, applied across the run'
    c[where.split(';')[0][:30]]+=1
    out.append([w['id'],idea,where,w['why'],w['time']])
with open('WORDS-USED.csv','w',newline='') as f:
    x=csv.writer(f); x.writerow(['id','idea','where_modeled_or_why_not','source','time_pt']); x.writerows(out)
print(len(out)); print(c.most_common(8))
