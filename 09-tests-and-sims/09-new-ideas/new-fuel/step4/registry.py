import re,json,glob
G='repo-path/legal/'; N='repo-path/legal/09-new-ideas/'
def inventions:
    L=open(G+'INVENTIONS-MASTER.md').read.split('\n'); rows={}
    for l in L:
        m=re.match(r'^\| *#?(\d+) *\| *([^|]+)\|(?: *([^|]*)\|)?',l)
        if m and int(m.group(1)) not in rows: rows[int(m.group(1))]=(m.group(2).strip,(m.group(3) or '').strip)
    return rows
NEW=[ # key, row, title, verbatim, earliest id/date, lane, PUBLIC flag
('HFOOD1',295,'food security + self-sufficient farms','"Concepts to make sure ppl don\'t go hungry." / "Get Nigerians + others here possibly running the self sufficient farms etc."',' Nov 26 2026','open civilian','the; base CEA/greenhouse PUBLIC'),
('HMOLDCAS1',296,'making cascade large-to-small with fine-stage hand-off and clear holed mat (named only)','"Giant molds underneath layers of smaller molds branching to their own areas ..." (full verbatim in words log  Page A–B)',' Nov 26 2026 (earlier , , )','TRADE SECRET candidate','the; casting/inkjet/lithography PUBLIC'),
('HLAYMAK1',297,'layered making: chemical/magnetic layers, vats, polar/ion handling, coded molecules (named only)','"Chemical layering. Even magnetic. Could make multi layered mats or parts ..." / "Also try polar to remove things and ion. Maybe molecules can be color coded or frequency ..."',' Nov 26 2026','TRADE SECRET candidate','the; ALD/electrophoresis PUBLIC'),
('HTRAPMK1',298,'trap-and-hold making, flash-drive style (named only)','"Also try something like flash drives and how they trap and store and the rest they do."',' Nov 26 2026','TRADE SECRET candidate','the; floating gate PUBLIC'),
('HSTRBND1',299,'stretch-bond thin mat (named only)','"Also try a bondable mat that could be stretched super thin or small then making the parts that bond to it ..."',' Nov 26 2026 (earlier  "Also try stretching mats")','TRADE SECRET candidate','the; prestretch stretchable electronics PUBLIC'),
('HCRT1',300,'old-TV (CRT-era) mechanisms applied to all','"Older tv\'s had something inside like a reactor or whatever ... Take those mechs, techs, and principles. Apply to all."',' Nov 26 2026','open','the apply-all; CRT mechanisms PUBLIC'),
('HSELFFAB1',301,'self-building autonomous factory that drives to site, unpacks and builds','"Construct whole factories using all things. Super fast construction. Maybe a self building machine ..." / "If it can drive these itself and unload, unfold, unpack, open itself and work. Fully autonomous."','#0062 Nov 9 2026 ("a new way to build factory ... very fast"); ','open civilian','the; modular plants PUBLIC'),
('HOBSASK1',302,'learning security observer: asks first, all undoable, secure areas + CUDA side','"Learning security observer brain, in super secure area ... It always asks before and or makes all undoable in case of issues. Same for all other important or critical areas. If possible, same for CUDA side. All combos. Apply to all."',' (earlier #1096, #1134, ; #1048 "Self diagnostic and fixes")','Syldrun control layer','the; HITL/rollback PUBLIC'),
('HSEALSA',303,'SEALED S-A (named only)','[sealed — verbatim in sealed file]','','SEALED sensitive','—'),
('HSEALSB',304,'SEALED S-B (named only)','[sealed — verbatim in sealed file]','','SEALED sensitive (ITAR)','—'),
('HHEXSPIDER1',305,'hexagon spider self-driving factory: hex chassis','""','  (hexagons )','open civilian','the; hexapod robots PUBLIC'),
('HHEXARMS1',305,'N arms, as many as needed','"As many arms or whatever parts needed."','','open civilian','the'),
('HHEXLIFT1',305,'rises up and down (trailer-splitting tech)','""',' (PPA-1 levelling/stabilisers #1)','open civilian','the'),
('HHEXOMNI1',305,'moves in all directions','"and moving in all directions"','','open civilian','the; omni drive PUBLIC'),
('HHEXSPLIT1',305,'splits into autonomous worker sections, rejoin','" ... "',' (earlier #148 split-and-rejoin)','open civilian','the; modular self-reconfigurable robots PUBLIC'),
('HHEXSWAP1',305,'detachable/swappable arms and hands','""','','open civilian','the; tool changers PUBLIC'),
('HHEXGRIP1',305,'grab-anything vs heavy tool swaps','""','','open civilian','the; universal grippers PUBLIC'),
('HHEXMIX1',305,'main heavy legs/arms plus smaller limbs so full body or splits can do ."',' ','open civilian','the; crab/spider/elephant-trunk body plans PUBLIC'),
('HHEXROAD1',305,'best arm count and split that stays road legal (convoy or single unit)','"."','','open civilian','the; US size/weight limits PUBLIC'),
('HHEXCOMPACT1',305,'split plus all the compacting combines for a street-legal stowed envelope that unpacks on site (telescoping/fold/stack/inflate)','"."','  (the compacting: #51  compression/folding, #123  stretch/expand, #262  inflate/deflate + snake, #163 compressible channel, #279  fold onto things, #258 stacked cups; "piston thing" earliest id OPEN)','open civilian','the; telescoping crane booms/outriggers PUBLIC'),
('HTRAILSPLIT1',1,'the SPLITBAY trailer split tech (mobile mechanic / mobile AAA trailer and mobile ER version) reused or modified for the spider','"."','SPLITBAY page public by ; #0005 ; #0021  (mobile-mechanic.grok.me); #0023  (drive around and fix vehicles + ER trauma version); #0143 Nov 12 (split bay); row #1 PPA-1/NP-1','open (PPA-1 family)','the'),
('HHEXBIO1',305,'all living creatures + free normal public things as design sources','""','','open (sources PUBLIC)','sources PUBLIC; the combination the'),
('HSYLCTL1',None,'Syldrun control layer (standing)','/ control layer','','standing','the'),
]
PUB=[ # public enablers, never the
('PUB-PSTACK','reproduce-the-failure-first skills (baseline / candidate / control replay) — Lauren Tan pstack, cursor/plugins','X post Nov 25 2026 (0xChonsy)'),
('PUB-AGENTHIER','multi-agent hierarchy: chief-of-staff agent, managers, workers','X post Nov 26 2026 (usernamentality)'),
('PUB-EVROUTER','event-driven router: wake specialist agents only on real work; risky actions stop at a draft','X post Nov 24 2026 (irongiantXBT)'),
('PUB-2NDBRAIN','second brain in local markdown: calls/voice/people streams, linked notes','X post Nov 26 2026 (tsukiema_) + screenshot'),
('PUB-AGENTPAT','agentic design patterns; Project-tooling Bot harness article','screenshots –'),
('PUB-LETHAIN','~150 production PRs/week with an agent harness','@Lethain Nov 22 2026'),
('PUB-SIM2REAL','robot hardware characterization is the sim-to-real bottleneck','X post Nov 26 2026 (darrell_dai)'),
('PUB-DOVETAIL','ancient poured-metal dovetail clamps joining stone blocks','X post Nov 26 2026 (Rainmaker1973)'),
('PUB-BIOFAB','plant bio-factory making paclitaxel (Taxol) in tobacco relative','X post Nov 26 2026 (Rainmaker1973)'),
('PUB-2BFPS','2-billion-fps footage of a laser pulse crossing a room','X post Nov 26 2026 (Rainmaker1973)'),
('PUB-RAUP','shell coils follow Raup\'s model; Fibonacci circles','X post Nov 26 2026 + screenshot'),
('PUB-ER100','partial epigenetic reprogramming gene therapy, stem cells','X post Nov 26 2026 + screenshot'),
('PUB-MICRORX','DOE microreactor / GovNuclear posts (nuclear track pointer only)','screenshots + GovNuclear Nov 26 2026'),
('PUB-BUEHLER','AI-designed materials (Buehler)','screenshot'),
('PUB-FOLDCUBE','folding cube mechanism','screenshot'),
('PUB-BRAILLE','braille typewriter mechanism','screenshot'),
('PUB-NEOM','NEOM megaproject','screenshot'),
('PUB-ENCONV','energy-conversion screenshots','screenshots'),
('PUB-BIOLOCO','all-creature locomotion and manipulation survey (insects, spiders, crabs, octopus, ants/termites, elephants, primates, birds, snakes, worms, plants, microbes)','public biology,  survey'),
('PUB-CRANETECH','telescoping crane booms, outriggers, counterweights carried separately for road travel','public practice'),
('PUB-COUPLER','excavator quick couplers and robot tool changers','public practice'),
('PUB-WALKEXC','walking excavators (legs + wheels) and hexapod walking machines','public practice'),
('PUB-MODROBOT','modular self-reconfigurable robots; expandable trailers','public research/practice'),
('PUB-ROADLIM','US road limits: 8.5 ft width, 13.5/14 ft height, 40 ft CA single vehicle, 80,000 lb gross / 20,000 single / 34,000 tandem','23 CFR 658; CA CVC 35100/35250/35400'),
('PUB-LEANRH','claimed quantum gravity and Lean Riemann-hypothesis proof (unverified claims)','screenshot'),
]
NOUSE=[('rabbitholebot','"MK ULTRA in your screen" video','no technical content; not used'),('yacineMTB','claim an AI company sabotages ML research','unverified claim; not used'),('lsanger','USAID files database','political; not used'),('Archer83Able','1954 Project Sundial history','weapons history; not used, nuclear stays sealed'),('OMApproach','33rd parallel post','not technical; not used'),('irongiantXBT potato','bot builds affiliate site and negotiates deals by email in your name','conflicts with the rules (nothing sent in the name without the go); not used'),('GovNuclear turkeys','Thanksgiving reactor post','public outreach; nuclear stays private pointer')]
def knobs:
    K={}
    reg=json.load(open(N+'fresh-sim-2026-11-16/work-step4b-2026-11-20/STEP4-MASTER-INGEST-REGISTRY.json'))
    for r,v in reg['row_map'].items:
        for k in v['knobs']: K.setdefault(k,('row#'+r+' '+v['title'],'step4b registry'))
    for b in json.load(open(N+'fresh-sim-2026-11-16/work-step4b-2026-11-20/STEP4-READY-TO-MAX-KNOBS.json'))['bandwidth_knobs']:
        K[b['id']]=(b['desc'],'bandwidth registry '+b['origin'])
    ns={}; exec(open(N+'coreconv-step4-/knobs.py').read.split('\nCARDS=')[0],ns)
    for t in ns['K']: K.setdefault('CC-'+t[0],(t[2],'coreconv '+t[4]))
    for x in json.load(open(N+'energyconv-step4-/KNOBS-ENERGY.json')):
        if x['kind']!='invention': K.setdefault('EN-'+x['key'],(x['title'],'energyconv '+x['kind']))
    for f in glob.glob(N+'*-step4-t28*/RESULTS-*.md'):
        for l in open(f):
            m=re.match(r'^\| (H[A-Z0-9]{3,}|MAT\d+|ACC\d+)\b[^|]*\| ([^|]+)\|',l)
            if m: K.setdefault(m.group(1),(m.group(2).strip,f.split('/')[-2]))
    return K
