""": record in the live registry ONLY what actually ran in loops_ (13 queued items). Backup taken first. needs_sim kept True for absolute numbers."""
import json
P='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'; R=json.load(open(P))
L=json.load(open('/workspace/legal/09-new-ideas/full-run-/step4/LOOP-RESULTS-.json'))['sims']
import sys; sys.path.insert(0,'/workspace/legal/09-new-ideas/full-run-/step4'); import sims_t4091u as S
n=0
for e in R['sims']:
    i=e['id']
    if i in S.MODELS and L.get(i,{}).get('executed'):
        v=L[i]; e['executed']=True; e['executed_in']=' FULL RUN loops (loops_.py, dedicated first-order model sims_.py)'
        e['loop_status']='executed ( full run; dedicated first-order model; nothing locked)'; e['loop_verdict']=v.get('verdict','')
        e['cases']=dict(e.get('cases') or {}, item_133={'worst':v.get('worst'),'mid':v.get('mid'),'best':v.get('best')})
        e['unit']=v.get('unit',''); e['closure']=v.get('closure','item_specific_first_order'); e['needs_sim']=True; n+=1
assert len({e['id'] for e in R['sims']})==len(R['sims'])
json.dump(R,open(P,'w'),indent=1); print('recorded',n, 'executed_true',sum(1 for e in R['sims'] if e.get('executed') is True),'of',len(R['sims']))
