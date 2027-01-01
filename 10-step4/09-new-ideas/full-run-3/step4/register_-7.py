""" PRE-LOOP: map coverage from the shared REGISTRY; register only true gaps as _. NOTHING IS EXECUTED. Do not re-add existing //// defs."""
import json,os,sys,collections,re
sys.path.insert(0,'.')
from coverage_lib_t4026u import *
from defs_t4026u import DEFS
from newk_t4026u import NEWK_T4015U, PUB_T4015U
RP='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'
reg=json.load(open(RP)); n0=len(reg['sims'])
existing={x['id'] for x in reg['sims']}
# dedicated defs should already be registered under their original ids
missing_defs=[d['id'] for d in DEFS if d['id'] not in existing]
ADD='2026-12-02  PRE-LOOP RERUN (registered, NOT executed)'
added_defs=[]
for d in DEFS:
    if d['id'] in existing:
        continue
    reg['sims'].append(dict(id=d['id'],function='defined-not-executed: '+d['physics'],serves=d['serves'],added=ADD,needs_sim=True,kind=d['kind'],cases=d.get('cases',{}),executed=False,note=d.get('note','')))
    added_defs.append(d['id'])
D_=json.load(open('IDDESC-.json')); T=json.load(open('TIERS-ALL-ITEMS-.json'))
istest=lambda x: x.get('kind')=='test' or 'test' in x['id'].lower
idx=collections.defaultdict(set)
for x in (reg['sims'] if True else []):
    serves=x.get('serves',[])
    if isinstance(serves,str):
        serves=[p.strip for p in serves.split(',') if p.strip]
    for s in serves:
        for k in norm(str(s)):
            idx[k].add(x['id'])
the=[k for k in D_ if not k.startswith('PUB-') and not str(D_[k][1]).upper.startswith('PUBLIC')]
PRIV={30,43,296,297,298,299,303,304}|set(range(306,316))
TAG={'heat':r'heat|cool|therm|refreeze|radiat|\bice\b|pykrete','energy':r'power|energy|store|battery|cube|charger|fuel|solar|convert','path':r'path|cable|channel|pipe|hose|lane|route|link',
'light':r'light|laser|prism|optic|photon|colou?r|pixel','electron':r'electron|beam|charge|\bion|plasma|polar|magnet|coil|field','compute':r'core|cpu|gpu|hbm|chip|compute|memory|rack|cuda|code|software|agent',
'security':r'syldrun|secur|lock|\bkey|observer|quarantine|shadow','sense':r'sens|detect|measur|radar|sonar|probe|scan|echo','structure':r'building|tower|frame|hull|module|hexag|chassis|clamp|structure',
'mobility':r'vehicle|truck|\bcar\b|drive|robot|ship|boat|barge|spider|wheel','mats':r'\bmat|material|metal|alloy|ceramic|polymer|gel|foam|crystal|glass','bio':r'food|farm|crop|plant|water|cell|gene|bio|anatom',
'space':r'space|orbit|mars|satellite','make':r'mold|cast|print|fab|manufactur|etch|weld|forge|assembl|factory|build','thin':r'thin|small|tiny|micro|nano|film|layer|coat'}
PHYS={'heat':'heat balance Q = m cp dT, Q = U A dT; any heat-to-work <= Carnot','energy':'energy budget E_out = E_in x stage efficiencies <= E_in; store round-trip losses counted','path':'flow / queue model: throughput vs load, p99 wait (simlib.queue_lever type)',
'light':'optical loss chain T = product (1-R)^2 per surface; bounce geometry (ABCD)','electron':'field forces F = qE, magnetic F ~ grad(m.B); charge/ion transport','compute':'throughput / latency model; memory-bandwidth roofline',
'security':'layered escape probability = product (1 - catch_i) (simlib.layered_escape type); red-team','sense':'detection probability vs SNR; averaging gain sqrt(N)','structure':'load / stress sigma = F/A, stiffness per mass, buckling',
'mobility':'power = drag x speed (0.5 rho Cd A v^3) or hull Froude resistance','mats':'property screen (strength, conductivity, density, cost) vs role','bio':'mass / flow balance; capture vs clog','space':'space only: mass, shielding areal density, radiative balance sigma T^4',
'make':'process rate and yield model','thin':'thickness scaling (conduction R = t / k A; film loss)'}
KNOWN_NO_SIM={'HSEALED-APPLY1','HRULE-KEEPFLAG1'}  # served by checks, not sims
gaps=[]; added_items=[]
for k in the:
    keys=item_keys(k,*D_[k])
    sims=set.union(*[idx.get(x,set) for x in keys])
    # treat checks as coverage for the known rule knobs
    if k in KNOWN_NO_SIM:
        continue
    has_sim=any((e in {x['id']:x for x in reg['sims']} and {x['id']:x for x in reg['sims']}[e].get('kind')!='check' and not istest({x['id']:x for x in reg['sims']}[e])) for e in sims)
    # faster: any sim id not test/check
    byid={x['id']:x for x in reg['sims']}
    has_sim=any(e in byid and byid[e].get('kind') not in ('test','check') and not istest(byid[e]) for e in sims)
    if has_sim: continue
    # no sim
    sid='sim_item_%s_'%k
    tid='test_item_%s_'%k
    if sid in existing: continue
    desc=D_[k][0].lower; fams=[t for t,p in TAG.items if re.search(p,desc)] or ['general']
    phys='; '.join(PHYS.get(f,'dedicated first-order model to be built in the loop from the words') for f in fams[:3])
    t=T.get(k,{}); C,M,P=t.get('C',[]),t.get('M',[]),t.get('P',[])
    cases={'worst':'C tier (least) with partners %s; pessimistic public parameters'%(','.join(C[:3]) or '-'),'middle':'M tier with partners %s; central public parameters'%(','.join(M[:3]) or '-'),'best':'P tier with partners %s; optimistic public parameters'%(','.join(P[:4]) or '-')}
    priv=bool(re.match(r'INV(\d{3})$',k)) and int(k[3:]) in PRIV
    fn=('defined-not-executed: PRIVATE pointer; runs only in the private step-4 track (named only, no recipe, no numbers in open files)' if priv else 'defined-not-executed: '+phys)
    reg['sims'].append(dict(id=sid,function=fn,serves=[k],added=ADD,needs_sim=True,kind='sim',cases=( {'worst':'private','middle':'private','best':'private'} if priv else cases),executed=False,note='gap found  rerun; parameters public/bench only'))
    if tid not in existing:
        reg['sims'].append(dict(id=tid,function='defined-not-executed: '+('PRIVATE pointer test (private track only)' if priv else 'test worst<=middle<=best ordering; output <= input (no over-unity); tier placement attached; fail on any unlabelled number'),serves=[k],added=ADD,needs_sim=True,kind='test',executed=False))
    gaps.append(k); added_items.append((k,fams))

n1=len(reg['sims'])
if n1!=n0:
    open(RP,'w').write(json.dumps(reg,indent=1,ensure_ascii=False)); os.chmod(RP,0o600)

# rebuild map
byid={x['id']:x for x in reg['sims']}
idx=collections.defaultdict(set)
for x in reg['sims']:
    serves=x.get('serves',[])
    if isinstance(serves,str):
        serves=[p.strip for p in serves.split(',') if p.strip]
    for s in serves:
        for k in norm(str(s)):
            idx[k].add(x['id'])
amap={}
for k in the:
    ents=sorted(set.union(*[idx.get(z,set) for z in item_keys(k,*D_[k])]))
    amap[k]={'sims':[e for e in ents if e in byid and not istest(byid[e]) and byid[e].get('kind')!='check'][:20],'tests':[e for e in ents if e in byid and istest(byid[e])][:12],'checks':[e for e in ents if e in byid and byid[e].get('kind')=='check'][:8]}
for item in list(NEWK_T4015U)+list(PUB_T4015U):
    k=item[0]
    ents=sorted(set.union(*[idx.get(z,set) for z in norm(k)]))
    amap[k]={'sims':[e for e in ents if e in byid and not istest(byid[e]) and byid[e].get('kind')!='check'][:20],'tests':[e for e in ents if e in byid and istest(byid[e])][:12],'checks':[e for e in ents if e in byid and byid[e].get('kind')=='check'][:8]}
inv_nosim=sorted(k for k,v in amap.items if k.startswith('INV') and not v.get('sims'))
inv_notest=sorted(k for k,v in amap.items if k.startswith('INV') and not v.get('tests'))
out=dict(registry_before=n0,registry_after=len(reg['sims']),dedicated_defs=len(DEFS),dedicated_already_registered=len(DEFS)-len(added_defs),
         dedicated_added_this_rerun=added_defs,gaps_found=len(gaps),gap_items=added_items,
         items_without_sim=['HSEALED-APPLY1'],items_without_sim_inv_rows=inv_nosim,items_without_test=inv_notest,
         his_items=len,map=amap,
         kinds_in_registry=dict(collections.Counter(('test' if istest(x) else x.get('kind','sim')) for x in reg['sims'])),
         executed_new=sum(1 for x in reg['sims'] if x.get('executed') is True),
         missing_defs_before=missing_defs,note='HSEALED-APPLY1 served by private-track check; HRULE-KEEPFLAG1 served by Star Wars AFTER-loop check. executed_new=0.')
json.dump(out,open('SIM-COVERAGE-.json','w'),indent=0,ensure_ascii=False)
os.chmod('SIM-COVERAGE-.json',0o600)
print('registry',n0,'->',len(reg['sims']),'gaps',len(gaps),'defs_added',added_defs,'inv_nosim',inv_nosim,'inv_notest',inv_notest,'executed_new',out['executed_new'],out['kinds_in_registry'])
