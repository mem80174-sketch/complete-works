import csv,glob,re,json
B='/workspace/legal/day-one-rebuild-2026-12-29/'
M=list(csv.DictReader(open(B+'MESSAGE-MAP.csv')))
W=[json.loads(l) for l in open(B+'WORDS-COMPLETE.jsonl')]
docs={}
for p in glob.glob(B+'dossiers/*')+glob.glob(B+'private/*')+[B+'REGISTER.csv',B+'NEW-CANDIDATES.md']:
    docs[p.split('/')[-1]]=open(p,errors='ignore').read().lower()
terms=['christmascene','forgeport','lean proof','lean tool','lava lamp','living log','neutrino','space cafe','space garbage','ocean cleanup','rodin','sound hologram','space as water','space like water','space-like','lopsided','trailer app','splitbay','vending','business idea','bait concept','syldrun bait','rackloom','gunpowder','baleen','pasta-maker','seesaw','ripple body','snowflake','time reflection','reverse-time','opposite of time','hidden particle','new force','diluting space','mantle blob','saturn','universe chart','higgs','black hole','regeneration and aging','regenerat','aging','dream world','behavioral fingerprint','human-key','backup phones','satellite phone','relay drone','flying craft','see-through craft','morphing airship','stratosphere','space submersible','underwater dome','wildlife','ocean waves','lightning sprite','heated lakes','roman heating','limestone aerogel','liquid metal','tire material','wheel bounce','wheel well','bicycle','truck improvement','city lifting','lifting existing','raised cities','underground shelter','data center under','buried data','community above','homes, resorts','farm and community','upward farming','water from space','rain poles','seawater intake','drinking-water','decontamination','salt energy','salt coating','waste to battery','waste-heat','mobile conversion','power cube','power beamed','grid fix','grid backup','ambient air charge','flint spark','vending-machine','charging funnel','charger box','dc charging','drop wireless','battery box','denser batteries','every battery type','salt battery','ballast','solution','mri','movie of','video of the person','static field','charged dust','dust shell','safety field','grounded center rod','grounded core rod','making method','solutions']
for t in terms:
    hits=[(i,w['id']) for i,w in enumerate(W) if i!=2633 and t in w['text'].lower()]
    indocs=[d for d,c in docs.items() if t in c]
    tags=set()
    for i,_ in hits:
        if i < len(M): tags.add(M[i]['invention'][:60])
    print(f"## {t}: words {len(hits)} ids {[h[1] for h in hits[:10]]} | dossiers {len(indocs)} {sorted(indocs)[:5]} | tags {sorted(tags)[:4]}")
