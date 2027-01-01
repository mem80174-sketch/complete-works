import csv,json,re,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W=json.load(open('private/words_raw.json'))
RULES=[
(r'supermicro|\bpb\b|petabyte','rack storage capacity','.py data_base, data_full'),
(r'rack edge|focal|tilt inward|intercept','edge-length store and focal feed','.py delivery, focal, interceptor'),
(r'jam|traffic|clog|divert|dump','jam relief','.py jam'),
(r'recycl|leftover|unused|bounced|grab|mirror','local recycle','.py heat, light, grabber, reuse_bits'),
(r'waiter|wakes|pre.?wak|conveyer|conveyor|windows|store feed|feed door','store feed','.py feed'),
(r'cache|buffer','cache and front buffer','.py buffer, feed cache'),
(r'compress|capacity|dense|store|storage|warehouse','store capacity and placement','.py data_full, compress, placement'),
(r'supercond|supers?\b|silver|gold|copper','conductor placement','.py conductors, hts_rack, hts_hall'),
(r'semis?\b|semiconductor','semiconductor placement','.py semi; private/private_model.py'),
(r'section|whole unit|one piece','sectioned unit','.py sections'),
(r'two way|far side|outside source|outside power|wall','two-way and dual supply','.py dual, twoway'),
(r'encas|submerg|endpoint|gel|paste|flood','encased endpoint','.py encased, potting'),
(r'ioniz|noise|radio','ionizing core stack','.py ionize, noise, radio'),
(r'crystal|clear|transparent|light|laser|optical|prism','optical rack path','.py optical, beam'),
(r'hexagon|hex\b|container|factory|room','hex and container packing','.py hex, packing'),
(r'gravity|turbine|water wheel|free power|flow','gravity coolant loop','.py gravity'),
(r'magnet|float','levitation support','.py levitation'),
(r'rack|frame','functional rack frame','.py frame_volume, frame_heat, shortcut'),
(r'heat|cool','heat recovery and cooling','.py heat; .py frame_heat'),
(r'hyperid|gem\b','HyperIDs and GEM','combos.py 014 to 016'),
(r'syldrun','Syldrun control','combos.py 046'),
(r'batter|engine|fuel','power supply levers','combos.py 104, 111, 116, 126'),
(r'path|lane|door|holdgate|cone','sibling path and door ideas','combos.py 001 to 003'),
]
rows=[]; c=collections.Counter()
for w in W:
    t=w['text']; idea='chat'; where='not modeled: chat or process only'
    if w['cat'] in ('design change/fix','invention idea','card answer','instruction','question') or w['why'] in ('tagged','dossier'):
        for p,i,m in RULES:
            if re.search(p,t,re.I): idea,where=i,m; break
        else:
            if w['cat'] in ('design change/fix','invention idea'): idea,where='other sibling idea','not modeled: concerns another invention'
    c[where.split(' ')[0]]+=1
    rows.append([w['id'],idea,where,w['why'],w['time']])
with open('WORDS-USED.csv','w',newline='') as f:
    x=csv.writer(f); x.writerow(['id','idea','where_modeled_or_why_not','source','time_pt']); x.writerows(rows)
print(len(rows),c)
