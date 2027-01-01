import csv, os, collections
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A='/workspace/legal/day-one-rebuild-2026-12-29/tests/all-things/'
items={i['id']:i for i in csv.DictReader(open(A+'ITEMS.csv'))}
links=list(csv.DictReader(open(A+'LINKS.csv')))
N=['%03d'%n for n in list(range(27,35))+list(range(49,54))]
rec=collections.defaultdict(set)
for l in links:
    if l['item'] in N and l['standing_lever']!='yes' and l['link_type'] in ('works_with','his_message','dossier_names'):
        rec[l['item']].add(l['partner'])
MOD={
'001':('combos.py partners 001','HoldGate gating of unchanged link values'),
'002':('partners.py 002','cone intake path length'),
'003':('combos.py partners 003/022','multi-lane overflow'),
'004':('combos.py partners 004/010','off-chip link energy to edge storage'),
'006':('combos.py partners 006/046','control layer speed scaling'),
'008':('combos.py partners 008','color-coded carrier channels'),
'009':('combos.py partners 009','H-tree wiring'),
'010':('combos.py partners 004/010','super cable off-chip link energy'),
'011':('combos.py partners 011','crystal core break-even energy per MAC'),
'012':('partners.py 012','distance to memory'),
'013':('partners.py cooling','cooling leakage saving'),
'014':('combos.py partners 014/015','HyperID compute in memory removes wire cost'),
'015':('combos.py partners 014/015','HyperID compute in memory removes wire cost'),
'016':('combos.py partners 016','GEM thermal break-even'),
'017':('partners.py optical links','crystal hyperlink break-even'),
'018':('partners.py optical links','LightGate optical break-even'),
'019':('partners.py security','air-gap isolation check cost'),
'020':('partners.py cooling','chaos cooling leakage saving'),
'021':('partners.py 021','waste heat recovery limit'),
'022':('combos.py partners 003/022','self-refilling lanes'),
'023':('partners.py cooling','BA heat spreading leakage saving'),
'024':('partners.py 024','shared memory read energy'),
'025':('partners.py security','tamper protection check cost'),
'026':('partners.py workloads','AI vision workload'),
'039':('partners.py consoles','console power budget'),
'041':('partners.py consoles','console power budget'),
'043':('partners.py 043','golden-ratio banking'),
'046':('combos.py partners 006/046','Syldrun control layer speed scaling'),
'047':('combos.py partners 047/048','CUDA bridge break-even'),
'048':('combos.py partners 047/048','hybrid runtime break-even'),
'054':('partners.py security','vault bridge check cost'),
'055':('combos.py partners 055/056','security hardware overhead'),
'056':('combos.py partners 055/056','security observer overhead'),
'057':('partners.py security','keyed admission check cost'),
'058':('partners.py security','safety firmware check cost'),
'059':('private/BEST-COMBOS-PRIVATE.csv','sealed control layer combos'),
'076':('partners.py 076','data center power load'),
'102':('partners.py power supply','power supply load'),
'103':('partners.py power supply','power supply load'),
'104':('partners.py power supply','power supply load'),
'111':('partners.py 111','burst load buffering'),
'116':('partners.py power supply','battery supply load'),
'122':('partners.py ceramic','ceramic cooling saving'),
'123':('partners.py ceramic','ceramic-hex cooling saving'),
'124':('partners.py 124','ECC overhead'),
'125':('combos.py partners 016','materials thermal break-even'),
'126':('partners.py power supply','fuel and power supply load'),
'135':('partners.py workloads','synthetic brain workload'),
'142':('partners.py 142','nested lanes from the catalog'),
'145':('partners.py 145','safety net cross-cutting idea'),
}
OWED={'005':'rack frame materials could change cooling','007':'sealed enclosures bear on the crystal wrap','035':'4 K quantum computer control math','036':'open-middle ion computer named with the tensor engine','037':'photonic quantum computer links','038':'ion and qubit devices named with safety nets',
'040':'display driving workload','044':'two-note signaling','045':'prism-face spacer optics','086':'civilian twins control','098':'see-through relay links','100':'HelioMesh compute and links','120':'Hexformer power','128':'holo rendering workload','139':'heat-signature skins bear on heat sensing','144':'short idea list items','174':'Mobius maps layout','183':'science notes on Collatz','N4':'quantum chain link','141':'small improvements'}
for k in range(146,173): OWED['%03d'%k]='material or making method could change wire or cooling properties'
OWED['175']='HyperID making method sets HyperID properties'
GROUPS=[
(range(60,67),'robots and construction fleets have no part in on-chip math'),
(range(67,71),'building and hull structures have no part in on-chip math'),
(range(71,74),'early standalone devices do not change on-chip math'),
([74,75,77,78,79],'building heating, water and waste systems are outside the chip'),
(range(80,86),'civil works and sites are outside the chip'),
([87,88,89,90,91,92],'ship and stabilization systems are outside the chip'),
([93,94,95,96,97,99],'marine and disaster structures are outside the chip'),
([101,105,106,107,108,109,110],'space hardware and missions are outside the chip'),
([112,113,114,115,117,118,119],'industrial and vehicle hardware is outside the chip'),
([121,129,130,131,132,133,134],'health, home and refinery devices are outside the chip'),
([136,143,185,42,127,137,138],'unrelated standalone systems'),
([140,173,176,177,179,180,181],'private standalone items unrelated to on-chip math'),
([182,184,186,187],'other private standalone items'),
]
G={}
for r,why in GROUPS:
    for n in r: G['%03d'%n]=why
G['178']='name only'; G['N3']='name only, excluded'; G['N1']='movie app'; G['N6']='toy idea'
rows=[]; owed=[]; done=[]
ids=[k for k,v in items.items() if v['kind'] in ('dossier','candidate')]
for k in ids:
    it=items[k]; title=it['name'] if it['private']!='yes' else 'private item '+k
    title=title.replace('\u2014','-').replace('\u2013','-')
    row={'n':k,'title':title}
    for inv in N:
        if k==inv: v='n/a'
        elif k in N: v='in: modeled together in system.py'
        elif k in MOD: v='in: modeled, '+MOD[k][1]
        elif k in OWED or k in rec[inv]:
            why=OWED.get(k,'recorded partner')
            v='in: not modeled yet, '+why
            if k in rec[inv] or inv=='027': owed.append([inv,k,'both',why,'tests/all-things/LINKS.csv' if k in rec[inv] else 'screen'])
        else:
            v='out: '+G[k]
        row['for_'+inv]=v
    rows.append(row)
    if k in MOD:
        for inv in N:
            if k in rec[inv] or inv=='027': done.append([inv,items[inv]['name'],k,title,'modeled',MOD[k][0],MOD[k][1]])
for lv,why in (('LEVER-REUSE','operand reuse'),('LEVER-MATS','materials thermal break-even')):
    row={'n':lv,'title':lv}; 
    for inv in N: row['for_'+inv]='in: modeled, '+why
    rows.append(row); done.append(['027',items['027']['name'],lv,lv,'modeled','combos.py',why])
owed.append(['049','egg-pod building security and contracts','partner adds to this invention','named by project as part of the security stack',''])
with open('combination-screen.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=['n','title']+['for_'+i for i in N]); w.writeheader(); w.writerows(rows)
with open('COMBOS-OWED.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['invention','partner','direction','why_relevant','source']); w.writerows(owed)
with open('COMBOS-DONE.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['invention','invention_name','partner','partner_name','status','model','note']); w.writerows(done)
print(len(MOD)+2, len({o[1] for o in owed}), len(owed), len(done))
