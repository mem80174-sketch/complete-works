#  sims runner: every new *_308 sim + the reused sims + re-run every registered library sim + tests + needs_sim check
import sys,json,subprocess,collections
L='/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY'; sys.path.insert(0,L); import simlib as S
F=sorted(n for n in dir(S) if n.endswith('_308') and not n.startswith('_') and callable(getattr(S,n)))
out={f:getattr(S,f) for f in F}
for ref in ['hm_chain_vs_direct_301','hm_store_per_sat_301','hm_sun_proximity_301','hm_beam_spread_301','hm_rectenna_safety_301','hm_cost_per_kWh_301','hm_station_power_301','hm_rescue_modes_301','hm_father_hubs_301','wt_flex_load_98','wt_energy_recovery_98','beam_86','space_dv_78','space_power_85','space_rank_78','space_tether_86','island_base_85','drag_array_86','wt_energy_supply_98','motherload_hive_88']:
    out[ref+' (the, reused)']=getattr(S,ref)
reg=json.load(open(L+'/REGISTRY.json')); allrun={}; bad=[]
for s in reg['sims']:
    try: r=getattr(S,s['function']); allrun[s['function']]=(r.get('verdict','')[:24] if isinstance(r,dict) else 'list')
    except Exception as e: bad.append((s['function'],str(e)))
NEED=['INV322','INV321','H2V2','H2PUBLIC1','H2HELIOS1','H2HOPS1','H2STORE1','H2THERM1','H2POINT1','H2WEATHER1','H2RECV1','H2LAUNCH1','H2COST1','H2GROUND1','H2PHASE1','H2RESCUE1','H2DISASTER1','H2WATER1','SEAL-SL2']+['PICK%d'%i for i in (131,132,137,138,139,140,141,142,143,144,145,146,147)]+['CHOICE%d'%i for i in range(148,159)]
served=set(x for s in reg['sims'] for x in s['serves'])
needs_sim=[k for k in NEED if k not in served]
r=subprocess.run([sys.executable,'-m','unittest','test_simlib','-v'],cwd=L,capture_output=True,text=True)
res={'new':out,'new_count':len(F),'all_registered_rerun':len(allrun),'registered_total':len(reg['sims']),'errors':bad,'needs_sim_left':needs_sim,'unittest_tail':r.stderr.strip.split('\n')[-3:]}
json.dump(res,open('sims/SIMS--RESULTS.json','w'),indent=1,default=str)
print(len(F),'new sims;',len(allrun),'registered re-run of',len(reg['sims']),'; errors',bad,'; needs_sim left',needs_sim); print(res['unittest_tail'])
print(collections.Counter(out[f]['verdict'].split(':')[0].split(' (')[0] for f in F))
