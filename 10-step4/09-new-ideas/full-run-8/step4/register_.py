""" PRE-LOOP: register dedicated defs + per-item gap sims/tests into REGISTRY.json. NOTHING IS EXECUTED.
Backup made first: STEP4-SIM-LIBRARY/REGISTRY.json.bak-20261202-194959-pre-."""
import json,re,sys,collections,os
sys.path.insert(0,'.'); from coverage_lib_t4015u import *; from defs_t4015u import DEFS
RP='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'
reg=json.load(open(RP)); n0=len(reg['sims'])
assert not any(x['id'].endswith('_') for x in reg['sims']), 'already registered (do not duplicate)'
D_=json.load(open('IDDESC-.json')); T=json.load(open('TIERS-ALL-ITEMS-.json'))
ADD='2026-12-02  PRE-LOOP (registered, NOT executed)'
for d in DEFS:
    reg['sims'].append(dict(id=d['id'],function='defined-not-executed: '+d['physics'],serves=d['serves'],added=ADD,needs_sim=True,kind=d['kind'],cases=d['cases'],executed=False,note=d.get('note','')))
idx0=load_cov(json.load(open(RP)))   # coverage before this run
idx=load_cov(reg)                      # after dedicated defs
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
the=[k for k in D_ if not k.startswith('PUB-') and not D_[k][1].upper.startswith('PUBLIC')]
cov_before={k:sorted(set.union(*[idx0.get(x,set) for x in item_keys(k,*D_[k])])) for k in the}
gaps=[]; added_items=[]
for k in the:
    keys=item_keys(k,*D_[k]); sims=set.union(*[idx.get(x,set) for x in keys])
    if sims: continue
    desc=D_[k][0].lower; fams=[t for t,p in TAG.items if re.search(p,desc)] or ['general']
    phys='; '.join(PHYS.get(f,'dedicated first-order model to be built in the loop from the words') for f in fams[:3])
    t=T.get(k,{}); C,M,P=t.get('C',[]),t.get('M',[]),t.get('P',[])
    cases={'worst':'C tier (least) with partners %s; pessimistic public parameters'%(','.join(C[:3]) or '-'),'middle':'M tier with partners %s; central public parameters'%(','.join(M[:3]) or '-'),'best':'P tier with partners %s; optimistic public parameters'%(','.join(P[:4]) or '-')}
    reg['sims'].append(dict(id='sim_item_%s_'%k,function='defined-not-executed: '+phys,serves=[k],added=ADD,needs_sim=True,kind='sim',cases=cases,executed=False,families=fams,note='gap found : no registered sim named this item; template from its tags; parameters public/bench only'))
    reg['sims'].append(dict(id='test_item_%s_'%k,function='defined-not-executed: test worst<=middle<=best ordering; output <= input (no over-unity); tier placement attached; fail on any unlabelled number',serves=[k],added=ADD,needs_sim=True,kind='test',executed=False))
    gaps.append(k); added_items.append((k,fams))
open(RP,'w').write(json.dumps(reg,indent=1,ensure_ascii=False)); os.chmod(RP,0o600)
idx2=load_cov(reg)
cov_after={k:sorted(set.union(*[idx2.get(x,set) for x in item_keys(k,*D_[k])])) for k in the}
still=[k for k in the if not cov_after[k]]
out=dict(registry_before=n0,registry_after=len(reg['sims']),dedicated_defs=len(DEFS),dedicated_by_kind=dict(collections.Counter(d['kind'] for d in DEFS)),
         his_items=len,covered_before=sum(1 for k in the if cov_before[k]),gaps_found=len(gaps),gap_items=added_items,gap_by_prefix=dict(collections.Counter(re.sub(r'\d.*','',k)[:7] for k in gaps)),
         still_uncovered=still,coverage_after={k:cov_after[k][:12] for k in the},n_tests_added=sum(1 for d in DEFS if d['kind']=='test')+len(gaps),n_checks_added=sum(1 for d in DEFS if d['kind']=='check'),
         n_sims_added=sum(1 for d in DEFS if d['kind']=='sim')+len(gaps),executed=False)
json.dump(out,open('SIM-COVERAGE-.json','w'),indent=0,ensure_ascii=False)
print({k:v for k,v in out.items if k not in ('gap_items','coverage_after')})
