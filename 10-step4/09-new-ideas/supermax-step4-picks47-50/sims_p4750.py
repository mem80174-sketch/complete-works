import sys,json
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
reg=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
RES={r['id']:dict(getattr(S,r['function'])(),serves=r['serves'],added=r['added']) for r in reg['sims']}
json.dump(RES,open('sims/SIMS-P4750-RESULTS.json','w'),indent=1,default=str)
def cls(t):
    for p in ('CORRECTION','PARTIAL','FAIL','needs_sim','PASS'):
        if t.startswith(p): return p
    return 'PASS'
import collections
print(len(RES),collections.Counter(cls(v['verdict']) for v in RES.values()))
print([ (k,cls(v['verdict'])) for k,v in RES.items() if v['added']==''])
