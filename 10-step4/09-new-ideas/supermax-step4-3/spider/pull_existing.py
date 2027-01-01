import re,json,sys
sys.path.insert(0,'..')
from registry import inventions,knobs
from loader import load
I=inventions(); K=knobs(); M=load()
CAT={'mobility':r'vehicle|truck|trailer|drive|wheel|autonom|robot|carrier|cart|car\b|convoy|walk|leg',
'splitting':r'split|separat|detach|modular|section|break(s)? down|rejoin|clone|swarm|hive|group',
'compacting':r'fold|compress|stack|nest|telescop|collaps|stow|retract|inflat|deflat|expand|stretch|compact|snake|constrict|hose',
'arms/hands':r'\barm|hand|grip|grab|claw|tool|lift|crane|manipulat|robot arm',
'power':r'power|battery|store|cube|charger|fuel|solar|pocket|energy door|own power',
'cooling':r'cool|heat|refreeze|radiat|thermal|ice|pykrete',
'observer':r'observer|learning brain|brains|watch|monitor|fingerprint',
'safety':r'interlock|kill|safety|lock|stabilis|stabiliz|level|quarantine|bait|stamp|undo|ask',
'materials':r'\bmats?\b|material|alloy|foam|gel|crystal|ceramic|polymer|composite|carbon|superconduct|aerogel|hex(agon)?|honeycomb'}
out={c:{'rows':[],'knobs':[],'msgs':[]} for c in CAT}
for n,(t,o) in I.items():
    for c,p in CAT.items():
        if re.search(p,t,re.I): out[c]['rows'].append(n)
for k,(d,s) in K.items():
    for c,p in CAT.items():
        if re.search(p,d,re.I): out[c]['knobs'].append(k)
for m in M:
    for c,p in CAT.items():
        if re.search(p,m['txt'],re.I): out[c]['msgs'].append(m['id'])
json.dump(out,open('PULLED-EXISTING-PIECES.json','w'),indent=0)
for c in CAT: print(c,len(out[c]['rows']),len(out[c]['knobs']),len(out[c]['msgs']))
allrows=sorted(set(sum((v['rows'] for v in out.values()),[]))); print('unique rows pulled',len(allrows))
