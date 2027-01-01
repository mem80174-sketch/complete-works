""" PRE-LOOP step 2: (a) private rows -> private-pointer wording only; (b) every item whose sims have no test gets its own registered test. NOT executed."""
import json,re,sys,os,collections
sys.path.insert(0,'.'); from coverage_lib_t4015u import *
RP='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'; reg=json.load(open(RP))
D_=json.load(open('IDDESC-.json')); ADD='2026-12-02  PRE-LOOP (registered, NOT executed)'
PRIV={30,43,296,297,298,299,303,304}|set(range(306,316))
np_=0
for x in reg['sims']:
    m=re.match(r'(sim|test)_item_INV(\d{3})_$',x['id'])
    if m and int(m.group(2)) in PRIV:
        x['function']='defined-not-executed: PRIVATE pointer; runs only in the private step-4 track (named only, no recipe, no numbers in open files)'
        x.pop('families',None); x['cases']={'worst':'private','middle':'private','best':'private'} if m.group(1)=='sim' else x.get('cases'); np_+=1
istest=lambda x: x.get('kind')=='test' or 'test' in x['id'].lower
idx=collections.defaultdict(set)
for x in reg['sims']:
    for s in x.get('serves',[]):
        for k in norm(str(s)): idx[k].add(x['id'])
byid={x['id']:x for x in reg['sims']}
the=[k for k in D_ if not k.startswith('PUB-') and not D_[k][1].upper.startswith('PUBLIC')]
added=[]
for k in the:
    ents=set.union(*[idx.get(z,set) for z in item_keys(k,*D_[k])])
    if any(istest(byid[e]) for e in ents): continue
    priv=bool(re.match(r'INV(\d{3})$',k)) and int(k[3:]) in PRIV
    reg['sims'].append(dict(id='test_item_%s_'%k,function='defined-not-executed: '+('PRIVATE pointer test (private track only)' if priv else 'test for this item: its sims %s give worst<=middle<=best; output <= input (no over-unity); tier placement attached; fail on any unlabelled or invented number'%(', '.join(sorted(ents)[:4]))),
        serves=[k],added=ADD,needs_sim=True,kind='test',executed=False)); added.append(k)
open(RP,'w').write(json.dumps(reg,indent=1,ensure_ascii=False)); os.chmod(RP,0o600)
C=json.load(open('SIM-COVERAGE-.json')); C['private_rows_pointer_only']=np_; C['tests_added_for_covered_items']=len(added); C['registry_after']=len(reg['sims'])
idx=collections.defaultdict(set)
for x in reg['sims']:
    for s in x.get('serves',[]):
        for kk in norm(str(s)): idx[kk].add(x['id'])
byid={x['id']:x for x in reg['sims']}
amap={}
for k in the:
    ents=sorted(set.union(*[idx.get(z,set) for z in item_keys(k,*D_[k])]))
    amap[k]={'sims':[e for e in ents if not istest(byid[e]) and byid[e].get('kind')!='check'][:15],'tests':[e for e in ents if istest(byid[e])][:8],'checks':[e for e in ents if byid[e].get('kind')=='check'][:6]}
C['map']=amap; C['items_without_sim']=[k for k,v in amap.items if not v['sims']]; C['items_without_test']=[k for k,v in amap.items if not v['tests']]
C['kinds_in_registry']=dict(collections.Counter(('test' if istest(x) else x.get('kind','sim')) for x in reg['sims']))
C['executed_new']=sum(1 for x in reg['sims'] if x.get('executed') is True)
C.pop('coverage_after',None)
json.dump(C,open('SIM-COVERAGE-.json','w'),indent=0,ensure_ascii=False)
print('private',np_,'tests added',len(added),'registry',len(reg['sims']),'no sim',len(C['items_without_sim']),'no test',len(C['items_without_test']),C['kinds_in_registry'],'executed_new',C['executed_new'])
