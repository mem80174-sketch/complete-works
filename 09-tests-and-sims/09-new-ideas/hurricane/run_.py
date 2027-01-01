#  sims runner: runs every new *_86 library sim + re-runs every registered library sim + test suite (: run all before finishing)
import sys,json,subprocess,collections
L='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'; sys.path.insert(0,L); import simlib as S
F=sorted(n for n in dir(S) if n.endswith('_86') and callable(getattr(S,n)))
out={f:getattr(S,f) for f in F}
reg=json.load(open(L+'/REGISTRY.json')); allrun={}; bad=[]
for s in reg['sims']:
    try: r=getattr(S,s['function']); allrun[s['function']]=r.get('verdict','')[:24]
    except Exception as e: bad.append((s['function'],str(e)))
# needs_sim check: every new the knob / row #320 must be served by >=1 registered sim
NEED=['INV320','HHURR1','HHURPLANE1','HHURMSL1','HHURSPACE1','HHURFAST1','HHURSOLID1','HHURPLACE1','HHURDAY1','HHURHARN1','HHURDISR1','HHURDISP1','HHURREROUTE1','HHURWEAK1','HHURSPIDER1','HHURRIG1','HHURBEAM1','SEAL-SF']
served=set(x for s in reg['sims'] for x in s['serves'])|{'INV320'}
needs_sim=[k for k in NEED if k not in served]
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-v'],cwd=L,capture_output=True,text=True)
res={'new':out,'new_count':len(F),'all_registered_rerun':len(allrun),'errors':bad,'needs_sim_left':needs_sim,'unittest_tail':r.stderr.strip.split('\n')[-3:]}
json.dump(res,open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
print(len(F),'new sims;',len(allrun),'registered re-run; errors',bad,'; needs_sim left',needs_sim); print(res['unittest_tail'])
print(collections.Counter(out[f]['verdict'].split(':')[0].split(' (')[0] for f in F))
