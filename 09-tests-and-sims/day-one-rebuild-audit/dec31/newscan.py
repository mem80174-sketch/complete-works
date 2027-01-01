import json,re,glob
B='/workspace/legal/day-one-rebuild-2026-12-29/'
W=[json.loads(l) for l in open(B+'WORDS-COMPLETE.jsonl')]
idx={w['id']:i for i,w in enumerate(W)}
corpus=''
for p in glob.glob(B+'dossiers/*')+glob.glob(B+'private/*')+[B+'REGISTER.csv',B+'NEW-CANDIDATES.md']:
    corpus+=open(p,errors='ignore').read().lower()+'\n'
terms=['holo','vision','mri','crystal','hyperid','gem','method','solution','qubit','quantum','ncc','scc','rocket','mars','moon','starship','transformer','hexformer','powercore','engine','battery','fuel','making','armor','nanotube','space','water','lopsided','galaxy','gravity','dimension','universe','song','cuda','gpu','hbm','rack','mold','arch','static','dust','safety field','rod','video','drop pod','landing','cargo','syldrun','security','egg','pod','food','farm','medical','brain','display','console','cooling','refin','concrete','spider','levitat','droplet','lightning','bible','movie','game','keyboard','math','collatz','lane','hub','interconnect','light','optic','laser','solar','nuclear','fusion','antimatter','military','stealth','shield','ceramic','basalt','wheel','car ','ship','tunnel','tsunami','hurricane','oxygen','farm','toy','app','software','chip','memory','sensor','probe','trumpet','prism','gyro','wave','salt','waste','detector','dome','city','track','noise','wall','texture','gravity','relay','helio','sun ring','catcher','nozzle','skirt','furnace','refinery','mineral','coal','steel','oil','superconductor','semiconductor','diamond','boron','helium','creature','periodic','hunger','debt','retrieve','chain','jumper','attometer','tower','farming','upward','higgs','force','field','energy','power','heat','cool','magnet','plasma','sound','acoustic','vibration','filter','pump','valve','turbine','generator','motor','propel','wing','drone','robot','prosthetic','implant','drug','medicine','cure','heal','water','desal','filter','air','oxygen','co2','carbon','plastic','recycl','trash','sewage','toilet','shower','house','home','building','road','bridge','train','plane','aircraft','satellite','telescope','camera','lens','glass','screen','phone','watch','wearable','clothing','shoe','fabric','textile','paint','coating','glue','adhesive','concrete','cement','wood','paper','food','cook','oven','fridge','light bulb','lamp']
new=[w for w in W if re.fullmatch(r't\d+u',w['id']) and int(w['id'][1:-1])>=9304]
for w in new:
    t=w['text'].lower()
    hits=sorted(set(x.strip() for x in terms if x in t))
    if hits: print(w['id'], hits, '|', w['text'].replace('\n',' ')[:160])
