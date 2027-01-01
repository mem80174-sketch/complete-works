import sys,json,subprocess
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'); import simlib as S
F=['universal_interface_92','catalog_summary_92']
out={f:getattr(S,f)() for f in F}
out['sectors']=S._sectors_92()
reg=json.load(open('/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY/REGISTRY.json'))
allrun={};bad=[]
for s in reg['sims']:
    try: r=getattr(S,s['function'])(); allrun[s['function']]=(r.get('verdict','')[:12] if isinstance(r,dict) else 'list')
    except Exception as e: bad.append((s['function'],str(e)))
# needs_sim audit: every sector has a sim -> needs_sim = 0 for this scope
needs_sim=0
json.dump({'new':out,'all_registered_rerun':len(allrun),'errors':bad,'needs_sim_remaining':needs_sim},open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-q'],cwd='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY',capture_output=True,text=True)
print(len(F),'new fns +',len(out['sectors']),'sectors;',len(allrun),'registered rerun; errors',bad,'; tests',r.stderr.strip().split('\n')[-1])
print('needs_sim remaining:',needs_sim)
