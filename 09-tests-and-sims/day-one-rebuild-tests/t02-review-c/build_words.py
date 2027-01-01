import csv,json,re,os,collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W=json.load(open('private/words_raw.json'))
RULES=[
(r'vending|vendor|tokens','pay-per-need metering','.py vending'),
(r'clock','internal clock','.py clock, deskew, idle_policy'),
(r'gear|shifter|throttle','throttle and gear shifter','.py the, gears'),
(r'short-circuit|regulator|fuse','regulator and bypass','.py regulator, bypass'),
(r'pins|sand in a screen|utilization|capacity increase','reconfigurable use','.py pins'),
(r'brains?|observer|workers','brains, observers and workers','.py brains, workers, learning_curve'),
(r'traffic|lane|jam|signs|ambulance|helicopter|road','traffic control','t006b.py traffic, crossing, monitor'),
(r'serdes|serial|capsule','serializer ordering','t006b.py serdes, capsule'),
(r'\badc\b|\bdac\b|cad\b|jitter|resolution|converter','converter control','t006b.py converter, jitter, ports, heat_conv'),
(r'virtual','virtual cores','t006b.py virtual'),
(r'storage|compute only|all compute|kv','storage, compute and mixed loading','.py modes'),
(r'gravity|aqueduct|water.?wheel|turbine|free power|pump|canal|plumb','gravity circulation','.py thermo1, thermo2, turbine2, refill, aqueduct'),
(r'flood|drain|seal|empty','flood, empty and seal','.py drain_s, service, leak'),
(r'strips|conductivity','data strips','.py strips, conductive, optical_fluid'),
(r'submerg|sphere|encas|gel|fluid|boil|fins','submerged housings','.py housing, boiling, gel'),
(r'hexagon|hex\b|shape|web|tree|vine','shaped racks','.py shapes, nonuniform'),
(r'container|factory|warehouse|room|wall','container and room as rack','.py container, room, wallfeed'),
(r'hyperid|gem\b','HyperIDs and GEM','combos.py 014 to 016'),
(r'crystal','crystal unit','combos.py 011, 017'),
(r'syldrun|sykdrun|styldrun','Syldrun control','.py the; combos.py 046'),
(r'batter|engine|fuel','power supply levers','combos.py 102 to 104, 111, 116, 126'),
(r'reuse|recycl|heat|cool','reuse and cooling','.py reuse; combos.py LEVER-REUSE'),
(r'rack|store|path|door|holdgate|cone','sibling package and rack ideas','combos.py 001 to 005'),
]
rows=[]; c=collections.Counter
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
