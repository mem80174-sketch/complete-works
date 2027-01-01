#  sims runner: every new *_301 sim + the reused sims + re-run every registered library sim + tests + needs_sim check
import sys,json,subprocess,collections
L='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'; sys.path.insert(0,L); import simlib as S
F=sorted(n for n in dir(S) if n.endswith('_301') and not n.startswith('_') and callable(getattr(S,n)))
out={f:getattr(S,f) for f in F}
for ref in ['beam_86','space_dv_78','space_power_85','space_rank_78','space_tether_86','island_base_85','drag_array_86','wt_energy_supply_98','motherload_hive_88']:
    out[ref+' (the, reused)']=getattr(S,ref)
reg=json.load(open(L+'/REGISTRY.json')); allrun={}; bad=[]
for s in reg['sims']:
    try: r=getattr(S,s['function']); allrun[s['function']]=(r.get('verdict','')[:24] if isinstance(r,dict) else 'list')
    except Exception as e: bad.append((s['function'],str(e)))
NEED=['INV322','HHELIO1','HHMPRIME1','HHMDEPLOY1','HHMSUN1','HHMSTORE1','HHMCHAIN1','HHMFATHER1','HHMBEAM1','HHMSTARLINK1','HHMCITY1','HHMECOMP1','HHMELON1','HHMSTATION1','HHMRESCUE1','HHMRETURN1','HHMHAVEN1','HHMFERRY1','HHMDESAL1','HHMCOST1','HWTHELIO1','SEAL-SL']+['CHOICE%d'%i for i in range(137,148)]
served=set(x for s in reg['sims'] for x in s['serves'])
needs_sim=[k for k in NEED if k not in served]
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-v'],cwd=L,capture_output=True,text=True)
res={'new':out,'new_count':len(F),'all_registered_rerun':len(allrun),'registered_total':len(reg['sims']),'errors':bad,'needs_sim_left':needs_sim,'unittest_tail':r.stderr.strip.split('\n')[-3:]}
json.dump(res,open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
print(len(F),'new sims;',len(allrun),'registered re-run of',len(reg['sims']),'; errors',bad,'; needs_sim left',needs_sim); print(res['unittest_tail'])
print(collections.Counter(out[f]['verdict'].split(':')[0].split(' (')[0] for f in F))
