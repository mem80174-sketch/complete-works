# - sims runner: runs every new *_78 library sim + re-runs the whole library test suite (standing rule : run before finishing)
import sys,json,subprocess
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import importlib, simlib as S
F=[n for n in dir(S) if n.endswith('_78') and callable(getattr(S,n))]
out={f:getattr(S,f)() for f in F}
# re-run every registered library sim too (catch-up rule)
reg=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
allrun={};bad=[]
for s in reg['sims']:
    try: r=getattr(S,s['function'])(); allrun[s['function']]=r.get('verdict','')[:12]
    except Exception as e: bad.append((s['function'],str(e)))
json.dump({'new':out,'all_registered_rerun':len(allrun),'errors':bad},open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-v'],cwd='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY',capture_output=True,text=True)
print(len(F),'new sims;',len(allrun),'registered re-run; errors',bad); print(r.stderr.strip().split('\n')[-3:])
import collections; print(collections.Counter(v.split(':')[0].split(' ')[0] for v in allrun.values()))
print(collections.Counter(out[f]['verdict'].split(':')[0].split(' ')[0] for f in F))
