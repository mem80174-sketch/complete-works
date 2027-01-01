import sys,json,subprocess
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
F=['leg_extension_88','large_builder_88','small_climber_88','size_family_88','motherload_hive_88','hive_mil_sealed_88']
out={f:getattr(S,f)() for f in F}
reg=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
allrun={};bad=[]
for s in reg['sims']:
    try: r=getattr(S,s['function'])(); allrun[s['function']]=r.get('verdict','')[:12]
    except Exception as e: bad.append((s['function'],str(e)))
json.dump({'new':out,'all_registered_rerun':len(allrun),'errors':bad},open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-q'],cwd='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY',capture_output=True,text=True)
import collections
print(len(F),'new;',len(allrun),'rerun; errors',bad); print(r.stderr.strip().split('\n')[-2:])
print(collections.Counter(v.split(':')[0].split(' ')[0] for v in allrun.values()))
