"""Mark executed=true ONLY for registry entries that actually ran in the  loops (backup taken at run start)."""
import json, collections
G='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'; S='/workspace/legal/09-new-ideas/full-run-/step4/'
reg=json.load(open('/workspace/legal/09-new-ideas/full-run-/backups/REGISTRY.json.bak-20261202-212248-pre-')); L=json.load(open(S+'LOOP-FINAL-.json'))
c=collections.Counter()
for e in reg['sims']:
    i=e['id']
    if i in L['sims']:
        v=L['sims'][i]
        if v.get('executed'):
            e['executed']=True; e['executed_in']=' loops (2026-12-02 PT)'; e['loop_status']=v['status'][:120]; c['sim_exec']+=1
            if isinstance(v.get('verdict'),str): e['loop_verdict']=v['verdict'][:200]
        else:
            e['loop_status']=v['status'][:120]; c['sim_not']+=1
    elif i in L['tests']:
        v=L['tests'][i]; st=v['status']
        if st.startswith(('PASS','PARTIAL','FAIL')):
            e['executed']=True; e['executed_in']=' loops (2026-12-02 PT)'; e['loop_status']=st; c['test_exec']+=1
        else: e['loop_status']=st; c['test_not']+=1
    elif i in L['checks']:
        st=L['checks'][i][0]
        if st in ('PASS','PARTIAL','FAIL','FLAGGED'):
            e['executed']=True; e['executed_in']=' loops (2026-12-02 PT)'; e['loop_status']=st+': '+str(L['checks'][i][1])[:160]; c['check_exec']+=1
        else: c['check_not']+=1
    else: c['untouched']+=1
json.dump(reg,open(G,'w'),indent=1)
ex=sum(1 for e in reg['sims'] if e.get('executed') is True)
print(dict(c),'registry',len(reg['sims']),'executed_true',ex)
