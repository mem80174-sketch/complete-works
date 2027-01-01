#  FULL RUN copy (from the *_.py chain; that chain is NOT changed). Outputs only in full-run-/.
#  FULL RUN: NEW copy of starwars_after_.py (that file is NOT changed); outputs in step4/combine-/ and *- files.
""": NEW copy of starwars_after_.py. check_q392_starwars_flag_AFTER_ — runs AFTER the loop converged (: keep anything; afterward flag; flagged removed or saved for counsel; not the until counsel says)."""
import sys as _gs; _gs.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import guard_t4350u  #  full write guard
import json, re, sys
S='/workspace/legal/09-new-ideas/full-run-/step4/'; OLD='/workspace/legal/09-new-ideas/full-run-/step4/'; import sys as _sx; _sx.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); _sx.path.insert(1,OLD); sys.path.insert(0,S)
ref=open('/workspace/legal/09-new-ideas/eaw-mods-/PUBLIC-REFERENCE-EAW-TOP4-MODS.md').read
names=set
for l in ref.split('\n'):
    if l.startswith('- ') and ':' in l:
        for t in re.split(r',|;|/| and ',l.split(':',1)[1]):
            t=re.sub(r'\(.*?\)','',t).strip(' .')
            if 2<len(t)<40 and t[0].isupper: names.add(t)
names|={'Star Destroyer','Millennium Falcon','TIE','X-Wing','Y-Wing','A-Wing','B-Wing','Executor','Lucrehulk','Mon Calamari','Death Star','Super Star Destroyer'}
COMMON={'Victory','Imperial','Dreadnaught','Gladiator','Majestic','Endurance','Nebula','Corona','Marauder','Lancer','Carrack','Interdictor','Allegiance','Munificent','Providence','Captor','Bulwark','Scarab','Vigil','Enforcer','Assault Frigate','Home One-type','TIE types','Golan 1','Golan 2'}
SIL=[('wedge/dagger capital',r'\b(wedge|dagger)\b'),('TIE-style pod',r'tie[- ]style|hex(agon)?\w* (side )?panels? .*sphere|sphere .*hex(agon)?\w* (side )?panels?'),('ring-disc (Lucrehulk-like)',r'\bring\b.*\bdisc\b|\bdisc\b.*\bring\b|saucer'),('organic cruiser',r'organic cruiser|mon cal'),('-wing name',r'\b[xyabek]-wing\b')]
L=json.load(open(S+'LOOP-RESULTS-.json')); ID=json.load(open(S+'combine-/IDDESC-.json'))
from newk_t4026u import NEWK_T4015U, PUB_T4015U
from newk_t4121u import NEWK_T4121U
NEWK_T4015U=list(NEWK_T4015U)+list(NEWK_T4121U)   #  gate adds scanned too
cands={}
for t in list(NEWK_T4015U)+list(PUB_T4015U):
    if isinstance(t,(tuple,list)): cands['knob '+t[0]]=' '.join(map(str,t[1:]))
for k,(d,o) in ID.items:
    if re.search(r'ship|hull|boat|vessel|barge|sub|shell|gyro|wave|keel|capsule|hex|engine|nozzle|shaft|rocket|triang|comb',d,re.I): cands['item '+k]=d
for k,v in L['sims'].items:
    if re.search(r'q39[0-4]|shell|q67|space|engine|shape|earlier_s4|shaft|split||||',k): cands['result '+k]=json.dumps(v)
cands['drawings DRAWINGS-.md']=open('/workspace/legal/09-new-ideas/eaw-mods-/drawings-/DRAWINGS-.md').read
flags=[]; common=[]
for k,txt in cands.items:
    for nm in names:
        if re.search(r'(?<![\w-])'+re.escape(nm)+r'(?![\w-])',txt):
            (common if nm in COMMON else flags).append({'where':k,'match':'name: '+nm,'context':txt[max(0,txt.find(nm)-60):txt.find(nm)+60]})
    for lab,pat in SIL:
        m=re.search(pat,txt,re.I)
        if m: flags.append({'where':k,'match':'silhouette: '+lab,'context':txt[max(0,m.start-80):m.end+80]})
# common English words: keep as notes only if used as a ship name
out={'check':'check_q392_starwars_flag_AFTER_','ran_after_loop':True,'candidates_scanned':len(cands),'names_in_list':len(names),
     'flagged':flags,'common_word_hits_not_ship_names':common[:40],
     'rule':': keep anything; flagged items kept, saved for counsel, not filed, not called the until counsel says'}
json.dump(out,open(S+'STARWARS-AFTER-LOOP-.json','w'),indent=1)
print('scanned',len(cands),'flags',len(flags),'common',len(common))
for f in flags: print(f['where'],'|',f['match'],'|',f['context'][:200].replace('\n',' '))
