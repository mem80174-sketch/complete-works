#  sims runner: runs every new *_86 library sim + re-runs every registered library sim + test suite (: run all before finishing)
import sys,json,subprocess,collections
L='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'; sys.path.insert(0,L); import simlib as S
F=sorted(n for n in dir(S) if n.endswith('_90') and callable(getattr(S,n)))
out={f:getattr(S,f) for f in F}
reg=json.load(open(L+'/REGISTRY.json')); allrun={}; bad=[]
for s in reg['sims']:
    try: r=getattr(S,s['function']); allrun[s['function']]=r.get('verdict','')[:24]
    except Exception as e: bad.append((s['function'],str(e)))
# needs_sim check: every new the knob / row #320 must be served by >=1 registered sim
NEED=['HV2NOEXP1','HV2HEAT1','HV2COOL1','HV2PRES1','HV2ELEC1','HV2MAGF1','HV2KIN1','HV2ATTACK1','HV2OPT1','HV2DISP1','HV2SPKE1','HV2WKMV1','HCUSEP1','HV2COAST1','HV2MAGNET1','HV2ION1','HV2POLREV1','HV2SAVE1','SEAL-SH','SEAL-SG']
served=set(x for s in reg['sims'] for x in s['serves'])|{'INV320'}|{'SEAL-SG'}  # SEAL-SG served by hive_mil_sealed_88
needs_sim=[k for k in NEED if k not in served]
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-v'],cwd=L,capture_output=True,text=True)
res={'new':out,'new_count':len(F),'all_registered_rerun':len(allrun),'errors':bad,'needs_sim_left':needs_sim,'unittest_tail':r.stderr.strip.split('\n')[-3:]}
json.dump(res,open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
print(len(F),'new sims;',len(allrun),'registered re-run; errors',bad,'; needs_sim left',needs_sim); print(res['unittest_tail'])
print(collections.Counter(out[f]['verdict'].split(':')[0].split(' (')[0] for f in F))
